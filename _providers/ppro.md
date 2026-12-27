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
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-26'
api_count: 11
apis:
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Authorization Endpoints API from PPRO — 5 operation(s) for authorization endpoints.
  name: PPRO Authorization Endpoints API
  phrasing_intents:
  - id: confirm
    intent: Confirm an authorization on a payment agreement
    question: How do I confirm an authorization on a payment agreement?
  - id: searchPaymentCharge
    intent: List payment charges
    question: Which charges were made against a particular payment agreement?
  - id: authorize
    intent: Charge a consumer's payment method
    question: How do I charge a consumer's card or bank account?
  - id: getAuthorizations
    intent: List authorizations on a charge
    question: What authorizations were made on a charge?
  - id: postV1PaymentChargesByPaymentChargeIdAuthorizations
    intent: Confirm an authorization on a charge
    question: How do I confirm an authorization on a payment charge?
  - id: getPaymentCharge
    intent: Get a payment charge
    question: What are the details of a payment charge?
  - id: getAuthorization
    intent: Get one authorization on a charge
    question: What happened in a specific authorization operation?
  phrasing_ops: 7
  slug: ppro-authorization-endpoints-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Capture Endpoints API from PPRO — 2 operation(s) for capture endpoints.
  name: PPRO Capture Endpoints API
  phrasing_intents:
  - id: getCaptures
    intent: List captures on a payment charge
    question: Which captures have been taken against a payment charge?
  - id: capture
    intent: Capture part or all of a charge
    question: How do I capture the remaining amount on a charge?
  - id: getCapture
    intent: Get one capture on a charge
    question: What are the details of one capture on a charge?
  phrasing_ops: 3
  slug: ppro-capture-endpoints-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: Endpoints for generating and retrieving dispute reports
  name: PPRO Dispute Reports API
  phrasing_intents:
  - id: disputeReports
    intent: Generate a dispute report for a date range
    question: How do I get a report of all my chargebacks over a date range?
  - id: getReportById
    intent: Download a dispute report
    question: Where do I download the dispute report once it's ready?
  phrasing_ops: 2
  slug: ppro-dispute-reports-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Disputes API from PPRO — 6 operation(s) for disputes.
  name: PPRO Disputes API
  phrasing_intents:
  - id: postMessage
    intent: Post a message to a dispute
    question: How do I reply to a chargeback dispute?
  - id: uploadFile
    intent: Upload a file to a dispute
    question: How do I attach evidence to a dispute?
  - id: actionDispute
    intent: Accept, challenge or offer on a dispute
    question: How do I accept a chargeback?
  - id: getDisputes
    intent: Find disputes for a charge
    question: Which disputes exist for a particular charge?
  - id: downloadFile
    intent: Download a file from a dispute
    question: How do I download evidence attached to a dispute?
  - id: getById
    intent: Get a dispute
    question: What is the current status of a dispute?
  phrasing_ops: 6
  slug: ppro-disputes-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Enrollment Endpoints API from PPRO — 2 operation(s) for enrollment endpoints.
  name: PPRO Enrollment Endpoints API
  phrasing_intents:
  - id: list
    intent: List a merchant's payment method enrollments
    question: Which payment methods has a merchant enrolled?
  - id: enroll
    intent: Enroll a payment method
    question: How do I enroll a card or bank account for a merchant?
  - id: fetch
    intent: Get a payment method enrollment
    question: What is the status of one enrollment?
  phrasing_ops: 3
  slug: ppro-enrollment-endpoints-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Internal API from PPRO — 4 operation(s) for internal.
  name: PPRO Internal API
  phrasing_intents:
  - id: getChargebacks
    intent: List chargebacks
    question: Which chargebacks were filed against a particular dispute?
  - id: getChargebackReversals
    intent: List chargeback reversals
    question: What chargeback reversals have been recorded for a dispute?
  - id: getChargeback
    intent: Get a chargeback
    question: What are the details of a chargeback?
  - id: getChargebackReversal
    intent: Get a chargeback reversal
    question: What does a chargeback reversal contain?
  phrasing_ops: 4
  slug: ppro-internal-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: Merchant management
  name: PPRO Merchants API
  phrasing_intents:
  - id: createMerchant
    intent: Create a merchant
    question: How do I onboard a new merchant with its legal entity and address?
  - id: getMerchant
    intent: Get a merchant's details
    question: What are the details of a merchant I created?
  - id: updateMerchant
    intent: Update a merchant's details
    question: Can I change just a merchant's phone number or webhooks?
  - id: replaceMerchant
    intent: Replace a merchant's details
    question: How do I overwrite a merchant's legal name and address in one call?
  - id: deactivateMerchant
    intent: Deactivate a merchant
    question: How do I deactivate a merchant that is no longer trading?
  - id: listMerchantPeople
    intent: List people linked to a merchant
    question: Who are the directors and beneficial owners of a merchant?
  - id: associatePersonWithMerchant
    intent: Add a person to a merchant
    question: How do I add a director to a merchant?
  - id: dissociatePersonFromMerchant
    intent: Remove a person from a merchant
    question: How do I remove a director from a merchant?
  phrasing_ops: 8
  slug: ppro-merchants-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Payment Agreement Revocations API from PPRO — 1 operation(s) for payment agreement revocations.
  name: PPRO Payment Agreement Revocations API
  phrasing_intents:
  - id: revokeAgreement
    intent: Revoke a payment agreement
    question: How do I cancel a recurring payment agreement?
  phrasing_ops: 1
  slug: ppro-payment-agreement-revocations-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Payment Agreements API from PPRO — 2 operation(s) for payment agreements.
  name: PPRO Payment Agreements API
  phrasing_intents:
  - id: createAgreement
    intent: Create a recurring payment agreement
    question: How do I set up a recurring payment agreement for a card?
  - id: fetchPaymentAgreement
    intent: Get a payment agreement
    question: What are the details of a recurring payment agreement?
  phrasing_ops: 2
  slug: ppro-payment-agreements-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The payment-charge-controller API from PPRO — 1 operation(s) for payment-charge-controller.
  name: PPRO Payment Charge Controller API
  phrasing_intents:
  - id: getFundsStatuses
    intent: Get funds statuses for a payment charge
    question: What are the latest funds statuses for a payment charge capture?
  phrasing_ops: 1
  slug: ppro-payment-charge-controller-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Payment Charges API from PPRO — 1 operation(s) for payment charges.
  name: PPRO Payment Charges API
  phrasing_intents:
  - id: createCharge
    intent: Charge a payment agreement
    question: How do I charge a customer's payment agreement?
  phrasing_ops: 1
  slug: ppro-payment-charges-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Payment Instruments API from PPRO — 2 operation(s) for payment instruments.
  name: PPRO Payment Instruments API
  phrasing_intents:
  - id: fetchPaymentInstrument
    intent: Get a saved card or bank account
    question: How do I look up a card or bank account a customer saved?
  - id: updatePaymentInstrument
    intent: Update a saved card or bank account
    question: Can I change the details of a card or bank account a customer saved?
  - id: deletePaymentInstrument
    intent: Delete a saved card or bank account
    question: How do I remove a card or bank account a customer saved?
  - id: createPaymentInstrument
    intent: Save a card or bank account for a customer
    question: How do I save a card or bank account for a customer?
  phrasing_ops: 4
  slug: ppro-payment-instruments-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Payment Sessions API from PPRO — 3 operation(s) for payment sessions.
  name: PPRO Payment Sessions API
  phrasing_intents:
  - id: createSession
    intent: Create a payment session
    question: How do I start a one-time or recurring payment session for a consumer?
  - id: authorizeSession
    intent: Authorize a payment charge or agreement
    question: Can I authorize a one-off charge on a payment session?
  - id: fetchSession
    intent: Get a payment session
    question: What are the details of a payment session?
  - id: patchSession
    intent: Update a payment session
    question: Can I change the amount or descriptor of an existing payment session?
  phrasing_ops: 4
  slug: ppro-payment-sessions-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: Person management
  name: PPRO People API
  phrasing_intents:
  - id: createPerson
    intent: Create a person record
    question: How do I add a new person to the people database?
  - id: getPerson
    intent: Get a person record
    question: What are the details of a person in the people database?
  - id: updatePerson
    intent: Update part of a person
    question: Can I change just a person's email address?
  - id: replacePerson
    intent: Replace a person record
    question: How do I overwrite a person's full record with new details?
  - id: deactivatePerson
    intent: Deactivate a person
    question: How do I deactivate a person record?
  phrasing_ops: 5
  slug: ppro-people-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: Platform management
  name: PPRO Platforms API
  phrasing_intents:
  - id: listPlatforms
    intent: List platforms
    question: Which platforms are set up for my organization?
  - id: createPlatform
    intent: Create a platform
    question: How do I add a new platform for a payment service provider?
  - id: getPlatform
    intent: Get a platform's details
    question: What details are stored for one platform?
  - id: updatePlatform
    intent: Update a platform's details
    question: Can I change the legal entity name of an existing platform?
  phrasing_ops: 4
  slug: ppro-platforms-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: PSP management
  name: PPRO PS Ps API
  phrasing_intents:
  - id: listPsps
    intent: List payment service providers
    question: Which PSPs are available to my organization?
  - id: getPsp
    intent: Get a payment service provider
    question: What details are stored for one PSP?
  phrasing_ops: 2
  slug: ppro-psps-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Refund Endpoints API from PPRO — 2 operation(s) for refund endpoints.
  name: PPRO Refund Endpoints API
  phrasing_intents:
  - id: getRefunds
    intent: List refunds on a charge
    question: Which refunds have been issued against a captured payment charge?
  - id: refund
    intent: Refund part of a captured charge
    question: How do I refund a portion of a captured charge?
  - id: getRefund
    intent: Get one refund on a charge
    question: What is the status of a specific refund on a charge?
  phrasing_ops: 3
  slug: ppro-refund-endpoints-api
