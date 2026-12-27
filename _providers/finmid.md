---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 0
  name: Finmid Agentic Access
  operation_count: 65
  slug: finmid-agentic-access
  summary_line: 65 operations · 43 acting
api_count: 2
apis:
- description: 'Embed B2B payment and financing into a platform: onboard buyers and sellers, create payment requests financed by a finmid loan, create payouts, upload documents, and track repayment. JSON over HTTPS, '
  name: finmid B2B Payments API
  slug: finmid-b2b-payments-api-2
- description: 'Offer pre-approved, customizable financing to businesses on a platform: real-time offer generation, an embeddable acceptance widget (iframe), business onboarding and KYB, fundings, and business paymen'
  name: finmid Capital API
  slug: finmid-capital-api-2
- baseURL: https://api.finmid.com
  baseurl_source: declared
  description: The Beta Endpoints API from Finmid — 1 operation(s) for beta endpoints.
  name: Finmid Beta Endpoints API
  phrasing_intents:
  - id: get-settlement-report
    intent: Report payouts to sellers
    question: How much money has been paid out to my sellers this month?
  phrasing_ops: 1
  slug: finmid-beta-endpoints-api
- baseURL: https://api.finmid.com
  baseurl_source: declared
  description: The Business API from Finmid — 6 operation(s) for business.
  name: Finmid Business API
  phrasing_intents:
  - id: create-business
    intent: Register a business for offers
    question: How do I register a new business so it can get pre-approved offers?
  - id: get-business
    intent: Check a business's shared data
    question: What data has been shared for a business so far?
  - id: add-business-kyb-data
    intent: Submit a business's KYB data
    question: How do I share a business's personal data after it accepts an offer?
  - id: create-kyb-business-document-upload
    intent: Upload a KYB document
    question: How do I upload a business's KYB file?
  - id: update-business-non-pi
    intent: Update a business's non-PI data
    question: Can I change a business's bank account or founding date later?
  - id: submit-business-performance-data
    intent: Submit a business's performance data
    question: How do I share a business's transaction volume for offers?
  phrasing_ops: 6
  slug: finmid-business-api
- baseURL: https://api.finmid.com
  baseurl_source: declared
  description: The Buyer API from Finmid — 4 operation(s) for buyer.
  name: Finmid Buyer API
  phrasing_intents:
  - id: create-buyer-v2
    intent: Onboard a new buyer
    question: How do I onboard a new buyer for B2B lending?
  - id: get-buyers-for-platform
    intent: List buyers
    question: Which buyers on my platform are eligible for lending?
  - id: get-buyer-v2
    intent: Get a buyer's details
    question: What legal name and address does a buyer have?
  - id: update-buyer-v2
    intent: Update a buyer's details
    question: Can I change a buyer's phone number after onboarding?
  - id: get-buyer-limit-v2
    intent: Estimate a buyer's financing limit
    question: What is the estimated payment limit for a buyer?
  phrasing_ops: 5
  slug: finmid-buyer-api
- baseURL: https://api.finmid.com
  baseurl_source: declared
  description: Endpoints for managing Capital Max applications.
  name: Finmid Capital Max API
  phrasing_intents:
  - id: get-capital-max
    intent: Get a business's Capital Max state
    question: What Capital Max applications has a business submitted?
  phrasing_ops: 1
  slug: finmid-capital-max-api
- baseURL: https://api.finmid.com
  baseurl_source: declared
  description: The CSP Financial Document API from Finmid — 4 operation(s) for csp financial document.
  name: Finmid CSP Financial Document API
  phrasing_intents:
  - id: list-csp-documents
    intent: List a business's CSP financial documents
    question: Which CSP financial documents has my business uploaded?
  - id: finalize-csp-document-submission
    intent: Finalize a CSP document submission
    question: How do I lock in the CSP documents I've uploaded?
  - id: create-csp-document-upload
    intent: Upload a CSP financial document
    question: How do I upload a CSP financial document for a business?
  - id: delete-csp-document
    intent: Delete a CSP financial document
    question: Can I delete a CSP document before the submission is finalized?
  phrasing_ops: 4
  slug: finmid-csp-financial-document-api
