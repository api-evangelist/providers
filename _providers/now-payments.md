---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: NOWPayments Agentic Access
  operation_count: 12
  slug: now-payments-agentic-access
  summary_line: 12 operations · 4 acting
api_count: 1
apis:
- description: 'Bulk cryptocurrency payout API enabling merchants to initiate thousands of transactions to different addresses in a single API call. Designed for payroll, affiliate rewards, and mass distribution. No '
  name: NOWPayments Mass Payouts API
  slug: nowpayments-mass-payouts-api
- description: Subscription-based recurring crypto billing API that automates payment flows for SaaS and membership platforms, allowing merchants to charge customers on scheduled intervals in cryptocurrency.
  name: NOWPayments Recurring Payments API
  slug: nowpayments-recurring-payments-api
- description: Fund custody management API enabling limitless off-chain operations, sub-account creation, and controlled fund management for B2B flows and platform operators managing multiple merchant wallets.
  name: NOWPayments Custody API
  slug: nowpayments-custody-api
- baseURL: https://api.nowpayments.io/v1
  baseurl_source: declared
  description: JWT authentication for mass payouts
  name: NOWPayments Authentication API
  slug: now-payments-authentication-api
- baseURL: https://api.nowpayments.io/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Supported cryptocurrency listings
  name: NOWPayments Currencies API
  slug: now-payments-currencies-api
- baseURL: https://api.nowpayments.io/v1
  baseurl_source: declared
  description: Price estimation and minimum amounts
  name: NOWPayments Estimates API
  slug: now-payments-estimates-api
- baseURL: https://api.nowpayments.io/v1
  baseurl_source: declared
  description: Invoice creation for crypto payments
  name: NOWPayments Invoices API
  slug: now-payments-invoices-api
- baseURL: https://api.nowpayments.io/v1
  baseurl_source: declared
  description: Payment creation and management
  name: NOWPayments Payments API
  slug: now-payments-payments-api
- baseURL: https://api.nowpayments.io/v1
  baseurl_source: declared
  description: Mass payouts and balance management
  name: NOWPayments Payouts API
  slug: now-payments-payouts-api
- baseURL: https://api.nowpayments.io/v1
  baseurl_source: declared
  conformant_ops: 1
  description: API health and availability
  name: NOWPayments Status API
  slug: now-payments-status-api
artifact_total: 50
collections:
- collection_type: open
  name: NOWPayments Authentication API
  slug: open-now-payments-authentication-api
- collection_type: open
  name: NOWPayments Authentication Currencies API
  slug: open-now-payments-currencies-api
- collection_type: open
  name: NOWPayments Authentication Estimates API
  slug: open-now-payments-estimates-api
- collection_type: open
  name: NOWPayments Authentication Invoices API
  slug: open-now-payments-invoices-api
- collection_type: open
  name: NOWPayments Authentication Payments API
  slug: open-now-payments-payments-api
- collection_type: open
  name: NOWPayments Authentication Payouts API
  slug: open-now-payments-payouts-api
- collection_type: open
  name: NOWPayments Authentication Status API
  slug: open-now-payments-status-api
common:
- group: start
  title: ''
  type: SignUp
  url: https://account.nowpayments.io/create-account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sandbox.nowpayments.io/doc/tos.pdf?v=1.1
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sandbox.nowpayments.io/doc/privacy-policy.pdf
- group: commercial
  href: https://artifacts.apis.io/now-payments/plans/now-payments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/now-payments-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/now-payments/rules/now-payments-rules.yml
  title: ''
  type: Spectral
  url: rules/now-payments-rules.yml
- group: design
  href: https://artifacts.apis.io/now-payments/rules/now-payments-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/now-payments-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/now-payments/json-ld/now-payments-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/now-payments-context.jsonld
- group: design
  href: https://artifacts.apis.io/now-payments/vocabulary/now-payments-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/now-payments-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/now-payments/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/now-payments/data-model/now-payments-data-model.yml
  title: ''
  type: DataModel
  url: data-model/now-payments-data-model.yml
- group: design
  href: https://artifacts.apis.io/now-payments/errors/now-payments-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/now-payments-problem-types.yml
- group: design
  href: https://artifacts.apis.io/now-payments/conformance/now-payments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/now-payments-conformance.yml
- group: other
  href: https://artifacts.apis.io/now-payments/overlays/now-payments-currencies-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/now-payments-currencies-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/now-payments/llms/now-payments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/now-payments-llms.txt
- group: other
  href: https://artifacts.apis.io/now-payments/hosts/now-payments-hosts.yml
  title: ''
  type: Hosts
  url: hosts/now-payments-hosts.yml
- group: build
  href: https://artifacts.apis.io/now-payments/integrations/now-payments-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/now-payments-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/now-payments/vendors/now-payments-vendors.yml
  title: ''
  type: Vendors
  url: vendors/now-payments-vendors.yml
