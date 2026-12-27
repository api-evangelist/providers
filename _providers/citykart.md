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
api_count: 1
apis:
- description: API for Citykart retail platform
  name: Citykart API
  slug: citykart-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/citykart/hosts/citykart-hosts.yml
  title: ''
  type: Hosts
  url: hosts/citykart-hosts.yml
- group: other
  href: https://artifacts.apis.io/citykart/vendors/citykart-vendors.yml
  title: ''
  type: Vendors
  url: vendors/citykart-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://citykart.co.in/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://citykart.co.in/privacy-statement/
- group: company
  title: ''
  type: Newsroom
  url: https://citykart.co.in/media/
- group: start
  title: ''
  type: Login
  url: https://citykart.co.in/login/
- group: auth
  href: https://artifacts.apis.io/citykart/security/citykart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citykart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citykart.co.in
- group: commercial
  href: https://artifacts.apis.io/citykart/terms/citykart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/citykart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/citykart/privacy/citykart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/citykart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/citykart/eligibility/citykart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/citykart-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/citykart/ai-preferences/citykart-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/citykart-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/citykart/data-license/citykart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/citykart-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://citykart.co.in
  - status: 403
    url: https://equityzen.com/company/citykart
  reason: no-developer-program
  state: none
created: '2026-10-08'
description: Citykart is an Indian value‑fashion retailer operating over 180 stores across more than 120 cities in 14 Indian states. It offers affordable apparel, footwear, accessories and home‑needs for men, women and children, targeting tier‑II and tier‑III markets. The company emphasizes quality, low prices and a wide‑reach physical presence, serving over 1.7 crore customers. Its online presence includes a corporate site citykart.co.in with brand information, store locator, career listings and corporate policies.
layout: provider
modified: '2026-10-08'
name: Citykart
nav: Providers
network: true
overview: Citykart is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fashion Retail, Apparel, Footwear, Accessories, and Home Essentials.
random_paper: 35
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.24
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/citykart/citykart-2026-11-03T124256.png
security:
- kind: domain-security
  name: Citykart Domain Security
  slug: citykart-domain-security
  summary_line: TLSv1.3 · DMARC
slug: citykart
tags:
- Fashion Retail
- Apparel
- Footwear
- Accessories
- Home Essentials
- Family Shopping
- Indian-Market
website: https://citykart.co.in
---
