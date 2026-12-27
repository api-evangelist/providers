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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 1
  name: Caliza Agentic Access
  operation_count: 74
  slug: caliza-agentic-access
  summary_line: 74 operations · 44 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.caliza.com/core-api/v1
  baseurl_source: declared
  description: Manage beneficiaries (individuals and businesses) and their related resources. Endpoints cover creating, updating, enabling/disabling, deleting beneficiaries, managing wallets, virtual accounts, files
  name: Caliza Beneficiary V1 API
  phrasing_intents:
  - id: getAll
    intent: List beneficiaries
    question: Which beneficiaries have been added to my platform?
  - id: saveBeneficiary
    intent: Register a beneficiary
    question: How do I add a new individual or business beneficiary to my platform?
  - id: getBeneficiary
    intent: Get a beneficiary's details
    question: What personal or business details are on file for a beneficiary?
  - id: updateBeneficiary
    intent: Update a beneficiary's details
    question: How do I change a beneficiary's address or phone number?
  - id: deleteBeneficiary
    intent: Remove a beneficiary
    question: How do I permanently delete a beneficiary?
  - id: getBeneficiaryBalance
    intent: Get a beneficiary's balance
    question: How much money is available in a beneficiary's account?
  - id: getBeneficiaryDetailedBalance
    intent: Break down a beneficiary's balance
    question: What is the available, pending and reserved balance for a beneficiary?
  - id: disableBeneficiary
    intent: Suspend a beneficiary account
    question: How do I temporarily stop a beneficiary from sending or receiving funds?
  phrasing_ops: 14
  slug: caliza-beneficiary-v1-api
- baseURL: https://api.caliza.com/core-api/v1
  baseurl_source: declared
  description: Inspect and list the set of capabilities/features enabled for an integrator account (supported currencies, payment rails, transaction types, limits and special features). Useful to adapt client behavi
  name: Caliza Integrator Capabilities V1 API
  phrasing_intents:
  - id: getCapabilitiesByIntegratorId
    intent: List my integrator account capabilities
    question: Which transaction types and payment rails are enabled for my integrator account?
  phrasing_ops: 1
  slug: caliza-integrator-capabilities-v1-api
- baseURL: https://api.caliza.com/core-api/v1
  baseurl_source: declared
  description: 'Integrator-level configuration and profile endpoints: manage integrator profile, credentials, webhook configuration and secrets, view integrator balances and perform integrator-scoped operations.'
  name: Caliza Integrator V1 API
  phrasing_intents:
  - id: getMe
    intent: Get my integrator profile
    question: What business details and contact info are stored on my integrator account?
  - id: updateMe
    intent: Update my integrator profile
    question: How do I change my integrator's business name or email?
  - id: getIntegratorBalances
    intent: Get my integrator balances
    question: How much money do I have available in each currency?
  - id: updateIntegratorWebhookSecret
    intent: Rotate my webhook secret
    question: How do I rotate my webhook secret for security?
  - id: getIntegratorWebhookSecret
    intent: Get my webhook secret
    question: Where do I get the webhook secret to verify webhook signatures?
  - id: getIntegratorWebhooks
    intent: Get a webhook configuration
    question: Where are my Caliza webhooks configured?
  - id: updateWebhookConfig
    intent: Set my webhook URL and events
    question: How do I point my integrator's webhooks at a new HTTPS endpoint?
  phrasing_ops: 7
  slug: caliza-integrator-v1-api
- baseURL: https://api.caliza.com/core-api/v1
  baseurl_source: declared
  description: Manage KYC (Know Your Customer) and KYB (Know Your Business) verification for beneficiaries. Create interactive verification sessions that redirect users to a third-party provider and track verificati
  name: Caliza KYC/KYB V1 API
  phrasing_intents:
  - id: createVerification
    intent: Start a beneficiary's KYC or KYB verification
    question: How do I send a beneficiary to a third-party verification provider?
  - id: getVerificationStatus
    intent: Check a beneficiary's verification status
    question: Has the beneficiary finished verifying yet?
  - id: approveVerificationSandbox
    intent: Approve a verification in sandbox
    question: Can I approve a beneficiary's verification in sandbox without the third-party provider?
  phrasing_ops: 3
  slug: caliza-kyc-kyb-v1-api
