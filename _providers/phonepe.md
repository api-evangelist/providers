---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: PhonePe Agentic Access
  operation_count: 4
  slug: phonepe-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- description: Server-to-server REST API for creating PhonePe checkout orders, kicking off UPI / card / wallet / netbanking flows, and retrieving payment status. Issues redirect or intent URLs for the buyer to autho
  name: PhonePe Payment Gateway API
  slug: pg
- description: Initiates refunds against completed PhonePe transactions and retrieves refund status. Supports partial and full refunds.
  name: PhonePe Refunds API
  slug: refunds
- description: Polling endpoint to retrieve the current status of a payment order by merchant order ID. Used to reconcile in-store and online flows after buyer authorisation.
  name: PhonePe Check Payment Status API
  slug: status
- description: Server-to-server callback that PhonePe POSTs to a merchant-configured URL on terminal payment events. Payloads are signed (X-VERIFY) so the merchant can verify authenticity before acting on the result
  name: PhonePe S2S Callback / Webhook
  slug: webhook
- description: Generates per-order dynamic QR codes for in-store collection, with order-linked status retrieval and callbacks. Targeted at retail counters and quick-service merchants.
  name: PhonePe Dynamic QR Solution
  slug: dynamic-qr
- description: Onboards a merchant store with a static PhonePe QR code that maps collected funds to the merchant account. Lower-touch alternative to dynamic QR for fixed-price kiosks and stalls.
  name: PhonePe Integrated Static QR
  slug: static-qr
- description: 'Merchant-initiated UPI collect-request flow: the merchant raises a payment request to a customer''s UPI handle, the customer approves in their UPI app, and the merchant is notified on completion.'
  name: PhonePe Collect Call Solution
  slug: collect-call
- description: Integration with PhonePe's EDC (Electronic Data Capture / POS) terminals, allowing merchant systems to push order amounts to the terminal and receive completion events.
  name: PhonePe Integrated EDC Solution
  slug: edc
- description: Native Android SDK that embeds the PhonePe checkout experience inside a merchant app, supporting the full PG flow across UPI and other payment methods.
  name: PhonePe Android SDK
  slug: android-sdk
- description: Native iOS SDK that embeds the PhonePe checkout experience inside a merchant iOS app.
  name: PhonePe iOS SDK
  slug: ios-sdk
- description: Flutter plugin wrapping the PhonePe Android and iOS SDKs for cross-platform mobile checkout.
  name: PhonePe Flutter SDK
  slug: flutter-sdk
- description: React Native plugin wrapping the PhonePe Android and iOS SDKs for cross-platform mobile checkout.
  name: PhonePe React Native SDK
  slug: react-native-sdk
- description: Ionic plugin wrapping the PhonePe Android and iOS SDKs for hybrid mobile checkout.
  name: PhonePe Ionic SDK
  slug: ionic-sdk
- description: Server-side Java SDK that wraps the PhonePe PG REST API, handling X-VERIFY signing, request modelling, and response parsing.
  name: PhonePe Java Backend SDK
  slug: java-sdk
- description: Server-side Python SDK wrapping the PhonePe PG REST API.
  name: PhonePe Python Backend SDK
  slug: python-sdk
- description: Server-side Node.js SDK wrapping the PhonePe PG REST API.
  name: PhonePe Node.js Backend SDK
  slug: node-sdk
- description: Server-side PHP SDK wrapping the PhonePe PG REST API.
  name: PhonePe PHP Backend SDK
  slug: php-sdk
- description: PhonePe's Indus AppStore is an India-first native Android app marketplace with a developer console for app submission, listings, releases, and analytics, positioning itself as a local alternative to G
  name: Indus AppStore Developer Platform
  slug: indus-appstore
- baseURL: https://api.phonepe.com/apis/pg
  baseurl_source: declared
  description: Create payment orders.
  name: PhonePe Checkout API
  phrasing_intents:
  - id: createCheckoutPayment
    intent: Start a checkout payment
    question: How do I start a checkout payment for a customer?
  phrasing_ops: 1
  slug: phonepe-checkout-api
