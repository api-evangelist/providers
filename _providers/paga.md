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
    error_semantics: documented
    event_surface_described: verified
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: Paga Agentic Access
  operation_count: 23
  slug: paga-agentic-access
  summary_line: 23 operations · 17 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: OAuth-based hosted checkout that lets third parties charge a customer's Paga wallet and read account/merchant details after the customer authorizes access. Documented separately from the hash-authenti
  name: Paga Connect
  slug: paga-connect-api
- baseURL: https://collect.paga.com
  baseurl_source: declared
  description: Disbursements, airtime/data, merchant payments, deposits, onboarding.
  name: Paga Business API
  phrasing_intents:
  - id: moneyTransfer
    intent: Send a business disbursement
    question: How do I send money from my Paga business account to a recipient?
  - id: airtimePurchase
    intent: Buy airtime or data for a phone number
    question: How do I top up a customer's phone with airtime?
  - id: merchantPayment
    intent: Pay a merchant or bill
    question: How do I pay a merchant's bill through Paga?
  - id: depositToBank
    intent: Deposit money into a bank account
    question: How do I deposit funds into a recipient's bank account?
  - id: validateDepositToBank
    intent: Check a bank account name before depositing
    question: How do I confirm a recipient's name before depositing money?
  - id: accountBalance
    intent: Check the business account balance
    question: What is the balance in my Paga business account?
  - id: transactionHistory
    intent: Get transaction history
    question: What transactions have gone through my business account this month?
  - id: registerCustomer
    intent: Register a customer wallet
    question: How do I create a Paga wallet for a new customer?
  phrasing_ops: 8
  slug: paga-business-api
- baseURL: https://collect.paga.com
  baseurl_source: declared
  description: NGN collections - payment requests and persistent payment accounts.
  name: Paga Collect API
  phrasing_intents:
  - id: requestPayment
    intent: Request a payment from a payer
    question: How do I ask a customer to pay me through Paga?
  - id: checkStatus
    intent: Check a payment request or mandate status
    question: Has a payment request I sent been paid yet?
  - id: refundPaymentV2
    intent: Refund or cancel a payment request
    question: How do I refund a payment request that was already paid?
  - id: retrieveHistory
    intent: Get collection activity for a reference
    question: What payments have been collected against a reference number?
  - id: registerPersistentPaymentAccount
    intent: Create a reusable NUBAN account for a customer
    question: How do I collect payments from a customer's bank account any time?
  - id: getPersistentPaymentAccount
    intent: Look up a persistent payment account
    question: What NUBAN account number was assigned to a customer?
  - id: updatePersistentPaymentAccount
    intent: Update a persistent payment account
    question: How do I change the name on a customer's persistent payment account?
  - id: deletePersistentPaymentAccount
    intent: Delete a persistent payment account
    question: How do I stop collecting payments from a customer's account?
  phrasing_ops: 8
  slug: paga-collect-api
- baseURL: https://collect.paga.com
  baseurl_source: declared
  description: Bank-account mandate tokenization and recurring debits.
  name: Paga Direct Debit API
  phrasing_intents:
  - id: chargeDebitMandate
    intent: Debit a customer's bank account via mandate
    question: How do I charge a customer's bank account through a direct debit mandate?
  - id: getChargeMandateStatus
    intent: Check a direct-debit charge's status
    question: Has a direct debit charge gone through yet?
  - id: disableMandate
    intent: Revoke a direct-debit mandate
    question: How do I revoke a customer's bank account mandate?
  phrasing_ops: 3
  slug: paga-direct-debit-api
- baseURL: https://collect.paga.com
  baseurl_source: declared
  description: Look-up operations - banks, mobile operators, status.
  name: Paga Reference API
  phrasing_intents:
  - id: getCollectBanks
    intent: List banks for Paga Collect
    question: Which bank IDs can I use when sending money through Paga Collect?
  - id: getBusinessBanks
    intent: List banks for the business API
    question: Which bank IDs does the Paga business API accept?
  - id: getMobileOperators
    intent: List supported mobile operators
    question: Which mobile network operators can I top up with Paga?
  - id: getOperationStatus
    intent: Check the status of a business operation
    question: Is my Paga business operation still running?
  phrasing_ops: 4
  slug: paga-reference-api
