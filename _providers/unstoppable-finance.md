---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 2
  name: Unstoppable Finance (Iron) Agentic Access
  operation_count: 80
  slug: unstoppable-finance-agentic-access
  summary_line: 80 operations · 38 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.iron.xyz/api
  baseurl_source: declared
  description: Wallet and bank account registration Every wallet address that interacts with Iron must be registered (linked) to a customer **before** it can be used in any flow — onramp, offramp, or swap. This is a
  name: Unstoppable Finance (Iron) Addresses API
  phrasing_intents:
  - id: registerAttestedWalletAddress
    intent: Register a self-attested wallet address
    question: How do I register a self-hosted wallet address without a cryptographic signature?
  - id: registerHostedWallet
    intent: Register a custodied wallet address
    question: How do I register a wallet hosted by a VASP like Coinbase?
  - id: searchHostedVasps
    intent: Look up hosted wallet providers by name
    question: Which VASP DID should I use when registering a hosted wallet?
  - id: registerSelfHostedWalletAddress
    intent: Register a self-hosted wallet with proof of ownership
    question: How do I prove I control a self-hosted wallet before using it?
  - id: getWalletAddresses
    intent: List a customer's registered wallet addresses
    question: Which crypto wallets has a customer registered?
  - id: updateDisabledStatus
    intent: Enable or disable a verified crypto address
    question: How do I disable a wallet so it can't be used for transactions?
  - id: getFiatAddressesByStatus
    intent: List a partner's fiat addresses by status
    question: Which bank accounts does my partner have registered?
  - id: registerFiatAddress
    intent: Register a bank account for a customer
    question: How do I register a customer's bank account?
  phrasing_ops: 18
  slug: unstoppable-finance-addresses-api
- baseURL: https://api.iron.xyz/api
  baseurl_source: declared
  description: Operations on Autoramp
  name: Unstoppable Finance (Iron) Autoramp API
  phrasing_intents:
  - id: getAutorampTransactions
    intent: List autoramp transactions
    question: Which autoramp transactions have been processed for a customer?
  - id: getAutorampTransactionsByIds
    intent: Get autoramp transactions by ID
    question: Can I fetch several autoramp transactions by their IDs at once?
  - id: getAutoramps
    intent: List autoramps for a customer
    question: What autoramps exist for a customer?
  - id: createAutoramp
    intent: Create an autoramp
    question: How do I set up a recurring autoramp from a customer's bank to a crypto wallet?
  - id: checkAutorampLimit
    intent: Check how many autoramps a customer can create
    question: Has a customer reached their autoramp creation limit?
  - id: getAutorampOpenBankingPayment
    intent: Get an autoramp open banking payment
    question: What happened to the open banking payment for an autoramp?
  - id: getAutorampQuote
    intent: Get a quote for an autoramp
    question: What will a customer pay to send a fixed amount out of an autoramp?
  - id: getAutorampQuotePreview
    intent: Preview an autoramp price before a recipient
    question: Can I price an autoramp without knowing the recipient account yet?
  phrasing_ops: 18
  slug: unstoppable-finance-autoramp-api
- baseURL: https://api.iron.xyz/api
  baseurl_source: declared
  description: Operations on Currencies
  name: Unstoppable Finance (Iron) Currencies API
  phrasing_intents:
  - id: listCryptoCurrencies
    intent: List supported crypto currencies
    question: Which cryptocurrencies can I send or receive on Iron?
  - id: listFiatCurrencies
    intent: List supported fiat currencies
    question: Which fiat currencies does Iron support?
  phrasing_ops: 2
  slug: unstoppable-finance-currencies-api
- baseURL: https://api.iron.xyz/api
  baseurl_source: declared
  description: Operations on Customers
  name: Unstoppable Finance (Iron) Customer API
  phrasing_intents:
  - id: getPendingAuthenticationCode
    intent: Get the pending authentication code for an entity
    question: What authentication code is pending for an Autoramp or FiatAddress in AuthorizationRequired state?
  - id: submitAuthenticationCode
    intent: Submit an authentication code
    question: How do I submit the code I received for an entity?
  - id: getAllCustomers
    intent: List customers
    question: Which customers does my partner have?
  - id: createCustomer
    intent: Create a customer
    question: How do I create a new business or person customer?
  - id: listCustomerRfis
    intent: List a customer's RFIs
    question: What requests for information has a customer received?
  - id: getCustomerByExternalId
    intent: Get a customer by external ID
    question: How do I look up a customer using the external ID I stored?
  - id: getCustomerById
    intent: Get a customer
    question: How do I retrieve a customer's profile by ID?
  - id: updateCustomer
    intent: Update a customer's email
    question: How do I change a customer's email address?
  phrasing_ops: 28
  slug: unstoppable-finance-customer-api
