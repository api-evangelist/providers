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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Easyship Agentic Access
  operation_count: 19
  slug: easyship-agentic-access
  summary_line: 19 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.easyship.com
  baseurl_source: declared
  description: The Addresses API from Easyship — 2 operation(s) for addresses.
  name: Easyship Addresses API
  phrasing_intents:
  - id: createAddress
    intent: Save a shipping address
    question: How do I save a new shipping address?
  - id: listAddresses
    intent: List saved addresses
    question: Which addresses have I saved for shipping?
  - id: getAddress
    intent: Show a saved address
    question: What details are saved for one address?
  - id: updateAddress
    intent: Update a saved address
    question: Can I change the phone number on an existing address?
  phrasing_ops: 4
  slug: easyship-addresses-api
- baseURL: https://api.easyship.com
  baseurl_source: declared
  description: The Labels API from Easyship — 1 operation(s) for labels.
  name: Easyship Labels API
  phrasing_intents:
  - id: createLabels
    intent: Create shipping labels for shipments
    question: How do I print shipping labels for my shipments?
  phrasing_ops: 1
  slug: easyship-labels-api
- baseURL: https://api.easyship.com
  baseurl_source: declared
  description: The Pickups API from Easyship — 1 operation(s) for pickups.
  name: Easyship Pickups API
  phrasing_intents:
  - id: createPickup
    intent: Schedule a pickup
    question: How do I schedule a pickup for my shipments?
  - id: listPickups
    intent: List scheduled pickups
    question: Which shipping pickups are scheduled for my account?
  phrasing_ops: 2
  slug: easyship-pickups-api
- baseURL: https://api.easyship.com
  baseurl_source: declared
  description: The Rates API from Easyship — 1 operation(s) for rates.
  name: Easyship Rates API
  phrasing_intents:
  - id: getRates
    intent: Get shipping rate quotes
    question: Which carriers and rates can I offer for a package?
  phrasing_ops: 1
  slug: easyship-rates-api
- baseURL: https://api.easyship.com
  baseurl_source: declared
  description: The Shipments API from Easyship — 3 operation(s) for shipments.
  name: Easyship Shipments API
  phrasing_intents:
  - id: createShipment
    intent: Create a shipment
    question: How do I create a new shipment?
  - id: listShipments
    intent: List my shipments
    question: Which shipments have I created?
  - id: getShipment
    intent: Show a shipment
    question: What are the details of one shipment?
  - id: updateShipment
    intent: Update a shipment
    question: Can I change the details of an existing shipment?
  - id: deleteShipment
    intent: Delete a shipment
    question: Can I delete a shipment I no longer need?
  - id: cancelShipment
    intent: Cancel a shipment
    question: How do I cancel a shipment before it ships?
  phrasing_ops: 6
  slug: easyship-shipments-api
- baseURL: https://api.easyship.com
  baseurl_source: declared
  description: The Trackings API from Easyship — 2 operation(s) for trackings.
  name: Easyship Trackings API
  phrasing_intents:
  - id: createTracking
    intent: Add a tracking number
    question: How do I add a tracking number for a shipment?
  - id: listTrackings
    intent: List tracking numbers
    question: Which tracking numbers have I added to Easyship?
  - id: getTracking
    intent: Look up a tracking number
    question: Where is a specific tracking number?
  phrasing_ops: 3
  slug: easyship-trackings-api
- baseURL: https://api.easyship.com
  baseurl_source: declared
  description: The Webhooks API from Easyship — 1 operation(s) for webhooks.
  name: Easyship Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register a webhook URL
    question: How do I get Easyship to send shipping events to my own URL?
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are registered on my account?
  phrasing_ops: 2
  slug: easyship-webhooks-api
artifact_total: 33
collections:
- collection_type: open
  name: Easyship Addresses API
  slug: open-easyship-addresses-api
- collection_type: open
  name: Easyship Addresses Labels API
  slug: open-easyship-labels-api
- collection_type: open
  name: Easyship Addresses Pickups API
  slug: open-easyship-pickups-api
- collection_type: open
  name: Easyship Addresses Rates API
  slug: open-easyship-rates-api
- collection_type: open
  name: Easyship Addresses Shipments API
  slug: open-easyship-shipments-api
