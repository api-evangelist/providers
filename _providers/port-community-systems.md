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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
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
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Port Community Systems Agentic Access
  operation_count: 9
  slug: port-community-systems-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 1
apis:
- description: The International Port Community Systems Association (IPCSA) represents Port Community System operators and Maritime Single Window operators worldwide. Member PCS platforms provide APIs for customs de
  name: IPCSA Port Community Systems API
  slug: ipcsa
- baseURL: https://api.portbase.com/v1
  baseurl_source: spec
  description: Cargo manifest declarations
  name: Port Community Systems CargoManifests API
  slug: port-community-systems-cargomanifests-api
- baseURL: https://api.portbase.com/v1
  baseurl_source: spec
  description: Container tracking and inspection
  name: Port Community Systems Containers API
  slug: port-community-systems-containers-api
- baseURL: https://api.portbase.com/v1
  baseurl_source: spec
  description: Import and export customs filings
  name: Port Community Systems CustomsDeclarations API
  slug: port-community-systems-customsdeclarations-api
- baseURL: https://api.portbase.com/v1
  baseurl_source: spec
  description: Dangerous goods declarations
  name: Port Community Systems HazardousCargo API
  slug: port-community-systems-hazardouscargo-api
- baseURL: https://api.portbase.com/v1
  baseurl_source: spec
  description: Vessel arrival and departure notifications
  name: Port Community Systems VesselCalls API
  slug: port-community-systems-vesselcalls-api
artifact_total: 24
asyncapis:
- description: Portbase publishes real-time vessel call and cargo events via webhooks to connected port community members. Events notify subscribers of vessel status changes, customs release notifications, and conta
  name: Portbase Vessel Events API
  slug: portbase-vessel-events-asyncapi
collections:
- collection_type: open
  name: Portbase Port Community System CargoManifests API
  slug: open-port-community-systems-cargomanifests-api
- collection_type: open
  name: Portbase Port Community System CargoManifests Containers API
  slug: open-port-community-systems-containers-api
- collection_type: open
  name: Portbase Port Community System CargoManifests CustomsDeclarations API
  slug: open-port-community-systems-customsdeclarations-api
- collection_type: open
  name: Portbase Port Community System CargoManifests HazardousCargo API
  slug: open-port-community-systems-hazardouscargo-api
- collection_type: open
  name: Portbase Port Community System CargoManifests VesselCalls API
  slug: open-port-community-systems-vesselcalls-api
- collection_type: open
  name: Portbase Port Community System API
  slug: open-portbase-port-community
common:
- group: commercial
  href: https://artifacts.apis.io/port-community-systems/plans/port-community-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/port-community-systems-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/port-community-systems/rate-limits/port-community-systems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/port-community-systems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/port-community-systems/finops/port-community-systems-finops.yml
  title: ''
  type: FinOps
  url: finops/port-community-systems-finops.yml
- group: other
  href: https://artifacts.apis.io/port-community-systems/capabilities/port-community-systems-capability-edges.yml
  title: Port Community Systems Business Capability Map
  type: CapabilityMap
  url: capabilities/port-community-systems-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/port-community-systems/agentic-access/port-community-systems-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/port-community-systems-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/port-community-systems/security/port-community-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/port-community-systems-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/port-community-systems/authentication/port-community-systems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/port-community-systems-authentication.yml
- group: auth
  href: https://artifacts.apis.io/port-community-systems/scopes/port-community-systems-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/port-community-systems-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.ipcsa.international/
- group: start
  title: ''
  type: Portal
  url: https://www.ipcsa.international/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ipcsa.international/
- group: company
  title: ''
  type: Blog
  url: https://www.portbase.com/en/news-knowledge/
created: '2026-03-18'
description: Port Community Systems (PCS) are neutral and open electronic platforms enabling intelligent and secure exchange of information between public and private stakeholders to optimise, manage, and automate efficient port and logistics processes through a single submission of data.
finops:
- has_sources: false
  method: generated
  name: Port Community Systems Finops
  primary_unit: request
  service_category: API
  slug: port-community-systems-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/port-community-systems.png
json_schemas:
- name: Portbase Vessel Call
  property_count: 20
  slug: portbase-vessel-call
jsonld:
- class_count: 0
  name: Portbase Context
  property_count: 30
  slug: portbase-context
layout: provider
modified: '2026-05-19'
name: Port Community Systems
nav: Providers
network: true
overview: 'Port Community Systems publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including CargoManifests API, Containers API, CustomsDeclarations API, and 3 more. Tagged areas include Maritime, Ports, Logistics, Customs, and Cargo.


  The Port Community Systems catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Port Community Systems'' developer surface includes authentication, developer portal, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Port Community Systems Plans Pricing
  plan_count: 3
  slug: port-community-systems-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Port Community Systems Rate Limits
  slug: port-community-systems-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Port Community Systems — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: port-community-systems-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Port Community Systems — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: port-community-systems-jsonschema-spectral-rules
scopes:
- name: Port Community Systems Scopes
  scope_count: 4
  slug: port-community-systems-scopes
  summary_line: 4 scopes · clientCredentials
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
    base: 34.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.59
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.9
    catalog_earned_first_party: 0.0
    catalog_gap: 59.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 70.1
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 34.6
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
screenshot: https://apis.io/screenshots/port-community-systems/port-community-systems-2026-06-20T191927.png
security:
- kind: authentication
  name: Port Community Systems Authentication
  slug: port-community-systems-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Port Community Systems Domain Security
  slug: port-community-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: port-community-systems
tags:
- Maritime
- Ports
- Logistics
- Customs
- Cargo
- Shipping
website: https://www.ipcsa.international/
---