- baseURL: https://api.iron.xyz/api
  baseurl_source: declared
  description: Operations for Sandbox Testing
  name: Unstoppable Finance (Iron) Sandbox API
  slug: unstoppable-finance-sandbox-api
- baseURL: https://api.iron.xyz/api
  baseurl_source: declared
  description: Operations on Webhooks
  name: Unstoppable Finance (Iron) Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List my partner webhooks
    question: Which webhooks are registered for my partner?
  - id: updateWebhook
    intent: Update a webhook's URL or topics
    question: How do I change the URL a webhook posts to?
  - id: pingWebhook
    intent: Send a test ping to a webhook
    question: How do I test that my webhook URL is receiving events?
  phrasing_ops: 3
  slug: unstoppable-finance-webhooks-api
- baseURL: https://api.iron.xyz/api
  baseurl_source: declared
  description: Operations on Exchange Rate
  name: Unstoppable Finance (Iron) Exchange Rate API
  phrasing_intents:
  - id: getExchangeRate
    intent: Get a payment exchange rate
    question: How many stablecoins will a customer get for a given amount of US dollars?
  phrasing_ops: 1
  slug: unstoppable-finance-exchange-rate-api
- baseURL: https://api.iron.xyz/api
  baseurl_source: declared
  description: Operations on Fee Profiles
  name: Unstoppable Finance (Iron) Fee Profiles API
  phrasing_intents:
  - id: getFeeProfiles
    intent: Get a partner's fee profile
    question: What transaction fees does my partner pay?
  - id: createFeeProfile
    intent: Create a transaction fee profile
    question: How do I set a partner's transaction fees?
  phrasing_ops: 2
  slug: unstoppable-finance-fee-profiles-api
- baseURL: https://api.iron.xyz/api
  baseurl_source: declared
  description: Operations on Terms and Conditions
  name: Unstoppable Finance (Iron) Terms And Conditions API
  phrasing_intents:
  - id: getAllCurrentTermsAndConditions
    intent: Get the terms and conditions for a country
    question: What terms and conditions must I accept before using the network in a given country?
  phrasing_ops: 1
  slug: unstoppable-finance-terms-and-conditions-api
artifact_total: 73
asyncapis:
- description: ''
  name: Unstoppable Finance Webhooks
  slug: unstoppable-finance-webhooks
collections:
- collection_type: postman
  name: Iron API - Sandbox Addresses API
  slug: postman-unstoppable-finance-addresses-api
- collection_type: postman
  name: Iron API - Sandbox Addresses Autoramp API
  slug: postman-unstoppable-finance-autoramp-api
- collection_type: postman
  name: Iron API - Sandbox Addresses Currencies API
  slug: postman-unstoppable-finance-currencies-api
- collection_type: postman
  name: Iron API - Sandbox Addresses Customer API
  slug: postman-unstoppable-finance-customer-api
- collection_type: postman
  name: Iron API - Sandbox Addresses ExchangeRate API
  slug: postman-unstoppable-finance-exchangerate-api
- collection_type: postman
  name: Iron API - Sandbox Addresses FeeProfiles API
  slug: postman-unstoppable-finance-feeprofiles-api
- collection_type: postman
  name: Iron API - Addresses Sandbox API
  slug: postman-unstoppable-finance-sandbox-api
- collection_type: postman
  name: Iron API - Sandbox Addresses TermsAndConditions API
  slug: postman-unstoppable-finance-termsandconditions-api
- collection_type: postman
  name: Iron API - Sandbox Addresses Webhooks API
  slug: postman-unstoppable-finance-webhooks-api
- collection_type: open
  name: Iron API - Sandbox Addresses API
  slug: open-unstoppable-finance-addresses-api
- collection_type: open
  name: Iron API - Sandbox Addresses Autoramp API
  slug: open-unstoppable-finance-autoramp-api
- collection_type: open
  name: Iron API - Sandbox Addresses Currencies API
  slug: open-unstoppable-finance-currencies-api