- baseURL: https://api.phonepe.com/apis/pg
  baseurl_source: declared
  description: Retrieve the status of a payment order.
  name: PhonePe Order Status API
  phrasing_intents:
  - id: getOrderStatus
    intent: Get the payment status of a checkout order
    question: Has the customer paid for a checkout order yet?
  phrasing_ops: 1
  slug: phonepe-order-status-api
- baseURL: https://api.phonepe.com/apis/pg
  baseurl_source: declared
  description: Initiate and track refunds.
  name: PhonePe Refunds API
  phrasing_intents:
  - id: createRefund
    intent: Refund a completed transaction
    question: How do I refund a customer's completed UPI, card or netbanking transaction?
  - id: getRefundStatus
    intent: Check a refund's status
    question: Has my refund been processed yet?
  phrasing_ops: 2
  slug: phonepe-refunds-api
artifact_total: 41
collections:
- collection_type: open
  name: PhonePe Payment Gateway Checkout API
  slug: open-phonepe-checkout-api
- collection_type: open
  name: PhonePe Payment Gateway Checkout Order Status API
  slug: open-phonepe-order-status-api
- collection_type: open
  name: PhonePe Payment Gateway Checkout Refunds API
  slug: open-phonepe-refunds-api
- collection_type: open
  name: PhonePe Payment Gateway API
  slug: open-phonepe
common:
- group: design
  href: https://artifacts.apis.io/phonepe/rules/phonepe-rules.yml
  title: ''
  type: Spectral
  url: rules/phonepe-rules.yml
- group: design
  href: https://artifacts.apis.io/phonepe/json-ld/phonepe-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/phonepe-context.jsonld
- group: design
  href: https://artifacts.apis.io/phonepe/vocabulary/phonepe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/phonepe-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/phonepe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/phonepe/data-model/phonepe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/phonepe-data-model.yml
- group: auth
  href: https://artifacts.apis.io/phonepe/security/phonepe-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/phonepe-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/phonepe/errors/phonepe-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/phonepe-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/phonepe/errors/phonepe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/phonepe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/phonepe/conformance/phonepe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phonepe-conformance.yml
- group: other
  href: https://artifacts.apis.io/phonepe/overlays/phonepe-checkout-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/phonepe-checkout-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/phonepe/llms/phonepe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phonepe-llms.txt
- group: auth
  href: https://artifacts.apis.io/phonepe/well-known/phonepe-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/phonepe-security.txt
- group: agent
  href: https://artifacts.apis.io/phonepe/well-known/phonepe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phonepe-well-known.yml
- group: other
  href: https://artifacts.apis.io/phonepe/hosts/phonepe-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/phonepe-hosts.yml
- group: build
  href: https://artifacts.apis.io/phonepe/integrations/phonepe-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/phonepe-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/phonepe/vendors/phonepe-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/phonepe-vendors.yml
- group: build
  href: https://artifacts.apis.io/phonepe/packages/phonepe-packages.yml
  title: ''
  type: SDKs
  url: packages/phonepe-packages.yml
- group: build
  href: https://artifacts.apis.io/phonepe/packages/phonepe-packages.yml
  title: ''
  type: Packages
  url: packages/phonepe-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.phonepe.com/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://help.phonepe.com/
- group: start
  href: https://business.phonepe.com/register
  title: ''
  type: SignUp
  url: https://business.phonepe.com/register?utm_source=pp_website_organic_redirect
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.phonepe.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.phonepe.com/press
- group: commercial
  title: ''
  type: Pricing
  url: https://business.phonepe.com/payment-gateway/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://business.phonepe.com/articles/how-to-choose-a-payment-gateway-for-your-small-business
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.phonepeappstore.com/
- group: other
  href: https://artifacts.apis.io/phonepe/capabilities/phonepe-capability-edges.yml
  title: PhonePe Business Capability Map
  type: X-CapabilityMap
  url: capabilities/phonepe-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/phonepe/plans/phonepe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phonepe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/phonepe/rate-limits/phonepe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/phonepe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/phonepe/finops/phonepe-finops.yml
  title: ''
  type: FinOps
  url: finops/phonepe-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.phonepe.com/press/
