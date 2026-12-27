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
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: thirdweb Agentic Access
  operation_count: 42
  slug: thirdweb-agentic-access
  summary_line: 42 operations · 23 acting
api_count: 4
apis:
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Wallet authentication flows.
  name: thirdweb Authentication API
  slug: thirdweb-authentication-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Smart contract read, write, and deployment.
  name: thirdweb Contracts API
  slug: thirdweb-contracts-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Backend transaction execution with server wallets.
  name: thirdweb Engine API
  slug: thirdweb-engine-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Indexed on-chain events, transactions, tokens, and NFTs.
  name: thirdweb Insight API
  slug: thirdweb-insight-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: AI blockchain interface.
  name: thirdweb Nebula API
  slug: thirdweb-nebula-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Bridge, swap, convert, onramp, and x402 payments.
  name: thirdweb Payments API
  slug: thirdweb-payments-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Token creation, listing, and ownership.
  name: thirdweb Tokens API
  slug: thirdweb-tokens-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Transaction submission and status.
  name: thirdweb Transactions API
  slug: thirdweb-transactions-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: User and server wallet management, signing, and transfers.
  name: thirdweb Wallets API
  slug: thirdweb-wallets-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: The Accounts API from thirdweb, for accounts.
  name: thirdweb Accounts API
  slug: thirdweb-accounts-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: The Activity Logs API from thirdweb, for activity logs.
  name: thirdweb Activity Logs API
  slug: thirdweb-activity-logs-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Create AI agents with the ability to fetch live onchain data, analyze transactions, buy and swap cryptocurrencies and more.
  name: thirdweb AI API
  slug: thirdweb-ai-api
- baseURL: https://insight.thirdweb.com/
  baseurl_source: declared
  description: Query blockchain blocks
  name: thirdweb Blocks API
  slug: thirdweb-blocks-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Bridge allows developers to easily bridge and swap tokens between chains and wallets.
  name: thirdweb Bridge API
  slug: thirdweb-bridge-api
- baseURL: https://insight.thirdweb.com/
  baseurl_source: declared
  description: Decode contract logs and transactions
  name: thirdweb Decode API
  slug: thirdweb-decode-api
- baseURL: https://insight.thirdweb.com/
  baseurl_source: declared
  description: Query blockchain events
  name: thirdweb Events API
  slug: thirdweb-events-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Infrastructure that powers thirdweb services with data including real-time, historical, onchain and onchain-related data.
  name: thirdweb Gateway API
  slug: thirdweb-gateway-api
- baseURL: https://insight.thirdweb.com/
  baseurl_source: declared
  description: Query NFT transfers, collections etc.
  name: thirdweb Nfts API
  slug: thirdweb-nfts-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: The Read API from thirdweb, for read.
  name: thirdweb Read API
  slug: thirdweb-read-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: The Signature API from thirdweb, for signature.
  name: thirdweb Signature API
  slug: thirdweb-signature-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Programatically interact with Solana, sign, transact and swap tokens.
  name: thirdweb Solana API
  slug: thirdweb-solana-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: The Solana Transactions API from thirdweb, for solana transactions.
  name: thirdweb Solana Transactions API
  slug: thirdweb-solana-transactions-api
- baseURL: https://insight.thirdweb.com/
  baseurl_source: declared
  description: Manage thirdweb Insight webhooks
  name: thirdweb Webhooks API
  slug: thirdweb-webhooks-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: The Write API from thirdweb, for write.
  name: thirdweb Write API
  slug: thirdweb-write-api
- baseURL: https://api.thirdweb.com
  baseurl_source: declared
  description: Accept HTTP and agentic payments for your API in any token across thousands of chains.
  name: thirdweb X402 API
  slug: thirdweb-x402-api
artifact_total: 57
collections:
- collection_type: open
  name: thirdweb Authentication API
  slug: open-thirdweb-authentication-api
- collection_type: open
  name: thirdweb Authentication Contracts API
  slug: open-thirdweb-contracts-api
- collection_type: open
  name: thirdweb Authentication Engine API
  slug: open-thirdweb-engine-api
- collection_type: open
  name: thirdweb Authentication Insight API
  slug: open-thirdweb-insight-api
- collection_type: open
  name: thirdweb Authentication Nebula API
  slug: open-thirdweb-nebula-api
- collection_type: open
  name: thirdweb Authentication Payments API
  slug: open-thirdweb-payments-api
- collection_type: open
  name: thirdweb Authentication Tokens API
  slug: open-thirdweb-tokens-api
- collection_type: open
  name: thirdweb Authentication Transactions API
  slug: open-thirdweb-transactions-api
- collection_type: open
  name: thirdweb Authentication Wallets API
  slug: open-thirdweb-wallets-api
- collection_type: open
  name: thirdweb API
  slug: open-thirdweb
common:
- group: design
  href: https://artifacts.apis.io/thirdweb/rules/thirdweb-rules.yml
  title: ''
  type: Spectral
  url: rules/thirdweb-rules.yml
- group: design
  href: https://artifacts.apis.io/thirdweb/json-ld/thirdweb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thirdweb-context.jsonld
- group: design
  href: https://artifacts.apis.io/thirdweb/vocabulary/thirdweb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thirdweb-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/thirdweb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/thirdweb/data-model/thirdweb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thirdweb-data-model.yml
- group: operate
  href: https://artifacts.apis.io/thirdweb/changelog/thirdweb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thirdweb-changelog.yml
