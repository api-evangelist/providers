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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: EntityIndex.ai Agentic Access
  operation_count: 10
  slug: entityindex-ai-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 1
apis:
- baseURL: https://entityindex.ai
  baseurl_source: declared
  description: Lists and records of verified businesses.
  name: EntityIndex.ai Entities API
  slug: entityindex-ai-entities-api
- baseURL: https://entityindex.ai
  baseurl_source: declared
  description: Discovery of countries, verticals and schemas.
  name: EntityIndex.ai Index API
  slug: entityindex-ai-index-api
- baseURL: https://entityindex.ai
  baseurl_source: declared
  description: Model Context Protocol endpoint (JSON-RPC 2.0 over Streamable HTTP).
  name: EntityIndex.ai MCP API
  slug: entityindex-ai-mcp-api
- baseURL: https://entityindex.ai
  baseurl_source: declared
  description: Restaurants vertical
  name: EntityIndex.ai Restaurants API
  slug: entityindex-ai-restaurants-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/entityindex-ai/capabilities/entityindex-ai-capability-edges.yml
  title: EntityIndex.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/entityindex-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/entityindex-ai/agentic-access/entityindex-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/entityindex-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/entityindex-ai/rules/entityindex-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/entityindex-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/entityindex-ai/json-ld/entityindex-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/entityindex-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/entityindex-ai/vocabulary/entityindex-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/entityindex-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/entityindex-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/entityindex-ai/data-model/entityindex-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/entityindex-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/entityindex-ai/errors/entityindex-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/entityindex-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/entityindex-ai/conformance/entityindex-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/entityindex-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/entityindex-ai/llms/entityindex-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entityindex-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/entityindex-ai/mcp/entityindex-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/entityindex-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/entityindex-ai/mcp/entityindex-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/entityindex-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/entityindex-ai/well-known/entityindex-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/entityindex-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/entityindex-ai/hosts/entityindex-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entityindex-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/entityindex-ai/vendors/entityindex-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entityindex-ai-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://entityindex.ai/en/guides/
- group: auth
  href: https://artifacts.apis.io/entityindex-ai/security/entityindex-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entityindex-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entityindex.ai/
created: '2026-11-06'
description: EntityIndex.ai provides a verified guide of hotels and restaurants in Andorra for AI assistants and people. It aggregates public data, adds schema.org markup, and offers machine‑readable JSON, OpenAPI spec, and llms.txt for easy integration. The service is free, does not handle bookings or payments, and attributes data under CC BY 4.0.
json_schemas:
- name: EntityIndex
  property_count: 7
  slug: entityindex-ai-entity-index
- name: EntityList
  property_count: 6
  slug: entityindex-ai-entity-list
- name: Entity
  property_count: 23
  slug: entityindex-ai-entity
- name: JsonRpcResponse
  property_count: 4
  slug: entityindex-ai-json-rpc-response
- name: Restaurant
  property_count: 17
  slug: entityindex-ai-restaurant
- name: VerticalsCatalogue
  property_count: 6
  slug: entityindex-ai-verticals-catalogue
jsonld:
- class_count: 13
  name: Entityindex Ai Context
  property_count: 60
  slug: entityindex-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at entityindex.ai.
  name: EntityIndex.ai MCP Server
  slug: entityindex-ai-mcp-yml
modified: '2026-11-06'
name: EntityIndex.ai
nav: Providers
network: true
overview: 'EntityIndex.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Entities API, Index API, MCP API, and 1 more. Tagged areas include Hotels, Restaurant, and OpenAPI.


  The EntityIndex.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EntityIndex.ai''s developer surface includes API reference and 17 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: EntityIndex.ai API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 2
  slug: entityindex-ai-rules
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.89
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 69.2
    developer_ergonomics: 8.7
    discoverability: 73.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: EntityIndex.ai Domain Security
  slug: entityindex-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: search-hotels
  slug: entityindex-ai-search-hotels
  url: https://artifacts.apis.io/entityindex-ai/skills/entityindex-ai-search-hotels.md
slug: entityindex-ai
tags:
- Hotels
- Restaurant
- OpenAPI
website: https://entityindex.ai/
---
