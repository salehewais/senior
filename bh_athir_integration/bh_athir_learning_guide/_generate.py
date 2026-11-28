#!/usr/bin/env python3
"""Generate guide HTML pages from lesson bodies. Run from this directory."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent
LESSONS = ROOT / "lessons"


def asset_prefix(in_lessons: bool) -> str:
    return ".." if in_lessons else "."


def page(
    *,
    title: str,
    body: str,
    lesson_id: str | None = None,
    filename: str,
    in_lessons: bool = False,
    page_type: str = "page",
    extra_head: str = "",
) -> None:
    b = asset_prefix(in_lessons)
    lesson_attrs = ""
    if lesson_id:
        lesson_attrs = f' data-lesson-id="{lesson_id}" data-page-type="lesson"'
        page_type = "lesson"
    else:
        lesson_attrs = f' data-page-type="{page_type}"'

    complete_block = ""
    if lesson_id:
        complete_block = f"""
        <div class="complete-row">
          <input type="checkbox" id="done-{lesson_id}" data-complete-lesson>
          <label for="done-{lesson_id}">علّمتُ هذا الدرس كمكتمل</label>
        </div>
        <nav class="lesson-nav-footer" data-lesson-nav aria-label="التنقل بين الدروس"></nav>
"""

    toc = ""
    if lesson_id or page_type == "page":
        toc = '<nav class="toc" data-toc aria-label="جدول المحتويات"><h2>محتويات الدرس</h2></nav>' if lesson_id else ""

    main_class = "lesson" if lesson_id else "page-content"

    html = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} · Athir Learning Guide</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{b}/css/style.css">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/themes/prism-tomorrow.min.css">
  {extra_head}
</head>
<body{lesson_attrs} data-page-title="{title}">
  <a class="skip-link" href="#main">تخطّى إلى المحتوى</a>
  <div class="app">
    <div data-inject-sidebar>
      <noscript>
        <aside class="sidebar">
          <div class="sidebar-brand"><strong>Athir Learning Guide</strong></div>
          <p style="padding:1rem;color:#8aa396">فعّل JavaScript للتنقل الكامل، أو افتح <a href="{b}/index.html">index.html</a>.</p>
        </aside>
      </noscript>
    </div>
    <div class="main-wrap">
      <div data-inject-topbar></div>
      <main id="main" class="{main_class}">
{body}
{toc if False else ""}
{complete_block}
      </main>
    </div>
  </div>
  <script src="{b}/js/lessons-config.js"></script>
  <script src="{b}/js/shell.js"></script>
  <script src="{b}/js/navigation.js"></script>
  <script src="{b}/js/app.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/prism.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/components/prism-python.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/components/prism-json.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/components/prism-bash.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
</body>
</html>
"""
    # Fix: insert TOC after lesson-header if present — bodies include toc marker
    html = html.replace(
        "<!--TOC-->",
        '<nav class="toc" data-toc aria-label="جدول المحتويات"><div class="callout-title">محتويات الدرس</div></nav>',
    )

    target = LESSONS / filename if in_lessons else ROOT / filename
    target.write_text(html, encoding="utf-8")
    print("wrote", target.relative_to(ROOT))


# ───────────────────────── Lesson bodies ─────────────────────────

L01 = r'''
<header class="lesson-header">
  <p class="lesson-kicker">الدرس 01 · Business Overview</p>
  <h1>نظرة عامة على العمل</h1>
  <p class="lesson-meta">لماذا وُجد الـ addon؟ وما الذي يفعله فعلياً في v1؟</p>
</header>
<!--TOC-->

<h2 id="problem">المشكلة</h2>
<p>نظام Athir يُصدر فواتير طبية/خدمية (B2C بمريض عبر <code>mrn</code> أو B2B عبر شركة تأمين). المحاسبة تحتاج هذه الفواتير داخل Odoo كـ <code>account.move</code> من نوع <code>out_invoice</code> — لكن بدون ترحيل أعمى أو إنشاء كيانات تلقائياً.</p>

<h2 id="why">لماذا الحل بهذه الصورة؟</h2>
<p>الفريق اختار تكاملاً <strong>وارداً (inbound)</strong> عبر HTTP API: Athir يدفع الفاتورة إلى Odoo. السياسة المحاسبية في v1 صريحة في الـ README والكود:</p>
<ul>
  <li>إنشاء <strong>مسودة (draft)</strong> فقط — لا استدعاء لـ <code>action_post()</code>.</li>
  <li>لا تسجيل دفعات؛ طرق الدفع تُحفظ كـ <code>athir.invoice.payment.trace</code>.</li>
  <li>لا auto-create للشركاء/المنتجات/الضرائب — mapping صريح أو رفض.</li>
</ul>

<div class="callout actual">
  <p class="callout-title"><span class="badge actual">تنفيذ فعلي</span> نطاق المنتج</p>
  <p>من <code>__manifest__.py</code>: الاسم <em>Athir Integration</em>، الإصدار <code>19.0.1.0.0</code>، يعتمد على <code>base</code> + <code>account</code> + <code>contacts</code>، وملخصه: inbound Athir invoices → draft Odoo customer invoices.</p>
</div>

<h2 id="mental">النموذج الذهني</h2>
<p>تخيّل «ممر استقبال»: Athir يطرق الباب بتوكن، يُسلّم JSON مسطّح، Odoo يتحقق ويعيد استخدام نفس المعرّف بأمان (idempotency)، ثم يترك فاتورة مسودة للمحاسب يراجعها.</p>
<div class="step-flow">
  <div class="step"><div class="step-num">1</div><div>Athir يرسل POST مع Bearer / X-API-Key</div></div>
  <div class="step"><div class="step-num">2</div><div>Odoo يحوّل الحمولة إلى شكل داخلي ثابت (Canonical)</div></div>
  <div class="step"><div class="step-num">3</div><div>يحلّ الشركة/العميل/المنتج/الضريبة عبر mappings</div></div>
  <div class="step"><div class="step-num">4</div><div>ينشئ <code>out_invoice</code> draft ويقارن المجاميع</div></div>
</div>

<h2 id="endpoints">أين في المشروع؟</h2>
<table>
  <thead><tr><th>المسار</th><th>السلوك الفعلي</th></tr></thead>
  <tbody>
    <tr><td class="ltr"><code>POST /api/athir/v1/invoices</code></td><td>مسار كامل لإنشاء مسودة فاتورة</td></tr>
    <tr><td class="ltr"><code>POST /api/athir/v1/refunds</code></td><td><span class="badge warn">غير مكتمل</span> يعيد <code>501 UNSUPPORTED_CONTRACT</code> ولا ينشئ شيئاً</td></tr>
  </tbody>
</table>

<h2 id="b2b-b2c">B2C مقابل B2B</h2>
<table>
  <thead><tr><th></th><th>B2C</th><th>B2B</th></tr></thead>
  <tbody>
    <tr><td>معرّف العميل</td><td><code>mrn</code></td><td><code>insurance_company_id</code></td></tr>
    <tr><td>حقل الشريك</td><td><code>res.partner.athir_mrn</code></td><td><code>athir_insurance_company_id</code></td></tr>
    <tr><td><code>organization</code></td><td colspan="2">ليست العميل — تُحلّ إلى <code>res.company</code> عبر mapping من نوع <code>company</code></td></tr>
  </tbody>
</table>

<h2 id="uncertain">غير مؤكّد / غير مكتمل</h2>
<div class="callout warn">
  <p class="callout-title">من README والكود</p>
  <ul>
    <li>لا توجد عيّنة wire JSON مؤكَّدة من Athir الإنتاجي — الـ adapter يعتمد الشكل المسطّح المتفق عليه حالياً.</li>
    <li>هل <code>organization</code> معرّف ثابت أم اسم عرض؟ الـ mapping يستخدم القيمة كما هي.</li>
    <li>Refunds: نقطة توسعة فقط (<code>AthirRefundAdapter</code> / <code>RefundProcessingStrategy</code>).</li>
    <li><code>athir_auto_post</code> و <code>athir_register_payments</code> موجودان في الإعدادات لكنهما <strong>غير مستخدمين</strong> في مسارات v1.</li>
  </ul>
</div>

<div class="quiz">
  <h3>اختبر فهمك</h3>
  <p>هل إنشاء فاتورة Athir في v1 يرحّل القيد تلقائياً؟</p>
  <button type="button" class="btn btn-secondary reveal-btn">أظهر الإجابة</button>
  <div class="answer">لا. <code>AccountingGateway.create_draft_customer_invoice</code> ينشئ <code>out_invoice</code> ويتحقق أن <code>state == 'draft'</code>، ولا يستدعي <code>action_post()</code>.</div>
</div>
'''

