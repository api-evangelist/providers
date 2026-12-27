---
access_model:
  confidence: medium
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
  trial: false
  try_now: true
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: ChargeDesk Agentic Access
  operation_count: 31
  slug: chargedesk-agentic-access
  summary_line: 31 operations · 19 acting
api_count: 1
apis:
- description: RESTful API for managing charges, customers, subscriptions, products, and webhooks across multiple payment gateways. Supports creating and capturing charges, processing refunds, cancelling subscriptio
  name: ChargeDesk REST API
  slug: chargedesk-rest-api
- baseURL: https://api.chargedesk.com/v1
  baseurl_source: declared
  description: Manage charge records across payment gateways
  name: ChargeDesk Charges API
  slug: chargedesk-charges-api
- baseURL: https://api.chargedesk.com/v1
  baseurl_source: declared
  description: Manage customer billing records
  name: ChargeDesk Customers API
  slug: chargedesk-customers-api
- baseURL: https://api.chargedesk.com/v1
  baseurl_source: declared
  description: Live payment processing operations
  name: ChargeDesk Gateway API
  slug: chargedesk-gateway-api
- baseURL: https://api.chargedesk.com/v1
  baseurl_source: declared
  description: Manage products and pricing plans
  name: ChargeDesk Products API
  slug: chargedesk-products-api
- baseURL: https://api.chargedesk.com/v1
  baseurl_source: declared
  description: Manage recurring subscriptions
  name: ChargeDesk Subscriptions API
  slug: chargedesk-subscriptions-api
- baseURL: https://api.chargedesk.com/v1
  baseurl_source: declared
  description: Manage webhook configurations
  name: ChargeDesk Webhooks API
  slug: chargedesk-webhooks-api
artifact_total: 32
collections:
- collection_type: open
  name: ChargeDesk REST Charges API
  slug: open-chargedesk-charges-api
- collection_type: open
  name: ChargeDesk REST Charges Customers API
  slug: open-chargedesk-customers-api
- collection_type: open
  name: ChargeDesk REST Charges Gateway API
  slug: open-chargedesk-gateway-api
- collection_type: open
  name: ChargeDesk REST Charges Products API
  slug: open-chargedesk-products-api
- collection_type: open
  name: ChargeDesk REST Charges Subscriptions API
  slug: open-chargedesk-subscriptions-api
- collection_type: open
  name: ChargeDesk REST Charges Webhooks API
  slug: open-chargedesk-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/chargedesk/capabilities/chargedesk-capability-edges.yml
  title: ChargeDesk Business Capability Map
  type: CapabilityMap
  url: capabilities/chargedesk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/chargedesk/agentic-access/chargedesk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chargedesk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chargedesk/security/chargedesk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chargedesk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chargedesk/security/chargedesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chargedesk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chargedesk/authentication/chargedesk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chargedesk-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://chargedesk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://chargedesk.com/api-docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/ChargeDesk
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chargedesk
- group: company
  title: ''
  type: Blog
  url: https://chargedesk.com/help/general/whats-new
- group: commercial
  title: ''
  type: Pricing
  url: https://chargedesk.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chargedesk.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/chargedesk
- group: commercial
  href: https://artifacts.apis.io/chargedesk/plans/chargedesk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chargedesk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chargedesk/rate-limits/chargedesk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chargedesk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chargedesk/finops/chargedesk-finops.yml
  title: ''
  type: FinOps
  url: finops/chargedesk-finops.yml
created: '2026-06-13'
description: ChargeDesk is a payment management portal providing a REST API for creating and managing charges, subscriptions, refunds, and customer billing across Stripe, Braintree, PayPal, Authorize.Net, WooCommerce, Shopify, Square, GoCardless, and 14+ other payment gateways. It integrates directly with helpdesk platforms including Zendesk, Freshdesk, Intercom, HubSpot, Help Scout, and Front, enabling support teams to handle billing operations without leaving their customer support workflow.
examples:
- key_count: 4
  name: Create Charge
  slug: create-charge
- key_count: 4
  name: Gateway Create Charge
  slug: gateway-create-charge
- key_count: 4
  name: Gateway Create Subscription
  slug: gateway-create-subscription
- key_count: 4
  name: Gateway Refund Charge
  slug: gateway-refund-charge
- key_count: 4
  name: Gateway Request Payment
  slug: gateway-request-payment
- key_count: 4
  name: List Charges
  slug: list-charges
finops:
- has_sources: false
  method: generated
  name: ChargeDesk Finops
  primary_unit: ''
  service_category: ''
  slug: chargedesk-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chargedesk.png
json_schemas:
- name: Charge
  property_count: 16
  slug: charge
- name: Customer
  property_count: 17
  slug: customer
- name: Product
  property_count: 13
  slug: product
- name: Subscription
  property_count: 16
  slug: subscription
jsonld:
- class_count: 2
  name: Chargedesk Context
  property_count: 52
  slug: chargedesk-context
layout: provider
modified: '2026-06-13'
name: ChargeDesk
nav: Providers
network: true
overview: 'ChargeDesk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Charges API, Customers API, Gateway API, and 4 more. Tagged areas include Payments, Billing, Subscription, Charges, and Refunds.


  The ChargeDesk catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ChargeDesk''s developer surface includes authentication, documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: ChargeDesk Plans Pricing
  plan_count: 4
  slug: chargedesk-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: ChargeDesk Rate Limits
  slug: chargedesk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ChargeDesk — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: chargedesk-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 19.5
      score: 22.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.71
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 63.3
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 34.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chargedesk/chargedesk-2026-06-20T174221.png
security:
- kind: authentication
  name: ChargeDesk Authentication
  slug: chargedesk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ChargeDesk Domain Security
  slug: chargedesk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ChargeDesk Vulnerability Disclosure
  slug: chargedesk-vulnerability-disclosure
  summary_line: no policy recorded
slug: chargedesk
tags:
- Payments
- Billing
- Subscription
- Charges
- Refunds
- Customer Management
- Payment Gateway
- Helpdesk Integration
- REST API
website: https://chargedesk.com/
---
