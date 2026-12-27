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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Open Archives Agentic Access
  operation_count: 21
  slug: openarchieven-nl-agentic-access
  summary_line: 21 operations
api_count: 1
apis:
- baseURL: https://api.openarchieven.nl/1.1
  baseurl_source: declared
  description: Search and retrieve individual genealogical records
  name: Open Archives Records API
  slug: openarchieven-nl-records-api
- baseURL: https://api.openarchieven.nl/1.1
  baseurl_source: declared
  description: Related contextual data such as historical weather and census information
  name: Open Archives Related API
  slug: openarchieven-nl-related-api
- baseURL: https://api.openarchieven.nl/1.1
  baseurl_source: declared
  description: Statistical data about archives, source types, event types, names and professions
  name: Open Archives Stats API
  slug: openarchieven-nl-stats-api
- baseURL: https://api.openarchieven.nl/1.1
  baseurl_source: declared
  description: Search, browse and retrieve transcriptions of historical documents
  name: Open Archives Transcriptions API
  slug: openarchieven-nl-transcriptions-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/openarchieven-nl/capabilities/openarchieven-nl-capability-edges.yml
  title: Open Archives Business Capability Map
  type: CapabilityMap
  url: capabilities/openarchieven-nl-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/openarchieven-nl/well-known/openarchieven-nl-genealogie-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openarchieven-nl-genealogie-security.txt
- group: agent
  href: https://artifacts.apis.io/openarchieven-nl/agentic-access/openarchieven-nl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openarchieven-nl-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/openarchieven-nl/rules/openarchieven-nl-rules.yml
  title: ''
  type: Spectral
  url: rules/openarchieven-nl-rules.yml
- group: design
  href: https://artifacts.apis.io/openarchieven-nl/json-ld/openarchieven-nl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openarchieven-nl-context.jsonld
- group: design
  href: https://artifacts.apis.io/openarchieven-nl/vocabulary/openarchieven-nl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openarchieven-nl-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openarchieven-nl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openarchieven-nl/data-model/openarchieven-nl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openarchieven-nl-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://genealogie.coret.org/en/beleid/responsible_disclosure.php
- group: design
  href: https://artifacts.apis.io/openarchieven-nl/errors/openarchieven-nl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openarchieven-nl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openarchieven-nl/conformance/openarchieven-nl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openarchieven-nl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openarchieven-nl/llms/openarchieven-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openarchieven-nl-llms.txt
- group: other
  href: https://artifacts.apis.io/openarchieven-nl/a2a/openarchieven-nl-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/openarchieven-nl-a2a.yml
- group: auth
  href: https://artifacts.apis.io/openarchieven-nl/well-known/openarchieven-nl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openarchieven-nl-security.txt
- group: auth
  href: https://artifacts.apis.io/openarchieven-nl/well-known/openarchieven-nl-openarchieven-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openarchieven-nl-openarchieven-security.txt
- group: agent
  href: https://artifacts.apis.io/openarchieven-nl/well-known/openarchieven-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openarchieven-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/openarchieven-nl/hosts/openarchieven-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openarchieven-nl-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://www.openarchieven.nl/help/
- group: docs
  title: ''
  type: APIReference
  url: https://www.openarchieven.nl/api/docs/
- group: auth
  href: https://artifacts.apis.io/openarchieven-nl/security/openarchieven-nl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openarchieven-nl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openarchieven-nl/security/openarchieven-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openarchieven-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openarchieven.nl/
created: '2026-11-19'
description: Open Archives (openarchieven.nl) provides a searchable platform for genealogical records, transcriptions, and prayer cards from Dutch archives and historical societies. Users can explore millions of individual entries, browse by surnames, places, and occupations, and access various collections in multiple languages.
image: https://www.openarchieven.nl/assets/img/oa/logo200x200-nl.png
json_schemas:
- name: A2ARecord
  property_count: 4
  slug: openarchieven-nl-a2-arecord
- name: BreakdownResponse
  property_count: 5
  slug: openarchieven-nl-breakdown-response
- name: CensusResponse
  property_count: 2
  slug: openarchieven-nl-census-response
- name: TranscriptionResponse
  property_count: 10
  slug: openarchieven-nl-transcription-response
- name: TranscriptionSearchResponse
  property_count: 2
  slug: openarchieven-nl-transcription-search-response
- name: WeatherMeasurement
  property_count: 12
  slug: openarchieven-nl-weather-measurement
jsonld:
- class_count: 34
  name: Openarchieven Nl Context
  property_count: 83
  slug: openarchieven-nl-context
layout: provider
modified: '2026-11-19'
name: Open Archives
nav: Providers
network: true
overview: 'Open Archives publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Records API, Related API, Stats API, and 1 more. Tagged areas include Genealogy, Archives, Dutch, Open Data, and Search.


  The Open Archives catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Open Archives'' developer surface includes support, API reference, and 20 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Open Archives API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 2
  slug: openarchieven-nl-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 13.3
      score: 21.3
      weight: 0.15
    base: 33.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.87
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 71.3
    developer_ergonomics: 17.9
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Open Archives Domain Security
  slug: openarchieven-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Open Archives Vulnerability Disclosure
  slug: openarchieven-nl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: openarchieven-nl
tags:
- Genealogy
- Archives
- Dutch
- Open Data
- Search
website: https://openarchieven.nl/
---
