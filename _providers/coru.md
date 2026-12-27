---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://coru.com
- group: company
  title: ''
  type: Blog
  url: https://coru.com/recursos/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coru.com/terminos-y-condiciones/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coru.com/aviso-de-privacidad/
- group: auth
  href: https://artifacts.apis.io/coru/security/coru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coru-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/coru/terms/coru-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coru-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coru/privacy/coru-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coru-privacy-policy.yml
created: '2026-07-17'
description: Coru is an enterprise-grade AI company transforming financial services across Latin America with conversational AI agents. Its "Adi" platform lets banks, fintechs, and insurers build and customize agentic workflows for digital loan origination, 24/7 customer service, collections management, insurance quoting, claims handling, and commission reconciliation across web, app, and WhatsApp channels in Spanish, Portuguese, and English, with multimodal input (text, voice, audio, documents) and OCR-based document capture. Coru serves financial institutions including Bradesco, Banorte, and Neon, and is backed by QED Investors. Coru markets a hosted, enterprise agent product and does not currently publish a public developer API, documentation portal, or SDKs.
image: https://coru.com/wp-content/uploads/2026/03/isologo-transp-hero-mejorado-2.png
layout: provider
modified: '2026-07-18'
name: Coru
nav: Providers
network: true
overview: 'Coru is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Artificial Intelligence, Conversational AI, and Financial Services.


  Coru''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 11.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coru/coru-2026-07-25T210447.png
security:
- kind: domain-security
  name: Coru Domain Security
  slug: coru-domain-security
  summary_line: TLSv1.3 · DMARC
slug: coru
tags:
- Company
- Fintech
- Artificial Intelligence
- Conversational AI
- Financial Services
- Latin America
- Agents
- Lending
website: https://coru.com
---
