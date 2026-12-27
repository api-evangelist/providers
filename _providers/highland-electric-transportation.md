---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Highland Electric Agentic Access
  operation_count: 14
  slug: highland-electric-transportation-agentic-access
  summary_line: 14 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.highlandfleets.com
  baseurl_source: declared
  description: Highland Fleets API providing access to fleet charger data and authentication.
  name: Highland Fleets API
  slug: highland-fleets-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/highland-electric-transportation/agentic-access/highland-electric-transportation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/highland-electric-transportation-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/highland-electric-transportation/rules/highland-electric-transportation-rules.yml
  title: ''
  type: Spectral
  url: rules/highland-electric-transportation-rules.yml
- group: design
  href: https://artifacts.apis.io/highland-electric-transportation/json-ld/highland-electric-transportation-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/highland-electric-transportation-context.jsonld
- group: design
  href: https://artifacts.apis.io/highland-electric-transportation/vocabulary/highland-electric-transportation-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/highland-electric-transportation-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/highland-electric-transportation/data-model/highland-electric-transportation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/highland-electric-transportation-data-model.yml
- group: design
  href: https://artifacts.apis.io/highland-electric-transportation/errors/highland-electric-transportation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/highland-electric-transportation-problem-types.yml
- group: design
  href: https://artifacts.apis.io/highland-electric-transportation/conformance/highland-electric-transportation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/highland-electric-transportation-conformance.yml
- group: agent
  href: https://artifacts.apis.io/highland-electric-transportation/llms/highland-electric-transportation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/highland-electric-transportation-llms.txt
- group: other
  href: https://artifacts.apis.io/highland-electric-transportation/hosts/highland-electric-transportation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/highland-electric-transportation-hosts.yml
- group: other
  href: https://artifacts.apis.io/highland-electric-transportation/vendors/highland-electric-transportation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/highland-electric-transportation-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://highlandfleets.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/highland-electric-transportation/authentication/highland-electric-transportation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/highland-electric-transportation-authentication.yml
- group: auth
  href: https://artifacts.apis.io/highland-electric-transportation/security/highland-electric-transportation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/highland-electric-transportation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://highlandfleets.com/
created: '2026-12-03'
description: Highland Electric Fleets provides turnkey electrification‑as‑a‑service for school districts, municipalities and other commercial fleet operators in North America. It plans, procures, installs and operates electric school buses, charging infrastructure and vehicle‑to‑grid systems under long‑term contracts. The company bundles vehicles, chargers, construction, financing, operations and maintenance for a fixed annual fee, aiming to replace diesel fleets with electric ones.
json_schemas:
- name: Charger
  property_count: 11
  slug: highland-electric-transportation-charger
- name: ChargingTransaction
  property_count: 55
  slug: highland-electric-transportation-charging-transaction
- name: Depot
  property_count: 9
  slug: highland-electric-transportation-depot
- name: DepotUtilizations
  property_count: 5
  slug: highland-electric-transportation-depot-utilizations
- name: Vehicle
  property_count: 11
  slug: highland-electric-transportation-vehicle
- name: VehicleTrip
  property_count: 9
  slug: highland-electric-transportation-vehicle-trip
jsonld:
- class_count: 10
  name: Highland Electric Transportation Context
  property_count: 101
  slug: highland-electric-transportation-context
layout: provider
modified: '2026-12-03'
name: Highland Electric
nav: Providers
network: true
overview: 'Highland Electric is listed with 1 API on the [APIs.io](https://apis.io/) network: Highland Fleets API. Tagged areas include Fleet Electrification, Electric School Buses, Vehicle-to-Grid, Municipal Fleets, and Electrification-as-a-Service.


  The Highland Electric catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Highland Electric''s developer surface includes engineering blog, authentication, and 13 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Highland Electric API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: highland-electric-transportation-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 13.2
      score: 9.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.96
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 56.8
    developer_ergonomics: 14.0
    discoverability: 69.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/highland-electric-transportation/highland-electric-transportation-2026-12-08T214623.png
security:
- kind: authentication
  name: Highland Electric Authentication
  slug: highland-electric-transportation-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Highland Electric Domain Security
  slug: highland-electric-transportation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: highland-electric-transportation
tags:
- Fleet Electrification
- Electric School Buses
- Vehicle-to-Grid
- Municipal Fleets
- Electrification-as-a-Service
- Charging Infrastructure
website: https://highlandfleets.com/
---
