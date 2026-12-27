---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/marginpoint/plans/marginpoint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marginpoint-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/marginpoint/hosts/marginpoint-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marginpoint-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marginpoint.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marginpoint.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.marginpoint.com/news/mobile-first-focus/
- group: start
  title: ''
  type: Login
  url: https://m1.marginpoint.com/Login/UserLogin
- group: auth
  href: https://artifacts.apis.io/marginpoint/security/marginpoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marginpoint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.marginpoint.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.marginpoint.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: MarginPoint provides a comprehensive facilities management platform that streamlines inventory, procurement, and workflow automation for commercial real estate, service contractors, universities, and government facilities. Their cloud‑based solution offers mobile inventory management, automated replenishment, data analytics, and supplier catalog management, helping property managers reduce costs and improve operational efficiency across multiple industries.
image: https://www.marginpoint.com/wp-content/uploads/2019/09/orange-check.png
layout: provider
modified: '2026-12-15'
name: MarginPoint
nav: Providers
network: true
overview: 'MarginPoint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Facilities Management, Real Estate, Inventory, Procurement, and Automation.


  MarginPoint''s developer surface includes pricing and 7 more developer resources.'
plans:
- name: MarginPoint Plans Pricing
  plan_count: 7
  slug: marginpoint-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 15.1
      score: 5.1
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.14
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MarginPoint Domain Security
  slug: marginpoint-domain-security
  summary_line: TLSv1.3 · DMARC
slug: marginpoint
tags:
- Facilities Management
- Real Estate
- Inventory
- Procurement
- Automation
website: https://www.marginpoint.com/
---
