---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
  score: 51.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: BVNK Agentic Access
  operation_count: 54
  slug: bvnk-agentic-access
  summary_line: 54 operations · 18 acting
api_count: 2
apis:
- description: The BVNK Cards API issues and manages virtual cards linked to BVNK wallets — card creation, renewal, cancellation, freeze/unfreeze, spend limits, eligibility checks, sensitive-card-detail tokens, card
  name: BVNK Cards API
  slug: bvnk-cards-api
- baseURL: https://api.bvnk.com
  baseurl_source: declared
  description: Create and manage addresses
  name: BVNK Address API
  phrasing_intents:
  - id: listAddresses
    intent: List addresses in an asset pool
    question: Which addresses exist in a given asset pool?
  - id: createAddress
    intent: Create a new address
    question: How do I generate a new deposit address for a customer?
  - id: validateAddress
    intent: Validate a blockchain address
    question: Is this blockchain address valid?
  - id: getAddress
    intent: Get an address
    question: What are the details of one address?
  - id: listTags
    intent: List tags on an address
    question: Which tags are set on an address?
  phrasing_ops: 5
  slug: bvnk-address-api
- baseURL: https://api.bvnk.com
  baseurl_source: declared
  description: Create and manage asset pools
  name: BVNK Asset Pool API
  phrasing_intents:
  - id: listAssetPools
    intent: List digital asset pools
    question: Which digital asset pools exist?
  - id: createAssetPool
    intent: Create a digital asset pool
    question: How do I create a pool to hold digital assets?
  - id: deleteAssetPool
    intent: Delete an unused asset pool
    question: Can I delete an asset pool that has no addresses or transactions?
  - id: getAssetPool
    intent: Get a digital asset pool
    question: What are the details of one asset pool?
  - id: updateAssetPool
    intent: Update an asset pool
    question: How do I rename an existing asset pool?
  - id: getAssetPoolMaxWithdrawableAmount
    intent: Get the max withdrawable amount from a pool
    question: What is the largest amount I can withdraw from an asset pool?
  - id: getAssetPoolBalance
    intent: Get an asset pool's balance
    question: How much of a given asset is in an asset pool?
  - id: getAssetPoolSummary
    intent: Summarize all asset pools
    question: What is the overall summary across all my asset pools?
  phrasing_ops: 8
  slug: bvnk-asset-pool-api
- baseURL: https://api.bvnk.com
  baseurl_source: declared
  description: The Channels API from BVNK — 4 operation(s) for channels.
  name: BVNK Channels API
  phrasing_intents:
  - id: getApiV2Channel
    intent: List a merchant's payment channels
    question: Which payment channels does a merchant have set up?
  - id: postApiV2Channel
    intent: Create a payment channel
    question: How do I create a channel so customers can pay me?
  - id: getApiV2ChannelByUuid
    intent: Get a payment channel
    question: What are the details of one payment channel?
  - id: getApiV2ChannelPaymentByUuid
    intent: Get a payment made to a channel
    question: How do I see a single payment that came in to a channel?
  - id: getApiV2ChannelPayment
    intent: List payments to a merchant's channels
    question: Which payments have come in to a merchant's channels?
  phrasing_ops: 5
  slug: bvnk-channels-api
- baseURL: https://api.bvnk.com
  baseurl_source: declared
  conformant_ops: 3
  description: The Currencies API from BVNK — 3 operation(s) for currencies.
  name: BVNK Currencies API
  phrasing_intents:
  - id: listCurrenciesCrypto
    intent: List cryptocurrencies available for payments
    question: Which cryptocurrencies can end users choose when paying?
  - id: listCurrenciesFiat
    intent: List fiat currencies for payment pages
    question: Which fiat currencies can I display on a payment page?
  - id: listCurrenciesDeposit
    intent: List currencies for new wallets
    question: Which currencies can I use to create a new wallet?
  phrasing_ops: 3
  slug: bvnk-currencies-api