L02 = r'''
<header class="lesson-header">
  <p class="lesson-kicker">الدرس 02 · Architecture Overview</p>
  <h1>نظرة عامة على المعمارية</h1>
  <p class="lesson-meta">خريطة الطبقات كما هي في المستودع — لا اختراعات.</p>
</header>
<!--TOC-->

<h2 id="problem">المشكلة</h2>
<p>تكامل محاسبي يخلط بسهولة بين «شكل الطرف الخارجي» و«قواعد العمل» و«ORM». بدون حدود، كل تغيير في Athir يكسر الفواتير، وكل تغيير في Odoo يكسر الـ API.</p>

<h2 id="why">لماذا الطبقات؟</h2>
<p>المشروع يفصل المسؤوليات في مجلدات حقيقية تحت جذر الـ addon:</p>
<table>
  <thead><tr><th>المجلد</th><th>يملك ماذا؟</th></tr></thead>
  <tbody>
    <tr><td class="ltr"><code>controllers/</code></td><td>HTTP، مصادقة الطلب، envelope الأخطاء</td></tr>
    <tr><td class="ltr"><code>application/</code></td><td>Facade + Factory + Strategies (التنسيق)</td></tr>
    <tr><td class="ltr"><code>adapters/</code></td><td>ترجمة wire Athir → Canonical (بدون ORM)</td></tr>
    <tr><td class="ltr"><code>domain/</code></td><td>dataclasses + validators + exceptions</td></tr>
    <tr><td class="ltr"><code>mappers/</code></td><td>حل المعرّفات الخارجية إلى سجلات Odoo</td></tr>
    <tr><td class="ltr"><code>gateways/</code></td><td>كتابة/قراءة ORM مركّزة (خصوصاً المحاسبة)</td></tr>
    <tr><td class="ltr"><code>models/</code></td><td>نماذج Odoo وامتدادات <code>account.move</code></td></tr>
  </tbody>
</table>

<h2 id="diagram">الرسم من الكود الفعلي</h2>
<div class="mermaid">
flowchart TD
  Athir[Athir Client] -->|POST Bearer| Ctrl[AthirController]
  Ctrl --> Auth[athir.api.credential]
  Ctrl --> Facade[IntegrationFacade]
  Facade --> Factory[ProcessorFactory]
  Factory --> Inv[InvoiceProcessingStrategy]
  Factory --> Ref[RefundProcessingStrategy]
  Inv --> Adapter[AthirInvoiceAdapter]
  Adapter --> Canon[CanonicalInvoice]
  Inv --> Val[validate_canonical_invoice]
  Inv --> Idem[athir.processed.document]
  Inv --> Maps[Mappers]
  Maps --> GW[Gateways]
  GW --> ORM[Odoo ORM]
  Inv --> Acc[AccountingGateway]
  Acc --> Move[account.move draft]
  Ref -->|UNSUPPORTED_CONTRACT| X[501]
</div>

<h2 id="boundaries">حدود البيانات</h2>
<div class="compare-grid">
  <div class="compare-card actual">
    <h3><span class="badge actual">External / Athir</span></h3>
    <p>أسماء الحقول المسطّحة مثل <code>invoice_id</code>, <code>services</code>, <code>pay_methods</code>. يعرفها الـ Adapter فقط.</p>
  </div>
  <div class="compare-card actual">
    <h3><span class="badge actual">Canonical</span></h3>
    <p><code>CanonicalInvoice</code> وخطوطه ومدفوعاته — dataclasses مجمّدة في <code>domain/canonical.py</code>.</p>
  </div>
</div>

<h2 id="entry">نقطة دخول Odoo</h2>
<p><code>__init__.py</code> يستورد <code>controllers</code> و <code>models</code> فقط. طبقة application تُستورد من الـ controller عند الطلب — ليست models مسجّلة في الـ registry.</p>

<details class="expandable">
  <summary>هل هذه Hexagonal كاملة؟</summary>
  <div class="expandable-body">
    <p><span class="badge theory">نظرية</span> Hexagonal/Ports &amp; Adapters تفصل الـ domain عن البنية التحتية عبر منافذ.</p>
    <p><span class="badge actual">فعلي</span> هنا يوجد فصل واضح Adapter/Gateway/Domain، لكن الـ Strategies تستورد بوّابات وmappers مباشرة (لا interfaces Python مجردة). شبَه معماري مفيد تعليمياً، وليس نسخة GoF/Ports حرفية بكل المنافذ.</p>
  </div>
</details>

<div class="quiz">
  <h3>اختبر فهمك</h3>
  <p>أي مجلد يُفترض أنه المكان الوحيد الذي يعرف أسماء حقول Athir السلكية؟</p>
  <button type="button" class="btn btn-secondary reveal-btn">أظهر الإجابة</button>
  <div class="answer"><code>adapters/</code> — تحديداً <code>AthirInvoiceAdapter</code>. الطبقات الداخلية تتعامل مع Canonical.</div>
</div>
'''

L03 = r'''
<header class="lesson-header">
  <p class="lesson-kicker">الدرس 03 · HTTP Flow</p>
  <h1>مسار تنفيذ طلب HTTP الحقيقي</h1>
  <p class="lesson-meta">نتتبع <code>create_invoice</code> سطراً بسطر من المسار إلى الاستجابة.</p>
</header>
<!--TOC-->

<h2 id="problem">المشكلة</h2>
<p>لفهم التكامل، لا يكفي معرفة «يوجد endpoint» — نحتاج تسلسل الاستدعاءات الفعلي عند <code>POST /api/athir/v1/invoices</code>.</p>

<h2 id="route">تعريف المسار</h2>
<p class="file-ref">controllers/athir_controller.py · create_invoice</p>
<div class="code-block"><pre><code class="language-python">@http.route(
    '/api/athir/v1/invoices',
    type='http',
    auth='public',
    methods=['POST'],
    csrf=False,
    save_session=False,
)
def create_invoice(self, **kwargs):
    return self._handle('invoice')
</code></pre></div>
<ul>
  <li><code>auth='public'</code>: لا جلسة مستخدم Odoo؛ المصادقة يدوية عبر التوكن.</li>
  <li><code>csrf=False</code>: مناسب لـ API خارجي بـ Bearer.</li>
  <li><code>type='http'</code> + <code>make_json_response</code>: تحكم كامل بكود الحالة JSON.</li>
</ul>

<h2 id="sequence">تسلسل التنفيذ</h2>
<div class="mermaid">
sequenceDiagram
  participant C as Athir Client
  participant Ctrl as AthirController
  participant Cred as athir.api.credential
  participant Fac as IntegrationFacade
  participant Strat as InvoiceProcessingStrategy
  participant Acc as AccountingGateway
  C->>Ctrl: POST /api/athir/v1/invoices
  Ctrl->>Ctrl: correlation_id من X-Correlation-Id أو uuid4
  Ctrl->>Cred: extract_token + authenticate_token
  Ctrl->>Cred: get_env_for_writes (su=True)
  Ctrl->>Ctrl: parse JSON body
  Ctrl->>Fac: process('invoice', payload, ...)
  Fac->>Strat: process(...)
  Strat->>Acc: create_draft_customer_invoice
  Acc-->>Strat: account.move draft
  Strat-->>Fac: success JSON
  Fac-->>Ctrl: result
  Ctrl-->>C: 200 JSON
</div>

<h2 id="handle">دالة <code>_handle</code></h2>
<ol>
  <li>تبني <code>correlation_id</code>.</li>
  <li><code>_authenticate()</code> → credential أو <code>AuthenticationError</code> (401).</li>
  <li><code>credential.get_env_for_writes(request.env)</code> → بيئة superuser وربما مقيّدة بشركة.</li>
  <li><code>_parse_json_body()</code>.</li>
  <li><code>IntegrationFacade(env).process(operation, ...)</code>.</li>
  <li>نجاح → 200. <code>AthirIntegrationError</code> → status من <code>exc.http_status</code>. غير متوقع → 500 <code>INTERNAL_ERROR</code>.</li>
</ol>

<h2 id="envelope">شكل الخطأ</h2>
<pre><code class="language-json">{
  "success": false,
  "error": {"code": "UNRESOLVED_CUSTOMER", "message": "...", "details": {}},
  "correlation_id": "..."
}</code></pre>

<h2 id="refund-http">مسار Refund على HTTP</h2>
<div class="callout warn">
  <p class="callout-title">تنفيذ موجود لكنه يرفض</p>
  <p><code>create_refund</code> يستدعي نفس <code>_handle('refund')</code>. الاستراتيجية ترمي <code>UnsupportedContractError</code> بـ <code>http_status = 501</code>. الاختبارات تؤكد عدم إنشاء <code>out_refund</code>.</p>
</div>

<div class="quiz">
  <h3>اختبر فهمك</h3>
  <p>لماذا <code>auth='public'</code> مع وجود مصادقة؟</p>
  <button type="button" class="btn btn-secondary reveal-btn">أظهر الإجابة</button>
  <div class="answer">لأن المصادقة ليست عبر مستخدم/جلسة Odoo، بل عبر توكن API يفحصه <code>athir.api.credential</code> يدوياً داخل <code>_authenticate</code>.</div>
</div>
'''

