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
api_count: 1
apis:
- description: API for Conviction trading platform (no public machine‑readable spec found)
  name: Conviction Trade API
  slug: conviction-trade-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/convictiontrade-ai/llms/convictiontrade-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convictiontrade-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/convictiontrade-ai/hosts/convictiontrade-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/convictiontrade-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/convictiontrade-ai/vendors/convictiontrade-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/convictiontrade-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/convictiontrade-ai/security/convictiontrade-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convictiontrade-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.convictiontrade.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.convictiontrade.ai/learn
- group: start
  title: ''
  type: GettingStarted
  url: https://app.convictiontrade.ai/signup
- group: company
  title: ''
  type: Blog
  url: https://www.convictiontrade.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.convictiontrade.ai/terms.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.convictiontrade.ai/privacy.pdf
coverage:
  checked: '2026-12-15'
  detail: No public OpenAPI/AsyncAPI/GraphQL spec discovered despite probing common spec URLs on api.convictiontrade.ai.
  evidence:
  - status: error
    url: https://api.convictiontrade.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Conviction builds AI‑driven trading agents that let users create, backtest, and deploy strategies across stocks, options, crypto and other assets. Backed by Y Combinator, the platform offers a free tier, integrates with brokerages like Robinhood and Alpaca, and provides market data, sentiment analysis, and automated execution. It aims to make sophisticated quantitative trading accessible to retail investors.
image: https://www.convictiontrade.ai/og-image.png
layout: provider
modified: '2026-12-14'
name: Conviction
nav: Providers
network: true
overview: 'Conviction is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Trading, Fintech, and Automation.


  Conviction''s developer surface includes documentation, getting-started guide, engineering blog, and 7 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 20.6
      score: 10.2
      weight: 0.15
    base: 14.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.93
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 12.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Conviction Domain Security
  slug: convictiontrade-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: convictiontrade-ai
tags:
- Company
- Artificial Intelligence
- Trading
- Fintech
- Automation
website: https://www.convictiontrade.ai/
---