- group: agent
  href: https://artifacts.apis.io/phonepe/agentic-access/phonepe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/phonepe-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/phonepe/security/phonepe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/phonepe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/phonepe/security/phonepe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phonepe-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/phonepe/authentication/phonepe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/phonepe-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.phonepe.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.phonepe.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/PhonePe
- group: other
  title: ''
  type: AppStore
  url: https://www.indusappstore.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/phonepe/phonepe-edc-integration-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/phonepe/phonepe-pg-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/phonepe/sentinel-ai
coverage:
  checked: '2026-12-23'
  detail: Developer docs provide HTML only and no OpenAPI/AsyncAPI/GraphQL spec was found after probing common endpoints.
  evidence:
  - status: 404
    url: https://api.phonepe.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-23'
description: PhonePe is India's largest UPI payments network, owned by Walmart. Its PhonePe Business / Developer platform exposes the PhonePe Payment Gateway (PG) APIs for collecting payments, refunds, and status checks across UPI, cards, netbanking, and wallets, alongside in-store solutions (Static QR, Dynamic QR, Collect Call, Integrated EDC). Backend integrations are wrapped in official Java, Python, Node.js, and PHP server SDKs, with mobile SDKs for Android, iOS, Flutter, React Native, and Ionic. PhonePe also operates the Indus AppStore, a developer platform for native app distribution in India.
finops:
- has_sources: false
  method: generated
  name: PhonePe Finops
  primary_unit: ''
  service_category: API
  slug: phonepe-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/phonepe.png
json_schemas:
- name: CheckoutRequest
  property_count: 5
  slug: phonepe-checkout-request
- name: CheckoutResponse
  property_count: 4
  slug: phonepe-checkout-response
- name: OrderStatusResponse
  property_count: 5
  slug: phonepe-order-status-response
- name: RefundRequest
  property_count: 3
  slug: phonepe-refund-request
- name: RefundResponse
  property_count: 4
  slug: phonepe-refund-response
- name: RefundStatusResponse
  property_count: 5
  slug: phonepe-refund-status-response
jsonld:
- class_count: 6
  name: Phonepe Context
  property_count: 13
  slug: phonepe-context
layout: provider
modified: '2026-10-06'
name: PhonePe
nav: Providers
network: true
overview: 'PhonePe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Checkout API, Order Status API, Refunds API, and 18 more. Tagged areas include Payments, Payment Gateway, UPI, QR, and EDC.


  The PhonePe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PhonePe''s developer surface includes support, signup flow, pricing, getting-started guide, engineering blog, authentication, documentation, and 35 more developer resources.'
plans:
- name: PhonePe Plans Pricing
  plan_count: 1
  slug: phonepe-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: PhonePe Rate Limits
  slug: phonepe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: PhonePe API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: phonepe-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 19.5
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.14
  coverage:
    artifact_dirs: 33
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 23.8
  facets:
    access_clarity: 40.4
    contract_governance: 35.6
    contract_quality: 71.9
    developer_ergonomics: 57.6
    discoverability: 80.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/phonepe/phonepe-2026-06-20T191650.png
security:
- kind: authentication
  name: PhonePe Authentication
  slug: phonepe-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PhonePe Domain Security
  slug: phonepe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PhonePe Vulnerability Disclosure
  slug: phonepe-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: phonepe-refunds-process
  slug: phonepe-refunds-process
  url: https://artifacts.apis.io/phonepe/skills/phonepe-refunds-process.md
slug: phonepe
tags:
- Payments
- Payment Gateway
- UPI
- QR
- EDC
- App Store
- Fintech
- India
website: https://www.phonepe.com/
---
