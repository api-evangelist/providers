---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 102
  human_in_the_loop: 4
  name: send21-io Agentic Access
  operation_count: 146
  slug: send21-io-agentic-access
  summary_line: 146 operations · 102 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://send21.io
  baseurl_source: declared
  description: The Account API from send21-io — 2 operation(s) for account.
  name: send21-io Account API
  phrasing_intents:
  - id: getApiV1AccountStatus
    intent: Check my API account status
    question: Is my API account active and ready to send?
  - id: putApiV1AccountReceivingAddressPolicy
    intent: Set the account's receiving address policy
    question: How do I change which addresses my account accepts?
  phrasing_ops: 2
  slug: send21-io-account-api
- baseURL: https://send21.io
  baseurl_source: declared
  description: The Auth API from send21-io — 26 operation(s) for auth.
  name: send21-io Auth API
  phrasing_intents:
  - id: postApiV1AccountsAgentSignup
    intent: Sign up an agent account
    question: How do I create an account for an agent?
  - id: postApiV1AccountsClaimBegin
    intent: Start claiming an account with a token
    question: How do I begin claiming an account using a claim token?
  - id: postApiV1AccountsClaimPasskey
    intent: Claim an account with a passkey
    question: Can I claim an account using a passkey credential?
  - id: postApiV1AccountsClaimPassword
    intent: Claim an account with a password
    question: How do I claim an account by setting a password?
  - id: postApiV1AccountsClaimDecline
    intent: Decline an account claim
    question: How do I decline an account claim?
  - id: postApiV1AuthRegisterBegin
    intent: Start a user registration
    question: How do I begin registering a new user?
  - id: postApiV1AuthRegisterVerify
    intent: Verify a user registration code
    question: How do I verify the code sent during user registration?
  - id: postApiV1AuthRegisterComplete
    intent: Complete a user registration with a credential
    question: How do I finish registering a user with a passkey credential?
  phrasing_ops: 26
  slug: send21-io-auth-api
- baseURL: https://send21.io
  baseurl_source: declared
  description: The Checkout API from send21-io — 3 operation(s) for checkout.
  name: send21-io Checkout API
  phrasing_intents:
  - id: getApiV1CheckoutByToken
    intent: Get a checkout session
    question: How do I look up a customer's checkout session by its token?
  - id: postApiV1CheckoutByTokenSelect
    intent: Select a payment method for a checkout
    question: How does a customer choose a payment method on a checkout session?
  - id: getApiV1CheckoutByTokenStatus
    intent: Check a checkout session's status
    question: Has the customer's checkout session been paid or canceled?
  phrasing_ops: 3
  slug: send21-io-checkout-api
- baseURL: https://send21.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Demo API from send21-io — 3 operation(s) for demo.
  name: send21-io Demo API
  phrasing_intents:
  - id: getApiV1DemoConfig
    intent: Get the API demo configuration
    question: What demo settings does the API use?
  - id: postApiV1DemoDrafts
    intent: Create API demo drafts
    question: How do I create a draft for the API demo?
  - id: getApiV1DemoDraftsById
    intent: Get an API demo draft
    question: How do I fetch one API demo draft?
  phrasing_ops: 3
  slug: send21-io-demo-api
- baseURL: https://send21.io
  baseurl_source: declared
  description: The Drafts API from send21-io — 13 operation(s) for drafts.
  name: send21-io Drafts API
  phrasing_intents:
  - id: postApiV1Drafts
    intent: Create a payment draft
    question: How do I draft a payment to a receiver address?
  - id: getApiV1Drafts
    intent: List payment drafts
    question: Which payment drafts are still pending?
  - id: postApiV1DraftsBatch
    intent: Create a batch of payment drafts
    question: Can I create several payment drafts in one request?
  - id: getApiV1DraftsById
    intent: Get a payment draft
    question: What are the details of one payment draft?
  - id: getApiV1DraftsByIdStatus
    intent: Check a payment draft's status
    question: Has my payment draft been accepted or rejected?
  - id: postApiV1DraftsByIdCancel
    intent: Cancel a payment draft
    question: Can I cancel a payment draft before it is accepted?
  - id: postApiV1DraftsByIdRejectReceived
    intent: Reject a received payment draft
    question: Can I reject a draft that was sent to me?
  - id: postApiV1DraftsByIdAcceptReceived
    intent: Accept a received payment draft
    question: Can I accept a draft that was sent to me?
  phrasing_ops: 14
  slug: send21-io-drafts-api
