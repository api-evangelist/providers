---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/obia/plans/obia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/obia-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/obia/llms/obia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/obia-llms.txt
- group: other
  href: https://artifacts.apis.io/obia/hosts/obia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/obia-hosts.yml
- group: other
  href: https://artifacts.apis.io/obia/vendors/obia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/obia-vendors.yml
- group: auth
  href: https://artifacts.apis.io/obia/security/obia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://obia.io/
- group: docs
  title: ''
  type: Documentation
  url: https://obia.io/guides
- group: start
  title: ''
  type: Login
  url: https://portal.obia.io/
- group: company
  title: ''
  type: Newsroom
  url: https://obia.io/news
- group: operate
  title: ''
  type: Support
  url: https://obia.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://obia.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://obia.io/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://obia.io/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Obia is a California commercial real estate brokerage whose site (obia.io) and llms.txt describe brokerage services only; contract discovery on obia.io, api.obia.io and portal.obia.io found no API, and portal.obia.io is a client login.
  evidence:
  - status: 200
    url: https://obia.io/
  - status: 200
    url: https://obia.io/llms.txt
  - status: 200
    url: https://portal.obia.io/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Obia is a California-licensed commercial real estate brokerage, backed by Y Combinator, that helps businesses lease or buy industrial, retail, office, medical, land and other commercial space and helps owners lease out or sell property. It maps the market and checks zoning, physical fit and the cost to open before a client signs, with its own brokers leading tours and negotiation. Obia publishes an llms.txt and Markdown versions of its pages for agents, but offers no public API or developer program; its portal is a client login.
image: https://obia.io/opengraph-image
layout: provider
modified: '2026-12-23'
name: Obia
nav: Providers
network: true
overview: 'Obia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commercial Real Estate, Real Estate, Brokerage, and Leasing.


  Obia''s developer surface includes documentation, support, and 11 more developer resources.'
plans:
- name: Obia Plans Pricing
  plan_count: 2
  slug: obia-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.41
      facet: regulatory
      mean: 20.6
      score: 17.9
      weight: 0.15
    base: 17.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Obia Domain Security
  slug: obia-domain-security
  summary_line: TLSv1.3 · HSTS
slug: obia
tags:
- Company
- Commercial Real Estate
- Real Estate
- Brokerage
- Leasing
- California
- Y Combinator
website: https://obia.io/
---
