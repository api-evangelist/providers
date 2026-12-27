---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: company
  title: ''
  type: Website
  url: https://zolvers.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zolvers.com/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/373930
- group: company
  title: ''
  type: Blog
  url: https://empleadasdomesticas.com.mx
- group: auth
  href: https://artifacts.apis.io/zolvers/security/zolvers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zolvers-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/zolvers/terms/zolvers-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zolvers-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zolvers/privacy/zolvers-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zolvers-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zolvers/eligibility/zolvers-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zolvers-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zolvers/data-license/zolvers-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zolvers-data-license.yml
created: '2026-07-17'
description: Zolvers is a home-services marketplace that connects households with vetted, background-checked domestic and home-maintenance workers across Latin America, operating in Argentina, Mexico, Colombia, and Chile with a focus on Buenos Aires, Mexico City, Santiago, Bogotá, and Monterrey. The platform handles service requests, worker vetting, scheduling, and integrated payment processing for housekeeping and cleaning (one-time and live-in) plus home maintenance such as plumbing, electrical, gas, painting, air conditioning, general repairs, upholstery cleaning, and elder care. Backed by 500 Global, Zolvers is a consumer-facing platform with no public API or developer program at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zolvers.png
layout: provider
modified: '2026-07-21'
name: Zolvers
nav: Providers
network: true
overview: 'Zolvers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Services, Marketplace, Domestic Work, and Cleaning.


  Zolvers'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zolvers/zolvers-2026-09-02T171827.png
security:
- kind: domain-security
  name: Zolvers Domain Security
  slug: zolvers-domain-security
  summary_line: TLSv1.2
slug: zolvers
tags:
- Company
- Home Services
- Marketplace
- Domestic Work
- Cleaning
- Latin America
- Gig Economy
- On-Demand
website: https://zolvers.com
---
