---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 1
  name: Algorand Agentic Access
  operation_count: 100
  slug: algorand-agentic-access
  summary_line: 100 operations · 34 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: The Key Management Daemon (KMD) REST API provides local key storage and transaction signing for Algorand nodes. It exposes wallet management, key generation, and signing endpoints through a locally-ru
  name: Algorand KMD REST API
  slug: algorand-kmd-api
- baseURL: https://mainnet-api.4160.nodely.dev
  baseurl_source: declared
  description: The common API from Algorand — 6 operation(s) for common.
  name: Algorand Common API
  slug: algorand-common-api
- baseURL: https://mainnet-api.4160.nodely.dev
  baseurl_source: declared
  description: The Key API from Algorand — 4 operation(s) for key.
  name: Algorand Key API
  slug: algorand-key-api
- baseURL: https://mainnet-api.4160.nodely.dev
  baseurl_source: declared
  description: The lookup API from Algorand — 14 operation(s) for lookup.
  name: Algorand Lookup API
  slug: algorand-lookup-api
- baseURL: https://mainnet-api.4160.nodely.dev
  baseurl_source: declared
  description: The Master Key API from Algorand — 1 operation(s) for master key.
  name: Algorand Master Key API
  slug: algorand-master-key-api
- baseURL: https://mainnet-api.4160.nodely.dev
  baseurl_source: declared
  description: The Multisig API from Algorand — 6 operation(s) for multisig.
  name: Algorand Multisig API
  slug: algorand-multisig-api
- baseURL: https://mainnet-api.4160.nodely.dev
  baseurl_source: declared
  description: The private API from Algorand — 7 operation(s) for private.
  name: Algorand Private API
  slug: algorand-private-api
- baseURL: https://mainnet-api.4160.nodely.dev
  baseurl_source: declared
  description: The Program API from Algorand — 1 operation(s) for program.
  name: Algorand Program API
  slug: algorand-program-api
- baseURL: https://mainnet-api.4160.nodely.dev
  baseurl_source: declared
  description: The public API from Algorand — 43 operation(s) for public.
  name: Algorand Public API
  slug: algorand-public-api
- baseURL: https://mainnet-api.4160.nodely.dev
  baseurl_source: declared
  description: The search API from Algorand — 6 operation(s) for search.
  name: Algorand Search API
  slug: algorand-search-api
- baseURL: https://mainnet-api.4160.nodely.dev
  baseurl_source: declared
  description: The Swagger.json API from Algorand — 1 operation(s) for swagger.json.
  name: Algorand Swagger.json API
  slug: algorand-swagger-json-api
- baseURL: https://mainnet-api.4160.nodely.dev
  baseurl_source: declared
  description: The Transaction API from Algorand — 1 operation(s) for transaction.
  name: Algorand Transaction API
  slug: algorand-transaction-api
- baseURL: https://mainnet-api.4160.nodely.dev
  baseurl_source: declared
  description: The Versions API from Algorand — 1 operation(s) for versions.
  name: Algorand Versions API
  slug: algorand-versions-api
- baseURL: https://mainnet-api.4160.nodely.dev
  baseurl_source: declared
  description: The Wallet API from Algorand — 6 operation(s) for wallet.
  name: Algorand Wallet API
  slug: algorand-wallet-api
- baseURL: https://mainnet-api.4160.nodely.dev
  baseurl_source: declared
  description: The Wallets API from Algorand — 1 operation(s) for wallets.
  name: Algorand Wallets API
  slug: algorand-wallets-api
artifact_total: 130
collections:
- collection_type: postman
  name: Algod REST API. common API
  slug: postman-algorand-common-api
- collection_type: postman
  name: Algod REST API. common data API
  slug: postman-algorand-data-api
- collection_type: postman
  name: Algod REST API. common experimental API
  slug: postman-algorand-experimental-api
- collection_type: postman
  name: Algod REST API. common Key API
  slug: postman-algorand-key-api
- collection_type: postman
  name: Algod REST API. common lookup API
  slug: postman-algorand-lookup-api
- collection_type: postman
  name: Algod REST API. common Master Key API
  slug: postman-algorand-master-key-api
