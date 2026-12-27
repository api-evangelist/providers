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
  href: https://artifacts.apis.io/konfio/security/konfio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/konfio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://konfio.mx/
- group: other
  title: ''
  type: Products
  url: https://konfio.mx/productos
- group: company
  title: ''
  type: Blog
  url: https://konfio.mx/tips
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/konfio
- group: company
  title: ''
  type: Careers
  url: https://konfio.mx/carreras
- group: company
  title: ''
  type: Partnerships
  url: https://konfio.mx/contacto
created: '2026-05-23'
description: 'Konfio is a leading Mexican fintech serving small and medium businesses (SMBs) with an all-in-one platform: working-capital and term loans (Konfio Creditos), a business credit card (Konfio Tarjeta), payment terminals and acceptance (Konfio Pagos / Sirvis), and SMB management tools. Underwriting is powered by a proprietary algorithm that combines alternative data and ML to score creditworthiness in minutes. Konfio''s product surface is overwhelmingly direct-to-SMB and the company does not publish a self-service public developer portal. Partner integrations (e.g. PayPal Working Capital, Goldman Sachs / Gramercy capital facilities, marketplace lending) are negotiated bilaterally.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/konfio.png
layout: provider
modified: '2026-05-23'
name: Konfio
nav: Providers
network: true
overview: 'Konfio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SMB Lending, Business Banking, Credit Cards, Payment Terminals, and Fintech.


  Konfio''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 1.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 19.5
      score: 3.1
      weight: 0.15
    base: 4.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.83
  coverage:
    artifact_dirs: 5
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 1.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/konfio/konfio-2026-06-20T184130.png
security:
- kind: domain-security
  name: Konfio Domain Security
  slug: konfio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: konfio
tags:
- SMB Lending
- Business Banking
- Credit Cards
- Payment Terminals
- Fintech
- Mexico
- Latin America
website: https://konfio.mx/
---
