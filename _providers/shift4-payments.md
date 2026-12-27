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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Shift4 Payments Agentic Access
  operation_count: 54
  slug: shift4-payments-agentic-access
  summary_line: 54 operations · 26 acting
api_count: 1
apis:
- description: Shift4 Checkout provides a drop-in, frictionless checkout overlay that can be added to a website with copy-paste integration for fast and secure payment acceptance.
  name: Shift4 Checkout
  slug: shift4-checkout
- description: The Shift4 JavaScript library provides secure, customizable HTML/CSS components for building on-page payment forms and multi-step checkout pages.
  name: Shift4 JavaScript Library
  slug: shift4-js
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: Manage blacklist rules for fraud prevention.
  name: Shift4 Payments Blacklist API
  slug: shift4-payments-blacklist-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: Manage saved cards on customer records.
  name: Shift4 Payments Cards API
  slug: shift4-payments-cards-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: Create, retrieve, update, capture, and list charges.
  name: Shift4 Payments Charges API
  slug: shift4-payments-charges-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: Create hosted checkout sessions for drop-in payment acceptance.
  name: Shift4 Payments Checkout Sessions API
  slug: shift4-payments-checkout-sessions-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: Send funds (credits) to recipients.
  name: Shift4 Payments Credits API
  slug: shift4-payments-credits-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: Create, retrieve, update, delete, and list customers.
  name: Shift4 Payments Customers API
  slug: shift4-payments-customers-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: Retrieve and respond to chargeback disputes.
  name: Shift4 Payments Disputes API
  slug: shift4-payments-disputes-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: Retrieve event records that drive webhooks.
  name: Shift4 Payments Events API
  slug: shift4-payments-events-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: Upload files such as dispute evidence.
  name: Shift4 Payments File Uploads API
  slug: shift4-payments-file-uploads-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: Retrieve early-warning fraud notifications.
  name: Shift4 Payments Fraud Warnings API
  slug: shift4-payments-fraud-warnings-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: Create and retrieve hosted payment links.
  name: Shift4 Payments Payment Links API
  slug: shift4-payments-payment-links-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: Create and retrieve alternative payment methods (Apple Pay, Google Pay, 3D Secure, etc.).
  name: Shift4 Payments Payment Methods API
  slug: shift4-payments-payment-methods-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: Retrieve scheduled and historical payouts to bank accounts.
  name: Shift4 Payments Payouts API
  slug: shift4-payments-payouts-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: Define recurring billing plans used by subscriptions.
  name: Shift4 Payments Plans API
  slug: shift4-payments-plans-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: Refund charges and manage refund records.
  name: Shift4 Payments Refunds API
  slug: shift4-payments-refunds-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: Create and manage recurring subscriptions for customers.
  name: Shift4 Payments Subscriptions API
  slug: shift4-payments-subscriptions-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: Tokenize card data for safe transmission.
  name: Shift4 Payments Tokens API
  slug: shift4-payments-tokens-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: Register and manage webhook endpoints.
  name: Shift4 Payments Webhook Endpoints API
  slug: shift4-payments-webhook-endpoints-api
artifact_total: 67
collections:
- collection_type: open
  name: Shift4 Payments API
  slug: open-shift4-api
- collection_type: open
  name: Shift4 Payments Blacklist API
  slug: open-shift4-payments-blacklist-api
- collection_type: open
  name: Shift4 Payments Blacklist Cards API
  slug: open-shift4-payments-cards-api
- collection_type: open
  name: Shift4 Payments Blacklist Charges API
  slug: open-shift4-payments-charges-api
- collection_type: open
  name: Shift4 Payments Blacklist Checkout Sessions API
  slug: open-shift4-payments-checkout-sessions-api
- collection_type: open
  name: Shift4 Payments Blacklist Credits API
  slug: open-shift4-payments-credits-api
- collection_type: open
  name: Shift4 Payments Blacklist Customers API
  slug: open-shift4-payments-customers-api
- collection_type: open
  name: Shift4 Payments Blacklist Disputes API
  slug: open-shift4-payments-disputes-api
- collection_type: open
  name: Shift4 Payments Blacklist Events API
  slug: open-shift4-payments-events-api
- collection_type: open
  name: Shift4 Payments Blacklist File Uploads API
  slug: open-shift4-payments-file-uploads-api
- collection_type: open
  name: Shift4 Payments Blacklist Fraud Warnings API
  slug: open-shift4-payments-fraud-warnings-api
- collection_type: open
  name: Shift4 Payments Blacklist Payment Links API
  slug: open-shift4-payments-payment-links-api
- collection_type: open
  name: Shift4 Payments Blacklist Payment Methods API
  slug: open-shift4-payments-payment-methods-api
- collection_type: open
  name: Shift4 Payments Blacklist Payouts API
  slug: open-shift4-payments-payouts-api
- collection_type: open
  name: Shift4 Payments Blacklist Plans API
  slug: open-shift4-payments-plans-api
- collection_type: open
  name: Shift4 Payments Blacklist Refunds API
  slug: open-shift4-payments-refunds-api
- collection_type: open
  name: Shift4 Payments Blacklist Subscriptions API
  slug: open-shift4-payments-subscriptions-api
- collection_type: open
  name: Shift4 Payments Blacklist Tokens API
  slug: open-shift4-payments-tokens-api
- collection_type: open
  name: Shift4 Payments Blacklist Webhook Endpoints API
  slug: open-shift4-payments-webhook-endpoints-api