- baseURL: https://api.bvnk.com
  baseurl_source: declared
  description: Create and manage data exports
  name: BVNK Export API
  phrasing_intents:
  - id: getExports
    intent: List balance exports
    question: Which balance exports have been run and when?
  - id: createBalanceExport
    intent: Export balances to CSV
    question: How do I export balances for an asset pool as CSV?
  - id: getExport
    intent: Download a balance export
    question: Where do I download the CSV of a balance export?
  phrasing_ops: 3
  slug: bvnk-export-api
- baseURL: https://api.bvnk.com
  baseurl_source: declared
  description: Network fee estimation
  name: BVNK Fee API
  phrasing_intents:
  - id: estimateTransactionFee
    intent: Estimate a blockchain transaction fee
    question: How much will it cost to send a transaction on a given network?
  phrasing_ops: 1
  slug: bvnk-fee-api
- baseURL: https://api.bvnk.com
  baseurl_source: declared
  description: Create and manage key-pairs
  name: BVNK Key Pair API
  phrasing_intents:
  - id: listKeyPairs
    intent: List key pairs in an asset pool
    question: Which key pairs exist in my asset pool?
  - id: createKeyPair
    intent: Create a key pair for an asset pool
    question: How do I generate a new key pair for a pool?
  - id: getKeyPair
    intent: Get a key pair
    question: What are the details of a key pair?
  phrasing_ops: 3
  slug: bvnk-key-pair-api
- baseURL: https://api.bvnk.com
  baseurl_source: declared
  description: The Merchant IDs API from BVNK — 1 operation(s) for merchant ids.
  name: BVNK Merchant IDs API
  phrasing_intents:
  - id: merchantIdList
    intent: List my merchant IDs
    question: Which merchant IDs have I set up on my account?
  - id: merchantIdCreate
    intent: Create a merchant ID
    question: How do I create a merchant ID to receive pay-ins and pay-outs?
  phrasing_ops: 2
  slug: bvnk-merchant-ids-api
- baseURL: https://api.bvnk.com
  baseurl_source: declared
  description: The Network API from BVNK — 1 operation(s) for network.
  name: BVNK Network API
  phrasing_intents:
  - id: getNetworks
    intent: List supported blockchains and assets
    question: Which blockchains and their native assets does the network support?
  phrasing_ops: 1
  slug: bvnk-network-api
- baseURL: https://api.bvnk.com
  baseurl_source: declared
  description: The Payments API from BVNK — 3 operation(s) for payments.
  name: BVNK Payments API
  phrasing_intents:
  - id: getApiV1PaySummary
    intent: List a merchant's payments
    question: How do I see all payments made by a merchant?
  - id: postApiV1PaySummary
    intent: Create a payment
    question: How do I create a payment to collect money from a customer?
  - id: getApiV1PayByUuidSummary
    intent: Get a payment by UUID
    question: How do I look up a payment when I only have its UUID?
  - id: putApiV1PayValidate
    intent: Validate a crypto payout address
    question: How do I check that a crypto address is valid before sending a payout?
  phrasing_ops: 4
  slug: bvnk-payments-api
- baseURL: https://api.bvnk.com
  baseurl_source: declared
  description: The Return API from BVNK — 1 operation(s) for return.
  name: BVNK Return API
  phrasing_intents:
  - id: createReturnTransactionRequest
    intent: Return funds deposited to a digital wallet
    question: How do I return funds that were deposited to a digital wallet?
  phrasing_ops: 1
  slug: bvnk-return-api
- baseURL: https://api.bvnk.com
  baseurl_source: declared
  description: Manage screening requests
  name: BVNK Screening API
  phrasing_intents:
  - id: manuallyActionHeldTransfer
    intent: Approve or reject a held transfer
    question: Can I approve a transfer that is currently held?
  - id: listScreenings
    intent: List screening results for transfers
    question: Which transfers were flagged by screening?
  phrasing_ops: 2
  slug: bvnk-screening-api
- baseURL: https://api.bvnk.com
  baseurl_source: declared
  description: The Trading and Conversions API from BVNK — 4 operation(s) for trading and conversions.
  name: BVNK Trading and Conversions API
  phrasing_intents:
  - id: quoteCreate
    intent: Get a quote to convert between wallets
    question: How do I get an estimate of how much I'll receive when converting between wallets?
  - id: quoteAccept
    intent: Execute a quote
    question: How do I turn a quote into a conversion between wallets?
  - id: quoteRead
    intent: Get a quote
    question: What are the details of a specific quote?
  - id: quoteList
    intent: List quotes for a merchant
    question: Which conversion quotes have been created for a merchant?
  phrasing_ops: 4
  slug: bvnk-trading-and-conversions-api
