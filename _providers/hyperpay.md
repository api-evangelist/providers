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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: HyperPay Agentic Access
  operation_count: 9
  slug: hyperpay-agentic-access
  summary_line: 9 operations · 6 acting
api_count: 1
apis:
- description: HyperSplit distributes a single collected payment across multiple sub-merchants or beneficiaries for marketplace and platform payout scenarios. Onboarding and API access are arranged with a HyperPay a
  name: HyperPay HyperSplit
  slug: hyperpay-hypersplit
- description: HyperBill issues invoices and shareable payment links that collect payment through the HyperPay platform without a custom checkout integration.
  name: HyperPay HyperBill
  slug: hyperpay-hyperbill
- baseURL: https://eu-prod.oppwa.com/v1
  baseurl_source: declared
  description: Hosted widget checkout preparation and result.
  name: HyperPay COPYandPAY API
  phrasing_intents:
  - id: createCheckout
    intent: Prepare a checkout for the shopper
    question: How do I start a payment session so the shopper can pay with a card or mada?
  - id: getCheckoutStatus
    intent: Get the payment result of a checkout
    question: Did the shopper's payment go through after they submitted the checkout?
  phrasing_ops: 2
  slug: hyperpay-copyandpay-api
- baseURL: https://eu-prod.oppwa.com/v1
  baseurl_source: declared
  description: Server-to-Server payments and back-office operations.
  name: HyperPay Payments API
  phrasing_intents:
  - id: createPayment
    intent: Pay with a card or digital wallet server-to-server
    question: How do I charge a customer's card server-to-server?
  - id: managePayment
    intent: Capture, refund or void a payment
    question: How do I capture a pre-authorized payment?
  phrasing_ops: 2
  slug: hyperpay-payments-api
- baseURL: https://eu-prod.oppwa.com/v1
  baseurl_source: declared
  description: Query the status of a prior payment.
  name: HyperPay Query API
  phrasing_intents:
  - id: queryPayment
    intent: Check a payment's status
    question: Has a payment I sent been captured yet?
  phrasing_ops: 1
  slug: hyperpay-query-api
- baseURL: https://eu-prod.oppwa.com/v1
  baseurl_source: declared
  description: Tokenization of payment instruments for one-click and recurring.
  name: HyperPay Registrations API
  phrasing_intents:
  - id: createRegistration
    intent: Tokenize a card for one-click or recurring payments
    question: How do I store a card so a customer can pay with one click later?
  - id: getRegistration
    intent: Look up a stored registration token
    question: Is a stored registration token still valid?
  - id: deleteRegistration
    intent: Delete a stored registration token
    question: How do I remove a card from a customer's stored tokens?
  - id: createRegistrationPayment
    intent: Pay with a stored registration token
    question: How do I charge a customer using a registration token?
  phrasing_ops: 4
  slug: hyperpay-registrations-api
artifact_total: 35
asyncapis:
- description: ''
  name: Hyperpay Webhooks
  slug: hyperpay-webhooks
collections:
- collection_type: postman
  name: HyperPay Payment COPYandPAY API
  slug: postman-hyperpay-copyandpay-api
- collection_type: postman
  name: HyperPay Payment COPYandPAY Payments API
  slug: postman-hyperpay-payments-api
- collection_type: postman
  name: HyperPay Payment COPYandPAY Query API
  slug: postman-hyperpay-query-api
- collection_type: postman
  name: HyperPay Payment COPYandPAY Registrations API
  slug: postman-hyperpay-registrations-api
- collection_type: open
  name: HyperPay Payment COPYandPAY API
  slug: open-hyperpay-copyandpay-api
- collection_type: open
  name: HyperPay Payment COPYandPAY Payments API
  slug: open-hyperpay-payments-api
- collection_type: open
  name: HyperPay Payment COPYandPAY Query API
  slug: open-hyperpay-query-api
- collection_type: open
  name: HyperPay Payment COPYandPAY Registrations API
  slug: open-hyperpay-registrations-api
common:
- group: design
  href: https://artifacts.apis.io/hyperpay/rules/hyperpay-rules.yml
  title: ''
  type: Spectral
  url: rules/hyperpay-rules.yml
- group: design
  href: https://artifacts.apis.io/hyperpay/json-ld/hyperpay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hyperpay-context.jsonld
- group: design
  href: https://artifacts.apis.io/hyperpay/vocabulary/hyperpay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hyperpay-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/hyperpay/security/hyperpay-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hyperpay-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/hyperpay/hosts/hyperpay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hyperpay-hosts.yml
- group: other
  href: https://artifacts.apis.io/hyperpay/vendors/hyperpay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hyperpay-vendors.yml
- group: other
  href: https://artifacts.apis.io/hyperpay/capabilities/hyperpay-capability-edges.yml
  title: HyperPay Business Capability Map
  type: CapabilityMap
  url: capabilities/hyperpay-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/hyperpay/overview
- group: agent
  href: https://artifacts.apis.io/hyperpay/agentic-access/hyperpay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hyperpay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hyperpay/security/hyperpay-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hyperpay-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hyperpay/security/hyperpay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hyperpay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hyperpay/security/hyperpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperpay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hyperpay/authentication/hyperpay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hyperpay-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.hyperpay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hyperpay.docs.oppwa.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hyperpay
- group: commercial
  href: https://artifacts.apis.io/hyperpay/plans/hyperpay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hyperpay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hyperpay/rate-limits/hyperpay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hyperpay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hyperpay/finops/hyperpay-finops.yml
  title: ''
  type: FinOps
  url: finops/hyperpay-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.hyperpay.com/blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hyperpay.docs.oppwa.com/
- group: docs
  title: ''
  type: APIReference
  url: https://hyperpay.docs.oppwa.com/reference/parameters
