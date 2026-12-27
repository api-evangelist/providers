---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
api_count: 7
apis:
- baseURL: https://api.nextbillion.io
  baseurl_source: declared
  description: The Directions API from NextBillion.ai — 1 operation(s) for directions.
  name: NextBillion.ai Directions API
  phrasing_intents:
  - id: get_directions_json
    intent: Get flexible directions over HTTP GET
    question: How do I get flexible directions with a GET request?
  - id: post_directions_json
    intent: Get flexible directions
    question: Can I get flexible routing directions with turn-by-turn instructions?
  phrasing_ops: 2
  slug: nextbillion-ai-directions-api
- baseURL: https://api.nextbillion.io
  baseurl_source: declared
  description: The Distancematrix API from NextBillion.ai — 1 operation(s) for distancematrix.
  name: NextBillion.ai Distancematrix API
  phrasing_intents:
  - id: get_distancematrix_json
    intent: Get a distance matrix synchronously
    question: How do I get travel times and distances between a set of locations in one call?
  - id: post_distancematrix_json
    intent: Post a distance matrix request
    question: Can I send a distance matrix request in a POST body instead of query parameters?
  phrasing_ops: 2
  slug: nextbillion-ai-distancematrix-api
- baseURL: https://api.nextbillion.io
  baseurl_source: declared
  description: The Hos API from NextBillion.ai — 1 operation(s) for hos.
  name: NextBillion.ai Hos API
  phrasing_intents:
  - id: post_hos_trip_plan
    intent: Plan a heavy-vehicle trip
    question: How do I plan a long-haul trucking trip?
  phrasing_ops: 1
  slug: nextbillion-ai-hos-api
- baseURL: https://api.nextbillion.io
  baseurl_source: declared
  description: The Isochrone API from NextBillion.ai — 1 operation(s) for isochrone.
  name: NextBillion.ai Isochrone API
  phrasing_intents:
  - id: get_isochrone_json
    intent: Get an isochrone as JSON
    question: Can I get an isochrone as JSON instead of GeoJSON?
  phrasing_ops: 1
  slug: nextbillion-ai-isochrone-api
- baseURL: https://api.nextbillion.io
  baseurl_source: declared
  description: The Mdm API from NextBillion.ai — 2 operation(s) for mdm.
  name: NextBillion.ai Mdm API
  phrasing_intents:
  - id: post_mdm_create
    intent: Submit a distance matrix task
    question: How do I request a distance matrix for a batch of locations?
  - id: get_mdm_status
    intent: Get a distance matrix result link
    question: Where do I get the result of a distance matrix task I submitted?
  phrasing_ops: 2
  slug: nextbillion-ai-mdm-api
- baseURL: https://api.nextbillion.io
  baseurl_source: declared
  description: The Navigation API from NextBillion.ai — 2 operation(s) for navigation.
  name: NextBillion.ai Navigation API
  phrasing_intents:
  - id: get_navigation
    intent: Get a route between two points
    question: How do I get a driving route from a start to an end point?
  - id: post_navigation
    intent: Post a route request in flexible mode
    question: Is there a flexible POST endpoint for route requests?
  - id: get_navigation_json
    intent: Get a route as JSON
    question: Can I get a route back as JSON with waypoints?
  - id: post_navigation_json
    intent: Post a route request as JSON
    question: Is there a JSON route endpoint that takes the request body?
  phrasing_ops: 4
  slug: nextbillion-ai-navigation-api
