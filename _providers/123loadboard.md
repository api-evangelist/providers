---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/123loadboard/vendors/123loadboard-vendors.yml
  title: ''
  type: Vendors
  url: vendors/123loadboard-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/123loadboard/plans/123loadboard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/123loadboard-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/123loadboard/hosts/123loadboard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/123loadboard-hosts.yml
- group: build
  href: https://artifacts.apis.io/123loadboard/packages/123loadboard-packages.yml
  title: ''
  type: SDKs
  url: packages/123loadboard-packages.yml
- group: build
  href: https://artifacts.apis.io/123loadboard/packages/123loadboard-packages.yml
  title: ''
  type: Packages
  url: packages/123loadboard-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.123loadboard.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.123loadboard.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.123loadboard.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.123loadboard.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.123loadboard.com/about/press/
- group: start
  title: ''
  type: Login
  url: https://www.123loadboard.com/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.123loadboard.com/whats-new/
- group: company
  title: ''
  type: Blog
  url: https://www.123loadboard.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.123loadboard.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/123Loadboard
- group: auth
  href: https://artifacts.apis.io/123loadboard/security/123loadboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/123loadboard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://123loadboard.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://developers.123loadboard.com/mcp
  - status: 200
    url: https://123loadboard.com/
  reason: no-developer-program
  state: none
created: '2026-11-15'
description: 123Loadboard is an online freight marketplace that connects carriers, brokers, and shippers across the United States. It offers tools to find loads, post freight, calculate rates, and manage documents, helping users reduce empty miles, increase truck utilization, and streamline logistics operations. The platform provides market rate data, profit calculators, mileage tools, and load tracking, aiming to keep freight moving efficiently.
image: https://s1pststd03.blob.core.windows.net/cms/2019/05/logo-tile.png
layout: provider
modified: '2026-11-15'
name: 123Loadboard
nav: Providers
network: true
overview: '123Loadboard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Freight, Marketplace, Logistics, Load Board, and Transportation.


  123Loadboard''s developer surface includes support, pricing, changelog, engineering blog, documentation, and 12 more developer resources.'
plans:
- name: 123Loadboard Plans Pricing
  plan_count: 3
  slug: 123loadboard-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 23.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.87
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 50.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/123loadboard/123loadboard-2026-12-08T090411.png
security:
- kind: domain-security
  name: 123Loadboard Domain Security
  slug: 123loadboard-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: 123loadboard
tags:
- Freight
- Marketplace
- Logistics
- Load Board
- Transportation
website: https://123loadboard.com/
---
