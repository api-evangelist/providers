---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: Spreedly Agentic Access
  operation_count: 84
  slug: spreedly-agentic-access
  summary_line: 84 operations · 48 acting
api_count: 1
apis:
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The access_secrets API from Spreedly — 2 operation(s) for access_secrets.
  name: Spreedly Access Secrets API
  phrasing_intents:
  - id: create-access-secret
    intent: Create an access secret in an environment
    question: How do I create a new access secret for an environment?
  - id: list-access-secrets
    intent: List access secrets in an environment
    question: Which access secrets exist in my Spreedly environment?
  - id: show-access-secrets
    intent: Get an access secret
    question: What are the details of a specific access secret?
  - id: delete-access-secrets
    intent: Delete an access secret
    question: How do I delete an access secret from an environment?
  phrasing_ops: 4
  slug: spreedly-access-secrets-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The authorize API from Spreedly — 1 operation(s) for authorize.
  name: Spreedly Authorize API
  phrasing_intents:
  - id: authorize
    intent: Authorize a payment method for a gateway
    question: How do I authorize a stored card to be charged at a gateway?
  phrasing_ops: 1
  slug: spreedly-authorize-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The capture API from Spreedly — 1 operation(s) for capture.
  name: Spreedly Capture API
  phrasing_intents:
  - id: capture-transaction
    intent: Capture funds from an authorized transaction
    question: How do I capture the full amount of an authorized card transaction?
  phrasing_ops: 1
  slug: spreedly-capture-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The card_refresher API from Spreedly — 3 operation(s) for card_refresher.
  name: Spreedly Card Refresher API
  phrasing_intents:
  - id: card_refresher_inquiry
    intent: Inquire about card updates with Card Refresher
    question: Can I check whether a card has been updated by the network?
  - id: show-inquiry
    intent: Get a Card Refresher inquiry
    question: What did a specific card inquiry return?
  - id: list-inquiries
    intent: List Card Refresher inquiries
    question: Which card inquiries have been run?
  phrasing_ops: 3
  slug: spreedly-card-refresher-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The certificates API from Spreedly — 3 operation(s) for certificates.
  name: Spreedly Certificates API
  phrasing_intents:
  - id: list-certificates
    intent: List SSL certificates
    question: Which SSL certificates are stored in my Spreedly environment?
  - id: create-certificates
    intent: Add an SSL certificate
    question: How do I add a new SSL certificate for Apple Pay tokenization?
  - id: generate-certificates
    intent: Generate a CSR and keypair
    question: Can Spreedly generate a keypair and certificate signing request for me?
  - id: update-certificates
    intent: Replace an SSL certificate
    question: How do I replace an SSL certificate with a signed one?
  phrasing_ops: 4
  slug: spreedly-certificates-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The claim API from Spreedly — 1 operation(s) for claim.
  name: Spreedly Claim API
  phrasing_intents:
  - id: forward-claim
    intent: Forward a chargeback claim to the processor
    question: How do I submit a chargeback claim to the processor?
  phrasing_ops: 1
  slug: spreedly-claim-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The composer API from Spreedly — 3 operation(s) for composer.
  name: Spreedly Composer API
  phrasing_intents:
  - id: composer.authorize
    intent: Authorize a card with workflows
    question: How do I authorize a card through a workflow before charging it?
  - id: composer.purchase
    intent: Charge a card with workflows
    question: How do I charge a card through a workflow?
  - id: composer.verify
    intent: Verify a card with workflows
    question: How do I check whether a card is chargeable before charging it?
  phrasing_ops: 3
  slug: spreedly-composer-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The credit API from Spreedly — 1 operation(s) for credit.
  name: Spreedly Credit API
  phrasing_intents:
  - id: credit-transaction
    intent: Refund part or all of a transaction
    question: Can I refund only part of a purchase transaction?
  phrasing_ops: 1
  slug: spreedly-credit-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The environments API from Spreedly — 3 operation(s) for environments.
  name: Spreedly Environments API
  phrasing_intents:
  - id: regenerate-signing-secret
    intent: Regenerate an environment's signing secret
    question: How do I rotate the signing secret on an environment?
  - id: list-environments
    intent: List environments in an organization
    question: Which environments exist in my organization?
  - id: create-environments
    intent: Create an environment
    question: How do I create a new environment?
  - id: show-environments
    intent: Get an environment
    question: What are the details of one environment?
  - id: update-environments
    intent: Update an environment
    question: How do I change an environment's settings?
  phrasing_ops: 5
  slug: spreedly-environments-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The events API from Spreedly — 2 operation(s) for events.
  name: Spreedly Events API
  phrasing_intents:
  - id: list-events
    intent: List events in the environment
    question: What events have happened in my environment recently?
  - id: show-event
    intent: Get an event by id
    question: How do I look up one event by its id?
  phrasing_ops: 2
  slug: spreedly-events-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The gateways API from Spreedly — 6 operation(s) for gateways.
  name: Spreedly Gateways API
  phrasing_intents:
  - id: create-gateways
    intent: Provision a new payment gateway
    question: How do I add a new payment gateway to process test card data?
  - id: list-gateways
    intent: List payment gateways in the environment
    question: Which payment gateways have I already provisioned in my environment?
  - id: show-gateways
    intent: Get a gateway's details
    question: What credentials and state does a particular gateway have?
  - id: update-gateway
    intent: Update a gateway's credentials or metadata
    question: Can I rotate the credentials on an existing gateway?
  - id: list-supported-gateways
    intent: List gateways Spreedly supports
    question: Which payment gateways does Spreedly support for provisioning?
  - id: list-gateway-transactions
    intent: List transactions on a gateway
    question: What transactions have been processed through a particular gateway?
  - id: redact-gateways
    intent: Redact a gateway's credentials
    question: How do I strip sensitive credentials from a provisioned gateway?
  - id: retain-gateways
    intent: Retain a cached gateway
    question: My gateway was created through the browser library and is in cached state; how do I save it?
  phrasing_ops: 8
  slug: spreedly-gateways-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The general_credit API from Spreedly — 1 operation(s) for general_credit.
  name: Spreedly General Credit API
  phrasing_intents:
  - id: general-credit-transaction
    intent: Add funds to a card without a previous charge
    question: Can I add funds to a card without referencing a previous transaction?
  phrasing_ops: 1
  slug: spreedly-general-credit-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The merchant_profiles API from Spreedly — 2 operation(s) for merchant_profiles.
  name: Spreedly Merchant Profiles API
  phrasing_intents:
  - id: create-merchant-profile
    intent: Create a merchant profile
    question: How do I create a merchant profile for a card network?
  - id: list-merchant-profiles
    intent: List merchant profiles
    question: Which merchant profiles are set up in my Spreedly environment?
  - id: show-merchant-profile
    intent: Get a merchant profile
    question: What details are stored on a merchant profile?
  - id: update-merchant-profile
    intent: Update a merchant profile's description
    question: Can I change the description on a merchant profile?
  phrasing_ops: 4
  slug: spreedly-merchant-profiles-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The network_tokenization API from Spreedly — 2 operation(s) for network_tokenization.
  name: Spreedly Network Tokenization API
  phrasing_intents:
  - id: network-tokenization-card-metadata
    intent: Get a network token's card metadata
    question: Which card details are stored on a network token?
  - id: network-tokenization-status
    intent: Check a network token's status
    question: Is my network token still active?
  phrasing_ops: 2
  slug: spreedly-network-tokenization-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The payment_methods API from Spreedly — 12 operation(s) for payment_methods.
  name: Spreedly Payment Methods API
  phrasing_intents:
  - id: list-all-payment-method-events
    intent: List all payment method events
    question: What events have happened to payment methods in my vault?
  - id: show-payment-method-event
    intent: Show a payment method event
    question: What happened to a particular payment method?
  - id: create-payment-method
    intent: Add a payment method to the vault
    question: How do I add a credit card or bank account to the vault?
  - id: list-payment-method
    intent: List retained payment methods
    question: Which payment methods are still retained in my vault?
  - id: show-payment-method
    intent: Get a stored payment method
    question: How do I look up a payment method I stored for a customer?
  - id: update-payment-method
    intent: Update a payment method's non-sensitive attributes
    question: Can I change the metadata on a payment method?
  - id: retain-payment-method
    intent: Retain a payment method in the vault
    question: How do I keep a payment method in the vault for future use?
  - id: redact-payment-method
    intent: Redact a payment method
    question: How do I strip sensitive credentials from a payment method?
  phrasing_ops: 14
  slug: spreedly-payment-methods-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The payments API from Spreedly — 1 operation(s) for payments.
  name: Spreedly Payments API
  phrasing_intents:
  - id: show-payment
    intent: Get a payment and its attempts
    question: How do I see the transaction attempts behind a payment?
  phrasing_ops: 1
  slug: spreedly-payments-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The protection_events API from Spreedly — 2 operation(s) for protection_events.
  name: Spreedly Protection Events API
  phrasing_intents:
  - id: list-protection-events
    intent: List protection events
    question: Which protection checks were blocked or failed in my environment?
  - id: show-protection-check
    intent: Get a protection check event
    question: What happened in a specific protection check?
  phrasing_ops: 2
  slug: spreedly-protection-events-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The protection_provider API from Spreedly — 2 operation(s) for protection_provider.
  name: Spreedly Protection Provider API
  phrasing_intents:
  - id: create-protection-provider
    intent: Create a 3D Secure protection provider
    question: How do I register a card brand with 3D Secure for a merchant profile?
  - id: show-protection-provider
    intent: Get a protection provider
    question: What card brands and 3D Secure settings does a protection provider have?
  phrasing_ops: 2
  slug: spreedly-protection-provider-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The purchase API from Spreedly — 2 operation(s) for purchase.
  name: Spreedly Purchase API
  phrasing_intents:
  - id: purchase
    intent: Charge a stored payment method at a gateway
    question: How do I charge a stored credit card or bank account at a gateway?
  - id: reference-purchase
    intent: Charge a payment method from a previous transaction
    question: Can I charge the same card again using the payment method from an earlier transaction?
  phrasing_ops: 2
  slug: spreedly-purchase-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The receivers API from Spreedly — 6 operation(s) for receivers.
  name: Spreedly Receivers API
  phrasing_intents:
  - id: list-supported-receivers
    intent: List receivers supported for distribution
    question: Which payment method distribution receivers does Spreedly support?
  - id: create-receiver
    intent: Create a receiver for payment method distribution
    question: How do I set up a receiver to receive payment methods?
  - id: list-created-receivers
    intent: List receivers in my environment
    question: What receivers have I created in my Spreedly environment?
  - id: show-receiver
    intent: Get a receiver
    question: How do I look up a stored receiver by its token?
  - id: update-receiver
    intent: Update a receiver's credentials
    question: How do I change the credentials on an existing receiver?
  - id: redact-receiver
    intent: Redact a receiver's credentials
    question: How do I strip sensitive credentials from a receiver?
  - id: deliver-payment-method
    intent: Send a payment method to a receiver
    question: How do I deliver a card to a receiver endpoint?
  - id: export-payment-methods
    intent: Export payment methods to a receiver
    question: Can I export many cards to a receiver in one batch?
  phrasing_ops: 8
  slug: spreedly-receivers-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The sca_authentication API from Spreedly — 1 operation(s) for sca_authentication.
  name: Spreedly Sca Authentication API
  phrasing_intents:
  - id: authenticate
    intent: Authenticate a payment method for SCA
    question: How do I authenticate a card payment against a 3D Secure provider?
  phrasing_ops: 1
  slug: spreedly-sca-authentication-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The sca_provider API from Spreedly — 2 operation(s) for sca_provider.
  name: Spreedly Sca Provider API
  phrasing_intents:
  - id: create-sca-provider
    intent: Create an SCA provider for 3D Secure
    question: How do I set up a 3D Secure provider for a merchant profile?
  - id: show-sca-provider
    intent: Get an SCA provider
    question: What card types are registered on my SCA provider?
  phrasing_ops: 2
  slug: spreedly-sca-provider-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The sub_merchants API from Spreedly — 2 operation(s) for sub_merchants.
  name: Spreedly Sub Merchants API
  phrasing_intents:
  - id: list-sub-merchant
    intent: List sub-merchants
    question: Which sub-merchants exist in my organization?
  - id: create-sub-merchant
    intent: Create a sub-merchant
    question: How do I add a new sub-merchant?
  - id: show-sub-merchant
    intent: Get a sub-merchant
    question: What details are stored for one sub-merchant?
  - id: ubdate-sub-merchant
    intent: Update a sub-merchant
    question: How do I rename or change a sub-merchant?
  phrasing_ops: 4
  slug: spreedly-sub-merchants-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The transactions API from Spreedly — 5 operation(s) for transactions.
  name: Spreedly Transactions API
  phrasing_intents:
  - id: show-transactions
    intent: Get a transaction by token
    question: How do I look up a transaction's details from its token?
  - id: update-transactions
    intent: Sync a transaction's status with the gateway
    question: How do I refresh a transaction's status with the gateway?
  - id: complete-transactions
    intent: Complete a pending 3DS 2 transaction
    question: How do I complete a pending 3D Secure 2 transaction?
  - id: list-transactions
    intent: List transactions
    question: Which transactions have failed in my environment?
  - id: confirm-transactions
    intent: Confirm an offsite purchase or authorization
    question: How do I confirm a pending offsite purchase?
  - id: transcript-transactions
    intent: View a transaction's gateway transcript
    question: How do I see the raw exchange between Spreedly and the gateway for a transaction?
  phrasing_ops: 6
  slug: spreedly-transactions-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The verify API from Spreedly — 1 operation(s) for verify.
  name: Spreedly Verify API
  phrasing_intents:
  - id: verify-payment-method
    intent: Verify a credit card is chargeable
    question: Is a card actually chargeable before I try to charge it?
  phrasing_ops: 1
  slug: spreedly-verify-api
