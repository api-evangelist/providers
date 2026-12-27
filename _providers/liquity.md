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
    agentic_access: derived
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
    operation_distinctiveness: distinct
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
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Liquity Agentic Access
  operation_count: 12
  slug: liquity-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://api.liquity.org/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Provides JSON snapshots of Liquity V2 (BOLD) protocol state including total BOLD supply, collateral values, stability pool deposits, TVL, per-branch (WETH/wstETH/rETH) metrics, token prices, and yield
  name: Liquity V2 Protocol Stats API
  slug: liquity-v2-protocol-stats-api
- baseURL: https://api.liquity.org/v2/website
  baseurl_source: declared
  conformant_ops: 2
  description: Provides JSON data feeds used by the Liquity website including yield venue listings for BOLD, protocol fork venues, points leaderboard rankings, and collateral borrow rate comparisons versus DeFi aver
  name: Liquity V2 Website Data API
  slug: liquity-v2-website-data-api
- baseURL: https://api.liquity.org/v2/governance
  baseurl_source: declared
  conformant_ops: 0
  description: 'Provides JSON snapshots of Liquity V2 governance state including active initiatives, epoch allocation data, and the latest completed governance epoch number. Updated via The Graph subgraph queries on '
  name: Liquity V2 Governance API
  slug: liquity-v2-governance-api
- baseURL: https://api.liquity.org/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Liquity V1 circulating supply and BAMM stats endpoints.
  name: Liquity V1 Supply API
  slug: liquity-v1-supply-api
- baseURL: https://api.liquity.org/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Liquity V2 governance state including initiatives and epoch data.
  name: Liquity V2 Governance API
  slug: liquity-v2-governance-api
- baseURL: https://api.liquity.org/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Liquity V2 (BOLD) protocol state snapshots for mainnet and testnet.
  name: Liquity V2 Protocol Stats API
  slug: liquity-v2-protocol-stats-api
- baseURL: https://api.liquity.org/v1
  baseurl_source: declared
  conformant_ops: 2
  description: Data feeds for the Liquity website including yield venues, leaderboard, and borrow rates.
  name: Liquity V2 Website Data API
  slug: liquity-v2-website-data-api
artifact_total: 21
collections:
- collection_type: open
  name: Liquity Protocol V1 Supply API
  slug: open-liquity-v1-supply-api
- collection_type: open
  name: Liquity Protocol V1 Supply V2 Governance API
  slug: open-liquity-v2-governance-api
- collection_type: open
  name: Liquity Protocol V1 Supply V2 Protocol Stats API
  slug: open-liquity-v2-protocol-stats-api
- collection_type: open
  name: Liquity Protocol V1 Supply V2 Website Data API
  slug: open-liquity-v2-website-data-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.liquity.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/liquity/V2-gov/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/liquity/V2-gov/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/liquity/agentic-access/liquity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/liquity-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/liquity/security/liquity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liquity-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.liquity.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.liquity.org/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/liquity
- group: operate
  title: ''
  type: StatusPage
  url: https://api.liquity.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.liquity.org/
- group: company
  title: ''
  type: Blog
  url: https://www.liquity.org/blog
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/2up5U32
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/LiquityProtocol
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/liquity/dev
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/liquity/bold
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/liquity/api.liquity.org
- group: build
  title: ''
  type: NPMPackage
  url: https://www.npmjs.com/package/@liquity/lib-ethers
- group: build
  title: ''
  type: NPMPackage
  url: https://www.npmjs.com/package/@liquity/lib-base
- group: build
  title: ''
  type: NPMPackage
  url: https://www.npmjs.com/package/@liquity/lib-react
- group: build
  title: ''
  type: NPMPackage
  url: https://www.npmjs.com/package/@liquity/lib-subgraph
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/api-evangelist/liquity
- group: other
  href: https://artifacts.apis.io/liquity/privacy/liquity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liquity-privacy-policy.yml
created: '2026-06-14'
description: Liquity is a decentralized borrowing protocol that allows users to draw interest-free loans against Ether and liquid staking tokens as collateral. The protocol (V1) issues LUSD stablecoin backed by ETH, while V2 (BOLD) supports multi-collateral borrowing with WETH, wstETH, and rETH. Liquity exposes a static JSON API at api.liquity.org covering circulating supplies, protocol stats, stability pool data, prices, governance epochs, yield opportunities, borrow rates, and a points leaderboard — all generated on-chain and published as flat files to GitHub Pages.
examples:
- key_count: 11
  name: Ethereum Protocol Stats
  slug: ethereum-protocol-stats
- key_count: 4
  name: Governance Initiatives
  slug: governance-initiatives
- key_count: 2
  name: Leaderboard
  slug: leaderboard
image: https://liquity.org/favicon.ico
json_schemas:
- name: GovernanceSchemas
  property_count: 0
  slug: governance
- name: Leaderboard
  property_count: 2
  slug: leaderboard
- name: ProtocolStats
  property_count: 11
  slug: protocol-stats
jsonld:
- class_count: 6
  name: Liquity Context
  property_count: 33
  slug: liquity-context
layout: provider
modified: '2026-06-14'
name: Liquity
nav: Providers
network: true
overview: 'Liquity publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including V2 Protocol Stats API, V2 Website Data API, V2 Governance API, and 4 more. Tagged areas include DeFi, Decentralized Finance, Lending, Stablecoins, and Ethereum.


  The Liquity catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Liquity''s developer surface includes documentation, engineering blog, and 20 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Liquity — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: liquity-jsonschema-spectral-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    - against: base
      contribution: -3.14
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 31.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.79
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 61.5
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 0.0
  previous_composite: 27.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/liquity/liquity-2026-06-20T184559.png
security:
- kind: domain-security
  name: Liquity Domain Security
  slug: liquity-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: liquity
tags:
- DeFi
- Decentralized Finance
- Lending
- Stablecoins
- Ethereum
- LUSD
- BOLD
- Liquidity Protocol
website: https://www.liquity.org/
---
