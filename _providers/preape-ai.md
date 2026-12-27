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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 19.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: PreApe provides an API that checks Arc and RadarDEX tokens before you ape. It scores tokens based on creator history, LP lock, liquidity, and holder concentration.
  name: PreApe API
  slug: preape-api
- baseURL: https://mcp.preape.ai
  baseurl_source: declared
  description: 'PreApe API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: PreApe API
  slug: preape-ai-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/preape-ai/capabilities/preape-ai-capability-edges.yml
  title: PreApe Business Capability Map
  type: CapabilityMap
  url: capabilities/preape-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/preape-ai/rules/preape-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/preape-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/preape-ai/json-ld/preape-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/preape-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/preape-ai/vocabulary/preape-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/preape-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/preape-ai/data-model/preape-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/preape-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/preape-ai/conformance/preape-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/preape-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/preape-ai/llms/preape-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/preape-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/preape-ai/mcp/preape-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/preape-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/preape-ai/hosts/preape-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/preape-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/preape-ai/vendors/preape-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/preape-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/preape-ai/security/preape-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preape-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://preape.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://preape.ai/docs
coverage:
  checked: '2026-11-21'
  detail: Documentation is available at https://preape.ai/docs but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract files.
  evidence:
  - status: 200
    url: https://preape.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PreApe provides an API that checks Arc and RadarDEX tokens before you ape. It scores tokens based on creator history, LP lock, liquidity, and holder concentration, offering live counters for quick checks and full analyses. Agents connect via the MCP endpoint to retrieve token data, with transparent payment handling via x402. The service emphasizes safety, avoiding calls to unsafe contracts, and presents detailed metrics and documentation for developers.
image: https://preape.ai/og.jpg
json_schemas:
- name: PostApiToolsPreapeAnalyzeRequest
  property_count: 2
  slug: preape-ai-post-api-tools-preape-analyze-request
- name: PostApiToolsPreapeCheckRequest
  property_count: 1
  slug: preape-ai-post-api-tools-preape-check-request
jsonld:
- class_count: 2
  name: Preape Ai Context
  property_count: 2
  slug: preape-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.preape.ai.
  name: PreApe MCP Server
  slug: preape-ai-mcp-yml
modified: '2026-11-21'
name: PreApe
nav: Providers
network: true
overview: 'PreApe is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tokens, Blockchain, Analytics, and Safety.


  The PreApe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PreApe''s developer surface includes documentation and 12 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: PreApe API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: preape-ai-rules
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 16.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.41
  coverage:
    artifact_dirs: 17
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PreApe Domain Security
  slug: preape-ai-domain-security
  summary_line: TLSv1.3
slug: preape-ai
tags:
- Company
- Tokens
- Blockchain
- Analytics
- Safety
website: https://preape.ai/
---