- baseURL: https://beta-collect.paga.com
  baseurl_source: declared
  description: Top up any of Nigeria’s 190 million+ phone numbers on MTN, Airtel, Glo and 9mobile with airtime or data. See the [Airtime and data guide](/docs/airtime-and-data-purchase).
  name: Paga Airtime and data API
  slug: paga-airtime-and-data-api
- baseURL: https://beta-collect.paga.com
  baseurl_source: declared
  description: Collect US dollars from customers abroad by ACH, US domestic wire or SWIFT, settled in naira. See the [Bank Transfer (ACH, Wire and Swift) guide](/docs/paga-dynamic-payment-identifier-usd-collection).
  name: Paga Bank Transfer (ACH, Wire and Swift) API
  slug: paga-bank-transfer-ach-wire-and-swift-api
- baseURL: https://beta-collect.paga.com
  baseurl_source: declared
  description: Give your customer a USSD code to pay from their bank, with no internet or card. See the [Bank USSD guide](/docs/bank-ussd-payment).
  name: Paga Bank USSD API
  slug: paga-bank-ussd-api
- baseURL: https://beta-collect.paga.com
  baseurl_source: declared
  description: Pay 100+ billers across every essential service in Nigeria, from electricity and TV to internet and exams. See the [Bill payment guide](/docs/bill-payment).
  name: Paga Bill payment API
  slug: paga-bill-payment-api
- baseURL: https://beta-collect.paga.com
  baseurl_source: declared
  description: Accept card, bank transfer, USSD and Paga Wallet payments on a page Paga hosts. See the [Checkout guide](/docs/checkout-js).
  name: Paga Checkout API
  slug: paga-checkout-api
- baseURL: https://beta-collect.paga.com
  baseurl_source: declared
  description: Get your customer’s permission once, then charge their bank account whenever a payment is due. See the [Direct Debit (Open Banking) guide](/docs/direct-debit-api).
  name: Paga Direct Debit (Open Banking) API
  slug: paga-direct-debit-open-banking-api
- baseURL: https://beta-collect.paga.com
  baseurl_source: declared
  description: Give your customer a one-time Paga account number for a single payment by bank transfer. See the [Dynamic virtual account guide](/docs/virtual-accounts).
  name: Paga Dynamic virtual account API
  slug: paga-dynamic-virtual-account-api
- baseURL: https://beta-collect.paga.com
  baseurl_source: declared
  description: Send money from your business balance to 570+ banks and financial institutions in Nigeria, or to a Paga wallet. See the [Money transfer guide](/docs/money-transfer-payout).
  name: Paga Money transfer API
  slug: paga-money-transfer-api
- baseURL: https://beta-collect.paga.com
  baseurl_source: declared
  description: Request payment from a Paga wallet holder, who approves it in the Paga app. See the [Paga Wallet guide](/docs/paga-wallet).
  name: Paga Paga Wallet API
  slug: paga-paga-wallet-api
- baseURL: https://beta-collect.paga.com
  baseurl_source: declared
  description: Refund a paid payment request in full or in parts, or cancel one that hasn’t been paid. See the [Refunds guide](/docs/refunds).
  name: Paga Refunds API
  slug: paga-refunds-api
- baseURL: https://beta-collect.paga.com
  baseurl_source: declared
  description: Give each customer a permanent Paga account number that holds funds or settles straight to you. See the [Subsidiary Accounts guide](/docs/subsidiary-accounts).
  name: Paga Subsidiary Accounts API
  slug: paga-subsidiary-accounts-api
- baseURL: https://beta-collect.paga.com
  baseurl_source: declared
  description: Check the balance and transaction history of your Paga business account, where every payment you collect arrives and every payout is paid from. Your transaction history can also be downloaded as CSV o
  name: Paga Your business account API
  slug: paga-your-business-account-api
artifact_total: 51
asyncapis:
- description: ''
  name: Paga Webhooks
  slug: paga-webhooks
collections:
- collection_type: postman
  name: Paga Developer Business API
  slug: postman-paga-business-api
- collection_type: postman
  name: Paga Developer Business Collect API
  slug: postman-paga-collect-api
- collection_type: postman
  name: Paga Developer Business Direct Debit API
  slug: postman-paga-direct-debit-api
