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
    mcp_server: platform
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
  score: 2.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://aerodrome.finance/blog/
- group: company
  title: ''
  type: Website
  url: https://aerodrome.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://aerodrome.finance/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aerodrome.finance/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aerodrome-finance
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aerodrome.finance/documents/AERO/legal-disclosures.pdf
- group: build
  href: https://artifacts.apis.io/aerodrome/packages/aerodrome-packages.yml
  title: ''
  type: Packages
  url: packages/aerodrome-packages.yml
- group: build
  href: https://artifacts.apis.io/aerodrome/packages/aerodrome-packages.yml
  title: ''
  type: SDKs
  url: packages/aerodrome-packages.yml
- group: agent
  href: https://artifacts.apis.io/aerodrome/mcp/aerodrome-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aerodrome-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aerodrome/llms/aerodrome-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aerodrome-llms.txt
- group: auth
  href: https://artifacts.apis.io/aerodrome/security/aerodrome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aerodrome-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aerodrome/security/aerodrome-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aerodrome-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://aerodrome.finance/security
- group: commercial
  href: https://artifacts.apis.io/aerodrome/terms/aerodrome-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aerodrome-terms-of-service.yml
created: '2026-07-17'
description: 'Aerodrome Finance is the central trading and liquidity marketplace on the Base network — a next-generation MetaDEX (automated market maker inspired by Solidly and Velodrome) that pairs a vote-escrow ve(3,3) tokenomics model with gauge-directed AERO emissions. It offers basic volatile (vAMM) and stable (sAMM) pools plus concentrated-liquidity Slipstream pools, letting liquidity providers, voters, and traders coordinate incentives on Base. Aerodrome is a smart-contract protocol rather than a hosted API: developers integrate through its onchain Solidity contracts, the shared open-source "Sugar" SDK (JavaScript and Python) that reads pool/veNFT/relay data and builds unsigned transactions, and GraphQL subgraphs for analytics. This profile was enriched by the API Evangelist pipeline from public sources.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aerodrome.png
layout: provider
mcp_servers:
- description: MCP server; 7 tools listed.
  name: Aerodrome MCP Server
  slug: aerodrome-mcp-yml
modified: '2026-10-06'
name: Aerodrome
nav: Providers
network: true
overview: 'Aerodrome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Decentralized Exchange, AMM, and Base.


  Aerodrome''s developer surface includes engineering blog, documentation, and 12 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 20.6
      score: 15.1
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.72
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 9.3
    discoverability: 55.0
    operational_transparency: 4.8
  previous_composite: 9.7
  provenance:
    mcp: third-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aerodrome/aerodrome-2026-07-25T181722.png
security:
- kind: domain-security
  name: Aerodrome Domain Security
  slug: aerodrome-domain-security
  summary_line: TLSv1.3 · DNSSEC
- kind: vulnerability-disclosure
  name: Aerodrome Vulnerability Disclosure
  slug: aerodrome-vulnerability-disclosure
  summary_line: disclosure policy published
slug: aerodrome
tags:
- Company
- DeFi
- Decentralized Exchange
- AMM
- Base
- Liquidity
- Blockchain
- Web3
- Trading
- Smart Contracts
website: https://aerodrome.finance/
---