- collection_type: open
  name: Iron API - Sandbox Addresses Customer API
  slug: open-unstoppable-finance-customer-api
- collection_type: open
  name: Iron API - Sandbox Addresses ExchangeRate API
  slug: open-unstoppable-finance-exchangerate-api
- collection_type: open
  name: Iron API - Sandbox Addresses FeeProfiles API
  slug: open-unstoppable-finance-feeprofiles-api
- collection_type: open
  name: Iron API - Addresses Sandbox API
  slug: open-unstoppable-finance-sandbox-api
- collection_type: open
  name: Iron API - Sandbox Addresses TermsAndConditions API
  slug: open-unstoppable-finance-termsandconditions-api
- collection_type: open
  name: Iron API - Sandbox Addresses Webhooks API
  slug: open-unstoppable-finance-webhooks-api
common:
- group: agent
  href: https://artifacts.apis.io/unstoppable-finance/agentic-access/unstoppable-finance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unstoppable-finance-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/unstoppable-finance/rate-limits/unstoppable-finance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unstoppable-finance-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/unstoppable-finance/rules/unstoppable-finance-rules.yml
  title: ''
  type: Spectral
  url: rules/unstoppable-finance-rules.yml
- group: design
  href: https://artifacts.apis.io/unstoppable-finance/json-ld/unstoppable-finance-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unstoppable-finance-context.jsonld
- group: design
  href: https://artifacts.apis.io/unstoppable-finance/vocabulary/unstoppable-finance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unstoppable-finance-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/unstoppable-finance/changelog/unstoppable-finance-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unstoppable-finance-changelog.yml
- group: other
  href: https://artifacts.apis.io/unstoppable-finance/a2a/unstoppable-finance-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/unstoppable-finance-a2a.yml
- group: other
  href: https://artifacts.apis.io/unstoppable-finance/hosts/unstoppable-finance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unstoppable-finance-hosts.yml
- group: other
  href: https://artifacts.apis.io/unstoppable-finance/vendors/unstoppable-finance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unstoppable-finance-vendors.yml
- group: build
  href: https://artifacts.apis.io/unstoppable-finance/packages/unstoppable-finance-packages.yml
  title: ''
  type: SDKs
  url: packages/unstoppable-finance-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://iron.xyz/blog/
- group: commercial
  href: https://artifacts.apis.io/unstoppable-finance/plans/unstoppable-finance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unstoppable-finance-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/unstoppable-finance/capabilities/unstoppable-finance-capability-edges.yml
  title: Unstoppable Finance (Iron) Business Capability Map
  type: CapabilityMap
  url: capabilities/unstoppable-finance-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/unstoppable-finance-iron/overview
- group: auth
  href: https://artifacts.apis.io/unstoppable-finance/security/unstoppable-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unstoppable-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iron.xyz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.iron.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.iron.xyz/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.iron.xyz/onboarding
- group: auth
  href: https://artifacts.apis.io/unstoppable-finance/authentication/unstoppable-finance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unstoppable-finance-authentication.yml
- group: start
  href: https://artifacts.apis.io/unstoppable-finance/sandbox/unstoppable-finance-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/unstoppable-finance-sandbox.yml
- group: design
  href: https://artifacts.apis.io/unstoppable-finance/asyncapi/unstoppable-finance-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/unstoppable-finance-webhooks.yml
- group: build
  href: https://artifacts.apis.io/unstoppable-finance/cli/unstoppable-finance-cli.yml
  title: ''
  type: CLI
  url: cli/unstoppable-finance-cli.yml
- group: build
  href: https://artifacts.apis.io/unstoppable-finance/packages/unstoppable-finance-packages.yml
  title: ''
  type: Packages
  url: packages/unstoppable-finance-packages.yml
- group: agent
  href: https://artifacts.apis.io/unstoppable-finance/well-known/unstoppable-finance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unstoppable-finance-well-known.yml
- group: agent
  href: https://artifacts.apis.io/unstoppable-finance/mcp/unstoppable-finance-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/unstoppable-finance-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unstoppable-finance/llms/unstoppable-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unstoppable-finance-llms.txt
- group: other
  href: https://artifacts.apis.io/unstoppable-finance/overlays/unstoppable-finance-iron-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unstoppable-finance-iron-overlay.yaml
- group: design
  href: https://artifacts.apis.io/unstoppable-finance/conformance/unstoppable-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unstoppable-finance-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://iron.xyz/compliance
