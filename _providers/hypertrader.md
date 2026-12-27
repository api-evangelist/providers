---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/hypertrader/hosts/hypertrader-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hypertrader-hosts.yml
- group: build
  href: https://artifacts.apis.io/hypertrader/integrations/hypertrader-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hypertrader-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://gethypertrader.com
coverage:
  checked: '2026-12-09'
  detail: HyperTrader ships only an end-user trading terminal that calls exchanges with the trader's own API keys; its last captured site (2026-03-09) names no API, SDK or developer docs, and gethypertrader.com no longer resolves (DNS SERVFAIL, its Route 53 nameservers REFUSE the zone).
  evidence:
  - status: 0
    url: https://gethypertrader.com/
  - status: 200
    url: https://web.archive.org/web/20260309211727/https://gethypertrader.com/
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: 'HyperTrader (HyperTrader Inc. / HyperTrader Global Ltd.) is a Y Combinator-backed (Summer 2021) crypto trading terminal from Austin, Texas. It gives spot and derivatives traders a single desktop-style interface over their own exchange accounts on Binance, Bybit, Kraken, KuCoin and Bitvavo, with smart orders (stop-loss / take-profit), ladder and OCO orders, and real-time position tracking. It is an end-user product: it consumes exchange APIs using the trader''s own API keys and publishes no public API, SDK or developer portal of its own.'
image: https://bookface-images.s3.amazonaws.com/small_logos/fed32ab70a12bd36d21cdf1279b175682454ee3c.png
layout: provider
modified: '2026-12-09'
name: HyperTrader
nav: Providers
network: true
overview: HyperTrader is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Trading, Fintech, and Trading Terminal.
random_paper: 34
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -3.09
      facet: regulatory
      mean: 20.6
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.73
  coverage:
    artifact_dirs: 4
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 1.7
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: hypertrader
tags:
- Company
- Cryptocurrency
- Trading
- Fintech
- Trading Terminal
- Digital Assets
website: https://gethypertrader.com
---
