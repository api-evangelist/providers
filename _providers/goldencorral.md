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
- group: other
  href: https://artifacts.apis.io/goldencorral/hosts/goldencorral-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goldencorral-hosts.yml
- group: other
  href: https://artifacts.apis.io/goldencorral/vendors/goldencorral-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goldencorral-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goldencorral.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.goldencorral.com/franchise/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goldencorral.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.goldencorral.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.goldencorral.com/franchise/press/
- group: auth
  href: https://artifacts.apis.io/goldencorral/security/goldencorral-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goldencorral-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goldencorral.com
coverage:
  checked: '2026-11-10'
  detail: Golden Corral provides no public API surface; its website offers only restaurant information.
  evidence:
  - status: 200
    url: https://www.goldencorral.com
  reason: tenant-only
  state: none
created: '2026-11-10'
description: 'Golden Corral is America’s #1 buffet restaurant offering endless breakfast, lunch, and dinner options across its nationwide locations. The brand emphasizes variety, value, and family-friendly dining, with options for low‑carb, vegan, and other dietary needs, as well as catering, private party rooms, and delivery services. It operates under a corporate mission of safe, sanitized environments and community involvement through programs like Camp Corral and GC Cares.'
image: https://www.goldencorral.com/wp-content/uploads/2026/11/GC-HolidayBonusCard-DigitalAssets-WebsiteTile_509x482.webp
layout: provider
modified: '2026-11-10'
name: Golden Corral
nav: Providers
network: true
overview: 'Golden Corral is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Buffet, Food Service, and Family Dining.


  Golden Corral''s developer surface includes support, pricing, and 7 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.05
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/goldencorral/goldencorral-2026-12-08T212800.png
security:
- kind: domain-security
  name: Golden Corral Domain Security
  slug: goldencorral-domain-security
  summary_line: TLSv1.3 · DMARC
slug: goldencorral
tags:
- Company
- Restaurant
- Buffet
- Food Service
- Family Dining
website: https://www.goldencorral.com
---
