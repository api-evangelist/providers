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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.midas.app/rss/
- group: auth
  href: https://artifacts.apis.io/midas/security/midas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/midas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://midas.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.midas.app/
- group: other
  title: ''
  type: X
  url: https://x.com/MidasRWA
created: '2026-07-17'
description: Midas is an onchain asset-management protocol that brings institutional-grade investment strategies onchain as tokenized real-world assets (RWAs). It issues permissionless, fully-backed tokenized products — including tokenized US Treasury bills (mTBILL), yield and basis strategies (mBASIS) and other onchain investment products — that offer full transparency, instant liquidity and native composability across DeFi. Investors mint and redeem Midas tokens directly against the underlying assets, and the resulting ERC-20 tokens can be used as collateral and as building blocks throughout the onchain economy. Positioned as "the standard for onchain investment products," Midas surfaced in the API Evangelist network as a fintech portfolio company for enrichment.
image: https://midas.app/graph.png
layout: provider
modified: '2026-10-06'
name: Midas
nav: Providers
network: true
overview: 'Midas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, RWA, Tokenization, and DeFi.


  Midas'' developer surface includes documentation and 4 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.63
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/midas/midas-2026-08-07T172849.png
security:
- kind: domain-security
  name: Midas Domain Security
  slug: midas-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: midas
tags:
- Company
- Fintech
- RWA
- Tokenization
- DeFi
- Onchain
- Blockchain
- Investment
- Asset Management
- Web3
website: https://midas.app/
---
