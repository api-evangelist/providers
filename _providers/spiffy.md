---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 103
  human_in_the_loop: 1
  name: Spiffy Agentic Access
  operation_count: 166
  slug: spiffy-agentic-access
  summary_line: 166 operations · 103 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Affiliate payout management
  name: Spiffy Affiliate Payouts API
  slug: spiffy-affiliate-payouts-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Affiliate program management (programs, checkouts, prices, options, links)
  name: Spiffy Affiliate Programs API
  slug: spiffy-affiliate-programs-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Manage affiliates and check slug availability.
  name: Spiffy Affiliate Records API
  slug: spiffy-affiliate-records-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Analytics queries and capabilities
  name: Spiffy Analytics API
  slug: spiffy-analytics-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Checkout management
  name: Spiffy Checkouts API
  slug: spiffy-checkouts-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Saved cards on a customer
  name: Spiffy Customer Cards API
  slug: spiffy-customer-cards-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Notes on a customer
  name: Spiffy Customer Notes API
  slug: spiffy-customer-notes-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Look up and update customers, and preview or run a merge.
  name: Spiffy Customer Records API
  slug: spiffy-customer-records-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Account event log
  name: Spiffy Events API
  slug: spiffy-events-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Affiliate commissions on an order
  name: Spiffy Order Affiliate Commissions API
  slug: spiffy-order-affiliate-commissions-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Notes on an order
  name: Spiffy Order Notes API
  slug: spiffy-order-notes-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: List, retrieve, update, refund and cancel items on orders, and change the affiliate credited.
  name: Spiffy Order Records API
  slug: spiffy-order-records-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Payment plan management
  name: Spiffy Paymentplans API
  slug: spiffy-paymentplans-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Payment management
  name: Spiffy Payments API
  slug: spiffy-payments-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Automation actions for a product
  name: Spiffy Product Event Actions API
  slug: spiffy-product-event-actions-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Automation actions for a product option
  name: Spiffy Product Option Event Actions API
  slug: spiffy-product-option-event-actions-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Prices for a product or product option
  name: Spiffy Product Option Prices API
  slug: spiffy-product-option-prices-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Product options
  name: Spiffy Product Options API
  slug: spiffy-product-options-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Create, retrieve, update and delete products.
  name: Spiffy Product Records API
  slug: spiffy-product-records-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Check why a promotion code does or does not work.
  name: Spiffy Promo Checks API
  slug: spiffy-promo-checks-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Unique codes issued from a promotion, and the codes a customer holds.
  name: Spiffy Promo Codes API
  slug: spiffy-promo-codes-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Create, retrieve, update and delete promotions, and manage their automation actions.
  name: Spiffy Promo Records API
  slug: spiffy-promo-records-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Saved reports, runs and exports
  name: Spiffy Reports API
  slug: spiffy-reports-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Subscription management
  name: Spiffy Subscriptions API
  slug: spiffy-subscriptions-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Account info (v1)
  name: Spiffy V1 Account API
  slug: spiffy-v1-account-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Affiliate auth (v1)
  name: Spiffy V1 Affiliates API
  slug: spiffy-v1-affiliates-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Checkout listing (v1)
  name: Spiffy V1 Checkouts API
  slug: spiffy-v1-checkouts-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Customer management (v1)
  name: Spiffy V1 Customers API
  slug: spiffy-v1-customers-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Integration actions (v1)
  name: Spiffy V1 Integrations API
  slug: spiffy-v1-integrations-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Order listing (v1)
  name: Spiffy V1 Orders API
  slug: spiffy-v1-orders-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Payment plan listing (v1)
  name: Spiffy V1 Paymentplans API
  slug: spiffy-v1-paymentplans-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Payment listing (v1)
  name: Spiffy V1 Payments API
  slug: spiffy-v1-payments-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Subscription management (v1)
  name: Spiffy V1 Subscriptions API
  slug: spiffy-v1-subscriptions-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Webhook endpoint management
  name: Spiffy Webhook Endpoints API
  slug: spiffy-webhook-endpoints-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Available webhook event types
  name: Spiffy Webhook Event Types API
  slug: spiffy-webhook-event-types-api
- baseURL: https://api.spiffy.co
  baseurl_source: declared
  description: Webhook event delivery logs
  name: Spiffy Webhook Events API
  slug: spiffy-webhook-events-api
