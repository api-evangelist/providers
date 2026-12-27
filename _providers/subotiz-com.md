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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 4
  name: subotiz-com Agentic Access
  operation_count: 108
  slug: subotiz-com-agentic-access
  summary_line: 108 operations · 44 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.subotiz.com
  baseurl_source: declared
  description: 结账会话
  name: subotiz-com Checkout Session API
  phrasing_intents:
  - id: v1-checkout-session-list-checkout-session
    intent: List checkout sessions
    question: Which checkout sessions are still open?
  - id: v1-checkout-session-create-checkout-session
    intent: Create a checkout session
    question: How do I start a checkout session for a customer?
  - id: v1-checkout-session-get-checkout-session
    intent: Get a checkout session
    question: What is the status of a specific checkout session?
  - id: v1-checkout-session-expire-checkout-session
    intent: Expire a checkout session
    question: How do I close an expired checkout session?
  phrasing_ops: 4
  slug: subotiz-com-checkout-session-api
- baseURL: https://api.subotiz.com
  baseurl_source: declared
  description: 顾客
  name: subotiz-com Customer API
  phrasing_intents:
  - id: v1-customer-create-customer
    intent: Create a customer
    question: How do I add a new customer to Subotiz?
  - id: v1-customer-update-customer
    intent: Update a customer
    question: How do I change a customer's email or phone?
  - id: v1-customer-Get-customer
    intent: Get a customer
    question: What are the details of a specific customer?
  - id: v1-customer-list-customer
    intent: List customers
    question: Which customers have been created since a certain date?
  - id: v1-customer-delete-customer
    intent: Delete a customer
    question: How do I delete a customer from Subotiz?
  phrasing_ops: 5
  slug: subotiz-com-customer-api
- baseURL: https://api.subotiz.com
  baseurl_source: declared
  description: 顾客门户
  name: subotiz-com Customer Portal API
  phrasing_intents:
  - id: v1-customer-portal-api-auth
    intent: Get a customer portal session
    question: How do I authenticate a customer into the customer portal?
  phrasing_ops: 1
  slug: subotiz-com-customer-portal-api
- baseURL: https://api.subotiz.com
  baseurl_source: declared
  description: The 争议 API from subotiz-com — 2 operation(s) for 争议.
  name: subotiz-com 争议 API
  phrasing_intents:
  - id: v1-dispute-list-dispute
    intent: List chargeback disputes
    question: Which of my disputes are still under review?
  - id: v1-dispute-get-dispute
    intent: Get a dispute
    question: What evidence has been submitted for a specific dispute?
  phrasing_ops: 2
  slug: subotiz-com-default-api
- baseURL: https://api.subotiz.com
  baseurl_source: declared
  description: The Discount API from subotiz-com — 3 operation(s) for discount.
  name: subotiz-com Discount API
  phrasing_intents:
  - id: v1-discount-get-discount
    intent: Get a discount
    question: How do I look up one discount by its ID?
  - id: v1-discount-list-discount
    intent: List discounts
    question: Which discounts are currently active?
  - id: v1-discount-end-discount
    intent: End a discount early
    question: How do I end a discount before its scheduled end date?
  phrasing_ops: 3
  slug: subotiz-com-discount-api
- baseURL: https://api.subotiz.com
  baseurl_source: declared
  description: The Invoice API from subotiz-com — 2 operation(s) for invoice.
  name: subotiz-com Invoice API
  phrasing_intents:
  - id: v1-invoice-list-invoice
    intent: List invoices
    question: Which invoices have been issued to a customer?
  - id: v1-invoice-get-invoice
    intent: Get an invoice
    question: How do I look up one invoice by ID?
  phrasing_ops: 2
  slug: subotiz-com-invoice-api
- baseURL: https://api.subotiz.com
  baseurl_source: declared
  description: 支付流水
  name: subotiz-com Payment API
  phrasing_intents:
  - id: v1-payment-list-payments-by-trade-id
    intent: List payment flows for a trade
    question: What payment flows were processed for a given trade?
  - id: v1-payment-query-payments
    intent: List payments within a time range
    question: Which payments were created between two dates?
  phrasing_ops: 2
  slug: subotiz-com-payment-api
