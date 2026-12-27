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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Weather of Record Agentic Access
  operation_count: 10
  slug: weatherofrecord-com-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- baseURL: https://weatherofrecord.com
  baseurl_source: declared
  description: The Forecast API from Weather of Record, for forecast.
  name: Weather of Record Forecast API
  slug: weatherofrecord-com-forecast-api
- baseURL: https://weatherofrecord.com
  baseurl_source: declared
  description: The Keys API from Weather of Record, for keys.
  name: Weather of Record Keys API
  slug: weatherofrecord-com-keys-api
- baseURL: https://weatherofrecord.com
  baseurl_source: declared
  description: The Lookups API from Weather of Record, for lookups.
  name: Weather of Record Lookups API
  slug: weatherofrecord-com-lookups-api
- baseURL: https://weatherofrecord.com
  baseurl_source: declared
  description: The Openapi.json API from Weather of Record, for openapi.json.
  name: Weather of Record Openapi.json API
  slug: weatherofrecord-com-openapi-json-api
- baseURL: https://weatherofrecord.com
  baseurl_source: declared
  description: The Storms API from Weather of Record, for storms.
  name: Weather of Record Storms API
  slug: weatherofrecord-com-storms-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/weatherofrecord-com/capabilities/weatherofrecord-com-capability-edges.yml
  title: Weather of Record Business Capability Map
  type: CapabilityMap
  url: capabilities/weatherofrecord-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/weatherofrecord-com/agentic-access/weatherofrecord-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weatherofrecord-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/weatherofrecord-com/rules/weatherofrecord-com-rules.yml
  title: ''
  type: Spectral
  url: rules/weatherofrecord-com-rules.yml
- group: design
  href: https://artifacts.apis.io/weatherofrecord-com/json-ld/weatherofrecord-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/weatherofrecord-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/weatherofrecord-com/vocabulary/weatherofrecord-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/weatherofrecord-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/weatherofrecord-com/data-model/weatherofrecord-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/weatherofrecord-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/weatherofrecord-com/errors/weatherofrecord-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/weatherofrecord-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/weatherofrecord-com/conformance/weatherofrecord-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/weatherofrecord-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/weatherofrecord-com/llms/weatherofrecord-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weatherofrecord-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/weatherofrecord-com/mcp/weatherofrecord-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/weatherofrecord-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/weatherofrecord-com/well-known/weatherofrecord-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/weatherofrecord-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/weatherofrecord-com/hosts/weatherofrecord-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/weatherofrecord-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/weatherofrecord-com/authentication/weatherofrecord-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weatherofrecord-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/weatherofrecord-com/security/weatherofrecord-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weatherofrecord-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://weatherofrecord.com/
- group: docs
  title: ''
  type: APIReference
  url: https://weatherofrecord.com/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://weatherofrecord.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://weatherofrecord.com/privacy
created: '2026-11-28'
description: Weather of Record provides public weather record reports for a specific address and date, aggregating data from the National Weather Service, NCEI, airport stations, and volunteer gauges. Users receive a compiled PDF report with source citations, useful for property loss assessments, insurance, and historical research.
image: https://weatherofrecord.com/img/share-card.png
json_schemas:
- name: CountyStorms
  property_count: 16
  slug: weatherofrecord-com-county-storms
jsonld:
- class_count: 2
  name: Weatherofrecord Com Context
  property_count: 18
  slug: weatherofrecord-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at weatherofrecord.com.
  name: Weather of Record MCP Server
  slug: weatherofrecord-com-mcp-yml
modified: '2026-11-28'
name: Weather of Record
nav: Providers
network: true
overview: 'Weather of Record publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Forecast API, Keys API, Lookups API, and 2 more. Tagged areas include Weather, Records, Data, and Insurance.


  The Weather of Record catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Weather of Record''s developer surface includes authentication, API reference, and 16 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Weather of Record API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: weatherofrecord-com-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 16.6
      score: 16.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.83
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 18.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Weather of Record Authentication
  slug: weatherofrecord-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Weather of Record Domain Security
  slug: weatherofrecord-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: weatherofrecord-com
tags:
- Weather
- Records
- Data
- Insurance
website: https://weatherofrecord.com/
---