- baseURL: https://api.caliza.com/core-api/v1
  baseurl_source: declared
  description: 'Payment-specific operations: create payments, attach supporting documents, set/update payment blockchain hashes and retrieve payment instructions. Use these when initiating or inspecting single paymen'
  name: Caliza Payment V1 API
  phrasing_intents:
  - id: createPayment
    intent: Make a payment from a simulation
    question: How do I turn a payment simulation into a real payment?
  - id: createPaymentWithDocuments
    intent: Send a payment with supporting documents attached
    question: How do I attach an invoice to a payment for KYC?
  - id: getPaymentInstructions
    intent: Get deposit instructions for a beneficiary
    question: What bank details does a beneficiary need to deposit funds?
  - id: getTransactionById_1
    intent: Get a payment transaction's status
    question: Has my payment gone through, and what fees were charged?
  phrasing_ops: 4
  slug: caliza-payment-v1-api
- baseURL: https://api.caliza.com/core-api/v1
  baseurl_source: declared
  description: Manage saved payment recipients used as payout destinations. Create, retrieve, update, list and delete recipient profiles including bank/crypto details and verification metadata.
  name: Caliza Recipient V1 API
  phrasing_intents:
  - id: getRecipients
    intent: List saved payout recipients
    question: Which individuals and businesses have I saved as payout destinations?
  - id: createRecipient
    intent: Register a new payout recipient
    question: How do I save a bank account so I can send payouts to it?
  - id: searchVasps
    intent: Search the VASP directory
    question: Which crypto exchanges and custodial wallets can I send crypto to?
  - id: getRecipient
    intent: Get a recipient's details
    question: What bank account and contact details are saved for a recipient?
  - id: updateRecipient
    intent: Update a recipient's details
    question: How do I change a recipient's bank account number?
  - id: deleteRecipient
    intent: Remove a saved recipient
    question: How do I delete a payout recipient I no longer use?
  phrasing_ops: 6
  slug: caliza-recipient-v1-api
- baseURL: https://api.caliza.com/core-api/v1
  baseurl_source: declared
  description: 'Manage related persons (e.g. beneficial owners, directors, representatives) linked to a beneficiary. Create, retrieve, update, list and delete related persons and upload supporting identity documents '
  name: Caliza Related Person API
  phrasing_intents:
  - id: createRelatedPerson
    intent: Add a related person to a beneficiary
    question: How do I add a beneficial owner to a beneficiary entity?
  - id: listRelatedPersons
    intent: List a beneficiary's related persons
    question: Who are the beneficial owners, directors and authorized signatories linked to a beneficiary?
  - id: getRelatedPerson
    intent: Get a related person's details
    question: What personal and contact details are on file for one related person?
  - id: updateRelatedPerson
    intent: Update a related person's details
    question: How do I correct a related person's address or phone number?
  - id: deleteRelatedPerson
    intent: Remove a related person from a beneficiary
    question: How do I remove a former director from a beneficiary's record?
  - id: addRelatedPersonDocument
    intent: Upload an ID document for a related person
    question: How do I upload a passport or driver's license for a related person?
  phrasing_ops: 6
  slug: caliza-related-person-api
- baseURL: https://api.caliza.com/core-api/v1
  baseurl_source: declared
  description: Retrieve the current terms & conditions document and record user acceptance. Use these endpoints to present legal terms to users and store auditable acceptance (timestamp, IP, version) required for co
  name: Caliza Terms and Conditions V1 API
  phrasing_intents:
  - id: getTermsAndConditions
    intent: Get the platform's terms and conditions
    question: Where can I get the current terms and conditions document?
  phrasing_ops: 1
  slug: caliza-terms-and-conditions-v1-api