L04 = r'''
<header class="lesson-header">
  <p class="lesson-kicker">الدرس 04 · Adapters &amp; Canonical</p>
  <h1>Adapters والنموذج Canonical</h1>
  <p class="lesson-meta">الحدود بين سلك Athir والعالم الداخلي.</p>
</header>
<!--TOC-->

<h2 id="problem">المشكلة</h2>
<p>لو انتشرت أسماء حقول Athir في الـ strategies والـ gateways، أي تغيير بسيط في الـ JSON الخارجي يكسر نصف المشروع.</p>

<h2 id="why">لماذا Adapter؟</h2>
<p><code>AthirInvoiceAdapter</code> معلّق صراحة: «Athir flat JSON → CanonicalInvoice. No ORM access.» هذا يعزل الترجمة النوعية (strings/numbers/dates) عن قاعدة البيانات.</p>

<h2 id="canonical">النموذج Canonical</h2>
<p class="file-ref">domain/canonical.py</p>
<ul>
  <li><code>CanonicalServiceLine</code> — سطر خدمة مجمّد (<code>frozen=True</code>)</li>
  <li><code>CanonicalPayment</code> — <code>pay_method_id</code> + <code>amount</code></li>
  <li><code>CanonicalInvoice</code> — الرأس + الخطوط + المدفوعات + <code>source_payload_hash</code></li>
</ul>

<h2 id="adapt">ماذا يفعل <code>adapt</code>؟</h2>
<ul>
  <li>يرفض غير-dict ويفرض <code>invoice_id</code>, <code>bill_type ∈ {B2B,B2C}</code>, <code>organization</code> كنص (يرفض object متداخل).</li>
  <li>B2C يفرض <code>mrn</code>؛ B2B يفرض <code>insurance_company_id</code>.</li>
  <li>يحيل <code>services[]</code> و <code>pay_methods[]</code> مع تحويل Decimal وتواريخ ISO أو date-only.</li>
  <li><code>invoice_date</code> = تاريخ أول سطر <code>transaction_created_at</code>.</li>
  <li>يحسب <code>source_payload_hash</code> عبر SHA-256 لـ JSON مرتّب المفاتيح.</li>
</ul>

<div class="mermaid">
flowchart LR
  JSON[Athir flat JSON] --> A[AthirInvoiceAdapter.adapt]
  A --> CI[CanonicalInvoice]
  A --> CSL[CanonicalServiceLine list]
  A --> CP[CanonicalPayment list]
  A --> H[source_payload_hash]
</div>

<h2 id="refund-adapter">Refund adapter</h2>
<div class="callout danger">
  <p class="callout-title">نقطة توسعة — ليست ميزة مكتملة</p>
  <p><code>AthirRefundAdapter.adapt</code> يرمي دائماً <code>UnsupportedContractError</code>. لا يوجد تحويل payload للمرتجعات في v1.</p>
</div>

<details class="expandable">
  <summary>مقتطف: رفض organization المتداخل</summary>
  <div class="expandable-body">
<pre><code class="language-python">if isinstance(organization, dict):
    raise ValidationError(
        'organization must be a string (flat contract)',
        code='INVALID_TYPE',
        details={'field': 'organization'},
    )
</code></pre>
  </div>
</details>

<div class="quiz">
  <h3>اختبر فهمك</h3>
  <p>هل يلمس الـ Adapter نموذج <code>account.move</code>؟</p>
  <button type="button" class="btn btn-secondary reveal-btn">أظهر الإجابة</button>
  <div class="answer">لا. لا يوجد استيراد ORM داخل <code>athir_invoice_adapter.py</code> — يخرج Canonical فقط.</div>
</div>
'''

L05 = r'''
<header class="lesson-header">
  <p class="lesson-kicker">الدرس 05 · Application Layer</p>
  <h1>طبقة التطبيق والخدمات</h1>
  <p class="lesson-meta">التنسيق الحقيقي داخل <code>InvoiceProcessingStrategy.process</code>.</p>
</header>
<!--TOC-->

<h2 id="problem">المشكلة</h2>
<p>بعد دخول الطلب، من ينسّق: التكيف، التحقق، منع التكرار، الحل، الإنشاء، التسجيل؟</p>

<h2 id="why">لماذا Strategy كـ application service؟</h2>
<p>في هذا المشروع، «الخدمة التطبيقية» ليست class اسمه Service، بل استراتيجية المعالجة التي تملك التبعيات وتنفّذ حالة الاستخدام Use Case لإنشاء الفاتورة.</p>

<h2 id="flow">خطوات <code>process</code></h2>
<ol>
  <li>إنشاء <code>athir.integration.log</code> بحالة <code>received</code>.</li>
  <li><code>adapter.adapt(payload)</code> → Canonical؛ تحديث السجل إلى <code>processing</code>.</li>
  <li>قراءة <code>tolerance</code> من الشركة؛ <code>validate_canonical_invoice</code>.</li>
  <li><code>Processed.begin_or_replay(...)</code> → replay / conflict / proceed.</li>
  <li><code>_resolve_all</code>: شركة، شريك، منتجات+ضرائب لكل سطر.</li>
  <li>داخل <code>env.cr.savepoint()</code>: إنشاء المسودة، traces الدفع، <code>mark_result(succeeded)</code>.</li>
  <li>عند الخطأ: <code>_fail</code> يحدّث السجل وقد يسجّل processed كـ failed داخل savepoint منفصل.</li>
</ol>

<p class="file-ref">application/strategies/invoice_strategy.py · _resolve_all</p>
<pre><code class="language-python">def _resolve_all(self, canonical, fallback_company):
    company = self.org_mapper.resolve(
        canonical.organization,
        fallback_company=fallback_company,
    )
    partner = self.customer_mapper.resolve(canonical, company=company)
    lines = []
    for line in canonical.lines:
        product = self.product_gateway.as_product_product(
            self.product_mapper.resolve(line.service_id, company=company)
        )
        tax = self.tax_mapper.resolve(line.tax_code_id, company=company)
        lines.append({'product': product, 'tax': tax})
    return {'company': company, 'partner': partner, 'lines': lines}
</code></pre>

<h2 id="deps">التبعيات التي تُبنى في <code>__init__</code></h2>
<p>Adapter، خمسة mappers، <code>ProductGateway</code>، <code>AccountingGateway</code>، ونماذج processed/log — حقن يدوي بسيط عبر constructor (بدون DI framework).</p>

<div class="quiz">
  <h3>اختبر فهمك</h3>
  <p>لماذا يُلف إنشاء الفاتورة بـ <code>savepoint()</code>؟</p>
  <button type="button" class="btn btn-secondary reveal-btn">أظهر الإجابة</button>
  <div class="answer">حتى فشل لاحق مثل <code>FINANCIAL_DISCREPANCY</code> بعد <code>create</code> يتراجع عن المسودة الجزئية دون إفساد بقية المعاملة/السجلات التي يجب أن تبقى (مثل فشل مُسجَّل لإعادة المحاولة).</div>
</div>
'''

L06 = r'''
<header class="lesson-header">
  <p class="lesson-kicker">الدرس 06 · Factory &amp; Facade</p>
  <h1>Factory و Facade</h1>
  <p class="lesson-meta">مدخل واحد واختيار الاستراتيجية.</p>
</header>
<!--TOC-->

<h2 id="problem">المشكلة</h2>
<p>الـ Controller لا يجب أن يعرف تفاصيل invoice مقابل refund. كما لا يجب أن ينشئ classes بمعرفت مباشرة متشعبة.</p>

<h2 id="facade">IntegrationFacade</h2>
<p class="file-ref">application/integration_facade.py</p>
<pre><code class="language-python">class IntegrationFacade:
    """Single application entry after authentication."""

    def __init__(self, env):
        self.env = env
        self.factory = ProcessorFactory(env)

    def process(self, operation, payload, credential=None, correlation_id=None):
        strategy = self.factory.get(operation)
        return strategy.process(
            payload,
            credential=credential,
            correlation_id=correlation_id,
        )
</code></pre>
<div class="callout actual">
  <p class="callout-title"><span class="badge actual">GoF Facade؟</span></p>
  <p>نعم بالمعنى العملي الضيق: واجهة واحدة تبسيط نقطة الدخول بعد المصادقة. ليست واجهة ضخمة تخفي نظاماً فرعياً معقداً جداً — الطبقة رفيعة عمداً.</p>
</div>

<h2 id="factory">ProcessorFactory</h2>
<p class="file-ref">application/processor_factory.py</p>
<pre><code class="language-python">self._registry = {
    'invoice': InvoiceProcessingStrategy,
    'refund': RefundProcessingStrategy,
}

def get(self, operation):
    strategy_cls = self._registry.get(operation)
    if not strategy_cls:
        raise ValidationError(
            'Unknown operation: %s' % operation,
            code='UNKNOWN_OPERATION',
        )
    return strategy_cls(self.env)
</code></pre>
<div class="callout actual">
  <p class="callout-title"><span class="badge actual">GoF Factory؟</span></p>
  <p>أقرب إلى Simple Factory / Registry: يربط مفتاح نصّي بـ class ويعيد instance. ليس Abstract Factory متعدد العائلات.</p>
</div>

<h2 id="tradeoffs">بدائل ومقايضات</h2>
<table>
  <thead><tr><th>بديل</th><th>مقايضة</th></tr></thead>
  <tbody>
    <tr><td>if/else في الـ Controller</td><td>أبسط لعملية واحدة؛ يتضخّم بسرعة ويفشل الاختبار المنفصل</td></tr>
    <tr><td>Registry كما هو</td><td>واضح وقابل لإضافة operation جديدة بملف استراتيجية</td></tr>
  </tbody>
</table>

<div class="quiz">
  <h3>اختبر فهمك</h3>
  <p>ماذا يحدث عند <code>factory.get('foo')</code>؟</p>
  <button type="button" class="btn btn-secondary reveal-btn">أظهر الإجابة</button>
  <div class="answer">يُرفع <code>ValidationError</code> بكود <code>UNKNOWN_OPERATION</code>.</div>
</div>
'''

