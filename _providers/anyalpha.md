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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/anyalpha/hosts/anyalpha-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anyalpha-hosts.yml
- group: build
  href: https://artifacts.apis.io/anyalpha/integrations/anyalpha-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/anyalpha-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/anyalpha/vendors/anyalpha-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anyalpha-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://anyalpha.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anyalpha.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anyalpha.ai/privacy
- group: auth
  href: https://artifacts.apis.io/anyalpha/security/anyalpha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anyalpha-domain-security.yml
created: '2026-12-09'
description: 'AnyAlpha (AnyAlpha, Inc., San Francisco; Y Combinator Fall 2026) is an agentic trading platform: a user brings a trading thesis and an AI agent researches the market, backtests the strategy on historical market data and then trades it live, 24/7, across connected accounts. It starts with prediction markets such as Kalshi and Polymarket and lists venues including Interactive Brokers, Hyperliquid, NYSE and Nasdaq, delivered through iOS, Android and web apps. No public developer API or documentation is published on anyalpha.ai.'
image: https://anyalpha.ai/seo/favicon.png
layout: provider
modified: '2026-12-09'
name: AnyAlpha
nav: Providers
network: true
overview: AnyAlpha is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Trading, Agentic Trading, and AI Agents.
plans:
- name: AnyAlpha Plans Pricing
  plan_count: 0
  slug: anyalpha-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: AnyAlpha Rate Limits
  slug: anyalpha-rate-limits
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 20.6
      score: 13.6
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AnyAlpha Domain Security
  slug: anyalpha-domain-security
  summary_line: TLSv1.3 · HSTS
slug: anyalpha
tags:
- Company
- Fintech
- Trading
- Agentic Trading
- AI Agents
- Prediction Markets
- Backtesting
- Algorithmic Trading
website: https://anyalpha.ai/
---
