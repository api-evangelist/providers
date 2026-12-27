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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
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
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Opendata.cat Agentic Access
  operation_count: 9
  slug: opendata-cat-agentic-access
  summary_line: 9 operations · 1 acting
api_count: 1
apis:
- baseURL: https://opendata.cat/api
  baseurl_source: declared
  description: Cerca i consulta de datasets de dades obertes
  name: Opendata.cat Datasets API
  slug: opendata-cat-datasets-api
- baseURL: https://opendata.cat/api
  baseurl_source: declared
  description: Estadistiques d'us i cataleg
  name: Opendata.cat Estadistiques API
  slug: opendata-cat-estadistiques-api
- baseURL: https://opendata.cat/api
  baseurl_source: declared
  description: Model Context Protocol — servidor JSON-RPC
  name: Opendata.cat MCP API
  slug: opendata-cat-mcp-api
- baseURL: https://opendata.cat/api
  baseurl_source: declared
  description: Portals de transparencia i dades obertes
  name: Opendata.cat Portals API
  slug: opendata-cat-portals-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/opendata-cat/capabilities/opendata-cat-capability-edges.yml
  title: Opendata.cat Business Capability Map
  type: CapabilityMap
  url: capabilities/opendata-cat-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/opendata-cat/agentic-access/opendata-cat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opendata-cat-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/opendata-cat/rules/opendata-cat-rules.yml
  title: ''
  type: Spectral
  url: rules/opendata-cat-rules.yml
- group: design
  href: https://artifacts.apis.io/opendata-cat/json-ld/opendata-cat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opendata-cat-context.jsonld
- group: design
  href: https://artifacts.apis.io/opendata-cat/vocabulary/opendata-cat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opendata-cat-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opendata-cat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opendata-cat/data-model/opendata-cat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opendata-cat-data-model.yml
- group: design
  href: https://artifacts.apis.io/opendata-cat/errors/opendata-cat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opendata-cat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opendata-cat/conformance/opendata-cat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opendata-cat-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opendata-cat/llms/opendata-cat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opendata-cat-llms.txt
- group: build
  href: https://artifacts.apis.io/opendata-cat/mcp/opendata-cat-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/opendata-cat-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/opendata-cat/mcp/opendata-cat-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opendata-cat-mcp.yml
- group: agent
  href: https://artifacts.apis.io/opendata-cat/well-known/opendata-cat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opendata-cat-well-known.yml
- group: other
  href: https://artifacts.apis.io/opendata-cat/hosts/opendata-cat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opendata-cat-hosts.yml
- group: build
  href: https://artifacts.apis.io/opendata-cat/packages/opendata-cat-packages.yml
  title: ''
  type: SDKs
  url: packages/opendata-cat-packages.yml
- group: build
  href: https://artifacts.apis.io/opendata-cat/packages/opendata-cat-packages.yml
  title: ''
  type: Packages
  url: packages/opendata-cat-packages.yml
- group: auth
  href: https://artifacts.apis.io/opendata-cat/security/opendata-cat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opendata-cat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opendata.cat/
- group: docs
  title: ''
  type: Documentation
  url: https://opendata.cat/api/docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://opendata.cat/api/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://opendata.cat/mcp
- group: operate
  title: ''
  type: Support
  url: https://opendata.cat/consells
- group: company
  title: ''
  type: Blog
  url: https://opendata.cat
created: '2026-11-19'
description: Opendata.cat is a non‑profit association founded in 2012 to promote open data in Catalonia. It curates a catalog of over 2,800 datasets from multiple portals such as the Generalitat, Barcelona, and Renfe, providing APIs for searching, retrieving, and analyzing public data. The organization also offers training, standardization, and collaboration initiatives to foster transparency and data reuse across public administrations and citizens.
image: https://opendata.cat/og-image.png
json_schemas:
- name: DatasetFull
  property_count: 15
  slug: opendata-cat-dataset-full
- name: DatasetSummary
  property_count: 7
  slug: opendata-cat-dataset-summary
- name: Portal
  property_count: 5
  slug: opendata-cat-portal
jsonld:
- class_count: 4
  name: Opendata Cat Context
  property_count: 21
  slug: opendata-cat-context
layout: provider
mcp_servers:
- description: Remote MCP server at opendata.cat.
  name: Opendata.cat MCP Server
  slug: opendata-cat-mcp-yml
modified: '2026-11-19'
name: Opendata.cat
nav: Providers
network: true
overview: 'Opendata.cat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Datasets API, Estadistiques API, MCP API, and 1 more. Tagged areas include Company, Open Data, Non-Profit, Catalonia, and Transparency.


  The Opendata.cat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Opendata.cat''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 18 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Opendata.cat API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: opendata-cat-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 13.3
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.54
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
    contract_quality: 65.8
    developer_ergonomics: 48.1
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Opendata.cat Domain Security
  slug: opendata-cat-domain-security
  summary_line: TLSv1.2 · DNSSEC
skill_count: 1
skills:
- name: dataset-search
  slug: opendata-cat-dataset-search-skill
  url: https://artifacts.apis.io/opendata-cat/skills/opendata-cat-dataset-search-skill.md
slug: opendata-cat
tags:
- Company
- Open Data
- Non-Profit
- Catalonia
- Transparency
website: https://opendata.cat/
---
