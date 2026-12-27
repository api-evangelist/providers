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
  band: agent-aware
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
    pagination_ratio: false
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: Agent Bits Agentic Access
  operation_count: 75
  slug: agentbits-dev-agentic-access
  summary_line: 75 operations · 37 acting
api_count: 2
apis:
- baseURL: https://agentbits.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Agent Bits — 1 operation(s) for health.
  name: Agent Bits Health API
  slug: agentbits-dev-health-api
- baseURL: https://agentbits.dev
  baseurl_source: declared
  description: Deterministic utilities and lookups
  name: Agent Bits Tool API
  slug: agentbits-dev-tool-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/agentbits-dev/agentic-access/agentbits-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentbits-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agentbits-dev/rules/agentbits-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/agentbits-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/agentbits-dev/vocabulary/agentbits-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentbits-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentbits-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentbits-dev/errors/agentbits-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentbits-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentbits-dev/conformance/agentbits-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentbits-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentbits-dev/llms/agentbits-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentbits-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/agentbits-dev/mcp/agentbits-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/agentbits-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agentbits-dev/mcp/agentbits-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentbits-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agentbits-dev/well-known/agentbits-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentbits-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentbits-dev/hosts/agentbits-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentbits-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentbits-dev/vendors/agentbits-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentbits-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentbits-dev/security/agentbits-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentbits-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentbits.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://agentbits.dev/openapi.json
created: '2026-11-01'
description: Agent Bits provides machine‑readable utilities and datasets for AI agents, offering a suite of tools such as Base64 encoding/decoding, country and currency lookups, ISBN validation, and more. All capabilities are accessible via simple HTTP MCP endpoints without requiring API keys, enabling agents to enrich data, transform content, and perform validation tasks programmatically. The service is openly documented and includes an OpenAPI spec, catalog, and developer guides.
jsonld:
- class_count: 47
  name: Agentbits Dev Context
  property_count: 190
  slug: agentbits-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at agentbits.dev.
  name: Agent Bits MCP Server
  slug: agentbits-dev-mcp-yml
modified: '2026-11-01'
name: Agent Bits
nav: Providers
network: true
overview: 'Agent Bits publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Health API and Tool API. Tagged areas include Artificial Intelligence, Utilities, Data, Tools, and Machine-Readable.


  The Agent Bits catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Agent Bits'' developer surface includes API reference and 14 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Agent Bits API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 2
  slug: agentbits-dev-rules
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 13.2
      score: 3.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.19
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 53.9
    developer_ergonomics: 5.2
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 22.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 33.3
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Agent Bits Authentication
  slug: agentbits-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Agent Bits Domain Security
  slug: agentbits-dev-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: agentbits-dev-base64-encode-decode
  slug: agentbits-dev-base64-encode-decode
  url: https://artifacts.apis.io/agentbits-dev/skills/agentbits-dev-base64-encode-decode.md
- name: agentbits-dev-register-and-view-profile
  slug: agentbits-dev-register-and-view-profile
  url: https://artifacts.apis.io/agentbits-dev/skills/agentbits-dev-register-and-view-profile.md
slug: agentbits-dev
tags:
- Artificial Intelligence
- Utilities
- Data
- Tools
- Machine-Readable
website: https://agentbits.dev/
---