L07 = r'''
<header class="lesson-header">
  <p class="lesson-kicker">الدرس 07 · Strategy</p>
  <h1>نمط Strategy</h1>
  <p class="lesson-meta">نفس العقد <code>process(...)</code> — سلوكان مختلفان.</p>
</header>
<!--TOC-->

<h2 id="problem">المشكلة</h2>
<p>عمليات التكامل تختلف جذرياً (فاتورة كاملة مقابل مرتجع غير معرّف العقد) لكن نقطة الاستدعاء واحدة من الـ Facade.</p>

<h2 id="mental">النموذج الذهني</h2>
<p>Strategy = خوارزمية قابلة للاستبدال خلف واجهة مشتركة. هنا الواجهة <em>اتفاقية بايثونية</em> (duck typing): كلا الصنفين يعرّفان <code>process(self, payload, credential=None, correlation_id=None)</code> — بدون ABC إلزامي.</p>

<h2 id="invoice">InvoiceProcessingStrategy</h2>
<p>مسار كامل (الدرس 05). <code>OPERATION = 'invoice'</code>.</p>

<h2 id="refund">RefundProcessingStrategy</h2>
<p class="file-ref">application/strategies/refund_strategy.py</p>
<ul>
  <li>يكتب log بحالة <code>rejected</code> وكود <code>UNSUPPORTED_CONTRACT</code>.</li>
  <li>يرمي <code>UnsupportedContractError</code> (501).</li>
  <li>يملك <code>AthirRefundAdapter</code> كامتداد مستقبلي لكنه لا يعتمد على نجاح <code>adapt</code> قبل الرفض (يرفع الخطأ مباشرة بعد السجل؛ تعليق الكود يشير أن الـ adapter يرفع نفس الخطأ كنقطة توسعة).</li>
</ul>

<div class="callout warn">
  <p class="callout-title">لا تفترض اكتمال المرتجعات</p>
  <p>README يضع checklist لما يلزم لاحقاً: عقد payload، <code>adapt</code> حقيقي، استخدام <code>_reverse_moves()</code> → <code>out_refund</code>، مفتاح idempotency منفصل. <strong>هذا غير منفّذ الآن.</strong></p>
</div>

<div class="compare-grid">
  <div class="compare-card actual">
    <h3>مشترك</h3>
    <p><code>process</code> + استخدام credential/correlation/log</p>
  </div>
  <div class="compare-card theory">
    <h3>GoF صارم؟</h3>
    <p>لا توجد واجهة مجرّدة مشتركة في الكود؛ التشابه سلوكي. مناسب للتسمية التعليمية مع هذا التحفظ.</p>
  </div>
</div>

<div class="quiz">
  <h3>اختبر فهمك</h3>
  <p>هل يُنشئ مسار refund سجل <code>athir.processed.document</code> ناجح؟</p>
  <button type="button" class="btn btn-secondary reveal-btn">أظهر الإجابة</button>
  <div class="answer">لا. الاختبارات تتحقق من عدم وجود processed succeeded لعملية refund، والاستجابة 501.</div>
</div>
'''

L08 = r'''
<header class="lesson-header">
  <p class="lesson-kicker">الدرس 08 · Domain</p>
  <h1>طبقة Domain</h1>
  <p class="lesson-meta">قواعد وأخطاء مستقرة بلا ORM.</p>
</header>
<!--TOC-->

<h2 id="problem">المشكلة</h2>
<p>إن وُضعت قواعد مثل «صافي السطر = السعر − الخصم» داخل الـ gateway فقط، يصعب اختبارها وتعاد كتابتها.</p>

<h2 id="parts">محتويات <code>domain/</code></h2>
<table>
  <thead><tr><th>ملف</th><th>الدور</th></tr></thead>
  <tbody>
    <tr><td class="ltr"><code>canonical.py</code></td><td>dataclasses مجمّدة</td></tr>
    <tr><td class="ltr"><code>validators.py</code></td><td><code>validate_canonical_invoice</code></td></tr>
    <tr><td class="ltr"><code>exceptions.py</code></td><td>أخطاء بأكواد HTTP/machine codes</td></tr>
  </tbody>
</table>

<h2 id="validators">ماذا يتحقق الـ validator؟</h2>
<ul>
  <li>حقول رأس إلزامية + اتساق تواريخ الأسطر (<code>INCONSISTENT_LINE_DATES</code>).</li>
  <li>أسعار/خصومات غير سالبة؛ تطابق <code>net_price</code> مع <code>price - discount</code> ضمن <code>tolerance</code> وإلا <code>FinancialDiscrepancyError</code>.</li>
  <li>إلزام <code>tax_code_id</code> و <code>service_id</code> وبيانات الدفع إن وُجدت.</li>
</ul>

<h2 id="errors">شجرة الأخطاء</h2>
<table>
  <thead><tr><th>الصنف</th><th>code</th><th>http_status</th></tr></thead>
  <tbody>
    <tr><td><code>AuthenticationError</code></td><td>UNAUTHORIZED</td><td>401</td></tr>
    <tr><td><code>ValidationError</code></td><td>VALIDATION_ERROR</td><td>422</td></tr>
    <tr><td><code>UnsupportedContractError</code></td><td>UNSUPPORTED_CONTRACT</td><td>501</td></tr>
    <tr><td><code>UnresolvedMappingError</code></td><td>UNRESOLVED_MAPPING</td><td>422</td></tr>
    <tr><td><code>AmbiguousMappingError</code></td><td>AMBIGUOUS_MAPPING</td><td>422</td></tr>
    <tr><td><code>IdempotencyConflictError</code></td><td>IDEMPOTENCY_CONFLICT</td><td>409</td></tr>
    <tr><td><code>FinancialDiscrepancyError</code></td><td>FINANCIAL_DISCREPANCY</td><td>422</td></tr>
  </tbody>
</table>

<div class="callout actual">
  <p class="callout-title">ملاحظة</p>
  <p>كثير من الأخطاء تُمرَّر بـ <code>code=...</code> مخصّص عند الإنشاء (مثل <code>MISSING_MRN</code>) فيتجاوز الـ code الافتراضي للصنف.</p>
</div>

<div class="quiz">
  <h3>اختبر فهمك</h3>
  <p>هل Domain يستورد <code>odoo.models</code>؟</p>
  <button type="button" class="btn btn-secondary reveal-btn">أظهر الإجابة</button>
  <div class="answer">لا في الملفات الثلاثة — تعتمد على dataclasses وDecimal واستثناءات محلية فقط.</div>
</div>
'''

L09 = r'''
<header class="lesson-header">
  <p class="lesson-kicker">الدرس 09 · Gateways</p>
  <h1>Gateways</h1>
  <p class="lesson-meta">كيف يكتب المشروع إلى Odoo بأمان نسبي.</p>
</header>
<!--TOC-->

<h2 id="problem">المشكلة</h2>
<p>الـ ORM منتشر؛ إن دخلت تفاصيل <code>invoice_line_ids</code> في كل مكان يصعب ضبط سياسة draft-only.</p>

<h2 id="accounting">AccountingGateway — الأهم</h2>
<p class="file-ref">gateways/accounting_gateway.py</p>
<ul>
  <li><code>create_draft_customer_invoice(canonical, resolved)</code> يبني أوامر أسطر <code>(0,0,{...})</code> مع حقول تدقيق Athir.</li>
  <li><code>move_type='out_invoice'</code>، <code>ref</code> و <code>athir_invoice_id</code> = المعرّف الخارجي.</li>
  <li>بعد الإنشاء: يرفض أي حالة غير <code>draft</code>.</li>
  <li><code>_assert_financials</code>: إن وُجد <code>total_amount</code> يقارن <code>move.amount_total</code> ضمن السماحية.</li>
  <li><code>create_payment_traces</code>: يخزّن أثر الدفع؛ لا يسجّل <code>account.payment</code>.</li>
  <li>يحسب خصم Odoo كنسبة مئوية من مبلغ الخصم ÷ السعر.</li>
</ul>

<div class="mermaid">
flowchart TD
  R[resolved company/partner/lines] --> G[AccountingGateway]
  C[CanonicalInvoice] --> G
  G --> M[account.move out_invoice draft]
  G --> T[athir.invoice.payment.trace]
  G -->|mismatch totals| E[FinancialDiscrepancyError]
</div>

<h2 id="others">بوّابات أخرى</h2>
<table>
  <thead><tr><th>Gateway</th><th>السلوك الفعلي</th></tr></thead>
  <tbody>
    <tr><td><code>ProductGateway</code></td><td>تطبيع mapping إلى <code>product.product</code> (أو variant من template)</td></tr>
    <tr><td><code>CustomerGateway</code> / <code>CompanyGateway</code> / <code>TaxGateway</code> / <code>PaymentMethodGateway</code></td><td>wrappers رفيعة لـ <code>browse().exists()</code> — الاستخدام الأساسي للحل عبر Mappers</td></tr>
  </tbody>
</table>

<div class="callout theory">
  <p class="callout-title"><span class="badge theory">نظرية</span> Gateway Pattern</p>
  <p>في Fowler، Gateway يغلف وصولاً خارجياً. هنا «الخارج» هو Odoo ORM/Accounting من منظور طبقة التطبيق — تسمية مبرَّرة، مع ملاحظة أن بعض البوّابات رفيعة جداً.</p>
</div>

<div class="quiz">
  <h3>اختبر فهمك</h3>
  <p>أين تُخزَّن <code>pay_methods</code> في v1؟</p>
  <button type="button" class="btn btn-secondary reveal-btn">أظهر الإجابة</button>
  <div class="answer">في <code>athir.invoice.payment.trace</code> عبر <code>create_payment_traces</code> — ليس كتسيح دفع محاسبي.</div>
</div>
'''

