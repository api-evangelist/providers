---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.utila.io
  baseurl_source: declared
  description: The Address Book API from Utila — 5 operation(s) for address book.
  name: Utila Address Book API
  phrasing_intents:
  - id: AddressBook_ListAddressBookEntries
    intent: List address book entries in a vault
    question: How do I list all the address book entries stored in a vault?
  - id: AddressBook_BatchGetAddressBookEntries
    intent: Get several address book entries by name
    question: How do I fetch multiple address book entries by their resource names at once?
  - id: AddressBook_BatchCreateAddressBookEntries
    intent: Create address book entries in bulk
    question: How do I add many address book entries to a vault in one request?
  - id: AddressBook_BatchCreateUnsignedAddressBookEntries
    intent: Batch create address book entries without entry signatures
    question: Is there a way to bulk add address book entries that skips per-entry vault signatures?
  - id: AddressBook_BatchAddAddressBookEntriesToGroup
    intent: Add existing address book entries to a group
    question: How do I add several existing address book entries to an address book entry group?
  phrasing_ops: 5
  slug: utila-address-book-api
- baseURL: https://api.utila.io
  baseurl_source: declared
  description: The Assets API from Utila — 3 operation(s) for assets.
  name: Utila Assets API
  phrasing_intents:
  - id: Assets_GetAsset
    intent: Get an asset by ID
    question: How do I look up a single asset by its ID?
  - id: Assets_BatchGetAssets
    intent: Get several assets by name
    question: Can I fetch multiple assets in one request by their resource names?
  - id: Assets_GetVaultAsset
    intent: Get an asset in a vault
    question: How do I fetch an imported token or custom chain token from a vault?
  phrasing_ops: 3
  slug: utila-assets-api
- baseURL: https://api.utila.io
  baseurl_source: declared
  description: The Balances API from Utila — 5 operation(s) for balances.
  name: Utila Balances API
  phrasing_intents:
  - id: Balances_QueryBalances
    intent: List balances across all wallets in a vault
    question: What is the total balance of every wallet in my vault?
  - id: Balances_QueryWalletBalances
    intent: List balances in one wallet
    question: How much does a single wallet hold?
  - id: Balances_QueryWalletAddressBalances
    intent: Get balances of a wallet address
    question: How do I see how much of each asset my wallet address holds?
  - id: Balances_RefreshAssetAddressBalance
    intent: Refresh a single address's balance for an asset
    question: How do I force a stale address balance to refresh?
  - id: Balances_QueryWalletUTXOs
    intent: List UTXOs in a wallet
    question: Which unspent transaction outputs does a wallet hold?
  phrasing_ops: 5
  slug: utila-balances-api
- baseURL: https://api.utila.io
  baseurl_source: declared
  description: The Blockchains API from Utila — 4 operation(s) for blockchains.
  name: Utila Blockchains API
  phrasing_intents:
  - id: Blockchains_GetNetwork
    intent: Get a blockchain network
    question: What are the details of a specific blockchain network?
  - id: Blockchains_ListNetworks
    intent: List blockchains available for use
    question: Which blockchains can I use for transactions?
  - id: Blockchains_ListVaultNetworks
    intent: List networks available to a vault
    question: Which networks can a particular vault use?
  - id: Blockchains_GetLatestBatchContract
    intent: Get the latest batch contract
    question: What is the latest batch contract for a network?
  phrasing_ops: 4
  slug: utila-blockchains-api
- baseURL: https://api.utila.io
  baseurl_source: declared
  description: The Transactions API from Utila — 11 operation(s) for transactions.
  name: Utila Transactions API
  phrasing_intents:
  - id: Transactions_GetTransaction
    intent: Get a vault transaction
    question: How do I look up one transaction in a vault?
  - id: Transactions_BatchGetTransactions
    intent: Fetch several vault transactions at once
    question: Can I fetch multiple transactions by their resource names in one call?
  - id: Transactions_ListTransactions
    intent: List all transactions in a vault
    question: What transactions are in my vault?
  - id: Transactions_InitiateTransaction
    intent: Start a new vault transaction
    question: How do I create a new transaction in a vault?
  - id: Transactions_VoteOnTransactionRequest
    intent: Vote on a transaction request
    question: How do I vote on a transaction request that's waiting for approval?
  - id: Transactions_EstimateTransactionFee
    intent: Estimate a transaction's fee
    question: How much will a transaction cost before I create it?
  - id: Transactions_GetLatestTransactionSimulation
    intent: Get the latest simulation of a transaction
    question: What would a transaction have cost if I ran it on-chain?
  - id: Transactions_CancelTransaction
    intent: Cancel an unsigned vault transaction
    question: How do I cancel a transaction before it's signed?
  phrasing_ops: 11
  slug: utila-transactions-api
