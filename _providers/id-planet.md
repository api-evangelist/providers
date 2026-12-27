---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
- group: auth
  href: https://artifacts.apis.io/id-planet/security/id-planet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/id-planet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://idplanet.io/
- group: docs
  title: ''
  type: Documentation
  url: https://idplanet.gitbook.io/whitepaper
- group: company
  title: ''
  type: Blog
  url: https://idplanet.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://idplanet.io/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://idplanet.io/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/id-planet/llms/id-planet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/id-planet-llms.txt
- group: commercial
  href: https://artifacts.apis.io/id-planet/plans/id-planet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/id-planet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/id-planet/rate-limits/id-planet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/id-planet-rate-limits.yml
- group: company
  title: ''
  type: Twitter
  url: https://x.com/idplanet_world
- group: other
  title: ''
  type: Telegram
  url: https://t.me/idplanet
- group: learn
  title: ''
  type: YouTube
  url: https://youtube.com/@idplanet
- group: other
  href: https://artifacts.apis.io/id-planet/privacy/id-planet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/id-planet-privacy-policy.yml
coverage:
  checked: '2026-08-22'
  detail: ID Planet's GitBook whitepaper advertises an EVM-compatible "ID Planet Chain", an "ID Explorer" block explorer and asset APIs "easily accessible to third-party developers", but names no RPC URL, chain ID, explorer host, SDK or specification anywhere across its sixteen published pages, and idplanet.io returns a hard 404 for /llms.txt, /openapi.json and every /.well-known/ path -- the only machine-readable document on any ID Planet host is the llms.txt GitBook emits automatically for the whitepaper space.
  evidence:
  - status: 200
    url: https://idplanet.gitbook.io/whitepaper/id-planet-ecosystem/id-planet-chain.md
  - status: 200
    url: https://idplanet.gitbook.io/whitepaper/llms.txt
  - status: 404
    url: https://idplanet.io/openapi.json
  - status: 404
    url: https://idplanet.io/.well-known/api-catalog
  - status: 404
    url: https://idplanet.io/.well-known/agent-card.json
  - status: 404
    url: https://idplanet.io/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: ID Planet is a Web3 GameFi company building an EVM-compatible blockchain ecosystem for blockchain gaming. Its published ecosystem spans ID Planet Chain, the ID Explorer block explorer, the ID Wallet multi-chain wallet, ID SWAP (a decentralized exchange), ID PLANETXC (a centralized exchange) and an NFT marketplace, alongside first-party game titles Infinitar (5v5 MOBA), Runesoul (ARPG) and CoolGods (MOBA). The $ID governance token is issued as a BEP20 asset on BNB Chain with a total supply of 7,800,000,000 and a mining/burn distribution model. Company material is published as a GitBook whitepaper in eight languages. As of 2026-08-22 ID Planet publishes no developer portal, API reference, RPC endpoint, chain ID or machine-readable specification on any host it controls, so this profile is identity and documentation only.
image: https://idplanet.io/wp-content/uploads/2025/03/cropped-20250328_225855_0000-192x192.png
layout: provider
modified: '2026-08-22'
name: ID Planet
nav: Providers
network: true
overview: 'ID Planet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Blockchain, Gaming, and Game FI.


  ID Planet''s developer surface includes documentation, engineering blog, support, YouTube channel, and 9 more developer resources.'
plans:
- name: ID Planet Plans Pricing
  plan_count: 0
  slug: id-planet-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: ID Planet Rate Limits
  slug: id-planet-rate-limits
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.46
      facet: regulatory
      mean: 20.6
      score: 10.9
      weight: 0.15
    base: 11.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/id-planet/id-planet-2026-09-02T145827.png
security:
- kind: domain-security
  name: ID Planet Domain Security
  slug: id-planet-domain-security
  summary_line: TLSv1.3 · DMARC
slug: id-planet
tags:
- Company
- Web3
- Blockchain
- Gaming
- Game FI
- Cryptocurrency
- NFT
- Digital Wallet
- Cryptocurrency Exchange
website: https://idplanet.io/
---
