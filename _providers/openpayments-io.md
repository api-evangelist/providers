---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Open Payments Agentic Access
  operation_count: 57
  slug: openpayments-io-agentic-access
  summary_line: 57 operations · 25 acting
api_count: 1
apis:
- baseURL: https://api.openbankingplatform.com
  baseurl_source: declared
  description: 'The Account Information Service (AIS) offers the following services: * Transaction reports for a given account or card account including balances if applicable * Balances of a given account or card ac'
  name: Open Payments Account Information Service (AIS) API
  phrasing_intents:
  - id: getAccountList
    intent: List the PSU's payment accounts
    question: Which payment accounts can my app see under a given consent?
  - id: readAccountDetails
    intent: Get details of one payment account
    question: What are the details of a single payment account?
  - id: getBalances
    intent: Get balance data for a payment account
    question: What is the current balance of a payment account?
  - id: getTransactionList
    intent: List transactions for a payment account
    question: What transactions have been made on a payment account?
  - id: getTransactionDetails
    intent: Get one transaction on a payment account
    question: What are the details of a single transaction on a payment account?
  - id: getCardAccountList
    intent: List the PSU's card accounts
    question: Which card accounts can my app see under a given consent?
  - id: readCardAccountDetails
    intent: Get details of one card account
    question: What are the details of a single card account?
  - id: getCardBalances
    intent: Get balance data for a card account
    question: What is the current balance of a card account?
  phrasing_ops: 9
  slug: openpayments-io-account-information-service-ais-api
- baseURL: https://api.openbankingplatform.com
  baseurl_source: declared
  description: 'The ASPSP (Account Servicing Payment Service Providers) Information Service allows looking up information about banks and other account providers. The service offers the following services: * List All'
  name: Open Payments ASPSP Information Service API
  phrasing_intents:
  - id: getASPSPList
    intent: List supported ASPSPs
    question: Which banks are supported for open banking payments?
  - id: getASPSPDetails
    intent: Get details of one ASPSP
    question: What details are available for a single bank?
  - id: getCountriesList
    intent: List supported countries
    question: Which countries does the open banking platform support?
  - id: getObpStatus
    intent: Check the open banking platform status
    question: Is the open banking platform up and which banks does it cover?
  phrasing_ops: 4
  slug: openpayments-io-aspsp-information-service-api
- baseURL: https://api.openbankingplatform.com
  baseurl_source: declared
  description: Bankgiro Lookup APIs provide enhanced data and pre-payment validation on top of our core APIs. These services enable you to build more reliable, user-friendly payment experiences by accessing and veri
  name: Open Payments Bankgiro Lookup API
  phrasing_intents:
  - id: GetCreditorName
    intent: Look up a recipient's name from their giro number
    question: How do I find the name of the recipient when I only have their Bankgiro number?
  - id: GetGiroNumbers
    intent: List a company's Bankgiro numbers
    question: Which Bankgiro numbers are registered to a company?
  phrasing_ops: 2
  slug: openpayments-io-bankgiro-lookup-api
- baseURL: https://api.openbankingplatform.com
  baseurl_source: declared
  description: 'The Consent Service offers the following services: * Create and authorize consents between the PSU and the TPP for use in the AIS services * Get status of consent and retrieve previously authorized co'
  name: Open Payments Consent Service API
  phrasing_intents:
  - id: createConsent
    intent: Request access to a customer's accounts
    question: How does a TPP get a customer's consent to read their bank accounts?
  - id: getConsentInformation
    intent: Get an account information consent
    question: What accounts and data does a given consent cover?
  - id: deleteConsent
    intent: Revoke an account information consent
    question: Can a TPP cancel a customer's consent to read their accounts?
  - id: getConsentStatus
    intent: Check an account information consent's status
    question: Is a customer's consent still valid?
  - id: startConsentAuthorisation
    intent: Start authorising an account consent
    question: How does a TPP kick off the SCA authorisation for a consent?
  - id: getConsentAuthorisation
    intent: List authorisations for an account consent
    question: Which authorisation sub-resources exist for a consent?
  - id: getConsentScaStatus
    intent: Check an account consent authorisation's SCA status
    question: Has the customer completed strong customer authentication for a consent?
  - id: updateConsentsPsuData
    intent: Complete an account consent authorisation
    question: How does the customer finish SCA for a consent?
  phrasing_ops: 8
  slug: openpayments-io-consent-service-api
