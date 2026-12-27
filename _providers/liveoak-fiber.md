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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://liveoakfiber.com/category/blog/
- group: other
  href: https://artifacts.apis.io/liveoak-fiber/hosts/liveoak-fiber-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liveoak-fiber-hosts.yml
- group: other
  href: https://artifacts.apis.io/liveoak-fiber/vendors/liveoak-fiber-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liveoak-fiber-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liveoakfiber.com/terms/
- group: other
  title: ''
  type: Leadership
  url: https://liveoakfiber.com/leadership/
- group: auth
  href: https://artifacts.apis.io/liveoak-fiber/security/liveoak-fiber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liveoak-fiber-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liveoakfiber.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.liveoakfiber.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://liveoakfiber.com/help-center/
- group: commercial
  title: ''
  type: Pricing
  url: https://liveoakfiber.com/residential-offer
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://loforder.liveoakfiber.com/mcp
  - status: 403
    url: https://rewards.liveoakfiber.com/mcp
  - status: 200
    url: https://liveoakfiber.com
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: LiveOak Fiber provides high‑speed fiber internet service to residential and business customers across Florida, Georgia and other regions. The company offers a range of plans, including residential, business, and HOA solutions, with optional add‑ons like outdoor Wi‑Fi and priority support. Their website features tools to check service availability, view coverage maps, and manage accounts, reflecting a focus on reliable connectivity and customer service.
image: https://liveoakfiber.com/wp-content/uploads/2022/10/LIVE_OAK_FIBER_LOGO_Main-2-e1723210605807.png
layout: provider
modified: '2026-12-06'
name: LiveOak Fiber
nav: Providers
network: true
overview: 'LiveOak Fiber is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fiber, Internet, Residential, and Business.


  LiveOak Fiber''s developer surface includes engineering blog, pricing, and 8 more developer resources.'
plans:
- name: LiveOak Fiber Plans Pricing
  plan_count: 0
  slug: liveoak-fiber-plans-pricing
random_paper: 32
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.45
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/liveoak-fiber/liveoak-fiber-2026-12-08T225013.png
security:
- kind: domain-security
  name: LiveOak Fiber Domain Security
  slug: liveoak-fiber-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: liveoak-fiber
tags:
- Company
- Fiber
- Internet
- Residential
- Business
- Florida
website: https://liveoakfiber.com
---