- baseURL: https://api.subotiz.com
  baseurl_source: declared
  description: 商品定价方案
  name: subotiz-com Price API
  phrasing_intents:
  - id: v1-price-get-price
    intent: Get a price plan
    question: How do I look up one price plan by its ID?
  - id: v1-price-list-price
    intent: List prices
    question: Which prices are currently active?
  - id: v1-price-create-price
    intent: Create a price plan
    question: How do I create a one-time price for a product version?
  - id: v1-price-get-price-version
    intent: Get a price version
    question: How do I look up a price version by its ID?
  - id: v1-price-list-price-version
    intent: List price versions
    question: Which versions exist for a price?
  - id: v1-price-change-price-status
    intent: Activate or freeze a price version
    question: How do I activate a price version?
  phrasing_ops: 6
  slug: subotiz-com-price-api
- baseURL: https://api.subotiz.com
  baseurl_source: declared
  description: The Product API from subotiz-com — 6 operation(s) for product.
  name: subotiz-com Product API
  phrasing_intents:
  - id: v1-product-get-product
    intent: Get a product
    question: How do I look up one product by its ID?
  - id: v1-product-list-product
    intent: List products
    question: Which products are active or draft?
  - id: v1-product-create-product
    intent: Create a product
    question: How do I add a new product with a name and image?
  - id: v1-product-get-product-version
    intent: Get a product version
    question: How do I fetch one product version by its ID?
  - id: v1-product-list-product-version
    intent: List product versions
    question: Which product versions are active?
  - id: v1-product-change-product-status
    intent: Change a product version's status
    question: How do I activate or deactivate a product version?
  - id: v1-product-list-product-categories
    intent: List product categories
    question: What product categories can I assign to my products in Subotiz?
  phrasing_ops: 7
  slug: subotiz-com-product-api
- baseURL: https://api.subotiz.com
  baseurl_source: declared
  description: The Refund API from subotiz-com — 2 operation(s) for refund.
  name: subotiz-com Refund API
  phrasing_intents:
  - id: v1-refund-list-refund
    intent: List refunds on a trade
    question: Which refunds have been issued on a particular trade?
  - id: v1-refund-create-refund
    intent: Refund a trade amount
    question: How do I refund part of a trade?
  - id: v1-refund-get-refund
    intent: Get a refund on a trade
    question: What is the status of a specific refund on a trade?
  phrasing_ops: 3
  slug: subotiz-com-refund-api
- baseURL: https://api.subotiz.com
  baseurl_source: declared
  description: 订阅
  name: subotiz-com Subscription API
  phrasing_intents:
  - id: v1-subscription-get-subscription
    intent: Get a subscription
    question: What is the current status of a subscription?
  - id: v1-subscription-update-subscription
    intent: Change a subscription's price or quantity
    question: How do I switch a subscription to a different price?
  - id: v1-subscription-list-subscription
    intent: List subscriptions
    question: Which subscriptions are active for a merchant?
  - id: v1-subscription-cancel-subscription
    intent: Cancel a subscription
    question: How do I cancel a subscription and get a refund?
  - id: v1-subscription-renewal-subscription
    intent: Renew a subscription
    question: How do I manually renew a subscription?
  - id: v1-subscription-record-subscription-usage
    intent: Record usage against a subscription
    question: How do I track usage against a subscription?
  - id: v1-subscription-update-subscription-fixed-term
    intent: Set a fixed-term subscription
    question: How do I make a subscription a fixed term?
  - id: v1-subscription-get-subscription-usage
    intent: Get a subscription's usage
    question: How much usage has a subscription recorded?
  phrasing_ops: 13
  slug: subotiz-com-subscription-api
- baseURL: https://api.subotiz.com
  baseurl_source: declared
  description: 交易单
  name: subotiz-com Trade API
  phrasing_intents:
  - id: v1-trade-list-trade
    intent: List payment trades
    question: Which trades have I created?
  - id: v1-trade-create-trade
    intent: Create a trade
    question: How do I create a one-time trade for a customer?
  - id: v1-trade-get-trade
    intent: Get a payment trade
    question: What is the status of a specific trade?
  phrasing_ops: 3
  slug: subotiz-com-trade-api