- baseURL: https://api.eu.ppro.com
  baseurl_source: declared
  description: The Void Endpoints API from PPRO — 2 operation(s) for void endpoints.
  name: PPRO Void Endpoints API
  phrasing_intents:
  - id: getVoids
    intent: List voids on a charge
    question: Which voids have been run against a particular charge?
  - id: processVoid
    intent: Void part of an uncaptured charge
    question: Can I reverse a charge before it is captured?
  - id: getVoid
    intent: Get one void on a charge
    question: What happened when a specific void ran on a charge?
  phrasing_ops: 3
  slug: ppro-void-endpoints-api
artifact_total: 31
asyncapis:
- description: ''
  name: Ppro Webhooks
  slug: ppro-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ppro/capabilities/ppro-capability-edges.yml
  title: PPRO Business Capability Map
  type: CapabilityMap
  url: capabilities/ppro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ppro/mcp/ppro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ppro-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.ppro.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developerhub.ppro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developerhub.ppro.com/global-api/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://developerhub.ppro.com/global-api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developerhub.ppro.com/global-api/docs/get-started
- group: auth
  href: https://artifacts.apis.io/ppro/authentication/ppro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ppro-authentication.yml
- group: design
  href: https://artifacts.apis.io/ppro/conventions/ppro-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ppro-conventions.yml