- collection_type: postman
  name: Algod REST API. common Multisig API
  slug: postman-algorand-multisig-api
- collection_type: postman
  name: Algod REST API. common nonparticipating API
  slug: postman-algorand-nonparticipating-api
- collection_type: postman
  name: Algod REST API. common participating API
  slug: postman-algorand-participating-api
- collection_type: postman
  name: Algod REST API. common private API
  slug: postman-algorand-private-api
- collection_type: postman
  name: Algod REST API. common Program API
  slug: postman-algorand-program-api
- collection_type: postman
  name: Algod REST API. common public API
  slug: postman-algorand-public-api
- collection_type: postman
  name: Algod REST API. common search API
  slug: postman-algorand-search-api
- collection_type: postman
  name: Algod REST API. common Swagger.json API
  slug: postman-algorand-swagger-json-api
- collection_type: postman
  name: Algod REST API. common Transaction API
  slug: postman-algorand-transaction-api
- collection_type: postman
  name: Algod REST API. common Versions API
  slug: postman-algorand-versions-api
- collection_type: postman
  name: Algod REST API. common Wallet API
  slug: postman-algorand-wallet-api
- collection_type: postman
  name: Algod REST API. common Wallets API
  slug: postman-algorand-wallets-api
- collection_type: open
  name: Algod REST API. common API
  slug: open-algorand-common-api
- collection_type: open
  name: Algod REST API. common data API
  slug: open-algorand-data-api
- collection_type: open
  name: Algod REST API. common experimental API
  slug: open-algorand-experimental-api
- collection_type: open
  name: Algod REST API. common Key API
  slug: open-algorand-key-api
- collection_type: open
  name: Algod REST API. common lookup API
  slug: open-algorand-lookup-api
- collection_type: open
  name: Algod REST API. common Master Key API
  slug: open-algorand-master-key-api
- collection_type: open
  name: Algod REST API. common Multisig API
  slug: open-algorand-multisig-api
- collection_type: open
  name: Algod REST API. common nonparticipating API
  slug: open-algorand-nonparticipating-api
- collection_type: open
  name: Algod REST API. common participating API
  slug: open-algorand-participating-api
- collection_type: open
  name: Algod REST API. common private API
  slug: open-algorand-private-api
- collection_type: open
  name: Algod REST API. common Program API
  slug: open-algorand-program-api
- collection_type: open
  name: Algod REST API. common public API
  slug: open-algorand-public-api
- collection_type: open
  name: Algod REST API. common search API
  slug: open-algorand-search-api
- collection_type: open
  name: Algod REST API. common Swagger.json API
  slug: open-algorand-swagger-json-api
- collection_type: open
  name: Algod REST API. common Transaction API
  slug: open-algorand-transaction-api
- collection_type: open
  name: Algod REST API. common Versions API
  slug: open-algorand-versions-api
- collection_type: open
  name: Algod REST API. common Wallet API
  slug: open-algorand-wallet-api
- collection_type: open
  name: Algod REST API. common Wallets API
  slug: open-algorand-wallets-api
common:
- group: design
  href: https://artifacts.apis.io/algorand/rules/algorand-rules.yml
  title: ''
  type: Spectral
  url: rules/algorand-rules.yml
- group: design
  href: https://artifacts.apis.io/algorand/rules/algorand-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/algorand-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/algorand/json-ld/algorand-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/algorand-context.jsonld
- group: design
  href: https://artifacts.apis.io/algorand/vocabulary/algorand-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/algorand-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/algorand/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/algorand/data-model/algorand-data-model.yml
  title: ''
  type: DataModel
  url: data-model/algorand-data-model.yml
- group: design
  href: https://artifacts.apis.io/algorand/errors/algorand-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/algorand-problem-types.yml
- group: design
  href: https://artifacts.apis.io/algorand/conformance/algorand-conformance.yml
  title: ''
  type: Conformance
  url: conformance/algorand-conformance.yml
- group: agent
  href: https://artifacts.apis.io/algorand/llms/algorand-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/algorand-llms.txt