- group: build
  href: https://artifacts.apis.io/now-payments/packages/now-payments-packages.yml
  title: ''
  type: SDKs
  url: packages/now-payments-packages.yml
- group: build
  href: https://artifacts.apis.io/now-payments/packages/now-payments-packages.yml
  title: ''
  type: Packages
  url: packages/now-payments-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://nowpayments.io/help
- group: auth
  title: ''
  type: Security
  url: https://nowpayments.io/help/security
- group: other
  href: https://artifacts.apis.io/now-payments/capabilities/now-payments-capability-edges.yml
  title: NOWPayments Business Capability Map
  type: CapabilityMap
  url: capabilities/now-payments-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/now-payments/agentic-access/now-payments-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/now-payments-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/now-payments/security/now-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/now-payments-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/now-payments/authentication/now-payments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/now-payments-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://nowpayments.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nowpayments.io/help/api
- group: company
  title: ''
  type: Blog
  url: https://nowpayments.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://nowpayments.io/pricing
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.nowpayments.io
- group: build
  title: ''
  type: PostmanCollection
  url: https://documenter.getpostman.com/view/7907941/S1a32n38
- group: other
  title: ''
  type: Email
  url: mailto:support@nowpayments.io
coverage:
  checked: '2026-12-11'
  detail: The developer portal page https://nowpayments.io/help/api provides HTML documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://nowpayments.io/help/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: NOWPayments is a crypto payment gateway that enables businesses to accept 300+ cryptocurrencies, create payment invoices, process recurring subscriptions, and manage merchant mass payouts. Founded in 2019, the platform processes over 30 million transactions monthly with 99.99% uptime and supports automatic coin conversion and fiat settlements.
examples:
- key_count: 4
  name: Create Invoice
  slug: create-invoice
- key_count: 4
  name: Create Payment
  slug: create-payment
- key_count: 4
  name: Mass Payout
  slug: mass-payout
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/now-payments.png
json_schemas:
- name: Invoice
  property_count: 12
  slug: invoice
- name: AuthRequest
  property_count: 2
  slug: now-payments-auth-request
- name: AuthResponse
  property_count: 1
  slug: now-payments-auth-response
- name: BalanceResponse
  property_count: 0
  slug: now-payments-balance-response
- name: CreateInvoiceRequest
  property_count: 8
  slug: now-payments-create-invoice-request
- name: CreatePaymentRequest
  property_count: 12
  slug: now-payments-create-payment-request
- name: CreatePayoutRequest
  property_count: 1
  slug: now-payments-create-payout-request
- name: CurrenciesResponse
  property_count: 1
  slug: now-payments-currencies-response
- name: EstimateResponse
  property_count: 4
  slug: now-payments-estimate-response
- name: InvoiceResponse
  property_count: 12
  slug: now-payments-invoice-response
- name: MinAmountResponse
  property_count: 3
  slug: now-payments-min-amount-response
- name: PaymentListResponse
  property_count: 5
  slug: now-payments-payment-list-response
- name: PaymentResponse
  property_count: 13
  slug: now-payments-payment-response
- name: PaymentStatusResponse
  property_count: 16
  slug: now-payments-payment-status-response
- name: PayoutResponse
  property_count: 2
  slug: now-payments-payout-response
- name: PayoutStatusResponse
  property_count: 4
  slug: now-payments-payout-status-response
- name: StatusResponse
  property_count: 1
  slug: now-payments-status-response
- name: Payment
  property_count: 16
  slug: payment
- name: Payout
  property_count: 4
  slug: payout
jsonld:
- class_count: 18
  name: Now Payments Context
  property_count: 43
  slug: now-payments-context
layout: provider
modified: '2026-06-13'
name: NOWPayments
nav: Providers
network: true
overview: 'NOWPayments publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Mass Payouts API, Authentication API, Currencies API, and 7 more. Tagged areas include Crypto Payments, Cryptocurrency, Payment Gateway, Invoicing, and Subscription.


  The NOWPayments catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  NOWPayments'' developer surface includes signup flow, support, authentication, engineering blog, pricing, sandbox, and 26 more developer resources.'
plans:
- name: NOWPayments Plans Pricing
  plan_count: 2
  slug: now-payments-plans-pricing
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 26
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: NOWPayments — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: now-payments-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: NOWPayments API Rules
  rule_count: 69
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 4
  slug: now-payments-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.47
      facet: regulatory
      mean: 19.5
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.81
  coverage:
    artifact_dirs: 33
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/now-payments/now-payments-2026-06-20T190442.png
security:
- kind: authentication
  name: NOWPayments Authentication
  slug: now-payments-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: NOWPayments Domain Security
  slug: now-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: create-payment
  slug: now-payments-create-payment
  url: https://artifacts.apis.io/now-payments/skills/now-payments-create-payment.md
slug: now-payments
tags:
- Crypto Payments
- Cryptocurrency
- Payment Gateway
- Invoicing
- Subscription
- Mass Payouts
- Bitcoin
- Ethereum
website: https://nowpayments.io
---
