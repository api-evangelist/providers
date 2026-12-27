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
- group: company
  title: ''
  type: Website
  url: https://propseller.com/
- group: company
  title: ''
  type: About
  url: https://propseller.com/about/
- group: company
  title: ''
  type: Blog
  url: https://propseller.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://propseller.com/commission/
- group: operate
  title: ''
  type: Support
  url: https://propseller.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://propseller.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://propseller.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/propseller/security/propseller-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propseller-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/propseller/terms/propseller-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/propseller-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/propseller/privacy/propseller-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/propseller-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/propseller/eligibility/propseller-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/propseller-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/propseller/ai-preferences/propseller-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/propseller-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/propseller/data-license/propseller-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/propseller-data-license.yml
created: '2026-07-17'
description: Propseller is a Singapore-based, technology-powered real estate brokerage founded in 2018 by Adrien Jorge. It helps property owners sell, buy, and rent residential real estate — HDB flats, condominiums, and landed homes — pairing top-performing human property agents with data and technology to deliver an end-to-end transaction experience at a transparent commission starting from 1%. Backed by Vertex Ventures and Partech, Propseller operates a consumer-facing real estate service and does not currently publish a public developer API, SDK, or programmatic integration surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/propseller.png
layout: provider
modified: '2026-07-20'
name: Propseller
nav: Providers
network: true
overview: 'Propseller is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Real Estate, PropTech, and Property.


  Propseller''s developer surface includes engineering blog, pricing, support, and 10 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.09
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/propseller/propseller-2026-09-02T152206.png
security:
- kind: domain-security
  name: Propseller Domain Security
  slug: propseller-domain-security
  summary_line: TLSv1.3 · DMARC
slug: propseller
tags:
- Company
- Marketplace
- Real Estate
- PropTech
- Property
- Brokerage
- Singapore
website: https://propseller.com/
---