- baseURL: https://api.bvnk.com
  baseurl_source: declared
  description: Create and manage transactions
  name: BVNK Transaction API
  phrasing_intents:
  - id: claimTransaction
    intent: Claim a blockchain transaction
    question: How do I claim a transaction that already exists on the blockchain?
  - id: listTransactions
    intent: List transactions in an asset pool
    question: Which transactions have happened in an asset pool?
  - id: getTransactionById
    intent: Get a transaction
    question: What are the details of one transaction?
  phrasing_ops: 3
  slug: bvnk-transaction-api
- baseURL: https://api.bvnk.com
  baseurl_source: declared
  description: The Transaction Request API from BVNK — 3 operation(s) for transaction request.
  name: BVNK Transaction Request API
  phrasing_intents:
  - id: listTransactionRequests
    intent: List transaction requests
    question: Which blockchain transactions are waiting for approval?
  - id: createTransaction
    intent: Create a digital asset transaction
    question: How do I move crypto assets from one address to another on Layer1?
  - id: createStakingTransaction
    intent: Stake crypto on a network
    question: How do I stake crypto on a blockchain network?
  - id: getTransactionRequestById
    intent: Get a transaction request
    question: What are the details of one transaction request?
  phrasing_ops: 4
  slug: bvnk-transaction-request-api
- baseURL: https://api.bvnk.com
  baseurl_source: declared
  description: The Wallets API from BVNK — 4 operation(s) for wallets.
  name: BVNK Wallets API
  phrasing_intents:
  - id: walletList
    intent: List my wallets
    question: Which wallets exist on my account?
  - id: walletCreate
    intent: Create a wallet
    question: How do I open a new wallet in a given currency?
  - id: walletRGet
    intent: Get a wallet
    question: What are the details of one wallet?
  - id: walletBalanceList
    intent: List wallet balances
    question: What are the current balances of my wallets?
  - id: transactionReport
    intent: Export wallet transaction history
    question: How do I download my wallet transaction history as CSV or JSON?
  phrasing_ops: 5
  slug: bvnk-wallets-api
artifact_total: 47
asyncapis:
- description: ''
  name: Bvnk Webhooks
  slug: bvnk-webhooks
collections:
- collection_type: open
  name: Digital Asset Address API
  slug: open-bvnk-address-api
- collection_type: open
  name: Digital Asset Asset Pool API
  slug: open-bvnk-asset-pool-api
- collection_type: open
  name: BVNK API Endpoints Channels API
  slug: open-bvnk-channels-api
- collection_type: open
  name: BVNK API Endpoints Currencies API
  slug: open-bvnk-currencies-api
- collection_type: open
  name: Digital Asset Export API
  slug: open-bvnk-export-api
- collection_type: open
  name: Digital Asset Fee API
  slug: open-bvnk-fee-api
- collection_type: open
  name: Digital Asset Key Pair API
  slug: open-bvnk-key-pair-api
- collection_type: open
  name: BVNK API Endpoints Merchant IDs API
  slug: open-bvnk-merchant-ids-api
- collection_type: open
  name: Digital Asset Network API
  slug: open-bvnk-network-api
- collection_type: open
  name: BVNK API Endpoints Payments API
  slug: open-bvnk-payments-api
- collection_type: open
  name: Digital Asset Return API
  slug: open-bvnk-return-api
- collection_type: open
  name: Digital Asset Screening API
  slug: open-bvnk-screening-api
- collection_type: open
  name: BVNK API Endpoints Trading and Conversions API
  slug: open-bvnk-trading-and-conversions-api
- collection_type: open
  name: Digital Asset Transaction API
  slug: open-bvnk-transaction-api
- collection_type: open
  name: Digital Asset Transaction Request API
  slug: open-bvnk-transaction-request-api
