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
artifact_total: 1
common:
- group: other
  title: Ally Financial
  type: ParentCompany
  url: https://apis.io/providers/ally-financial/
- group: auth
  href: https://artifacts.apis.io/tradeking/security/tradeking-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradeking-domain-security.yml
- group: company
  title: Website (redirects to Ally Invest)
  type: Website
  url: https://www.tradeking.com
- group: build
  title: TradeKing GitHub Organization
  type: GitHubOrganization
  url: https://github.com/tradeking
- group: build
  href: https://artifacts.apis.io/tradeking/packages/tradeking-packages.yml
  title: Community Packages
  type: Packages
  url: packages/tradeking-packages.yml
- group: agent
  href: https://artifacts.apis.io/tradeking/well-known/tradeking-well-known.yml
  title: Well-Known Probe Index
  type: WellKnown
  url: well-known/tradeking-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tradeking/llms/tradeking-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/tradeking-llms.txt
created: '2026-07-17'
description: TradeKing was a US online brokerage offering commission-based self-directed trading of stocks and options, backed by Battery Ventures. It pioneered one of the first public brokerage APIs, letting developers manage accounts, place equity and options orders, stream real-time market quotes, and manage watchlists over OAuth 1.0. TradeKing was acquired by Ally Financial in 2016 and rebranded as Ally Invest; its API surface lives on as the Ally Invest API (profiled separately as ally-invest in this network). tradeking.com now redirects to ally.com/invest and the historical API hosts no longer resolve. This profile is maintained as a historical record.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tradeking.png
layout: provider
modified: '2026-07-21'
name: TradeKing
nav: Providers
network: true
overview: TradeKing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Brokerage, Trading, Investing, and Stocks.
random_paper: 33
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.6
      score: 2.1
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.39
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TradeKing Domain Security
  slug: tradeking-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tradeking
tags:
- Company
- Brokerage
- Trading
- Investing
- Stocks
- Options
- Acquired
website: https://www.tradeking.com
---
