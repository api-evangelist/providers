---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: half
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Morpho Agentic Access
  operation_count: 130
  slug: morpho-agentic-access
  summary_line: 130 operations
api_count: 2
apis:
- description: GraphQL queries for Morpho Blue lending markets — retrieve market parameters (loan asset, collateral asset, LLTV, oracle, IRM), real-time state metrics (supply, borrow, collateral assets and USD value
  name: Morpho Markets API
  slug: markets-api
- description: GraphQL queries for Morpho Vaults (MetaMorpho V1 and V2) — discover vault addresses, symbols, and assets; retrieve total deposits, liquidity, share price, and APY metrics; track depositor positions an
  name: Morpho Vaults API
  slug: vaults-api
- description: GraphQL queries for individual user positions across Morpho Markets and Vaults — query marketPositions for collateral, borrow assets, supply shares, and USD values by user address; retrieve account ov
  name: Morpho Positions API
  slug: positions-api
- description: GraphQL queries for liquidation events on Morpho Markets — filter marketTransactions by type Liquidation to retrieve seized collateral amounts, repaid loan amounts, bad debt figures, liquidator addres
  name: Morpho Liquidations API
  slug: liquidations-api
- description: GraphQL queries for Morpho rewards and incentive campaigns — retrieve supply and borrow reward APRs per asset, campaign details, and user-level reward accruals across markets and vaults. Enables calcu
  name: Morpho Rewards API
  slug: rewards-api
- description: GraphQL queries for the Morpho Public Allocator — retrieve allocator addresses and configurations, query total reallocatable liquidity and market available liquidity (combining direct and reallocatabl
  name: Morpho Public Allocator API
  slug: public-allocator-api
- description: GraphQL time-series queries for historical market and vault state — query historicalState on markets or vaults with configurable startTimestamp, endTimestamp, and interval (YEAR, QUARTER, MONTH, WEEK,
  name: Morpho Historical Data API
  slug: historical-api
- baseURL: https://private.api.morpho.org
  baseurl_source: declared
  description: The Actions API from Morpho, for actions.
  name: Morpho Actions API
  slug: morpho-actions-api
- baseURL: https://api.morpho.org
  baseurl_source: declared
  description: The Blocks API from Morpho, for blocks.
  name: Morpho Blocks API
  slug: morpho-blocks-api
- baseURL: https://private.api.morpho.org
  baseurl_source: declared
  description: The Blue API from Morpho, for blue.
  name: Morpho Blue API
  slug: morpho-blue-api
- baseURL: https://api.morpho.org
  baseurl_source: declared
  description: A book is the set of takeable offers for a single market, split into bid and ask sides; each market has exactly one book. A takeable offer is an offer that has been submitted to the mempool, validated
  name: Morpho Books API
  slug: morpho-books-api
- baseURL: https://private.api.morpho.org
  baseurl_source: declared
  description: The Chains API from Morpho, for chains.
  name: Morpho Chains API
  slug: morpho-chains-api
- baseURL: https://private.api.morpho.org
  baseurl_source: declared
  description: The Curators API from Morpho, for curators.
  name: Morpho Curators API
  slug: morpho-curators-api
- baseURL: https://api.morpho.org
  baseurl_source: declared
  description: 'A **Midnight market** defines a fixed-rate lending venue: one loan token, one maturity timestamp, optional entry/liquidator gates, and a sorted collateral list with LLTV, liquidation cursor, and oracl'
  name: Morpho Markets API
  slug: morpho-markets-api
- baseURL: https://api.morpho.org
  baseurl_source: declared
  description: Endpoints for validating mempool submissions before they are indexed and reading the rules used to accept offers.
  name: Morpho Mempool API
  slug: morpho-mempool-api
- baseURL: https://private.api.morpho.org
  baseurl_source: declared
  description: The Midnight API from Morpho, for midnight.
  name: Morpho Midnight API
  slug: morpho-midnight-api
- baseURL: https://api.morpho.org
  baseurl_source: declared
  description: 'Offer groups for a user, filtered by lifecycle. ### Response The `statuses` query accepts `scheduled`, `active`, `filled`, `expired`, and `cancelled` with OR semantics. The deprecated singular `status'
  name: Morpho Offer Groups API
  slug: morpho-offer-groups-api
- baseURL: https://api.morpho.org
  baseurl_source: declared
  description: The Oracles API from Morpho, for oracles.
  name: Morpho Oracles API
  slug: morpho-oracles-api
- baseURL: https://api.morpho.org
  baseurl_source: declared
  description: 'A **Midnight position** is a user''s current state on a given market: credit, debt, pending fee, loss factor, collateral balances, and — when available — performance analytics. ### Lender vs borrower A'
  name: Morpho Positions API
  slug: morpho-positions-api
- baseURL: https://api.morpho.org
  baseurl_source: declared
  description: The Token API from Morpho, for token.
  name: Morpho Token API
  slug: morpho-token-api
- baseURL: https://private.api.morpho.org
  baseurl_source: declared
  description: The Tokens API from Morpho, for tokens.
  name: Morpho Tokens API
  slug: morpho-tokens-api
- baseURL: https://api.morpho.org
  baseurl_source: declared
  description: 'A **Midnight transaction** item is one economic action that changed a market or account. One onchain transaction can appear as multiple API items when it affects more than one side of a trade or more '
  name: Morpho Transactions API
  slug: morpho-transactions-api
- baseURL: https://api.morpho.org
  baseurl_source: declared
  description: The Vaults V1 API from Morpho, for vaults v1.
  name: Morpho Vaults V1 API
  slug: morpho-vaults-v1-api
- baseURL: https://api.morpho.org
  baseurl_source: declared
  description: The Vaults V2 API from Morpho, for vaults v2.
  name: Morpho Vaults V2 API
  slug: morpho-vaults-v2-api
artifact_total: 46
common:
- group: agent
  href: https://artifacts.apis.io/morpho/agentic-access/morpho-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/morpho-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/morpho/errors/morpho-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/morpho-problem-types.yml
- group: design
  href: https://artifacts.apis.io/morpho/rules/morpho-rules.yml
  title: ''
  type: Spectral
  url: rules/morpho-rules.yml
- group: design
  href: https://artifacts.apis.io/morpho/json-ld/morpho-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/morpho-context.jsonld
- group: design
  href: https://artifacts.apis.io/morpho/vocabulary/morpho-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/morpho-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/morpho/data-model/morpho-data-model.yml
  title: ''
  type: DataModel
  url: data-model/morpho-data-model.yml
- group: operate
  href: https://artifacts.apis.io/morpho/changelog/morpho-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/morpho-changelog.yml
- group: design
  href: https://artifacts.apis.io/morpho/conventions/morpho-conventions.yml
  title: ''
  type: Conventions
  url: conventions/morpho-conventions.yml
- group: auth
  href: https://artifacts.apis.io/morpho/authentication/morpho-authentication.yml
  title: ''
  type: Authentication
  url: authentication/morpho-authentication.yml
- group: design
  href: https://artifacts.apis.io/morpho/conformance/morpho-conformance.yml
  title: ''
  type: Conformance
  url: conformance/morpho-conformance.yml
- group: agent
  href: https://artifacts.apis.io/morpho/llms/morpho-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/morpho-llms.txt
- group: agent
  href: https://artifacts.apis.io/morpho/mcp/morpho-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/morpho-mcp.yml
- group: agent
  href: https://artifacts.apis.io/morpho/well-known/morpho-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/morpho-well-known.yml
- group: other
  href: https://artifacts.apis.io/morpho/hosts/morpho-hosts.yml
  title: ''
  type: Hosts
  url: hosts/morpho-hosts.yml
- group: other
  href: https://artifacts.apis.io/morpho/vendors/morpho-vendors.yml
  title: ''
  type: Vendors
  url: vendors/morpho-vendors.yml
- group: build
  href: https://artifacts.apis.io/morpho/packages/morpho-packages.yml
  title: ''
  type: Packages
  url: packages/morpho-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://morpho.org/legal-notice
- group: auth
  title: ''
  type: Security
  url: https://morpho.org/blog/category/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://morpho.org/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.morpho.org/developers/api/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.morpho.org/developers/agents/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://docs.morpho.org/api/
- group: commercial
  href: https://artifacts.apis.io/morpho/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/morpho/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/morpho/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://morpho.org/
- group: auth
  href: https://artifacts.apis.io/morpho/security/morpho-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/morpho-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.morpho.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.morpho.org/
- group: docs
  title: ''
  type: GraphQL Playground
  url: https://api.morpho.org/graphql
- group: build
  title: ''
  type: GitHub
  url: https://github.com/morpho-org
- group: build
  title: ''
  type: SDKs
  url: https://docs.morpho.org/tools/offchain/sdks/get-started/
- group: company
  title: ''
  type: Blog
  url: https://morpho.org/blog/
- group: operate
  title: ''
  type: Status
  url: https://status.morpho.org/
- group: operate
  title: ''
  type: Support
  url: https://help.morpho.org/
- group: other
  title: ''
  type: Subgraphs
  url: https://docs.morpho.org/tools/offchain/subgraphs/
- group: other
  title: ''
  type: X
  url: https://x.com/MorphoLabs
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/morpho
created: '2026-06-14'
description: Morpho is an open DeFi credit network enabling permissionless lending and borrowing of digital assets. The Morpho API provides a GraphQL-based interface to access comprehensive onchain and offchain data from the Morpho ecosystem in real time, covering Morpho Markets, Morpho Vaults, user positions, collateral, liquidations, rewards, and historical analytics across Ethereum, Base, Arbitrum, and other supported chains. The API is publicly accessible without authentication and includes a companion TypeScript SDK suite for application integration.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
graphqls:
- description: The Morpho GraphQL API is the primary offchain data interface for the Morpho DeFi credit protocol. It exposes comprehensive real-time and historical data covering Morpho Blue lending markets, MetaMorp
  name: Morpho GraphQL API
  slug: morpho-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/morpho.png
json_schemas:
- name: GetV0BlueMarketsMarketselectorResponse
  property_count: 9
  slug: morpho-get-v0-blue-markets-marketselector-response
- name: GetV0BlueMarketsResponse
  property_count: 2
  slug: morpho-get-v0-blue-markets-response
- name: GetV0BlueMarkets10Xfff1970C0Ffae288764186Fbb38A9171A17E98676
  property_count: 1
  slug: morpho-get-v0-blue-markets10-xfff1970-c0-ffae288764186-fbb38-a9171-a17-e98676
- name: GetV0TokensTokenselectorResponse
  property_count: 8
  slug: morpho-get-v0-tokens-tokenselector-response
- name: OfferGroupsByGroupResponse
  property_count: 1
  slug: morpho-offer-groups-by-group-response
- name: OfferGroupsResponse
  property_count: 2
  slug: morpho-offer-groups-response
- name: PostV0ActionsVaultsV2VaultselectorDepositRequest
  property_count: 6
  slug: morpho-post-v0-actions-vaults-v2-vaultselector-deposit-request
- name: PostV0ActionsVaultsV2VaultselectorDepositResponse
  property_count: 7
  slug: morpho-post-v0-actions-vaults-v2-vaultselector-deposit-response
- name: VaultV2AllocationsResponse
  property_count: 1
  slug: morpho-vault-v2-allocations-response
- name: VaultV2CapsHistoryResponse
  property_count: 3
  slug: morpho-vault-v2-caps-history-response
- name: VaultV2PendingGovernanceActionsResponse
  property_count: 4
  slug: morpho-vault-v2-pending-governance-actions-response
- name: VaultV2RootResponse
  property_count: 1
  slug: morpho-vault-v2-root-response
jsonld:
- class_count: 9
  name: Morpho Context
  property_count: 26
  slug: morpho-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.morpho.org over HTTP; 81 tools listed.
  name: Morpho MCP Server
  slug: morpho
modified: '2026-06-14'
name: Morpho
nav: Providers
network: true
overview: 'Morpho publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Actions API, Blocks API, Blue API, and 21 more. Tagged areas include DeFi, Lending, Borrowing, Collateral, and Liquidations.


  The Morpho catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Morpho''s developer surface includes changelog, authentication, getting-started guide, API reference, documentation, GitHub presence, engineering blog, and 31 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 21
rate_limits:
- limit_count: 4
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Morpho API Rules
  rule_count: 57
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 10
  slug: morpho-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.76
  coverage:
    artifact_dirs: 31
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 57.9
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 38.9
      total: 18
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/morpho/morpho-2026-06-20T185812.png
security:
- kind: authentication
  name: Morpho Authentication
  slug: morpho-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Morpho Domain Security
  slug: morpho-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: morpho
tags:
- DeFi
- Lending
- Borrowing
- Collateral
- Liquidations
- Rewards
- Markets
- Vault
- Web3
website: https://morpho.org/
---
