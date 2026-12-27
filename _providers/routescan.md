---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Routescan Agentic Access
  operation_count: 99
  slug: routescan-agentic-access
  summary_line: 99 operations · 3 acting
api_count: 1
apis:
- description: Routescan multi-chain explorer API
  name: Routescan API
  slug: routescan-api
- baseURL: https://api.routescan.io
  baseurl_source: declared
  description: The AVM API from Routescan, for avm.
  name: Routescan AVM API
  phrasing_intents:
  - id: getV2NetworkByNetworkIdAvmByBlockchainIdAddressByAddressIdTransactions
    intent: List AVM transactions for an address
    question: How do I see all AVM transactions sent to or from an address on a blockchain?
  - id: getV2NetworkByNetworkIdAvmByBlockchainIdTransactionsByTransactionId
    intent: Get an AVM transaction
    question: How do I look up one AVM transaction by its ID?
  - id: getV2NetworkByNetworkIdAvmByBlockchainIdTransactionsByTransactionIdInputs
    intent: List inputs of an AVM transaction
    question: Which inputs spent the funds in an AVM transaction?
  - id: getV2NetworkByNetworkIdAvmByBlockchainIdTransactionsByTransactionIdOutputs
    intent: List outputs of an AVM transaction
    question: Which outputs did an AVM transaction create?
  phrasing_ops: 4
  slug: routescan-avm-api
- baseURL: https://api.routescan.io
  baseurl_source: declared
  description: The Etherscan API from Routescan, for etherscan.
  name: Routescan Etherscan API
  phrasing_intents:
  - id: postV2NetworkByNetworkIdEvmByChainIdEtherscan
    intent: Add an EVM network to Etherscan
    question: How do I add an EVM chain to Etherscan for a network?
  phrasing_ops: 1
  slug: routescan-etherscan-api
- baseURL: https://api.routescan.io
  baseurl_source: declared
  description: The EVM API from Routescan, for evm.
  name: Routescan EVM API
  phrasing_intents:
  - id: getV2NetworkByNetworkIdEvmByChainIdAddresses
    intent: List EVM addresses on a network
    question: Which EVM addresses exist on a given network and chain?
  - id: getV2NetworkByNetworkIdEvmByChainIdAddressesByAddress
    intent: Get an EVM address on a network
    question: What is the balance and activity of a specific EVM address on a network?
  - id: getV2NetworkByNetworkIdEvmByChainIdAggregationsAvgGasPrice
    intent: Average gas price on a network
    question: What was the average gas price on a network over a period?
  - id: getV2NetworkByNetworkIdEvmByChainIdAggregationsAvgGasPriceTot
    intent: Total average gas price on a network
    question: What is the total average gas price for a network over a date range?
  - id: getV2NetworkByNetworkIdEvmByChainIdAggregationsGasUsed
    intent: Gas used on a network
    question: How much gas was used on a network over a period?
  - id: getV2NetworkByNetworkIdEvmByChainIdAggregationsGasUsedTot
    intent: Total gas used on a network
    question: What is the total gas used for a network over a date range?
  - id: getV2NetworkByNetworkIdEvmByChainIdAggregationsBurnedFees
    intent: Burned fees on a network
    question: How much network fee was burned on a network?
  - id: getV2NetworkByNetworkIdEvmByChainIdAggregationsBurnedFeesTot
    intent: Total burned fees on a network
    question: What is the total burned fees for a network over a date range?
  phrasing_ops: 75
  slug: routescan-evm-api
- baseURL: https://api.routescan.io
  baseurl_source: declared
  description: The Misc API from Routescan, for misc.
  name: Routescan Misc API
  phrasing_intents:
  - id: getV2Ping
    intent: Ping the API
    question: Is the RouteScan API up?
  - id: getV2RateLimitStatus
    intent: Check the global rate limit
    question: How many requests am I allowed before hitting the global rate limit?
  - id: getV2EvmByChainIdRateLimitStatus
    intent: Check the rate limit for one chain
    question: What is my rate limit on a specific blockchain like Ethereum?
  phrasing_ops: 3
  slug: routescan-misc-api
