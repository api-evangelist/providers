---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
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
    cli: half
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: BscScan Agentic Access
  operation_count: 71
  slug: bscscan-agentic-access
  summary_line: 71 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.bscscan.com/v2/api
  baseurl_source: declared
  description: The Accounts API from BscScan — 12 operation(s) for accounts.
  name: BscScan Accounts API
  slug: bscscan-accounts-api
- baseURL: https://api.bscscan.com/v2/api
  baseurl_source: declared
  description: The API PRO Endpoints API from BscScan — 20 operation(s) for api pro endpoints.
  name: BscScan API PRO Endpoints API
  slug: bscscan-api-pro-endpoints-api
- baseURL: https://api.bscscan.com/v2/api
  baseurl_source: declared
  description: The Blocks API from BscScan — 8 operation(s) for blocks.
  name: BscScan Blocks API
  slug: bscscan-blocks-api
- baseURL: https://api.bscscan.com/v2/api
  baseurl_source: declared
  description: The Contracts API from BscScan — 5 operation(s) for contracts.
  name: BscScan Contracts API
  slug: bscscan-contracts-api
- baseURL: https://api.bscscan.com/v2/api
  baseurl_source: declared
  description: The Gas Tracker API from BscScan — 5 operation(s) for gas tracker.
  name: BscScan Gas Tracker API
  slug: bscscan-gas-tracker-api
- baseURL: https://api.bscscan.com/v2/api
  baseurl_source: declared
  description: The Geth/Parity Proxy API from BscScan — 14 operation(s) for geth/parity proxy.
  name: BscScan Geth/Parity Proxy API
  slug: bscscan-geth-parity-proxy-api
- baseURL: https://api.bscscan.com/v2/api
  baseurl_source: declared
  description: The Logs API from BscScan — 3 operation(s) for logs.
  name: BscScan Logs API
  slug: bscscan-logs-api
- baseURL: https://api.bscscan.com/v2/api
  baseurl_source: declared
  description: The Stats API from BscScan — 13 operation(s) for stats.
  name: BscScan Stats API
  slug: bscscan-stats-api
- baseURL: https://api.bscscan.com/v2/api
  baseurl_source: declared
  description: The Tokens API from BscScan — 9 operation(s) for tokens.
  name: BscScan Tokens API
  slug: bscscan-tokens-api
- baseURL: https://api.bscscan.com/v2/api
  baseurl_source: declared
  description: The Transactions API from BscScan — 2 operation(s) for transactions.
  name: BscScan Transactions API
  slug: bscscan-transactions-api
artifact_total: 78
collections:
- collection_type: open
  name: BscScan Accounts API
  slug: open-bscscan-accounts-api
- collection_type: open
  name: BscScan Accounts API PRO Endpoints API
  slug: open-bscscan-api-pro-endpoints-api
- collection_type: open
  name: BscScan Accounts Blocks API
  slug: open-bscscan-blocks-api
- collection_type: open
  name: BscScan Accounts Contracts API
  slug: open-bscscan-contracts-api
- collection_type: open
  name: BscScan Accounts Gas Tracker API
  slug: open-bscscan-gas-tracker-api
- collection_type: open
  name: BscScan Accounts Geth/Parity Proxy API
  slug: open-bscscan-geth-parity-proxy-api
- collection_type: open
  name: BscScan Accounts Logs API
  slug: open-bscscan-logs-api
- collection_type: open
  name: BscScan Accounts Stats API
  slug: open-bscscan-stats-api
- collection_type: open
  name: BscScan Accounts Tokens API
  slug: open-bscscan-tokens-api
- collection_type: open
  name: BscScan Accounts Transactions API
  slug: open-bscscan-transactions-api
common:
- group: agent
  href: https://artifacts.apis.io/bscscan/mcp/bscscan-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bscscan-mcp.yml
- group: operate
  href: https://artifacts.apis.io/bscscan/rate-limits/bscscan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bscscan-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/bscscan/rules/bscscan-rules.yml
  title: ''
  type: Spectral
  url: rules/bscscan-rules.yml
- group: design
  href: https://artifacts.apis.io/bscscan/rules/bscscan-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bscscan-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bscscan/json-ld/bscscan-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bscscan-context.jsonld
