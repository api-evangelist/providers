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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.brale.xyz
  baseurl_source: declared
  description: The Accounts API from Brale — 4 operation(s) for accounts.
  name: Brale Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List customer accounts
    question: Which customer accounts exist in my Brale organization?
  - id: createAccount
    intent: Create a customer account
    question: How do I onboard a new customer as a customer account?
  - id: getAccount
    intent: Get a customer account
    question: What KYB status does a specific customer account have?
  phrasing_ops: 3
  slug: brale-accounts-api
- baseURL: https://api.brale.xyz
  baseurl_source: declared
  description: The Addresses API from Brale — 5 operation(s) for addresses.
  name: Brale Addresses API
  phrasing_intents:
  - id: listAddresses
    intent: List an account's addresses
    question: What internal and external addresses does an account have?
  - id: createAddress
    intent: Create an external address
    question: How do I create a non-custodial external address for an account?
  - id: createInternalAddress
    intent: Create an internal custodial address
    question: How do I add an internal custodial address to an account?
  - id: getAddress
    intent: Get an address's status and value
    question: What is the current status and address value of an address?
  - id: get_address_balance
    intent: Get an address balance
    question: What is the balance of an address for a given transfer type and value type?
  phrasing_ops: 5
  slug: brale-addresses-api
- baseURL: https://api.brale.xyz
  baseurl_source: declared
  description: The Automations API from Brale — 2 operation(s) for automations.
  name: Brale Automations API
  phrasing_intents:
  - id: createAutomations
    intent: Create a stablecoin mint automation
    question: How do I mint stablecoins automatically when fiat hits my account?
  - id: listAutomations
    intent: List an account's automations
    question: Which automations are set up on my account?
  - id: getAutomations
    intent: Retrieve one automation
    question: What are the details of a specific automation?
  - id: simulate_automation_deposit
    intent: Simulate a deposit into an automation
    question: Can I test a simulated ACH or wire deposit into an automation?
  phrasing_ops: 4
  slug: brale-automations-api
- baseURL: https://api.brale.xyz
  baseurl_source: declared
  description: The Financial Institutions API from Brale — 10 operation(s) for financial institutions.
  name: Brale Financial Institutions API
  phrasing_intents:
  - id: ListFinancialInstitutions
    intent: List external bank accounts
    question: Which external bank accounts are linked to my Brale account?
  - id: createFinancialInstitution
    intent: Link an external bank account
    question: How do I link a bank account to my Brale account?
  - id: getFinancialInstitution
    intent: Get an external bank account
    question: What are the details of one linked bank account?
  phrasing_ops: 3
  slug: brale-financial-institutions-api
- baseURL: https://api.brale.xyz
  baseurl_source: declared
  description: The Orders API from Brale — 8 operation(s) for orders.
  name: Brale Orders API
  phrasing_intents:
  - id: listTransfers
    intent: List transfers for an account
    question: Which transfers have gone out of my account?
  - id: createTransfer
    intent: Send a transfer
    question: How do I send money out of an account?
  phrasing_ops: 2
  slug: brale-orders-api
- baseURL: https://api.brale.xyz
  baseurl_source: declared
  description: Bank linking and ACH debit via Plaid.
  name: Brale Plaid API
  phrasing_intents:
  - id: postAccountsByAccountIdPlaidLinkToken
    intent: Create a Plaid link token for a user
    question: How do I generate a Plaid link token for a user to connect their bank account?
  - id: postAccountsByAccountIdPlaidRegisterAccount
    intent: Register a bank account with Plaid
    question: How do I register a user's bank account with Plaid using a public token?
  phrasing_ops: 2
  slug: brale-plaid-api
- baseURL: https://api.brale.xyz
  baseurl_source: declared
  description: Endpoints for creating and retrieving transfers (fiat to stablecoins, etc.)
  name: Brale Transfers API
  phrasing_intents:
  - id: listTransfers
    intent: List transfers on an account
    question: Which transfers has my account made?
  - id: createTransfer
    intent: Send a transfer
    question: How do I send money from my account?
  - id: getTransfer
    intent: Get a transfer
    question: What are the details of one transfer?
  phrasing_ops: 3
  slug: brale-transfers-api