- group: design
  href: https://artifacts.apis.io/thirdweb/conventions/thirdweb-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/thirdweb-conventions.yml
- group: design
  href: https://artifacts.apis.io/thirdweb/conventions/thirdweb-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thirdweb-conventions.yml
- group: design
  href: https://artifacts.apis.io/thirdweb/errors/thirdweb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thirdweb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thirdweb/conformance/thirdweb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thirdweb-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thirdweb/llms/thirdweb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thirdweb-llms.txt
- group: other
  href: https://artifacts.apis.io/thirdweb/hosts/thirdweb-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thirdweb-hosts.yml
- group: build
  href: https://artifacts.apis.io/thirdweb/integrations/thirdweb-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/thirdweb-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/thirdweb/vendors/thirdweb-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thirdweb-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thirdweb.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thirdweb.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://thirdweb.com/login
- group: other
  title: ''
  type: Leadership
  url: https://thirdweb.com/team/~/~/settings/billing?showPlans=true&highlight=growth
- group: operate
  title: ''
  type: ChangeLog
  url: https://portal.thirdweb.com/changelog
- group: agent
  href: https://artifacts.apis.io/thirdweb/agentic-access/thirdweb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thirdweb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/thirdweb/security/thirdweb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thirdweb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/thirdweb/authentication/thirdweb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thirdweb-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.thirdweb.com/feed
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thirdweb-dev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/third-web
- group: company
  title: ''
  type: Website
  url: https://thirdweb.com
- group: docs
  title: ''
  type: Documentation
  url: https://portal.thirdweb.com
- group: commercial
  href: https://artifacts.apis.io/thirdweb/plans/thirdweb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thirdweb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thirdweb/rate-limits/thirdweb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thirdweb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thirdweb/finops/thirdweb-finops.yml
  title: ''
  type: FinOps
  url: finops/thirdweb-finops.yml
created: '2026-06-20'
description: thirdweb is a full-stack web3 development platform. Its HTTP APIs unify wallet management, transaction execution, smart contract read/write, token and NFT operations, fiat-to-crypto payments and bridging, indexed on-chain data, and an AI blockchain interface across thousands of EVM chains and Solana, authenticated with a client ID or secret key.
finops:
- has_sources: true
  method: generated
  name: thirdweb Finops
  primary_unit: ''
  service_category: Web3 and Blockchain Infrastructure
  slug: thirdweb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thirdweb.png
json_schemas:
- name: AuthCompleteRequest
  property_count: 2
  slug: thirdweb-auth-complete-request
- name: AuthInitiateRequest
  property_count: 3
  slug: thirdweb-auth-initiate-request
- name: AuthResult
  property_count: 3
  slug: thirdweb-auth-result
- name: BridgeSwapRequest
  property_count: 6
  slug: thirdweb-bridge-swap-request
- name: ContractReadRequest
  property_count: 2
  slug: thirdweb-contract-read-request
- name: ContractWriteRequest
  property_count: 4
  slug: thirdweb-contract-write-request
- name: CreateTokenRequest
  property_count: 7
  slug: thirdweb-create-token-request
- name: SendTokensRequest
  property_count: 5
  slug: thirdweb-send-tokens-request
- name: SignMessageRequest
  property_count: 3
  slug: thirdweb-sign-message-request
- name: TransactionResult
  property_count: 4
  slug: thirdweb-transaction-result
- name: Wallet
  property_count: 3
  slug: thirdweb-wallet
- name: WebhookCreateRequest
  property_count: 3
  slug: thirdweb-webhook-create-request
jsonld:
- class_count: 65
  name: Thirdweb Context
  property_count: 98
  slug: thirdweb-context
layout: provider
modified: '2026-06-20'
name: thirdweb
nav: Providers
network: true
overview: 'thirdweb publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Authentication API, Contracts API, Engine API, and 22 more. Tagged areas include Web3, Blockchain, Wallets, Smart Contracts, and Payments.


  The thirdweb catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  thirdweb''s developer surface includes changelog, authentication, engineering blog, documentation, and 26 more developer resources.'
plans:
- name: thirdweb Plans Pricing
  plan_count: 5
  slug: thirdweb-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 6
  name: thirdweb Rate Limits
  slug: thirdweb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: thirdweb API Rules
  rule_count: 62
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 19
  slug: thirdweb-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.1
      facet: regulatory
      mean: 19.5
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.88
  coverage:
    artifact_dirs: 32
    catalog_earned: 71.8
    catalog_earned_first_party: 0.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 16.7
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 33.1
    discoverability: 80.4
    operational_transparency: 26.2
  previous_composite: 27.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 76.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/thirdweb/thirdweb-2026-06-20T195307.png
security:
- kind: authentication
  name: thirdweb Authentication
  slug: thirdweb-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: thirdweb Domain Security
  slug: thirdweb-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: thirdweb-payments-process-x402
  slug: thirdweb-payments-process-x402
  url: https://artifacts.apis.io/thirdweb/skills/thirdweb-payments-process-x402.md
- name: thirdweb-send-batch-transactions
  slug: thirdweb-send-batch-transactions
  url: https://artifacts.apis.io/thirdweb/skills/thirdweb-send-batch-transactions.md
slug: thirdweb
tags:
- Web3
- Blockchain
- Wallets
- Smart Contracts
- Payments
- Indexer
- Ethereum
website: https://thirdweb.com
---
