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
    pagination_ratio: na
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Routific Agentic Access
  operation_count: 6
  slug: routific-agentic-access
  summary_line: 6 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.routific.com
  baseurl_source: declared
  description: Insert new visits into an existing optimized solution.
  name: Routific Fix API
  phrasing_intents:
  - id: fixVrp
    intent: Insert new visits into an existing VRP solution
    question: How do I add new stops to an existing vehicle routing solution without re-solving everything?
  - id: fixPdp
    intent: Insert new pickup-and-delivery visits into a PDP solution
    question: How do I add new pickup-and-delivery pairs to an existing PDP solution?
  phrasing_ops: 2
  slug: routific-fix-api
- baseURL: https://api.routific.com
  baseurl_source: declared
  description: Asynchronous long-running optimization jobs.
  name: Routific Jobs API
  phrasing_intents:
  - id: getJob
    intent: Check a routing job's status
    question: Has my long-running VRP or PDP job finished?
  phrasing_ops: 1
  slug: routific-jobs-api
- baseURL: https://api.routific.com
  baseurl_source: declared
  description: Pickup and Delivery Problem — paired pickup/dropoff routing.
  name: Routific PDP API
  phrasing_intents:
  - id: solvePdpLong
    intent: Solve a pickup-and-delivery routing problem
    question: How do I route pickups and deliveries with time windows?
  phrasing_ops: 1
  slug: routific-pdp-api
- baseURL: https://api.routific.com
  baseurl_source: declared
  description: Vehicle Routing Problem — assign and order visits across a fleet.
  name: Routific VRP API
  phrasing_intents:
  - id: solveVrp
    intent: Solve a vehicle routing problem synchronously
    question: How do I get the best delivery routes for my fleet in one call?
  - id: solveVrpLong
    intent: Submit a large VRP for async processing
    question: How do I solve a VRP with more than 60 visits?
  phrasing_ops: 2
  slug: routific-vrp-api
artifact_total: 31
collections:
- collection_type: postman
  name: Routific Route Optimization Fix API
  slug: postman-routific-fix-api
- collection_type: postman
  name: Routific Route Optimization Fix Jobs API
  slug: postman-routific-jobs-api
- collection_type: postman
  name: Routific Route Optimization Fix PDP API
  slug: postman-routific-pdp-api
- collection_type: postman
  name: Routific Route Optimization Fix VRP API
  slug: postman-routific-vrp-api
- collection_type: open
  name: Routific Route Optimization Fix API
  slug: open-routific-fix-api
- collection_type: open
  name: Routific Route Optimization Fix Jobs API
  slug: open-routific-jobs-api
- collection_type: open
  name: Routific Route Optimization Fix PDP API
  slug: open-routific-pdp-api
- collection_type: open
  name: Routific Route Optimization API
  slug: open-routific-route-optimization-api
- collection_type: open
  name: Routific Route Optimization Fix VRP API
  slug: open-routific-vrp-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.routific.com/
- group: other
  href: https://artifacts.apis.io/routific/capabilities/routific-capability-edges.yml
  title: Routific Business Capability Map
  type: CapabilityMap
  url: capabilities/routific-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/routific/overview
- group: agent
  href: https://artifacts.apis.io/routific/agentic-access/routific-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/routific-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/routific/security/routific-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/routific-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/routific/authentication/routific-authentication.yml
  title: ''
  type: Authentication
  url: authentication/routific-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/routific
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/routific
- group: build
  title: Routific On GitHub
  type: GitHub
  url: https://github.com/routific
- group: start
  title: Routific Home
  type: Portal
  url: https://routific.com
- group: other
  title: Developer Portal
  type: Developer
  url: https://dev.routific.com
- group: start
  title: Developer Signup
  type: Signup
  url: https://dev.routific.com/signup
- group: docs
  title: API Documentation
  type: Documentation
  url: https://docs.routific.com
- group: docs
  title: Quickstart
  type: Documentation
  url: https://docs.routific.com/reference/getting-started
