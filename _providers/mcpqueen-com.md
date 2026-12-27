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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'MCP Queen API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MCP Queen API
  slug: mcpqueen-com-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/mcpqueen-com/rules/mcpqueen-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mcpqueen-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mcpqueen-com/json-ld/mcpqueen-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mcpqueen-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mcpqueen-com/vocabulary/mcpqueen-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcpqueen-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mcpqueen-com/data-model/mcpqueen-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mcpqueen-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/mcpqueen-com/conformance/mcpqueen-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcpqueen-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcpqueen-com/llms/mcpqueen-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcpqueen-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mcpqueen-com/hosts/mcpqueen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpqueen-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcpqueen-com/vendors/mcpqueen-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcpqueen-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mcpqueen-com/security/mcpqueen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpqueen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcpqueen.com/
- group: docs
  title: ''
  type: APIReference
  url: https://mcpqueen.com/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcpqueen.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcpqueen.com/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mcpqueen.com/.well-known/agent-skills/index.json
created: '2026-11-18'
description: MCP Queen is an evidence and discovery platform for the MCP ecosystem, providing tools to find MCP servers, inspect operational evidence, and assess trust receipts. It offers a free 7‑day Scout + Guard stack check, integrates with AI agents like ChatGPT and Claude, and hosts a registry of thousands of graded live servers across domains such as databases, web search, health research, finance, and developer tools. The service aims to help users and agents connect to reliable MCP resources while maintaining transparency about server evidence and security grades.
image: https://mcpqueen.com/og.png
json_schemas:
- name: GetApiChangesJsonResponse
  property_count: 3
  slug: mcpqueen-com-get-api-changes-json-response
- name: GetApiGradesJsonResponse
  property_count: 3
  slug: mcpqueen-com-get-api-grades-json-response
- name: GetApiHistoryNameJsonResponse
  property_count: 3
  slug: mcpqueen-com-get-api-history-name-json-response
- name: GetApiTrustNameJsonResponse
  property_count: 3
  slug: mcpqueen-com-get-api-trust-name-json-response
- name: PostMcpRequest
  property_count: 4
  slug: mcpqueen-com-post-mcp-request
- name: PostMcpResponse
  property_count: 4
  slug: mcpqueen-com-post-mcp-response
jsonld:
- class_count: 7
  name: Mcpqueen Com Context
  property_count: 10
  slug: mcpqueen-com-context
layout: provider
modified: '2026-11-18'
name: MCP Queen
nav: Providers
network: true
overview: 'MCP Queen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include MCP, Discovery, Evidence, Registry, and AI Integration.


  The MCP Queen catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MCP Queen''s developer surface includes API reference and 13 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: MCP Queen API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: mcpqueen-com-rules
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 21.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.69
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 25.4
    developer_ergonomics: 13.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 21.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcpqueen-com/mcpqueen-com-2026-12-08T230453.png
security:
- kind: domain-security
  name: MCP Queen Domain Security
  slug: mcpqueen-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mcpqueen-com
tags:
- MCP
- Discovery
- Evidence
- Registry
- AI Integration
website: https://mcpqueen.com/
---
