---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: EVStationData Agentic Access
  operation_count: 6
  slug: evstationdata-com-agentic-access
  summary_line: 6 operations
api_count: 3
apis:
- baseURL: https://evstationdata.com
  baseurl_source: declared
  description: The Changes API from EVStationData, for changes.
  name: EVStationData Changes API
  slug: evstationdata-com-changes-api
- baseURL: https://evstationdata.com
  baseurl_source: declared
  description: The Coverage API from EVStationData, for coverage.
  name: EVStationData Coverage API
  slug: evstationdata-com-coverage-api
- baseURL: https://evstationdata.com
  baseurl_source: declared
  description: The Export API from EVStationData, for export.
  name: EVStationData Export API
  slug: evstationdata-com-export-api
- baseURL: https://evstationdata.com
  baseurl_source: declared
  description: The Stations API from EVStationData, for stations.
  name: EVStationData Stations API
  slug: evstationdata-com-stations-api
- baseURL: https://evstationdata.com
  baseurl_source: declared
  description: The Status API from EVStationData, for status.
  name: EVStationData Status API
  slug: evstationdata-com-status-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/evstationdata-com/agentic-access/evstationdata-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evstationdata-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/evstationdata-com/rate-limits/evstationdata-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evstationdata-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/evstationdata-com/plans/evstationdata-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evstationdata-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/evstationdata-com/rules/evstationdata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/evstationdata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/evstationdata-com/json-ld/evstationdata-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/evstationdata-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/evstationdata-com/vocabulary/evstationdata-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/evstationdata-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/evstationdata-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/evstationdata-com/data-model/evstationdata-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/evstationdata-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/evstationdata-com/conventions/evstationdata-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/evstationdata-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/evstationdata-com/authentication/evstationdata-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evstationdata-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/evstationdata-com/lifecycle/evstationdata-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/evstationdata-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/evstationdata-com/lifecycle/evstationdata-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/evstationdata-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/evstationdata-com/errors/evstationdata-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/evstationdata-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/evstationdata-com/conformance/evstationdata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evstationdata-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/evstationdata-com/llms/evstationdata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evstationdata-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/evstationdata-com/well-known/evstationdata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evstationdata-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/evstationdata-com/hosts/evstationdata-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/evstationdata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/evstationdata-com/vendors/evstationdata-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/evstationdata-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/evstationdata-com/security/evstationdata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evstationdata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evstationdata.com
- group: docs
  title: ''
  type: Documentation
  url: https://evstationdata.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://evstationdata.com/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://evstationdata.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://evstationdata.com/status
- group: commercial
  title: ''
  type: Pricing
  url: https://evstationdata.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://evstationdata.com/account
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evstationdata
- group: start
  title: ''
  type: GettingStarted
  url: https://evstationdata.com/guides
created: '2026-12-24'
description: EVStationData is a read-only REST API for public electric-vehicle charging stations across the United States, the United Kingdom, Europe and beyond. Each station is returned in one JSON format with its position, operator, plug types, power ratings, and — where the operator publishes them — prices and live availability. Keys are sent as a bearer token; a free plan is offered with commercial use included and no card required.
image: https://evstationdata.com/share.png
json_schemas:
- name: Change
  property_count: 0
  slug: evstationdata-com-change
- name: Coverage
  property_count: 3
  slug: evstationdata-com-coverage
- name: ExportStation
  property_count: 13
  slug: evstationdata-com-export-station
- name: SearchResults
  property_count: 3
  slug: evstationdata-com-search-results
- name: Station
  property_count: 15
  slug: evstationdata-com-station
- name: Status
  property_count: 2
  slug: evstationdata-com-status
jsonld:
- class_count: 7
  name: Evstationdata Com Context
  property_count: 29
  slug: evstationdata-com-context
layout: provider
modified: '2026-12-24'
name: EVStationData
nav: Providers
network: true
overview: 'EVStationData publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Changes API, Coverage API, Export API, and 2 more. Tagged areas include Electric Vehicles, EV Charging, Charging Stations, Mobility, and Transportation.


  The EVStationData catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EVStationData''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, signup flow, getting-started guide, and 21 more developer resources.'
plans:
- name: EVStationData Plans Pricing
  plan_count: 4
  slug: evstationdata-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 12
  name: EVStationData Rate Limits
  slug: evstationdata-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: EVStationData API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: evstationdata-com-rules
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 13.2
      score: 10.5
      weight: 0.15
    base: 59.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.87
  coverage:
    artifact_dirs: 30
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 81.0
    developer_ergonomics: 48.8
    discoverability: 89.3
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: EVStationData Authentication
  slug: evstationdata-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EVStationData Domain Security
  slug: evstationdata-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: evstationdata-com-ev-charging-stations
  slug: evstationdata-com-ev-charging-stations
  url: https://artifacts.apis.io/evstationdata-com/skills/evstationdata-com-ev-charging-stations.md
slug: evstationdata-com
tags:
- Electric Vehicles
- EV Charging
- Charging Stations
- Mobility
- Transportation
- Geolocation
- Mapping
website: https://evstationdata.com
---
