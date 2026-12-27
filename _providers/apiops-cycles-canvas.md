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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: APIOps Cycles Canvas Agentic Access
  operation_count: 6
  slug: apiops-cycles-canvas-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.example.com
  baseurl_source: spec
  description: Placing and managing of products placed for products.
  name: APIOps Cycles Canvas Products API
  slug: apiops-cycles-canvas-products-api
artifact_total: 13
collections:
- collection_type: open
  name: Products API
  slug: open-apiops-cycles-canvas-products-api
- collection_type: open
  name: Products API
  slug: open-products-api
common:
- group: commercial
  href: https://artifacts.apis.io/apiops-cycles-canvas/plans/apiops-cycles-canvas-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apiops-cycles-canvas-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apiops-cycles-canvas/rate-limits/apiops-cycles-canvas-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apiops-cycles-canvas-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apiops-cycles-canvas/finops/apiops-cycles-canvas-finops.yml
  title: ''
  type: FinOps
  url: finops/apiops-cycles-canvas-finops.yml
- group: agent
  href: https://artifacts.apis.io/apiops-cycles-canvas/agentic-access/apiops-cycles-canvas-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apiops-cycles-canvas-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apiops-cycles-canvas/security/apiops-cycles-canvas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apiops-cycles-canvas-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apiops-cycles-canvas/authentication/apiops-cycles-canvas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apiops-cycles-canvas-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/APIOpsCycles
- group: company
  title: ''
  type: Website
  url: https://www.apiopscycles.com/
- group: other
  href: https://artifacts.apis.io/apiops-cycles-canvas/canvases/Canvas_apiBusinessModelCanvas_en-US.json
  title: ''
  type: APIOpsBusinessModelCanvas
  url: canvases/Canvas_apiBusinessModelCanvas_en-US.json
- group: other
  href: https://artifacts.apis.io/apiops-cycles-canvas/canvases/Canvas_apiValuePropositionCanvas_en-US.json
  title: ''
  type: APIOpsValuePropositionCanvas
  url: canvases/Canvas_apiValuePropositionCanvas_en-US.json
- group: other
  href: https://artifacts.apis.io/apiops-cycles-canvas/canvases/Canvas_businessImpactCanvas_en-US.json
  title: ''
  type: APIOpsBusinessImpactCanvas
  url: canvases/Canvas_businessImpactCanvas_en-US.json
- group: other
  href: https://artifacts.apis.io/apiops-cycles-canvas/canvases/Canvas_capacityCanvas_en-US.json
  title: ''
  type: APIOpsCapacityCanvas
  url: canvases/Canvas_capacityCanvas_en-US.json
- group: other
  href: https://artifacts.apis.io/apiops-cycles-canvas/canvases/Canvas_customerJourneyCanvas_en-US.json
  title: ''
  type: APIOpsCustomerJourneyCanvas
  url: canvases/Canvas_customerJourneyCanvas_en-US.json
- group: other
  href: https://artifacts.apis.io/apiops-cycles-canvas/canvases/Canvas_domainCanvas_en-US.json
  title: ''
  type: APIOpsDomainCanvas
  url: canvases/Canvas_domainCanvas_en-US.json
- group: other
  href: https://artifacts.apis.io/apiops-cycles-canvas/canvases/Canvas_eventCanvas_en-US.json
  title: ''
  type: APIOpsEventCanvas
  url: canvases/Canvas_eventCanvas_en-US.json
- group: other
  href: https://artifacts.apis.io/apiops-cycles-canvas/canvases/Canvas_interactionCanvas_en-US.json
  title: ''
  type: APIOpsInteractionCanvas
  url: canvases/Canvas_interactionCanvas_en-US.json
- group: other
  href: https://artifacts.apis.io/apiops-cycles-canvas/canvases/Canvas_locationsCanvas_en-US.json
  title: ''
  type: APIOpsLocationsCanvas
  url: canvases/Canvas_locationsCanvas_en-US.json
- group: other
  href: https://artifacts.apis.io/apiops-cycles-canvas/canvases/Canvas_restCanvas_en-US.json
  title: ''
  type: APIOpsRestCanvas
  url: canvases/Canvas_restCanvas_en-US.json
- group: docs
  href: https://artifacts.apis.io/apiops-cycles-canvas/json-schema/apiops-canvas-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/apiops-canvas-schema.json
- group: design
  href: https://artifacts.apis.io/apiops-cycles-canvas/json-ld/apiops-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apiops-context.jsonld
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apiopscycles/apiops-cycles-method-data
created: '2024-12-29'
description: APIOps Cycles Canvases are structured workshop tools for API strategy, design, and business modeling. The collection includes 10 canvas types covering API business models, value propositions, capacity planning, customer journeys, domain design, event modeling, interaction design, location analysis, and REST API design, enabling teams to collaborate and align on API decisions using visual canvas methodologies.
finops:
- has_sources: false
  method: generated
  name: APIOps Cycles Canvas Finops
  primary_unit: ''
  service_category: API
  slug: apiops-cycles-canvas-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apiops-cycles-canvas.png
json_schemas:
- name: APIOps Canvas
  property_count: 3
  slug: apiops-canvas
json_structures:
- name: Apiops Canvas Structure
  property_count: 3
  slug: apiops-canvas-structure
jsonld:
- class_count: 10
  name: Apiops Context
  property_count: 2
  slug: apiops-context
layout: provider
modified: '2026-05-19'
name: APIOps Cycles Canvas
nav: Providers
network: true
overview: 'APIOps Cycles Canvas publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Products API. Tagged areas include API Design, API Strategy, Business Model, Canvas, and Developer Tools.


  The APIOps Cycles Canvas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  APIOps Cycles Canvas'' developer surface includes authentication and 20 more developer resources.'
plans:
- name: APIOps Cycles Canvas Plans Pricing
  plan_count: 1
  slug: apiops-cycles-canvas-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: APIOps Cycles Canvas Rate Limits
  slug: apiops-cycles-canvas-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: APIOps Cycles Canvas — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apiops-cycles-canvas-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.53
  coverage:
    artifact_dirs: 22
    catalog_earned: 42.3
    catalog_earned_first_party: 0.0
    catalog_gap: 72.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 69.0
    developer_ergonomics: 17.9
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 28.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apiops-cycles-canvas/apiops-cycles-canvas-2026-06-20T172250.png
security:
- kind: authentication
  name: APIOps Cycles Canvas Authentication
  slug: apiops-cycles-canvas-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: APIOps Cycles Canvas Domain Security
  slug: apiops-cycles-canvas-domain-security
  summary_line: TLSv1.3 · DMARC
slug: apiops-cycles-canvas
tags:
- API Design
- API Strategy
- Business Model
- Canvas
- Developer Tools
- Workshops
website: https://www.apiopscycles.com/
---