- group: design
  href: https://artifacts.apis.io/bscscan/vocabulary/bscscan-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bscscan-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bscscan/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bscscan/data-model/bscscan-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bscscan-data-model.yml
- group: build
  href: https://artifacts.apis.io/bscscan/cli/bscscan-cli.yml
  title: ''
  type: CLI
  url: cli/bscscan-cli.yml
- group: design
  href: https://artifacts.apis.io/bscscan/conventions/bscscan-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bscscan-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bscscan/security/bscscan-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bscscan-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/bscscan/conformance/bscscan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bscscan-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bscscan/llms/bscscan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bscscan-llms.txt
- group: other
  href: https://artifacts.apis.io/bscscan/a2a/bscscan-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bscscan-a2a.yml
- group: agent
  href: https://artifacts.apis.io/bscscan/well-known/bscscan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bscscan-well-known.yml
- group: other
  href: https://artifacts.apis.io/bscscan/hosts/bscscan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bscscan-hosts.yml
- group: other
  href: https://artifacts.apis.io/bscscan/vendors/bscscan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bscscan-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.etherscan.io/make-your-first-call
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bscscan.com/
- group: commercial
  href: https://artifacts.apis.io/bscscan/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/bscscan/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bscscan/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://bscscan.com
- group: agent
  href: https://artifacts.apis.io/bscscan/agentic-access/bscscan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bscscan-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bscscan/security/bscscan-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bscscan-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bscscan/security/bscscan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bscscan-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bscscan/authentication/bscscan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bscscan-authentication.yml
created: '2026-06-13'
description: BscScan is the leading block explorer and analytics platform for BNB Smart Chain (BSC), providing a REST API for querying transactions, token transfers, smart contract ABIs, gas prices, BEP-20 token information, and on-chain statistics. API subscriptions are now unified under the Etherscan V2 platform, enabling access to 60+ EVM chains via a single API key using the chainid parameter (BSC chainid=56).
examples:
- key_count: 3
  name: Account Balance
  slug: account-balance
- key_count: 3
  name: Gas Oracle
  slug: gas-oracle
- key_count: 3
  name: Token Transfer
  slug: token-transfer
- key_count: 3
  name: Transaction List
  slug: transaction-list
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://bscscan.com/images/svg/brands/bscscan-logo-circle.svg
json_schemas:
- name: BscScan Account Balance Response
  property_count: 3
  slug: account-balance
- name: Post.contract.verifysourcecode
  property_count: 7
  slug: bscscan-post-contract-verifysourcecode
- name: ProxyResponseNOTOK
  property_count: 3
  slug: bscscan-proxy-response-notok
- name: ProxyResponseOK
  property_count: 3
  slug: bscscan-proxy-response-ok
- name: ResponseNOTOK
  property_count: 3
  slug: bscscan-response-notok
- name: ResponseOK
  property_count: 3
  slug: bscscan-response-ok
- name: Result.account.addresstokenbalance
  property_count: 1
  slug: bscscan-result-account-addresstokenbalance
- name: Result.account.addresstokennftbalance
  property_count: 1
  slug: bscscan-result-account-addresstokennftbalance
- name: Result.account.addresstokennftinventory
  property_count: 1
  slug: bscscan-result-account-addresstokennftinventory
- name: Result.account.balance
  property_count: 1
  slug: bscscan-result-account-balance
- name: Result.account.balancehistory
  property_count: 1
  slug: bscscan-result-account-balancehistory
- name: Result.account.balancemulti
  property_count: 1
  slug: bscscan-result-account-balancemulti
- name: ResultArrayOfObjects
  property_count: 1
  slug: bscscan-result-array-of-objects
- name: Result.block.getblockcountdown
  property_count: 1
  slug: bscscan-result-block-getblockcountdown
- name: Result.contract.checkverifystatus
  property_count: 1
  slug: bscscan-result-contract-checkverifystatus
- name: Result.contract.getcontractcreation
  property_count: 1
  slug: bscscan-result-contract-getcontractcreation
- name: Result.gastracker.gasoracle
  property_count: 1
  slug: bscscan-result-gastracker-gasoracle
- name: Result.proxy.eth_blockNumber
  property_count: 1
  slug: bscscan-result-proxy-eth-block-number