- baseURL: https://api.finmid.com
  baseurl_source: declared
  description: The Document API from Finmid — 2 operation(s) for document.
  name: Finmid Document API
  phrasing_intents:
  - id: list-funding-documents
    intent: List documents for a funding
    question: What invoices and terms documents are attached to a capital funding?
  - id: get-document-url
    intent: Get a download URL for a document
    question: How do I download a capital funding document?
  phrasing_ops: 2
  slug: finmid-document-api
- baseURL: https://api.finmid.com
  baseurl_source: declared
  description: The Funding API from Finmid — 2 operation(s) for funding.
  name: Finmid Funding API
  phrasing_intents:
  - id: get-fundings-for-business
    intent: List a business's fundings
    question: What funding has a business been approved for?
  - id: get-payments-for-credit
    intent: List payments on a funding
    question: What payments have been made against a funding?
  phrasing_ops: 2
  slug: finmid-funding-api
- baseURL: https://api.finmid.com
  baseurl_source: declared
  description: Endpoints for managing Funding Applications.
  name: Finmid Funding Application API
  phrasing_intents:
  - id: get-funding-applications
    intent: List a business's funding applications
    question: Which funding applications has a business submitted?
  phrasing_ops: 1
  slug: finmid-funding-application-api
- baseURL: https://api.finmid.com
  baseurl_source: declared
  description: The Incoming Webhook API from Finmid — 2 operation(s) for incoming webhook.
  name: Finmid Incoming Webhook API
  phrasing_intents:
  - id: receive-incoming-webhook
    intent: Receive a generic incoming webhook
    question: How do I send generic data to finmid through an incoming webhook?
  - id: receive-payout-outcome
    intent: Report a payout outcome
    question: How does a platform confirm a payout was settled or failed?
  phrasing_ops: 2
  slug: finmid-incoming-webhook-api
- baseURL: https://api.finmid.com
  baseurl_source: declared
  description: The Offer API from Finmid — 4 operation(s) for offer.
  name: Finmid Offer API
  phrasing_intents:
  - id: get-current-offer-state
    intent: Get the current capital offer for a business
    question: What is the status of the capital offer currently available to a business?
  - id: report-platform-check
    intent: Report a platform's credit check on a business
    question: How does a platform report a credit check result on a business?
  - id: create-signature-link
    intent: Create a signature link for a capital offer
    question: How do I send a business to sign a capital offer in finmid's iframe?
  - id: get-active-offer-group
    intent: Get the active offer group for a business
    question: Which offers are currently available for a business to accept?
  phrasing_ops: 4
  slug: finmid-offer-api
- baseURL: https://api.finmid.com
  baseurl_source: declared
  description: The Offer Group API from Finmid — 3 operation(s) for offer group.
  name: Finmid Offer Group API
  phrasing_intents:
  - id: report-platform-check
    intent: Report a platform capital check
    question: How does a platform report that a business passed or failed a capital check?
  - id: create-signature-link
    intent: Create a signature link for an offer
    question: How do I send a business to sign an offer through finmid's signature screen?
  - id: get-active-offer-group
    intent: Get a business's active offer group
    question: Which offer group is currently active for a business?
  phrasing_ops: 3
  slug: finmid-offer-group-api
- baseURL: https://api.finmid.com
  baseurl_source: declared
  description: The Onboarding API from Finmid — 1 operation(s) for onboarding.
  name: Finmid Onboarding API
  phrasing_intents:
  - id: get-latest-onboarding
    intent: Get a business's latest onboarding status
    question: Has my business's onboarding been approved yet?
  phrasing_ops: 1
  slug: finmid-onboarding-api
- baseURL: https://api.finmid.com
  baseurl_source: declared
  description: The Payment API from Finmid — 4 operation(s) for payment.
  name: Finmid Payment API
  phrasing_intents:
  - id: get-payment-batch
    intent: Get a capital payment batch
    question: How much did my businesses pay in a capital batch?
  - id: report-funds-collection
    intent: Report collected funds for a capital batch
    question: How do I tell finmid I collected funds from my businesses for a batch?
  - id: report-payment
    intent: Report a payment collection
    question: How do I report a payment a business made to finmid?
  - id: execute-payment-transaction
    intent: Pay out capital to a business
    question: How do I pay out capital to a business?
  phrasing_ops: 4
  slug: finmid-payment-api
