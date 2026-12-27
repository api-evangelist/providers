---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 4
  name: DebitMyData Agentic Access
  operation_count: 144
  slug: debitmydata-io-agentic-access
  summary_line: 144 operations · 17 acting · 4 human-in-the-loop
api_count: 4
apis:
- description: Free files with no key and no sign-up from DMD Stats, updated every minute - coin facts (supply, market cap, price, hashrate, difficulty), circulating and total supply, rich list, miners, large transf
  name: DebitMyData Stats and Coin Data API
  slug: stats
- description: JSON API of the official DMD mining pool, no key, a few requests a minute - pool status, currencies (height, difficulty, last blocks) and wallet balances/miners by address. No machine-readable contrac
  name: DebitMyData Mining Pool API
  slug: pool
- description: Block explorer API at explorer.debitmydata.io - node queries (block count, difficulty, network hashrate, blocks, raw transactions) and explorer-index queries (rich list, addresses). No machine-readabl
  name: DebitMyData Explorer API
  slug: explorer
- baseURL: https://analytics.debitmydata.io
  baseurl_source: declared
  description: Address balances, transaction history and UTXOs. Supports P2PKH, P2SH, P2WPKH, P2WSH, P2TR and P2A addresses, and P2PK public keys in hex (33 or 65 bytes). *[Mempool.space](https://mempool.space/docs/
  name: DebitMyData Addresses API
  slug: debitmydata-io-addresses-api
- baseURL: https://analytics.debitmydata.io
  baseurl_source: declared
  description: 'Blocks by hash or height: headers, transaction lists and raw block bytes. *[Mempool.space](https://mempool.space/docs/api/rest) compatible.*'
  name: DebitMyData Blocks API
  slug: debitmydata-io-blocks-api
- baseURL: https://api.debitmydata.io
  baseurl_source: declared
  description: The directory API from DebitMyData, for directory.
  name: DebitMyData Directory API
  slug: debitmydata-io-directory-api
- baseURL: https://api.debitmydata.io
  baseurl_source: declared
  description: What DebitMyData offers and how agents can pay.
  name: DebitMyData Discovery API
  slug: debitmydata-io-discovery-api
- baseURL: https://api.debitmydata.io
  baseurl_source: declared
  description: The donations API from DebitMyData, for donations.
  name: DebitMyData Donations API
  slug: debitmydata-io-donations-api
- baseURL: https://analytics.debitmydata.io
  baseurl_source: declared
  description: Fee estimation and projected mempool blocks. *[Mempool.space](https://mempool.space/docs/api/rest) compatible.*
  name: DebitMyData Fees API
  slug: debitmydata-io-fees-api
- baseURL: https://analytics.debitmydata.io
  baseurl_source: declared
  description: Difficulty adjustments and DMD's reference price in US dollars. *[Mempool.space](https://mempool.space/docs/api/rest) compatible.*
  name: DebitMyData General API
  slug: debitmydata-io-general-api
- baseURL: https://api.debitmydata.io
  baseurl_source: declared
  description: Liveness and readiness checks.
  name: DebitMyData Health API
  slug: debitmydata-io-health-api
- baseURL: https://api.debitmydata.io
  baseurl_source: declared
  description: Issued DID-LLMs, signed credentials, entitlements and DID-LLM documents.
  name: DebitMyData Identities API
  slug: debitmydata-io-identities-api
- baseURL: https://analytics.debitmydata.io
  baseurl_source: declared
  description: Mempool statistics, transaction IDs, fee histogram and recent transactions. *[Mempool.space](https://mempool.space/docs/api/rest) compatible.*
  name: DebitMyData Mempool API
  slug: debitmydata-io-mempool-api
- baseURL: https://analytics.debitmydata.io
  baseurl_source: declared
  description: Mining statistics including pool distribution, hashrate, difficulty adjustments, block rewards, and fee rates across configurable time periods. *[Mempool.space](https://mempool.space/docs/api/rest) co
  name: DebitMyData Mining API
  slug: debitmydata-io-mining-api
- baseURL: https://api.debitmydata.io
  baseurl_source: declared
  description: The owners API from DebitMyData, for owners.
  name: DebitMyData Owners API
  slug: debitmydata-io-owners-api
- baseURL: https://api.debitmydata.io
  baseurl_source: declared
  description: Payment status and transaction references.
  name: DebitMyData Payments API
  slug: debitmydata-io-payments-api
- baseURL: https://analytics.debitmydata.io
  baseurl_source: declared
  description: 'DMD''s reference price in US dollars: DebitMyData''s price, the cost of the electricity it takes to mine one DMD (the chain''s work over the last 4,032 blocks, at 20 J/TH and $0.06 per kWh, divided by th'
  name: DebitMyData Price API
  slug: debitmydata-io-price-api
- baseURL: https://api.debitmydata.io
  baseurl_source: declared
  description: 'Products bought for a DID-LLM that already exists, such as the BottyBotty tiers (Entry, Standard, Premium; paid once and owned for good, a higher tier costs the difference): a quote for the DID-LLM, t'
  name: DebitMyData Products API
  slug: debitmydata-io-products-api
- baseURL: https://api.debitmydata.io
  baseurl_source: declared
  description: 'DID-LLM registration: quote, proof of key control, issuance, progress.'
  name: DebitMyData Registration API
  slug: debitmydata-io-registration-api
- baseURL: https://analytics.debitmydata.io
  baseurl_source: declared
  description: Thousands of historical DebitMyData (DMD) series across calendar, block and entity indexes, as JSON or CSV. Amounts named `sats` are in DMD's smallest unit (10^-8 DMD); US dollar values use DMD's refe
  name: DebitMyData Series API
  slug: debitmydata-io-series-api
- baseURL: https://analytics.debitmydata.io
  baseurl_source: declared
  description: API metadata, health monitoring, and OpenAPI specifications.
  name: DebitMyData Server API
  slug: debitmydata-io-server-api
- baseURL: https://analytics.debitmydata.io
  baseurl_source: declared
  description: 'BIP352 silent payments for light wallets: BlindBit oracle v1''s HTTP API (what spdk and Dana, Bull Bitcoin and blindbitd speak) under `/blindbit/mainnet/`, the public oracle''s paths, so a wallet switch'
  name: DebitMyData Silent Payments API
  slug: debitmydata-io-silent-payments-api
- baseURL: https://analytics.debitmydata.io
  baseurl_source: declared
  description: 'Transactions by txid: details, confirmation status, raw hex, merkle proofs and output spends. *[Mempool.space](https://mempool.space/docs/api/rest) compatible.*'
  name: DebitMyData Transactions API
  slug: debitmydata-io-transactions-api
- baseURL: https://analytics.debitmydata.io
  baseurl_source: declared
  description: UTXO Realized Price Distribution. For each (cohort, block) pair, supply is grouped by the price at which each UTXO was last moved. Distributions are reconstructed from the UTXO set's history on demand
  name: DebitMyData URPD API
  slug: debitmydata-io-urpd-api
- baseURL: https://analytics.debitmydata.io
  baseurl_source: declared
  description: 'The UTXO set by creation height: what remains unspent of each block''s outputs after a block or a UTC day, and what a block or a day changed. Reconstructed from the UTXO set''s history on demand. Suppli'
  name: DebitMyData UTXO Set API
  slug: debitmydata-io-utxo-set-api
artifact_total: 48
common:
- group: agent
  href: https://artifacts.apis.io/debitmydata-io/agentic-access/debitmydata-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/debitmydata-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/debitmydata-io/rate-limits/debitmydata-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/debitmydata-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/debitmydata-io/plans/debitmydata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/debitmydata-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/debitmydata-io/rules/debitmydata-io-rules.yml
  title: ''
  type: Spectral
  url: rules/debitmydata-io-rules.yml
- group: design
  href: https://artifacts.apis.io/debitmydata-io/json-ld/debitmydata-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/debitmydata-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/debitmydata-io/vocabulary/debitmydata-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/debitmydata-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/debitmydata-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/debitmydata-io/data-model/debitmydata-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/debitmydata-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/debitmydata-io/cli/debitmydata-io-cli.yml
  title: ''
  type: CLI
  url: cli/debitmydata-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/debitmydata-io/changelog/debitmydata-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/debitmydata-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/debitmydata-io/conventions/debitmydata-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/debitmydata-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/debitmydata-io/conventions/debitmydata-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/debitmydata-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/debitmydata-io/sandbox/debitmydata-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/debitmydata-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/debitmydata-io/authentication/debitmydata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/debitmydata-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/debitmydata-io/scopes/debitmydata-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/debitmydata-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/debitmydata-io/lifecycle/debitmydata-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/debitmydata-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/debitmydata-io/errors/debitmydata-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/debitmydata-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/debitmydata-io/conformance/debitmydata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/debitmydata-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/debitmydata-io/overlays/debitmydata-io-agent-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/debitmydata-io-agent-gateway-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/debitmydata-io/llms/debitmydata-io-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/debitmydata-io-website-llms.txt
- group: agent
  href: https://artifacts.apis.io/debitmydata-io/llms/debitmydata-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/debitmydata-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/debitmydata-io/llms/debitmydata-io-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/debitmydata-io-analytics-llms.txt
- group: agent
  href: https://artifacts.apis.io/debitmydata-io/llms/debitmydata-io-agent-gateway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/debitmydata-io-agent-gateway-llms.txt
- group: other
  href: https://artifacts.apis.io/debitmydata-io/a2a/debitmydata-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/debitmydata-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/debitmydata-io/mcp/debitmydata-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/debitmydata-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/debitmydata-io/mcp/debitmydata-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/debitmydata-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/debitmydata-io/well-known/debitmydata-io-staging-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/debitmydata-io-staging-api-security.txt
- group: auth
  href: https://artifacts.apis.io/debitmydata-io/well-known/debitmydata-io-id-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/debitmydata-io-id-security.txt
- group: auth
  href: https://artifacts.apis.io/debitmydata-io/well-known/debitmydata-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/debitmydata-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/debitmydata-io/well-known/debitmydata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/debitmydata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/debitmydata-io/hosts/debitmydata-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/debitmydata-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/debitmydata-io/integrations/debitmydata-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/debitmydata-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/debitmydata-io/vendors/debitmydata-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/debitmydata-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/debitmydata-io/packages/debitmydata-io-packages.yml
  title: ''
  type: SDKs
  url: packages/debitmydata-io-packages.yml
- group: build
  href: https://artifacts.apis.io/debitmydata-io/packages/debitmydata-io-packages.yml
  title: ''
  type: Packages
  url: packages/debitmydata-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/debitmydata-io/security/debitmydata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/debitmydata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://debitmydata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.debitmydata.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.debitmydata.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.debitmydata.io/redoc
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.debitmydata.io/developers/connect-an-agent/
- group: start
  title: ''
  type: SignUp
  url: https://id.debitmydata.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DebitMyData-PoW
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/DebitMyData-PoW/DebitMyData-PoW-Core/releases
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.debitmydata.io/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.debitmydata.io/policies/privacy
- group: auth
  title: ''
  type: Security
  url: https://api.debitmydata.io/policies/security
- group: other
  title: ''
  type: RefundPolicy
  url: https://api.debitmydata.io/policies/refunds
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/PSK436rP4Y
- group: other
  title: ''
  type: Email
  url: mailto:info@debitmydata.com
- group: other
  title: ''
  type: X
  url: https://x.com/debitmydataPOW
- group: learn
  title: ''
  type: YouTube
  url: https://youtube.com/@DebitMyData
created: '2026-12-24'
description: 'DebitMyData (Debit My Data, Inc.) runs the DebitMyData Proof-of-Work blockchain and its native DMD coin (SHA-256, 150-second blocks, 21,000,000 maximum supply, nothing pre-mined), together with DID-LLMs: decentralized identities for AI agents, bots, people and organizations that agents can obtain and pay for in DMD without an account. Its Agent Gateway at api.debitmydata.io exposes a REST API (starting from GET /v1/discovery) and the Agentic Superhighway, a streamable-HTTP MCP server, alongside wallets, a mining pool, block explorers and open network-stats, mining and on-chain analytics APIs.'
image: https://debitmydata.io/assets/img/share.png
json_schemas:
- name: BlockFeeRatesEntry
  property_count: 9
  slug: debitmydata-io-block-fee-rates-entry
- name: BlockInfo
  property_count: 13
  slug: debitmydata-io-block-info
- name: BlockInfoV1
  property_count: 15
  slug: debitmydata-io-block-info-v1
- name: BlockTemplate
  property_count: 19
  slug: debitmydata-io-block-template
- name: DifficultyAdjustment
  property_count: 12
  slug: debitmydata-io-difficulty-adjustment
- name: DirectoryEntry
  property_count: 16
  slug: debitmydata-io-directory-entry
- name: DmdPrice
  property_count: 16
  slug: debitmydata-io-dmd-price
- name: IdentityRecord
  property_count: 14
  slug: debitmydata-io-identity-record
- name: PaymentStatusResponse
  property_count: 17
  slug: debitmydata-io-payment-status-response
- name: QuoteRequest
  property_count: 7
  slug: debitmydata-io-quote-request
- name: Transaction
  property_count: 11
  slug: debitmydata-io-transaction
- name: Verification
  property_count: 15
  slug: debitmydata-io-verification
jsonld:
- class_count: 120
  name: Debitmydata Io Context
  property_count: 312
  slug: debitmydata-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.debitmydata.io over streamable HTTP requiring OAuth; 21 tools listed.
  name: DebitMyData MCP Server
  slug: io-debitmydata-agenticsuperhighway
modified: '2026-12-24'
name: DebitMyData
nav: Providers
network: true
overview: 'DebitMyData publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Addresses API, Blocks API, Directory API, and 22 more. Tagged areas include Company, Blockchain, Cryptocurrency, Proof of Work, and Decentralized Identity.


  The DebitMyData catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DebitMyData''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 45 more developer resources.'
plans:
- name: DebitMyData Plans Pricing
  plan_count: 1
  slug: debitmydata-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: DebitMyData Rate Limits
  slug: debitmydata-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: DebitMyData API Rules
  rule_count: 52
  severity_counts:
    error: 34
    hint: 0
    info: 5
    warn: 13
  slug: debitmydata-io-rules
scopes:
- name: DebitMyData Scopes
  scope_count: 1
  slug: debitmydata-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 66.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 19.5
      score: 30.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.0
  coverage:
    artifact_dirs: 31
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 74.6
    developer_ergonomics: 83.7
    discoverability: 90.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DebitMyData Authentication
  slug: debitmydata-io-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: DebitMyData Domain Security
  slug: debitmydata-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: debitmydata-analytics
  slug: debitmydata-io-analytics
  url: https://artifacts.apis.io/debitmydata-io/skills/debitmydata-io-analytics.md
- name: debitmydata-did-llm
  slug: debitmydata-io-did-llm
  url: https://artifacts.apis.io/debitmydata-io/skills/debitmydata-io-did-llm.md
slug: debitmydata-io
tags:
- Company
- Blockchain
- Cryptocurrency
- Proof of Work
- Decentralized Identity
- AI Agents
- MCP
- Payments
- Mining
website: https://debitmydata.io/
---
