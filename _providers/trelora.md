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
  url: https://trelora.com/
- group: company
  title: ''
  type: Blog
  url: https://www.trelora.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.trelora.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://www.trelora.com/sign-up/
- group: start
  title: ''
  type: Login
  url: https://www.trelora.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trelora.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trelora.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/trelora/llms/trelora-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trelora-llms.txt
- group: auth
  href: https://artifacts.apis.io/trelora/security/trelora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trelora-domain-security.yml
- group: other
  href: https://artifacts.apis.io/trelora/privacy/trelora-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trelora-privacy-policy.yml
created: '2026-07-17'
description: Trelora is a technology-driven, full-service discount real estate brokerage founded in Denver, Colorado and now operating as part of HomeSmart. It lets people buy and sell homes for a low, transparent fee instead of the traditional percentage-based commission, helping sellers save thousands of dollars and offering buyers cash-back rebates of up to several thousand dollars at closing. Trelora pairs salaried, non-commissioned real estate agents with an online platform and IDX-powered property search across markets including Colorado, Washington, and other U.S. states, and publishes a real estate blog, glossary, and city-level market reports. Originally a Techstars-backed startup, Trelora is consumer-facing and does not currently expose a public developer API.
image: https://www.trelora.com/wp-content/uploads/2022/02/fsr-card-1.jpg
layout: provider
modified: '2026-07-21'
name: Trelora
nav: Providers
network: true
overview: 'Trelora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Real Estate Brokerage, Home Buying, and Home Selling.


  Trelora''s developer surface includes engineering blog, support, signup flow, and 7 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.3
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
screenshot: https://apis.io/screenshots/trelora/trelora-2026-09-02T164207.png
security:
- kind: domain-security
  name: Trelora Domain Security
  slug: trelora-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trelora
tags:
- Company
- Real Estate
- Real Estate Brokerage
- Home Buying
- Home Selling
- Real Estate Commissions
- Discount Brokerage
- IDX
- Property Search
website: https://trelora.com/
---
