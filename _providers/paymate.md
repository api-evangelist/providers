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
  - rate-limits
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Legacy India API (PMXClients service). Twelve JSON-over-POST methods let a business add vendors and customers as contacts, book and approve vendor payments, raise collection requests, generate hosted '
  name: PayMate India Business Payments API
  slug: paymate-india-business-payments-api
- baseURL: https://api.paymate.my
  baseurl_source: declared
  description: Business (KYB) onboarding, maintenance, charges and collection account setup
  name: PayMate Businesses API
  phrasing_intents:
  - id: BusinessBoarding
    intent: On-board a new business to PayMate
    question: How do I onboard a new business to the PayMate platform?
  - id: ModifyBusiness
    intent: Update an on-boarded business's details
    question: Can I change a business's name or contact person after it's on-boarded?
  - id: SetTransactionCharges
    intent: Set transaction charges for payments and collections
    question: How do I set the credit card, debit card and net banking charges for a business?
  - id: DeleteBusiness
    intent: Permanently delete a business
    question: Can a business be deleted permanently, and what happens to its subscription?
  - id: SetCollectionAccount
    intent: Add a bank account for receiving funds
    question: Where does a business receive the money from its customers?
  - id: ManageBusiness
    intent: List or filter registered businesses
    question: Which businesses have been registered in a date range?
  - id: TermsCondition
    intent: Show and accept the terms of service
    question: Can I show the terms and conditions to a business partner before they board?
  - id: Buyersupplierkyc
    intent: Process buyer or supplier KYC
    question: How do I process KYC for a supplier or buyer?
  phrasing_ops: 9
  slug: paymate-businesses-api
- baseURL: https://api.paymate.my
  baseurl_source: declared
  description: Commercial credit card enrolment and management
  name: PayMate Cards API
  phrasing_intents:
  - id: AddCard
    intent: Add a credit card for tokenization
    question: How do I tokenize a business credit card for payments?
  - id: ManageCards
    intent: Get a registered card's details
    question: What details are stored for a card I already added?
  - id: DeleteCard
    intent: Delete a registered card
    question: How do I remove a card from a contact's account?
  phrasing_ops: 3
  slug: paymate-cards-api
- baseURL: https://api.paymate.my
  baseurl_source: declared
  description: Payment collection requests, status and reporting
  name: PayMate Collections API
  phrasing_intents:
  - id: CollectPayment
    intent: Collect a payment from a buyer
    question: How do I collect a payment from a buyer who owes my business?
  - id: CollectionStatus
    intent: Check the status of a collection request
    question: Has the buyer paid the collection request yet?
  - id: CollectionReport
    intent: Report on collection requests
    question: Which of my collection requests have been paid or are still awaiting payment?
  phrasing_ops: 3
  slug: paymate-collections-api
- baseURL: https://api.paymate.my
  baseurl_source: declared
  description: Buyer / supplier contact onboarding and maintenance
  name: PayMate Contacts API
  phrasing_intents:
  - id: ContactBoarding
    intent: Add a vendor or customer as a contact
    question: How do I add a vendor to my PayMate account?
  - id: ModifyContact
    intent: Update an existing contact
    question: How do I change a contact's bank account details?
  - id: DeleteContact
    intent: Delete a contact permanently
    question: How do I permanently remove a vendor from my account?
  - id: ManageContacts
    intent: List and filter contacts
    question: Which of my contacts were onboarded in a date range?
  phrasing_ops: 4
  slug: paymate-contacts-api
- baseURL: https://api.paymate.my
  baseurl_source: declared
  description: Vendor payment initiation, status and reporting
  name: PayMate Payments API
  phrasing_intents:
  - id: MakePayments
    intent: Pay a vendor on the PayMate platform
    question: How do I pay a vendor I registered on PayMate?
  - id: GetPaymentStatus
    intent: Check a payment request's status
    question: Has my payment request been paid, refunded or is it still awaiting settlement?
  - id: PaymentReport
    intent: Report on payment requests
    question: Which payment requests were made to a vendor?
  - id: PaymentType
    intent: List payment types available
    question: What payment types can I use for payments?
  - id: VendorPayments
    intent: Pay a vendor registered on DuNoMo
    question: How do I pay a vendor on the DuNoMo platform?
  phrasing_ops: 5
  slug: paymate-payments-api
- baseURL: https://api.paymate.my
  baseurl_source: declared
  description: Reference data
  name: PayMate Reference API
  phrasing_intents:
  - id: Countrylist
    intent: List countries for onboarding
    question: Which countries can I onboard a business in?
  phrasing_ops: 1
  slug: paymate-reference-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/paymate/capabilities/paymate-capability-edges.yml
  title: PayMate Business Capability Map
  type: CapabilityMap
  url: capabilities/paymate-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/paymate/security/paymate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paymate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paymate.in/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.paymate.my/GlobalPartnerAPI
- group: docs
  title: ''
  type: Documentation
  url: https://paymate.in/paymateapi/APIDoc.html
- group: docs
  title: ''
  type: APIReference
  url: https://api.paymate.my/GlobalPartnerAPI
- group: operate
  title: ''
  type: Support
  url: https://paymate.in/contactus.html
