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
  href: https://artifacts.apis.io/hellotech/security/hellotech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hellotech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hellotech.com/
- group: company
  title: ''
  type: Blog
  url: https://www.hellotech.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hellotech.com/plans
- group: start
  title: ''
  type: SignUp
  url: https://www.hellotech.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.hellotech.com/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hellotech.com/privacy
created: '2026-07-17'
description: HelloTech is a consumer technology-services company providing in-home and online tech support across the United States through a nationwide network of vetted technicians. Services span computer and printer repair, WiFi and home-networking setup, mobile-device support, audio/video and home-theater installation, TV mounting, smart-home device installation, and home-security setup, offered on-demand or through a HelloTech Home membership plan. HelloTech operates as a consumer services brand and does not publish a public developer API; this profile tracks its public web properties for the API Evangelist network.
image: https://cdn.hellotech.com/HT-sharing-logo.png
layout: provider
modified: '2026-07-19'
name: HelloTech
nav: Providers
network: true
overview: 'HelloTech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Tech Support, Smart Home, and Home Services.


  HelloTech''s developer surface includes engineering blog, pricing, signup flow, support, and 3 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.55
  coverage:
    artifact_dirs: 5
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
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hellotech/hellotech-2026-07-25T220935.png
security:
- kind: domain-security
  name: HelloTech Domain Security
  slug: hellotech-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hellotech
tags:
- Company
- Consumer
- Tech Support
- Smart Home
- Home Services
- Installations
- IT Services
website: https://hellotech.com/
---
