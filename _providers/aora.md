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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://aoraservicios.com
- group: company
  title: ''
  type: Blog
  url: https://mx.aoraservicios.com/news-blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mx.aoraservicios.com/terminos/
- group: operate
  title: ''
  type: Support
  url: https://mx.aoraservicios.com/contacto/
- group: start
  title: ''
  type: SignUp
  url: https://mx.aoraservicios.com/unete-welcome/
- group: start
  title: ''
  type: Login
  url: https://mx.aoraservicios.com/login
- group: company
  title: ''
  type: About
  url: https://mx.aoraservicios.com/about/
- group: auth
  href: https://artifacts.apis.io/aora/security/aora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aora-domain-security.yml
created: '2026-07-17'
description: Aora (Aora Servicios) is a Mexico-based on-demand home and office services marketplace that connects households and businesses with vetted technicians and providers for repairs, installations, and maintenance. Its catalog spans home and office repairs, white-goods and appliance service, air conditioning and mini-split installation, water heaters, plumbing and drainage, waterproofing, and home-technology work. Consumers browse and book services through the Aora web app and the Aora mobile app, while a B2B program serves business customers. The company is backed by 500 Global. Aora publishes a consumer-facing website and blog but does not currently expose a public developer portal, API documentation, or SDKs; this profile captures its public web surface and domain-security posture.
image: https://mx.aoraservicios.com/wp-content/uploads/2021/01/cropped-logo-192x192.png
layout: provider
modified: '2026-07-17'
name: Aora
nav: Providers
network: true
overview: 'Aora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Services, On-Demand, Marketplace, and Mexico.


  Aora''s developer surface includes engineering blog, support, signup flow, and 5 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.83
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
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
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aora/aora-2026-10-11T095840.png
security:
- kind: domain-security
  name: Aora Domain Security
  slug: aora-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: aora
tags:
- Company
- Home Services
- On-Demand
- Marketplace
- Mexico
- Field Service Management
- Appliances
- Consumer
website: https://aoraservicios.com
---
