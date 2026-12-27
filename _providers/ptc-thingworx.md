---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: partial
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
  name: PTC ThingWorx Agentic Access
  operation_count: 11
  slug: ptc-thingworx-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.thingworx.example.com
  baseurl_source: declared
  description: PTC ThingWorx AlwaysOn WebSocket API enables persistent bidirectional connections for industrial edge devices and remote assets, supporting real-time telemetry streaming, command and control, and devi
  name: PTC ThingWorx WebSocket/AlwaysOn API
  slug: thingworx-websocket-api
- description: PTC Windchill REST API provides product lifecycle management and PDM access for CAD data management, bill of materials, change management, workflow automation, and product lifecycle workflows in manuf
  name: PTC Windchill REST API
  slug: windchill-rest-api
- baseURL: https://api.thingworx.example.com/Thingworx
  baseurl_source: declared
  description: Data shape definitions
  name: ptc-thingworx DataShapes API
  slug: ptc-thingworx-datashapes-api
- baseURL: https://api.thingworx.example.com/Thingworx
  baseurl_source: declared
  description: Event management and subscription
  name: ptc-thingworx Events API
  slug: ptc-thingworx-events-api
- baseURL: https://api.thingworx.example.com/Thingworx
  baseurl_source: declared
  description: Thing property read/write
  name: ptc-thingworx Properties API
  slug: ptc-thingworx-properties-api
- baseURL: https://api.thingworx.example.com/Thingworx
  baseurl_source: declared
  description: Thing (digital twin) management
  name: ptc-thingworx Things API
  slug: ptc-thingworx-things-api
- baseURL: https://api.thingworx.example.com/Thingworx
  baseurl_source: declared
  description: Thing template management
  name: ptc-thingworx ThingTemplates API
  slug: ptc-thingworx-thingtemplates-api
- baseURL: https://api.thingworx.example.com/Thingworx
  baseurl_source: declared
  description: Time-series property streams
  name: ptc-thingworx ValueStreams API
  slug: ptc-thingworx-valuestreams-api
artifact_total: 27
asyncapis:
- description: PTC ThingWorx AlwaysOn WebSocket API enables persistent bidirectional connections for industrial edge devices and remote assets. Supports real-time telemetry streaming, command and control, event noti
  name: PTC ThingWorx AlwaysOn WebSocket API
  slug: ptc-thingworx-websocket-asyncapi
collections:
- collection_type: open
  name: PTC ThingWorx REST DataShapes API
  slug: open-ptc-thingworx-datashapes-api
- collection_type: open
  name: PTC ThingWorx REST DataShapes Events API
  slug: open-ptc-thingworx-events-api
- collection_type: open
  name: PTC ThingWorx REST DataShapes Properties API
  slug: open-ptc-thingworx-properties-api
- collection_type: open
  name: PTC ThingWorx REST API
  slug: open-ptc-thingworx-rest
- collection_type: open
  name: PTC ThingWorx REST DataShapes Things API
  slug: open-ptc-thingworx-things-api
- collection_type: open
  name: PTC ThingWorx REST DataShapes ThingTemplates API
  slug: open-ptc-thingworx-thingtemplates-api
- collection_type: open
  name: PTC ThingWorx REST DataShapes ValueStreams API
  slug: open-ptc-thingworx-valuestreams-api
common:
- group: other
  href: https://artifacts.apis.io/ptc-thingworx/capabilities/ptc-thingworx-capability-edges.yml
  title: PTC ThingWorx Business Capability Map
  type: CapabilityMap
  url: capabilities/ptc-thingworx-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ptc-thingworx/plans/ptc-thingworx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ptc-thingworx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ptc-thingworx/rate-limits/ptc-thingworx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ptc-thingworx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ptc-thingworx/finops/ptc-thingworx-finops.yml
  title: ''
  type: FinOps
  url: finops/ptc-thingworx-finops.yml
- group: agent
  href: https://artifacts.apis.io/ptc-thingworx/agentic-access/ptc-thingworx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ptc-thingworx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ptc-thingworx/security/ptc-thingworx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ptc-thingworx-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ptc-thingworx/authentication/ptc-thingworx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ptc-thingworx-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ptc-thingworx/scopes/ptc-thingworx-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ptc-thingworx-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ptc-thingworx
- group: start
  title: ''
  type: Portal
  url: https://docs.ptc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ptc.com/
- group: company
  title: ''
  type: Website
  url: https://www.ptc.com/en/technologies/iiot/thingworx-platform
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ptc.com/en/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ptc-iot-sharing
- group: docs
  href: https://artifacts.apis.io/ptc-thingworx/openapi/_original/ptc-thingworx-rest-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/ptc-thingworx-rest-openapi.yml
- group: docs
  href: https://artifacts.apis.io/ptc-thingworx/asyncapi/ptc-thingworx-websocket-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/ptc-thingworx-websocket-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/ptc-thingworx/json-schema/ptc-thingworx-thing-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/ptc-thingworx-thing-schema.json
- group: design
  href: https://artifacts.apis.io/ptc-thingworx/json-ld/ptc-thingworx-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/ptc-thingworx-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://www.ptc.com/en/blogs
description: PTC ThingWorx is an industrial Internet of Things platform that enables companies to rapidly develop and deploy smart, connected solutions for industrial environments.
finops:
- has_sources: true
  method: generated
  name: PTC ThingWorx Finops
  primary_unit: ''
  service_category: Industrial IoT Platform
  slug: ptc-thingworx-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ptc-thingworx.png
json_schemas:
- name: PTC ThingWorx Thing
  property_count: 10
  slug: ptc-thingworx-thing
jsonld:
- class_count: 0
  name: Ptc Thingworx Context
  property_count: 27
  slug: ptc-thingworx-context
layout: provider
modified: '2026-09-16'
name: PTC ThingWorx
nav: Providers
network: true
overview: 'PTC ThingWorx publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including WebSocket/AlwaysOn API, ptc-thingworx DataShapes API, ptc-thingworx Events API, and 5 more. Tagged areas include Manufacturing, IoT, WebSocket, CAD, and Real-Time.


  The PTC ThingWorx catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  PTC ThingWorx''s developer surface includes authentication, developer portal, documentation, engineering blog, and 15 more developer resources.'
plans:
- name: PTC ThingWorx Plans Pricing
  plan_count: 1
  slug: ptc-thingworx-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: PTC ThingWorx Rate Limits
  slug: ptc-thingworx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: PTC ThingWorx — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: ptc-thingworx-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PTC ThingWorx — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ptc-thingworx-jsonschema-spectral-rules
scopes:
- name: PTC ThingWorx Scopes
  scope_count: 1
  slug: ptc-thingworx-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.55
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.5
    catalog_earned_first_party: 0.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 61.7
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ptc-thingworx/ptc-thingworx-2026-10-11T112926.png
security:
- kind: authentication
  name: PTC ThingWorx Authentication
  slug: ptc-thingworx-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: PTC ThingWorx Domain Security
  slug: ptc-thingworx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ptc-thingworx
tags:
- Manufacturing
- IoT
- WebSocket
- CAD
- Real-Time
website: https://www.ptc.com/en/technologies/iiot/thingworx-platform
---
