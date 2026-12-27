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
- group: company
  title: ''
  type: Website
  url: https://tanx.fi/
- group: company
  title: ''
  type: Website
  url: https://www.brine.fi/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tanx.fi/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tanx.fi/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brine-fi
- group: auth
  href: https://artifacts.apis.io/brine-tanx/security/brine-tanx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brine-tanx-domain-security.yml
created: '2026-07-17'
description: 'Brine — now rebranded as tanX — is a cross-chain, self-custodial orderbook decentralized exchange (DEX) built on StarkWare''s StarkEx Layer-2 scaling engine. It combines the trustless, non-custodial security of a DEX with the speed and low fees of a centralized exchange: gasless trading, rapid off-chain order execution with on-chain settlement, cross-chain deposits and withdrawals, and simple APIs for programmatic trading. The company is backed by Pantera Capital and is repositioning around "a secure and compliant future for crypto." This API Evangelist profile was seeded from Pantera Capital''s portfolio and enriched by the pipeline; as of this pass the public REST API host is no longer reachable and the developer surface is limited to the GitBook documentation.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brine-tanx.png
layout: provider
modified: '2026-07-18'
name: Brine (Tanx)
nav: Providers
network: true
overview: 'Brine (Tanx) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Decentralized Exchange, DeFi, and Blockchain.


  Brine (Tanx)''s developer surface includes documentation and 5 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 20.6
      score: 1.1
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.52
  coverage:
    artifact_dirs: 3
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
    operational_transparency: 4.8
  previous_composite: 2.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brine-tanx/brine-tanx-2026-07-25T203908.png
security:
- kind: domain-security
  name: Brine (Tanx) Domain Security
  slug: brine-tanx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brine-tanx
tags:
- Company
- Cryptocurrency
- Decentralized Exchange
- DeFi
- Blockchain
- Trading
- Stark EX
- Cross-Chain
website: https://tanx.fi/
---