artifact_total: 50
common:
- group: agent
  href: https://artifacts.apis.io/spiffy/agentic-access/spiffy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spiffy-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/spiffy/rate-limits/spiffy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spiffy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spiffy/plans/spiffy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spiffy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/spiffy/rules/spiffy-rules.yml
  title: ''
  type: Spectral
  url: rules/spiffy-rules.yml
- group: design
  href: https://artifacts.apis.io/spiffy/json-ld/spiffy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spiffy-context.jsonld
- group: design
  href: https://artifacts.apis.io/spiffy/vocabulary/spiffy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spiffy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spiffy/data-model/spiffy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spiffy-data-model.yml
- group: operate
  href: https://artifacts.apis.io/spiffy/changelog/spiffy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spiffy-changelog.yml
- group: design
  href: https://artifacts.apis.io/spiffy/conventions/spiffy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spiffy-conventions.yml
- group: auth
  href: https://artifacts.apis.io/spiffy/authentication/spiffy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spiffy-authentication.yml
- group: design
  href: https://artifacts.apis.io/spiffy/errors/spiffy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spiffy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spiffy/conformance/spiffy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spiffy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spiffy/llms/spiffy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spiffy-llms.txt
- group: agent
  href: https://artifacts.apis.io/spiffy/well-known/spiffy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spiffy-well-known.yml
- group: other
  href: https://artifacts.apis.io/spiffy/hosts/spiffy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spiffy-hosts.yml
- group: other
  href: https://artifacts.apis.io/spiffy/vendors/spiffy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spiffy-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://spiffy.co/glossary/webhook/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spiffy.co/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://spiffy.co/support/schedule/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.spiffy.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spiffy.co/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spiffy.co/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.spiffy.co/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://university.spiffy.co/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.spiffy.co/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.spiffy.co\
- group: docs
  title: ''
  type: APIReference
  url: https://developers.spiffy.co/
- group: auth
  href: https://artifacts.apis.io/spiffy/scopes/spiffy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spiffy-scopes.yml
- group: auth
  href: https://artifacts.apis.io/spiffy/security/spiffy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spiffy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spiffy.co/
created: '2026-12-22'
description: Spiffy provides a revenue platform for creator brands, enabling them to monetize content, manage subscriptions, and integrate payment processing. The service offers tools for analytics, audience engagement, and flexible pricing models, targeting influencers, podcasters, and digital creators seeking to grow their income streams.
image: https://spiffy.co/assets/img/share-image.png
json_schemas:
- name: AnalyticsQueryRequest
  property_count: 8
  slug: spiffy-analytics-query-request
- name: CardResponse
  property_count: 32
  slug: spiffy-card-response
- name: OrderPayment
  property_count: 32
  slug: spiffy-order-payment
- name: Order
  property_count: 64
  slug: spiffy-order
- name: Paymentplan
  property_count: 31
  slug: spiffy-paymentplan
- name: Subscription
  property_count: 40
  slug: spiffy-subscription
jsonld:
- class_count: 34
  name: Spiffy Context
  property_count: 231
  slug: spiffy-context
layout: provider
modified: '2026-12-22'
name: Spiffy
nav: Providers
network: true
overview: 'Spiffy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Affiliate Payouts API, Affiliate Programs API, Affiliate Records API, and 33 more. Tagged areas include Checkout, Billing, Subscription, Payment Plans, and Upsells.


  The Spiffy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Spiffy''s developer surface includes changelog, authentication, support, pricing, getting-started guide, API reference, and 24 more developer resources.'
plans:
- name: Spiffy Plans Pricing
  plan_count: 4
  slug: spiffy-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: Spiffy Rate Limits
  slug: spiffy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Spiffy API Rules
  rule_count: 65
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 10
  slug: spiffy-rules
scopes:
- name: Spiffy Scopes
  scope_count: 16
  slug: spiffy-scopes
  summary_line: 16 scopes · authorizationCode
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 19.5
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.9
  coverage:
    artifact_dirs: 24
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 36
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Spiffy Authentication
  slug: spiffy-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Spiffy Domain Security
  slug: spiffy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spiffy
tags:
- Checkout
- Billing
- Subscription
- Payment Plans
- Upsells
- Analytics
- Customer Portal
- Integration
website: https://www.spiffy.co/
---
