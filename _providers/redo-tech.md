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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Redo Tech Agentic Access
  operation_count: 56
  slug: redo-tech-agentic-access
  summary_line: 56 operations · 33 acting
api_count: 1
apis:
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: Group several products under one product shoppers buy, so a returned bundle can be broken back into the products it contains.
  name: Redo Tech Bundles API
  slug: redo-tech-bundles-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: Read the store's checkout A/B tests, which split shoppers between checkout treatments to measure which converts better.
  name: Redo Tech Checkout A/B Tests API
  slug: redo-tech-checkout-a-b-tests-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: The Checkout Buttons API from Redo Tech, for checkout buttons.
  name: Redo Tech Checkout Buttons API
  slug: redo-tech-checkout-buttons-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: Manage the shipping methods shown at checkout. A checkout experience is a named group of shipping methods; the store's checkout tree decides which shoppers see which experience.
  name: Redo Tech Checkout Experiences API
  slug: redo-tech-checkout-experiences-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: The Coverage Info API from Redo Tech, for coverage info.
  name: Redo Tech Coverage Info API
  slug: redo-tech-coverage-info-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: The Coverage Products API from Redo Tech, for coverage products.
  name: Redo Tech Coverage Products API
  slug: redo-tech-coverage-products-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: The Custom Events API from Redo Tech, for custom events.
  name: Redo Tech Custom Events API
  slug: redo-tech-custom-events-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: The Customer Portal API from Redo Tech, for customer portal.
  name: Redo Tech Customer Portal API
  slug: redo-tech-customer-portal-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: The Customer Subscriptions API from Redo Tech, for customer subscriptions.
  name: Redo Tech Customer Subscriptions API
  slug: redo-tech-customer-subscriptions-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: The Customers API from Redo Tech, for customers.
  name: Redo Tech Customers API
  slug: redo-tech-customers-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: The Inbound Shipments API from Redo Tech, for inbound shipments.
  name: Redo Tech Inbound Shipments API
  slug: redo-tech-inbound-shipments-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: The Inventory Items API from Redo Tech, for inventory items.
  name: Redo Tech Inventory Items API
  slug: redo-tech-inventory-items-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: The Inventory Levels API from Redo Tech, for inventory levels.
  name: Redo Tech Inventory Levels API
  slug: redo-tech-inventory-levels-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: The Invoices API from Redo Tech, for invoices.
  name: Redo Tech Invoices API
  slug: redo-tech-invoices-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: Send orders and fulfillments to Redo Marketing and order tracking. To make orders returnable, use the Returns Custom Integration endpoint instead.
  name: Redo Tech Orders API
  slug: redo-tech-orders-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: The Products API from Redo Tech, for products.
  name: Redo Tech Products API
  slug: redo-tech-products-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: The Returns API from Redo Tech, for returns.
  name: Redo Tech Returns API
  slug: redo-tech-returns-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: Push orders into Redo from a commerce platform Redo does not support directly, so shoppers can return them.
  name: Redo Tech Returns Custom Integration API
  slug: redo-tech-returns-custom-integration-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: The Storefront API from Redo Tech, for storefront.
  name: Redo Tech Storefront API
  slug: redo-tech-storefront-api
- baseURL: https://api.getredo.com/v2.2
  baseurl_source: declared
  description: The Webhooks API from Redo Tech, for webhooks.
  name: Redo Tech Webhooks API
  slug: redo-tech-webhooks-api
artifact_total: 38
asyncapis:
- description: ''
  name: Redo Tech Webhooks
  slug: redo-tech-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/redo-tech/agentic-access/redo-tech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/redo-tech-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/redo-tech/rate-limits/redo-tech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/redo-tech-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/redo-tech/plans/redo-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/redo-tech-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/redo-tech/rules/redo-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/redo-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/redo-tech/json-ld/redo-tech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/redo-tech-context.jsonld
- group: design
  href: https://artifacts.apis.io/redo-tech/vocabulary/redo-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/redo-tech-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/redo-tech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/redo-tech/asyncapi/redo-tech-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/redo-tech-webhooks.yml
- group: design
  href: https://artifacts.apis.io/redo-tech/data-model/redo-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/redo-tech-data-model.yml
- group: operate
  href: https://artifacts.apis.io/redo-tech/changelog/redo-tech-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/redo-tech-changelog.yml
- group: design
  href: https://artifacts.apis.io/redo-tech/conventions/redo-tech-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/redo-tech-conventions.yml