artifact_total: 33
asyncapis:
- description: ''
  name: Brale Webhooks
  slug: brale-webhooks
collections:
- collection_type: postman
  name: Brale Accounts API
  slug: postman-brale-accounts-api
- collection_type: postman
  name: Brale Accounts Addresses API
  slug: postman-brale-addresses-api
- collection_type: postman
  name: Brale Accounts Automations API
  slug: postman-brale-automations-api
- collection_type: postman
  name: Brale Accounts Financial Institutions API
  slug: postman-brale-financial-institutions-api
- collection_type: postman
  name: Brale Accounts Orders API
  slug: postman-brale-orders-api
- collection_type: postman
  name: Brale Accounts Webhooks API
  slug: postman-brale-webhooks-api
- collection_type: open
  name: Brale Accounts API
  slug: open-brale-accounts-api
- collection_type: open
  name: Brale Accounts Addresses API
  slug: open-brale-addresses-api
- collection_type: open
  name: Brale Accounts Automations API
  slug: open-brale-automations-api
- collection_type: open
  name: Brale Accounts Financial Institutions API
  slug: open-brale-financial-institutions-api
- collection_type: open
  name: Brale Accounts Orders API
  slug: open-brale-orders-api
- collection_type: open
  name: Brale Accounts Webhooks API
  slug: open-brale-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/brale/plans/brale-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brale-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://brale.xyz/feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.brale.xyz/
- group: other
  href: https://artifacts.apis.io/brale/capabilities/brale-capability-edges.yml
  title: Brale Business Capability Map
  type: CapabilityMap
  url: capabilities/brale-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/brale/overview
- group: other
  href: https://artifacts.apis.io/brale/a2a/brale-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/brale-a2a.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.brale.xyz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.brale.xyz/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.brale.xyz/api-reference/brale-introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.brale.xyz/documentation/introduction
- group: company
  title: ''
  type: Blog
  url: https://brale.xyz/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://brale.xyz/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.brale.xyz
- group: start
  title: ''
  type: Login
  url: https://app.brale.xyz
- group: operate
  title: ''
  type: Support
  url: https://brale.xyz/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brale.xyz/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brale.xyz/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Brale-xyz
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/brale-xyz/brale-api/overview
- group: auth
  href: https://artifacts.apis.io/brale/authentication/brale-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brale-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brale/scopes/brale-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/brale-scopes.yml
- group: auth
  href: https://artifacts.apis.io/brale/security/brale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brale-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/brale/well-known/brale-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brale-security.txt
- group: agent
  href: https://artifacts.apis.io/brale/well-known/brale-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brale-well-known.yml
- group: auth
  href: https://artifacts.apis.io/brale/security/brale-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brale-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://brale.xyz/security
- group: agent
  href: https://artifacts.apis.io/brale/mcp/brale-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brale-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brale/llms/brale-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brale-llms.txt
- group: build
  href: https://artifacts.apis.io/brale/packages/brale-packages.yml
  title: ''
  type: Packages
  url: packages/brale-packages.yml
- group: build
  href: https://artifacts.apis.io/brale/cli/brale-cli.yml
  title: ''
  type: CLI
  url: cli/brale-cli.yml
- group: other
  href: https://artifacts.apis.io/brale/overlays/brale-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brale-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/brale/conformance/brale-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brale-conformance.yml
- group: design
  href: https://artifacts.apis.io/brale/errors/brale-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brale-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brale/lifecycle/brale-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brale-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.brale.xyz
- group: operate
  href: https://artifacts.apis.io/brale/lifecycle/brale-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/brale-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/brale/conventions/brale-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brale-conventions.yml
- group: design
  href: https://artifacts.apis.io/brale/conventions/brale-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/brale-conventions.yml