common:
- group: commercial
  href: https://artifacts.apis.io/shift4-payments/plans/shift4-payments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shift4-payments-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shift4-payments/rate-limits/shift4-payments-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shift4-payments-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shift4-payments/finops/shift4-payments-finops.yml
  title: ''
  type: FinOps
  url: finops/shift4-payments-finops.yml
- group: other
  href: https://artifacts.apis.io/shift4-payments/capabilities/shift4-payments-capability-edges.yml
  title: Shift4 Payments Business Capability Map
  type: CapabilityMap
  url: capabilities/shift4-payments-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shift4-payments/agentic-access/shift4-payments-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shift4-payments-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shift4-payments/security/shift4-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shift4-payments-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shift4-payments/authentication/shift4-payments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shift4-payments-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shift4
- group: company
  title: ''
  type: Website
  url: https://www.shift4.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.shift4.com
- group: docs
  title: ''
  type: Documentation
  url: https://dev.shift4.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://dev.shift4.com/docs/api
- group: build
  title: ''
  type: CodeExamples
  url: https://dev.shift4.com/examples
- group: operate
  title: ''
  type: Support
  url: https://dev.shift4.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shift4developer
- group: build
  title: WooCommerce Plugin
  type: Integrations
  url: https://github.com/shift4developer/shift4-woocommerce
- group: build
  title: Salesforce B2C Commerce Cartridge
  type: Integrations
  url: https://github.com/shift4developer/shift4-salesforce-b2c
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/shift4-payments/main/vocabulary/shift4-payments-vocabulary.yml
created: '2026-05-04'
description: Shift4 Payments is a leading integrated payments and commerce technology provider and a Fortune 1000 company. The company processes payments for hospitality, retail, gaming, sports, e-commerce, and other verticals, offering checkout flows, custom payment forms, hosted UI components, and a developer API that supports global payment methods, subscriptions, fraud prevention, and 3D Secure. Developers integrate Shift4 through a REST API, JavaScript library, webhooks, and a sandbox testing environment.
examples:
- key_count: 3
  name: Shift4 Api Create Charge Example
  slug: shift4-api-create-charge-example
- key_count: 3
  name: Shift4 Api Create Checkout Session Example
  slug: shift4-api-create-checkout-session-example
- key_count: 3
  name: Shift4 Api Create Customer Example
  slug: shift4-api-create-customer-example
- key_count: 3
  name: Shift4 Api Create Refund Example
  slug: shift4-api-create-refund-example
- key_count: 3
  name: Shift4 Api Create Subscription Example
  slug: shift4-api-create-subscription-example
- key_count: 3
  name: Shift4 Api Create Token Example
  slug: shift4-api-create-token-example
- key_count: 3
  name: Shift4 Api List Events Example
  slug: shift4-api-list-events-example
finops:
- has_sources: false
  method: generated
  name: Shift4 Payments Finops
  primary_unit: ''
  service_category: API
  slug: shift4-payments-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shift4-payments.png
json_schemas:
- name: Shift4 Card
  property_count: 15
  slug: shift4-card
- name: Shift4 Charge
  property_count: 19
  slug: shift4-charge
- name: Shift4 Checkout Session
  property_count: 18
  slug: shift4-checkout-session
- name: Shift4 Customer
  property_count: 8
  slug: shift4-customer
- name: Shift4 Event
  property_count: 5
  slug: shift4-event
- name: Shift4 Plan
  property_count: 13
  slug: shift4-plan
- name: Shift4 Refund
  property_count: 8
  slug: shift4-refund
- name: Shift4 Subscription
  property_count: 18
  slug: shift4-subscription
- name: Shift4 Token
  property_count: 11
  slug: shift4-token
json_structures:
- name: Shift4 Charge Structure
  property_count: 19
  slug: shift4-charge-structure
- name: Shift4 Customer Structure
  property_count: 8
  slug: shift4-customer-structure
- name: Shift4 Subscription Structure
  property_count: 17
  slug: shift4-subscription-structure
jsonld:
- class_count: 0
  name: Shift4 Payments Context
  property_count: 9
  slug: shift4-payments-context
layout: provider
modified: '2026-05-19'
name: Shift4 Payments
nav: Providers
network: true
overview: 'Shift4 Payments publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Blacklist API, Cards API, Charges API, and 17 more. Tagged areas include Payments, Fintech, Commerce, and Checkout.


  The Shift4 Payments catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Shift4 Payments'' developer surface includes authentication, documentation, API reference, code examples, support, and 13 more developer resources.'
plans:
- name: Shift4 Payments Plans Pricing
  plan_count: 1
  slug: shift4-payments-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: Shift4 Payments Rate Limits
  slug: shift4-payments-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Shift4 Payments — shift4 api rules
  rule_count: 15
  severity_counts:
    error: 3
    hint: 3
    info: 0
    warn: 9
  slug: shift4-api-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Shift4 Payments — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: shift4-payments-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.99
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 64.6
    developer_ergonomics: 60.5
    discoverability: 42.9
    operational_transparency: 9.5
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shift4-payments/shift4-payments-2026-06-20T193806.png
security:
- kind: authentication
  name: Shift4 Payments Authentication
  slug: shift4-payments-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Shift4 Payments Domain Security
  slug: shift4-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shift4-payments
tags:
- Payments
- Fintech
- Commerce
- Checkout
website: https://www.shift4.com
---
