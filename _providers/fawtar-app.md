---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 0
  name: فوتّر Agentic Access
  operation_count: 121
  slug: fawtar-app-agentic-access
  summary_line: 121 operations · 65 acting
api_count: 1
apis:
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: شجرة الحسابات وأنواعها.
  name: فوتّر Accounts API
  slug: fawtar-app-accounts-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: سجل الأصول وإهلاكها.
  name: فوتّر Assets API
  slug: fawtar-app-assets-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: سداد فواتير الموردين.
  name: فوتّر Bill Payments API
  slug: fawtar-app-bill-payments-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: فواتير الموردين ببنودها.
  name: فوتّر Bills API
  slug: fawtar-app-bills-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: تصنيفات المنتجات.
  name: فوتّر Categories API
  slug: fawtar-app-categories-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: تصحيح فاتورة صادرة بالخصم.
  name: فوتّر Credit Notes API
  slug: fawtar-app-credit-notes-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: The Credits API from فوتّر — 2 operation(s) for credits.
  name: فوتّر Credits API
  slug: fawtar-app-credits-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: بيانات العملاء وأرقامهم الضريبية والعنوان الوطني.
  name: فوتّر Customers API
  slug: fawtar-app-customers-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: تصحيح فاتورة صادرة بالزيادة.
  name: فوتّر Debit Notes API
  slug: fawtar-app-debit-notes-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: بيانات الموظفين ورواتبهم وبدلاتهم.
  name: فوتّر Employees API
  slug: fawtar-app-employees-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: المستودعات والفروع.
  name: فوتّر Inventories API
  slug: fawtar-app-inventories-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: زيادة أو إنقاص كمية بسبب جرد أو تلف.
  name: فوتّر Inventory Adjustments API
  slug: fawtar-app-inventory-adjustments-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: الكميات المتاحة لكل منتج في كل مستودع.
  name: فوتّر Inventory Levels API
  slug: fawtar-app-inventory-levels-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: نقل كمية بين مستودعين.
  name: فوتّر Inventory Transfers API
  slug: fawtar-app-inventory-transfers-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: تسجيل دفعة على فاتورة.
  name: فوتّر Invoice Payments API
  slug: fawtar-app-invoice-payments-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: إصدار الفواتير الضريبية وقراءتها.
  name: فوتّر Invoices API
  slug: fawtar-app-invoices-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: القيود المرحّلة إلى دفتر الأستاذ.
  name: فوتّر Journal Entries API
  slug: fawtar-app-journal-entries-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: طلبات المتجر قبل الفوترة.
  name: فوتّر Orders API
  slug: fawtar-app-orders-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: The Orgs API from فوتّر — 2 operation(s) for orgs.
  name: فوتّر Orgs API
  slug: fawtar-app-orgs-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: المسيّرات الشهرية وإجمالياتها.
  name: فوتّر Payroll Runs API
  slug: fawtar-app-payroll-runs-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: قسيمة كل موظف داخل المسيّر.
  name: فوتّر Payslips API
  slug: fawtar-app-payslips-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: طلبات نقاط البيع المفتوحة والمحصّلة.
  name: فوتّر Pos Orders API
  slug: fawtar-app-pos-orders-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: طاولات صالة المطعم.
  name: فوتّر Pos Tables API
  slug: fawtar-app-pos-tables-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: وحدات بيع المنتجات.
  name: فوتّر Product Unit Types API
  slug: fawtar-app-product-unit-types-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: المنتجات والخدمات وأسعارها.
  name: فوتّر Products API
  slug: fawtar-app-products-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: عروض الأسعار قبل تحوّلها إلى فواتير.
  name: فوتّر Quotes API
  slug: fawtar-app-quotes-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: الدفعات نفسها بصيغة سند القبض.
  name: فوتّر Receipts API
  slug: fawtar-app-receipts-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: جدولة القيود التي تتكرر كل فترة.
  name: فوتّر Recurring Journals API
  slug: fawtar-app-recurring-journals-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: The Sandbox Keys API from فوتّر — 1 operation(s) for sandbox keys.
  name: فوتّر Sandbox Keys API
  slug: fawtar-app-sandbox-keys-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: مصروف بمبلغ واحد دون بنود.
  name: فوتّر Simple Bills API
  slug: fawtar-app-simple-bills-api
