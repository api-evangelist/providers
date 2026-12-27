---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: OneSource Agentic Access
  operation_count: 179
  slug: onesource-io-agentic-access
  summary_line: 179 operations · 2 acting
api_count: 3
apis:
- baseURL: https://api.onesource.io/standard
  baseurl_source: declared
  description: 'Data for The Standard Reserve (TSR), an on-chain reserve protocol on Robinhood Chain: supply and issuance, central-bank policy and epochs, license and charter auctions, branches, vaults, S-Bills, exit'
  name: OneSource Standard Reserve API
  slug: standard-reserve-api
- description: Official Model Context Protocol server (@one-source/mcp) that runs locally via npx over stdio, or self-hosted over HTTP, and exposes the chain, Deepstate and Standard Reserve REST endpoints as tools p
  name: OneSource MCP Server
  slug: mcp-server
- baseURL: https://api.onesource.io/deepstate
  baseurl_source: declared
  description: Derived series (runbook §0.3 E1-E14).
  name: OneSource Analytics API
  slug: onesource-io-analytics-api
- baseURL: https://api.onesource.io/standard
  baseurl_source: declared
  description: License and charter (Branch) auction pricing and sales.
  name: OneSource Auctions API
  slug: onesource-io-auctions-api
- baseURL: https://api.onesource.io
  baseurl_source: declared
  description: Reads on-chain blockchain data.
  name: OneSource Blockchain API
  slug: onesource-io-blockchain-api
- baseURL: https://api.onesource.io/standard
  baseurl_source: declared
  description: Charter NFTs, their Branches, and Branch-level auctions.
  name: OneSource Branches API
  slug: onesource-io-branches-api
- baseURL: https://api.onesource.io/standard
  baseurl_source: declared
  description: Composite datasets bundling several routes into one call for a specific decision.
  name: OneSource Decisions API
  slug: onesource-io-decisions-api
- baseURL: https://api.onesource.io
  baseurl_source: declared
  description: 'Deepstate on-chain market data: order books, trades, candles, stats, and maker analytics on Robinhood Chain.'
  name: OneSource Deepstate API
  slug: onesource-io-deepstate-api
- baseURL: https://api.onesource.io/standard
  baseurl_source: declared
  description: Decoded on-chain events.
  name: OneSource Events API
  slug: onesource-io-events-api
- baseURL: https://api.onesource.io/standard
  baseurl_source: declared
  description: The genesis Dutch mint.
  name: OneSource Genesis API
  slug: onesource-io-genesis-api
- baseURL: https://api.onesource.io/standard
  baseurl_source: declared
  description: Param-change history, queued changes, switches and guardian pause state.
  name: OneSource Governance API
  slug: onesource-io-governance-api
- baseURL: https://api.onesource.io/standard
  baseurl_source: declared
  description: 'Launchpad v2 tokens and their URC-5 venue policy: which Uniswap v4 pools a token names as official.'
  name: OneSource Launchpad API
  slug: onesource-io-launchpad-api
- baseURL: https://api.onesource.io/standard
  baseurl_source: declared
  description: Holder concentration, one-wallet composition, and the dormancy bounty board.
  name: OneSource Participants API
  slug: onesource-io-participants-api
- baseURL: https://api.onesource.io/standard
  baseurl_source: declared
  description: Central Bank epochs, signal, regime and issuance.
  name: OneSource Policy API
  slug: onesource-io-policy-api
- baseURL: https://api.onesource.io/deepstate
  baseurl_source: declared
  description: Rewards, governance and vault.
  name: OneSource Protocol API
  slug: onesource-io-protocol-api
- baseURL: https://api.onesource.io/standard
  baseurl_source: declared
  description: The copycat-defense address registry.
  name: OneSource Registry API
  slug: onesource-io-registry-api
- baseURL: https://api.onesource.io/standard
  baseurl_source: declared
  description: Reserve-level state - supply, vaults, exit pressure, flow.
  name: OneSource Reserve API
  slug: onesource-io-reserve-api
- baseURL: https://api.onesource.io/deepstate
  baseurl_source: declared
  description: Allow-listed JSON-RPC read proxy.
  name: OneSource Rpc API
  slug: onesource-io-rpc-api
- baseURL: https://api.onesource.io/standard
  baseurl_source: declared
  description: 'S-Bills: fixed-term STANDARD staking (rates are per term, see rate_basis).'
  name: OneSource Sbills API
  slug: onesource-io-sbills-api
- baseURL: https://api.onesource.io/deepstate
  baseurl_source: declared
  description: Server-sent events.
  name: OneSource Stream API
  slug: onesource-io-stream-api
- baseURL: https://api.onesource.io/deepstate
  baseurl_source: declared
  description: Liveness, chain head and index freshness.
  name: OneSource Health API
  slug: onesource-io-health-api
- baseURL: https://api.onesource.io/deepstate
  baseurl_source: declared
  description: Book, tape and market metadata.
  name: OneSource Market API
  slug: onesource-io-market-api
- baseURL: https://api.onesource.io/deepstate
  baseurl_source: declared
  description: The contract itself.
  name: OneSource Meta API
  slug: onesource-io-meta-api
artifact_total: 47
asyncapis:
- description: ''
  name: Onesource Io Webhooks
  slug: onesource-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/onesource-io/agentic-access/onesource-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onesource-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/onesource-io/rate-limits/onesource-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/onesource-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/onesource-io/plans/onesource-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onesource-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/onesource-io/rules/onesource-io-rules.yml
  title: ''
  type: Spectral
  url: rules/onesource-io-rules.yml
