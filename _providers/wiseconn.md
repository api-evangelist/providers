---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    event_surface_described: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: WiseConn Agentic Access
  operation_count: 60
  slug: wiseconn-agentic-access
  summary_line: 60 operations · 16 acting
api_count: 2
apis:
- baseURL: https://api.wiseconn.com
  baseurl_source: declared
  description: <h2>Alarms types</h2> The system supports different types of Alarms, those are mentioned in the following list <ul><li>Low Level</li><li>High Level</li><li>Continuos Level</li><li>Inyector Flow</li><l
  name: WiseConn Alarms API
  slug: wiseconn-alarms-api
- baseURL: https://api.wiseconn.com
  baseurl_source: declared
  description: <h2>Alerts types</h2> The system supports different types of Alerts, those are mentioned in the following list <ul><li>Sensor measurements out of range (low or high)</li><li>Active pressure switch wit
  name: WiseConn Alerts API
  slug: wiseconn-alerts-api
- baseURL: https://opendata.wiseconn.com/
  baseurl_source: declared
  description: The Data API from WiseConn, for data.
  name: WiseConn Data API
  slug: wiseconn-data-api
- baseURL: https://api.wiseconn.com
  baseurl_source: declared
  description: DGA (Dirección General de Aguas) water rights monitoring endpoints. Provides access to DGA works associated with farms and their historical measurement data submissions.
  name: WiseConn DGA API
  slug: wiseconn-dga-api
- baseURL: https://api.wiseconn.com
  baseurl_source: declared
  description: The Farms API from WiseConn, for farms.
  name: WiseConn Farms API
  slug: wiseconn-farms-api
- baseURL: https://api.wiseconn.com
  baseurl_source: declared
  description: The Flushing API from WiseConn, for flushing.
  name: WiseConn Flushing API
  slug: wiseconn-flushing-api
- baseURL: https://api.wiseconn.com
  baseurl_source: declared
  description: The Hydraulics API from WiseConn, for hydraulics.
  name: WiseConn Hydraulics API
  slug: wiseconn-hydraulics-api
- baseURL: https://api.wiseconn.com
  baseurl_source: declared
  description: 'Regarding on the permision that the API user can have, he can just read the irrigation, propose them or take Full control of the irrigations. If the user has propose permission, he can update propose '
  name: WiseConn Irrigations API
  slug: wiseconn-irrigations-api
- baseURL: https://api.wiseconn.com
  baseurl_source: declared
  description: <h2>Measurement ID</h2>All Sensors and Irrigation Data available from API-Dropcontrol are explained and detailed in the following table.<br/><table><thead><tr><th>Index Type</th><th>Group</th><th>Deta
  name: WiseConn Measures API
  slug: wiseconn-measures-api
- baseURL: https://api.wiseconn.com
  baseurl_source: declared
  description: The Nodes API from WiseConn, for nodes.
  name: WiseConn Nodes API
  slug: wiseconn-nodes-api
- baseURL: https://api.wiseconn.com
  baseurl_source: declared
  description: The Pump Systems API from WiseConn, for pump systems.
  name: WiseConn Pump Systems API
  slug: wiseconn-pump-systems-api
- baseURL: https://opendata.wiseconn.com/
  baseurl_source: declared
  description: The Stations API from WiseConn, for stations.
  name: WiseConn Stations API
  slug: wiseconn-stations-api
- baseURL: https://api.wiseconn.com
  baseurl_source: declared
  description: The Zones API from WiseConn, for zones.
  name: WiseConn Zones API
  slug: wiseconn-zones-api
artifact_total: 29
common:
- group: agent
  href: https://artifacts.apis.io/wiseconn/agentic-access/wiseconn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wiseconn-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/wiseconn/rate-limits/wiseconn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wiseconn-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wiseconn/rules/wiseconn-rules.yml
  title: ''
  type: Spectral
  url: rules/wiseconn-rules.yml
- group: design
  href: https://artifacts.apis.io/wiseconn/json-ld/wiseconn-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wiseconn-context.jsonld
- group: design
  href: https://artifacts.apis.io/wiseconn/vocabulary/wiseconn-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wiseconn-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wiseconn/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wiseconn/data-model/wiseconn-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wiseconn-data-model.yml
- group: operate
  href: https://artifacts.apis.io/wiseconn/changelog/wiseconn-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wiseconn-changelog.yml