- baseURL: https://api.finmid.com
  baseurl_source: declared
  description: The Payment Request API from Finmid — 6 operation(s) for payment request.
  name: Finmid Payment Request API
  phrasing_intents:
  - id: create-payment-request-v2
    intent: Create a B2B payment request
    question: How do I reserve a loan amount against an order for a buyer?
  - id: get-payment-requests-v2
    intent: List B2B payment requests
    question: Which B2B payment requests were created between two dates?
  - id: get-payment-request-v2
    intent: Get a B2B payment request
    question: What are the details of one B2B payment request?
  - id: cancel-payment-request-v2
    intent: Cancel a B2B payment request
    question: How do I release the loan amount reserved on a payment request?
  - id: create-payment-request-payout
    intent: Pay out a B2B payment request
    question: How do I pay the seller from a B2B payment request?
  - id: update-payment-request-v2
    intent: Update a B2B payment request
    question: Can I change the invoice number or due date on a payment request?
  phrasing_ops: 6
  slug: finmid-payment-request-api
- baseURL: https://api.finmid.com
  baseurl_source: declared
  description: The Sales statements API from Finmid — 1 operation(s) for sales statements.
  name: Finmid Sales statements API
  phrasing_intents:
  - id: get-sales-statements
    intent: Get a batch's sales statement totals
    question: How much has each business in a batch earned, and what is the platform commission?
  - id: add-sales-statements
    intent: Report a business's sales data for repayment
    question: How do I share a business's sales revenue so repayment amounts are calculated?
  phrasing_ops: 2
  slug: finmid-sales-statements-api
- baseURL: https://api.finmid.com
  baseurl_source: declared
  description: The Seller API from Finmid — 4 operation(s) for seller.
  name: Finmid Seller API
  phrasing_intents:
  - id: create-seller-v2
    intent: Onboard a new B2B seller
    question: How do I onboard a new seller so they can take part in lending?
  - id: get-sellers-for-platform
    intent: List B2B sellers
    question: Which sellers on my platform are ready for lending?
  - id: get-seller-v2
    intent: Get a B2B seller's details
    question: What legal name and bank account does a particular seller have?
  - id: update-seller-v2
    intent: Update a B2B seller's details
    question: Can I change a seller's email or phone number?
  - id: update-seller-bank-account-v2
    intent: Change a seller's bank payout account
    question: Can I change the bank account a seller gets paid into?
  phrasing_ops: 5
  slug: finmid-seller-api
- baseURL: https://api.finmid.com
  baseurl_source: declared
  description: The Simulation API from Finmid — 17 operation(s) for simulation.
  name: Finmid Simulation API
  phrasing_intents:
  - id: simulate-buyer-v2
    intent: Simulate onboarding a buyer
    question: How do I create a buyer in the sandbox and set its status?
  - id: simulate-payment-request-repayment-v2
    intent: Simulate a payment request repayment
    question: Can I simulate a business repaying a payment request in sandbox?
  - id: simulate-seller-v2
    intent: Simulate onboarding a seller
    question: How do I create a seller in the sandbox and set its status?
  - id: simulate-batch-payment
    intent: Simulate a bank transfer for a batch
    question: How do I simulate a bank transfer payment for a batch in sandbox?
  - id: simulate-accept-offers
    intent: Accept an offer on a business's behalf
    question: How do I accept an active offer for a business through the API?
  - id: simulate-capital-max-review
    intent: Simulate a Capital Max review outcome
    question: How do I end a Capital Max review with a specific outcome?
  - id: simulate-create-offers
    intent: Simulate Capital Max offer creation
    question: How do I trigger Capital Max offer creation for a business?
  - id: simulate-expire-offers
    intent: Simulate an offer expiring
    question: How do I simulate a business missing the offer acceptance window?
  phrasing_ops: 17
  slug: finmid-simulation-api
- baseURL: https://api.finmid.com
  baseurl_source: declared
  description: The Tasks API from Finmid — 2 operation(s) for tasks.
  name: Finmid Tasks API
  phrasing_intents:
  - id: upload-payment-request-documents
    intent: Upload documents for a payment request
    question: How do I attach invoices to a payment request that needs spot checks?
  - id: get-tasks
    intent: List payment tasks
    question: What payment tasks do I have to complete?
  phrasing_ops: 2
  slug: finmid-tasks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Finmid Webhooks
  slug: finmid-webhooks