- group: design
  href: https://artifacts.apis.io/ppro/conventions/ppro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ppro-conventions.yml
- group: operate
  href: https://artifacts.apis.io/ppro/rate-limits/ppro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ppro-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ppro/errors/ppro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ppro-problem-types.yml
- group: build
  href: https://artifacts.apis.io/ppro/errors/ppro-failure-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/ppro-failure-codes.yml
- group: design
  href: https://artifacts.apis.io/ppro/lifecycle/ppro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ppro-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ppro.com/
- group: operate
  href: https://artifacts.apis.io/ppro/changelog/ppro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ppro-changelog.yml
- group: start
  href: https://artifacts.apis.io/ppro/sandbox/ppro-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ppro-sandbox.yml
- group: build
  href: https://artifacts.apis.io/ppro/packages/ppro-packages.yml
  title: ''
  type: Packages
  url: packages/ppro-packages.yml
- group: build
  href: https://artifacts.apis.io/ppro/packages/ppro-packages.yml
  title: ''
  type: SDKs
  url: packages/ppro-packages.yml
- group: design
  href: https://artifacts.apis.io/ppro/components/ppro-components.yml
  title: ''
  type: Components
  url: components/ppro-components.yml
- group: design
  href: https://artifacts.apis.io/ppro/data-model/ppro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ppro-data-model.yml
- group: design
  href: https://artifacts.apis.io/ppro/conformance/ppro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ppro-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ppro/security/ppro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ppro-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.ppro.com/
