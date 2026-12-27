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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ludoteca-dev Agentic Access
  operation_count: 12
  slug: ludoteca-dev-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://ludoteca.dev/api/v1
  baseurl_source: declared
  description: 'Buscar fichas por su id en una tienda u otra base de datos. | fuente | nombre | id | ejemplo | |---|---|---|---| | `steam` | Steam | appid | `774361` | | `epic` | Epic Games Store | slug de la URL de '
  name: ludoteca-dev Equivalencias API
  slug: ludoteca-dev-equivalencias-api
- baseURL: https://ludoteca.dev/api/v1
  baseurl_source: declared
  description: Una ficha completa
  name: ludoteca-dev Fichas API
  slug: ludoteca-dev-fichas-api
- baseURL: https://ludoteca.dev/api/v1
  baseurl_source: declared
  description: Búsquedas, empresas y cifras
  name: ludoteca-dev Listados API
  slug: ludoteca-dev-listados-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/ludoteca-dev/capabilities/ludoteca-dev-capability-edges.yml
  title: ludoteca-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/ludoteca-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ludoteca-dev/agentic-access/ludoteca-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ludoteca-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ludoteca-dev/rules/ludoteca-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/ludoteca-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/ludoteca-dev/json-ld/ludoteca-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ludoteca-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/ludoteca-dev/vocabulary/ludoteca-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ludoteca-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ludoteca-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ludoteca-dev/data-model/ludoteca-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ludoteca-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/ludoteca-dev/errors/ludoteca-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ludoteca-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ludoteca-dev/conformance/ludoteca-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ludoteca-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ludoteca-dev/mcp/ludoteca-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ludoteca-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/ludoteca-dev/hosts/ludoteca-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ludoteca-dev-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ludoteca.dev/privacidad
- group: auth
  href: https://artifacts.apis.io/ludoteca-dev/security/ludoteca-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ludoteca-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ludoteca.dev/
created: '2026-11-17'
description: 'ludoteca-dev is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://ludoteca.dev/assets/og.png
json_schemas:
- name: Empresa
  property_count: 8
  slug: ludoteca-dev-empresa
- name: JuegoLote
  property_count: 9
  slug: ludoteca-dev-juego-lote
- name: Juego
  property_count: 33
  slug: ludoteca-dev-juego
jsonld:
- class_count: 10
  name: Ludoteca Dev Context
  property_count: 53
  slug: ludoteca-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at ludoteca.dev.
  name: ludoteca-dev MCP Server
  slug: ludoteca-dev-mcp-yml
modified: '2026-11-17'
name: ludoteca-dev
nav: Providers
network: true
overview: 'ludoteca-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Equivalencias API, Fichas API, and Listados API. Tagged areas include Video Games, Public APIs, and Open Data.


  The ludoteca-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: ludoteca-dev API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: ludoteca-dev-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.75
      facet: regulatory
      mean: 13.3
      score: 8.3
      weight: 0.15
    base: 29.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.73
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 67.7
    developer_ergonomics: 6.3
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ludoteca-dev/ludoteca-dev-2026-12-08T225514.png
security:
- kind: domain-security
  name: ludoteca-dev Domain Security
  slug: ludoteca-dev-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: search
  slug: ludoteca-dev-search
  url: https://artifacts.apis.io/ludoteca-dev/skills/ludoteca-dev-search.md
slug: ludoteca-dev
tags:
- Video Games
- Public APIs
- Open Data
website: https://ludoteca.dev/
---