- baseURL: https://api.routescan.io
  baseurl_source: declared
  description: The PVM API from Routescan, for pvm.
  name: Routescan PVM API
  phrasing_intents:
  - id: getV2NetworkByNetworkIdPvmByBlockchainIdAddressByAddressIdTransactions
    intent: List an address's transactions on a PVM chain
    question: What transactions moved funds to or from a specific address on a PVM chain?
  - id: getV2NetworkByNetworkIdPvmByBlockchainIdTransactionsByTransactionId
    intent: Get a PVM transaction
    question: What are the details of a specific transaction on a PVM chain?
  - id: getV2NetworkByNetworkIdPvmByBlockchainIdTransactionsByTransactionIdInputs
    intent: List the inputs of a PVM transaction
    question: Which inputs funded a transaction on a PVM chain?
  - id: getV2NetworkByNetworkIdPvmByBlockchainIdTransactionsByTransactionIdOutputs
    intent: List the outputs of a PVM transaction
    question: Where did a PVM transaction send its outputs?
  phrasing_ops: 4
  slug: routescan-pvm-api
- baseURL: https://api.routescan.io
  baseurl_source: declared
  description: The Staking API from Routescan, for staking.
  name: Routescan Staking API
  phrasing_intents:
  - id: getV2NetworkByNetworkIdPvmByBlockchainIdStakingAddressByAddressId
    intent: Get staking info for an address on a PVM
    question: What is the staking balance and status of an address on a PVM chain?
  - id: getV2NetworkByNetworkIdPvmByBlockchainIdStakingAddressByAddressIdOverview
    intent: Get an address's monthly staking overview
    question: What does the monthly staking overview look like for a PVM address?
  - id: getV2NetworkByNetworkIdPvmByBlockchainIdStakingValidations
    intent: List validations on a PVM chain
    question: Which validators are active on a PVM chain?
  - id: getV2NetworkByNetworkIdPvmByBlockchainIdStakingValidationsByValidationId
    intent: Get a PVM validation
    question: What are the details of one validator on a PVM chain?
  - id: getV2NetworkByNetworkIdPvmByBlockchainIdStakingDelegations
    intent: List delegations on a PVM chain
    question: Who is delegating stake to validators on a PVM chain?
  - id: getV2NetworkByNetworkIdPvmByBlockchainIdStakingSubnets
    intent: List subnets on a PVM chain
    question: Which subnets exist on a PVM chain?
  - id: getV2NetworkByNetworkIdStakingAddressByAddressId
    intent: Get an address's staking details
    question: What are my staking positions and rewards?
  - id: getV2NetworkByNetworkIdStakingAddressByAddressIdOverview
    intent: Get an address's staking overview
    question: What is the staking overview for one address?
  phrasing_ops: 12
  slug: routescan-staking-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/routescan/capabilities/routescan-capability-edges.yml
  title: Routescan Business Capability Map
  type: CapabilityMap
  url: capabilities/routescan-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/routescan/conformance/routescan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/routescan-conformance.yml
- group: agent
  href: https://artifacts.apis.io/routescan/llms/routescan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/routescan-llms.txt
- group: other
  href: https://artifacts.apis.io/routescan/hosts/routescan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/routescan-hosts.yml
- group: other
  href: https://artifacts.apis.io/routescan/vendors/routescan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/routescan-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://routescan.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://routescan.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://routescan.io/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.routescan.io/getting-started/supported-chains
- group: docs
  title: ''
  type: Documentation
  url: https://docs.routescan.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/routescan
- group: auth
  href: https://artifacts.apis.io/routescan/authentication/routescan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/routescan-authentication.yml
- group: auth
  href: https://artifacts.apis.io/routescan/security/routescan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/routescan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://routescan.io/
- group: other
  href: https://artifacts.apis.io/routescan/privacy/routescan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/routescan-privacy-policy.yml
created: '2026-10-27'
description: 'Routescan is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-27'
name: Routescan
nav: Providers
network: true
overview: 'Routescan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including AVM API, Etherscan API, EVM API, and 4 more. Tagged areas include Company.


  The Routescan catalog on APIs.io includes 1 Spectral governance ruleset.


  Routescan''s developer surface includes pricing, getting-started guide, documentation, authentication, and 11 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Routescan API Rules
  rule_count: 8
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 1
  slug: routescan-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.45
  coverage:
    artifact_dirs: 21
    catalog_earned: 29.5
    catalog_earned_first_party: 0.0
    catalog_gap: 85.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 44.6
    developer_ergonomics: 32.6
    discoverability: 51.8
    operational_transparency: 4.8
  previous_composite: 31.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Routescan Authentication
  slug: routescan-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Routescan Domain Security
  slug: routescan-domain-security
  summary_line: TLSv1.3 · DMARC
slug: routescan
tags:
- Company
website: https://routescan.io/
---