- baseURL: https://send21.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Fees API from send21-io — 3 operation(s) for fees.
  name: send21-io Fees API
  phrasing_intents:
  - id: getApiV1FeesSchedule
    intent: Get the fee schedule
    question: What fees does the API charge?
  - id: getApiV1FeesAccrued
    intent: Get fees accrued
    question: How much has the API accrued in fees?
  - id: postApiV1FeesAccruedSettle
    intent: Settle accrued fees
    question: How do I settle my accrued API fees?
  phrasing_ops: 3
  slug: send21-io-fees-api
- baseURL: https://send21.io
  baseurl_source: declared
  description: The Rates API from send21-io — 1 operation(s) for rates.
  name: send21-io Rates API
  phrasing_intents:
  - id: getApiV1Rates
    intent: Get currency conversion rates
    question: What is the current exchange rate between two currencies?
  phrasing_ops: 1
  slug: send21-io-rates-api
- baseURL: https://send21.io
  baseurl_source: declared
  description: The RecurringTemplates API from send21-io — 4 operation(s) for recurringtemplates.
  name: send21-io Recurring Templates API
  phrasing_intents:
  - id: getApiV1RecurringTemplates
    intent: List recurring templates
    question: Which recurring templates are set up for sending?
  - id: postApiV1RecurringTemplates
    intent: Create a recurring template
    question: How do I schedule a recurring send as a template?
  - id: postApiV1RecurringTemplatesByIdPause
    intent: Pause a recurring template
    question: How do I stop a recurring template temporarily?
  - id: postApiV1RecurringTemplatesByIdResume
    intent: Resume a recurring template
    question: How do I restart a paused recurring template?
  - id: deleteApiV1RecurringTemplatesById
    intent: Delete a recurring template
    question: How do I delete a recurring template?
  phrasing_ops: 5
  slug: send21-io-recurringtemplates-api
- baseURL: https://send21.io
  baseurl_source: declared
  description: The Suggestions API from send21-io — 1 operation(s) for suggestions.
  name: send21-io Suggestions API
  phrasing_intents:
  - id: postApiV1Suggestions
    intent: Suggest an API endpoint
    question: How do I suggest a new API endpoint to the platform?
  phrasing_ops: 1
  slug: send21-io-suggestions-api
- baseURL: https://send21.io
  baseurl_source: declared
  description: '**send21 calls your server when a draft changes.** Register an endpoint with `POST /api/v1/webhooks` (scope `webhooks:manage`) and pick the events you want. The response contains the signing secret on'
  name: send21-io Webhooks API
  phrasing_intents:
  - id: getApiV1Webhooks
    intent: List webhooks
    question: Which webhooks are registered for my account?
  - id: postApiV1Webhooks
    intent: Create a webhook
    question: How do I register a webhook to receive events?
  - id: postApiV1WebhooksByIdTest
    intent: Send a test event to a webhook
    question: Can I trigger a test event to a webhook I already registered?
  - id: deleteApiV1WebhooksById
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  phrasing_ops: 4
  slug: send21-io-webhooks-api
- baseURL: https://send21.io
  baseurl_source: declared
  description: The Address Book API from send21-io — 2 operation(s) for address book.
  name: send21-io Address Book API
  phrasing_intents:
  - id: getApiV1AddressBook
    intent: List the address book
    question: What addresses are in my address book?
  - id: postApiV1AddressBook
    intent: Add an address to the address book
    question: How do I save a new address in my address book?
  - id: putApiV1AddressBookById
    intent: Replace an address book entry
    question: How do I overwrite an address book entry by id?
  - id: deleteApiV1AddressBookById
    intent: Delete an address book entry
    question: How do I remove an address from my address book?
  phrasing_ops: 4
  slug: send21-io-address-book-api