- baseURL: https://api.subotiz.com
  baseurl_source: declared
  description: The Webhook API from subotiz-com — 3 operation(s) for webhook.
  name: subotiz-com Webhook API
  phrasing_intents:
  - id: v1-webhook-list-webhook-event
    intent: List webhook events from the v1 API
    question: Which webhook events were created through the v1 API?
  - id: v1-webhook-list-endpoint
    intent: List webhook endpoints (v1)
    question: What webhook endpoints exist in the v1 API?
  - id: v2-webhook-list-event
    intent: List webhook events from the v2 API
    question: Which webhook events were created with configured endpoints?
  phrasing_ops: 3
  slug: subotiz-com-webhook-api
artifact_total: 54
common:
- group: other
  href: https://artifacts.apis.io/subotiz-com/capabilities/subotiz-com-capability-edges.yml
  title: subotiz-com Business Capability Map
  type: CapabilityMap
  url: capabilities/subotiz-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/subotiz-com/agentic-access/subotiz-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/subotiz-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/subotiz-com/plans/subotiz-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/subotiz-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/subotiz-com/rules/subotiz-com-rules.yml
  title: ''
  type: Spectral
  url: rules/subotiz-com-rules.yml
- group: design
  href: https://artifacts.apis.io/subotiz-com/json-ld/subotiz-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/subotiz-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/subotiz-com/vocabulary/subotiz-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/subotiz-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/subotiz-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/subotiz-com/data-model/subotiz-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/subotiz-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/subotiz-com/conventions/subotiz-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/subotiz-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/subotiz-com/authentication/subotiz-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/subotiz-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/subotiz-com/errors/subotiz-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/subotiz-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/subotiz-com/conformance/subotiz-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/subotiz-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/subotiz-com/llms/subotiz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/subotiz-com-llms.txt
- group: other
  href: https://artifacts.apis.io/subotiz-com/a2a/subotiz-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/subotiz-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/subotiz-com/mcp/subotiz-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/subotiz-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/subotiz-com/mcp/subotiz-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/subotiz-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/subotiz-com/well-known/subotiz-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/subotiz-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/subotiz-com/hosts/subotiz-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/subotiz-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/subotiz-com/vendors/subotiz-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/subotiz-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/subotiz-com/security/subotiz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/subotiz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://subotiz.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://admin.subotiz.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.subotiz.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.subotiz.com/en/quick-start/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.subotiz.com/en/quick-start/overview
- group: operate
  title: ''
  type: Support
  url: https://help.subotiz.com
- group: company
  title: ''
  type: Blog
  url: https://www.subotiz.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.subotiz.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://admin.subotiz.com/signup
- group: start
  title: ''
  type: Login
  url: https://admin.subotiz.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.subotiz.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.subotiz.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/subotiz-com/terms/subotiz-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/subotiz-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/subotiz-com/privacy/subotiz-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/subotiz-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/subotiz-com/eligibility/subotiz-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/subotiz-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/subotiz-com/ai-preferences/subotiz-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/subotiz-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/subotiz-com/data-license/subotiz-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/subotiz-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.subotiz.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.subotiz.com/.well-known/skills/index.json
created: '2026-10-30'
description: Subotiz provides an AI‑native billing platform that enables merchants to operate as a Merchant of Record, offering services such as custom checkout, global payments, subscription management, revenue intelligence, and AI‑driven financial insights. The platform includes developer tools, APIs, and documentation for integrating AI‑enhanced payment flows, supporting SaaS startups and AI developers. Subotiz’s suite also offers white‑label partnerships, pricing plans, and a help center for developers.
finops:
- has_sources: true
  method: derived
  name: subotiz-com Finops
  primary_unit: ''
  service_category: ''
  slug: subotiz-com-finops
  template: true
image: https://cdn.prod.website-files.com/67da8815fb02800d19851e2c%2F6a0afae5b4c1cbdc180b5f26_subotiz_compressed_poster.0000000.jpg
json_schemas:
- name: ApiAuthCustomerPortalRequest
  property_count: 3
  slug: subotiz-com-api-auth-customer-portal-request
- name: ApiAuthCustomerPortalResponse
  property_count: 3
  slug: subotiz-com-api-auth-customer-portal-response
- name: CreateCheckoutSessionRequest
  property_count: 26
  slug: subotiz-com-create-checkout-session-request