- baseURL: https://api.caliza.com/core-api/v1
  baseurl_source: declared
  description: Create, simulate, inspect and manage financial transactions. Includes endpoints to create transactions and simulations, retrieve transaction details, update metadata (e.g. blockchain hashes), export r
  name: Caliza Transaction V1 API
  phrasing_intents:
  - id: createSimulation_1
    intent: Preview a transaction's costs before sending
    question: How much will a payment cost me before I send it?
  - id: getSimulationById
    intent: Review a transaction simulation
    question: What fees and settlement time did my transaction simulation show?
  - id: createTransaction
    intent: Create a transaction from a simulation
    question: Can I turn a transaction simulation into a real payment or payout?
  - id: getAllTransactions
    intent: List my transactions
    question: Which transactions have I sent or received?
  - id: createTransaction_1
    intent: Create a transaction with supporting documents
    question: How do I attach an invoice or contract to a transaction?
  - id: getDepositInstructions
    intent: Get deposit instructions for a beneficiary
    question: How should a beneficiary deposit funds for me?
  - id: payouts
    intent: Pay multiple recipients in one batch
    question: Can I pay many recipients in a single operation?
  - id: createFakeCryptoDeposit
    intent: Simulate a crypto deposit in sandbox
    question: How do I test crypto deposit detection and balance updates?
  phrasing_ops: 20
  slug: caliza-transaction-v1-api
- baseURL: https://api.caliza.com/core-api/v1
  baseurl_source: declared
  description: Sandbox-only transaction utilities for integration and testing. Simulate deposits, payouts and webhook notifications (PIX, SPEI, USD, etc.) without real funds to validate integration behavior and webh
  name: Caliza Transaction V1 Sandbox API
  slug: caliza-transaction-v1-sandbox-api
- baseURL: https://api.caliza.com/core-api/v1
  baseurl_source: declared
  description: Crypto Travel Rule compliance endpoints. Collect wallet ownership proofs for self-hosted (non-custodial) wallet recipients — via wallet signature or microtransfer (Satoshi test) — and retrieve the Tra
  name: Caliza Travel Rule V1 API
  phrasing_intents:
  - id: getDepositInfo
    intent: Get Travel Rule deposit info for a beneficiary
    question: What does a sender need to know to deposit crypto into a beneficiary's wallet for Travel Rule?
  - id: submitProof
    intent: Submit a wallet ownership proof
    question: How do I prove I own a self-hosted wallet for Travel Rule?
  - id: getProof
    intent: Get the ownership proof for a recipient
    question: Is there a valid ownership proof for a self-hosted wallet recipient?
  - id: issueDelegateToken
    intent: Issue a SafeConnect delegate token
    question: How does the SafeConnect widget get a short-lived token to produce an ownership proof?
  - id: issueManualAttestation
    intent: Issue a manual signing attestation
    question: How do I get the attestation text for a wallet holder to sign manually?
  - id: startMicrotransferTest
    intent: Start a microtransfer ownership test
    question: Can I prove wallet ownership by sending a microtransfer?
  phrasing_ops: 6
  slug: caliza-travel-rule-v1-api
artifact_total: 44
asyncapis:
- description: ''
  name: Caliza Webhooks
  slug: caliza-webhooks
common:
- group: other
  href: https://artifacts.apis.io/caliza/capabilities/caliza-capability-edges.yml
  title: Caliza Business Capability Map
  type: CapabilityMap
  url: capabilities/caliza-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/caliza/agentic-access/caliza-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/caliza-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/caliza/rules/caliza-rules.yml
  title: ''
  type: Spectral
  url: rules/caliza-rules.yml
- group: design
  href: https://artifacts.apis.io/caliza/json-ld/caliza-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/caliza-context.jsonld
- group: design
  href: https://artifacts.apis.io/caliza/vocabulary/caliza-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/caliza-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/caliza/security/caliza-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/caliza-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/caliza/lifecycle/caliza-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/caliza-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/caliza/hosts/caliza-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caliza-hosts.yml