L10 = r'''
<header class="lesson-header">
  <p class="lesson-kicker">الدرس 10 · Mappers</p>
  <h1>Mappers</h1>
  <p class="lesson-meta">من معرّف Athir إلى سجل Odoo — بدون تخمين.</p>
</header>
<!--TOC-->

<h2 id="problem">المشكلة</h2>
<p>Athir يتكلم بـ <code>service_id</code> و <code>tax_code_id</code>؛ Odoo يحتاج IDs داخلية. الربط الخاطئ = قيد محاسبي خاطئ.</p>

<h2 id="policy">سياسة v1</h2>
<p>من README والكود: <strong>missing أو ambiguous → reject. لا auto-create.</strong> الضرائب mapping فقط — تعليق صريح: never fuzzy-match <code>"15%"</code>.</p>

<h2 id="service">MappingService</h2>
<p class="file-ref">mappers/mapping_service.py · resolve</p>
<ul>
  <li>يبحث في <code>athir.external.mapping</code> بـ source/entity/external_id/active.</li>
  <li>إن وُجدت شركة: يفضّل السجلات الخاصة بالشركة عند التعارض.</li>
  <li>0 نتائج → <code>UnresolvedMappingError</code> (إن required).</li>
  <li>&gt;1 → <code>AmbiguousMappingError</code>.</li>
  <li>يستدعي <code>mapping.get_record()</code> ويتأكد من وجود الهدف.</li>
</ul>

<h2 id="special">مappers متخصصة</h2>
<table>
  <thead><tr><th>Mapper</th><th>المنطق الإضافي</th></tr></thead>
  <tbody>
    <tr><td><code>OrganizationMapper</code></td><td>entity <code>company</code>؛ إن فُقد يسمح بـ fallback فقط إذا <code>athir_allow_company_fallback</code></td></tr>
    <tr><td><code>CustomerMapper</code></td><td>mapping اختياري ثم بحث <code>athir_mrn</code> أو <code>athir_insurance_company_id</code></td></tr>
    <tr><td><code>ProductMapper</code> / <code>TaxMapper</code></td><td>required mapping</td></tr>
    <tr><td><code>PaymentMapper</code></td><td>افتراضياً <code>required=False</code> — الأثر يُحفظ حتى بدون ربط</td></tr>
  </tbody>
</table>

<p>أنواع <code>entity_type</code> في النموذج تشمل أيضاً branch/clinic/doctor/cashier/service_group للتدقيق الاختياري — الحل الإلزامي في مسار الفاتورة يركّز على company/customer/product/tax.</p>

<div class="quiz">
  <h3>اختبر فهمك</h3>
  <p>هل يمكن إنشاء منتج تلقائياً عند غياب mapping؟</p>
  <button type="button" class="btn btn-secondary reveal-btn">أظهر الإجابة</button>
  <div class="answer">لا. <code>ProductMapper.resolve</code> يستدعي mapping بـ <code>required=True</code> ويرفض عند الفقد.</div>
</div>
'''

L11 = r'''
<header class="lesson-header">
  <p class="lesson-kicker">الدرس 11 · Custom Models</p>
  <h1>نماذج Odoo المخصصة</h1>
  <p class="lesson-meta">ما الذي أضافه الـ addon إلى قاعدة البيانات؟</p>
</header>
<!--TOC-->

<h2 id="new">نماذج جديدة (_name)</h2>
<table>
  <thead><tr><th>النموذج</th><th>الغرض</th></tr></thead>
  <tbody>
    <tr><td class="ltr"><code>athir.api.credential</code></td><td>توكنات API (hash فقط) ونطاق شركة اختياري</td></tr>
    <tr><td class="ltr"><code>athir.external.mapping</code></td><td>ربط external_id → res_model/res_id</td></tr>
    <tr><td class="ltr"><code>athir.processed.document</code></td><td>Idempotency ledger</td></tr>
    <tr><td class="ltr"><code>athir.integration.log</code></td><td>سجل تشغيلي للطلبات</td></tr>
    <tr><td class="ltr"><code>athir.invoice.payment.trace</code></td><td>أثر طرق الدفع على الفاتورة</td></tr>
  </tbody>
</table>

<h2 id="inherit">امتدادات (_inherit)</h2>
<ul>
  <li><code>account.move</code> / <code>account.move.line</code>: حقول تدقيق Athir + UNIQUE على الفاتورة الخارجية لكل شركة.</li>
  <li><code>res.partner</code>: <code>athir_mrn</code> و <code>athir_insurance_company_id</code> مع UNIQUE.</li>
  <li><code>res.company</code> + <code>res.config.settings</code>: سماحية مالية، fallback، تخزين payload، وأعلام مستقبلية.</li>
</ul>

<h2 id="menu">القوائم</h2>
<p>من <code>views/athir_menu.xml</code>: جذر <strong>Athir</strong> → Configuration (Credentials, External Mappings) + Integration Logs + Processed Documents.</p>

<div class="quiz">
  <h3>اختبر فهمك</h3>
  <p>أين يُخزَّن التوكن الواضح؟</p>
  <button type="button" class="btn btn-secondary reveal-btn">أظهر الإجابة</button>
  <div class="answer">لا يُخزَّن. <code>action_generate_token</code> يعرض التوكن مرة واحدة ويحفظ <code>token_hash</code> فقط (SHA-256).</div>
</div>
'''

L12 = r'''
<header class="lesson-header">
  <p class="lesson-kicker">الدرس 12 · Odoo ORM</p>
  <h1>Odoo ORM ومفاهيم الإطار</h1>
  <p class="lesson-meta">فقط ما يستخدمه هذا المشروع فعلياً في Odoo 19.</p>
</header>
<!--TOC-->

<h2 id="problem">المشكلة</h2>
<p>متعلّم Odoo قد يخلط بين مفاهيم عامة وبين ما يحتاجه قراءة هذا الـ addon.</p>

<h2 id="used">مفاهيم مستخدمة هنا</h2>
<table>
  <thead><tr><th>المفهوم</th><th>أين يظهر</th></tr></thead>
  <tbody>
    <tr><td><code>http.Controller</code> + <code>@http.route</code></td><td>AthirController</td></tr>
    <tr><td><code>models.Model</code> / <code>_inherit</code></td><td>models/*</td></tr>
    <tr><td><code>models.Constraint</code> UNIQUE</td><td>processed, mapping, move, partner — أسلوب Odoo 19</td></tr>
    <tr><td><code>sudo()</code> على السجلات</td><td>كتابات التكامل بعد توكن موثوق</td></tr>
    <tr><td><code>env(su=True)</code></td><td><code>get_env_for_writes</code> — تعليق الكود: Odoo 19 no env.sudo()</td></tr>
    <tr><td><code>with_company</code></td><td>إنشاء الفاتورة في سياق الشركة المحلولة</td></tr>
    <tr><td><code>env.cr.savepoint()</code></td><td>عزل فشل الإنشاء/التسجيل</td></tr>
    <tr><td><code>cr.execute</code> SQL</td><td><code>pg_advisory_xact_lock</code> في idempotency</td></tr>
    <tr><td>Security XML + ACL CSV</td><td>groups privilege Athir User/Manager</td></tr>
  </tbody>
</table>

<div class="callout actual">
  <p class="callout-title">Odoo 19 note من الكود</p>
  <p>في <code>AthirApiCredential.get_env_for_writes</code>: يستخدم <code>base_env(su=True)</code> ثم اختيارياً <code>with_company</code> — مع تعليق صريح حول اختلاف واجهة sudo على الـ env.</p>
</div>

<div class="quiz">
  <h3>اختبر فهمك</h3>
  <p>هل الـ route يستخدم <code>type='json'</code>؟</p>
  <button type="button" class="btn btn-secondary reveal-btn">أظهر الإجابة</button>
  <div class="answer">لا — <code>type='http'</code> مع <code>request.make_json_response</code> للتحكم بكودات HTTP.</div>
</div>
'''

