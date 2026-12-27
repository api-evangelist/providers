---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for generating, stamping, downloading, and cancelling CFDI 4.0 electronic invoices, payroll receipts, payment complements, and related Mexican tax documents, plus management of clients, produ
  name: Facturama API
  slug: facturama-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://facturama.mx/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://facturama.mx/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://facturama.mx
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apisandbox.facturama.mx/Docs
- group: docs
  title: ''
  type: Documentation
  url: https://apisandbox.facturama.mx/Docs
- group: docs
  title: ''
  type: APIReference
  url: https://apisandbox.facturama.mx/Docs
- group: start
  title: ''
  type: GettingStarted
  url: https://apisandbox.facturama.mx/guias
- group: operate
  title: ''
  type: Support
  url: https://soporte.facturama.mx/hc/es-mx
- group: company
  title: ''
  type: Blog
  url: https://facturama.mx/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Facturama
- group: commercial
  title: ''
  type: Pricing
  url: https://facturama.mx/api-facturacion-electronica
- group: start
  title: ''
  type: SignUp
  url: https://app.facturama.mx/web/registro
- group: start
  title: ''
  type: Login
  url: https://dev.facturama.mx/api/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdnfacturama.azureedge.net/content/docs/Facturama-terminos-y-condiciones-del-servicio.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdnfacturama.azureedge.net/content/docs/Aviso-De-Privacidad.pdf
- group: build
  title: ''
  type: Postman
  url: https://github.com/Facturama/facturama-postman-sdk
- group: build
  href: https://artifacts.apis.io/facturama/packages/facturama-packages.yml
  title: ''
  type: Packages
  url: packages/facturama-packages.yml
- group: build
  href: https://artifacts.apis.io/facturama/packages/facturama-packages.yml
  title: ''
  type: SDKs
  url: packages/facturama-packages.yml
- group: auth
  href: https://artifacts.apis.io/facturama/authentication/facturama-authentication.yml
  title: ''
  type: Authentication
  url: authentication/facturama-authentication.yml
- group: start
  href: https://artifacts.apis.io/facturama/sandbox/facturama-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/facturama-sandbox.yml
- group: design
  href: https://artifacts.apis.io/facturama/conventions/facturama-conventions.yml
  title: ''
  type: Conventions
  url: conventions/facturama-conventions.yml
- group: design
  href: https://artifacts.apis.io/facturama/conformance/facturama-conformance.yml
  title: ''
  type: Conformance
  url: conformance/facturama-conformance.yml
- group: agent
  href: https://artifacts.apis.io/facturama/llms/facturama-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/facturama-llms.txt
- group: auth
  href: https://artifacts.apis.io/facturama/security/facturama-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facturama-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/facturama/terms/facturama-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/facturama-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/facturama/privacy/facturama-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/facturama-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/facturama/eligibility/facturama-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/facturama-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/facturama/ai-preferences/facturama-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/facturama-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/facturama/data-license/facturama-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/facturama-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://facturama.mx/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://facturama.mx/.well-known/skills/index.json
created: '2026-07-17'
description: 'Facturama is a cloud-based Mexican electronic invoicing (CFDI) platform that lets businesses generate, stamp, download, and cancel digital tax receipts (Comprobante Fiscal Digital por Internet) through a REST API. It serves 55,000+ clients — mostly SMEs and startups — and exposes two API products: API Web (single issuer, tied to a Facturama account) and API Multiemisor (multi-issuer, for platforms that invoice on behalf of many taxpayers). The API supports CFDI 4.0 invoices, payroll receipts (nómina), payment complements (complemento de pago), credit notes, Carta Porte (cargo/transport), foreign trade (comercio exterior), and donation receipts, plus management of clients, products/services, branch offices, series, and SAT catalogs (postal codes, currencies, payment methods, tax regimes). Authentication is HTTP Basic. A sandbox environment and 15 free test invoices during a 30-day trial are available, along with first-party SDKs for PHP, Java, .NET, Node.js, JavaScript, Python,
  and Ruby and a public Postman collection.'
image: https://facturama.mx/img/home/plataforma-facturama.webp
layout: provider
modified: '2026-10-06'
name: Facturama
nav: Providers
network: true
overview: 'Facturama is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Invoicing, CFDI, Mexico, and Tax Compliance.


  Facturama''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 24 more developer resources.'
random_paper: 28
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 18.8
      score: 19.8
      weight: 0.15
    base: 35.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.7
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 76.0
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 35.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/facturama/facturama-2026-07-25T214144.png
security:
- kind: authentication
  name: Facturama Authentication
  slug: facturama-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Facturama Domain Security
  slug: facturama-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: facturama
tags:
- Company
- E-Invoicing
- CFDI
- Mexico
- Tax Compliance
- SAT
- Billing
- Payroll
- Finance
- REST API
website: https://facturama.mx
---