- group: other
  href: https://artifacts.apis.io/caliza/vendors/caliza-vendors.yml
  title: ''
  type: Vendors
  url: vendors/caliza-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.caliza.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.caliza.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.caliza.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.caliza.com/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.caliza.com/docs/authenticate
- group: company
  title: ''
  type: Blog
  url: https://www.caliza.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.caliza.com/faq
- group: start
  title: ''
  type: SignUp
  url: https://www.caliza.com/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.caliza.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.caliza.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.prod.website-files.com/677ed676bd7257ea423799b4/69177a9c7494e512590531d7_Caliza%20US%20Website%20Terms%20-%2007.17.2025.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/677ed676bd7257ea423799b4/698a6522f0a64bd8dedb0942_Caliza%20US%20Privacy%20Policy%20-%20Final%2002.06.2026.docx.pdf
- group: auth
  href: https://artifacts.apis.io/caliza/authentication/caliza-authentication.yml
  title: ''
  type: Authentication
  url: authentication/caliza-authentication.yml
- group: auth
  href: https://artifacts.apis.io/caliza/scopes/caliza-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/caliza-scopes.yml
- group: agent
  href: https://artifacts.apis.io/caliza/well-known/caliza-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/caliza-well-known.yml
- group: design
  href: https://artifacts.apis.io/caliza/errors/caliza-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/caliza-problem-types.yml
- group: design
  href: https://artifacts.apis.io/caliza/conventions/caliza-conventions.yml
  title: ''
  type: Conventions
  url: conventions/caliza-conventions.yml
- group: design
  href: https://artifacts.apis.io/caliza/lifecycle/caliza-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/caliza-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/caliza/sandbox/caliza-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/caliza-sandbox.yml
- group: design
  href: https://artifacts.apis.io/caliza/data-model/caliza-data-model.yml
  title: ''
  type: DataModel
  url: data-model/caliza-data-model.yml
- group: agent
  href: https://artifacts.apis.io/caliza/mcp/caliza-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/caliza-mcp.yml
- group: agent
  href: https://artifacts.apis.io/caliza/llms/caliza-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/caliza-llms.txt
- group: design
  href: https://artifacts.apis.io/caliza/conformance/caliza-conformance.yml
  title: ''
  type: Conformance
  url: conformance/caliza-conformance.yml
- group: auth
  href: https://artifacts.apis.io/caliza/security/caliza-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caliza-domain-security.yml
- group: design
  href: https://artifacts.apis.io/caliza/asyncapi/caliza-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/caliza-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/caliza/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/caliza/terms/caliza-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/caliza-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/caliza/privacy/caliza-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caliza-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/caliza/compliance/caliza-compliance.yml
  title: ''
  type: Attestations
  url: compliance/caliza-compliance.yml
- group: other
  href: https://artifacts.apis.io/caliza/eligibility/caliza-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/caliza-eligibility.yml
created: '2026-07-17'
description: Caliza is a financial infrastructure company providing compliant, real-time cross-border payments and USD account infrastructure for global businesses. The Caliza Core API lets integrators create individual and business beneficiaries (with KYC/KYB verification), issue named USD digital-dollar and multi-currency virtual accounts, simulate and execute transactions and payments across fiat and stablecoin rails (ACH, WIRE, SWIFT, RTP, PIX, SPEI, and blockchain networks including Ethereum, Polygon, Tron, Stellar, Base and Solana), run batch and sweep payouts, lock FX rates, manage recipients, and receive HMAC-signed webhook notifications for the full transaction and beneficiary lifecycle. Authentication is OAuth 2.0 (OpenID Connect / Keycloak) and a full sandbox environment with mock deposit simulators is provided. Caliza is backed by Initialized Capital and QED Investors.
image: https://cdn.prod.website-files.com/677ed676bd7257ea423799b4/6787817b276b304d33d8dd2f_caliza-logo.png
json_schemas:
- name: BalanceResponse
  property_count: 2
  slug: caliza-balance-response
- name: IntegratorRequest
  property_count: 14
  slug: caliza-integrator-request
