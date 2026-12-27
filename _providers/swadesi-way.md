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
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/swadesi-way/llms/swadesi-way-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swadesi-way-llms.txt
- group: other
  href: https://artifacts.apis.io/swadesi-way/hosts/swadesi-way-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/swadesi-way-hosts.yml
- group: auth
  href: https://artifacts.apis.io/swadesi-way/security/swadesi-way-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swadesi-way-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swadesiway.com/
- group: company
  title: ''
  type: Blog
  url: https://swadesiway.com/blog/
- group: start
  title: ''
  type: Login
  url: https://swadesiway.com/my-account/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swadesiway.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swadesiway.com/privacy-statement/
- group: other
  title: ''
  type: RefundPolicy
  url: https://swadesiway.com/refund-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/swadesiway
created: '2026-12-23'
description: Swadesi Way is an Indian direct-to-consumer organic grocery brand operated by Twig Labs Private Limited (corporate office Okhla Phase 1, New Delhi; registered office Lucknow). Its online store at swadesiway.com sells native organic staples such as slow-chakki aata, dals and pulses, oils and ghee, spices, millets, rice and dry fruits, plus fresh fruits and vegetables with next-day delivery in Delhi-NCR, sourced from partner farmer collectives with a focus on fair payment to small farmers. Backed by Y Combinator. No public developer API is advertised on its site.
image: https://swadesiway.com/wp-content/uploads/2024/07/Swadesi-Way_320px.png
layout: provider
mcp_servers:
- description: Merchant MCP endpoint advertised in Swadesi Way's own llms.txt ("For authorized store management; authentication is required"). The route matches the default server of the WordPress MCP Adapter plugin
  name: Swadesi Way Merchant MCP
  slug: swadesi-way-merchant-mcp
modified: '2026-12-23'
name: Swadesi Way
nav: Providers
network: true
overview: 'Swadesi Way is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Organic Food, Groceries, and Agriculture.


  Swadesi Way''s developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Swadesi Way Plans Pricing
  plan_count: 0
  slug: swadesi-way-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Swadesi Way Rate Limits
  slug: swadesi-way-rate-limits
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.84
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Swadesi Way Domain Security
  slug: swadesi-way-domain-security
  summary_line: TLSv1.3
slug: swadesi-way
tags:
- Company
- E-Commerce
- Organic Food
- Groceries
- Agriculture
- Farmers
- India
- Direct to Consumer
website: https://swadesiway.com/
---
