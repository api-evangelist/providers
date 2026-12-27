---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 3
  name: Quant Network Agentic Access
  operation_count: 70
  slug: quant-agentic-access
  summary_line: 70 operations · 25 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  description: Self-service management of Overledger-issued API keys
  name: Quant Network API Keys API
  slug: quant-api-keys-api
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  description: Deployed smart contract registry and permissions
  name: Quant Network Contracts API
  slug: quant-contracts-api
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  description: Token deposit management
  name: Quant Network Deposits API
  slug: quant-deposits-api
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  description: Read-only state queries against Flow Apps
  name: Quant Network Flow Query API
  slug: quant-flow-query-api
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  description: Available Flow App definitions
  name: Quant Network Flow Registry API
  slug: quant-flow-registry-api
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  description: Multi-step Flow App session management
  name: Quant Network Flow Sessions API
  slug: quant-flow-sessions-api
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  description: Outbound webhook subscriptions and event replay
  name: Quant Network Flow Webhooks API
  slug: quant-flow-webhooks-api
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  conformant_ops: 2
  description: Liveness and readiness probes
  name: Quant Network Health API
  slug: quant-health-api
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  description: Network discovery
  name: Quant Network Networks API
  slug: quant-networks-api
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  description: DLT node management
  name: Quant Network Nodes API
  slug: quant-nodes-api
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  description: Prometheus metrics
  name: Quant Network Observability API
  slug: quant-observability-api
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  description: JSON-RPC proxy to the Fusion L2 (OP-Geth) **only**. For JSON-RPC against any other connected chain, use the Fusion Proxy's multi-DLT endpoint `/dlts/{dlt}/networks/{networkId}/rpc/{apiKey}` (see the f
  name: Quant Network RPC API
  slug: quant-rpc-api
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  description: Staking operations
  name: Quant Network Stakes API
  slug: quant-stakes-api
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  description: Token swap quotes and execution
  name: Quant Network Swaps API
  slug: quant-swaps-api
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  description: Subscribe to events emitted from / to an address
  name: Quant Network Tracker Address API
  slug: quant-tracker-address-api
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  description: Subscribe to a specific contract event signature
  name: Quant Network Tracker Event API
  slug: quant-tracker-event-api
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  description: Track a transaction's confirmation status with callback notifications
  name: Quant Network Tracker Transaction API
  slug: quant-tracker-transaction-api
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  description: Authenticated user profile and resource data
  name: Quant Network User API
  slug: quant-user-api
- baseURL: https://fusion-rollup.quant.dev
  baseurl_source: spec
  description: L2-to-L1 withdrawal lifecycle (initiate, prove, finalize)
  name: Quant Network Withdrawals API
  slug: quant-withdrawals-api
artifact_total: 54
common:
- group: other
  href: https://artifacts.apis.io/quant/capabilities/quant-capability-edges.yml
  title: Quant Network Business Capability Map
  type: CapabilityMap
  url: capabilities/quant-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/quant/agentic-access/quant-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quant-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/quant/rules/quant-rules.yml
  title: ''
  type: Spectral
  url: rules/quant-rules.yml
- group: design
  href: https://artifacts.apis.io/quant/json-ld/quant-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quant-context.jsonld
- group: design
  href: https://artifacts.apis.io/quant/vocabulary/quant-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quant-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/quant/data-model/quant-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quant-data-model.yml
- group: design
  href: https://artifacts.apis.io/quant/conventions/quant-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/quant-conventions.yml
- group: design
  href: https://artifacts.apis.io/quant/conventions/quant-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quant-conventions.yml
- group: design
  href: https://artifacts.apis.io/quant/errors/quant-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quant-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quant/conformance/quant-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quant-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quant/well-known/quant-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quant-well-known.yml
- group: other
  href: https://artifacts.apis.io/quant/hosts/quant-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quant-hosts.yml
- group: other
  href: https://artifacts.apis.io/quant/vendors/quant-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quant-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quant.network/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quant.network/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://quant.network/news/?filter=all
- group: auth
  href: https://artifacts.apis.io/quant/authentication/quant-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quant-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/quant/plans/quant-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quant-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quant/rate-limits/quant-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quant-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quant/finops/quant-finops.yml
  title: ''
  type: FinOps
  url: finops/quant-finops.yml
