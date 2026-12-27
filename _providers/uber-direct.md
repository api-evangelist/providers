---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    pagination_ratio: paginated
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
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Uber Direct Agentic Access
  operation_count: 3
  slug: uber-direct-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: Uber Direct API (DaaS) for quoting, creating, tracking, and managing deliveries through the Uber courier network. Includes Direct, Organizations, Courier Pick & Pack, Refund, and Business Location Man
  name: Uber Direct API
  slug: uber-direct-api
- baseURL: https://api.uber.com/v1/customers
  baseurl_source: declared
  description: The Customers API from Uber Direct — 2 operation(s) for customers.
  name: Uber Direct Customers API
  phrasing_intents:
  - id: createDeliveryQuote
    intent: Get a quote to deliver an item
    question: How much will it cost to deliver an item from my store to a customer?
  - id: createDelivery
    intent: Create a delivery from a quote
    question: How do I turn a delivery quote into an actual delivery?
  - id: listDeliveries
    intent: List a customer's deliveries
    question: What deliveries have I created for a customer?
  phrasing_ops: 3
  slug: uber-direct-customers-api
artifact_total: 18
asyncapis:
- description: ''
  name: Uber Direct Webhooks
  slug: uber-direct-webhooks
collections:
- collection_type: open
  name: Uber Direct Customers API
  slug: open-uber-direct-customers-api
- collection_type: open
  name: Uber Direct API
  slug: open-uber-direct
common:
- group: design
  href: https://artifacts.apis.io/uber-direct/rules/uber-direct-rules.yml
  title: ''
  type: Spectral
  url: rules/uber-direct-rules.yml
- group: design
  href: https://artifacts.apis.io/uber-direct/json-ld/uber-direct-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uber-direct-context.jsonld
- group: design
  href: https://artifacts.apis.io/uber-direct/vocabulary/uber-direct-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uber-direct-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/uber-direct/asyncapi/uber-direct-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/uber-direct-webhooks.yml
- group: design
  href: https://artifacts.apis.io/uber-direct/data-model/uber-direct-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uber-direct-data-model.yml
- group: design
  href: https://artifacts.apis.io/uber-direct/conformance/uber-direct-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uber-direct-conformance.yml
- group: other
  href: https://artifacts.apis.io/uber-direct/overlays/uber-direct-customers-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/uber-direct-customers-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/uber-direct/hosts/uber-direct-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uber-direct-hosts.yml
- group: other
  href: https://artifacts.apis.io/uber-direct/vendors/uber-direct-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uber-direct-vendors.yml
- group: build
  href: https://artifacts.apis.io/uber-direct/packages/uber-direct-packages.yml
  title: ''
  type: SDKs
  url: packages/uber-direct-packages.yml
- group: build
  href: https://artifacts.apis.io/uber-direct/packages/uber-direct-packages.yml
  title: ''
  type: Packages
  url: packages/uber-direct-packages.yml
- group: other
  href: https://artifacts.apis.io/uber-direct/capabilities/uber-direct-capability-edges.yml
  title: Uber Direct Business Capability Map
  type: CapabilityMap
  url: capabilities/uber-direct-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/uber-direct/agentic-access/uber-direct-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uber-direct-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uber-direct/security/uber-direct-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uber-direct-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uber-direct/authentication/uber-direct-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uber-direct-authentication.yml
- group: auth
  href: https://artifacts.apis.io/uber-direct/scopes/uber-direct-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/uber-direct-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uber
- group: company
  title: ''
  type: Website
  url: https://www.uber.com/us/en/business/services/deliveries/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.uber.com/docs/deliveries
- group: commercial
  href: https://artifacts.apis.io/uber-direct/plans/uber-direct-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uber-direct-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uber-direct/rate-limits/uber-direct-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uber-direct-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uber-direct/finops/uber-direct-finops.yml
  title: ''
  type: FinOps
  url: finops/uber-direct-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.uber.com/us/en/marketplace/
coverage:
  checked: '2026-12-11'
  detail: Developer site serves HTML pages without a downloadable OpenAPI/Swagger spec.
  evidence:
  - status: 200
    url: https://developer.uber.com/docs/deliveries
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-08'
description: Uber Direct is Uber's last‑mile delivery‑as‑a‑service platform that enables merchants to integrate their applications with Uber’s courier network for on‑demand and scheduled deliveries. The service provides APIs for quoting, creating, tracking, and managing deliveries, as well as handling refunds, business locations, and courier pick‑and‑pack operations. It offers webhook subscriptions for delivery status, courier updates, refunds, and other events, allowing developers to automate and monitor the full delivery lifecycle through a unified API surface.
finops:
- has_sources: true
  method: generated
  name: Uber Direct Finops
  primary_unit: ''
  service_category: Logistics
  slug: uber-direct-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uber-direct.png
json_schemas:
- name: DeliveryQuoteRequest
  property_count: 13
  slug: uber-direct-delivery-quote-request
- name: DeliveryQuote
  property_count: 8
  slug: uber-direct-delivery-quote
- name: DeliveryRequest
  property_count: 8
  slug: uber-direct-delivery-request
- name: Delivery
  property_count: 12
  slug: uber-direct-delivery
jsonld:
- class_count: 4
  name: Uber Direct Context
  property_count: 31
  slug: uber-direct-context
layout: provider
modified: '2026-05-08'
name: Uber Direct
nav: Providers
network: true
overview: 'Uber Direct publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Customers API, and 1 more. Tagged areas include Logistics, Last Mile Delivery, Couriers, Fulfillment, and DaaS.


  The Uber Direct catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Uber Direct''s developer surface includes authentication, documentation, and 21 more developer resources.'
plans:
- name: Uber Direct Plans Pricing
  plan_count: 1
  slug: uber-direct-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: Uber Direct Rate Limits
  slug: uber-direct-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Uber Direct API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: uber-direct-rules
scopes:
- name: Uber Direct Scopes
  scope_count: 1
  slug: uber-direct-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.64
  coverage:
    artifact_dirs: 29
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 66.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 34.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/uber-direct/uber-direct-2026-06-20T195931.png
security:
- kind: authentication
  name: Uber Direct Authentication
  slug: uber-direct-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Uber Direct Domain Security
  slug: uber-direct-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uber-direct
tags:
- Logistics
- Last Mile Delivery
- Couriers
- Fulfillment
- DaaS
website: https://www.uber.com/us/en/business/services/deliveries/
---