common:
- group: other
  href: https://artifacts.apis.io/finmid/capabilities/finmid-capability-edges.yml
  title: Finmid Business Capability Map
  type: CapabilityMap
  url: capabilities/finmid-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/finmid/agentic-access/finmid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finmid-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/finmid/rules/finmid-rules.yml
  title: ''
  type: Spectral
  url: rules/finmid-rules.yml
- group: design
  href: https://artifacts.apis.io/finmid/vocabulary/finmid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finmid-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/finmid/errors/finmid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finmid-problem-types.yml
- group: other
  href: https://artifacts.apis.io/finmid/hosts/finmid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finmid-hosts.yml
- group: other
  href: https://artifacts.apis.io/finmid/vendors/finmid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finmid-vendors.yml
- group: auth
  href: https://artifacts.apis.io/finmid/security/finmid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finmid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.finmid.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.finmid.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.finmid.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.finmid.com/reference/api-introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.finmid.com/docs/finmid-products
- group: company
  title: ''
  type: Blog
  url: https://finmid.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/finmid
- group: start
  title: ''
  type: SignUp
  url: https://platform.finmid.com
- group: start
  title: ''
  type: Login
  url: https://platform.finmid.com
- group: operate
  title: ''
  type: Support
  url: mailto:support@finmid.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finmid.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finmid.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://finmid.statuspage.io
- group: design
  href: https://artifacts.apis.io/finmid/lifecycle/finmid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/finmid-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/finmid/llms/finmid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finmid-llms.txt
- group: auth
  href: https://artifacts.apis.io/finmid/authentication/finmid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finmid-authentication.yml
- group: start
  href: https://artifacts.apis.io/finmid/sandbox/finmid-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/finmid-sandbox.yml
- group: design
  href: https://artifacts.apis.io/finmid/errors/finmid-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/finmid-error-codes.yml
- group: design
  href: https://artifacts.apis.io/finmid/asyncapi/finmid-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/finmid-webhooks.yml
- group: design
  href: https://artifacts.apis.io/finmid/conventions/finmid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finmid-conventions.yml
- group: design
  href: https://artifacts.apis.io/finmid/components/finmid-components.yml
  title: ''
  type: Components
  url: components/finmid-components.yml
- group: design
  href: https://artifacts.apis.io/finmid/conformance/finmid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finmid-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finmid/mcp/finmid-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/finmid-mcp.yml
- group: design
  href: https://artifacts.apis.io/finmid/data-model/finmid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finmid-data-model.yml
- group: other
  href: https://artifacts.apis.io/finmid/privacy/finmid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finmid-privacy-policy.yml
created: '2026-07-17'
description: 'finmid is a Berlin-based embedded lending and B2B payments infrastructure provider that lets software platforms and marketplaces offer financing — cash advances, term loans, and business loans — to their customers across 30+ European markets without becoming a lender or handling the regulatory complexity themselves. finmid exposes two REST APIs: the B2B Payments API (buyer/seller onboarding, payment requests, payouts, and repayment) and the Capital API (pre-approved offer generation, an embeddable acceptance widget, business onboarding/KYB, fundings, and payments). Both APIs are JSON over HTTPS, authenticated with an environment-scoped X-API-Key header, with a separate sandbox environment, HMAC-signed webhooks for asynchronous events, and HTTP Message Signatures (RFC 9421, Ed25519) for platform-provided capital payout execution.'
image: https://finmid.com/icon-192x192.png
layout: provider
modified: '2026-07-19'
name: Finmid
nav: Providers
network: true
overview: 'Finmid publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Beta Endpoints API, Business API, Buyer API, and 17 more. Tagged areas include Company, Embedded Finance, Embedded Lending, B2B Payments, and Fintech.


  The Finmid catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Finmid''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, support, authentication, and 26 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Finmid API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: finmid-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.64
  coverage:
    artifact_dirs: 31
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 62.8
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 36.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/finmid/finmid-2026-07-25T214532.png
security:
- kind: authentication
  name: Finmid Authentication
  slug: finmid-authentication
  summary_line: apiKey/httpMessageSignatures · 2 schemes
- kind: domain-security
  name: Finmid Domain Security
  slug: finmid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: finmid
tags:
- Company
- Embedded Finance
- Embedded Lending
- B2B Payments
- Fintech
- Lending
- Capital
- Financing
- Payments
- Marketplace
website: https://www.finmid.com
---