- group: auth
  href: https://artifacts.apis.io/quant/security/quant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quant-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quantnetwork
- group: company
  title: ''
  type: Website
  url: https://www.quant.network/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.overledger.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quantnetwork
- group: company
  title: ''
  type: Blog
  url: https://quant.network/feed/
- group: commercial
  href: https://artifacts.apis.io/quant/terms/quant-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quant-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quant/privacy/quant-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quant-privacy-policy.yml
created: '2025-02-12'
description: Quant Network is a blockchain interoperability company whose Overledger platform provides APIs to issue, connect, and monitor digital assets, smart contracts, transactions, and accounts across multiple distributed ledger technologies without requiring blockchain expertise.
finops:
- has_sources: false
  method: generated
  name: Quant Network Finops
  primary_unit: request
  service_category: API
  slug: quant-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quant.png
json_schemas:
- name: AddNodeRequest
  property_count: 4
  slug: quant-add-node-request
- name: AddressSubscription
  property_count: 8
  slug: quant-address-subscription
- name: ContractPermission
  property_count: 6
  slug: quant-contract-permission
- name: ContractVisibility
  property_count: 0
  slug: quant-contract-visibility
- name: CreateDepositRequest
  property_count: 7
  slug: quant-create-deposit-request
- name: DeployedContract
  property_count: 8
  slug: quant-deployed-contract
- name: Deposit
  property_count: 11
  slug: quant-deposit
- name: EventSubscription
  property_count: 9
  slug: quant-event-subscription
- name: EvmAddress
  property_count: 0
  slug: quant-evm-address
- name: FlowAppDetail
  property_count: 10
  slug: quant-flow-app-detail
- name: JsonRpcError
  property_count: 3
  slug: quant-json-rpc-error
- name: JsonRpcRequest
  property_count: 4
  slug: quant-json-rpc-request
- name: JsonRpcResponse
  property_count: 3
  slug: quant-json-rpc-response
- name: MintedApiKey
  property_count: 7
  slug: quant-minted-api-key
- name: Network
  property_count: 12
  slug: quant-network
- name: Node
  property_count: 9
  slug: quant-node
- name: PaginatedMeta
  property_count: 4
  slug: quant-paginated-meta
- name: Stake
  property_count: 6
  slug: quant-stake
- name: StepSpec
  property_count: 9
  slug: quant-step-spec
- name: Swap
  property_count: 17
  slug: quant-swap
- name: TrackerEvent
  property_count: 7
  slug: quant-tracker-event
- name: TrackerSubscribeRequest
  property_count: 2
  slug: quant-tracker-subscribe-request
- name: TxHash
  property_count: 0
  slug: quant-tx-hash
- name: UnsubscribeResult
  property_count: 3
  slug: quant-unsubscribe-result
- name: WebhookEvent
  property_count: 6
  slug: quant-webhook-event
- name: WebhookSubscription
  property_count: 5
  slug: quant-webhook-subscription
- name: WithdrawalRecord
  property_count: 25
  slug: quant-withdrawal-record
jsonld:
- class_count: 71
  name: Quant Context
  property_count: 171
  slug: quant-context
layout: provider
modified: '2026-04-28'
name: Quant Network
nav: Providers
network: true
overview: 'Quant Network publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including API Keys API, Contracts API, Deposits API, and 16 more. Tagged areas include Blockchain, Distributed Ledger, Interoperability, Overledger, and Smart Contracts.


  The Quant Network catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Quant Network''s developer surface includes authentication, engineering blog, and 26 more developer resources.'
plans:
- name: Quant Network Plans Pricing
  plan_count: 3
  slug: quant-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Quant Network Rate Limits
  slug: quant-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Quant Network API Rules
  rule_count: 14
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 4
  slug: quant-rules
score:
  band: developing
  composite: 45.2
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
    base: 45.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.19
  coverage:
    artifact_dirs: 31
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 46.5
    discoverability: 58.9
    operational_transparency: 26.2
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/quant/quant-2026-06-20T192412.png
security:
- kind: authentication
  name: Quant Network Authentication
  slug: quant-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Quant Network Domain Security
  slug: quant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quant
tags:
- Blockchain
- Distributed Ledger
- Interoperability
- Overledger
- Smart Contracts
- Digital Assets
- Web3
website: https://www.quant.network/
---
