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
  href: https://artifacts.apis.io/todos-comemos/plans/todos-comemos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/todos-comemos-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/todos-comemos/llms/todos-comemos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/todos-comemos-llms.txt
- group: other
  href: https://artifacts.apis.io/todos-comemos/hosts/todos-comemos-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/todos-comemos-hosts.yml
- group: other
  href: https://artifacts.apis.io/todos-comemos/vendors/todos-comemos-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/todos-comemos-vendors.yml
- group: auth
  href: https://artifacts.apis.io/todos-comemos/security/todos-comemos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/todos-comemos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.todoscomemos.com
- group: company
  title: ''
  type: Blog
  url: https://www.todoscomemos.com/es/blog
- group: start
  title: ''
  type: Login
  url: https://app.todoscomemos.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.todoscomemos.com/es/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.todoscomemos.com/es/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.todoscomemos.com/en
coverage:
  checked: '2026-12-24'
  detail: Todos Comemos is a food distribution and cold-chain logistics operator whose site and llms.txt describe a proprietary logistics app only as a customer login at app.todoscomemos.com (plus a Metabase instance at data.todoscomemos.com), with no developer docs, API reference or published contract on any of its hosts.
  evidence:
  - status: 200
    url: https://www.todoscomemos.com/llms.txt
  - status: 200
    url: https://www.todoscomemos.com/en
  - status: 200
    url: https://app.todoscomemos.com/
  - status: 200
    url: https://data.todoscomemos.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Todos Comemos is a Bogotá-based commercial and operating partner for food brands in Colombia and Mexico, combining commercial execution across modern retail, pharmacy, convenience, e-commerce and quick commerce channels with multi-temperature (frozen, chilled, ambient) logistics, trade marketing and a proprietary logistics app that gives brands visibility into purchase orders, inventory, receivables, sell-in/sell-out reporting and shipment tracking. Backed by Y Combinator. It publishes no public developer API; the app is a customer login and integration with a brand's ERP or WMS is arranged privately.
image: https://www.todoscomemos.com/icon.svg
layout: provider
modified: '2026-12-24'
name: Todos Comemos
nav: Providers
network: true
overview: 'Todos Comemos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Quick Commerce, Food Service, and Trade Marketing.


  Todos Comemos'' developer surface includes engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Todos Comemos Plans Pricing
  plan_count: 2
  slug: todos-comemos-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  provenance: null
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
  name: Todos Comemos Domain Security
  slug: todos-comemos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: todos-comemos
tags:
- Retail
- Quick Commerce
- Food Service
- Trade Marketing
website: https://www.todoscomemos.com
---