- collection_type: postman
  name: Paga Developer Business Reference API
  slug: postman-paga-reference-api
- collection_type: open
  name: Paga Developer Business API
  slug: open-paga-business-api
- collection_type: open
  name: Paga Developer Business Collect API
  slug: open-paga-collect-api
- collection_type: open
  name: Paga Developer Business Direct Debit API
  slug: open-paga-direct-debit-api
- collection_type: open
  name: Paga Developer Business Reference API
  slug: open-paga-reference-api
common:
- group: design
  href: https://artifacts.apis.io/paga/rules/paga-rules.yml
  title: ''
  type: Spectral
  url: rules/paga-rules.yml
- group: design
  href: https://artifacts.apis.io/paga/json-ld/paga-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paga-context.jsonld
- group: design
  href: https://artifacts.apis.io/paga/vocabulary/paga-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paga-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/paga/security/paga-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/paga-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/paga/lifecycle/paga-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/paga-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/paga/errors/paga-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paga-problem-types.yml
- group: other
  href: https://artifacts.apis.io/paga/hosts/paga-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/paga-hosts.yml
- group: build
  href: https://artifacts.apis.io/paga/integrations/paga-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/paga-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/paga/vendors/paga-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/paga-vendors.yml
- group: other
  href: https://artifacts.apis.io/paga/capabilities/paga-capability-edges.yml
  title: Paga Business Capability Map
  type: X-CapabilityMap
  url: capabilities/paga-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/paga/overview
- group: agent
  href: https://artifacts.apis.io/paga/agentic-access/paga-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paga-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paga/security/paga-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/paga-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/paga/security/paga-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/paga-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/paga/security/paga-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paga-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/paga/authentication/paga-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paga-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Paga-Developer-Community
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paga-group-limited/
- group: company
  title: ''
  type: Website
  url: https://www.paga.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer-docs.paga.com/
- group: commercial
  href: https://artifacts.apis.io/paga/plans/paga-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paga-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/paga/finops/paga-finops.yml
  title: ''
  type: FinOps
  url: finops/paga-finops.yml
- group: build
  href: https://artifacts.apis.io/paga/packages/paga-packages.yml
  title: ''
  type: Packages
  url: packages/paga-packages.yml
- group: build
  href: https://artifacts.apis.io/paga/packages/paga-packages.yml
  title: ''
  type: SDKs
  url: packages/paga-packages.yml
- group: agent
  href: https://artifacts.apis.io/paga/mcp/paga-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/paga-mcp.yml
- group: agent
  href: https://artifacts.apis.io/paga/llms/paga-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paga-llms.txt
- group: other
  href: https://artifacts.apis.io/paga/overlays/paga-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paga-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/paga/conformance/paga-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paga-conformance.yml
- group: auth
  href: https://artifacts.apis.io/paga/security/paga-trust-center.yml
  title: ''
  type: Compliance
  url: security/paga-trust-center.yml
- group: design
  href: https://artifacts.apis.io/paga/errors/paga-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/paga-error-codes.yml
- group: design
  href: https://artifacts.apis.io/paga/lifecycle/paga-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paga-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paga.com
- group: start
  href: https://artifacts.apis.io/paga/sandbox/paga-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/paga-sandbox.yml
- group: design
  href: https://artifacts.apis.io/paga/conventions/paga-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paga-conventions.yml
- group: design
  href: https://artifacts.apis.io/paga/conventions/paga-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/paga-conventions.yml
- group: design
  href: https://artifacts.apis.io/paga/components/paga-components.yml
  title: ''
  type: Components
  url: components/paga-components.yml
- group: design
  href: https://artifacts.apis.io/paga/data-model/paga-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paga-data-model.yml
- group: design
  href: https://artifacts.apis.io/paga/asyncapi/paga-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paga-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/paga/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer-docs.paga.com/
- group: start
  title: ''
  type: Quickstart
  url: https://developer-docs.paga.com/docs/get-started
- group: operate
  title: ''
  type: Support
  url: https://support.paga.com/
- group: company
  title: ''
  type: Blog
  url: https://paga.blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paga.com/terms
- group: build
  title: Paga Engine Postman collection (published by Paga)
  type: Postman
  url: https://documenter.getpostman.com/view/27804242/2sBYHYuJJb