L13 = r'''
<header class="lesson-header">
  <p class="lesson-kicker">الدرس 13 · Auth &amp; Security</p>
  <h1>المصادقة والأمان</h1>
  <p class="lesson-meta">توكنات، مجموعات، وما يُخزَّن من بيانات حساسة.</p>
</header>
<!--TOC-->

<h2 id="http-auth">مصادقة الـ API</h2>
<div class="mermaid">
sequenceDiagram
  participant C as Client
  participant Ctrl as AthirController
  participant M as athir.api.credential
  C->>Ctrl: Authorization Bearer أو X-API-Key
  Ctrl->>M: extract_token_from_headers
  Ctrl->>M: authenticate_token
  M->>M: SHA-256 + hmac.compare_digest
  M-->>Ctrl: credential أو empty
</div>
<ul>
  <li>التوكن يُولَّد بـ <code>secrets.token_urlsafe(32)</code>.</li>
  <li>المقارنة ثابتة الزمن عبر <code>hmac.compare_digest</code>.</li>
  <li>يحدّث <code>last_used_at</code> عند النجاح.</li>
  <li>يتجاهل غير النشط أو <code>revoked</code>.</li>
</ul>

<h2 id="groups">الصلاحيات الداخلية</h2>
<p><code>security/athir_security.xml</code> يعرّف privilege «Athir Integration» مع مجموعتي User و Manager (Odoo 19 privilege model). ACL في CSV: المستخدم يقرأ؛ المدير كامل الصلاحيات على نماذج Athir. حقل <code>token_hash</code> و <code>raw_payload</code> مقيّدان لمجموعة المدير.</p>

<h2 id="payload">خصوصية البيانات</h2>
<p><code>athir_store_raw_payload</code> افتراضياً <strong>False</strong> لأن الحمولة قد تضم بيانات مرضى. عند التفعيل تُحفظ في السجل لمجموعة المدير فقط.</p>

<div class="callout warn">
  <p class="callout-title">حدود أمنية يجب فهمها</p>
  <p>الـ route عام؛ حماية السرّ تعتمد على قوة التوكن وسرية قناة HTTPS في النشر. لا يوجد rate limiting داخل هذا الـ addon.</p>
</div>

<div class="quiz">
  <h3>اختبر فهمك</h3>
  <p>لماذا <code>compare_digest</code> بدل <code>==</code>؟</p>
  <button type="button" class="btn btn-secondary reveal-btn">أظهر الإجابة</button>
  <div class="answer">لتقليل هجمات التوقيت عند مقارنة الـ hashes.</div>
</div>
'''

L14 = r'''
<header class="lesson-header">
  <p class="lesson-kicker">الدرس 14 · Idempotency</p>
  <h1>Idempotency والمعاملات</h1>
  <p class="lesson-meta">كيف لا تُضاعَف الفاتورة عند إعادة الإرسال؟</p>
</header>
<!--TOC-->

<h2 id="problem">المشكلة</h2>
<p>الشبكات تعيد المحاولة. بدون idempotency، نفس <code>invoice_id</code> قد ينشئ قيدين.</p>

<h2 id="mechanism">الآلية الفعلية</h2>
<ol>
  <li><code>pg_advisory_xact_lock(hashtextextended(...))</code> على مفتاح source/operation/external_id.</li>
  <li>قراءة <code>athir.processed.document</code>.</li>
  <li>succeeded + نفس hash → <code>replay</code> (يعيد بيانات الـ move).</li>
  <li>succeeded + hash مختلف → <code>conflict</code> → 409.</li>
  <li>failed أو لا يوجد → <code>proceed</code> (يُسمح بإعادة المحاولة بعد فشل).</li>
  <li>قيود UNIQUE على processed وعلى <code>(athir_source_system, athir_invoice_id, company_id)</code> في الحركة.</li>
</ol>

<div class="mermaid">
stateDiagram-v2
  [*] --> Lock: begin_or_replay
  Lock --> Proceed: no row or failed
  Lock --> Replay: succeeded + same hash
  Lock --> Conflict: succeeded + different hash
  Proceed --> Succeeded: mark_result succeeded
  Proceed --> Failed: mark_result failed
</div>

<table>
  <thead><tr><th>حالة سابقة</th><th>نفس hash</th><th>hash مختلف</th></tr></thead>
  <tbody>
    <tr><td>succeeded</td><td>already_processed</td><td>IDEMPOTENCY_CONFLICT</td></tr>
    <tr><td>failed</td><td>إعادة محاولة</td><td>إعادة محاولة</td></tr>
  </tbody>
</table>

<h2 id="savepoints">Savepoints</h2>
<p>نجاح الإنشاء داخل savepoint؛ تسجيل الفشل في processed/log داخل savepoints منفصلة حتى لا تمنع أخطاء ثانوية إعادة المحاولة.</p>

<div class="quiz">
  <h3>اختبر فهمك</h3>
  <p>ما مصدر الـ hash؟</p>
  <button type="button" class="btn btn-secondary reveal-btn">أظهر الإجابة</button>
  <div class="answer"><code>_payload_hash</code> في الـ adapter: SHA-256 لـ <code>json.dumps(payload, sort_keys=True, ...)</code>.</div>
</div>
'''

L15 = r'''
<header class="lesson-header">
  <p class="lesson-kicker">الدرس 15 · Accounting</p>
  <h1>تكامل محاسبة Odoo</h1>
  <p class="lesson-meta">ماذا يُكتب في دفتر الأستاذ — وماذا لا يُكتب.</p>
</header>
<!--TOC-->

<h2 id="policy">سياسة Draft-only</h2>
<div class="compare-grid">
  <div class="compare-card actual">
    <h3>يحدث</h3>
    <ul>
      <li>إنشاء <code>out_invoice</code> draft</li>
      <li>أسطر بـ product/tax/price/discount%</li>
      <li>مقارنة <code>amount_total</code> مع Athir</li>
      <li>Payment traces</li>
    </ul>
  </div>
  <div class="compare-card theory">
    <h3>لا يحدث في v1</h3>
    <ul>
      <li><code>action_post()</code></li>
      <li>تسجيل <code>account.payment</code></li>
      <li>استخدام فعلي لـ <code>athir_auto_post</code> / <code>athir_register_payments</code></li>
    </ul>
  </div>
</div>

<h2 id="transform">التحويل Athir → Move</h2>
<div class="mermaid">
flowchart LR
  price[Athir price] --> pu[price_unit]
  disc[discount_amount] --> pct[discount %]
  tax[mapped account.tax] --> tax_ids[tax_ids]
  total[total_amount] --> cmp[compare amount_total]
</div>

<h2 id="audit">حقول التدقيق</h2>
<p>على الحركة: مصدر، رقم فاتورة Athir، نوع الفاتورة، فرع/عيادة/أمين صندوق، MRN أو تأمين، payload hash. على الأسطر: خدمة، مجموعة، طبيب، ضريبة خارجية، مبالغ تأمين/نقد، وقت المعاملة.</p>

<div class="quiz">
  <h3>اختبر فهمك</h3>
  <p>ماذا يحدث إن اختلف إجمالي Odoo عن Athir بأكثر من السماحية؟</p>
  <button type="button" class="btn btn-secondary reveal-btn">أظهر الإجابة</button>
  <div class="answer">يُرفع <code>FinancialDiscrepancyError</code> ويتراجع الـ savepoint عن المسودة.</div>
</div>
'''

L16 = r'''
<header class="lesson-header">
  <p class="lesson-kicker">الدرس 16 · Patterns</p>
  <h1>أنماط التصميم والأساليب المعمارية</h1>
  <p class="lesson-meta">نسمّي فقط ما يدعمه التنفيذ.</p>
</header>
<!--TOC-->

<h2 id="gof">مقارنة GoF / أسلوبية</h2>
<table>
  <thead><tr><th>النمط</th><th>الدعم في الكود</th><th>تحفّظ</th></tr></thead>
  <tbody>
    <tr><td>Facade</td><td><code>IntegrationFacade</code></td><td>رفيع لكن مطابق للنية</td></tr>
    <tr><td>Simple Factory / Registry</td><td><code>ProcessorFactory</code></td><td>ليس Abstract Factory</td></tr>
    <tr><td>Strategy</td><td>Invoice/Refund strategies</td><td>بدون ABC رسمي</td></tr>
    <tr><td>Adapter</td><td><code>AthirInvoiceAdapter</code></td><td>واضح وقوي</td></tr>
    <tr><td>Gateway</td><td><code>AccountingGateway</code> وغيره</td><td>بعضها رفيع جداً</td></tr>
    <tr><td>Layered / ports-ish</td><td>مجلدات الفصل</td><td>ليست Hexagonal كاملة بالمنافذ المجردة</td></tr>
  </tbody>
</table>

<h2 id="not">ما لا ننسبه جزافاً</h2>
<ul>
  <li>لا Unit of Work منفصل عن معاملة Postgres/Odoo.</li>
  <li>لا Repository عام — الـ MappingService يقترب جزئياً لبحث mappings فقط.</li>
  <li>لا Event-driven / message bus داخل الـ addon.</li>
</ul>

<div class="quiz">
  <h3>اختبر فهمك</h3>
  <p>هل وجود مجلدات adapters/gateways يعني تلقائياً Clean Architecture كاملة؟</p>
  <button type="button" class="btn btn-secondary reveal-btn">أظهر الإجابة</button>
  <div class="answer">لا. هناك فصل مفيد، لكن الاعتماديات ليست كلها عبر interfaces، وطبقة التطبيق تعرف تفاصيل Odoo env.</div>
</div>
'''