- group: design
  title: Error Codes
  type: ErrorCodes
  url: https://docs.routific.com/reference/error-codes
- group: operate
  title: Routific Status
  type: StatusPage
  url: https://status.routific.com
- group: operate
  title: Help Center
  type: Support
  url: https://help.routific.com
- group: company
  title: Routific Blog
  type: Blog
  url: https://routific.com/blog
- group: commercial
  title: Routific Pricing
  type: Pricing
  url: https://routific.com/pricing
- group: docs
  title: Routific Academy
  type: Documentation
  url: https://academy.routific.com
- group: operate
  title: Support Email
  type: Support
  url: mailto:support@routific.com
- group: commercial
  href: https://artifacts.apis.io/routific/plans/routific-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/routific-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/routific/rate-limits/routific-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/routific-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/routific/finops/routific-finops.yml
  title: ''
  type: FinOps
  url: finops/routific-finops.yml
- group: design
  href: https://artifacts.apis.io/routific/vocabulary/routific-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/routific-vocabulary.yml
created: '2026-05-25'
description: Routific is a Vancouver-based delivery management and route optimization software provider. Its platform combines smart route optimization, dispatch and live tracking, a driver mobile app, customer delivery notifications with real-time tracking, and proof of delivery. The standalone Route Optimization API exposes the same engine — solving Vehicle Routing Problems (VRP) and Pickup-and-Delivery Problems (PDP) — to SaaS integrators and channel partners. Routific has optimized over 191 million deliveries for more than 1,000 businesses since founding.
examples:
- key_count: 2
  name: Routific Fix Vrp Example
  slug: routific-fix-vrp-example
- key_count: 2
  name: Routific Solve Vrp Example
  slug: routific-solve-vrp-example
- key_count: 2
  name: Routific Solve Vrp Long Example
  slug: routific-solve-vrp-long-example
finops:
- has_sources: true
  method: derived
  name: Routific Finops
  primary_unit: order
  service_category: ''
  slug: routific-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/routific.png
json_schemas:
- name: Routific Optimization Job
  property_count: 5
  slug: routific-job
- name: Routific Solution
  property_count: 12
  slug: routific-solution
- name: Routific Vehicle
  property_count: 7
  slug: routific-vehicle
- name: Routific Visit
  property_count: 7
  slug: routific-visit
json_structures:
- name: Routific Vrp Structure
  property_count: 3
  slug: routific-vrp-structure
jsonld:
- class_count: 53
  name: Routific Context
  property_count: 0
  slug: routific-context
layout: provider
modified: '2026-05-25'
name: Routific
nav: Providers
network: true
overview: 'Routific publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Fix API, Jobs API, PDP API, and 1 more. Tagged areas include Route Optimization, VRP, Pickup and Delivery, Logistics, and Last Mile Delivery.


  The Routific catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Routific''s developer surface includes authentication, GitHub presence, developer portal, signup flow, documentation, support, engineering blog, and 18 more developer resources.'
plans:
- name: Routific Plans Pricing
  plan_count: 10
  slug: routific-plans-pricing
- name: Routific Price Estimates
  plan_count: 0
  slug: routific-price-estimates
random_paper: 29
rate_limits:
- limit_count: 1
  name: Routific Rate Limits
  slug: routific-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Routific — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: routific-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Routific API Rules
  rule_count: 4
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 3
  slug: routific-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.73
  coverage:
    artifact_dirs: 28
    catalog_earned: 80.0
    catalog_earned_first_party: 12.0
    catalog_gap: 35.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 27.3
    contract_quality: 75.7
    developer_ergonomics: 38.4
    discoverability: 73.2
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 49.7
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
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/routific/routific-2026-06-20T193228.png
security:
- kind: authentication
  name: Routific Authentication
  slug: routific-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Routific Domain Security
  slug: routific-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: routific
tags:
- Route Optimization
- VRP
- Pickup and Delivery
- Logistics
- Last Mile Delivery
- Delivery
- Fleet Management
- Dispatch
- Delivery Management
website: https://www.routific.com/
---
