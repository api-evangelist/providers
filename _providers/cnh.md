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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: CNH Agentic Access
  operation_count: 13
  slug: cnh-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 1
apis:
- description: The CNH Developer Portal at develop.cnh.com hosts onboarding, authentication guidance, API guides, Postman collections, and curated SwaggerHub documentation for FieldOps and related CNH APIs. Develope
  name: CNH Developer Portal
  slug: cnh-developer-portal
- baseURL: https://api.fieldops.cnh.com
  baseurl_source: declared
  description: Fleet and equipment details.
  name: CNH Equipment API
  phrasing_intents:
  - id: listEquipment
    intent: List registered equipment
    question: Which tractors and implements are registered to my FieldOps account?
  - id: getEquipment
    intent: Get equipment by vehicle ID
    question: How do I look up one piece of equipment by its vehicle ID?
  phrasing_ops: 2
  slug: cnh-equipment-api
- baseURL: https://api.fieldops.cnh.com
  baseurl_source: declared
  description: Grower, farm, field, and boundary management.
  name: CNH Farm Setup API
  phrasing_intents:
  - id: listGrowers
    intent: List growers
    question: Which growers have accounts in FieldOps?
  - id: listFarms
    intent: List farms
    question: Which farms does a grower have?
  - id: listFields
    intent: List fields
    question: Which fields are on a farm?
  phrasing_ops: 3
  slug: cnh-farm-setup-api
- baseURL: https://api.fieldops.cnh.com
  baseurl_source: declared
  description: Operations by vehicle.
  name: CNH Operations API
  phrasing_intents:
  - id: listOperationsByVehicle
    intent: List operations performed by a vehicle
    question: What operations did a particular vehicle carry out?
  phrasing_ops: 1
  slug: cnh-operations-api
- baseURL: https://api.fieldops.cnh.com
  baseurl_source: declared
  description: Send prescription Rx files to vehicles or FieldOps.
  name: CNH Prescriptions API
  phrasing_intents:
  - id: sendPrescription
    intent: Send a prescription file to a vehicle
    question: How do I push a prescription file to a vehicle?
  phrasing_ops: 1
  slug: cnh-prescriptions-api
- baseURL: https://api.fieldops.cnh.com
  baseurl_source: declared
  description: OAuth refresh and access token management.
  name: CNH Tokens API
  phrasing_intents:
  - id: createAccessToken
    intent: Exchange a refresh token for an access token
    question: How do I get a short-lived access token to call the FieldOps API?
  phrasing_ops: 1
  slug: cnh-tokens-api
- baseURL: https://api.fieldops.cnh.com
  baseurl_source: declared
  description: ISO 15143-3 vehicle telemetry, fault codes, and metrics.
  name: CNH Vehicle Telemetry API
  phrasing_intents:
  - id: getVehicleTelemetry
    intent: Get ISO 15143-3 telemetry for a vehicle
    question: Can I pull a vehicle's ISO 15143-3 telemetry for a date range?
  - id: getFaultCodes
    intent: List fault codes for a vehicle
    question: What fault codes have been logged on a vehicle recently?
  - id: getVehicleMetrics
    intent: Get daily aggregated metrics for a vehicle
    question: How many operating and idle hours did a vehicle rack up each day?
  phrasing_ops: 3
  slug: cnh-vehicle-telemetry-api
- baseURL: https://api.fieldops.cnh.com
  baseurl_source: declared
  description: Subscribe to FieldOps event notifications.
  name: CNH Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which webhook subscriptions are set up on my FieldOps account?
  - id: createWebhook
    intent: Subscribe a URL to FieldOps events
    question: How do I send FieldOps events to my own server?
  phrasing_ops: 2
  slug: cnh-webhooks-api
artifact_total: 28
collections:
- collection_type: open
  name: CNH FieldOps Equipment API
  slug: open-cnh-equipment-api
- collection_type: open
  name: CNH FieldOps Equipment Farm Setup API
  slug: open-cnh-farm-setup-api
- collection_type: open
  name: CNH FieldOps API
  slug: open-cnh-fieldops
