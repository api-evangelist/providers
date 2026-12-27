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
  href: https://artifacts.apis.io/zeel/security/zeel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zeel.com/
- group: company
  title: ''
  type: About
  url: https://www.zeel.com/about-zeel
- group: company
  title: ''
  type: Blog
  url: https://www.zeel.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zeel.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.zeel.com/help
- group: start
  title: ''
  type: SignUp
  url: https://www.zeel.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.zeel.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zeel.com/terms-of-use
created: '2026-07-17'
description: Zeel is an on-demand wellness marketplace that connects consumers with licensed, background-checked massage therapists for in-home, in-hotel, in-office, and event chair massage delivered same-day and often within an hour of booking. The platform covers a range of modalities including Swedish, deep tissue, sports, prenatal, sleep, and couples massage, and offers memberships, gift certificates, and a spa-staffing service (Zeel Spa Staffing) that supplies therapists to hotels and spas. Zeel operates a consumer-facing web and mobile booking experience across dozens of US metros; it does not publish a public developer API, SDKs, or partner integration program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zeel.png
layout: provider
modified: '2026-07-21'
name: Zeel
nav: Providers
network: true
overview: 'Zeel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Wellness, Massage, and Marketplace.


  Zeel''s developer surface includes engineering blog, pricing, support, signup flow, and 5 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.8
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zeel/zeel-2026-09-02T171511.png
security:
- kind: domain-security
  name: Zeel Domain Security
  slug: zeel-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: zeel
tags:
- Company
- Consumer
- Wellness
- Massage
- Marketplace
- On-Demand
- Health
- Booking
website: https://www.zeel.com/
---
