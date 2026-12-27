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
    agent_skills: documented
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
    event_surface_described: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: TrackingMCP Agentic Access
  operation_count: 21
  slug: trackingmcp-com-agentic-access
  summary_line: 21 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.trackingmcp.com
  baseurl_source: declared
  description: The Containers API from TrackingMCP — 9 operation(s) for containers.
  name: TrackingMCP Containers API
  slug: trackingmcp-com-containers-api
- baseURL: https://api.trackingmcp.com
  baseurl_source: declared
  description: The Events API from TrackingMCP — 1 operation(s) for events.
  name: TrackingMCP Events API
  slug: trackingmcp-com-events-api
- baseURL: https://api.trackingmcp.com
  baseurl_source: declared
  description: The Track API from TrackingMCP — 1 operation(s) for track.
  name: TrackingMCP Track API
  slug: trackingmcp-com-track-api
- baseURL: https://api.trackingmcp.com
  baseurl_source: declared
  description: The Usage API from TrackingMCP — 1 operation(s) for usage.
  name: TrackingMCP Usage API
  slug: trackingmcp-com-usage-api
- baseURL: https://api.trackingmcp.com
  baseurl_source: declared
  description: The Webhooks API from TrackingMCP — 4 operation(s) for webhooks.
  name: TrackingMCP Webhooks API
  slug: trackingmcp-com-webhooks-api
artifact_total: 19
asyncapis:
- description: ''
  name: Trackingmcp Com Webhooks
  slug: trackingmcp-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/trackingmcp-com/capabilities/trackingmcp-com-capability-edges.yml
  title: TrackingMCP Business Capability Map
  type: CapabilityMap
  url: capabilities/trackingmcp-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trackingmcp-com/agentic-access/trackingmcp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trackingmcp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trackingmcp-com/plans/trackingmcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trackingmcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trackingmcp-com/rules/trackingmcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/trackingmcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/trackingmcp-com/json-ld/trackingmcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trackingmcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/trackingmcp-com/vocabulary/trackingmcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trackingmcp-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trackingmcp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trackingmcp-com/asyncapi/trackingmcp-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trackingmcp-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/trackingmcp-com/data-model/trackingmcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trackingmcp-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/trackingmcp-com/errors/trackingmcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trackingmcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trackingmcp-com/conformance/trackingmcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trackingmcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trackingmcp-com/llms/trackingmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trackingmcp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/trackingmcp-com/hosts/trackingmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trackingmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trackingmcp-com/vendors/trackingmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trackingmcp-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trackingmcp.com/trust/dcsa
- group: commercial
  title: ''
  type: Pricing
  url: https://trackingmcp.com/pricing
- group: start
  title: ''
  type: Login
  url: https://trackingmcp.com/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://trackingmcp.com/docs/mcp
- group: start
  title: ''
  type: DeveloperPortal
  url: https://trackingmcp.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://navo24.com/developers/reference/tracking/
- group: auth
  href: https://artifacts.apis.io/trackingmcp-com/authentication/trackingmcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trackingmcp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trackingmcp-com/security/trackingmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trackingmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trackingmcp.com/
created: '2026-11-26'
description: TrackingMCP provides AI‑native shipment visibility for ocean freight, aggregating data from over 237 carriers, AIS feeds, and sailing schedules. Users can track containers, bills of lading, or bookings via a unified API, receiving real‑time position, demurrage alerts, and schedule changes. The platform aims to replace manual portal checks with structured, live data for logistics teams and AI assistants.
image: https://trackingmcp.com/og-cover.png
json_schemas:
- name: ContainerLookup
  property_count: 40
  slug: trackingmcp-com-container-lookup
- name: ContainerPage
  property_count: 5
  slug: trackingmcp-com-container-page
- name: ContainerRecord
  property_count: 182
  slug: trackingmcp-com-container-record
- name: DcsaEvent
  property_count: 23
  slug: trackingmcp-com-dcsa-event
- name: ErrorEnvelope
  property_count: 9
  slug: trackingmcp-com-error-envelope
- name: PublicTrackResult
  property_count: 18
  slug: trackingmcp-com-public-track-result
jsonld:
- class_count: 41
  name: Trackingmcp Com Context
  property_count: 390
  slug: trackingmcp-com-context
layout: provider
modified: '2026-11-26'
name: TrackingMCP
nav: Providers
network: true
overview: 'TrackingMCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Containers API, Events API, Track API, and 2 more. Tagged areas include Company, Logistics, Artificial Intelligence, Shipment Tracking, and Ocean Freight.


  The TrackingMCP catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  TrackingMCP''s developer surface includes pricing, documentation, API reference, authentication, and 19 more developer resources.'
plans:
- name: TrackingMCP Plans Pricing
  plan_count: 1
  slug: trackingmcp-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: TrackingMCP API Rules
  rule_count: 55
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 6
  slug: trackingmcp-com-rules
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.09
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 77.9
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TrackingMCP Authentication
  slug: trackingmcp-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TrackingMCP Domain Security
  slug: trackingmcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: trackingmcp-com-track-container
  slug: trackingmcp-com-track-container
  url: https://artifacts.apis.io/trackingmcp-com/skills/trackingmcp-com-track-container.md
slug: trackingmcp-com
tags:
- Company
- Logistics
- Artificial Intelligence
- Shipment Tracking
- Ocean Freight
website: https://trackingmcp.com/
---