- baseURL: https://api.nextbillion.io
  baseurl_source: declared
  description: The Optimization API from NextBillion.ai — 5 operation(s) for optimization.
  name: NextBillion.ai Optimization API
  phrasing_intents:
  - id: post_optimization_driver_assignment_v1
    intent: Assign drivers to deliveries synchronously
    question: How do I assign drivers to deliveries in real time?
  - id: get_optimization_driver_assignment_v1_async
    intent: Get an asynchronous driver assignment solution
    question: Where do I fetch the driver assignment solution after submitting an async request?
  - id: post_optimization_driver_assignment_v1_async
    intent: Submit an async request for driver assignment
    question: How do I request driver assignment without waiting for the result?
  - id: post_optimization_re_optimization
    intent: Re-optimize an existing solution
    question: Can I re-optimize a delivery solution after new constraints?
  - id: post_optimization_v2
    intent: Build an optimization request
    question: How do I build a new optimization request?
  - id: get_optimization_v2_result
    intent: Retrieve an optimization solution
    question: Where do I fetch the optimized solution once it's ready?
  phrasing_ops: 6
  slug: nextbillion-ai-optimization-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/nextbillion-ai/capabilities/nextbillion-ai-capability-edges.yml
  title: NextBillion.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/nextbillion-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/nextbillion-ai/rules/nextbillion-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/nextbillion-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/nextbillion-ai/json-ld/nextbillion-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nextbillion-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/nextbillion-ai/vocabulary/nextbillion-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nextbillion-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nextbillion-ai/data-model/nextbillion-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nextbillion-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nextbillion-ai/changelog/nextbillion-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nextbillion-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/nextbillion-ai/conformance/nextbillion-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nextbillion-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nextbillion-ai/llms/nextbillion-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nextbillion-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/nextbillion-ai/hosts/nextbillion-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nextbillion-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/nextbillion-ai/vendors/nextbillion-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nextbillion-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/nextbillion-ai/packages/nextbillion-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/nextbillion-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/nextbillion-ai/packages/nextbillion-ai-packages.yml
  title: ''
  type: Packages
  url: packages/nextbillion-ai-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://nextbillion.ai/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nextbillion.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nextbillion.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://nextbillion.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://nextbillion.ai/get-started
- group: company
  title: ''
  type: Blog
  url: https://nextbillion.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nextbillion.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.nextbillion.io/optimization/v2?key={your_api_key}</p
- group: auth
  href: https://artifacts.apis.io/nextbillion-ai/security/nextbillion-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextbillion-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nextbillion.ai/
- group: commercial
  href: https://artifacts.apis.io/nextbillion-ai/terms/nextbillion-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nextbillion-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nextbillion-ai/privacy/nextbillion-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nextbillion-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nextbillion-ai/compliance/nextbillion-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nextbillion-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/nextbillion-ai/eligibility/nextbillion-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nextbillion-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nextbillion-ai/ai-preferences/nextbillion-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nextbillion-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nextbillion-ai/data-license/nextbillion-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nextbillion-ai-data-license.yml
coverage:
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.nextbillion.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-13'
description: NextBillion.ai provides a suite of location‑based routing and optimization APIs, including Route Optimization, Distance Matrix, Directions, Driver Assignment, and Navigation SDKs. Their platform leverages AI to deliver accurate ETAs, dynamic routing, and fleet management solutions for logistics, delivery, and field service operations. The company offers on‑premise deployment and extensive documentation for developers.
image: https://nextbillion.ai/wp-content/uploads/2025/01/Home-OG-V2.png
json_schemas:
- name: GetMdmStatusResponse
  property_count: 3
  slug: nextbillion-ai-get-mdm-status-response
- name: GetNavigationJsonResponse
  property_count: 2
  slug: nextbillion-ai-get-navigation-json-response
- name: GetNavigationResponse
  property_count: 2
  slug: nextbillion-ai-get-navigation-response
- name: PostNavigationRequest
  property_count: 6
  slug: nextbillion-ai-post-navigation-request
- name: PostNavigationResponse
  property_count: 2
  slug: nextbillion-ai-post-navigation-response
jsonld:
- class_count: 5
  name: Nextbillion Ai Context
  property_count: 10
  slug: nextbillion-ai-context
layout: provider
modified: '2026-10-13'
name: NextBillion.ai
nav: Providers
network: true
overview: 'NextBillion.ai is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Directions API, Distancematrix API, Hos API, and 4 more. Tagged areas include Company, Routing, Logistics, Artificial Intelligence, and Mapping.


  The NextBillion.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NextBillion.ai''s developer surface includes changelog, pricing, getting-started guide, engineering blog, documentation, and 23 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: NextBillion.ai API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: nextbillion-ai-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.45
  coverage:
    artifact_dirs: 28
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.3
    developer_ergonomics: 34.9
    discoverability: 78.6
    operational_transparency: 14.3
  previous_composite: 36.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nextbillion-ai/nextbillion-ai-2026-11-03T140207.png
security:
- kind: domain-security
  name: NextBillion.ai Domain Security
  slug: nextbillion-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nextbillion-ai
tags:
- Company
- Routing
- Logistics
- Artificial Intelligence
- Mapping
website: https://nextbillion.ai/
---