- group: start
  title: ''
  type: GettingStarted
  url: https://hyperpay.docs.oppwa.com/tutorials/integration-guide
- group: operate
  title: ''
  type: Support
  url: https://www.hyperpay.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hyperpay.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/hyperpay/mcp/hyperpay-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hyperpay-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hyperpay/llms/hyperpay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hyperpay-llms.txt
- group: other
  href: https://artifacts.apis.io/hyperpay/overlays/hyperpay-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hyperpay-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/hyperpay/conformance/hyperpay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hyperpay-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hyperpay/security/hyperpay-trust-center.yml
  title: ''
  type: Compliance
  url: security/hyperpay-trust-center.yml
- group: design
  href: https://artifacts.apis.io/hyperpay/errors/hyperpay-result-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/hyperpay-result-codes.yml
- group: build
  href: https://artifacts.apis.io/hyperpay/errors/hyperpay-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/hyperpay-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/hyperpay/lifecycle/hyperpay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hyperpay-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/hyperpay/lifecycle/hyperpay-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hyperpay-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/hyperpay/sandbox/hyperpay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hyperpay-sandbox.yml
- group: design
  href: https://artifacts.apis.io/hyperpay/conventions/hyperpay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hyperpay-conventions.yml
- group: design
  href: https://artifacts.apis.io/hyperpay/components/hyperpay-components.yml
  title: ''
  type: Components
  url: components/hyperpay-components.yml
- group: design
  href: https://artifacts.apis.io/hyperpay/data-model/hyperpay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hyperpay-data-model.yml
- group: design
  href: https://artifacts.apis.io/hyperpay/asyncapi/hyperpay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hyperpay-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/hyperpay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/hyperpay/privacy/hyperpay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hyperpay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hyperpay/compliance/hyperpay-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hyperpay-compliance.yml
coverage:
  checked: '2026-12-09'
  detail: Provider's documentation is HTML only; no OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL files were found.
  evidence:
  - status: 403
    url: https://api.hyperpay.com/openapi.json
  - status: 0
    url: https://hyperpay.docs.oppwa.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: HyperPay is a MENA / Saudi Arabia online payment gateway built on the ACI / OPPWA Open Payment Platform. Its REST API powers the COPYandPAY hosted widget and a Server-to-Server integration, accepting cards (VISA, MASTER, AMEX), the Saudi domestic mada scheme, STC Pay, and Apple Pay, priced and settled in SAR. Additional products include HyperSplit (marketplace payouts) and HyperBill (invoicing).
finops:
- has_sources: true
  method: generated
  name: HyperPay Finops
  primary_unit: ''
  service_category: Payment Processing
  slug: hyperpay-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hyperpay.png
json_schemas:
- name: BackofficeRequest
  property_count: 4
  slug: hyperpay-backoffice-request
- name: CheckoutRequest
  property_count: 5
  slug: hyperpay-checkout-request
- name: CheckoutResponse
  property_count: 5
  slug: hyperpay-checkout-response
- name: PaymentRequest
  property_count: 10
  slug: hyperpay-payment-request
- name: PaymentResponse
  property_count: 11
  slug: hyperpay-payment-response
- name: RegistrationRequest
  property_count: 7
  slug: hyperpay-registration-request
jsonld:
- class_count: 7
  name: Hyperpay Context
  property_count: 20
  slug: hyperpay-context
layout: provider
modified: '2026-07-18'
name: HyperPay
nav: Providers
network: true
overview: 'HyperPay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including COPYandPAY API, Payments API, Query API, and 3 more. Tagged areas include Payments, Payment Gateway, Fintech, MENA, and Saudi Arabia.


  The HyperPay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  HyperPay''s developer surface includes authentication, documentation, engineering blog, API reference, getting-started guide, support, sandbox, and 35 more developer resources.'
plans:
- name: HyperPay Plans Pricing
  plan_count: 2
  slug: hyperpay-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: HyperPay Rate Limits
  slug: hyperpay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: HyperPay API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: hyperpay-rules
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 19.5
      score: 40.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.14
  coverage:
    artifact_dirs: 42
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 70.1
    developer_ergonomics: 65.7
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 40.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hyperpay/hyperpay-2026-07-25T221905.png
security:
- kind: authentication
  name: HyperPay Authentication
  slug: hyperpay-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: HyperPay Domain Security
  slug: hyperpay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: HyperPay Vulnerability Disclosure
  slug: hyperpay-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: HyperPay Trust Center
  slug: hyperpay-trust-center
  summary_line: PCI-DSS Level 1, SAMA (Saudi Central Bank) licensed payment service provider
skill_count: 4
skills:
- name: capture-refund-or-reverse-a-payment
  slug: hyperpay-capture-refund-reverse
  url: https://artifacts.apis.io/hyperpay/skills/hyperpay-capture-refund-reverse.md
- name: accept-a-card-payment-with-the-copyandpay-widget
  slug: hyperpay-copyandpay-checkout
  url: https://artifacts.apis.io/hyperpay/skills/hyperpay-copyandpay-checkout.md
- name: take-a-server-to-server-payment
  slug: hyperpay-server-to-server-payment
  url: https://artifacts.apis.io/hyperpay/skills/hyperpay-server-to-server-payment.md
- name: tokenize-a-card-and-charge-it-for-recurring-one-click
  slug: hyperpay-tokenize-and-recurring
  url: https://artifacts.apis.io/hyperpay/skills/hyperpay-tokenize-and-recurring.md
slug: hyperpay
tags:
- Payments
- Payment Gateway
- Fintech
- MENA
- Saudi Arabia
- mada
- Apple Pay
- Cards
website: https://www.hyperpay.com/
---