- collection_type: open
  name: Easyship Addresses Trackings API
  slug: open-easyship-trackings-api
- collection_type: open
  name: Easyship Addresses Webhooks API
  slug: open-easyship-webhooks-api
- collection_type: open
  name: Easyship API
  slug: open-easyship
common:
- group: commercial
  href: https://artifacts.apis.io/easyship/plans/easyship-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/easyship-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/easyship/rate-limits/easyship-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/easyship-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/easyship/finops/easyship-finops.yml
  title: ''
  type: FinOps
  url: finops/easyship-finops.yml
- group: other
  href: https://artifacts.apis.io/easyship/capabilities/easyship-capability-edges.yml
  title: Easyship Business Capability Map
  type: CapabilityMap
  url: capabilities/easyship-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/easyship/agentic-access/easyship-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/easyship-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/easyship/security/easyship-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/easyship-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/easyship/security/easyship-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easyship-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/easyship/authentication/easyship-authentication.yml
  title: ''
  type: Authentication
  url: authentication/easyship-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/easyship
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/easyship
- group: company
  title: ''
  type: Website
  url: https://www.easyship.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.easyship.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.easyship.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.easyship.com/login
- group: operate
  title: ''
  type: Support
  url: https://support.easyship.com/
- group: company
  title: ''
  type: Blog
  url: https://www.easyship.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.easyship.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.easyship.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.easyship.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/easyship/easyship-mcp-plugin
created: '2025-03-01'
description: Easyship is a comprehensive all-in-one shipping platform headquartered in Hong Kong that provides e-commerce businesses with a one-stop solution for their shipping needs. From comparing rates and services across 250+ couriers to managing orders, generating labels, scheduling pickups, calculating duties and taxes, and tracking shipments, Easyship streamlines cross-border and domestic logistics for businesses of all sizes. The Easyship REST API exposes the same shipping engine that powers the Easyship dashboard and platform integrations to developers building custom commerce, fulfillment, and logistics workflows.
examples:
- key_count: 4
  name: Easyship Create Label Example
  slug: easyship-create-label-example
- key_count: 4
  name: Easyship Get Rates Example
  slug: easyship-get-rates-example
finops:
- has_sources: false
  method: generated
  name: Easyship Finops
  primary_unit: request
  service_category: API
  slug: easyship-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/easyship.png
json_schemas:
- name: Easyship Label
  property_count: 10
  slug: easyship-label
- name: Easyship Rate
  property_count: 10
  slug: easyship-rate
- name: Easyship Shipment
  property_count: 8
  slug: easyship-shipment
- name: Easyship Tracking
  property_count: 7
  slug: easyship-tracking
- name: Easyship Webhook
  property_count: 6
  slug: easyship-webhook
json_structures:
- name: Easyship Structure
  property_count: 0
  slug: easyship-structure
jsonld:
- class_count: 37
  name: Easyship Context
  property_count: 22
  slug: easyship-context
layout: provider
modified: '2026-05-25'
name: Easyship
nav: Providers
network: true
overview: 'Easyship publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Addresses API, Labels API, Pickups API, and 4 more. Tagged areas include Shipping, Logistics, E-Commerce, Fulfillment, and Cross-Border.


  The Easyship catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Easyship''s developer surface includes authentication, pricing, signup flow, support, engineering blog, and 15 more developer resources.'
plans:
- name: Easyship Plans Pricing
  plan_count: 3
  slug: easyship-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: Easyship Rate Limits
  slug: easyship-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Easyship — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: easyship-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Easyship API Rules
  rule_count: 14
  severity_counts:
    error: 4
    hint: 0
    info: 3
    warn: 7
  slug: easyship-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.87
  coverage:
    artifact_dirs: 26
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 71.4
    developer_ergonomics: 51.6
    discoverability: 73.2
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/easyship/easyship-2026-06-20T180405.png
security:
- kind: authentication
  name: Easyship Authentication
  slug: easyship-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Easyship Domain Security
  slug: easyship-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Easyship Vulnerability Disclosure
  slug: easyship-vulnerability-disclosure
  summary_line: security.txt
slug: easyship
tags:
- Shipping
- Logistics
- E-Commerce
- Fulfillment
- Cross-Border
website: https://www.easyship.com/
---