- baseURL: https://core.spreedly.com/v1
  baseurl_source: declared
  description: The void API from Spreedly — 1 operation(s) for void.
  name: Spreedly Void API
  phrasing_intents:
  - id: void-transaction
    intent: Void a transaction
    question: How do I cancel an authorization that hasn't settled yet?
  phrasing_ops: 1
  slug: spreedly-void-api
artifact_total: 42
asyncapis:
- description: ''
  name: Spreedly Webhooks
  slug: spreedly-webhooks
collections:
- collection_type: postman
  name: Spreedly API V1
  slug: postman-spreedly-api-v1
- collection_type: open
  name: Spreedly API V1
  slug: open-spreedly-api-v1
common:
- group: commercial
  href: https://artifacts.apis.io/spreedly/plans/spreedly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spreedly-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/spreedly/capabilities/spreedly-capability-edges.yml
  title: Spreedly Business Capability Map
  type: CapabilityMap
  url: capabilities/spreedly-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/spreedly/overview
- group: auth
  href: https://artifacts.apis.io/spreedly/security/spreedly-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spreedly-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.spreedly.com/security-compliance
- group: auth
  href: https://artifacts.apis.io/spreedly/security/spreedly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spreedly-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/spreedly/agentic-access/spreedly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spreedly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spreedly/authentication/spreedly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spreedly-authentication.yml