- group: design
  href: https://artifacts.apis.io/unstoppable-finance/errors/unstoppable-finance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unstoppable-finance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unstoppable-finance/lifecycle/unstoppable-finance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unstoppable-finance-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.iron.xyz
- group: design
  href: https://artifacts.apis.io/unstoppable-finance/conventions/unstoppable-finance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unstoppable-finance-conventions.yml
- group: design
  href: https://artifacts.apis.io/unstoppable-finance/conventions/unstoppable-finance-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/unstoppable-finance-conventions.yml
- group: design
  href: https://artifacts.apis.io/unstoppable-finance/data-model/unstoppable-finance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unstoppable-finance-data-model.yml
- group: auth
  href: https://artifacts.apis.io/unstoppable-finance/security/unstoppable-finance-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/unstoppable-finance-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/unstoppable-finance/security/unstoppable-finance-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unstoppable-finance-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://iron.xyz/security
- group: agent
  href: https://artifacts.apis.io/unstoppable-finance/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: https://docs.iron.xyz/support
- group: commercial
  title: ''
  type: Pricing
  url: https://iron.xyz/prices
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moonpay.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moonpay.com/legal/privacy_policy
- group: start
  title: ''
  type: Login
  url: https://app.iron.xyz/signin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.iron.xyz/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.iron.xyz/.well-known/skills/index.json
created: '2026-07-17'
description: Unstoppable Finance is the Berlin fintech behind Iron (iron.xyz), the Stablecoin Payment Network - fiat-to-stablecoin and stablecoin-to-fiat infrastructure for businesses. Founded as Unstoppable Finance GmbH and builder of the Ultimate self-custodial DeFi wallet, the company rebranded to Iron and was acquired by MoonPay in 2025. The Iron API provides onramp, offramp, and swap flows via Autoramps (standing fiat/crypto conversion rules), customer onboarding with tiered KYC/KYB, Travel Rule wallet verification, virtual accounts, fee profiles, exchange rates, stablecoin issuance, and Standard Webhooks event delivery, with a fully simulated sandbox environment.
finops:
- has_sources: true
  method: derived
  name: Unstoppable Finance (Iron) Finops
  primary_unit: ''
  service_category: ''
  slug: unstoppable-finance-finops
  template: true
image: https://framerusercontent.com/images/HAx7iVFXocaeIm27aAOhEsYTyfE.png
json_schemas:
- name: ApiAutorampOpenBankingPayment
  property_count: 5
  slug: unstoppable-finance-api-autoramp-open-banking-payment
- name: ApiAutorampQuotePreview
  property_count: 10
  slug: unstoppable-finance-api-autoramp-quote-preview
- name: Autoramp
  property_count: 26
  slug: unstoppable-finance-autoramp
- name: ComplianceQuestionaire
  property_count: 8
  slug: unstoppable-finance-compliance-questionaire
- name: CreateAutoramp
  property_count: 0
  slug: unstoppable-finance-create-autoramp
- name: CreatePartnerFeeProfileRequest
  property_count: 4
  slug: unstoppable-finance-create-partner-fee-profile-request
- name: CreateSandboxTransactionParams
  property_count: 10
  slug: unstoppable-finance-create-sandbox-transaction-params
- name: CryptoCurrency
  property_count: 5
  slug: unstoppable-finance-crypto-currency
- name: CustomerRequirements
  property_count: 5
  slug: unstoppable-finance-customer-requirements
- name: Customer
  property_count: 14
  slug: unstoppable-finance-customer
- name: ExchangeRate
  property_count: 5
  slug: unstoppable-finance-exchange-rate
- name: FeeProfile
  property_count: 15
  slug: unstoppable-finance-fee-profile
- name: FiatAddress
  property_count: 13
  slug: unstoppable-finance-fiat-address
- name: FiatAddressStatus
  property_count: 0
  slug: unstoppable-finance-fiat-address-status
- name: FiatCurrency
  property_count: 3
  slug: unstoppable-finance-fiat-currency
- name: IdentificationCreateParamsV2
  property_count: 0
  slug: unstoppable-finance-identification-create-params-v2
- name: Identification
  property_count: 11
  slug: unstoppable-finance-identification
- name: PagedList_FeeProfile
  property_count: 3
  slug: unstoppable-finance-paged-list-fee-profile
