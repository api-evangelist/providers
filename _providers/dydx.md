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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Decentralized cryptocurrency exchange
  name: dYdX
  slug: dydx
artifact_total: 5
asyncapis:
- description: AsyncAPI definition for the dYdX v4 Indexer WebSocket API. The Indexer exposes a single WebSocket endpoint that multiplexes subscriptions across several named channels (markets, trades, orderbook, sub
  name: dYdX v4 Indexer WebSocket API
  slug: dydx-asyncapi
common:
- group: auth
  href: https://artifacts.apis.io/dydx/security/dydx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dydx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docs.dydx.exchange/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://dydx.xyz/blog
created: '2026-05-28'
description: Decentralized cryptocurrency exchange
graphqls:
- description: dYdX is a decentralized perpetuals exchange built on its own Cosmos-based L1 blockchain (dYdX Chain, v4). The indexer service provides a read-only GraphQL interface on top of the same data model expos
  name: dYdX GraphQL API
  slug: dydx-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dydx.png
layout: provider
modified: '2026-05-29'
name: dYdX
nav: Providers
network: true
overview: 'dYdX is listed with 1 API on the [APIs.io](https://apis.io/) network: dYdX. Tagged areas include Cryptocurrency, Public APIs, and Real-Time.


  The dYdX catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  dYdX''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: dYdX — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: dydx-asyncapi-spectral-rules
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 16.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 26.5
    catalog_earned_first_party: 0.0
    catalog_gap: 88.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 35.4
    developer_ergonomics: 11.6
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dydx/dydx-2026-06-20T180339.png
security:
- kind: domain-security
  name: dYdX Domain Security
  slug: dydx-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dydx
tags:
- Cryptocurrency
- Public APIs
- Real-Time
website: https://docs.dydx.exchange/
---