- group: build
  href: https://artifacts.apis.io/spreedly/packages/spreedly-packages.yml
  title: ''
  type: Packages
  url: packages/spreedly-packages.yml
- group: build
  href: https://artifacts.apis.io/spreedly/packages/spreedly-packages.yml
  title: ''
  type: SDKs
  url: packages/spreedly-packages.yml
- group: agent
  href: https://artifacts.apis.io/spreedly/mcp/spreedly-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spreedly-mcp.yml
- group: build
  href: https://artifacts.apis.io/spreedly/mcp/spreedly-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/spreedly-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/spreedly/llms/spreedly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spreedly-llms.txt
- group: agent
  href: https://artifacts.apis.io/spreedly/well-known/spreedly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spreedly-well-known.yml
- group: other
  href: https://artifacts.apis.io/spreedly/overlays/spreedly-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spreedly-api-v1-overlay.yaml
- group: design
  href: https://artifacts.apis.io/spreedly/conformance/spreedly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spreedly-conformance.yml
- group: design
  href: https://artifacts.apis.io/spreedly/errors/spreedly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spreedly-problem-types.yml
- group: build
  href: https://artifacts.apis.io/spreedly/errors/spreedly-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/spreedly-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/spreedly/lifecycle/spreedly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spreedly-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.spreedly.com/docs/major-changes
