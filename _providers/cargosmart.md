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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: CargoSmart Agentic Access
  operation_count: 8
  slug: cargosmart-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.cargosmart.com
  baseurl_source: declared
  description: Container booking management
  name: CargoSmart Bookings API
  slug: cargosmart-bookings-api
- baseURL: https://api.cargosmart.com
  baseurl_source: declared
  description: Container tracking and event history
  name: CargoSmart Containers API
  slug: cargosmart-containers-api
- baseURL: https://api.cargosmart.com
  baseurl_source: declared
  description: Shipping documentation
  name: CargoSmart Documents API
  slug: cargosmart-documents-api
- baseURL: https://api.cargosmart.com
  baseurl_source: declared
  description: Shipment visibility and status
  name: CargoSmart Shipments API
  slug: cargosmart-shipments-api
- baseURL: https://api.cargosmart.com
  baseurl_source: declared
  description: Vessel position and schedule
  name: CargoSmart Vessels API
  slug: cargosmart-vessels-api
artifact_total: 24
asyncapis:
- description: 'The CargoSmart Shipment Events API delivers real-time event notifications for container movements, shipment milestones, and vessel arrivals/departures via webhooks or server-sent events. Subscribe to '
  name: CargoSmart Shipment Events API
  slug: cargosmart-events-asyncapi
collections:
- collection_type: open
  name: CargoSmart Shipment Tracking Bookings API
  slug: open-cargosmart-bookings-api
- collection_type: open
  name: CargoSmart Shipment Tracking Bookings Containers API
  slug: open-cargosmart-containers-api
- collection_type: open
  name: CargoSmart Shipment Tracking Bookings Documents API
  slug: open-cargosmart-documents-api
- collection_type: open
  name: CargoSmart Shipment Tracking API
  slug: open-cargosmart-shipment-tracking
- collection_type: open
  name: CargoSmart Shipment Tracking Bookings Shipments API
  slug: open-cargosmart-shipments-api
- collection_type: open
  name: CargoSmart Shipment Tracking Bookings Vessels API
  slug: open-cargosmart-vessels-api
common:
- group: commercial
  href: https://artifacts.apis.io/cargosmart/plans/cargosmart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cargosmart-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cargosmart/rate-limits/cargosmart-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cargosmart-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cargosmart/finops/cargosmart-finops.yml
  title: ''
  type: FinOps
  url: finops/cargosmart-finops.yml
- group: other
  href: https://artifacts.apis.io/cargosmart/capabilities/cargosmart-capability-edges.yml
  title: CargoSmart Business Capability Map
  type: CapabilityMap
  url: capabilities/cargosmart-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cargosmart/agentic-access/cargosmart-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cargosmart-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cargosmart/security/cargosmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cargosmart-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cargosmart/authentication/cargosmart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cargosmart-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cargosmart/scopes/cargosmart-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cargosmart-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.cargosmart.com
- group: start
  title: ''
  type: Portal
  url: https://www.cargosmart.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cargosmart.com/
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/cargosmart/refs/heads/main/openapi/cargosmart-shipment-tracking-openapi.yml
- group: docs
  title: ''
  type: AsyncAPI
  url: https://raw.githubusercontent.com/api-evangelist/cargosmart/refs/heads/main/asyncapi/cargosmart-events-asyncapi.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/cargosmart/refs/heads/main/json-schema/cargosmart-container-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/cargosmart/refs/heads/main/json-schema/cargosmart-booking-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/cargosmart/refs/heads/main/json-ld/cargosmart-context.jsonld
- group: other
  title: ''
  type: GSBN
  url: https://www.gsbn.trade/
- group: other
  title: ''
  type: IQAX
  url: https://www.iqax.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cargosmart-limited/
created: '2025-01-15'
description: CargoSmart (now operating as IQAX) is a global shipment management software provider that gives shippers, consignees, freight forwarders, and logistics service providers ocean freight booking, container tracking, vessel scheduling, and shipping documentation tools across multiple ocean carriers. CargoSmart co-founded the Global Shipping Business Network (GSBN), a blockchain-based data exchange for carriers, terminals, banks, and customs authorities, and exposes its APIs so trading partners can embed booking, visibility, schedule, and documentation workflows directly into TMS, ERP, and supply-chain platforms.
finops:
- has_sources: true
  method: generated
  name: CargoSmart Finops
  primary_unit: ''
  service_category: Shipment Management Platform
  slug: cargosmart-finops
  template: false
json_schemas:
- name: CargoSmart Container Booking
  property_count: 14
  slug: cargosmart-booking
- name: CargoSmart Container Tracking
  property_count: 12
  slug: cargosmart-container
jsonld:
- class_count: 0
  name: Cargosmart Context
  property_count: 6
  slug: cargosmart-context
layout: provider
modified: '2026-05-19'
name: CargoSmart
nav: Providers
network: true
overview: 'CargoSmart publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Bookings API, Containers API, Documents API, and 2 more. Tagged areas include Booking, Containers, GSBN, IQAX, and Logistics.


  The CargoSmart catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  CargoSmart''s developer surface includes authentication, developer portal, documentation, and 16 more developer resources.'
plans:
- name: CargoSmart Plans Pricing
  plan_count: 1
  slug: cargosmart-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: CargoSmart Rate Limits
  slug: cargosmart-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: CargoSmart — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: cargosmart-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: CargoSmart — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: cargosmart-jsonschema-spectral-rules
scopes:
- name: CargoSmart Scopes
  scope_count: 4
  slug: cargosmart-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: thin
  composite: 31.7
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
    base: 31.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.74
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.5
    catalog_earned_first_party: 0.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 64.2
    developer_ergonomics: 30.2
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
screenshot: https://apis.io/screenshots/cargosmart/cargosmart-2026-06-20T174010.png
security:
- kind: authentication
  name: CargoSmart Authentication
  slug: cargosmart-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: CargoSmart Domain Security
  slug: cargosmart-domain-security
  summary_line: TLSv1.2 · DMARC
slug: cargosmart
tags:
- Booking
- Containers
- GSBN
- IQAX
- Logistics
- Maritime
- Ocean Freight
- Schedule
- Shipping
- Supply Chain
- Tracking
- Visibility
- Vessel
website: https://www.cargosmart.com
---
