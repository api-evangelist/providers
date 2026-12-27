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
  href: https://artifacts.apis.io/pacto/security/pacto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pacto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pacto.co
- group: company
  title: ''
  type: Blog
  url: https://pacto.co/blogpacto
- group: commercial
  title: ''
  type: Pricing
  url: https://pacto.co/planes
- group: operate
  title: ''
  type: Support
  url: https://pacto.co/customercare
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pacto.co/termsofservice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pacto.co/aviso-de-privacidad
created: '2026-07-17'
description: 'Pacto is a Mexican fintech company modernizing payment acquisition for banks and hospitality businesses, moving them "de lo legacy a lo digital" (from legacy to digital). Pacto builds point-of-sale (POS) software and payment terminals: a miniPOS terminal and "Ordena y Paga" (order-and-pay) terminals plus value-added modules for banks, and a full restaurant POS suite (Pacto POS, Pacto GetNet, Order & Pay QR ordering, bill splitting, inventory, and reporting) for restaurants, cafes, bars, and fast-food counters. Backed by 500 Global and Banco Santander''s GetNet, Pacto helps traditional financial institutions and merchants accept digital card payments and manage operations. This profile was surfaced as a 500 Global portfolio company; Pacto publishes a marketing site, blog, and pricing but no public developer API or documentation at this time.'
image: https://images.squarespace-cdn.com/content/v1/651310d574e58a336fa39a53/566a928b-d3e5-4a2b-9a7f-e21bd78c7939/Logo_pacto_white.png
layout: provider
modified: '2026-07-20'
name: Pacto
nav: Providers
network: true
overview: 'Pacto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Point-of-Sale, Fintech, and Restaurant.


  Pacto''s developer surface includes engineering blog, pricing, support, and 4 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 19.5
      score: 5.4
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.41
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pacto/pacto-2026-08-07T191250.png
security:
- kind: domain-security
  name: Pacto Domain Security
  slug: pacto-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pacto
tags:
- Company
- Payments
- Point-of-Sale
- Fintech
- Restaurant
- Payment Processing
- Mexico
- Merchant Services
website: https://pacto.co
---