- group: start
  href: https://artifacts.apis.io/spreedly/sandbox/spreedly-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/spreedly-sandbox.yml
- group: design
  href: https://artifacts.apis.io/spreedly/conventions/spreedly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spreedly-conventions.yml
- group: design
  href: https://artifacts.apis.io/spreedly/conventions/spreedly-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/spreedly-conventions.yml
- group: design
  href: https://artifacts.apis.io/spreedly/data-model/spreedly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spreedly-data-model.yml
- group: design
  href: https://artifacts.apis.io/spreedly/asyncapi/spreedly-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spreedly-webhooks.yml
- group: design
  href: https://artifacts.apis.io/spreedly/components/spreedly-components.yml
  title: ''
  type: Components
  url: components/spreedly-components.yml
- group: agent
  href: https://artifacts.apis.io/spreedly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/spreedly/changelog/spreedly-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spreedly-changelog.yml
- group: build
  title: ''
  type: Postman
  url: https://docs.spreedlypostman.com/
- group: operate
  title: ''
  type: Support
  url: https://support.spreedly.com/
- group: company
  title: ''
  type: Website
  url: https://www.spreedly.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.spreedly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.spreedly.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developer.spreedly.com/reference/api-introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.spreedly.com/docs/overview
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.spreedly.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spreedly
- group: operate
  title: ''
  type: StatusPage
  url: https://status.spreedly.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spreedly.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.spreedly.com/blog
