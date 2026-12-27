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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Sezzle Agentic Access
  operation_count: 27
  slug: sezzle-agentic-access
  summary_line: 27 operations · 15 acting
api_count: 1
apis:
- description: The legacy Sezzle v1 API for merchants. Supports checkout creation and order completion via redirect-based flow. Deprecated in favor of v2; existing integrations are encouraged to migrate to v2.
  name: Sezzle API v1
  slug: sezzle-api-v1
- baseURL: https://gateway.sezzle.com/v2
  baseurl_source: declared
  description: The Bearer Authentication API from Sezzle — 1 operation(s) for bearer authentication.
  name: Sezzle Bearer Authentication API
  slug: sezzle-bearer-authentication-api
- baseURL: https://gateway.sezzle.com/v2
  baseurl_source: declared
  description: The Customer API from Sezzle — 4 operation(s) for customer.
  name: Sezzle Customer API
  slug: sezzle-customer-api
- baseURL: https://gateway.sezzle.com/v2
  baseurl_source: declared
  description: The Order API from Sezzle — 7 operation(s) for order.
  name: Sezzle Order API
  slug: sezzle-order-api
- baseURL: https://gateway.sezzle.com/v2
  baseurl_source: declared
  description: The Reports API from Sezzle — 4 operation(s) for reports.
  name: Sezzle Reports API
  slug: sezzle-reports-api
- baseURL: https://gateway.sezzle.com/v2
  baseurl_source: declared
  description: The Session API from Sezzle — 2 operation(s) for session.
  name: Sezzle Session API
  slug: sezzle-session-api
- baseURL: https://gateway.sezzle.com/v2
  baseurl_source: declared
  description: The Token API from Sezzle — 2 operation(s) for token.
  name: Sezzle Token API
  slug: sezzle-token-api
- baseURL: https://gateway.sezzle.com/v2
  baseurl_source: declared
  description: The Webhooks API from Sezzle — 3 operation(s) for webhooks.
  name: Sezzle Webhooks API
  slug: sezzle-webhooks-api
artifact_total: 39
collections:
- collection_type: open
  name: Sezzle API v2 Bearer Authentication API
  slug: open-sezzle-bearer-authentication-api
- collection_type: open
  name: Sezzle API v2 Bearer Authentication Customer API
  slug: open-sezzle-customer-api
- collection_type: open
  name: Sezzle API v2 Bearer Authentication Order API
  slug: open-sezzle-order-api
- collection_type: open
  name: Sezzle API v2 Bearer Authentication Reports API
  slug: open-sezzle-reports-api
- collection_type: open
  name: Sezzle API v2 Bearer Authentication Session API
  slug: open-sezzle-session-api
- collection_type: open
  name: Sezzle API v2 Bearer Authentication Token API
  slug: open-sezzle-token-api
- collection_type: open
  name: Sezzle API v2 Bearer Authentication Webhooks API
  slug: open-sezzle-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/sezzle/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/sezzle/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sezzle/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Blog
  url: https://sezzle.com/news/
- group: other
  href: https://artifacts.apis.io/sezzle/capabilities/sezzle-capability-edges.yml
  title: Sezzle Business Capability Map
  type: CapabilityMap
  url: capabilities/sezzle-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.sezzle.com/
- group: agent
  href: https://artifacts.apis.io/sezzle/agentic-access/sezzle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sezzle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sezzle/security/sezzle-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sezzle-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sezzle/security/sezzle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sezzle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sezzle/authentication/sezzle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sezzle-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://docs.sezzle.com/
- group: other
  title: ''
  type: Dashboard
  url: https://dashboard.sezzle.com/merchant
- group: operate
  title: ''
  type: MerchantSupport
  url: https://merchant-help.sezzle.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/sezzle
- group: build
  title: ''
  type: SDKNode
  url: https://github.com/sezzle/sezzle-node
- group: build
  title: ''
  type: SDKAndroid
  url: https://github.com/sezzle/sezzle-merchant-sdk-android
- group: build
  title: ''
  type: SDKiOS
  url: https://github.com/sezzle/sezzle-merchant-sdk-ios
- group: build
  title: ''
  type: IntegrationMagento2
  url: https://github.com/sezzle/sezzle-magento2
- group: build
  title: ''
  type: IntegrationWooCommerce
  url: https://docs.sezzle.com/
- group: build
  title: ''
  type: IntegrationShopify
  url: https://apps.shopify.com/sezzle-payments
- group: commercial
  title: ''
  type: Pricing
  url: https://sezzle.com/pricing
- group: commercial
  title: ''
  type: Terms
  url: https://sezzle.com/terms-of-service
- group: commercial
  title: ''
  type: Privacy
  url: https://sezzle.com/privacy-policy
created: '2026-06-13'
description: Sezzle is a buy-now-pay-later platform that enables merchants to offer installment payment options at checkout. Its REST APIs support merchant checkout integration, order management, shopper authentication, customer tokenization, and payment installment processing — allowing shoppers to split purchases into four interest-free payments over six weeks.
examples:
- key_count: 2
  name: Authentication Request
  slug: authentication-request
- key_count: 3
  name: Authentication Response
  slug: authentication-response
- key_count: 1
  name: Capture Request
  slug: capture-request
- key_count: 2
  name: Refund Request
  slug: refund-request
- key_count: 4
  name: Session Request
  slug: session-request
- key_count: 4
  name: Session Response
  slug: session-response
- key_count: 2
  name: Webhook Create Request
  slug: webhook-create-request
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sezzle.png
json_schemas:
- name: Address
  property_count: 8
  slug: address
- name: Customer
  property_count: 8
  slug: customer
- name: Discount
  property_count: 2
  slug: discount
- name: LineItem
  property_count: 4
  slug: line-item
- name: Order
  property_count: 9
  slug: order
- name: Payout
  property_count: 0
  slug: payout
- name: Price
  property_count: 2
  slug: price
- name: Webhook
  property_count: 2
  slug: webhook
jsonld:
- class_count: 12
  name: Sezzle Context
  property_count: 60
  slug: sezzle-context
layout: provider
modified: '2026-10-06'
name: Sezzle
nav: Providers
network: true
overview: 'Sezzle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Bearer Authentication API, Customer API, Order API, and 5 more. Tagged areas include Buy Now Pay Later, Payments, Installments, Fintech, and Merchant Integration.


  The Sezzle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sezzle''s developer surface includes engineering blog, authentication, developer portal, GitHub presence, pricing, terms of service, privacy policy, and 16 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 29
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sezzle — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sezzle-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 19.5
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.69
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 56.6
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sezzle/sezzle-2026-06-20T193742.png
security:
- kind: authentication
  name: Sezzle Authentication
  slug: sezzle-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sezzle Domain Security
  slug: sezzle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sezzle Vulnerability Disclosure
  slug: sezzle-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sezzle
tags:
- Buy Now Pay Later
- Payments
- Installments
- Fintech
- Merchant Integration
- Checkout
website: https://www.sezzle.com/
---