- group: operate
  href: https://artifacts.apis.io/brale/changelog/brale-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/brale-changelog.yml
- group: start
  href: https://artifacts.apis.io/brale/sandbox/brale-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/brale-sandbox.yml
- group: design
  href: https://artifacts.apis.io/brale/data-model/brale-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brale-data-model.yml
- group: design
  href: https://artifacts.apis.io/brale/asyncapi/brale-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/brale-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/brale/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/brale/terms/brale-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brale-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brale/privacy/brale-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brale-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brale/eligibility/brale-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brale-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brale/ai-preferences/brale-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brale-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brale/data-license/brale-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brale-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.brale.xyz/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://brale.xyz/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Brale is a regulated stablecoin issuance and orchestration platform. Its Issuance and Orchestration API lets businesses create their own fiat-backed stablecoins and move value across fiat rails and blockchains — onramps, offramps, swaps, custody, and payouts — with mint/burn execution, reserves, custody, settlement, and reporting handled by Brale. Developers authenticate with OAuth2 client-credentials and manage customer accounts (KYB/KYC), on-chain and off-chain addresses, transfers, automations (virtual U.S. account/routing numbers that auto-mint stablecoins on fiat deposit), self-attested tokenization (mints, burns, transfers), and webhooks across Stellar, Solana, Base, Ethereum, Polygon, Avalanche, Celo, Optimism, Arbitrum, and Canton.
finops:
- has_sources: true
  method: derived
  name: Brale Finops
  primary_unit: account
  service_category: ''
  slug: brale-finops
  template: false
image: https://brale.xyz/assets/site/global-og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.brale.xyz over HTTP requiring OAuth; 4 tools listed.
  name: Brale MCP Server
  slug: brale
modified: '2026-10-06'
name: Brale
nav: Providers
network: true
overview: 'Brale publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Accounts API, Addresses API, Automations API, and 4 more. Tagged areas include Company, Stablecoins, Stablecoin Issuance, Payments, and Blockchain.


  The Brale catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Brale''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 43 more developer resources.'
plans:
- name: Brale Plans Pricing
  plan_count: 15
  slug: brale-plans-pricing
- name: Brale Price Estimates
  plan_count: 0
  slug: brale-price-estimates
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Brale API Rules
  rule_count: 66
  severity_counts:
    error: 48
    hint: 0
    info: 5
    warn: 13
  slug: brale-rules
scopes:
- name: Brale Scopes
  scope_count: 20
  slug: brale-scopes
  summary_line: 20 scopes · clientCredentials
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.74
      facet: regulatory
      mean: 19.5
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.46
  coverage:
    artifact_dirs: 42
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 61.9
    developer_ergonomics: 76.2
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 66.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/brale/brale-2026-07-25T203713.png
security:
- kind: authentication
  name: Brale Authentication
  slug: brale-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Brale Domain Security
  slug: brale-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Brale Vulnerability Disclosure
  slug: brale-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: Create a deposit automation (auto-mint on fiat deposit)
  slug: brale-create-automation
  url: https://artifacts.apis.io/brale/skills/brale-create-automation.md
- name: Onramp fiat to a stablecoin
  slug: brale-onramp-fiat-to-stablecoin
  url: https://artifacts.apis.io/brale/skills/brale-onramp-fiat-to-stablecoin.md
- name: Send a stablecoin payout to an external wallet
  slug: brale-stablecoin-payout
  url: https://artifacts.apis.io/brale/skills/brale-stablecoin-payout.md
- name: Subscribe to and debug Brale webhooks
  slug: brale-webhook-setup
  url: https://artifacts.apis.io/brale/skills/brale-webhook-setup.md
slug: brale
tags:
- Company
- Stablecoins
- Stablecoin Issuance
- Payments
- Blockchain
- Cryptocurrency
- Fintech
- Financial Services
- Custody
- Tokenization
- On-Ramp
- Off-Ramp
- A2A
website: https://www.brale.xyz/
---
