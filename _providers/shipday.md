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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Shipday Agentic Access
  operation_count: 11
  slug: shipday-agentic-access
  summary_line: 11 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.shipday.com
  baseurl_source: declared
  description: The Assignment API from Shipday — 2 operation(s) for assignment.
  name: Shipday Assignment API
  phrasing_intents:
  - id: assignOrderToCarrier
    intent: Assign an order to a driver
    question: How do I assign a delivery order to a specific driver?
  - id: unassignOrder
    intent: Unassign an order from a driver
    question: How do I take a driver off an order?
  phrasing_ops: 2
  slug: shipday-assignment-api
- baseURL: https://api.shipday.com
  baseurl_source: declared
  description: The Drivers API from Shipday — 2 operation(s) for drivers.
  name: Shipday Drivers API
  phrasing_intents:
  - id: retrieveCarriers
    intent: List the account's drivers
    question: Which drivers are on my account?
  - id: addCarrier
    intent: Add a driver to the account
    question: How do I add a new driver to my account?
  - id: deleteCarrier
    intent: Remove a driver from the account
    question: How do I remove a driver from my account?
  phrasing_ops: 3
  slug: shipday-drivers-api
- baseURL: https://api.shipday.com
  baseurl_source: declared
  description: The On-Demand Delivery API from Shipday — 2 operation(s) for on-demand delivery.
  name: Shipday On-Demand Delivery API
  phrasing_intents:
  - id: checkOnDemandAvailability
    intent: Check on-demand delivery availability
    question: Which third-party delivery providers can deliver my order and how much will it cost?
  - id: assignOnDemand
    intent: Assign an order to an on-demand provider
    question: How do I send an order to a third-party delivery provider like Uber or DoorDash?
  phrasing_ops: 2
  slug: shipday-on-demand-delivery-api
- baseURL: https://api.shipday.com
  baseurl_source: declared
  description: The Orders API from Shipday — 3 operation(s) for orders.
  name: Shipday Orders API
  phrasing_intents:
  - id: retrieveActiveOrders
    intent: List active delivery orders
    question: Which delivery orders are still active on my account?
  - id: insertOrder
    intent: Place a delivery order
    question: How do I place a new delivery order for a restaurant?
  - id: editOrder
    intent: Edit an existing order
    question: Can I change the delivery address on an order I already placed?
  - id: deleteOrder
    intent: Delete an order
    question: How do I cancel an order I placed by mistake?
  phrasing_ops: 4
  slug: shipday-orders-api
artifact_total: 16
collections:
- collection_type: open
  name: Shipday Assignment API
  slug: open-shipday-assignment-api
- collection_type: open
  name: Shipday Assignment Drivers API
  slug: open-shipday-drivers-api
- collection_type: open
  name: Shipday Assignment On-Demand Delivery API
  slug: open-shipday-on-demand-delivery-api
- collection_type: open
  name: Shipday Assignment Orders API
  slug: open-shipday-orders-api
- collection_type: open
  name: Shipday API
  slug: open-shipday
common:
- group: other
  href: https://artifacts.apis.io/shipday/capabilities/shipday-capability-edges.yml
  title: Shipday Business Capability Map
  type: CapabilityMap
  url: capabilities/shipday-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shipday/agentic-access/shipday-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shipday-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shipday/security/shipday-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipday-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shipday/authentication/shipday-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shipday-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shipday
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shipday
- group: company
  title: ''
  type: Website
  url: https://www.shipday.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shipday.com
- group: commercial
  href: https://artifacts.apis.io/shipday/plans/shipday-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shipday-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shipday/rate-limits/shipday-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shipday-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shipday/finops/shipday-finops.yml
  title: ''
  type: FinOps
  url: finops/shipday-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.shipday.com/blog
created: '2026-06-21'
description: Shipday is a local delivery management platform for restaurants, retailers, and on-demand businesses. Its REST API lets you create and track delivery and pickup orders, manage drivers (carriers), assign orders to your own fleet, and tap a network of on-demand delivery providers (Uber, DoorDash) for last-mile fulfillment, with webhooks for real-time order and driver-location updates.
finops:
- has_sources: true
  method: generated
  name: Shipday Finops
  primary_unit: ''
  service_category: Logistics and Delivery Management
  slug: shipday-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shipday.png
layout: provider
modified: '2026-06-21'
name: Shipday
nav: Providers
network: true
overview: 'Shipday publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Assignment API, Drivers API, On-Demand Delivery API, and 1 more. Tagged areas include Delivery, Logistics, Last Mile Delivery, Local Delivery, and Dispatch.


  The Shipday catalog on APIs.io includes 1 Spectral governance ruleset.


  Shipday''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Shipday Plans Pricing
  plan_count: 5
  slug: shipday-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Shipday Rate Limits
  slug: shipday-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Shipday API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: shipday-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.91
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.5
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 28.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shipday/shipday-2026-09-02T155214.png
security:
- kind: authentication
  name: Shipday Authentication
  slug: shipday-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Shipday Domain Security
  slug: shipday-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shipday
tags:
- Delivery
- Logistics
- Last Mile Delivery
- Local Delivery
- Dispatch
website: https://www.shipday.com
---