- collection_type: open
  name: BVNK API Endpoints Wallets API
  slug: open-bvnk-wallets-api
common:
- group: other
  href: https://artifacts.apis.io/bvnk/capabilities/bvnk-capability-edges.yml
  title: BVNK Business Capability Map
  type: CapabilityMap
  url: capabilities/bvnk-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bvnk/overlays/bvnk-api-endpoints-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bvnk-api-endpoints-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.bvnk.com/
- group: auth
  href: https://artifacts.apis.io/bvnk/security/bvnk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bvnk-trust-center.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bvnk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bvnk.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bvnk.com/bvnk/api-explorer/endpoints/bvnk-api-endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bvnk.com/bvnk/get-started/get-started-w-bvnk
- group: operate
  title: ''
  type: Support
  url: https://help.bvnk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.bvnk.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bvnk
- group: start
  title: ''
  type: SignUp
  url: https://app.bvnk.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.bvnk.com/hc/en-us/articles/7662073461394-Website-Terms-of-Use-Cookies-Policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.bvnk.com/hc/en-us/articles/7662076884882-Privacy-Policy
- group: build
  title: ''
  type: Postman
  url: https://docs.bvnk.com/postman/bvnk-api-endpoints.postman_collection.json
- group: operate
  title: ''
  type: StatusPage
  url: https://bvnk.status.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.bvnk.com/changelog
- group: auth
  title: ''
  type: Compliance
  url: https://www.bvnk.com/compliance
- group: agent
  href: https://artifacts.apis.io/bvnk/llms/bvnk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bvnk-llms.txt
- group: build
  href: https://artifacts.apis.io/bvnk/packages/bvnk-packages.yml
  title: ''
  type: Packages
  url: packages/bvnk-packages.yml
- group: build
  href: https://artifacts.apis.io/bvnk/packages/bvnk-packages.yml
  title: ''
  type: SDKs
  url: packages/bvnk-packages.yml
- group: agent
  href: https://artifacts.apis.io/bvnk/well-known/bvnk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bvnk-well-known.yml
- group: agent
  href: https://artifacts.apis.io/bvnk/mcp/bvnk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bvnk-mcp.yml
- group: build
  href: https://artifacts.apis.io/bvnk/mcp/bvnk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bvnk-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/bvnk/asyncapi/bvnk-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bvnk-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/bvnk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bvnk/conformance/bvnk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bvnk-conformance.yml
- group: design
  href: https://artifacts.apis.io/bvnk/errors/bvnk-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/bvnk-error-codes.yml
- group: design
  href: https://artifacts.apis.io/bvnk/lifecycle/bvnk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bvnk-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bvnk/lifecycle/bvnk-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bvnk-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/bvnk/scopes/bvnk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bvnk-scopes.yml
- group: auth
  href: https://artifacts.apis.io/bvnk/authentication/bvnk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bvnk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bvnk/security/bvnk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bvnk-domain-security.yml
- group: start
  href: https://artifacts.apis.io/bvnk/sandbox/bvnk-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bvnk-sandbox.yml
- group: design
  href: https://artifacts.apis.io/bvnk/conventions/bvnk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bvnk-conventions.yml
- group: design
  href: https://artifacts.apis.io/bvnk/conventions/bvnk-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bvnk-conventions.yml
- group: build
  href: https://artifacts.apis.io/bvnk/cli/bvnk-cli.yml
  title: ''
  type: CLI
  url: cli/bvnk-cli.yml
- group: design
  href: https://artifacts.apis.io/bvnk/components/bvnk-components.yml
  title: ''
  type: Components
  url: components/bvnk-components.yml
- group: design
  href: https://artifacts.apis.io/bvnk/data-model/bvnk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bvnk-data-model.yml
- group: agent
  href: https://artifacts.apis.io/bvnk/agentic-access/bvnk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bvnk-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bvnk/changelog/bvnk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bvnk-changelog.yml
- group: design
  href: https://artifacts.apis.io/bvnk/errors/bvnk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bvnk-problem-types.yml
- group: commercial
  href: https://artifacts.apis.io/bvnk/terms/bvnk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bvnk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bvnk/compliance/bvnk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bvnk-compliance.yml