- baseURL: https://send21.io
  baseurl_source: declared
  description: The API Keys API from send21-io — 2 operation(s) for api keys.
  name: send21-io API Keys API
  phrasing_intents:
  - id: getApiV1ApiKeys
    intent: List my API keys
    question: Which API keys have I created?
  - id: postApiV1ApiKeys
    intent: Create an API key
    question: How do I generate a new API key?
  - id: deleteApiV1ApiKeysById
    intent: Delete an API key
    question: How do I revoke an old API key?
  phrasing_ops: 3
  slug: send21-io-api-keys-api
- baseURL: https://send21.io
  baseurl_source: declared
  description: The Payment Requests API from send21-io — 3 operation(s) for payment requests.
  name: send21-io Payment Requests API
  phrasing_intents:
  - id: postApiV1PaymentRequests
    intent: Create a payment request
    question: How do I send a customer a payment request for a specific amount?
  - id: getApiV1PaymentRequests
    intent: List payment requests
    question: Which payment requests have been sent for a given order?
  - id: getApiV1PaymentRequestsById
    intent: Get a payment request
    question: What is the status of a specific payment request?
  - id: postApiV1PaymentRequestsByIdCancel
    intent: Cancel a payment request
    question: How do I cancel a payment request that hasn't been paid yet?
  phrasing_ops: 4
  slug: send21-io-payment-requests-api
artifact_total: 52
asyncapis:
- description: ''
  name: Send21 Io Webhooks
  slug: send21-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/send21-io/capabilities/send21-io-capability-edges.yml
  title: send21-io Business Capability Map
  type: CapabilityMap
  url: capabilities/send21-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/send21-io/agentic-access/send21-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/send21-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/send21-io/plans/send21-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/send21-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/send21-io/rules/send21-io-rules.yml
  title: ''
  type: Spectral
  url: rules/send21-io-rules.yml
- group: design
  href: https://artifacts.apis.io/send21-io/json-ld/send21-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/send21-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/send21-io/vocabulary/send21-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/send21-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/send21-io/asyncapi/send21-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/send21-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/send21-io/data-model/send21-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/send21-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/send21-io/conventions/send21-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/send21-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/send21-io/conventions/send21-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/send21-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/send21-io/security/send21-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/send21-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/send21-io/authentication/send21-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/send21-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/send21-io/errors/send21-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/send21-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/send21-io/conformance/send21-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/send21-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/send21-io/llms/send21-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/send21-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/send21-io/well-known/send21-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/send21-io-security.txt
- group: agent
  href: https://artifacts.apis.io/send21-io/well-known/send21-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/send21-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/send21-io/hosts/send21-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/send21-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/send21-io/vendors/send21-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/send21-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://send21.io/login
- group: auth
  href: https://artifacts.apis.io/send21-io/security/send21-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/send21-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/send21-io/security/send21-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/send21-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://send21.io/
- group: docs
  title: ''
  type: Documentation
  url: https://send21.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://send21.io/swagger/v1/swagger.json
- group: start
  title: ''
  type: GettingStarted
  url: https://send21.io/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://send21.io/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/send21io
- group: commercial
  title: ''
  type: Pricing
  url: https://send21.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://send21.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://send21.io/privacy
- group: commercial
  href: https://artifacts.apis.io/send21-io/terms/send21-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/send21-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/send21-io/privacy/send21-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/send21-io-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/send21io/send21-plugin
created: '2026-10-31'
description: Send21 provides a non-custodial crypto payment link service and API for people and AI agents. Users can create pay links or invoices priced in various cryptocurrencies, including BTC, USDC, USDT, EURC, SOL, and ETH, and pay directly from their wallets via on-chain or Lightning. The platform emphasizes security, stating that it never holds users' money or private keys, and offers documentation, pricing, and demo pages for developers and businesses.
finops:
- has_sources: true
  method: derived
  name: send21-io Finops
  primary_unit: ''
  service_category: ''
  slug: send21-io-finops
  template: true