- group: auth
  title: ''
  type: Security
  url: https://www.spreedly.com/security
- group: start
  title: ''
  type: SignUp
  url: https://id.spreedly.com/readme/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spreedly.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.spreedly.com/#privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spreedly
- group: commercial
  href: https://artifacts.apis.io/spreedly/terms/spreedly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spreedly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spreedly/privacy/spreedly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spreedly-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/spreedly/deprecation/spreedly-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/spreedly-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/spreedly/compliance/spreedly-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spreedly-compliance.yml
- group: other
  href: https://artifacts.apis.io/spreedly/eligibility/spreedly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spreedly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spreedly/ai-preferences/spreedly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spreedly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spreedly/data-license/spreedly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spreedly-data-license.yml
created: '2026-07-24'
description: 'Spreedly is a United States payments orchestration platform and PCI-compliant card vault that lets merchants and platforms securely tokenize payment methods once and then transact against hundreds of payment gateways, processors, and third-party APIs through a single integration. Founded in 2008 and headquartered in Durham, North Carolina, Spreedly sits in the gateway/PSP layer of the deep, fragmented US payments market as an independent, network-agnostic intermediary rather than a card network or acquirer. Its Payments Orchestration offering combines a universal token vault, a normalized transaction API across many gateways, workflow-based routing (Composer), network tokenization, account updater (Card Refresher), 3-D Secure / SCA authentication, and Receivers for forwarding stored payment data to arbitrary third-party endpoints. Spreedly is strongly API-native: it publishes a public developer portal with complete reference documentation and a downloadable OpenAPI 3.1 specification
  for its Core Transactional API (https://core.spreedly.com/v1), authenticated with HTTP Basic auth using per-environment key/secret credentials.'
finops:
- has_sources: true
  method: derived
  name: Spreedly Finops
  primary_unit: subscription
  service_category: ''
  slug: spreedly-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at developer.spreedly.com; 5 tools listed.
  name: Spreedly MCP Server
  slug: spreedly-mcp-yml
modified: '2026-07-24'
name: Spreedly
nav: Providers
network: true
overview: 'Spreedly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Access Secrets API, Authorize API, Capture API, and 23 more. Tagged areas include Payments, United States, Payment Gateway, Payment Orchestration, and Payment Processing.


  The Spreedly catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Spreedly''s developer surface includes authentication, sandbox, changelog, support, documentation, API reference, getting-started guide, and 45 more developer resources.'
plans:
- name: Spreedly Plans Pricing
  plan_count: 2
  slug: spreedly-plans-pricing
- name: Spreedly Price Estimates
  plan_count: 0
  slug: spreedly-price-estimates
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Spreedly API Rules
  rule_count: 55
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 18
  slug: spreedly-rules
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.87
      facet: regulatory
      mean: 19.5
      score: 38.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.13
  coverage:
    artifact_dirs: 44
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 60.9
    developer_ergonomics: 70.3
    discoverability: 75.0
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 66.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 38.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spreedly/spreedly-2026-08-17T082042.png
security:
- kind: authentication
  name: Spreedly Authentication
  slug: spreedly-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Spreedly Domain Security
  slug: spreedly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Spreedly Trust Center
  slug: spreedly-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 4
skills:
- name: Authorize then capture a payment
  slug: spreedly-authorize-and-capture
  url: https://artifacts.apis.io/spreedly/skills/spreedly-authorize-and-capture.md
- name: Run a purchase through a Composer routing workflow
  slug: spreedly-composer-route-purchase
  url: https://artifacts.apis.io/spreedly/skills/spreedly-composer-route-purchase.md
- name: Refund or credit a settled transaction
  slug: spreedly-refund-transaction
  url: https://artifacts.apis.io/spreedly/skills/spreedly-refund-transaction.md
- name: Vault a card and charge it
  slug: spreedly-vault-and-charge
  url: https://artifacts.apis.io/spreedly/skills/spreedly-vault-and-charge.md
slug: spreedly
tags:
- Payments
- United States
- Payment Gateway
- Payment Orchestration
- Payment Processing
- Card Vault
- Tokenization
- Network Tokenization
- PCI Compliance
- Subscription
website: https://www.spreedly.com/
---
