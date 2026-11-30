/**
 * Architecture diagrams — Archify HTML embeds (visual / additional material).
 */
(function (global) {
  const DIAGRAMS = {
    "relationship-map": {
      sectionId: "cross-topic-relationships-and-study-notes",
      title: "Roadmap Topic Relationship Map",
      explanation:
        "How major pillars relate without merging distinct areas. OOD ≠ App Arch ≠ Presentation; PoEAA ≠ GoF; DDD strategic ≠ tactical; concurrency ≠ EIP ≠ realtime; DB concurrency ≠ app concurrency; System Design connects but does not replace the others.",
      src: "assets/diagrams/relationship-map.html",
    },

    "app-layered": {
      sectionId: "41-architectural-styles",
      title: "Layered Architecture — Dependency Direction",
      explanation:
        "Classic N-tier layering. Dependencies point inward/downward toward lower layers; upper layers know about lower ones, not the reverse.",
      src: "assets/diagrams/app-layered.html",
    },

    "app-clean-hex-onion": {
      sectionId: "42-architectural-patterns",
      title: "Clean / Hexagonal / Onion — Ports & Adapters",
      explanation:
        "Shared idea: domain at the center; adapters implement ports at the edges. Dependency rule: source code dependencies point toward the domain.",
      src: "assets/diagrams/app-clean-hex-onion.html",
    },

    "app-clean-layers": {
      sectionId: "04-application-architecture",
      title: "Clean Architecture Layers — src/ Module Map",
      explanation:
        "Concrete folder layout for the whole app: presentation → application (use cases + ports) → domain; infrastructure adapters implement ports and never reverse the dependency rule.",
      src: "assets/diagrams/app-clean-layers.html",
    },

    "presentation-mvc-family": {
      sectionId: "51-core-architectural-patterns",
      title: "MVC · MVP · MVVM Interaction Flows",
      explanation:
        "Same Model/View concern split, different mediation: Controller (MVC), Presenter (MVP), ViewModel + binding (MVVM).",
      src: "assets/diagrams/presentation-mvc-family.html",
    },

    "presentation-mvi-flux": {
      sectionId: "53-modern-frontend-and-component-architectures",
      title: "MVI & Flux / Redux Unidirectional Flow",
      explanation:
        "Intent/action in, single state out. Unidirectional data flow reduces ad-hoc two-way mutation.",
      src: "assets/diagrams/presentation-mvi-flux.html",
    },

    "ddd-strategic": {
      sectionId: "71-strategic-ddd",
      title: "Strategic DDD — Bounded Contexts & Context Map",
      explanation:
        "Strategic design draws boundaries (Bounded Contexts) and defines relationships on a Context Map — distinct from tactical building blocks.",
      src: "assets/diagrams/ddd-strategic.html",
    },

    "ddd-tactical": {
      sectionId: "72-tactical-ddd",
      title: "Tactical DDD Building Blocks",
      explanation:
        "Tactical patterns model behavior inside a Bounded Context. Strategic ≠ tactical — both are required for full DDD practice.",
      src: "assets/diagrams/ddd-tactical.html",
    },

    "concurrency-overview": {
      sectionId: "08-concurrency-patterns",
      title: "Curated Concurrency Patterns",
      explanation:
        "Ten core patterns for task execution, synchronization, thread safety, and event-driven concurrency — distinct from DB isolation and EIP messaging.",
      src: "assets/diagrams/concurrency-overview.html",
    },

    "eip-messaging": {
      sectionId: "09-enterprise-integration-patterns-eip",
      title: "EIP Messaging & Delivery",
      explanation:
        "Messages move over channels, are translated, and use request–reply plus reliability patterns (competing consumers, dead letter, idempotent receiver, outbox).",
      src: "assets/diagrams/eip-messaging.html",
    },

    "eip-routing": {
      sectionId: "09-enterprise-integration-patterns-eip",
      title: "Message Routing Patterns",
      explanation:
        "Content-based routing, split, and aggregate decide who receives which messages in the curated EIP set.",
      src: "assets/diagrams/eip-routing.html",
    },

    "system-design-stack": {
      sectionId: "10-system-design",
      title: "System Design Concern Stack",
      explanation:
        "System Design composes networking, storage, caching, scale, reliability, security, and ops. It uses EIP/concurrency/architecture — it does not replace them.",
      src: "assets/diagrams/system-design-stack.html",
    },

    "realtime-comms": {
      sectionId: "102-networking-and-communication",
      title: "Real-Time Communication Options",
      explanation:
        "Additional visual: how common realtime approaches differ in connection model and push vs poll. Complements — does not replace — the networking topic list.",
      src: "assets/diagrams/realtime-comms.html",
    },

    "ood-vs-others": {
      sectionId: "ood-vs-poeaa-vs-ddd",
      title: "OOD vs PoEAA vs DDD (Distinct Lenses)",
      explanation:
        "Visual reminder from the study notes: complementary lenses, not substitutes.",
      src: "assets/diagrams/ood-vs-others.html",
    },

    // Same section: inject inserts after header, so register reverse of desired display order
    "poeaa-catalog-support": {
      sectionId: "06-patterns-of-enterprise-application-architecture-poeaa",
      title: "PoEAA Catalog — Presentation, Distribution & Base",
      explanation:
        "Plus visual: every curated pattern in families 6.6–6.10 (Web Presentation, Distribution, Offline Concurrency, Session State, Base Patterns).",
      src: "assets/diagrams/poeaa-catalog-support.html",
    },

    "poeaa-catalog-core": {
      sectionId: "06-patterns-of-enterprise-application-architecture-poeaa",
      title: "PoEAA Catalog — Domain, Data & Mapping",
      explanation:
        "Plus visual: every curated pattern in families 6.1–6.5 (Domain Logic, Data Source, OR Behavioral / Structural / Metadata). Tree links are containment, not calls.",
      src: "assets/diagrams/poeaa-catalog-core.html",
    },

    "poeaa-stack": {
      sectionId: "06-patterns-of-enterprise-application-architecture-poeaa",
      title: "PoEAA — How Pattern Families Fit a Request",
      explanation:
        "Plus visual: how presentation, domain logic, data source / OR helpers, distribution, concurrency, and session patterns cooperate on a typical request — without replacing studying each family.",
      src: "assets/diagrams/poeaa-stack.html",
    },

    // Last registered for this section injects first: layered map → stack → catalog-core → catalog-support
    "poeaa-layered-map": {
      sectionId: "06-patterns-of-enterprise-application-architecture-poeaa",
      title: "الخريطة الشاملة — PoEAA × Layered Architecture",
      explanation:
        "مرجع معماري لـ 51 نمطًا على 4 طبقات + Cross-Layer؛ الخطوط المتقطعة علاقات استخدام/تخصص مفاهيمية وليست اعتماديات إلزامية.",
      src: "assets/diagrams/poeaa-layered-map.html",
    },

    // Page HTML is rendered by architecture-relationships.js
    "architecture-relationships-map": {
      sectionId: "architecture-relationships",
      title: "Architecture Relationship Map",
      explanation:
        "Big-picture map of OOD, PoEAA, DDD, Application Architecture, EIP, and System Design — related without merging.",
      src: "assets/diagrams/architecture-relationships-map.html",
      skipInject: true,
    },
  };

  function frameHtml(def) {
    return `<iframe class="diagram-frame" title="${escape(def.title)}" src="${escape(
      def.src
    )}" loading="lazy"></iframe>`;
  }

  function injectDiagramPlaceholders() {
    Object.entries(DIAGRAMS).forEach(([key, def]) => {
      if (def.skipInject) return;
      const host = document.getElementById(def.sectionId);
      if (!host) return;
      const panel = document.createElement("aside");
      panel.className = "diagram-panel visual-extra";
      panel.dataset.diagramKey = key;
      panel.innerHTML = `
        <div class="diagram-header">
          <div>
            <h4>${escape(def.title)}</h4>
            <p>${escape(def.explanation)}</p>
          </div>
          <span class="diagram-tag">Visual / additional</span>
        </div>
        <div class="diagram-body">
          <div class="diagram-zoom" data-zoom="1">
            ${frameHtml(def)}
          </div>
        </div>
        <div class="diagram-actions">
          <button type="button" data-action="zoom-in">Zoom in</button>
          <button type="button" data-action="zoom-out">Zoom out</button>
          <button type="button" data-action="zoom-reset">Reset</button>
          <button type="button" data-action="expand">Expand</button>
        </div>`;
      const header =
        host.querySelector(".topic-header") ||
        host.querySelector(":scope > h3") ||
        host.querySelector(":scope > h4");
      if (header && header.nextSibling) {
        header.parentNode.insertBefore(panel, header.nextSibling);
      } else {
        host.insertBefore(panel, host.firstChild);
      }
    });

    document.querySelectorAll(".diagram-panel").forEach((panel) => {
      if (panel.dataset.wired === "1") return;
      panel.dataset.wired = "1";
      panel.addEventListener("click", (e) => {
        const btn = e.target.closest("button[data-action]");
        if (!btn) return;
        const zoomEl = panel.querySelector(".diagram-zoom");
        let z = parseFloat(zoomEl.dataset.zoom || "1");
        const action = btn.dataset.action;
        if (action === "zoom-in") z = Math.min(2.5, z + 0.15);
        if (action === "zoom-out") z = Math.max(0.6, z - 0.15);
        if (action === "zoom-reset") z = 1;
        if (action === "expand") {
          panel.classList.toggle("expanded");
          if (panel.classList.contains("expanded")) {
            panel.style.position = "fixed";
            panel.style.inset = "5vh 5vw";
            panel.style.zIndex = "300";
            panel.style.maxHeight = "90vh";
            panel.style.overflow = "auto";
          } else {
            panel.style.position = "";
            panel.style.inset = "";
            panel.style.zIndex = "";
            panel.style.maxHeight = "";
            panel.style.overflow = "";
          }
        }
        zoomEl.dataset.zoom = String(z);
        zoomEl.style.transform = `scale(${z})`;
      });
    });
  }

  function escape(s) {
    return String(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  let placeholdersReady = false;

  function initDiagrams() {
    if (!placeholdersReady) {
      injectDiagramPlaceholders();
      placeholdersReady = true;
    }
    return Promise.resolve();
  }

  function rethemeDiagrams() {
    // Archify viewers follow prefers-color-scheme inside the iframe;
    // site chrome is toggled separately. No reload required.
    return Promise.resolve();
  }

  global.RoadmapDiagrams = {
    initDiagrams,
    rethemeDiagrams,
    DIAGRAMS,
  };
})(window);