- group: auth
  href: https://artifacts.apis.io/algorand/well-known/algorand-nodely-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/algorand-nodely-security.txt
- group: agent
  href: https://artifacts.apis.io/algorand/well-known/algorand-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/algorand-well-known.yml
- group: other
  href: https://artifacts.apis.io/algorand/hosts/algorand-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/algorand-hosts.yml
- group: build
  href: https://artifacts.apis.io/algorand/integrations/algorand-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/algorand-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/algorand/vendors/algorand-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/algorand-vendors.yml
- group: build
  href: https://artifacts.apis.io/algorand/packages/algorand-packages.yml
  title: ''
  type: Packages
  url: packages/algorand-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://algorand.co/news
- group: other
  title: ''
  type: Leadership
  url: https://algorand.co/team
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/algorand/overview
- group: agent
  href: https://artifacts.apis.io/algorand/agentic-access/algorand-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/algorand-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/algorand/security/algorand-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algorand-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/algorand/authentication/algorand-authentication.yml
  title: ''
  type: Authentication
  url: authentication/algorand-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://algorand.co/
- group: start
  title: ''
  type: Portal
  url: https://dev.algorand.co/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.algorand.co/reference/rest-api/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.algorand.co/getting-started/portal-guide/
- group: auth
  title: ''
  type: Authentication
  url: https://dev.algorand.co/reference/rest-api/overview/
- group: build
  title: Python SDK
  type: SDKs
  url: https://pypi.org/project/py-algorand-sdk/
- group: build
  title: JavaScript SDK
  type: SDKs
  url: https://www.npmjs.com/package/algosdk
- group: build
  title: Go SDK
  type: SDKs
  url: https://pkg.go.dev/github.com/algorand/go-algorand-sdk/v2
- group: build
  title: Java SDK
  type: SDKs
  url: https://mvnrepository.com/artifact/com.algorand/algosdk
- group: build
  title: AlgoKit CLI
  type: CLI
  url: https://github.com/algorandfoundation/algokit-cli
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/algorand
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/algorandfoundation
- group: company
  title: ''
  type: Blog
  url: https://algorand.co/blog
- group: operate
  title: ''
  type: Support
  url: https://dev.algorand.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://algorand.co/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/algorand/plans/algorand-plans.yml
  title: ''
  type: Plans
  url: plans/algorand-plans.yml
- group: operate
  href: https://artifacts.apis.io/algorand/rate-limits/algorand-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/algorand-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/algorand/finops/algorand-finops.yml
  title: ''
  type: FinOps
  url: finops/algorand-finops.yml
- group: other
  title: Nodely Free Public API
  type: PublicWorkspace
  url: https://nodely.io/
- group: other
  href: https://artifacts.apis.io/algorand/privacy/algorand-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/algorand-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/algorandfoundation/algorand-agent-skills
created: '2026-06-13'
description: Algorand is a pure proof-of-stake blockchain platform designed for speed, security, and decentralization. It exposes REST APIs through two core daemons — Algod (the Algorand protocol daemon) for real-time node interaction including submitting transactions, querying account balances, retrieving blocks, and managing smart contracts; and the Indexer daemon for deep historical querying of accounts, assets, applications, transactions, and blocks from a PostgreSQL-backed store. A third daemon, KMD (Key Management Daemon), handles local key storage and signing. Public archival endpoints are freely available via third-party providers such as Nodely/AlgoNode, and the developer toolchain is anchored by AlgoKit with SDKs for Python, JavaScript, Go, and Java.
examples:
- key_count: 3
  name: Algorand Algod Examples
  slug: algorand-algod-examples
- key_count: 3
  name: Algorand Indexer Examples
  slug: algorand-indexer-examples
features:
- description: Algod API provides live access to node state, pending transactions, and block production
  name: Real-Time Node Interaction
- description: Indexer API enables deep search across all historical transactions, accounts, assets, and blocks
  name: Historical Ledger Analytics
- description: Submit signed raw transactions or transaction groups directly via the Algod API
  name: Transaction Submission
- description: Query AVM application state, box storage, and logs; compile and simulate TEAL programs
  name: Smart Contract Support
