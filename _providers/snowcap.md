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
api_count: 1
apis:
- description: Snowcap provides an API platform for inventory, ordering, and delivery integration as described on their pricing page.
  name: Snowcap API
  slug: snowcap-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/snowcap/plans/snowcap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snowcap-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/snowcap/hosts/snowcap-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/snowcap-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://snowcap.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://snowcap.com/news/
- group: company
  title: ''
  type: Blog
  url: https://snowcap.com/blog/
- group: auth
  href: https://artifacts.apis.io/snowcap/security/snowcap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snowcap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snowcap.com/
coverage:
  checked: '2026-12-22'
  detail: Pricing page provides API description but no machine-readable OpenAPI spec was found.
  evidence:
  - status: 0
    url: https://api.snowcap.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Snowcap is a bakery and food service distribution company that provides a range of products to retailers and food service operators. The company offers an API platform that enables partners to integrate inventory, ordering, and delivery data, facilitating streamlined supply chain operations. Snowcap's services include product catalog access, order management, shipment tracking, and analytics, helping customers optimize their procurement processes and improve operational efficiency across the food service industry.
layout: provider
modified: '2026-12-22'
name: Snowcap
nav: Providers
network: true
overview: 'Snowcap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bakery, Food Service, Distribution, and Supply Chain.


  Snowcap''s developer surface includes pricing, engineering blog, and 5 more developer resources.'
plans:
- name: Snowcap Plans Pricing
  plan_count: 4
  slug: snowcap-plans-pricing
random_paper: 3
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.8
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Snowcap Domain Security
  slug: snowcap-domain-security
  summary_line: TLSv1.3 · DMARC
slug: snowcap
tags:
- Bakery
- Food Service
- Distribution
- Supply Chain
website: https://snowcap.com/
---
