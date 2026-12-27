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
    auth_clarity: bearer
    cli: na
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Fluvigil Agentic Access
  operation_count: 25
  slug: fluvigil-de-agentic-access
  summary_line: 25 operations
api_count: 1
apis:
- baseURL: /api/v1
  baseurl_source: spec
  description: The Flood Situation API from Fluvigil — 2 operation(s) for flood situation.
  name: Fluvigil Flood Situation API
  slug: fluvigil-de-flood-situation-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The Health API from Fluvigil — 1 operation(s) for health.
  name: Fluvigil Health API
  slug: fluvigil-de-health-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The Me API from Fluvigil — 1 operation(s) for me.
  name: Fluvigil Me API
  slug: fluvigil-de-me-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The Rivers API from Fluvigil — 1 operation(s) for rivers.
  name: Fluvigil Rivers API
  slug: fluvigil-de-rivers-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The Sources API from Fluvigil — 2 operation(s) for sources.
  name: Fluvigil Sources API
  slug: fluvigil-de-sources-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The Stations API from Fluvigil — 17 operation(s) for stations.
  name: Fluvigil Stations API
  slug: fluvigil-de-stations-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The Stats API from Fluvigil — 1 operation(s) for stats.
  name: Fluvigil Stats API
  slug: fluvigil-de-stats-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/fluvigil-de/capabilities/fluvigil-de-capability-edges.yml
  title: Fluvigil Business Capability Map
  type: CapabilityMap
  url: capabilities/fluvigil-de-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fluvigil-de/agentic-access/fluvigil-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fluvigil-de-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fluvigil-de/plans/fluvigil-de-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fluvigil-de-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fluvigil-de/rules/fluvigil-de-rules.yml
  title: ''
  type: Spectral
  url: rules/fluvigil-de-rules.yml
- group: design
  href: https://artifacts.apis.io/fluvigil-de/json-ld/fluvigil-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fluvigil-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/fluvigil-de/vocabulary/fluvigil-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fluvigil-de-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fluvigil-de/data-model/fluvigil-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fluvigil-de-data-model.yml
- group: design
  href: https://artifacts.apis.io/fluvigil-de/errors/fluvigil-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fluvigil-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fluvigil-de/conformance/fluvigil-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fluvigil-de-conformance.yml
- group: other
  href: https://artifacts.apis.io/fluvigil-de/hosts/fluvigil-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fluvigil-de-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fluvigil.de/terms
- group: start
  title: ''
  type: SignUp
  url: https://fluvigil.de/register
- group: commercial
  title: ''
  type: Pricing
  url: https://fluvigil.de/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://fluvigil.de/docs/api
- group: auth
  href: https://artifacts.apis.io/fluvigil-de/authentication/fluvigil-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fluvigil-de-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fluvigil-de/security/fluvigil-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluvigil-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fluvigil.de/
created: '2026-11-08'
description: Fluvigil provides real-time water level data for rivers and flood situations across Germany and neighboring countries. The service offers a map with over 8,900 stations, historical data, alerts, and a public JSON API for developers to integrate water level information into applications.
json_schemas:
- name: FloodSituationResponse
  property_count: 2
  slug: fluvigil-de-flood-situation-response
- name: PeriodStatistics
  property_count: 8
  slug: fluvigil-de-period-statistics
- name: SourceNotice
  property_count: 18
  slug: fluvigil-de-source-notice
- name: StationDetail
  property_count: 31
  slug: fluvigil-de-station-detail
- name: StationListItem
  property_count: 21
  slug: fluvigil-de-station-list-item
- name: StationMapItem
  property_count: 11
  slug: fluvigil-de-station-map-item
jsonld:
- class_count: 17
  name: Fluvigil De Context
  property_count: 78
  slug: fluvigil-de-context
layout: provider
modified: '2026-11-08'
name: Fluvigil
nav: Providers
network: true
overview: 'Fluvigil publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Flood Situation API, Health API, Me API, and 4 more. Tagged areas include Water, Environment, Data, and Germany.


  The Fluvigil catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fluvigil''s developer surface includes signup flow, pricing, API reference, authentication, and 13 more developer resources.'
plans:
- name: Fluvigil Plans Pricing
  plan_count: 4
  slug: fluvigil-de-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Fluvigil API Rules
  rule_count: 48
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 5
  slug: fluvigil-de-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 38.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.34
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 12.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 66.9
    developer_ergonomics: 18.6
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 38.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fluvigil-de/fluvigil-de-2026-12-08T210141.png
security:
- kind: authentication
  name: Fluvigil Authentication
  slug: fluvigil-de-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Fluvigil Domain Security
  slug: fluvigil-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fluvigil-de
tags:
- Water
- Environment
- Data
- Germany
website: https://fluvigil.de/
---
