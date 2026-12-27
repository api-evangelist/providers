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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_registry_listing: listed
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Ross Data Agentic Access
  operation_count: 27
  slug: rossdata-dev-agentic-access
  summary_line: 27 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.rossdata.dev
  baseurl_source: declared
  description: Per-table DDL, SELECT and CSV.
  name: Ross Data Exports API
  slug: rossdata-dev-exports-api
- baseURL: https://api.rossdata.dev
  baseurl_source: declared
  description: Application-layer menu facilities (screens, reports, inquiries).
  name: Ross Data Facilities API
  slug: rossdata-dev-facilities-api
- baseURL: https://api.rossdata.dev
  baseurl_source: declared
  description: Knowledge-graph neighbours and path-finding.
  name: Ross Data Graph API
  slug: rossdata-dev-graph-api
- baseURL: https://api.rossdata.dev
  baseurl_source: declared
  description: 'Field-level lineage: which column populates which, via which program (derived from DML assignment flow).'
  name: Ross Data Lineage API
  slug: rossdata-dev-lineage-api
- baseURL: https://api.rossdata.dev
  baseurl_source: declared
  description: 'Service metadata: live usage counters and the contact endpoint.'
  name: Ross Data Meta API
  slug: rossdata-dev-meta-api
- baseURL: https://api.rossdata.dev
  baseurl_source: declared
  description: Application-source program catalog (metadata only), cross-linked to tables.
  name: Ross Data Programs API
  slug: rossdata-dev-programs-api
- baseURL: https://api.rossdata.dev
  baseurl_source: declared
  description: Objects, columns, search.
  name: Ross Data Schema API
  slug: rossdata-dev-schema-api
- baseURL: https://api.rossdata.dev
  baseurl_source: declared
  description: Cross-domain search spanning schema, facilities and programs.
  name: Ross Data Search API
  slug: rossdata-dev-search-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/rossdata-dev/capabilities/rossdata-dev-capability-edges.yml
  title: Ross Data Business Capability Map
  type: CapabilityMap
  url: capabilities/rossdata-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rossdata-dev/agentic-access/rossdata-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rossdata-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rossdata-dev/rules/rossdata-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/rossdata-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/rossdata-dev/json-ld/rossdata-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rossdata-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/rossdata-dev/vocabulary/rossdata-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rossdata-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rossdata-dev/data-model/rossdata-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rossdata-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/rossdata-dev/errors/rossdata-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rossdata-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rossdata-dev/conformance/rossdata-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rossdata-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rossdata-dev/llms/rossdata-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rossdata-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/rossdata-dev/mcp/rossdata-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rossdata-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/rossdata-dev/hosts/rossdata-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rossdata-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/rossdata-dev/vendors/rossdata-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rossdata-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rossdata-dev/security/rossdata-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rossdata-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rossdata.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://api.rossdata.dev/
- group: other
  title: ''
  type: KnowledgeGraph
  url: https://kg.rossdata.dev/
- group: other
  title: ''
  type: DataDictionary
  url: https://dd.rossdata.dev/
created: '2026-11-23'
description: Ross Data provides an independent data dictionary for the Ross ERP 8.0 database schema, exposing every table, column, key, view and procedure as searchable, filterable, and exportable resources. The platform offers a REST/JSON API, an MCP server, a Knowledge Graph, and various explorer tools, all publicly accessible without authentication. It serves developers, integrators, and analysts needing detailed schema metadata for the Ross ERP system.
image: https://api.rossdata.dev/og/card?s=apex
json_schemas:
- name: FacilityDetail
  property_count: 12
  slug: rossdata-dev-facility-detail
- name: FieldLineage
  property_count: 9
  slug: rossdata-dev-field-lineage
- name: ProgramDetail
  property_count: 20
  slug: rossdata-dev-program-detail
- name: Stats
  property_count: 8
  slug: rossdata-dev-stats
- name: TableDetail
  property_count: 9
  slug: rossdata-dev-table-detail
- name: UnifiedSearchResult
  property_count: 8
  slug: rossdata-dev-unified-search-result
jsonld:
- class_count: 35
  name: Rossdata Dev Context
  property_count: 111
  slug: rossdata-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.rossdata.dev.
  name: Ross Data MCP Server
  slug: rossdata-dev-mcp-yml
modified: '2026-11-23'
name: Ross Data
nav: Providers
network: true
overview: 'Ross Data publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Exports API, Facilities API, Graph API, and 5 more. Tagged areas include Company, Data Dictionary, ERP, and Open Data.


  The Ross Data catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ross Data''s developer surface includes API reference and 16 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Ross Data API Rules
  rule_count: 50
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 5
  slug: rossdata-dev-rules
score:
  band: emerging
  composite: 25.7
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
    base: 27.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.72
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 66.7
    developer_ergonomics: 7.0
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 25.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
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
  name: Ross Data Domain Security
  slug: rossdata-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rossdata-dev
tags:
- Company
- Data Dictionary
- ERP
- Open Data
website: https://rossdata.dev/
---