- name: CreateCustomerRequest
  property_count: 7
  slug: subotiz-com-create-customer-request
- name: CreateCustomerResponse
  property_count: 3
  slug: subotiz-com-create-customer-response
- name: CreatePriceRequest
  property_count: 23
  slug: subotiz-com-create-price-request
- name: CreateRefundRequest
  property_count: 6
  slug: subotiz-com-create-refund-request
- name: CreateRefundResponse
  property_count: 3
  slug: subotiz-com-create-refund-response
- name: CreateTradeRequest
  property_count: 14
  slug: subotiz-com-create-trade-request
- name: DeleteCustomerRequest
  property_count: 1
  slug: subotiz-com-delete-customer-request
- name: DeleteCustomerResponse
  property_count: 3
  slug: subotiz-com-delete-customer-response
- name: EndDiscountRequest
  property_count: 1
  slug: subotiz-com-end-discount-request
- name: EndDiscountResponse
  property_count: 3
  slug: subotiz-com-end-discount-response
- name: GetDiscountResponse
  property_count: 3
  slug: subotiz-com-get-discount-response
- name: GetDisputeResponse
  property_count: 3
  slug: subotiz-com-get-dispute-response
- name: GetInvoiceResponse
  property_count: 3
  slug: subotiz-com-get-invoice-response
- name: ListDiscountsResponse
  property_count: 3
  slug: subotiz-com-list-discounts-response
- name: ListDisputesResponse
  property_count: 3
  slug: subotiz-com-list-disputes-response
- name: ListEndpointResponse
  property_count: 3
  slug: subotiz-com-list-endpoint-response
- name: ListInvoiceResponse
  property_count: 3
  slug: subotiz-com-list-invoice-response
- name: ListPaymentResponse
  property_count: 3
  slug: subotiz-com-list-payment-response
- name: ListPaymentsResponse
  property_count: 3
  slug: subotiz-com-list-payments-response
- name: ListRefundResponse
  property_count: 3
  slug: subotiz-com-list-refund-response
- name: ListWebhookEventResponse
  property_count: 3
  slug: subotiz-com-list-webhook-event-response
- name: ListWebhookEventV2Response
  property_count: 3
  slug: subotiz-com-list-webhook-event-v2-response
- name: Product
  property_count: 13
  slug: subotiz-com-product
- name: ProductVersion
  property_count: 14
  slug: subotiz-com-product-version
- name: QueryRefundResponse
  property_count: 3
  slug: subotiz-com-query-refund-response
- name: UpdateCustomerRequest
  property_count: 8
  slug: subotiz-com-update-customer-request
- name: UpdateCustomerResponse
  property_count: 3
  slug: subotiz-com-update-customer-response
- name: UpdateSubscriptionRequest
  property_count: 6
  slug: subotiz-com-update-subscription-request
jsonld:
- class_count: 120
  name: Subotiz Com Context
  property_count: 218
  slug: subotiz-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.subotiz.com.
  name: subotiz-com MCP Server
  slug: subotiz-com-mcp-yml
modified: '2026-10-30'
name: subotiz-com
nav: Providers
network: true
overview: 'subotiz-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Checkout Session API, Customer API, Customer Portal API, and 10 more. Tagged areas include Payments, Artificial Intelligence, Billing, Software-as-a-Service, and Fintech.


  The subotiz-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  subotiz-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: subotiz-com Plans Pricing
  plan_count: 1
  slug: subotiz-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: subotiz-com Rate Limits
  slug: subotiz-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: subotiz-com API Rules
  rule_count: 54
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 8
  slug: subotiz-com-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 19.5
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.1
  coverage:
    artifact_dirs: 46
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 64.0
    developer_ergonomics: 52.8
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/subotiz-com/subotiz-com-2026-11-03T143951.png
security:
- kind: authentication
  name: subotiz-com Authentication
  slug: subotiz-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: subotiz-com Domain Security
  slug: subotiz-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: create-customer
  slug: subotiz-com-create-customer
  url: https://artifacts.apis.io/subotiz-com/skills/subotiz-com-create-customer.md
slug: subotiz-com
tags:
- Payments
- Artificial Intelligence
- Billing
- Software-as-a-Service
- Fintech
- Company
website: https://subotiz.com/
---
