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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://v2-api.mav.xyz
  baseurl_source: declared
  conformant_ops: 0
  description: The Latest API from Maverick Protocol — 1 operation(s) for latest.
  name: Maverick Protocol Latest API
  slug: maverick-protocol-latest-api
artifact_total: 6
collections:
- collection_type: open
  name: Maverick V2 Data Latest API
  slug: open-maverick-protocol-latest-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.mav.xyz/blog/
- group: agent
  href: https://artifacts.apis.io/maverick-protocol/skills/maverick-protocol-market-tickers.md
  title: ''
  type: AgentSkill
  url: skills/maverick-protocol-market-tickers.md
- group: agent
  href: https://artifacts.apis.io/maverick-protocol/mcp/maverick-protocol-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/maverick-protocol-mcp.yml
- group: agent
  href: https://artifacts.apis.io/maverick-protocol/llms/maverick-protocol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maverick-protocol-llms.txt
- group: agent
  href: https://artifacts.apis.io/maverick-protocol/well-known/maverick-protocol-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maverick-protocol-well-known.yml
- group: auth
  href: https://artifacts.apis.io/maverick-protocol/security/maverick-protocol-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/maverick-protocol-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maverick-protocol/security/maverick-protocol-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maverick-protocol-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maverick-protocol/security/maverick-protocol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maverick-protocol-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mav.xyz/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mav.xyz/technical-reference/maverick-v2/v2-api-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mav.xyz/getting-started/the-maverick-v2-ui
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maverickprotocol
- group: start
  title: ''
  type: SignUp
  url: https://app.mav.xyz/
- group: company
  title: ''
  type: Website
  url: https://www.mav.xyz/
created: '2026-07-17'
description: Maverick Protocol is a decentralized exchange (DEX) and automated market maker (AMM) for EVM chains, live on Ethereum, Base, zkSync Era and other networks through its dApp at app.mav.xyz. Its Dynamic Distribution AMM lets liquidity providers concentrate and automatically shift liquidity as prices move, and its veFlywheel and Boosted Positions direct MAV token incentives to pools. The core protocol is a set of on-chain V1 and V2 Solidity contracts (Factory, Pool, Router, Quoter, PoolLens, position and reward contracts) documented at docs.mav.xyz, complemented by a public hosted Data API (v2-api.mav.xyz) that returns 24-hour market pricing and volume tickers per chain. Surfaced in the API Evangelist network from the Pantera Capital portfolio.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maverick-protocol.png
layout: provider
modified: '2026-10-06'
name: Maverick Protocol
nav: Providers
network: true
overview: 'Maverick Protocol publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Latest API. Tagged areas include Company, Cryptocurrency, DeFi, Decentralized Exchange, and AMM.


  The Maverick Protocol catalog on APIs.io includes 1 Spectral governance ruleset.


  Maverick Protocol''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, and 9 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Maverick Protocol API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: maverick-protocol-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 20.6
      score: 13.7
      weight: 0.15
    base: 30.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.5
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 53.3
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 29.5
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/maverick-protocol/maverick-protocol-2026-08-07T172331.png
security:
- kind: domain-security
  name: Maverick Protocol Domain Security
  slug: maverick-protocol-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Maverick Protocol Vulnerability Disclosure
  slug: maverick-protocol-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 1
skills:
- name: maverick-market-tickers
  slug: maverick-protocol-market-tickers
  url: https://artifacts.apis.io/maverick-protocol/skills/maverick-protocol-market-tickers.md
slug: maverick-protocol
tags:
- Company
- Cryptocurrency
- DeFi
- Decentralized Exchange
- AMM
- Blockchain
- Market Data
- Liquidity
website: https://www.mav.xyz/
---