- baseURL: https://api.openbankingplatform.com
  baseurl_source: declared
  description: FX Connect enables you to execute cross-border payments without integrating the Payment Initiation Service (PIS), operating seamlessly on top of your own existing bank integrations. With FX Connect, y
  name: Open Payments FX Connect API
  phrasing_intents:
  - id: createFxQuote
    intent: Get a cross-border FX quote
    question: How much will a cross-border payment cost in the target currency?
  - id: getFxQuote
    intent: Get a cross-border FX quote
    question: What is the exchange rate on an FX quote I already requested?
  - id: confirmCrossBorderPaymentIntent
    intent: Confirm a cross-border payment with an FX quote
    question: How do I confirm a cross-border payment using an FX quote?
  phrasing_ops: 3
  slug: openpayments-io-fx-connect-api
- baseURL: https://api.openbankingplatform.com
  baseurl_source: declared
  description: ISO Payments offers a direct and intuitive interface to the banks ISO 20022 products. By leveraging ISO 20022, you can automate and streamline a wide range of payment processes, including both domesti
  name: Open Payments ISO Payments API
  phrasing_intents:
  - id: CreatePayment
    intent: Initiate a domestic ISO payment
    question: How do I send a SEPA payment from my ASPSP?
  - id: CreatePayment(Cross-Border)
    intent: Initiate a cross-border ISO payment
    question: How do I send a cross-border payment with a foreign currency quote?
  - id: GetPayment
    intent: Check an ISO payment's status
    question: Has my ISO payment been executed yet?
  - id: ConfirmPayment
    intent: Confirm pending ISO payments for execution
    question: How do I send pending ISO payments to the clearing system?
  phrasing_ops: 4
  slug: openpayments-io-iso-payments-api
- baseURL: https://api.openbankingplatform.com
  baseurl_source: declared
  description: 'KYC Service offers the following services: * Initiation of a KYC process to access our KYC webform * KYC status of a corporation'
  name: Open Payments KYC Service API
  phrasing_intents:
  - id: new
    intent: Start a KYC process for a corporate client
    question: How do I start a KYC process for a company that wants to pay?
  - id: status
    intent: Check a corporate client's KYC status
    question: Has the company's KYC been approved?
  phrasing_ops: 2
  slug: openpayments-io-kyc-service-api
- baseURL: https://api.openbankingplatform.com
  baseurl_source: declared
  description: 'Payment Initiation Service (PIS) offers the following services: * Create and authorize payments * Status information of payments and authorizations * Create and authorize baskets to efficiently sign m'
  name: Open Payments Payment Initiation Service (PIS) API
  phrasing_intents:
  - id: initiatePayment
    intent: Initiate a payment to a creditor
    question: How do I send a SEPA credit transfer from my TPP?
  - id: getPaymentInformation
    intent: Get a payment's details
    question: What is the status of a payment I initiated?
  - id: cancelPayment
    intent: Cancel a payment
    question: How do I cancel a payment before it clears?
  - id: getPaymentInitiationStatus
    intent: Check a payment's status
    question: Has my payment been executed yet?
  - id: startPaymentAuthorisation
    intent: Start authorising a payment
    question: How do I begin the SCA authorisation for a payment?
  - id: getPaymentInitiationAuthorisation
    intent: List authorisations for a payment
    question: Which authorisation sub-resources exist for a payment?
  - id: getPaymentInitiationScaStatus
    intent: Check a payment's authorisation status
    question: Has the SCA for a payment been completed?
  - id: updatePaymentPsuData
    intent: Complete a payment authorisation
    question: How do I finish authorising a payment with a chosen SCA method?
  phrasing_ops: 21
  slug: openpayments-io-payment-initiation-service-pis-api