- baseURL: https://api.utila.io
  baseurl_source: declared
  description: The Vaults API from Utila — 2 operation(s) for vaults.
  name: Utila Vaults API
  phrasing_intents:
  - id: Vaults_GetVault
    intent: Get a vault
    question: How do I look up one vault by its ID?
  - id: Vaults_ListVaults
    intent: List all vaults
    question: Which vaults can I access?
  phrasing_ops: 2
  slug: utila-vaults-api
- baseURL: https://api.utila.io
  baseurl_source: declared
  description: The Wallets API from Utila — 10 operation(s) for wallets.
  name: Utila Wallets API
  phrasing_intents:
  - id: Wallets_ListWallets
    intent: List wallets in a vault
    question: Which wallets are in my vault?
  - id: Wallets_CreateWallet
    intent: Create a wallet in a vault
    question: How do I create a new wallet in a vault?
  - id: Wallets_GetWallet
    intent: Get a wallet by name
    question: What is the converted value of a wallet?
  - id: Wallets_BatchGetWallets
    intent: Get several wallets by name
    question: Can I fetch many wallets at once by their resource names?
  - id: Wallets_ArchiveWallet
    intent: Archive a wallet
    question: How do I archive a wallet I no longer use?
  - id: Wallets_BatchArchiveWallets
    intent: Archive many wallets at once
    question: Can I archive up to 1000 wallets in one request?
  - id: Wallets_UnarchiveWallet
    intent: Unarchive a wallet
    question: How do I bring an archived wallet back?
  - id: Wallets_BatchUnarchiveWallets
    intent: Unarchive many wallets at once
    question: Can I unarchive up to 1000 wallets in one call?
  phrasing_ops: 12
  slug: utila-wallets-api
artifact_total: 32
asyncapis:
- description: ''
  name: Utila Webhooks
  slug: utila-webhooks
collections:
- collection_type: postman
  name: Utila Address Book API
  slug: postman-utila-address-book-api
- collection_type: postman
  name: Utila Address Book Assets API
  slug: postman-utila-assets-api
- collection_type: postman
  name: Utila Address Book Balances API
  slug: postman-utila-balances-api
- collection_type: postman
  name: Utila Address Book Blockchains API
  slug: postman-utila-blockchains-api
- collection_type: postman
  name: Utila Address Book Transactions API
  slug: postman-utila-transactions-api
- collection_type: postman
  name: Utila Address Book Vaults API
  slug: postman-utila-vaults-api
- collection_type: postman
  name: Utila Address Book Wallets API
  slug: postman-utila-wallets-api
- collection_type: open
  name: Utila Address Book API
  slug: open-utila-address-book-api
- collection_type: open
  name: Utila Address Book Assets API
  slug: open-utila-assets-api
- collection_type: open
  name: Utila Address Book Balances API
  slug: open-utila-balances-api
- collection_type: open
  name: Utila Address Book Blockchains API
  slug: open-utila-blockchains-api
- collection_type: open
  name: Utila Address Book Transactions API
  slug: open-utila-transactions-api
- collection_type: open
  name: Utila Address Book Vaults API
  slug: open-utila-vaults-api
- collection_type: open
  name: Utila Address Book Wallets API
  slug: open-utila-wallets-api
common:
- group: other
  href: https://artifacts.apis.io/utila/capabilities/utila-capability-edges.yml
  title: Utila Business Capability Map
  type: CapabilityMap
  url: capabilities/utila-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/utila/plans/utila-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/utila-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/utila/overlays/utila-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/utila-v2-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/utila/overview
- group: company
  title: ''
  type: Website
  url: https://utila.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.utila.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.utila.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.utila.io/reference/api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.utila.io/reference/example-client
- group: company
  title: ''
  type: Blog
  url: https://utila.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/utila-io
- group: commercial
  title: ''
  type: Pricing
  url: https://utila.io/pricing
- group: start
  title: ''
  type: Login
  url: https://console.utila.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://utila.io/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://utila.io/legal/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://utila.io/contact
- group: operate
  title: ''
  type: Support
  url: https://support.utila.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.utila.io/
- group: auth
  href: https://artifacts.apis.io/utila/security/utila-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/utila-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.utila.io/
- group: auth
  href: https://artifacts.apis.io/utila/security/utila-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/utila-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/utila/authentication/utila-authentication.yml
  title: ''
  type: Authentication
  url: authentication/utila-authentication.yml
