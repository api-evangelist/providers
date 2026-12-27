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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Kahve Tabela Agentic Access
  operation_count: 6
  slug: kahvetabela-com-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://kahvetabela.com
  baseurl_source: declared
  description: The Agent API from Kahve Tabela — 1 operation(s) for agent.
  name: Kahve Tabela Agent API
  slug: kahvetabela-com-agent-api
- baseURL: https://kahvetabela.com
  baseurl_source: declared
  description: The Locations API from Kahve Tabela — 1 operation(s) for locations.
  name: Kahve Tabela Locations API
  slug: kahvetabela-com-locations-api
- baseURL: https://kahvetabela.com
  baseurl_source: declared
  description: The Nearby API from Kahve Tabela — 1 operation(s) for nearby.
  name: Kahve Tabela Nearby API
  slug: kahvetabela-com-nearby-api
- baseURL: https://kahvetabela.com
  baseurl_source: declared
  description: The Partners API from Kahve Tabela — 1 operation(s) for partners.
  name: Kahve Tabela Partners API
  slug: kahvetabela-com-partners-api
- baseURL: https://kahvetabela.com
  baseurl_source: declared
  description: The Place Audio API from Kahve Tabela — 1 operation(s) for place audio.
  name: Kahve Tabela Place Audio API
  slug: kahvetabela-com-place-audio-api
- baseURL: https://kahvetabela.com
  baseurl_source: declared
  description: The Place Media API from Kahve Tabela — 1 operation(s) for place media.
  name: Kahve Tabela Place Media API
  slug: kahvetabela-com-place-media-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/kahvetabela-com/capabilities/kahvetabela-com-capability-edges.yml
  title: Kahve Tabela Business Capability Map
  type: CapabilityMap
  url: capabilities/kahvetabela-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kahvetabela-com/agentic-access/kahvetabela-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kahvetabela-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kahvetabela-com/rules/kahvetabela-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kahvetabela-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kahvetabela-com/json-ld/kahvetabela-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kahvetabela-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kahvetabela-com/vocabulary/kahvetabela-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kahvetabela-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kahvetabela-com/data-model/kahvetabela-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kahvetabela-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/kahvetabela-com/errors/kahvetabela-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kahvetabela-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kahvetabela-com/conformance/kahvetabela-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kahvetabela-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kahvetabela-com/llms/kahvetabela-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kahvetabela-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kahvetabela-com/a2a/kahvetabela-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kahvetabela-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/kahvetabela-com/mcp/kahvetabela-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kahvetabela-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kahvetabela-com/well-known/kahvetabela-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kahvetabela-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kahvetabela-com/hosts/kahvetabela-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kahvetabela-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kahvetabela-com/vendors/kahvetabela-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kahvetabela-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kahvetabela-com/authentication/kahvetabela-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kahvetabela-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kahvetabela-com/security/kahvetabela-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kahvetabela-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kahvetabela.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://kahvetabela.com/.well-known/agent-skills/index.json
created: '2026-11-13'
description: Kahve Tabela is a Turkish cultural heritage platform that aggregates and presents over 30,000 historical sites, landmarks, and regional culinary spots across all 81 provinces. Users can explore maps, track visits, earn badges, and contribute to open data sourced from OpenStreetMap and Wikidata. The service offers multilingual support (Turkish and English) and integrates open licenses for its media content.
image: https://kahvetabela.com/api/wm-image?url=https%3A%2F%2Fupload.wikimedia.org%2Fwikipedia%2Fcommons%2F2%2F22%2FHagia_Sophia_Mars_2013.jpg
json_schemas:
- name: LocationListResponse
  property_count: 3
  slug: kahvetabela-com-location-list-response
- name: NearbyResponse
  property_count: 1
  slug: kahvetabela-com-nearby-response
- name: PlaceMedia
  property_count: 3
  slug: kahvetabela-com-place-media
jsonld:
- class_count: 4
  name: Kahvetabela Com Context
  property_count: 11
  slug: kahvetabela-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at kahvetabela.com.
  name: Kahve Tabela MCP Server
  slug: kahvetabela-com-mcp-yml
modified: '2026-11-13'
name: Kahve Tabela
nav: Providers
network: true
overview: 'Kahve Tabela publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Agent API, Locations API, Nearby API, and 3 more. Tagged areas include Cultural Heritage, Mapping, Open Data, Turkey, and Travel.


  The Kahve Tabela catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kahve Tabela''s developer surface includes authentication and 17 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Kahve Tabela API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: kahvetabela-com-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.14
      facet: regulatory
      mean: 13.3
      score: 12.4
      weight: 0.15
    base: 30.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.21
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 62.5
    developer_ergonomics: 17.9
    discoverability: 85.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/kahvetabela-com/kahvetabela-com-2026-12-08T222321.png
security:
- kind: authentication
  name: Kahve Tabela Authentication
  slug: kahvetabela-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kahve Tabela Domain Security
  slug: kahvetabela-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kahvetabela-com
tags:
- Cultural Heritage
- Mapping
- Open Data
- Turkey
- Travel
website: https://kahvetabela.com/
---