image: https://send21.io/og/send21-card.png
json_schemas:
- name: AccountStatusResponse
  property_count: 11
  slug: send21-io-account-status-response
- name: AddressBookEntryResponse
  property_count: 8
  slug: send21-io-address-book-entry-response
- name: AddressBookUpsertRequest
  property_count: 5
  slug: send21-io-address-book-upsert-request
- name: AgentSignupResponse
  property_count: 7
  slug: send21-io-agent-signup-response
- name: ApiKeyCreatedResponse
  property_count: 6
  slug: send21-io-api-key-created-response
- name: ApiKeyResponse
  property_count: 9
  slug: send21-io-api-key-response
- name: CheckoutInfoResponse
  property_count: 12
  slug: send21-io-checkout-info-response
- name: CheckoutSelectRequest
  property_count: 3
  slug: send21-io-checkout-select-request
- name: CheckoutStatusResponse
  property_count: 6
  slug: send21-io-checkout-status-response
- name: ClaimInfoResponse
  property_count: 6
  slug: send21-io-claim-info-response
- name: ClaimPasskeyRequest
  property_count: 4
  slug: send21-io-claim-passkey-request
- name: CreateApiKeyRequest
  property_count: 3
  slug: send21-io-create-api-key-request
- name: CreateDraftRequest
  property_count: 14
  slug: send21-io-create-draft-request
- name: CreateWebhookRequest
  property_count: 2
  slug: send21-io-create-webhook-request
- name: DemoDraftResponse
  property_count: 14
  slug: send21-io-demo-draft-response
- name: DraftResponse
  property_count: 39
  slug: send21-io-draft-response
- name: FeeBreakdownResponse
  property_count: 13
  slug: send21-io-fee-breakdown-response
- name: MeResponse
  property_count: 8
  slug: send21-io-me-response
- name: PaymentRequestResponse
  property_count: 20
  slug: send21-io-payment-request-response
- name: QueuedResponse
  property_count: 1
  slug: send21-io-queued-response
- name: QuoteInfo
  property_count: 18
  slug: send21-io-quote-info
- name: RateResponse
  property_count: 4
  slug: send21-io-rate-response
- name: ReceivingAddressPolicyRequest
  property_count: 1
  slug: send21-io-receiving-address-policy-request
- name: ReceivingAddressPolicyResponse
  property_count: 1
  slug: send21-io-receiving-address-policy-response
- name: RegisterCompleteRequest
  property_count: 3
  slug: send21-io-register-complete-request
- name: SentResponse
  property_count: 1
  slug: send21-io-sent-response
- name: StepUpCompleteRequest
  property_count: 3
  slug: send21-io-step-up-complete-request
- name: SuggestionRequest
  property_count: 2
  slug: send21-io-suggestion-request
- name: WebhookCreatedResponse
  property_count: 3
  slug: send21-io-webhook-created-response
- name: WebhookResponse
  property_count: 5
  slug: send21-io-webhook-response
jsonld:
- class_count: 100
  name: Send21 Io Context
  property_count: 257
  slug: send21-io-context
layout: provider
modified: '2026-10-31'
name: send21-io
nav: Providers
network: true
overview: 'send21-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Auth API, Checkout API, and 10 more. Tagged areas include Company, Payments, Cryptocurrency, Non-custodial, and Artificial Intelligence.


  The send21-io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  send21-io''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 28 more developer resources.'
plans:
- name: send21-io Plans Pricing
  plan_count: 1
  slug: send21-io-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: send21-io API Rules
  rule_count: 50
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 2
  slug: send21-io-rules
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 19.5
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 54.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.09
  coverage:
    artifact_dirs: 35
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 67.3
    developer_ergonomics: 50.5
    discoverability: 83.9
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/send21-io/send21-io-2026-11-03T143012.png
security:
- kind: authentication
  name: send21-io Authentication
  slug: send21-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: send21-io Domain Security
  slug: send21-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: send21-io Vulnerability Disclosure
  slug: send21-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: send21-io
tags:
- Company
- Payments
- Cryptocurrency
- Non-custodial
- Artificial Intelligence
website: https://send21.io/
---
