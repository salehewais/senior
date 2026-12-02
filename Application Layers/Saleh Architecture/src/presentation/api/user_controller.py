"""Presentation adapter: HTTP API that delegates to application use cases."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr, Field

from src.application.use_cases.create_user import (
    CreateUser,
    CreateUserInput,
    CreateUserOutput,
    EmailAlreadyExistsError,
)


class CreateUserRequest(BaseModel):
    email: EmailStr
    name: str = Field(min_length=1, max_length=120)


class CreateUserResponse(BaseModel):
    id: str
    email: str
    name: str
    created_at: str

    @classmethod
    def from_output(cls, output: CreateUserOutput) -> "CreateUserResponse":
        return cls(
            id=output.id,
            email=output.email,
            name=output.name,
            created_at=output.created_at,
        )


router = APIRouter(prefix="/users", tags=["users"])


def get_create_user() -> CreateUser:
    """Overridden in the composition root with a wired use case."""
    raise RuntimeError("CreateUser dependency is not configured")


@router.post(
    "",
    response_model=CreateUserResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_user(
    body: CreateUserRequest,
    use_case: Annotated[CreateUser, Depends(get_create_user)],
) -> CreateUserResponse:
    try:
        output = use_case.execute(
            CreateUserInput(email=str(body.email), name=body.name)
        )
    except EmailAlreadyExistsError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(exc),
        ) from exc

    return CreateUserResponse.from_output(output)


def create_app(*, create_user_use_case: CreateUser | None = None) -> FastAPI:
    """Build the FastAPI app; inject the use case when provided."""
    app = FastAPI(title="Clean Architecture Users API", version="0.1.0")

    if create_user_use_case is not None:
        app.dependency_overrides[get_create_user] = lambda: create_user_use_case

    app.include_router(router)
    return app