- group: design
  href: https://artifacts.apis.io/utila/errors/utila-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/utila-problem-types.yml
- group: design
  href: https://artifacts.apis.io/utila/lifecycle/utila-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/utila-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/utila/lifecycle/utila-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/utila-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/utila/changelog/utila-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/utila-changelog.yml
- group: design
  href: https://artifacts.apis.io/utila/conventions/utila-conventions.yml
  title: ''
  type: Conventions
  url: conventions/utila-conventions.yml
- group: design
  href: https://artifacts.apis.io/utila/conformance/utila-conformance.yml
  title: ''
  type: Conformance
  url: conformance/utila-conformance.yml
- group: build
  href: https://artifacts.apis.io/utila/cli/utila-cli.yml
  title: ''
  type: CLI
  url: cli/utila-cli.yml
- group: design
  href: https://artifacts.apis.io/utila/asyncapi/utila-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/utila-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/utila/mcp/utila-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/utila-mcp.yml
- group: agent
  href: https://artifacts.apis.io/utila/llms/utila-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/utila-llms.txt
- group: agent
  href: https://artifacts.apis.io/utila/well-known/utila-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/utila-well-known.yml
- group: build
  href: https://artifacts.apis.io/utila/packages/utila-packages.yml
  title: ''
  type: Packages
  url: packages/utila-packages.yml
- group: build
  href: https://artifacts.apis.io/utila/packages/utila-packages.yml
  title: ''
  type: SDKs
  url: packages/utila-packages.yml
- group: agent
  href: https://artifacts.apis.io/utila/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/utila/data-model/utila-data-model.yml
  title: ''
  type: DataModel
  url: data-model/utila-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/utila/terms/utila-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/utila-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/utila/privacy/utila-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/utila-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/utila/compliance/utila-compliance.yml
  title: ''
  type: Attestations
  url: compliance/utila-compliance.yml
- group: other
  href: https://artifacts.apis.io/utila/eligibility/utila-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/utila-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/utila/ai-preferences/utila-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/utila-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/utila/data-license/utila-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/utila-data-license.yml
created: '2026-07-17'
description: Utila is an institutional digital asset wallet and stablecoin infrastructure platform for fintechs and enterprises. Built on MPC (multi-party computation) key management, it provides secure custody with policy-driven governance, embedded compliance and AML screening, and a resource-oriented REST API for programmatically managing vaults, MPC wallets, addresses, balances, and transactions across many blockchains — including sponsored (gas-abstracted) transfers, transaction simulation, an automated Co-Signer for signing workflows, webhooks, and a first-party CLI.
finops:
- has_sources: true
  method: derived
  name: Utila Finops
  primary_unit: subscription
  service_category: ''
  slug: utila-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/utila.png
layout: provider
modified: '2026-07-21'
name: Utila
nav: Providers
network: true
overview: 'Utila publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Address Book API, Assets API, Balances API, and 4 more. Tagged areas include Company, Web3, Digital Assets, Stablecoins, and Custody.


  The Utila catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Utila''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, support, authentication, and 36 more developer resources.'
plans:
- name: Utila Plans Pricing
  plan_count: 2
  slug: utila-plans-pricing
- name: Utila Price Estimates
  plan_count: 0
  slug: utila-price-estimates
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Utila API Rules
  rule_count: 50
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 9
  slug: utila-rules
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.58
      facet: regulatory
      mean: 19.5
      score: 23.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.14
  coverage:
    artifact_dirs: 39
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 18.2
    contract_quality: 56.5
    developer_ergonomics: 65.7
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 61.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/utila/utila-2026-08-17T082701.png
security:
- kind: authentication
  name: Utila Authentication
  slug: utila-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Utila Domain Security
  slug: utila-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Utila Trust Center
  slug: utila-trust-center
  summary_line: SOC 2 Type II
skill_count: 3
skills:
- name: Initiate and monitor a transfer with Utila
  slug: utila-initiate-and-monitor-transfer
  url: https://artifacts.apis.io/utila/skills/utila-initiate-and-monitor-transfer.md
- name: Provision a wallet and deposit address with Utila
  slug: utila-provision-wallet
  url: https://artifacts.apis.io/utila/skills/utila-provision-wallet.md
- name: Sweep token balances to treasury with Utila
  slug: utila-sweep-to-treasury
  url: https://artifacts.apis.io/utila/skills/utila-sweep-to-treasury.md
slug: utila
tags:
- Company
- Web3
- Digital Assets
- Stablecoins
- Custody
- MPC Wallets
- Blockchain
- Payments
- Treasury
website: https://utila.io/
---