- baseURL: https://fawtar.app
  baseurl_source: declared
  description: بيانات الموردين.
  name: فوتّر Vendors API
  slug: fawtar-app-vendors-api
artifact_total: 41
asyncapis:
- description: ''
  name: Fawtar App Webhooks
  slug: fawtar-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/fawtar-app/capabilities/fawtar-app-capability-edges.yml
  title: فوتّر Business Capability Map
  type: CapabilityMap
  url: capabilities/fawtar-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fawtar-app/agentic-access/fawtar-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fawtar-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fawtar-app/plans/fawtar-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fawtar-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fawtar-app/rules/fawtar-app-rules.yml
  title: ''
  type: Spectral
  url: rules/fawtar-app-rules.yml
- group: design
  href: https://artifacts.apis.io/fawtar-app/json-ld/fawtar-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fawtar-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/fawtar-app/vocabulary/fawtar-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fawtar-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fawtar-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fawtar-app/asyncapi/fawtar-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fawtar-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fawtar-app/data-model/fawtar-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fawtar-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fawtar-app/changelog/fawtar-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fawtar-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/fawtar-app/conventions/fawtar-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fawtar-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/fawtar-app/conventions/fawtar-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fawtar-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/fawtar-app/errors/fawtar-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fawtar-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fawtar-app/conformance/fawtar-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fawtar-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fawtar-app/llms/fawtar-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fawtar-app-llms.txt
- group: build
  href: https://artifacts.apis.io/fawtar-app/mcp/fawtar-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fawtar-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fawtar-app/mcp/fawtar-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fawtar-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fawtar-app/well-known/fawtar-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fawtar-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/fawtar-app/hosts/fawtar-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fawtar-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/fawtar-app/vendors/fawtar-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fawtar-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fawtar.app/terms
- group: auth
  title: ''
  type: Security
  url: https://fawtar.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fawtar.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://fawtar.app/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://fawtar.app/press
- group: start
  title: ''
  type: Login
  url: https://fawtar.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://fawtar.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://fawtar.app/blog
- group: docs
  title: ''
  type: APIReference
  url: https://fawtar.app/docs/api
- group: auth
  href: https://artifacts.apis.io/fawtar-app/authentication/fawtar-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fawtar-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fawtar-app/security/fawtar-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fawtar-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fawtar.app/
created: '2026-11-07'
description: Fawtar (فوتّر) provides a free, cloud‑based invoicing platform for Saudi businesses, offering both simple and tax‑compliant invoices with QR code generation. Users can create, download, and email PDF invoices without a credit card, and the service includes supplier management, expense tracking, and integration hooks for payments and accounting.
image: https://fawtar.app/opengraph-image?0a869e66028cf3e2
jsonld:
- class_count: 2
  name: Fawtar App Context
  property_count: 6
  slug: fawtar-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at fawtar.app requiring an API key.
  name: فوتّر MCP Server
  slug: fawtar-app-mcp-yml
modified: '2026-11-07'
name: فوتّر
nav: Providers
network: true
overview: 'فوتّر publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Accounts API, Assets API, Bill Payments API, and 28 more. Tagged areas include Company, Billing, Invoicing, Saudi Arabia, and QR.


  The فوتّر catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  فوتّر''s developer surface includes changelog, pricing, engineering blog, API reference, authentication, and 27 more developer resources.'
plans:
- name: فوتّر Plans Pricing
  plan_count: 3
  slug: fawtar-app-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: فوتّر API Rules
  rule_count: 65
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 14
  slug: fawtar-app-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.42
  coverage:
    artifact_dirs: 25
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.8
    developer_ergonomics: 22.7
    discoverability: 76.7
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 48.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 31
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: فوتّر Authentication
  slug: fawtar-app-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: فوتّر Domain Security
  slug: fawtar-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: fawtar-app-download-invoice-pdf
  slug: fawtar-app-download-invoice-pdf
  url: https://artifacts.apis.io/fawtar-app/skills/fawtar-app-download-invoice-pdf.md
- name: fawtar-app-manage-accounts
  slug: fawtar-app-manage-accounts
  url: https://artifacts.apis.io/fawtar-app/skills/fawtar-app-manage-accounts.md
slug: fawtar-app
tags:
- Company
- Billing
- Invoicing
- Saudi Arabia
- QR
website: https://fawtar.app/
---