- group: design
  href: https://artifacts.apis.io/onesource-io/json-ld/onesource-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/onesource-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/onesource-io/vocabulary/onesource-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/onesource-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/onesource-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/onesource-io/data-model/onesource-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onesource-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/onesource-io/conventions/onesource-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onesource-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/onesource-io/errors/onesource-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/onesource-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/onesource-io/errors/onesource-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onesource-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onesource-io/conformance/onesource-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onesource-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onesource-io/llms/onesource-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onesource-io-llms.txt
- group: build
  href: https://artifacts.apis.io/onesource-io/mcp/onesource-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/onesource-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/onesource-io/mcp/onesource-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/onesource-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/onesource-io/hosts/onesource-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onesource-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/onesource-io/integrations/onesource-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/onesource-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/onesource-io/vendors/onesource-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onesource-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/onesource-io/packages/onesource-io-packages.yml
  title: ''
  type: SDKs
  url: packages/onesource-io-packages.yml
- group: build
  href: https://artifacts.apis.io/onesource-io/packages/onesource-io-packages.yml
  title: ''
  type: Packages
  url: packages/onesource-io-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.onesource.io/
- group: auth
  href: https://artifacts.apis.io/onesource-io/authentication/onesource-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onesource-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/onesource-io/security/onesource-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onesource-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onesource.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.onesource.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.onesource.io/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.onesource.io/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://www.onesource.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://onesource.io/rest-api
- group: start
  title: ''
  type: SignUp
  url: https://onesource.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.onesource.io/
- group: operate
  title: ''
  type: Support
  url: https://onesource.io/contact
- group: operate
  title: ''
  type: FAQ
  url: https://onesource.io/faqs
- group: company
  title: ''
  type: About
  url: https://onesource.io/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blockparty-global
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onesource.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onesource.io/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/1onesource
- group: other
  title: ''
  type: X
  url: https://x.com/onesource_io
created: '2026-12-25'
description: OneSource, built by Blockparty, Inc., is a blockchain data API and MCP server for AI agents. It serves live EVM reads (balances, blocks, receipts, event logs, ENS, contract, proxy and NFT introspection) for Ethereum mainnet, Sepolia and Robinhood Chain from OneSource-operated nodes, plus Deepstate on-chain order-book market data and The Standard Reserve protocol data on Robinhood Chain. Access is by a flat monthly API key billed through Stripe, or pay-per-call in USDC over x402 on Base or MPP on Tempo with no account, and an official MCP server (@one-source/mcp) plus a hosted documentation MCP endpoint expose the same surface to AI assistants.
image: https://onesource.io/images/homepage.png
json_schemas:
- name: BookSnapshot
  property_count: 13
  slug: onesource-io-book-snapshot
- name: EmissionsSeries
  property_count: 10
  slug: onesource-io-emissions-series
- name: GetAuctionsCurrentResponse
  property_count: 8
  slug: onesource-io-get-auctions-current-response
- name: GetBackingCurrentResponse
  property_count: 36
  slug: onesource-io-get-backing-current-response
- name: GetBranchesDOIResponse
  property_count: 19
  slug: onesource-io-get-branches-doiresponse
- name: GetDecisionPlanResponse
  property_count: 11
  slug: onesource-io-get-decision-plan-response
- name: GetDecisionStakeResponse
  property_count: 10
  slug: onesource-io-get-decision-stake-response
- name: GetWalletResponse
  property_count: 22
  slug: onesource-io-get-wallet-response
- name: Market
  property_count: 18
  slug: onesource-io-market
- name: RewardsLeaderboard
  property_count: 14
  slug: onesource-io-rewards-leaderboard
- name: RewardsParams
  property_count: 18
  slug: onesource-io-rewards-params
- name: TwoDeepToken
  property_count: 19
  slug: onesource-io-two-deep-token
jsonld:
- class_count: 120
  name: Onesource Io Context
  property_count: 857
  slug: onesource-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.onesource.io requiring an API key.
  name: OneSource MCP Server
  slug: onesource-mcp-server
modified: '2026-12-25'
name: OneSource
nav: Providers
network: true
overview: 'OneSource publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Standard Reserve API, Analytics API, Auctions API, and 20 more. Tagged areas include Company, Blockchain, Ethereum, Web3, and MCP.


  The OneSource catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  OneSource''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: OneSource Plans Pricing
  plan_count: 2
  slug: onesource-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: OneSource Rate Limits
  slug: onesource-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: OneSource API Rules
  rule_count: 60
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 10
  slug: onesource-io-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.51
  coverage:
    artifact_dirs: 25
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 64.5
    discoverability: 80.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 86.4
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OneSource Authentication
  slug: onesource-io-authentication
  summary_line: http/x402/mpp · 3 schemes
- kind: domain-security
  name: OneSource Domain Security
  slug: onesource-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: onesource-io-check-wallet-balances
  slug: onesource-io-check-wallet-balances
  url: https://artifacts.apis.io/onesource-io/skills/onesource-io-check-wallet-balances.md
- name: onesource-io-confirm-transaction
  slug: onesource-io-confirm-transaction
  url: https://artifacts.apis.io/onesource-io/skills/onesource-io-confirm-transaction.md
- name: onesource-io-inspect-contract
  slug: onesource-io-inspect-contract
  url: https://artifacts.apis.io/onesource-io/skills/onesource-io-inspect-contract.md
slug: onesource-io
tags:
- Company
- Blockchain
- Ethereum
- Web3
- MCP
- x402
- AI Agents
- Market Data
- RPC
website: https://onesource.io/
---
