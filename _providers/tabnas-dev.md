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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Tabnas Agentic Access
  operation_count: 8
  slug: tabnas-dev-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://tabnas.dev
  baseurl_source: declared
  description: 'Generated catalogues: package versions, packages, error codes.'
  name: Tabnas Catalogue API
  slug: tabnas-dev-catalogue-api
- baseURL: https://tabnas.dev
  baseurl_source: declared
  description: 'Where an agent starts: the site index and this document.'
  name: Tabnas Index API
  slug: tabnas-dev-index-api
- baseURL: https://tabnas.dev
  baseurl_source: declared
  description: Documentation pages as markdown.
  name: Tabnas Content API
  slug: tabnas-dev-content-api
- baseURL: https://tabnas.dev
  baseurl_source: declared
  description: 'Model Context Protocol: the manifest here, and the hosted server.'
  name: Tabnas MCP API
  slug: tabnas-dev-mcp-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/tabnas-dev/capabilities/tabnas-dev-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/tabnas-dev-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/tabnas-dev/data-model/tabnas-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tabnas-dev-data-model.yml
- group: agent
  href: https://artifacts.apis.io/tabnas-dev/agentic-access/tabnas-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tabnas-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tabnas-dev/rules/tabnas-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/tabnas-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/tabnas-dev/vocabulary/tabnas-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tabnas-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tabnas-dev/conformance/tabnas-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tabnas-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tabnas-dev/llms/tabnas-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tabnas-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/tabnas-dev/mcp/tabnas-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tabnas-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tabnas-dev/mcp/tabnas-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tabnas-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/tabnas-dev/hosts/tabnas-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tabnas-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/tabnas-dev/vendors/tabnas-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tabnas-dev-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://github.com/tabnas/support
- group: operate
  title: ''
  type: StatusPage
  url: https://tabnas.dev/status/
- group: start
  title: ''
  type: Sandbox
  url: https://tabnas.dev/playground/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tabnas.dev/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tabnas
- group: docs
  title: ''
  type: Documentation
  url: https://tabnas.dev/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://tabnas.dev/releases/
- group: start
  title: ''
  type: GettingStarted
  url: https://tabnas.dev/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://tabnas.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/tabnas-dev/security/tabnas-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tabnas-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tabnas.dev/
created: '2026-11-26'
description: Tabnas is an open‑source, extensible parsing engine that lets developers define grammars as tables of rules and token alternates. It supports plugins, ABNF compilation, and targets agents written in TypeScript or Go. The project provides a rich set of examples, a playground, and comprehensive documentation for building, extending, and deploying custom parsers.
image: https://tabnas.dev/brand/tabnas-emblem-512.png
json_schemas:
- name: ErrorDetail
  property_count: 0
  slug: tabnas-dev-error-detail
- name: ErrorRegistry
  property_count: 0
  slug: tabnas-dev-error-registry
- name: JsonRpcRequest
  property_count: 4
  slug: tabnas-dev-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: tabnas-dev-json-rpc-response
- name: McpManifest
  property_count: 16
  slug: tabnas-dev-mcp-manifest
- name: PackageCatalogue
  property_count: 0
  slug: tabnas-dev-package-catalogue
- name: Versions
  property_count: 0
  slug: tabnas-dev-versions
jsonld:
- class_count: 10
  name: Tabnas Dev Context
  property_count: 39
  slug: tabnas-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tabnas.dev.
  name: Tabnas MCP Server
  slug: tabnas-dev-mcp-yml
modified: '2026-11-26'
name: Tabnas
nav: Providers
network: true
overview: 'Tabnas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Catalogue API, Index API, Content API, and 1 more. Tagged areas include Parsing Engine, ABNF, Grammar Compiler, Extensible Parsing, and TypeScript.


  The Tabnas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tabnas'' developer surface includes support, sandbox, documentation, changelog, getting-started guide, API reference, and 16 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Tabnas API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: tabnas-dev-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.42
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 68.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 39.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Tabnas Domain Security
  slug: tabnas-dev-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: tabnas-dev-connect-agent-mcp
  slug: tabnas-dev-connect-agent-mcp
slug: tabnas-dev
tags:
- Parsing Engine
- ABNF
- Grammar Compiler
- Extensible Parsing
- TypeScript
- Go
website: https://tabnas.dev/
---
