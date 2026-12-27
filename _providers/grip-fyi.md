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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: GRIP Agentic Access
  operation_count: 3
  slug: grip-fyi-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- description: Choose what should execute a task across GRIP's resident field of models, LLMs, and compute substrates.
  name: GRIP Compute API
  slug: grip-compute-api
- baseURL: https://api.grip.fyi
  baseurl_source: declared
  description: The compare API from GRIP — 1 operation(s) for compare.
  name: GRIP Compare API
  slug: grip-fyi-compare-api
- baseURL: https://api.grip.fyi
  baseurl_source: declared
  description: The Embed API from GRIP — 1 operation(s) for embed.
  name: GRIP Embed API
  slug: grip-fyi-embed-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/grip-fyi/capabilities/grip-fyi-capability-edges.yml
  title: GRIP Business Capability Map
  type: CapabilityMap
  url: capabilities/grip-fyi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/grip-fyi/agentic-access/grip-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/grip-fyi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/grip-fyi/rules/grip-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/grip-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/grip-fyi/json-ld/grip-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/grip-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/grip-fyi/vocabulary/grip-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/grip-fyi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/grip-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/grip-fyi/data-model/grip-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/grip-fyi-data-model.yml
- group: design
  href: https://artifacts.apis.io/grip-fyi/errors/grip-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/grip-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/grip-fyi/conformance/grip-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grip-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/grip-fyi/llms/grip-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grip-fyi-llms.txt
- group: build
  href: https://artifacts.apis.io/grip-fyi/mcp/grip-fyi-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/grip-fyi-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/grip-fyi/mcp/grip-fyi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/grip-fyi-mcp.yml
- group: other
  href: https://artifacts.apis.io/grip-fyi/hosts/grip-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grip-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/grip-fyi/vendors/grip-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grip-fyi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/grip-fyi/security/grip-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grip-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grip.fyi/
created: '2026-11-10'
description: GRIP provides a discovery layer that measures coherence between a supplied description or context and an addressable field of possibilities. It enables frontend agents to discover, inspect, pay for, and invoke capabilities across robotics, programming, blockchain, compute, science, law, supply, markets, sports, retrieval, and more.
json_schemas:
- name: CompareRequest
  property_count: 3
  slug: grip-fyi-compare-request
- name: CompareResponse
  property_count: 3
  slug: grip-fyi-compare-response
- name: EmbedRequest
  property_count: 1
  slug: grip-fyi-embed-request
- name: EmbedResponse
  property_count: 1
  slug: grip-fyi-embed-response
jsonld:
- class_count: 5
  name: Grip Fyi Context
  property_count: 9
  slug: grip-fyi-context
layout: provider
mcp_servers:
- description: Remote MCP server at grip.fyi.
  name: GRIP MCP Server
  slug: grip-fyi-mcp-yml
modified: '2026-11-10'
name: GRIP
nav: Providers
network: true
overview: 'GRIP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Compare API, Embed API, and 1 more. Tagged areas include Discovery, Invocation, Capabilities, Machine, and Blockchain.


  The GRIP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: GRIP API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: grip-fyi-rules
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.61
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 63.3
    developer_ergonomics: 6.3
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/grip-fyi/grip-fyi-2026-12-08T213332.png
security:
- kind: domain-security
  name: GRIP Domain Security
  slug: grip-fyi-domain-security
  summary_line: TLSv1.3
slug: grip-fyi
tags:
- Discovery
- Invocation
- Capabilities
- Machine
- Blockchain
- Robotics
website: https://grip.fyi/
---