- name: IntegratorResponse
  property_count: 16
  slug: caliza-integrator-response
- name: MockCryptoDepositRequest
  property_count: 7
  slug: caliza-mock-crypto-deposit-request
- name: MockDepositRequest
  property_count: 2
  slug: caliza-mock-deposit-request
- name: MockSpeiDepositRequest
  property_count: 7
  slug: caliza-mock-spei-deposit-request
- name: MockTravelRuleClearanceRequest
  property_count: 2
  slug: caliza-mock-travel-rule-clearance-request
- name: MockUSDepositRequest
  property_count: 4
  slug: caliza-mock-usdeposit-request
- name: MockWithdrawalRequest
  property_count: 3
  slug: caliza-mock-withdrawal-request
- name: PageIntegratorCapabilityResponse
  property_count: 11
  slug: caliza-page-integrator-capability-response
- name: PersonRequest
  property_count: 18
  slug: caliza-person-request
- name: RecipientResponse
  property_count: 12
  slug: caliza-recipient-response
- name: SandboxApproveRequest
  property_count: 1
  slug: caliza-sandbox-approve-request
- name: SandboxApproveResponse
  property_count: 3
  slug: caliza-sandbox-approve-response
- name: SimulationRequest
  property_count: 13
  slug: caliza-simulation-request
- name: SimulationV2Request
  property_count: 8
  slug: caliza-simulation-v2-request
- name: TransactionResponse
  property_count: 17
  slug: caliza-transaction-response
- name: TravelRuleProofResponse
  property_count: 11
  slug: caliza-travel-rule-proof-response
- name: VerificationRequest
  property_count: 1
  slug: caliza-verification-request
- name: VerificationResponse
  property_count: 8
  slug: caliza-verification-response
- name: WebhookInfoRequest
  property_count: 2
  slug: caliza-webhook-info-request
jsonld:
- class_count: 109
  name: Caliza Context
  property_count: 318
  slug: caliza-context
layout: provider
modified: '2026-07-18'
name: Caliza
nav: Providers
network: true
overview: 'Caliza publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Beneficiary V1 API, Integrator Capabilities V1 API, Integrator V1 API, and 8 more. Tagged areas include Company, Fintech, Payments, Cross-Border Payments, and Stablecoins.


  The Caliza catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Caliza''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 32 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Caliza API Rules
  rule_count: 16
  severity_counts:
    error: 11
    hint: 0
    info: 3
    warn: 2
  slug: caliza-rules
scopes:
- name: Caliza Scopes
  scope_count: 10
  slug: caliza-scopes
  summary_line: 10 scopes · password
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.21
  coverage:
    artifact_dirs: 38
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 78.1
    developer_ergonomics: 51.7
    discoverability: 73.2
    operational_transparency: 29.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/caliza/caliza-2026-07-25T204235.png
security:
- kind: authentication
  name: Caliza Authentication
  slug: caliza-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Caliza Domain Security
  slug: caliza-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Caliza Trust Center
  slug: caliza-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: Run a batch payout to saved recipients
  slug: caliza-batch-payout
  url: https://artifacts.apis.io/caliza/skills/caliza-batch-payout.md
- name: Onboard and verify a beneficiary with a virtual account
  slug: caliza-onboard-beneficiary
  url: https://artifacts.apis.io/caliza/skills/caliza-onboard-beneficiary.md
- name: Simulate and send a cross-border payment
  slug: caliza-send-first-payment
  url: https://artifacts.apis.io/caliza/skills/caliza-send-first-payment.md
- name: Configure and verify Caliza webhooks
  slug: caliza-verify-webhook
  url: https://artifacts.apis.io/caliza/skills/caliza-verify-webhook.md
slug: caliza
tags:
- Company
- Fintech
- Payments
- Cross-Border Payments
- Stablecoins
- Remittances
- Foreign Exchange
- Virtual Accounts
- Payouts
- KYC
- Latin America
website: https://www.caliza.com/
---