- description: Query Algorand Standard Assets (ASA) metadata, balances, and transaction history
  name: Asset Management
- description: Retrieve cryptographic state proofs for cross-chain verification and light-client support
  name: State Proofs
- description: Nodely/AlgoNode provides free archival Algod and Indexer endpoints on mainnet and testnet
  name: Free Public Nodes
- description: End-to-end developer toolkit with CLI, LocalNet sandbox, and utility SDKs
  name: AlgoKit Toolchain
finops:
- has_sources: true
  method: generated
  name: Algorand Finops
  primary_unit: month
  service_category: Blockchain
  slug: algorand-finops
  template: false
graphqls:
- description: 'This GraphQL schema provides a unified interface over the Algorand Algod and Indexer REST APIs. The Algorand blockchain exposes two core REST daemons: **Algod** for real-time node interaction (submitt'
  name: Algorand GraphQL Schema
  slug: algorand-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/algorand.png
integrations:
- description: Official Algorand developer toolkit with CLI and SDK utilities for Python and TypeScript
  name: AlgoKit
- description: Free and commercial archival Algod and Indexer endpoints with global infrastructure
  name: Nodely
- description: Legacy free public API endpoints for Algorand mainnet and testnet
  name: AlgoNode
- description: Reference wallet implementation using Algorand SDKs for transaction signing
  name: Pera Wallet
- description: DeFi analytics platform querying Algorand pools and assets via Indexer
  name: Vestige
json_schemas:
- name: Account
  property_count: 30
  slug: algorand-account
- name: Algod REST API.
  property_count: 0
  slug: algorand-algod
- name: ApplicationLocalState
  property_count: 6
  slug: algorand-application-local-state
- name: ApplicationParams
  property_count: 9
  slug: algorand-application-params
- name: Application
  property_count: 5
  slug: algorand-application
- name: AssetHolding
  property_count: 6
  slug: algorand-asset-holding
- name: AssetParams
  property_count: 15
  slug: algorand-asset-params
- name: Asset
  property_count: 5
  slug: algorand-asset
- name: Block
  property_count: 21
  slug: algorand-block
- name: BoxDescriptor
  property_count: 1
  slug: algorand-box-descriptor
- name: CreateWalletRequest
  property_count: 4
  slug: algorand-create-wallet-request
- name: algod mutex and blocking profiling state.
  property_count: 2
  slug: algorand-debug-settings-prof
- name: DeleteKeyRequest
  property_count: 3
  slug: algorand-delete-key-request
- name: DeleteMultisigRequest
  property_count: 3
  slug: algorand-delete-multisig-request
- name: DryrunRequest
  property_count: 7
  slug: algorand-dryrun-request
- name: ExportKeyRequest
  property_count: 3
  slug: algorand-export-key-request
- name: ExportMasterKeyRequest
  property_count: 2
  slug: algorand-export-master-key-request
- name: ExportMultisigRequest
  property_count: 2
  slug: algorand-export-multisig-request
- name: GenerateKeyRequest
  property_count: 2
  slug: algorand-generate-key-request
- name: HealthCheck
  property_count: 7
  slug: algorand-health-check
- name: ImportKeyRequest
  property_count: 2
  slug: algorand-import-key-request
- name: ImportMultisigRequest
  property_count: 4
  slug: algorand-import-multisig-request
- name: Indexer
  property_count: 0
  slug: algorand-indexer
- name: InitWalletHandleTokenRequest
  property_count: 2
  slug: algorand-init-wallet-handle-token-request
- name: for KMD HTTP API
  property_count: 0
  slug: algorand-kmd
- name: ListKeysRequest
  property_count: 1
  slug: algorand-list-keys-request
- name: ListMultisigRequest
  property_count: 1
  slug: algorand-list-multisig-request
- name: ListWalletsRequest
  property_count: 0
  slug: algorand-list-wallets-request
- name: MiniAssetHolding
  property_count: 6
  slug: algorand-mini-asset-holding
- name: ParticipationKey
  property_count: 8
  slug: algorand-participation-key
- name: PendingTransactionResponse
  property_count: 14
  slug: algorand-pending-transaction-response