- baseURL: https://api.openbankingplatform.com
  baseurl_source: declared
  description: The Payout Service brings efficiency and security to a wide range of payment processes, including supplier invoices, payroll, refunds, and other forms of disbursement. The solution automates the entir
  name: Open Payments Payout Service API
  phrasing_intents:
  - id: CreatePayout
    intent: Submit a payout to a Swedish giro account
    question: How do I pay a Swedish supplier by Bankgirot giro account?
  - id: GetPayout
    intent: Check a payout's status
    question: Has my payout been processed yet?
  - id: ConfirmPayout
    intent: Finalize pending payouts
    question: How do I send pending payouts to Bankgirot?
  phrasing_ops: 3
  slug: openpayments-io-payout-service-api
- baseURL: https://api.openbankingplatform.com
  baseurl_source: declared
  description: The SEPA Direct Debit API allows you to initiate EUR-denominated collections directly from your customer's bank account in the Netherlands by submitting debit instructions in JSON format, from which a
  name: Open Payments SEPA Direct Debit API
  phrasing_intents:
  - id: CreateSEPADirectDebitPayment
    intent: Initiate a SEPA direct debit
    question: How do I collect a recurring SEPA direct debit from a customer?
  - id: GetPayment
    intent: Check a SEPA direct debit payment
    question: Has my SEPA direct debit been collected yet?
  - id: ConfirmPayment
    intent: Confirm pending SEPA direct debit payments
    question: How do I send a pending SEPA direct debit to the clearing system?
  phrasing_ops: 3
  slug: openpayments-io-sepa-direct-debit-api
- baseURL: https://api.openbankingplatform.com
  baseurl_source: declared
  description: The Verification of Payee (VoP) API allows you to instantly verify that a creditor's name matches the provided account details (IBAN) and display the result to your PSU, e.g. when they create a new su
  name: Open Payments Verification of Payee (VoP) API
  phrasing_intents:
  - id: SubmitVerificationOfPayee
    intent: Verify a payee's name and IBAN
    question: Can I check that a creditor's name matches their IBAN?
  - id: SubmitBulkVerificationOfPayee
    intent: Verify many payees at once
    question: Can I check several payee names and IBANs in one request?
  phrasing_ops: 2
  slug: openpayments-io-verification-of-payee-vop-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/openpayments-io/capabilities/openpayments-io-capability-edges.yml
  title: Open Payments Business Capability Map
  type: CapabilityMap
  url: capabilities/openpayments-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/openpayments-io/plans/openpayments-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openpayments-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/openpayments-io/agentic-access/openpayments-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openpayments-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/openpayments-io/rules/openpayments-io-rules.yml
  title: ''
  type: Spectral
  url: rules/openpayments-io-rules.yml
- group: design
  href: https://artifacts.apis.io/openpayments-io/json-ld/openpayments-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openpayments-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/openpayments-io/vocabulary/openpayments-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openpayments-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openpayments-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openpayments-io/data-model/openpayments-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openpayments-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/openpayments-io/changelog/openpayments-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openpayments-io-changelog.yml
- group: start
  href: https://artifacts.apis.io/openpayments-io/sandbox/openpayments-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/openpayments-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/openpayments-io/authentication/openpayments-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openpayments-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/openpayments-io/errors/openpayments-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openpayments-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openpayments-io/conformance/openpayments-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openpayments-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openpayments-io/llms/openpayments-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openpayments-io-llms.txt
- group: other
  href: https://artifacts.apis.io/openpayments-io/hosts/openpayments-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openpayments-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/openpayments-io/vendors/openpayments-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openpayments-io-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openpayments.io/privacypolicy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.openpayments.io/docs/getstarted
- group: auth
  href: https://artifacts.apis.io/openpayments-io/scopes/openpayments-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/openpayments-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/openpayments-io/security/openpayments-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openpayments-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openpayments.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.openpayments.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openpayments.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openpayments.io/pricing
- group: company
  title: ''
  type: About
  url: https://www.openpayments.io/company
- group: company
  title: ''
  type: Blog
  url: https://www.openpayments.io/news-press
- group: other
  title: ''
  type: Cases
  url: https://www.openpayments.io/cases