- group: other
  href: https://artifacts.apis.io/bvnk/eligibility/bvnk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bvnk-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bvnk/data-license/bvnk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bvnk-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bvnk/agent-wallet-cli
created: '2026-08-08'
description: BVNK is a stablecoin payments infrastructure company that lets businesses move money between fiat and stablecoins over a single API. The platform covers merchant crypto payment collection through payment links and blockchain channels, embedded stablecoin wallets and named virtual accounts (vIBAN) in EUR, GBP and USD, fiat pay-ins and payouts over SWIFT, ACH, Fedwire and local rails, on-ramp and off-ramp conversion, card issuing, treasury and trading, plus customer onboarding, compliance and Travel Rule workflows. Developers integrate over a REST API authenticated with Hawk HMAC-SHA256 request signing, with webhooks for every payment, wallet, card and onboarding lifecycle event, a full sandbox with a payment simulator, and a Postman collection generated from the OpenAPI. BVNK operates as a regulated EMI in the UK (FCA) and Malta (MFSA), is ISO 27001:2022 and SOC 2 Type II certified, and also runs the Layer1 institutional digital-asset platform.
image: https://cdn.prod.website-files.com/66dacc76fb28939d860bf57c/66fc3ae406ca2e2c41d2ccff_og-image.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 4 tools listed.
  name: BVNK MCP Server
  slug: layer1-digital-mcp
modified: '2026-08-08'
name: BVNK
nav: Providers
network: true
overview: 'BVNK publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Address API, Asset Pool API, Channels API, and 14 more. Tagged areas include Company, Payments, Stablecoins, Cryptocurrency, and Wallets.


  The BVNK catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  BVNK''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 40 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: BVNK API Rules
  rule_count: 65
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 9
  slug: bvnk-rules
scopes:
- name: BVNK Scopes
  scope_count: 156
  slug: bvnk-scopes
  summary_line: 156 scopes · clientCredentials
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.7
      facet: regulatory
      mean: 19.5
      score: 30.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.75
  coverage:
    artifact_dirs: 38
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 59.3
    developer_ergonomics: 76.2
    discoverability: 71.7
    operational_transparency: 47.6
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 37.5
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: dora
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bvnk/bvnk-2026-08-17T080753.png
security:
- kind: authentication
  name: BVNK Authentication
  slug: bvnk-authentication
  summary_line: apiKey/http/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: BVNK Domain Security
  slug: bvnk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: BVNK Trust Center
  slug: bvnk-trust-center
  summary_line: ISO 27001:2022, SOC 2 Type II
skill_count: 6
skills:
- name: Create a BVNK wallet and read its balance
  slug: bvnk-create-wallet-and-check-balance
  url: https://artifacts.apis.io/bvnk/skills/bvnk-create-wallet-and-check-balance.md
- name: Review and action a held Layer1 transfer
  slug: bvnk-layer1-action-held-screening
  url: https://artifacts.apis.io/bvnk/skills/bvnk-layer1-action-held-screening.md
- name: Manage a Layer1 asset pool
  slug: bvnk-layer1-manage-asset-pool
  url: https://artifacts.apis.io/bvnk/skills/bvnk-layer1-manage-asset-pool.md
- name: Send a digital asset with Layer1
  slug: bvnk-layer1-send-digital-asset
  url: https://artifacts.apis.io/bvnk/skills/bvnk-layer1-send-digital-asset.md
- name: Set up a BVNK merchant and pull a transaction report
  slug: bvnk-onboard-merchant-and-report
  url: https://artifacts.apis.io/bvnk/skills/bvnk-onboard-merchant-and-report.md
- name: Quote and convert currency on BVNK
  slug: bvnk-quote-and-convert
  url: https://artifacts.apis.io/bvnk/skills/bvnk-quote-and-convert.md
slug: bvnk
tags:
- Company
- Payments
- Stablecoins
- Cryptocurrency
- Wallets
- Virtual Accounts
- Cross-Border Payments
- Financial Services
- Cards
- Digital Assets
- Banking
- Compliance
website: https://www.bvnk.com/
---
