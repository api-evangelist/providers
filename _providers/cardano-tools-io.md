---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 0
  name: Cardano Tools Agentic Access
  operation_count: 154
  slug: cardano-tools-io-agentic-access
  summary_line: 154 operations · 39 acting
api_count: 2
apis:
- description: 'Free transaction submit endpoint for Cardano mainnet speaking the cardano-submit-api interface (POST /api/submit/tx with a CBOR body), also available as /submittx on the Koios instance; 10 per minute '
  name: Cardano Tools Submit API
  slug: cardano-tools-submit-api
- description: Public, free x402 payment facilitator for cardano:mainnet run by the [TOOLS] stake pool, with GET /supported, POST /verify, POST /settle and GET /health; no account or API key, about 5 requests per se
  name: Cardano Tools x402 Facilitator
  slug: cardano-tools-x402-facilitator
- description: Remote MCP server that lets AI assistants query Cardano staking, pools, governance, tokens and transactions.
  name: Cardano Tools MCP Server
  slug: cardano-tools-mcp-server
- baseURL: https://koios.cardano-tools.io/api/v1
  baseurl_source: declared
  description: Query information about specific address(es)
  name: Cardano Tools Address API
  slug: cardano-tools-io-address-api
- baseURL: https://koios.cardano-tools.io/api/v1
  baseurl_source: declared
  description: Query Asset related informations
  name: Cardano Tools Asset API
  slug: cardano-tools-io-asset-api
- baseURL: https://koios.cardano-tools.io/api/v1
  baseurl_source: declared
  description: Query information about particular block on chain
  name: Cardano Tools Block API
  slug: cardano-tools-io-block-api
- baseURL: https://koios.cardano-tools.io/api/v1
  baseurl_source: declared
  description: Query epoch-specific details
  name: Cardano Tools Epoch API
  slug: cardano-tools-io-epoch-api
- baseURL: https://koios.cardano-tools.io/api/v1
  baseurl_source: declared
  description: Query information about governance for network
  name: Cardano Tools Governance API
  slug: cardano-tools-io-governance-api
- baseURL: https://koios.cardano-tools.io/api/v1
  baseurl_source: declared
  description: Query information about the network
  name: Cardano Tools Network API
  slug: cardano-tools-io-network-api
- baseURL: https://koios.cardano-tools.io/api/v1
  baseurl_source: declared
  description: Query information about specific pools
  name: Cardano Tools Pool API
  slug: cardano-tools-io-pool-api
- baseURL: https://api.cardano-tools.io
  baseurl_source: declared
  description: The rest-handler API from Cardano Tools, for rest-handler.
  name: Cardano Tools Rest Handler API
  slug: cardano-tools-io-rest-handler-api
- baseURL: https://koios.cardano-tools.io/api/v1
  baseurl_source: declared
  description: Query information about specific scripts (Smart Contracts)
  name: Cardano Tools Script API
  slug: cardano-tools-io-script-api
- baseURL: https://koios.cardano-tools.io/api/v1
  baseurl_source: declared
  description: Query details about specific stake account addresses
  name: Cardano Tools Stake Account API
  slug: cardano-tools-io-stake-account-api
- baseURL: https://koios.cardano-tools.io/api/v1
  baseurl_source: declared
  description: Query blockchain transaction details
  name: Cardano Tools Transactions API
  slug: cardano-tools-io-transactions-api
artifact_total: 40
common:
- group: agent
  href: https://artifacts.apis.io/cardano-tools-io/agentic-access/cardano-tools-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cardano-tools-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cardano-tools-io/rate-limits/cardano-tools-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cardano-tools-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cardano-tools-io/plans/cardano-tools-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cardano-tools-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cardano-tools-io/rules/cardano-tools-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cardano-tools-io-rules.yml
- group: design
  href: https://artifacts.apis.io/cardano-tools-io/json-ld/cardano-tools-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cardano-tools-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/cardano-tools-io/vocabulary/cardano-tools-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cardano-tools-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cardano-tools-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cardano-tools-io/data-model/cardano-tools-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cardano-tools-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/cardano-tools-io/conventions/cardano-tools-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cardano-tools-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cardano-tools-io/lifecycle/cardano-tools-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cardano-tools-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cardano-tools-io/lifecycle/cardano-tools-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cardano-tools-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cardano-tools-io/errors/cardano-tools-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cardano-tools-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cardano-tools-io/conformance/cardano-tools-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cardano-tools-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/cardano-tools-io/overlays/cardano-tools-io-dbsync-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cardano-tools-io-dbsync-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/cardano-tools-io/mcp/cardano-tools-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cardano-tools-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/cardano-tools-io/hosts/cardano-tools-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cardano-tools-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cardano-tools-io/integrations/cardano-tools-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cardano-tools-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/cardano-tools-io/authentication/cardano-tools-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cardano-tools-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cardano-tools-io/security/cardano-tools-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardano-tools-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cardano-tools.io/
- group: docs
  title: ''
  type: Documentation
  url: https://cardano-tools.io/guides
