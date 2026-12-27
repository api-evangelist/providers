---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 3.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://noise.xyz/news
- group: company
  title: ''
  type: Website
  url: https://noise.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.noise.xyz/introduction
- group: agent
  href: https://artifacts.apis.io/noise/llms/noise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noise-llms.txt
- group: auth
  href: https://artifacts.apis.io/noise/security/noise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noise-domain-security.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://noise.xyz/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Noise is a consumer "attention markets" / trend-prediction platform built on Base where curators propose trend pages and communities trade markets on how relevant a topic, brand, or movement becomes over time. Market price reflects a central "relevance" number, with funding and liquidation mechanics familiar from perpetual markets. Noise raised a $7.1M seed round led by Paradigm and launched an invite-only testnet beta. It is a mobile-first consumer app rather than a developer platform; its public surface is product documentation (Mintlify) at docs.noise.xyz — no first-party developer API, SDKs, or authentication scheme is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/noise.png
layout: provider
modified: '2026-10-06'
name: Noise
nav: Providers
network: true
overview: 'Noise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Prediction Markets, Attention Markets, and Base.


  Noise''s developer surface includes engineering blog, documentation, and 4 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.61
      facet: regulatory
      mean: 20.6
      score: 3.2
      weight: 0.15
    base: 9.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.51
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 17.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 3.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/noise/noise-2026-08-07T185437.png
security:
- kind: domain-security
  name: Noise Domain Security
  slug: noise-domain-security
  summary_line: TLSv1.3 · DMARC
slug: noise
tags:
- Company
- Cryptocurrency
- Prediction Markets
- Attention Markets
- Base
- Trading
- Consumer
- Web3
website: https://noise.xyz
---
