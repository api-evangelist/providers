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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/kayum/security/kayum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kayum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kayum.mx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kayum.mx/aviso-privacidad/
- group: operate
  title: ''
  type: Support
  url: https://kayum.mx/contacto/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kayum-expertos-en-seguros/
- group: other
  href: https://artifacts.apis.io/kayum/privacy/kayum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kayum-privacy-policy.yml
created: '2026-07-17'
description: 'Kayum (KAYUM, S.A.P.I. de C.V.) is a Mexico City-based insurance data-analytics and software company serving the Mexican insurance market. It gives insurers exclusive, continuously updated market intelligence and actionable analysis: monthly price panels for GMM (major-medical), Life, and Auto lines backed by data from more than ten leading insurers, competitive pricing models, a quotation-processing tool (Claveteador) that compresses quote data preparation from days to minutes, customer-facing quoting platforms (Cotizadores) processing over 100,000 auto quotes a month, and compliance/document verification tooling (Suite 492 / ID Documental). Backed by 500 Global. The company publishes a marketing website but no public developer API, SDK, or documentation surface at this time.'
image: https://kayum.mx/wp-content/uploads/2025/08/LogoKayumTxt.svg
layout: provider
modified: '2026-07-19'
name: Kayum
nav: Providers
network: true
overview: 'Kayum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Data Analytics, and Market Data.


  Kayum''s developer surface includes support and 5 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 16.6
      score: 4.3
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.48
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kayum/kayum-2026-07-25T223537.png
security:
- kind: domain-security
  name: Kayum Domain Security
  slug: kayum-domain-security
  summary_line: TLSv1.2
slug: kayum
tags:
- Company
- Insurance
- Insurtech
- Data Analytics
- Market Data
- Insurance Pricing
- Mexico
website: https://kayum.mx
---