- group: company
  title: ''
  type: Blog
  url: https://paymate.in/blog.html
- group: commercial
  title: ''
  type: Pricing
  url: https://paymate.in/Pricing_terms.html
- group: start
  title: ''
  type: Login
  url: https://paymate.in/login.aspx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paymate.in/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paymate.in/privacy.html
- group: auth
  href: https://artifacts.apis.io/paymate/authentication/paymate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paymate-authentication.yml
- group: design
  href: https://artifacts.apis.io/paymate/conventions/paymate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paymate-conventions.yml
- group: design
  href: https://artifacts.apis.io/paymate/conventions/paymate-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/paymate-conventions.yml
- group: design
  href: https://artifacts.apis.io/paymate/errors/paymate-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/paymate-error-codes.yml
- group: commercial
  href: https://artifacts.apis.io/paymate/plans/paymate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paymate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paymate/rate-limits/paymate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paymate-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/paymate/conformance/paymate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paymate-conformance.yml
- group: auth
  href: https://artifacts.apis.io/paymate/conformance/paymate-conformance.yml
  title: ''
  type: Compliance
  url: conformance/paymate-conformance.yml
- group: design
  href: https://artifacts.apis.io/paymate/lifecycle/paymate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paymate-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/paymate/sandbox/paymate-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/paymate-sandbox.yml
- group: design
  href: https://artifacts.apis.io/paymate/data-model/paymate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paymate-data-model.yml
- group: agent
  href: https://artifacts.apis.io/paymate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/paymate/llms/paymate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paymate-llms.txt
- group: other
  href: https://artifacts.apis.io/paymate/overlays/paymate-global-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paymate-global-partner-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/paymate/terms/paymate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paymate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paymate/privacy/paymate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paymate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paymate/eligibility/paymate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paymate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/paymate/ai-preferences/paymate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/paymate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/paymate/data-license/paymate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paymate-data-license.yml
created: '2026-08-26'
description: 'PayMate India Limited is a Mumbai-headquartered B2B payments and supply-chain finance platform that digitizes, automates and streamlines business payables and receivables. Enterprises use PayMate to pay vendors, GST and utility bills on commercial credit cards, to raise and collect invoice payment requests, to run maker/checker approval workflows, and to access working-capital credit and invoice discounting. The platform runs in India as PayMate and across Singapore, Malaysia, the UAE, Oman, Sri Lanka, Saudi Arabia, Australia and South Africa — where the Australian and South African deployments carry the DuNoMo brand. Two distinct API surfaces are published: the legacy India PayMate API (PMXClients WCF/JSON service) and the current Global Partner API, a v1 REST surface for business (KYB) onboarding, contact onboarding, commercial-card management, vendor payments, collection requests and reporting.'
finops:
- has_sources: true
  method: derived
  name: PayMate Finops
  primary_unit: subscription
  service_category: ''
  slug: paymate-finops
  template: false
image: https://paymate.in/imgs/pngs/apple-touch-icon.png
layout: provider
modified: '2026-08-26'
name: PayMate
nav: Providers
network: true
overview: 'PayMate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Businesses API, Cards API, Collections API, and 4 more. Tagged areas include Payments, B2B Payments, Accounts Payable, Accounts Receivable, and Supply Chain Finance.


  The PayMate catalog on APIs.io includes 1 Spectral governance ruleset.


  PayMate''s developer surface includes documentation, API reference, support, engineering blog, pricing, authentication, sandbox, and 24 more developer resources.'
plans:
- name: PayMate Plans Pricing
  plan_count: 3
  slug: paymate-plans-pricing
- name: PayMate Price Estimates
  plan_count: 0
  slug: paymate-price-estimates
random_paper: 33
rate_limits:
- limit_count: 6
  name: PayMate Rate Limits
  slug: paymate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: PayMate API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: paymate-rules
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 19.5
      score: 34.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.28
  coverage:
    artifact_dirs: 35
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 60.7
    developer_ergonomics: 52.9
    discoverability: 66.1
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 59.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paymate/paymate-2026-09-02T150923.png
security:
- kind: authentication
  name: PayMate Authentication
  slug: paymate-authentication
  summary_line: apiKey · 0 schemes
- kind: domain-security
  name: PayMate Domain Security
  slug: paymate-domain-security
  summary_line: TLSv1.2 · DMARC
skill_count: 3
skills:
- name: paymate-collect-from-a-customer
  slug: paymate-collect-from-a-customer
  url: https://artifacts.apis.io/paymate/skills/paymate-collect-from-a-customer.md
- name: paymate-onboard-a-business
  slug: paymate-onboard-a-business
  url: https://artifacts.apis.io/paymate/skills/paymate-onboard-a-business.md
- name: paymate-pay-a-vendor
  slug: paymate-pay-a-vendor
  url: https://artifacts.apis.io/paymate/skills/paymate-pay-a-vendor.md
slug: paymate
tags:
- Payments
- B2B Payments
- Accounts Payable
- Accounts Receivable
- Supply Chain Finance
- Invoice Discounting
- Working Capital
- Commercial Cards
- Financial Services
- India
- Fintech
- Company
website: https://paymate.in/
---