- name: PagedList_Webhook
  property_count: 3
  slug: unstoppable-finance-paged-list-webhook
- name: PingWebhookParams
  property_count: 1
  slug: unstoppable-finance-ping-webhook-params
- name: PixAddress
  property_count: 7
  slug: unstoppable-finance-pix-address
- name: RegisterSelfAttestedWalletRequest
  property_count: 4
  slug: unstoppable-finance-register-self-attested-wallet-request
- name: RegisterSelfHostedWalletRequest
  property_count: 6
  slug: unstoppable-finance-register-self-hosted-wallet-request
- name: SandboxSandboxTransaction
  property_count: 9
  slug: unstoppable-finance-sandbox-sandbox-transaction
- name: SelfHostedWalletResponse
  property_count: 7
  slug: unstoppable-finance-self-hosted-wallet-response
- name: SignedAutorampQuote
  property_count: 27
  slug: unstoppable-finance-signed-autoramp-quote
- name: SignedAutorampRateQuote
  property_count: 15
  slug: unstoppable-finance-signed-autoramp-rate-quote
- name: Signing
  property_count: 6
  slug: unstoppable-finance-signing
- name: TermsAndConditionsLink
  property_count: 3
  slug: unstoppable-finance-terms-and-conditions-link
- name: UpdateWebhookRequest
  property_count: 4
  slug: unstoppable-finance-update-webhook-request
- name: VerifiedAddressResponse
  property_count: 11
  slug: unstoppable-finance-verified-address-response
- name: Webhook
  property_count: 10
  slug: unstoppable-finance-webhook
jsonld:
- class_count: 120
  name: Unstoppable Finance Context
  property_count: 183
  slug: unstoppable-finance-context
layout: provider
modified: '2026-10-12'
name: Unstoppable Finance (Iron)
nav: Providers
network: true
overview: 'Unstoppable Finance (Iron) publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Addresses API, Autoramp API, Currencies API, and 6 more. Tagged areas include Company, Stablecoins, Payments, On-Ramp, and Off-Ramp.


  The Unstoppable Finance (Iron) catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Unstoppable Finance (Iron)''s developer surface includes changelog, engineering blog, documentation, getting-started guide, authentication, sandbox, CLI, and 40 more developer resources.'
plans:
- name: Unstoppable Finance (Iron) Plans Pricing
  plan_count: 0
  slug: unstoppable-finance-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Unstoppable Finance (Iron) Rate Limits
  slug: unstoppable-finance-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Unstoppable Finance (Iron) API Rules
  rule_count: 17
  severity_counts:
    error: 9
    hint: 0
    info: 3
    warn: 5
  slug: unstoppable-finance-rules
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 20.4
      score: 25.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.11
  coverage:
    artifact_dirs: 42
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 74.9
    developer_ergonomics: 72.7
    discoverability: 73.2
    operational_transparency: 59.5
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/unstoppable-finance/unstoppable-finance-2026-08-17T082634.png
security:
- kind: authentication
  name: Unstoppable Finance (Iron) Authentication
  slug: unstoppable-finance-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Unstoppable Finance (Iron) Domain Security
  slug: unstoppable-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Unstoppable Finance (Iron) Vulnerability Disclosure
  slug: unstoppable-finance-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Unstoppable Finance (Iron) Trust Center
  slug: unstoppable-finance-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27701, ISO 27018, PCI DSS, CMMC, GDPR
skill_count: 3
skills:
- name: unstoppable-finance-create-onramp-autoramp
  slug: unstoppable-finance-create-onramp-autoramp
  url: https://artifacts.apis.io/unstoppable-finance/skills/unstoppable-finance-create-onramp-autoramp.md
- name: unstoppable-finance-offramp-to-bank
  slug: unstoppable-finance-offramp-to-bank
  url: https://artifacts.apis.io/unstoppable-finance/skills/unstoppable-finance-offramp-to-bank.md
- name: unstoppable-finance-onboard-customer-kyc
  slug: unstoppable-finance-onboard-customer-kyc
  url: https://artifacts.apis.io/unstoppable-finance/skills/unstoppable-finance-onboard-customer-kyc.md
slug: unstoppable-finance
tags:
- Company
- Stablecoins
- Payments
- On-Ramp
- Off-Ramp
- Cryptocurrency
- Banking
- Fintech
- Compliance
website: https://iron.xyz
---