- collection_type: open
  name: CNH FieldOps Equipment Operations API
  slug: open-cnh-operations-api
- collection_type: open
  name: CNH FieldOps Equipment Prescriptions API
  slug: open-cnh-prescriptions-api
- collection_type: open
  name: CNH FieldOps Equipment Tokens API
  slug: open-cnh-tokens-api
- collection_type: open
  name: CNH FieldOps Equipment Vehicle Telemetry API
  slug: open-cnh-vehicle-telemetry-api
- collection_type: open
  name: CNH FieldOps Equipment Webhooks API
  slug: open-cnh-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/cnh/plans/cnh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cnh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cnh/rate-limits/cnh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cnh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cnh/finops/cnh-finops.yml
  title: ''
  type: FinOps
  url: finops/cnh-finops.yml
- group: other
  href: https://artifacts.apis.io/cnh/capabilities/cnh-capability-edges.yml
  title: CNH Business Capability Map
  type: CapabilityMap
  url: capabilities/cnh-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cnh/agentic-access/cnh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cnh-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cnh/security/cnh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cnh-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cnh/authentication/cnh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cnh-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cnh/scopes/cnh-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cnh-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cnh
- group: company
  title: ''
  type: Website
  url: https://www.cnhindustrial.com/
- group: start
  title: ''
  type: Portal
  url: https://develop.cnh.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://develop.cnh.com/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://develop.cnh.com/api-guides
- group: docs
  href: https://artifacts.apis.io/cnh/openapi/_original/cnh-fieldops-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/cnh-fieldops-openapi.yml
- group: docs
  href: https://artifacts.apis.io/cnh/json-schema/cnh-equipment-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cnh-equipment-schema.json
- group: docs
  href: https://artifacts.apis.io/cnh/json-schema/cnh-telemetry-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cnh-telemetry-schema.json
- group: design
  href: https://artifacts.apis.io/cnh/json-ld/cnh-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/cnh-context.jsonld
- group: design
  href: https://artifacts.apis.io/cnh/rules/cnh-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/cnh-rules.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cnhindustrial.com/en-us/privacy/pages/default.aspx
created: '2025-03-01'
description: CNH Industrial is a global leader in the manufacturing and distribution of agricultural and construction equipment, with brands including Case IH, New Holland, STEYR, Case CE, and New Holland Construction. Through develop.cnh.com CNH operates a developer portal that exposes the FieldOps API - a unified, ISO 15143-3 compliant REST API for vehicle telemetry, equipment management, farm/grower hierarchy, operations, prescription Rx delivery, and webhook subscriptions across both agronomic machinery and construction equipment.
finops:
- has_sources: false
  method: generated
  name: CNH Finops
  primary_unit: request
  service_category: API
  slug: cnh-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cnh.png
json_schemas:
- name: CNH FieldOps Equipment
  property_count: 7
  slug: cnh-equipment
- name: CNH FieldOps Vehicle Telemetry
  property_count: 13
  slug: cnh-telemetry
jsonld:
- class_count: 31
  name: Cnh Context
  property_count: 0
  slug: cnh-context
layout: provider
modified: '2026-05-19'
name: CNH
nav: Providers
network: true
overview: 'CNH publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Equipment API, Farm Setup API, Operations API, and 5 more. Tagged areas include Agriculture, Construction, Telematics, Equipment, and Field Ops.


  The CNH catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  CNH''s developer surface includes authentication, developer portal, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: CNH Plans Pricing
  plan_count: 3
  slug: cnh-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: CNH Rate Limits
  slug: cnh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CNH — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cnh-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: CNH API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 4
  slug: cnh-rules
scopes:
- name: CNH Scopes
  scope_count: 5
  slug: cnh-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.15
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.5
    catalog_earned_first_party: 0.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 61.9
    developer_ergonomics: 48.8
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 37.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cnh/cnh-2026-06-20T174635.png
security:
- kind: authentication
  name: CNH Authentication
  slug: cnh-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: CNH Domain Security
  slug: cnh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cnh
tags:
- Agriculture
- Construction
- Telematics
- Equipment
- Field Ops
website: https://www.cnhindustrial.com/
---
