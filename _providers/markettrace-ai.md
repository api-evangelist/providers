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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'MarketTrace API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MarketTrace API
  slug: markettrace-ai-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/markettrace-ai/capabilities/markettrace-ai-capability-edges.yml
  title: MarketTrace Business Capability Map
  type: CapabilityMap
  url: capabilities/markettrace-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/markettrace-ai/rules/markettrace-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/markettrace-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/markettrace-ai/vocabulary/markettrace-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/markettrace-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/markettrace-ai/conformance/markettrace-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/markettrace-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/markettrace-ai/llms/markettrace-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/markettrace-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/markettrace-ai/well-known/markettrace-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/markettrace-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/markettrace-ai/hosts/markettrace-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/markettrace-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/markettrace-ai/vendors/markettrace-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/markettrace-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/markettrace-ai/security/markettrace-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/markettrace-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://markettrace.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://markettrace.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://markettrace.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://markettrace.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://markettrace.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://markettrace.ai/privacy
coverage:
  checked: '2026-11-18'
  detail: Documentation pages are served as a JavaScript‑rendered Next.js site, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://markettrace.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: MarketTrace provides microstructure analytics for crypto perpetual futures, offering real‑time order‑flow, liquidation, funding, and depth data across multiple exchanges such as Binance, Bybit, OKX, and Hyperliquid. The platform delivers free visualizations and a Pro tier with extended history, CSV export, and advanced heatmaps. It aims to give traders transparent market data without predictions or trading signals, focusing on informational feeds and analytical tools.
image: https://markettrace.ai/og/home.png
layout: provider
modified: '2026-11-17'
name: MarketTrace
nav: Providers
network: true
overview: 'MarketTrace is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Analytics, Market Data, Real-Time, and Perpetual Futures.


  The MarketTrace catalog on APIs.io includes 1 Spectral governance ruleset.


  MarketTrace''s developer surface includes documentation, API reference, engineering blog, and 12 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: MarketTrace API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: markettrace-ai-rules
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 20.6
      score: 13.5
      weight: 0.15
    base: 19.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.1
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/markettrace-ai/markettrace-ai-2026-12-08T230221.png
security:
- kind: domain-security
  name: MarketTrace Domain Security
  slug: markettrace-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: markettrace-ai
tags:
- Cryptocurrency
- Analytics
- Market Data
- Real-Time
- Perpetual Futures
website: https://markettrace.ai/
---