- group: design
  href: https://artifacts.apis.io/wiseconn/conventions/wiseconn-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wiseconn-conventions.yml
- group: operate
  href: https://artifacts.apis.io/wiseconn/lifecycle/wiseconn-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/wiseconn-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wiseconn/lifecycle/wiseconn-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wiseconn-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wiseconn/errors/wiseconn-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wiseconn-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wiseconn/conformance/wiseconn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wiseconn-conformance.yml
- group: other
  href: https://artifacts.apis.io/wiseconn/overlays/wiseconn-api-wiseconn-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wiseconn-api-wiseconn-overlay.yaml
- group: other
  href: https://artifacts.apis.io/wiseconn/hosts/wiseconn-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wiseconn-hosts.yml
- group: build
  href: https://artifacts.apis.io/wiseconn/integrations/wiseconn-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wiseconn-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wiseconn/vendors/wiseconn-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wiseconn-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wiseconn/authentication/wiseconn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wiseconn-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wiseconn/security/wiseconn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wiseconn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wiseconn.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.wiseconn.com/
- group: operate
  title: ''
  type: Support
  url: https://support.wiseconn.com/en/support/home
- group: company
  title: ''
  type: Blog
  url: https://wiseconn.com/news-articles/
- group: start
  title: ''
  type: Login
  url: https://www.dropcontrol.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wiseconn-usa/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@wiseconn
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/wiseconn/
created: '2026-12-25'
description: WiseConn (WiseConn Engineering) is an agricultural technology company founded in Chile in 2006, with offices in Fresno, California and Las Condes, Santiago, that builds wireless irrigation automation for farms. Its DropControl web and mobile platform, paired with its own radio controllers and monitoring nodes (C1, V1, M1, X1), lets growers schedule irrigation and fertigation, follow soil moisture, weather and satellite NDVI imagery, and control valves and pumps remotely. WiseConn runs an Integrator Site at developers.wiseconn.com that publishes OpenAPI documentation for its API Wiseconn REST API (api.wiseconn.com, keys issued by WiseConn Support) and an Open Data weather-station API (opendata.wiseconn.com).
image: https://wiseconn.com/wp-content/uploads/2024/10/897x169-wiseconn-logo.webp
json_schemas:
- name: data
  property_count: 2
  slug: wiseconn-data
- name: irrigationToCreate
  property_count: 11
  slug: wiseconn-irrigation-to-create
- name: irrigationToUpdate
  property_count: 10
  slug: wiseconn-irrigation-to-update
- name: measure
  property_count: 22
  slug: wiseconn-measure
- name: realIrrigation
  property_count: 22
  slug: wiseconn-real-irrigation
- name: scheduledIrrigation
  property_count: 21
  slug: wiseconn-scheduled-irrigation
- name: station
  property_count: 5
  slug: wiseconn-station
- name: zone
  property_count: 34
  slug: wiseconn-zone
jsonld:
- class_count: 50
  name: Wiseconn Context
  property_count: 172
  slug: wiseconn-context
layout: provider
modified: '2026-12-25'
name: WiseConn
nav: Providers
network: true
overview: 'WiseConn publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Alarms API, Alerts API, Data API, and 10 more. Tagged areas include Company, Agriculture, Irrigation, IoT, and Water Management.


  The WiseConn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WiseConn''s developer surface includes changelog, authentication, documentation, support, engineering blog, YouTube channel, and 21 more developer resources.'
plans:
- name: WiseConn Plans Pricing
  plan_count: 0
  slug: wiseconn-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: WiseConn Rate Limits
  slug: wiseconn-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: WiseConn API Rules
  rule_count: 56
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 8
  slug: wiseconn-rules
score:
  band: thin
  composite: 39.2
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
    base: 40.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.24
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 29.7
    discoverability: 66.1
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WiseConn Authentication
  slug: wiseconn-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: WiseConn Domain Security
  slug: wiseconn-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: wiseconn-weather-station-data
  slug: wiseconn-weather-station-data
  url: https://artifacts.apis.io/wiseconn/skills/wiseconn-weather-station-data.md
slug: wiseconn
tags:
- Company
- Agriculture
- Irrigation
- IoT
- Water Management
- Precision Agriculture
website: https://wiseconn.com/
---