- name: Result.proxy.eth_estimateGas
  property_count: 1
  slug: bscscan-result-proxy-eth-estimate-gas
- name: Result.proxy.eth_gasPrice
  property_count: 1
  slug: bscscan-result-proxy-eth-gas-price
- name: Result.proxy.eth_getBlockTransactionCountByNumber
  property_count: 1
  slug: bscscan-result-proxy-eth-get-block-transaction-count-by-number
- name: Result.stats.chainsize
  property_count: 1
  slug: bscscan-result-stats-chainsize
- name: Result.stats.dailyavgblocksize
  property_count: 1
  slug: bscscan-result-stats-dailyavgblocksize
- name: Result.stats.dailyavgblocktime
  property_count: 1
  slug: bscscan-result-stats-dailyavgblocktime
- name: Result.stats.dailyavggaslimit
  property_count: 1
  slug: bscscan-result-stats-dailyavggaslimit
- name: Result.stats.dailyavggasprice
  property_count: 1
  slug: bscscan-result-stats-dailyavggasprice
- name: Result.stats.dailyavgnetdifficulty
  property_count: 1
  slug: bscscan-result-stats-dailyavgnetdifficulty
- name: Result.stats.dailyblkcount
  property_count: 1
  slug: bscscan-result-stats-dailyblkcount
- name: Result.stats.dailyblockrewards
  property_count: 1
  slug: bscscan-result-stats-dailyblockrewards
- name: Result.stats.dailygasused
  property_count: 1
  slug: bscscan-result-stats-dailygasused
- name: Result.stats.dailynetutilization
  property_count: 1
  slug: bscscan-result-stats-dailynetutilization
- name: Result.stats.dailyuncleblkcount
  property_count: 1
  slug: bscscan-result-stats-dailyuncleblkcount
- name: Result.stats.ethdailymarketcap
  property_count: 1
  slug: bscscan-result-stats-ethdailymarketcap
- name: Result.stats.ethprice
  property_count: 1
  slug: bscscan-result-stats-ethprice
- name: Result.stats.ethsupply2
  property_count: 1
  slug: bscscan-result-stats-ethsupply2
- name: Result.token.tokenholderlist
  property_count: 1
  slug: bscscan-result-token-tokenholderlist
- name: Result.transaction.getstatus
  property_count: 0
  slug: bscscan-result-transaction-getstatus
- name: Result.transaction.gettxreceiptstatus
  property_count: 0
  slug: bscscan-result-transaction-gettxreceiptstatus
- name: BscScan BEP-20 Token Transfer Event
  property_count: 18
  slug: token-transfer
- name: BscScan Transaction
  property_count: 20
  slug: transaction
jsonld:
- class_count: 67
  name: Bscscan Context
  property_count: 13
  slug: bscscan-context
- class_count: 0
  name: context Context
  property_count: 36
  slug: context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp-keyless.etherscan.io.
  name: BscScan MCP Server
  slug: bscscan-mcp-yml
modified: '2026-09-16'
name: BscScan
nav: Providers
network: true
overview: 'BscScan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Accounts API, API PRO Endpoints API, Blocks API, and 7 more. Tagged areas include Blockchain, Block Explorer, BNB Smart Chain, BSC, and BEP-20.


  The BscScan catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  BscScan''s developer surface includes CLI, getting-started guide, documentation, authentication, and 23 more developer resources.'
plans:
- name: Plans
  plan_count: 7
  slug: plans
random_paper: 13
rate_limits:
- limit_count: 8
  name: BscScan Rate Limits
  slug: bscscan-rate-limits
- limit_count: 7
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BscScan — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: bscscan-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: BscScan API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 4
  slug: bscscan-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.8
  coverage:
    artifact_dirs: 31
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 38.1
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BscScan Authentication
  slug: bscscan-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: BscScan Domain Security
  slug: bscscan-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: BscScan Vulnerability Disclosure
  slug: bscscan-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: bscscan-get-contract-details
  slug: bscscan-get-contract-details
  url: https://artifacts.apis.io/bscscan/skills/bscscan-get-contract-details.md
slug: bscscan
tags:
- Blockchain
- Block Explorer
- BNB Smart Chain
- BSC
- BEP-20
- Transaction
- Smart Contracts
- DeFi
- EVM
website: https://bscscan.com
---