- group: design
  href: https://artifacts.apis.io/redo-tech/conventions/redo-tech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/redo-tech-conventions.yml
- group: auth
  href: https://artifacts.apis.io/redo-tech/security/redo-tech-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/redo-tech-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/redo-tech/errors/redo-tech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/redo-tech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/redo-tech/conformance/redo-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redo-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/redo-tech/llms/redo-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redo-tech-llms.txt
- group: other
  href: https://artifacts.apis.io/redo-tech/a2a/redo-tech-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/redo-tech-a2a.yml
- group: auth
  href: https://artifacts.apis.io/redo-tech/well-known/redo-tech-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/redo-tech-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/redo-tech/well-known/redo-tech-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/redo-tech-security.txt
- group: agent
  href: https://artifacts.apis.io/redo-tech/well-known/redo-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redo-tech-well-known.yml
- group: other
  href: https://artifacts.apis.io/redo-tech/hosts/redo-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/redo-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/redo-tech/vendors/redo-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/redo-tech-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.redo.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://redo.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://redo.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://redo.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://redo.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.redo.com/docs/mcp-server/setup
- group: docs
  title: ''
  type: Documentation
  url: https://developers.redo.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.redo.com/docs
- group: auth
  href: https://artifacts.apis.io/redo-tech/authentication/redo-tech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/redo-tech-authentication.yml
- group: auth
  href: https://artifacts.apis.io/redo-tech/security/redo-tech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/redo-tech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/redo-tech/security/redo-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redo-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redo.com
created: '2026-12-17'
description: Redo Tech provides an all-in-one ecommerce platform for returns, payments, fulfillment, and AI‑powered marketing. It helps merchants turn every return touchpoint into revenue, offering a Shopify returns app and comprehensive returns management solutions for online stores.
image: https://redo.com/og/home.png
json_schemas:
- name: Shipping method input
  property_count: 19
  slug: redo-tech-checkout-shipping-method-input-schema
- name: create-return-request.schema
  property_count: 2
  slug: redo-tech-create-return-request-schema
- name: Custom Event Request
  property_count: 7
  slug: redo-tech-custom-event-request-schema
- name: Custom Order Sync
  property_count: 22
  slug: redo-tech-custom-order-sync-schema
- name: Order
  property_count: 11
  slug: redo-tech-order-read-schema
- name: Return
  property_count: 26
  slug: redo-tech-return-read-schema
jsonld:
- class_count: 120
  name: Redo Tech Context
  property_count: 318
  slug: redo-tech-context
layout: provider
modified: '2026-12-17'
name: Redo Tech
nav: Providers
network: true
overview: 'Redo Tech publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Bundles API, Checkout A/B Tests API, Checkout Buttons API, and 17 more. Tagged areas include Company, E-Commerce, Returns, Payments, and Fulfillment.


  The Redo Tech catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Redo Tech''s developer surface includes changelog, pricing, engineering blog, getting-started guide, documentation, API reference, authentication, and 27 more developer resources.'
plans:
- name: Redo Tech Plans Pricing
  plan_count: 8
  slug: redo-tech-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: Redo Tech Rate Limits
  slug: redo-tech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Redo Tech API Rules
  rule_count: 56
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 11
  slug: redo-tech-rules
score:
  band: exemplar
  composite: 67.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 19.5
      score: 30.5
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 56.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.67
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 76.0
    developer_ergonomics: 43.6
    discoverability: 83.9
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
security:
- kind: authentication
  name: Redo Tech Authentication
  slug: redo-tech-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Redo Tech Domain Security
  slug: redo-tech-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Redo Tech Vulnerability Disclosure
  slug: redo-tech-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: redo-tech-create-and-process-return
  slug: redo-tech-create-and-process-return
  url: https://artifacts.apis.io/redo-tech/skills/redo-tech-create-and-process-return.md
- name: redo-tech-create-checkout-experience-with-shipping
  slug: redo-tech-create-checkout-experience-with-shipping
  url: https://artifacts.apis.io/redo-tech/skills/redo-tech-create-checkout-experience-with-shipping.md
- name: redo-tech-webhook-lifecycle
  slug: redo-tech-webhook-lifecycle
  url: https://artifacts.apis.io/redo-tech/skills/redo-tech-webhook-lifecycle.md
slug: redo-tech
tags:
- Company
- E-Commerce
- Returns
- Payments
- Fulfillment
- Artificial Intelligence
website: https://redo.com
---