L17 = r'''
<header class="lesson-header">
  <p class="lesson-kicker">الدرس 17 · Critical Review</p>
  <h1>مراجعة معمارية نقدية</h1>
  <p class="lesson-meta">Educational Architecture مقابل Pragmatic Odoo — مقارنة فقط بلا استبدال.</p>
</header>
<!--TOC-->

<h2 id="frame">إطار المقارنة</h2>
<p>هذا الدرس لا يقترح إعادة كتابة. يقيّم المعمارية الحالية متعددة الطبقات مقابل أسلوب Odoo الشائع (منطق أثقل داخل models + controller رفيع).</p>

<h2 id="dims">الأبعاد</h2>
<table>
  <thead><tr><th>البعد</th><th>المعمارية التعليمية الحالية</th><th>أسلوب Odoo عملي نموذجي</th></tr></thead>
  <tbody>
    <tr><td>التعقيد</td><td>ملفات/طبقات أكثر؛ منحنى أعلى للمبتدئ</td><td>أقل ملفات؛ منطق يتركّز في model methods</td></tr>
    <tr><td>القابلية للصيانة</td><td>حدود واضحة عند تغيّر عقد Athir (Adapter)</td><td>صيانة أسرع إن عرف الفريق ORM جيداً</td></tr>
    <tr><td>الاختبار</td><td>domain/adapter قابلان لاختبار بدون DB جزئياً؛ بقية الطبقات تُختبر بـ HttpCase/TransactionCase كما في <code>tests/</code></td><td>اختبارات Odoo تقليدية تلمس DB مبكراً</td></tr>
    <tr><td>الامتداد</td><td>Factory+Strategy تسهّل operation جديدة؛ Refund جاهز كهيكل فارغ</td><td>امتداد عبر override/inherit مألوف لأودو</td></tr>
    <tr><td>القراءة</td><td>ممتازة لمسار الفاتورة إن اتبعت الطبقات</td><td>أقل قفزاً بين الملفات لميزة صغيرة</td></tr>
    <tr><td>قيمة التعلّم</td><td>عالية: أنماط حقيقية + حدود تكامل</td><td>عالية لتعلّم إطار Odoo نفسه</td></tr>
    <tr><td>تكلفة التطوير</td><td>أعلى في البداية (boilerplate طبقات)</td><td>أقل للـ CRUD؛ أعلى عند تشابك عقد خارجي مع المحاسبة</td></tr>
  </tbody>
</table>

<h2 id="fit">متى تناسب الحالية؟</h2>
<ul>
  <li>عقد خارجي غير مستقر (Athir wire لم يُثبت بعد).</li>
  <li>حاجة لأكواد أخطاء مستقرة وidempotency صارم.</li>
  <li>فريق يريد عزل المحاسبة draft-only عن تفاصيل JSON.</li>
</ul>

<h2 id="fit2">متى قد يُفضَّل أسلوب أودو أنحف؟</h2>
<ul>
  <li>تكامل داخلي صغير بحقول قليلة وفريق Odoo فقط.</li>
  <li>لا حاجة لتعليم الأنماط أو لاستبدال الطرف الخارجي لاحقاً.</li>
</ul>

<div class="callout actual">
  <p class="callout-title">خلاصة نقدية من الكود كما هو</p>
  <p>المعمارية تبرّر نفسها في هذا المستودع بسبب حدود Athir↔Canonical↔Accounting ووجود اختبارات لكل محور (auth, mapping, idempotency, accounting, refund rejection). الثمن: طبقات إضافية وبوّابات رفيعة قد تبدو مبالغاً فيها لو نُقلت حرفياً لكل ميزة Odoo عادية. Refund يوضح صدقاً هندسياً: الهيكل موجود، العقد غير موجود، لذلك 501 أفضل من تخمين.</p>
</div>

<div class="quiz">
  <h3>اختبر فهمك</h3>
  <p>هل المراجعة تطلب استبدال الطبقات بنماذج فقط؟</p>
  <button type="button" class="btn btn-secondary reveal-btn">أظهر الإجابة</button>
  <div class="answer">لا. الدرس مقارنة تعليمية فقط حسب متطلبات الدليل — بلا تصميم بديل للتنفيذ.</div>
</div>
'''

# Index and extras
INDEX = r'''
<section class="hero">
  <p class="lesson-kicker">Odoo 19 · bh_athir_integration</p>
  <h1>دليل تعلّم تفاعلي لتكامل Athir</h1>
  <p class="lead">شرح بالمصري الميسّط للمفاهيم، مع الإبقاء على المصطلحات التقنية وأسماء الملفات والأصناف بالإنجليزية — مبني من الكود الفعلي فقط.</p>
  <div class="hero-actions">
    <a class="btn btn-primary" href="lessons/01-business-overview.html">ابدأ من الدرس 1</a>
    <a class="btn btn-secondary" href="checklist.html">قائمة التعلّم</a>
    <a class="btn btn-secondary" href="glossary.html">القاموس</a>
    <button type="button" class="btn btn-secondary" data-open-search>بحث سريع (Ctrl+K)</button>
  </div>
</section>

<div class="card-grid">
  <div class="stat-card"><h3>17 درساً</h3><p>من نظرة العمل حتى المراجعة النقدية للمعمارية.</p></div>
  <div class="stat-card"><h3>من الكود فقط</h3><p>لا اختراع لمسارات غير موجودة — المرتجعات معلَّمة كغير مكتملة.</p></div>
  <div class="stat-card"><h3>تتبع تقدّمك</h3><p>localStorage للإنجاز والسمة؛ ابحث وصفِّ الدروس.</p></div>
</div>

<h2 id="how">كيف تستخدم الدليل؟</h2>
<ol>
  <li>افتح هذا الملف في المتصفح (<code>index.html</code>).</li>
  <li>اتبع الدروس بالترتيب؛ علّم كل درس كمكتمل.</li>
  <li>استخدم الفهارس والقاموس عند الرجوع السريع.</li>
  <li>للرسوم والتظليل: يُفضّل اتصال إنترنت (CDN).</li>
</ol>

<div class="callout warn">
  <p class="callout-title">مهم</p>
  <p>هذا المجلد تعليمي مستقل تحت <code>bh_athir_learning_guide/</code>. ملفات الـ addon الأصلية لم تُعدَّل لبناء الدليل.</p>
</div>

<h2 id="map">خريطة سريعة</h2>
<div class="mermaid">
flowchart LR
  A[HTTP Controller] --> B[Facade / Factory]
  B --> C[Strategy]
  C --> D[Adapter + Domain]
  C --> E[Mappers]
  C --> F[Gateways]
  F --> G[Odoo Models]
</div>

<h2 id="lessons">قائمة الدروس</h2>
<ol id="lesson-index-static">
  <li><a href="lessons/01-business-overview.html">نظرة عامة على العمل</a></li>
  <li><a href="lessons/02-architecture-overview.html">نظرة عامة على المعمارية</a></li>
  <li><a href="lessons/03-http-request-flow.html">مسار تنفيذ طلب HTTP</a></li>
  <li><a href="lessons/04-adapters-canonical.html">Adapters و Canonical</a></li>
  <li><a href="lessons/05-application-services.html">طبقة التطبيق</a></li>
  <li><a href="lessons/06-factory-facade.html">Factory و Facade</a></li>
  <li><a href="lessons/07-strategy-pattern.html">Strategy</a></li>
  <li><a href="lessons/08-domain-layer.html">Domain</a></li>
  <li><a href="lessons/09-gateways.html">Gateways</a></li>
  <li><a href="lessons/10-mappers.html">Mappers</a></li>
  <li><a href="lessons/11-custom-odoo-models.html">نماذج Odoo المخصصة</a></li>
  <li><a href="lessons/12-odoo-orm-concepts.html">Odoo ORM</a></li>
  <li><a href="lessons/13-authentication-security.html">المصادقة والأمان</a></li>
  <li><a href="lessons/14-idempotency-transactions.html">Idempotency</a></li>
  <li><a href="lessons/15-odoo-accounting.html">المحاسبة</a></li>
  <li><a href="lessons/16-design-patterns.html">أنماط التصميم</a></li>
  <li><a href="lessons/17-architecture-review.html">مراجعة معمارية نقدية</a></li>
</ol>
'''

GLOSSARY = r'''
<header class="lesson-header">
  <p class="lesson-kicker">مرجع</p>
  <h1>قاموس المصطلحات</h1>
  <p class="lesson-meta">عربي للتوضيح · المصطلح التقني يبقى إنجليزي.</p>
</header>
<table>
  <thead><tr><th>المصطلح</th><th>المعنى في هذا المشروع</th></tr></thead>
  <tbody>
    <tr><td class="ltr">Canonical</td><td>شكل داخلي ثابت بعد الـ Adapter وقبل الـ ORM</td></tr>
    <tr><td class="ltr">Adapter</td><td>ترجمة JSON Athir → Canonical</td></tr>
    <tr><td class="ltr">Facade</td><td><code>IntegrationFacade</code> مدخل التطبيق</td></tr>
    <tr><td class="ltr">Factory</td><td><code>ProcessorFactory</code> يختار الاستراتيجية</td></tr>
    <tr><td class="ltr">Strategy</td><td>خوارزمية process لكل operation</td></tr>
    <tr><td class="ltr">Gateway</td><td>غلاف وصول لـ ORM/المحاسبة</td></tr>
    <tr><td class="ltr">Mapper</td><td>حل external id → سجل Odoo</td></tr>
    <tr><td class="ltr">Idempotency</td><td>إعادة نفس الطلب لا تُنشئ ناتجاً مكرراً خاطئاً</td></tr>
    <tr><td class="ltr">draft</td><td>حالة فاتورة غير مرحّلة</td></tr>
    <tr><td class="ltr">out_invoice</td><td>فاتورة عميل في account.move</td></tr>
    <tr><td class="ltr">B2C / B2B</td><td>مريض عبر MRN / شركة تأمين</td></tr>
    <tr><td class="ltr">correlation_id</td><td>معرّف لتتبع الطلب عبر السجلات</td></tr>
    <tr><td class="ltr">UNSUPPORTED_CONTRACT</td><td>عقد المرتجع غير مدعوم (501)</td></tr>
    <tr><td class="ltr">savepoint</td><td>نقطة حفظ جزئية داخل معاملة Postgres</td></tr>
    <tr><td class="ltr">advisory lock</td><td>قفل منطقي عبر pg_advisory_xact_lock</td></tr>
  </tbody>
</table>
'''

