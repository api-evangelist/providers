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
- group: agent
  href: https://artifacts.apis.io/eat-cook-joy/llms/eat-cook-joy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eat-cook-joy-llms.txt
- group: other
  href: https://artifacts.apis.io/eat-cook-joy/hosts/eat-cook-joy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eat-cook-joy-hosts.yml
- group: other
  href: https://artifacts.apis.io/eat-cook-joy/vendors/eat-cook-joy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eat-cook-joy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eat-cook-joy/security/eat-cook-joy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eat-cook-joy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eatcookjoy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.eatcookjoy.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.eatcookjoy.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.eatcookjoy.com/how-it-works
- group: operate
  title: ''
  type: Contact
  url: https://www.eatcookjoy.com/contact
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://www.eatcookjoy.com/mcp
  - status: 403
    url: https://www.eatcookjoy.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Eat Cook Joy is a meal‑planning and personal chef booking platform that helps families plan, shop for, and prepare home‑cooked meals with less effort. Users can create meal plans, generate grocery lists, and either cook themselves or book verified local chefs to prepare meals. The service operates in the San Francisco Bay Area and Austin, offering flexible pricing starting at $7 per serving, and aims to simplify family mealtime while supporting local culinary talent.
layout: provider
modified: '2026-11-30'
name: Eat Cook Joy
nav: Providers
network: true
overview: 'Eat Cook Joy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Food, Meal Planning, Personal Chef, Home Cooking, and Marketplace.


  Eat Cook Joy''s developer surface includes documentation, pricing, getting-started guide, and 6 more developer resources.'
plans:
- name: Eat Cook Joy Plans Pricing
  plan_count: 0
  slug: eat-cook-joy-plans-pricing
random_paper: 10
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 11.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Eat Cook Joy Domain Security
  slug: eat-cook-joy-domain-security
  summary_line: TLSv1.3
slug: eat-cook-joy
tags:
- Food
- Meal Planning
- Personal Chef
- Home Cooking
- Marketplace
website: https://www.eatcookjoy.com/
---
