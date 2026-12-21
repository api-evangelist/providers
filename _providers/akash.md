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
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 72
  human_in_the_loop: 0
  name: Akash Network Agentic Access
  operation_count: 282
  slug: akash-agentic-access
  summary_line: 282 operations · 72 acting
api_count: 5
apis:
- description: REST API for programmatic deployment management on Akash Network with managed wallets and credit-card billing. Supports creating, listing, updating, and closing deployments via SDL manifests. Includes
  name: Akash Console Deployment API
  slug: akash-console-deployment-api
- description: Publicly accessible indexed API for querying provider information, GPU availability, resource statistics, and network-wide metrics. No authentication required. Returns real-time provider resource avai
  name: Akash Console Network Data API
  slug: akash-console-network-data-api
- description: Direct REST access to Akash blockchain state via gRPC-Gateway on port 1317. Exposes Cosmos SDK modules (auth, bank, staking, governance) and Akash-specific modules (deployment, market, provider, audit
  name: Akash Blockchain REST API
  slug: akash-blockchain-rest-api
- description: OpenAI-compatible AI inference API providing access to open-source LLMs hosted on decentralized compute across 80+ global datacenters. Supports chat completions with models including Llama 3.3-70B, De
  name: AkashML Inference API
  slug: akashml-inference-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Addresses API from Akash Network — 3 operation(s) for addresses.
  name: Akash Network Addresses API
  slug: akash-addresses-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Alert API from Akash Network — 2 operation(s) for alert.
  name: Akash Network Alert API
  slug: akash-alert-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Analytics API from Akash Network — 9 operation(s) for analytics.
  name: Akash Network Analytics API
  slug: akash-analytics-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The API Keys API from Akash Network — 2 operation(s) for api keys.
  name: Akash Network API Keys API
  slug: akash-api-keys-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Bank API from Akash Network — 4 operation(s) for bank.
  name: Akash Network Bank API
  slug: akash-bank-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Bid Screening API from Akash Network — 1 operation(s) for bid screening.
  name: Akash Network Bid Screening API
  slug: akash-bid-screening-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Bids API from Akash Network — 2 operation(s) for bids.
  name: Akash Network Bids API
  slug: akash-bids-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Billing API from Akash Network — 2 operation(s) for billing.
  name: Akash Network Billing API
  slug: akash-billing-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Blocks API from Akash Network — 4 operation(s) for blocks.
  name: Akash Network Blocks API
  slug: akash-blocks-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Certificate API from Akash Network — 1 operation(s) for certificate.
  name: Akash Network Certificate API
  slug: akash-certificate-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Chain API from Akash Network — 1 operation(s) for chain.
  name: Akash Network Chain API
  slug: akash-chain-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Deployment Settings API from Akash Network — 4 operation(s) for deployment settings.
  name: Akash Network Deployment Settings API
  slug: akash-deployment-settings-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The DeploymentAlert API from Akash Network — 1 operation(s) for deploymentalert.
  name: Akash Network DeploymentAlert API
  slug: akash-deploymentalert-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Deployments API from Akash Network — 9 operation(s) for deployments.
  name: Akash Network Deployments API
  slug: akash-deployments-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Distribution API from Akash Network — 8 operation(s) for distribution.
  name: Akash Network Distribution API
  slug: akash-distribution-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Gaia REST API from Akash Network — 1 operation(s) for gaia rest.
  name: Akash Network Gaia REST API
  slug: akash-gaia-rest-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Governance API from Akash Network — 12 operation(s) for governance.
  name: Akash Network Governance API
  slug: akash-governance-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Gpu API from Akash Network — 4 operation(s) for gpu.
  name: Akash Network Gpu API
  slug: akash-gpu-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The JWT Token API from Akash Network — 1 operation(s) for jwt token.
  name: Akash Network JWT Token API
  slug: akash-jwt-token-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Leases API from Akash Network — 2 operation(s) for leases.
  name: Akash Network Leases API
  slug: akash-leases-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Mint API from Akash Network — 3 operation(s) for mint.
  name: Akash Network Mint API
  slug: akash-mint-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The NotificationChannel API from Akash Network — 3 operation(s) for notificationchannel.
  name: Akash Network NotificationChannel API
  slug: akash-notificationchannel-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Other API from Akash Network — 3 operation(s) for other.
  name: Akash Network Other API
  slug: akash-other-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Payment API from Akash Network — 11 operation(s) for payment.
  name: Akash Network Payment API
  slug: akash-payment-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Proposals API from Akash Network — 2 operation(s) for proposals.
  name: Akash Network Proposals API
  slug: akash-proposals-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Providers API from Akash Network — 10 operation(s) for providers.
  name: Akash Network Providers API
  slug: akash-providers-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Query API from Akash Network — 74 operation(s) for query.
  name: Akash Network Query API
  slug: akash-query-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Service API from Akash Network — 9 operation(s) for service.
  name: Akash Network Service API
  slug: akash-service-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Slashing API from Akash Network — 3 operation(s) for slashing.
  name: Akash Network Slashing API
  slug: akash-slashing-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Staking API from Akash Network — 14 operation(s) for staking.
  name: Akash Network Staking API
  slug: akash-staking-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Tendermint RPC API from Akash Network — 5 operation(s) for tendermint rpc.
  name: Akash Network Tendermint RPC API
  slug: akash-tendermint-rpc-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Users API from Akash Network — 18 operation(s) for users.
  name: Akash Network Users API
  slug: akash-users-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Validators API from Akash Network — 2 operation(s) for validators.
  name: Akash Network Validators API
  slug: akash-validators-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Wallet API from Akash Network — 4 operation(s) for wallet.
  name: Akash Network Wallet API
  slug: akash-wallet-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The WalletSetting API from Akash Network — 1 operation(s) for walletsetting.
  name: Akash Network WalletSetting API
  slug: akash-walletsetting-api
- description: REST API for the managed Akash Console - deploy workloads with a managed wallet and credit-card billing, list and manage deployments, leases, and providers without needing to run a node or hold AKT di
  name: Akash Console API
  slug: console-api
- description: Indexed network data over REST - blocks, transactions, deployments, leases, providers, GPU availability, and marketplace stats. Used for analytics, provider discovery, and dashboards (the API powering
  name: Akash Network Data API
  slug: network-data-api
- description: Direct access to the Akash Cosmos-SDK chain over gRPC, REST (LCD), and Tendermint RPC. Used to query state, broadcast transactions, and stream events from a self-run or hosted Akash node.
  name: Akash Chain Node (gRPC / REST / RPC)
  slug: chain-grpc-rest-rpc
- description: HTTP API exposed by each Akash provider for lease management, manifest submission, log and event streaming, shell access, and service status. Used by tenants and tooling once a lease is established.
  name: Akash Provider API
  slug: provider-api
- description: Official Go SDK for the Akash chain - typed message types, client helpers for deployments, leases, and providers, AuthZ and fee-grant support, and the building blocks behind the akash CLI.
  name: Akash Blockchain SDK (Go)
  slug: sdk-go
- description: Official JavaScript / TypeScript SDK for building Akash applications and tooling - SDL parsing, wallet signing, deployment lifecycle, and lease management.
  name: Akashjs - Akash SDK (JavaScript / TypeScript)
  slug: sdk-js
- description: Reference command-line tool for the Akash network - keys, accounts, deployments, bids, leases, manifest send, and provider queries. Built on the Go SDK.
  name: Akash CLI
  slug: cli
- description: Hosted web console for browsing the marketplace, deploying SDL manifests, and managing leases - with optional managed wallet and credit-card billing.
  name: Akash Console (Web)
  slug: console
- baseURL: https://api.akashml.com
  baseurl_source: declared
  conformant_ops: 2
  description: Anthropic-compatible inference endpoints
  name: Akash Network Anthropic API
  slug: akash-anthropic-api
- baseURL: https://api.akashml.com
  baseurl_source: declared
  description: The Images API from Akash Network, for images.
  name: Akash Network Images API
  slug: akash-images-api
- baseURL: https://api.akashml.com
  baseurl_source: declared
  description: OpenAI-compatible chat and text completions
  name: Akash Network Inference API
  slug: akash-inference-api
- baseURL: https://api.akashml.com
  baseurl_source: declared
  description: Model listing and metadata
  name: Akash Network Models API
  slug: akash-models-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Auth API from Akash Network — 2 operation(s) for auth.
  name: Akash Network Auth API
  slug: akash-auth-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Transactions API from Akash Network — 7 operation(s) for transactions.
  name: Akash Network Transactions API
  slug: akash-transactions-api
artifact_total: 119
collections:
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses API
  slug: open-akash-addresses-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Alert API
  slug: open-akash-alert-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Analytics API
  slug: open-akash-analytics-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses API Keys API
  slug: open-akash-api-keys-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Auth API
  slug: open-akash-auth-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Bank API
  slug: open-akash-bank-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Bid Screening API
  slug: open-akash-bid-screening-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Bids API
  slug: open-akash-bids-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Billing API
  slug: open-akash-billing-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Blocks API
  slug: open-akash-blocks-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Certificate API
  slug: open-akash-certificate-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Chain API
  slug: open-akash-chain-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Deployment Settings API
  slug: open-akash-deployment-settings-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses DeploymentAlert API
  slug: open-akash-deploymentalert-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Deployments API
  slug: open-akash-deployments-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Distribution API
  slug: open-akash-distribution-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Gaia REST API
  slug: open-akash-gaia-rest-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Governance API
  slug: open-akash-governance-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Gpu API
  slug: open-akash-gpu-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses JWT Token API
  slug: open-akash-jwt-token-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Leases API
  slug: open-akash-leases-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Mint API
  slug: open-akash-mint-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses NotificationChannel API
  slug: open-akash-notificationchannel-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Other API
  slug: open-akash-other-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Payment API
  slug: open-akash-payment-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Proposals API
  slug: open-akash-proposals-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Providers API
  slug: open-akash-providers-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Query API
  slug: open-akash-query-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Service API
  slug: open-akash-service-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Slashing API
  slug: open-akash-slashing-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Staking API
  slug: open-akash-staking-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Tendermint RPC API
  slug: open-akash-tendermint-rpc-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Transactions API
  slug: open-akash-transactions-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Users API
  slug: open-akash-users-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Validators API
  slug: open-akash-validators-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Wallet API
  slug: open-akash-wallet-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses WalletSetting API
  slug: open-akash-walletsetting-api
common:
- group: commercial
  href: https://artifacts.apis.io/akash/plans/akash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/akash-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/akash/rules/akash-rules.yml
  title: ''
  type: Spectral
  url: rules/akash-rules.yml
- group: design
  href: https://artifacts.apis.io/akash/json-ld/akash-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/akash-context.jsonld
- group: design
  href: https://artifacts.apis.io/akash/vocabulary/akash-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/akash-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/akash/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/akash/data-model/akash-data-model.yml
  title: ''
  type: DataModel
  url: data-model/akash-data-model.yml
- group: design
  href: https://artifacts.apis.io/akash/errors/akash-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/akash-problem-types.yml
- group: design
  href: https://artifacts.apis.io/akash/conformance/akash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/akash-conformance.yml
- group: other
  href: https://artifacts.apis.io/akash/overlays/akash-anthropic-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/akash-anthropic-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/akash/llms/akash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/akash-llms.txt
- group: auth
  href: https://artifacts.apis.io/akash/well-known/akash-console-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/akash-console-security.txt
- group: agent
  href: https://artifacts.apis.io/akash/well-known/akash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/akash-well-known.yml
- group: other
  href: https://artifacts.apis.io/akash/hosts/akash-hosts.yml
  title: ''
  type: Hosts
  url: hosts/akash-hosts.yml
- group: build
  href: https://artifacts.apis.io/akash/integrations/akash-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/akash-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/akash/vendors/akash-vendors.yml
  title: ''
  type: Vendors
  url: vendors/akash-vendors.yml
- group: build
  href: https://artifacts.apis.io/akash/packages/akash-packages.yml
  title: ''
  type: Packages
  url: packages/akash-packages.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://akash.network/roadmap/
- group: operate
  href: https://artifacts.apis.io/akash/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/akash/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://akash.network/pricing/gpus/
- group: commercial
  href: https://artifacts.apis.io/akash/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: other
  href: https://artifacts.apis.io/akash/capabilities/akash-capability-edges.yml
  title: Akash Network Business Capability Map
  type: CapabilityMap
  url: capabilities/akash-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/akash/agentic-access/akash-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/akash-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/akash/security/akash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akash-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/akash/authentication/akash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/akash-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://akash.network
- group: docs
  title: ''
  type: Documentation
  url: https://akash.network/docs
- group: docs
  title: ''
  type: APIDocumentation
  url: https://akash.network/docs/api-documentation/getting-started/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/akash-network
- group: company
  title: ''
  type: Blog
  url: https://akash.network/blog
- group: operate
  title: ''
  type: Community
  url: https://akash.network/community
- group: operate
  title: ''
  type: Discord
  url: https://discord.akash.network
- group: operate
  title: ''
  type: Status
  url: https://stats.akash.network
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://akash.network/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/akash-network/node/releases
- group: build
  title: ''
  type: SDKs
  url: https://github.com/akash-network/chain-sdk
- group: other
  href: https://artifacts.apis.io/akash/privacy/akash-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/akash-privacy-policy.yml
coverage:
  checked: '2026-12-06'
  detail: Provider documentation is HTML pages without machine‑readable OpenAPI/Swagger files.
  evidence:
  - status: 200
    url: https://akash.network/docs/api-documentation/rest-api/providers-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-13'
description: Akash Network is a decentralized cloud computing marketplace that connects users with underutilized compute capacity from data centers and bare-metal providers worldwide. It enables deploying containerized workloads at 60-85% lower cost than traditional cloud providers. The platform offers REST APIs for deployment management, provider discovery, GPU availability, AI inference, and direct blockchain interaction via Cosmos SDK modules.
finops:
- has_sources: true
  method: derived
  name: Finops
  primary_unit: gpu hour
  service_category: ''
  slug: finops
  template: false
image: https://akash.network/favicon.ico
json_schemas:
- name: AlertCreateInput
  property_count: 1
  slug: akash-alert-create-input
- name: AlertListOutputResponse
  property_count: 2
  slug: akash-alert-list-output-response
- name: AlertOutputResponse
  property_count: 1
  slug: akash-alert-output-response
- name: AlertPatchInput
  property_count: 1
  slug: akash-alert-patch-input
- name: cosmos.tx.v1beta1.GetTxResponse
  property_count: 2
  slug: akash-cosmos-tx-v1beta1-get-tx-response
- name: cosmos.tx.v1beta1.GetTxsEventResponse
  property_count: 3
  slug: akash-cosmos-tx-v1beta1-get-txs-event-response
- name: cosmos.tx.v1beta1.SimulateRequest
  property_count: 2
  slug: akash-cosmos-tx-v1beta1-simulate-request
- name: DeploymentAlertCreateInput
  property_count: 1
  slug: akash-deployment-alert-create-input
- name: DeploymentAlertsResponse
  property_count: 1
  slug: akash-deployment-alerts-response
- name: NotificationChannelCreateDefaultInput
  property_count: 1
  slug: akash-notification-channel-create-default-input
- name: NotificationChannelCreateInput
  property_count: 1
  slug: akash-notification-channel-create-input
- name: NotificationChannelListOutput
  property_count: 2
  slug: akash-notification-channel-list-output
- name: NotificationChannelOutput
  property_count: 1
  slug: akash-notification-channel-output
- name: NotificationChannelPatchInput
  property_count: 1
  slug: akash-notification-channel-patch-input
- name: Redelegation
  property_count: 4
  slug: akash-redelegation
jsonld:
- class_count: 25
  name: Akash Context
  property_count: 26
  slug: akash-context
- class_count: 6
  name: Apis Context
  property_count: 2
  slug: apis
layout: provider
modified: '2026-06-13'
name: Akash Network
nav: Providers
network: true
overview: 'Akash Network publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 53 APIs, including Addresses API, Alert API, Analytics API, and 50 more. Tagged areas include Cloud Computing, Decentralized, Blockchain, Kubernetes, and GPU.


  The Akash Network catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  Akash Network''s developer surface includes pricing, authentication, documentation, GitHub presence, engineering blog, status page, changelog, and 30 more developer resources.'
plans:
- name: Akash Network Plans Pricing
  plan_count: 28
  slug: akash-plans-pricing
- name: Plans
  plan_count: 27
  slug: plans
random_paper: 0
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Akash Network API Rules
  rule_count: 53
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 12
  slug: akash-rules
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.22
  coverage:
    artifact_dirs: 38
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 62.4
    developer_ergonomics: 66.7
    discoverability: 83.9
    operational_transparency: 33.3
  previous_composite: 57.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 70.7
      derived: 0
      marker_coverage: 9.8
      total: 41
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/akash/akash-2026-06-20T171446.png
security:
- kind: authentication
  name: Akash Network Authentication
  slug: akash-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: Akash Network Domain Security
  slug: akash-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: akash-bank-transfer-and-balance
  slug: akash-bank-transfer-and-balance
- name: akash-payment-process
  slug: akash-payment-process
- name: akash-register-and-verify-user
  slug: akash-register-and-verify-user
- name: akash-start-trial-and-wallet-setup
  slug: akash-start-trial-and-wallet-setup
slug: akash
tags:
- Cloud Computing
- Decentralized
- Blockchain
- Kubernetes
- GPU
- Inference
- Cosmos
- Web3
website: https://akash.network
---