- name: ReleaseWalletHandleTokenRequest
  property_count: 1
  slug: algorand-release-wallet-handle-token-request
- name: RenameWalletRequest
  property_count: 3
  slug: algorand-rename-wallet-request
- name: RenewWalletHandleTokenRequest
  property_count: 1
  slug: algorand-renew-wallet-handle-token-request
- name: SignMultisigRequest
  property_count: 6
  slug: algorand-sign-multisig-request
- name: SignProgramMultisigRequest
  property_count: 7
  slug: algorand-sign-program-multisig-request
- name: SignProgramRequest
  property_count: 4
  slug: algorand-sign-program-request
- name: SignTransactionRequest
  property_count: 4
  slug: algorand-sign-transaction-request
- name: SimulateRequest
  property_count: 8
  slug: algorand-simulate-request
- name: Transaction
  property_count: 35
  slug: algorand-transaction
- name: VersionsRequest
  property_count: 0
  slug: algorand-versions-request
- name: WalletInfoRequest
  property_count: 1
  slug: algorand-wallet-info-request
jsonld:
- class_count: 4
  name: Algorand Context
  property_count: 8
  slug: algorand-context
layout: provider
modified: '2026-06-13'
name: Algorand
nav: Providers
network: true
overview: 'Algorand publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Common API, Key API, Lookup API, and 12 more. Tagged areas include Blockchain, Cryptocurrency, Proof of Stake, DeFi, and Smart Contracts.


  The Algorand catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Algorand''s developer surface includes authentication, developer portal, documentation, getting-started guide, CLI, engineering blog, support, and 35 more developer resources.'
plans:
- name: Algorand Plans
  plan_count: 4
  slug: algorand-plans
random_paper: 0
rate_limits:
- limit_count: 7
  name: Algorand Rate Limits
  slug: algorand-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Algorand — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: algorand-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Algorand API Rules
  rule_count: 55
  severity_counts:
    error: 38
    hint: 0
    info: 5
    warn: 12
  slug: algorand-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.01
  coverage:
    artifact_dirs: 38
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.9
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 57.4
    developer_ergonomics: 77.3
    discoverability: 83.9
    operational_transparency: 21.4
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 35.7
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/algorand/algorand-2026-06-20T171519.png
security:
- kind: authentication
  name: Algorand Authentication
  slug: algorand-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Algorand Domain Security
  slug: algorand-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: algorand-get-account-summary
  slug: algorand-get-account-summary
  url: https://artifacts.apis.io/algorand/skills/algorand-get-account-summary.md
- name: algorand-key-management
  slug: algorand-key-management
  url: https://artifacts.apis.io/algorand/skills/algorand-key-management.md
- name: algorand-manage-participation-keys
  slug: algorand-manage-participation-keys
  url: https://artifacts.apis.io/algorand/skills/algorand-manage-participation-keys.md
- name: algorand-multisig-workflow
  slug: algorand-multisig-workflow
  url: https://artifacts.apis.io/algorand/skills/algorand-multisig-workflow.md
- name: algorand-wallet-setup
  slug: algorand-wallet-setup
  url: https://artifacts.apis.io/algorand/skills/algorand-wallet-setup.md
slug: algorand
tags:
- Blockchain
- Cryptocurrency
- Proof of Stake
- DeFi
- Smart Contracts
use_cases:
- description: Query on-chain liquidity pools, AMMs, and ASA token balances in real time
  name: DeFi Application Development
- description: Look up ASA metadata, ownership history, and transfer transactions for NFTs
  name: NFT Marketplaces
- description: Retrieve and display blocks, transactions, and account state via Indexer search APIs
  name: Block Explorers
- description: Fetch account balances, transaction history, and pending transactions for wallet UIs
  name: Wallet Integration
- description: Construct, sign, and broadcast payment, asset transfer, or application call transactions
  name: Transaction Automation
- description: Search historical transactions by address, round, or note field for audit trails
  name: Compliance and Auditing
- description: Compile TEAL programs, simulate execution, and deploy AVM applications
  name: Smart Contract Deployment
website: https://algorand.co/
---