- group: other
  title: ''
  type: Whitepaper
  url: https://www.openpayments.io/whitepaper
created: '2026-10-15'
description: Open Payments provides a unified API platform that connects businesses to multiple banks, enabling payments, account data access, cross‑border transactions, and financial data aggregation. Their solution simplifies integration, reduces friction, and offers real‑time cash‑flow visibility, compliance with PSD2 and GDPR, and customizable branding for enterprises seeking to build modern financial services.
finops:
- has_sources: true
  method: derived
  name: Open Payments Finops
  primary_unit: ''
  service_category: ''
  slug: openpayments-io-finops
  template: true
image: https://cdn.prod.website-files.com/62334f93c837ab072ce54cd5/62544bad42bb186a71cba7e0_OGI%201.jpg
json_schemas:
- name: ConfirmIsoPaymentResponse
  property_count: 3
  slug: openpayments-io-confirm-iso-payment-response
- name: ConfirmPayoutResponse
  property_count: 3
  slug: openpayments-io-confirm-payout-response
- name: CreatePayoutRequest
  property_count: 12
  slug: openpayments-io-create-payout-request
- name: CreatePayoutResponse
  property_count: 10
  slug: openpayments-io-create-payout-response
- name: GetCreditorNameResponse
  property_count: 2
  slug: openpayments-io-get-creditor-name-response
- name: GetGiroNumbersResponse
  property_count: 2
  slug: openpayments-io-get-giro-numbers-response
- name: GetPayoutResponse
  property_count: 14
  slug: openpayments-io-get-payout-response
- name: SEPA Direct Debit Payment
  property_count: 26
  slug: openpayments-io-payment-initiation-sepa-direct-debit-json
- name: selectPsuAuthenticationMethod
  property_count: 1
  slug: openpayments-io-select-psu-authentication-method
- name: StartNewKycInstanceResponse
  property_count: 1
  slug: openpayments-io-start-new-kyc-instance-response
jsonld:
- class_count: 120
  name: Openpayments Io Context
  property_count: 248
  slug: openpayments-io-context
layout: provider
modified: '2026-10-15'
name: Open Payments
nav: Providers
network: true
overview: 'Open Payments publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account Information Service (AIS) API, ASPSP Information Service API, Bankgiro Lookup API, and 8 more. Tagged areas include Company, Payments, Banking, and Fintech.


  The Open Payments catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Open Payments'' developer surface includes changelog, sandbox, authentication, getting-started guide, documentation, pricing, engineering blog, and 21 more developer resources.'
plans:
- name: Open Payments Plans Pricing
  plan_count: 1
  slug: openpayments-io-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Open Payments API Rules
  rule_count: 17
  severity_counts:
    error: 11
    hint: 0
    info: 3
    warn: 3
  slug: openpayments-io-rules
scopes:
- name: Open Payments Scopes
  scope_count: 13
  slug: openpayments-io-scopes
  summary_line: 13 scopes · clientCredentials
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 20.4
      score: 22.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.99
  coverage:
    artifact_dirs: 33
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 39.0
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 42.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openpayments-io/openpayments-io-2026-11-03T140649.png
security:
- kind: authentication
  name: Open Payments Authentication
  slug: openpayments-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Open Payments Domain Security
  slug: openpayments-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: openpayments-io-initiate-and-authorise-payment
  slug: openpayments-io-initiate-and-authorise-payment
  url: https://artifacts.apis.io/openpayments-io/skills/openpayments-io-initiate-and-authorise-payment.md
- name: openpayments-io-kyc-create-and-check
  slug: openpayments-io-kyc-create-and-check
  url: https://artifacts.apis.io/openpayments-io/skills/openpayments-io-kyc-create-and-check.md
- name: openpayments-io-payout-service-create-confirm-get
  slug: openpayments-io-payout-service-create-confirm-get
  url: https://artifacts.apis.io/openpayments-io/skills/openpayments-io-payout-service-create-confirm-get.md
slug: openpayments-io
tags:
- Company
- Payments
- Banking
- Fintech
website: https://openpayments.io/
---