FILES_INDEX = r'''
<header class="lesson-header">
  <p class="lesson-kicker">مرجع</p>
  <h1>فهرس الملفات</h1>
  <p class="lesson-meta">مسارات نسبية من جذر الـ addon <code>bh_athir_integration/</code>.</p>
</header>
<table>
  <thead><tr><th>الملف</th><th>الدور</th></tr></thead>
  <tbody>
    <tr><td class="ltr"><code>__manifest__.py</code></td><td>تعريف الوحدة Odoo 19</td></tr>
    <tr><td class="ltr"><code>controllers/athir_controller.py</code></td><td>HTTP endpoints</td></tr>
    <tr><td class="ltr"><code>application/integration_facade.py</code></td><td>Facade</td></tr>
    <tr><td class="ltr"><code>application/processor_factory.py</code></td><td>Factory</td></tr>
    <tr><td class="ltr"><code>application/strategies/invoice_strategy.py</code></td><td>Use case الفاتورة</td></tr>
    <tr><td class="ltr"><code>application/strategies/refund_strategy.py</code></td><td>رفض المرتجع</td></tr>
    <tr><td class="ltr"><code>adapters/athir_invoice_adapter.py</code></td><td>JSON → Canonical</td></tr>
    <tr><td class="ltr"><code>adapters/athir_refund_adapter.py</code></td><td>امتداد غير مفعّل</td></tr>
    <tr><td class="ltr"><code>domain/canonical.py</code></td><td>dataclasses</td></tr>
    <tr><td class="ltr"><code>domain/validators.py</code></td><td>تحقق المجال</td></tr>
    <tr><td class="ltr"><code>domain/exceptions.py</code></td><td>أخطاء بأكواد ثابتة</td></tr>
    <tr><td class="ltr"><code>mappers/*.py</code></td><td>حل الكيانات</td></tr>
    <tr><td class="ltr"><code>gateways/*.py</code></td><td>بوّابات ORM</td></tr>
    <tr><td class="ltr"><code>models/*.py</code></td><td>نماذج وامتدادات</td></tr>
    <tr><td class="ltr"><code>security/*</code></td><td>مجموعات و ACL</td></tr>
    <tr><td class="ltr"><code>views/*</code></td><td>واجهات وقوائم</td></tr>
    <tr><td class="ltr"><code>tests/*</code></td><td>اختبارات التكامل</td></tr>
  </tbody>
</table>
'''

CLASSES_INDEX = r'''
<header class="lesson-header">
  <p class="lesson-kicker">مرجع</p>
  <h1>فهرس الأصناف والدوال</h1>
</header>
<table>
  <thead><tr><th>الاسم</th><th>الملف</th><th>ملاحظات</th></tr></thead>
  <tbody>
    <tr><td class="ltr"><code>AthirController._handle</code></td><td>controllers/athir_controller.py</td><td>دورة الطلب كاملة</td></tr>
    <tr><td class="ltr"><code>AthirController.create_invoice</code></td><td>نفسه</td><td>POST invoices</td></tr>
    <tr><td class="ltr"><code>AthirController.create_refund</code></td><td>نفسه</td><td>POST refunds → 501</td></tr>
    <tr><td class="ltr"><code>IntegrationFacade.process</code></td><td>application/integration_facade.py</td><td>مدخل التطبيق</td></tr>
    <tr><td class="ltr"><code>ProcessorFactory.get</code></td><td>processor_factory.py</td><td>registry</td></tr>
    <tr><td class="ltr"><code>InvoiceProcessingStrategy.process</code></td><td>invoice_strategy.py</td><td>التنسيق</td></tr>
    <tr><td class="ltr"><code>RefundProcessingStrategy.process</code></td><td>refund_strategy.py</td><td>رفض</td></tr>
    <tr><td class="ltr"><code>AthirInvoiceAdapter.adapt</code></td><td>athir_invoice_adapter.py</td><td>ترجمة</td></tr>
    <tr><td class="ltr"><code>validate_canonical_invoice</code></td><td>domain/validators.py</td><td>قواعد</td></tr>
    <tr><td class="ltr"><code>MappingService.resolve</code></td><td>mapping_service.py</td><td>بحث mapping</td></tr>
    <tr><td class="ltr"><code>CustomerMapper.resolve</code></td><td>customer_mapper.py</td><td>B2C/B2B</td></tr>
    <tr><td class="ltr"><code>OrganizationMapper.resolve</code></td><td>organization_mapper.py</td><td>شركة</td></tr>
    <tr><td class="ltr"><code>AccountingGateway.create_draft_customer_invoice</code></td><td>accounting_gateway.py</td><td>إنشاء المسودة</td></tr>
    <tr><td class="ltr"><code>AthirProcessedDocument.begin_or_replay</code></td><td>athir_processed_document.py</td><td>idempotency</td></tr>
    <tr><td class="ltr"><code>AthirApiCredential.authenticate_token</code></td><td>athir_api_credential.py</td><td>مصادقة</td></tr>
  </tbody>
</table>
'''

CHECKLIST = r'''
<header class="lesson-header">
  <p class="lesson-kicker">مرجع</p>
  <h1>قائمة التعلّم</h1>
  <p class="lesson-meta">علّم العناصر بعد أن تتأكد أنك تستطيع شرحها من الكود.</p>
</header>
<ul style="list-style:none;padding:0">
  <li class="complete-row"><input type="checkbox" data-checklist-item="c1"><label>أحدّد نطاق v1: draft invoices فقط</label></li>
  <li class="complete-row"><input type="checkbox" data-checklist-item="c2"><label>أرسم الطبقات من المجلدات الفعلية</label></li>
  <li class="complete-row"><input type="checkbox" data-checklist-item="c3"><label>أتتبع POST invoices من Controller إلى Move</label></li>
  <li class="complete-row"><input type="checkbox" data-checklist-item="c4"><label>أشرح دور Canonical مقابل Athir JSON</label></li>
  <li class="complete-row"><input type="checkbox" data-checklist-item="c5"><label>أفرّق Facade و Factory و Strategy كما في الكود</label></li>
  <li class="complete-row"><input type="checkbox" data-checklist-item="c6"><label>أشرح لماذا Refund يعيد 501</label></li>
  <li class="complete-row"><input type="checkbox" data-checklist-item="c7"><label>أصف سياسة لا-auto-create في Mappers</label></li>
  <li class="complete-row"><input type="checkbox" data-checklist-item="c8"><label>أشرح idempotency: lock + hash + UNIQUE</label></li>
  <li class="complete-row"><input type="checkbox" data-checklist-item="c9"><label>أوضح أن payment traces ≠ تسجيل دفع</label></li>
  <li class="complete-row"><input type="checkbox" data-checklist-item="c10"><label>أناقش مقايضة الطبقات مقابل أسلوب Odoo العملي</label></li>
</ul>
'''


def main():
    lessons = [
        ("01", "01-business-overview.html", "نظرة عامة على العمل", L01),
        ("02", "02-architecture-overview.html", "نظرة عامة على المعمارية", L02),
        ("03", "03-http-request-flow.html", "مسار تنفيذ طلب HTTP الحقيقي", L03),
        ("04", "04-adapters-canonical.html", "Adapters والنموذج Canonical", L04),
        ("05", "05-application-services.html", "طبقة التطبيق والخدمات", L05),
        ("06", "06-factory-facade.html", "Factory و Facade", L06),
        ("07", "07-strategy-pattern.html", "نمط Strategy", L07),
        ("08", "08-domain-layer.html", "طبقة Domain", L08),
        ("09", "09-gateways.html", "Gateways", L09),
        ("10", "10-mappers.html", "Mappers", L10),
        ("11", "11-custom-odoo-models.html", "نماذج Odoo المخصصة", L11),
        ("12", "12-odoo-orm-concepts.html", "Odoo ORM ومفاهيم الإطار", L12),
        ("13", "13-authentication-security.html", "المصادقة والأمان", L13),
        ("14", "14-idempotency-transactions.html", "Idempotency والمعاملات", L14),
        ("15", "15-odoo-accounting.html", "تكامل محاسبة Odoo", L15),
        ("16", "16-design-patterns.html", "أنماط التصميم والأساليب المعمارية", L16),
        ("17", "17-architecture-review.html", "مراجعة معمارية نقدية", L17),
    ]
    for lid, fname, title, body in lessons:
        page(title=title, body=body, lesson_id=lid, filename=fname, in_lessons=True)

    page(title="Athir Learning Guide", body=INDEX, filename="index.html", page_type="home")
    page(title="قاموس المصطلحات", body=GLOSSARY, filename="glossary.html")
    page(title="فهرس الملفات", body=FILES_INDEX, filename="index-files.html")
    page(title="فهرس الأصناف والدوال", body=CLASSES_INDEX, filename="index-classes.html")
    page(title="قائمة التعلّم", body=CHECKLIST, filename="checklist.html")


if __name__ == "__main__":
    main()
