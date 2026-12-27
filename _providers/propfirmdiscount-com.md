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
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Prop Firm Discount platform
  name: PropFirmDiscount API
  slug: propfirmdiscount-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/propfirmdiscount-com/llms/propfirmdiscount-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propfirmdiscount-com-llms.txt
- group: other
  href: https://artifacts.apis.io/propfirmdiscount-com/a2a/propfirmdiscount-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/propfirmdiscount-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/propfirmdiscount-com/well-known/propfirmdiscount-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/propfirmdiscount-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/propfirmdiscount-com/hosts/propfirmdiscount-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/propfirmdiscount-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/propfirmdiscount-com/vendors/propfirmdiscount-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/propfirmdiscount-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://propfirmdiscount.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://propfirmdiscount.com/privacy-extension/
- group: auth
  href: https://artifacts.apis.io/propfirmdiscount-com/security/propfirmdiscount-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propfirmdiscount-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://propfirmdiscount.com/
coverage:
  checked: '2026-11-22'
  detail: Documentation page exists but no machine‑readable OpenAPI, AsyncAPI, GraphQL or gRPC spec was found.
  evidence:
  - status: 404
    url: https://propfirmdiscount.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Prop Firm Discount is an independent platform that aggregates and publishes discount codes, coupons, and promotional deals for proprietary trading firms (prop firms). Since its launch in 2022, the site curates verified discount offers for funded trading challenges, providing daily updates and seasonal sales across a wide range of prop firms. It serves traders seeking reduced fees for challenge entries and funded accounts, and transparently discloses affiliate relationships and risk warnings. The platform also offers a blog with market insights and a comprehensive list of prop firms, aiming to help traders save money and make informed decisions.
image: https://propfirmdiscount.com/wp-content/uploads/2025/10/banner-min-1024x576.jpg
layout: provider
modified: '2026-11-22'
name: Prop Firm Discount
nav: Providers
network: true
overview: 'Prop Firm Discount is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Trading, Discounts, and Prop Firms.


  Prop Firm Discount''s developer surface includes support and 8 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.09
      facet: regulatory
      mean: 20.6
      score: 6.7
      weight: 0.15
    base: 10.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.06
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prop Firm Discount Domain Security
  slug: propfirmdiscount-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: propfirmdiscount-com
tags:
- Company
- Finance
- Trading
- Discounts
- Prop Firms
website: https://propfirmdiscount.com/
---