- group: agent
  href: https://artifacts.apis.io/ppro/well-known/ppro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ppro-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ppro/llms/ppro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ppro-llms.txt
- group: agent
  href: https://artifacts.apis.io/ppro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/pprodev
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PPRO
- group: company
  title: ''
  type: Blog
  url: https://www.ppro.com/news/
- group: operate
  title: ''
  type: Support
  url: https://www.ppro.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.ppro.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ppro.com/legal/payment-services-agreement-general-terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ppro.com/legal/privacy-notice/
- group: commercial
  href: https://artifacts.apis.io/ppro/plans/ppro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ppro-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/ppro/terms/ppro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ppro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ppro/privacy/ppro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ppro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ppro/compliance/ppro-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ppro-compliance.yml
- group: other
  href: https://artifacts.apis.io/ppro/eligibility/ppro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ppro-eligibility.yml
created: '2026-08-26'
description: PPRO is a local payments infrastructure company that lets payment service providers, acquirers, platforms and enterprise merchants accept the payment methods consumers actually use in their own market — bank redirects such as iDEAL, BLIK, Przelewy24 and Pay By Bank, wallets such as Alipay, WeChat Pay, Amazon Pay, Cash App Pay, TWINT and Swish, cash and voucher rails such as Boleto, OXXO, Multibanco and Indomaret, SEPA Direct Debit, Pix, UPI, BNPL and stablecoins — through a single REST integration. The PPRO Global API is an OpenAPI 3.1 platform built around four core objects (payment charges, payment instruments, payment agreements and payment sessions) plus captures, refunds, voids, fund statuses, disputes and chargebacks, with CloudEvents 1.0.2 webhooks, an idempotency-key contract, a documented token-bucket rate limit, a Drop-in Checkout component library and a hosted Model Context Protocol server so coding agents can call the platform directly.
finops:
- has_sources: true
  method: derived
  name: PPRO Finops
  primary_unit: ''
  service_category: ''
  slug: ppro-finops
  template: true
image: https://files.readme.io/920bf80-ppro_logo_black.svg
layout: provider
mcp_servers:
- description: PPRO publishes a first-party, hosted Model Context Protocol server that fronts the Global API. It is a streamable-HTTP MCP server (serverInfo global-api-mcp 1.0.0, protocolVersion 2025-06-18) exposing
  name: PPRO Global API MCP Server
  slug: ppro-global-api-mcp-server
modified: '2026-08-26'
name: PPRO
nav: Providers
network: true
overview: 'PPRO publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Authorization Endpoints API, Capture Endpoints API, Dispute Reports API, and 15 more. Tagged areas include Payments, Local Payment Methods, Financial Services, Fintech, and Acquiring.


  The PPRO catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PPRO''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, sandbox, engineering blog, and 32 more developer resources.'
plans:
- name: PPRO Plans Pricing
  plan_count: 0
  slug: ppro-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 4
  name: PPRO Rate Limits
  slug: ppro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: PPRO API Rules
  rule_count: 57
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 9
  slug: ppro-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 19.5
      score: 21.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.13
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 61.7
    developer_ergonomics: 63.4
    discoverability: 80.0
    operational_transparency: 69.0
  previous_composite: 56.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ppro/ppro-2026-09-02T151851.png
security:
- kind: authentication
  name: PPRO Authentication
  slug: ppro-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PPRO Domain Security
  slug: ppro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PPRO Vulnerability Disclosure
  slug: ppro-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: PPRO Trust Center
  slug: ppro-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: ppro-collect-a-local-payment
  slug: ppro-collect-a-local-payment
  url: https://artifacts.apis.io/ppro/skills/ppro-collect-a-local-payment.md
- name: ppro-handle-a-dispute
  slug: ppro-handle-a-dispute
  url: https://artifacts.apis.io/ppro/skills/ppro-handle-a-dispute.md
- name: ppro-set-up-recurring-payments
  slug: ppro-set-up-recurring-payments
  url: https://artifacts.apis.io/ppro/skills/ppro-set-up-recurring-payments.md
slug: ppro
tags:
- Payments
- Local Payment Methods
- Financial Services
- Fintech
- Acquiring
- Checkout
- E-Commerce
- Digital Wallet
- Recurring Payments
- Disputes
- Chargebacks
- Company
website: https://www.ppro.com/
---