- group: docs
  title: ''
  type: APIReference
  url: https://cardano-tools.io/koios
- group: docs
  title: Submit API
  type: APIReference
  url: https://cardano-tools.io/submit
- group: agent
  title: ''
  type: MCPServer
  url: https://cardano-tools.io/mcp
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/wutzebaer/cardano-tools2
- group: operate
  title: ''
  type: Support
  url: https://t.me/joinchat/XrlIF21NDzAyODUy
- group: other
  title: ''
  type: Imprint
  url: https://cardano-tools.io/legal/imprint
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cardano-tools.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cardano-tools.io/legal/privacy
created: '2026-12-24'
description: Cardano Tools (cardano-tools.io) is a free, non-custodial and MIT-licensed open source toolbox for the Cardano blockchain, run and funded by the independent stake pool [ TOOLS ]. From a CIP-30 browser wallet, with no account and no service fee, users can check their staking, export staking rewards and wallet statements for taxes, follow governance votes and the treasury, mint and burn CIP-68 NFTs and tokens, create gift links and timelocks, and airdrop rewards to pool delegators. For developers it operates a public Koios API instance and a transaction submit endpoint for mainnet without a token, and a remote MCP server that lets AI assistants query staking, pools, governance, tokens and transactions.
image: https://cardano-tools.io/opengraph-image?89130f617fd553bd
json_schemas:
- name: AccountStatementRow
  property_count: 11
  slug: cardano-tools-io-account-statement-row
- name: drep_metadata
  property_count: 0
  slug: cardano-tools-io-drep-metadata
- name: epoch_params
  property_count: 0
  slug: cardano-tools-io-epoch-params
- name: PoolBlock
  property_count: 14
  slug: cardano-tools-io-pool-block
- name: PoolCheck
  property_count: 15
  slug: cardano-tools-io-pool-check
- name: PoolEpochFacts
  property_count: 22
  slug: cardano-tools-io-pool-epoch-facts
- name: pool_info
  property_count: 0
  slug: cardano-tools-io-pool-info
- name: proposal_voting_summary
  property_count: 0
  slug: cardano-tools-io-proposal-voting-summary
- name: ProtocolParams
  property_count: 15
  slug: cardano-tools-io-protocol-params
- name: script_info
  property_count: 0
  slug: cardano-tools-io-script-info
- name: StakeCheck
  property_count: 12
  slug: cardano-tools-io-stake-check
- name: tx_info
  property_count: 0
  slug: cardano-tools-io-tx-info
jsonld:
- class_count: 40
  name: Cardano Tools Io Context
  property_count: 172
  slug: cardano-tools-io-context
layout: provider
mcp_servers:
- description: ''
  name: Cardano Tools MCP Server
  slug: mcp
- description: Remote MCP server at cardano-tools.io; 14 tools listed.
  name: Cardano Tools MCP Server
  slug: cardano-tools
modified: '2026-12-24'
name: Cardano Tools
nav: Providers
network: true
overview: 'Cardano Tools publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Address API, Asset API, Block API, and 11 more. Tagged areas include Company, Cardano, Blockchain, Staking, and NFT.


  The Cardano Tools catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cardano Tools'' developer surface includes authentication, documentation, API reference, support, and 25 more developer resources.'
plans:
- name: Cardano Tools Plans Pricing
  plan_count: 1
  slug: cardano-tools-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: Cardano Tools Rate Limits
  slug: cardano-tools-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Cardano Tools API Rules
  rule_count: 55
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 9
  slug: cardano-tools-io-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.58
  coverage:
    artifact_dirs: 25
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 82.2
    developer_ergonomics: 34.3
    discoverability: 68.3
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 90.9
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cardano Tools Authentication
  slug: cardano-tools-io-authentication
  summary_line: none/http · 2 schemes
- kind: domain-security
  name: Cardano Tools Domain Security
  slug: cardano-tools-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: assess-a-stake-pool
  slug: cardano-tools-io-assess-a-stake-pool
  url: https://artifacts.apis.io/cardano-tools-io/skills/cardano-tools-io-assess-a-stake-pool.md
- name: check-a-staking-address
  slug: cardano-tools-io-check-a-staking-address
  url: https://artifacts.apis.io/cardano-tools-io/skills/cardano-tools-io-check-a-staking-address.md
- name: explain-a-transaction
  slug: cardano-tools-io-explain-a-transaction
  url: https://artifacts.apis.io/cardano-tools-io/skills/cardano-tools-io-explain-a-transaction.md
- name: inspect-a-token
  slug: cardano-tools-io-inspect-a-token
  url: https://artifacts.apis.io/cardano-tools-io/skills/cardano-tools-io-inspect-a-token.md
- name: review-governance-votes
  slug: cardano-tools-io-review-governance-votes
  url: https://artifacts.apis.io/cardano-tools-io/skills/cardano-tools-io-review-governance-votes.md
slug: cardano-tools-io
tags:
- Company
- Cardano
- Blockchain
- Staking
- NFT
- Koios
- MCP
- Open Source
- Governance
website: https://cardano-tools.io/
---
