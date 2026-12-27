---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: TravelType Agentic Access
  operation_count: 7
  slug: traveltype-app-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://traveltype.app
  baseurl_source: declared
  description: The Public API from TravelType — 7 operation(s) for public.
  name: TravelType Public API
  slug: traveltype-app-public-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/traveltype-app/capabilities/traveltype-app-capability-edges.yml
  title: TravelType Business Capability Map
  type: CapabilityMap
  url: capabilities/traveltype-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/traveltype-app/agentic-access/traveltype-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/traveltype-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/traveltype-app/rules/traveltype-app-rules.yml
  title: ''
  type: Spectral
  url: rules/traveltype-app-rules.yml
- group: design
  href: https://artifacts.apis.io/traveltype-app/json-ld/traveltype-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/traveltype-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/traveltype-app/vocabulary/traveltype-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/traveltype-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/traveltype-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/traveltype-app/data-model/traveltype-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/traveltype-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/traveltype-app/errors/traveltype-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/traveltype-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/traveltype-app/conformance/traveltype-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/traveltype-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/traveltype-app/llms/traveltype-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/traveltype-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/traveltype-app/mcp/traveltype-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/traveltype-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/traveltype-app/hosts/traveltype-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/traveltype-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/traveltype-app/vendors/traveltype-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/traveltype-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://traveltype.app/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://traveltype.app/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://traveltype.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://traveltype.app/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://traveltype.app/developers
- group: auth
  href: https://artifacts.apis.io/traveltype-app/security/traveltype-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traveltype-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://traveltype.app/
created: '2026-11-26'
description: TravelType provides a public read‑only JSON API that offers detailed information about places, cities, and countries worldwide. Users can search points of interest, retrieve city and country data, and explore travel archetypes without needing an account. The service emphasizes privacy‑by‑default, GDPR compliance, and open data licensing (CC‑BY 4.0). It aims to help travelers discover personalized recommendations based on their tastes, all via a simple, CORS‑open API.
image: https://traveltype.app/api/og
json_schemas:
- name: CityDetail
  property_count: 11
  slug: traveltype-app-city-detail
- name: CityList
  property_count: 4
  slug: traveltype-app-city-list
- name: CountryDetail
  property_count: 8
  slug: traveltype-app-country-detail
- name: CountrySummary
  property_count: 7
  slug: traveltype-app-country-summary
- name: PoiList
  property_count: 2
  slug: traveltype-app-poi-list
- name: Poi
  property_count: 16
  slug: traveltype-app-poi
jsonld:
- class_count: 7
  name: Traveltype App Context
  property_count: 32
  slug: traveltype-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at traveltype.app.
  name: TravelType MCP Server
  slug: traveltype-app-mcp-yml
modified: '2026-11-26'
name: TravelType
nav: Providers
network: true
overview: 'TravelType publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Company, Travel, Data, and Open Data.


  The TravelType catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TravelType''s developer surface includes changelog, API reference, and 18 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: TravelType API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: traveltype-app-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 13.3
      score: 14.3
      weight: 0.15
    base: 43.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.55
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 42.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 35.6
    contract_quality: 72.8
    developer_ergonomics: 27.2
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: TravelType Domain Security
  slug: traveltype-app-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: traveltype-app-main
  slug: traveltype-app-main
  url: https://artifacts.apis.io/traveltype-app/skills/traveltype-app-main.md
slug: traveltype-app
tags:
- Company
- Travel
- Data
- Open Data
website: https://traveltype.app/
---