- group: start
  title: ''
  type: SignUp
  url: https://business.paga.com/partner/register
- group: company
  title: ''
  type: Twitter
  url: https://x.com/paga
- group: commercial
  href: https://artifacts.apis.io/paga/terms/paga-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paga-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paga/eligibility/paga-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paga-eligibility.yml
created: '2026-07-17'
description: Paga (Pagatech Financial Services Limited) is a Nigerian mobile-money and payments company founded in 2009 and licensed by the Central Bank of Nigeria. Its developer platform exposes REST APIs - the Business API, Collect API, and Direct Debit API - for disbursements, airtime/data and bill payments, bank deposits, and NGN collections via payment requests and persistent (NUBAN) account numbers. Authentication combines a principal/credential key pair with a per-request SHA-512 hash header.
finops:
- has_sources: true
  method: generated
  name: Paga Finops
  primary_unit: ''
  service_category: Payments and Financial Services
  slug: paga-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paga.png
json_schemas:
- name: business_DataBundlesResponse
  property_count: 3
  slug: paga-business-data-bundles-response
- name: business_MerchantPaymentResponse
  property_count: 12
  slug: paga-business-merchant-payment-response
- name: business_RecentTransactionHistoryResponse
  property_count: 6
  slug: paga-business-recent-transaction-history-response
- name: business_TransactionStatusResponse
  property_count: 18
  slug: paga-business-transaction-status-response
- name: collect_PaymentRequestResponse
  property_count: 9
  slug: paga-collect-payment-request-response
- name: collect_StatusResponse
  property_count: 4
  slug: paga-collect-status-response
- name: GenericResponse
  property_count: 4
  slug: paga-generic-response
- name: PaymentRequestRequest
  property_count: 11
  slug: paga-payment-request-request
- name: PersistentPaymentAccountRequest
  property_count: 8
  slug: paga-persistent-payment-account-request
jsonld:
- class_count: 32
  name: Paga Context
  property_count: 74
  slug: paga-context
layout: provider
modified: '2026-12-24'
name: Paga
nav: Providers
network: true
overview: 'Paga publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Business API, Collect API, Direct Debit API, and 14 more. Tagged areas include Payments, Mobile Money, Fintech, Collection, and Nigeria.


  The Paga catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Paga''s developer surface includes authentication, documentation, sandbox, quickstart, support, engineering blog, signup flow, and 42 more developer resources.'
plans:
- name: Paga Plans Pricing
  plan_count: 1
  slug: paga-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Paga Rate Limits
  slug: paga-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Paga API Rules
  rule_count: 67
  severity_counts:
    error: 48
    hint: 0
    info: 11
    warn: 8
  slug: paga-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 19.5
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.16
  coverage:
    artifact_dirs: 43
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.9
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 76.2
    discoverability: 78.6
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paga/paga-2026-08-07T191255.png
security:
- kind: authentication
  name: Paga Authentication
  slug: paga-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Paga Domain Security
  slug: paga-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Paga Vulnerability Disclosure
  slug: paga-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Paga Trust Center
  slug: paga-trust-center
  summary_line: PCI DSS, CBN licensed (Mobile Money Operator), NDPR (Nigeria Data Protection Regulation)
skill_count: 6
skills:
- name: paga-bill-and-airtime
  slug: paga-bill-and-airtime
  url: https://artifacts.apis.io/paga/skills/paga-bill-and-airtime.md
- name: paga-collect-payment
  slug: paga-collect-payment
  url: https://artifacts.apis.io/paga/skills/paga-collect-payment.md
- name: paga-direct-debit
  slug: paga-direct-debit
  url: https://artifacts.apis.io/paga/skills/paga-direct-debit.md
- name: paga-disburse-funds
  slug: paga-disburse-funds
  url: https://artifacts.apis.io/paga/skills/paga-disburse-funds.md
- name: Issue a persistent payment account
  slug: paga-persistent-account
  url: https://artifacts.apis.io/paga/skills/paga-persistent-account.md
- name: paga-subsidiary-accounts
  slug: paga-subsidiary-accounts
  url: https://artifacts.apis.io/paga/skills/paga-subsidiary-accounts.md
slug: paga
tags:
- Payments
- Mobile Money
- Fintech
- Collection
- Nigeria
website: https://www.paga.com/
---
