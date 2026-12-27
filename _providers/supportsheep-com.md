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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Supportsheep Agentic Access
  operation_count: 2
  slug: supportsheep-com-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://supportsheep.com
  baseurl_source: declared
  description: Streamable HTTP MCP transport.
  name: Supportsheep MCP API
  slug: supportsheep-com-mcp-api
- baseURL: https://supportsheep.com
  baseurl_source: declared
  description: Code-gated agent account provisioning.
  name: Supportsheep Signup API
  slug: supportsheep-com-signup-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/supportsheep-com/capabilities/supportsheep-com-capability-edges.yml
  title: Supportsheep Business Capability Map
  type: CapabilityMap
  url: capabilities/supportsheep-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/supportsheep-com/agentic-access/supportsheep-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/supportsheep-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/supportsheep-com/rules/supportsheep-com-rules.yml
  title: ''
  type: Spectral
  url: rules/supportsheep-com-rules.yml
- group: design
  href: https://artifacts.apis.io/supportsheep-com/json-ld/supportsheep-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/supportsheep-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/supportsheep-com/vocabulary/supportsheep-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/supportsheep-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/supportsheep-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/supportsheep-com/data-model/supportsheep-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/supportsheep-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/supportsheep-com/errors/supportsheep-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/supportsheep-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/supportsheep-com/conformance/supportsheep-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supportsheep-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/supportsheep-com/llms/supportsheep-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supportsheep-com-llms.txt
- group: other
  href: https://artifacts.apis.io/supportsheep-com/a2a/supportsheep-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/supportsheep-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/supportsheep-com/mcp/supportsheep-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/supportsheep-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/supportsheep-com/well-known/supportsheep-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supportsheep-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/supportsheep-com/hosts/supportsheep-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/supportsheep-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/supportsheep-com/vendors/supportsheep-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/supportsheep-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.supportsheep.com/login
- group: company
  title: ''
  type: Blog
  url: https://supportsheep.com/blog
- group: auth
  href: https://artifacts.apis.io/supportsheep-com/authentication/supportsheep-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/supportsheep-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/supportsheep-com/security/supportsheep-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supportsheep-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supportsheep.com/
- group: docs
  title: ''
  type: Documentation
  url: https://supportsheep.com/docs
created: '2026-11-25'
description: Supportsheep provides an AI-native support platform that delivers real-time voice and chat assistance. It builds knowledge bases for businesses, enabling instant answers to customer queries via chat and voice, and offers practical guides for small business website ranking. The platform aims to enhance customer support efficiency with AI-powered tools.
image: https://supportsheep.com/og-image.png
json_schemas:
- name: AgentSignupRequest
  property_count: 5
  slug: supportsheep-com-agent-signup-request
- name: AgentSignupResponse
  property_count: 7
  slug: supportsheep-com-agent-signup-response
- name: McpJsonRpcRequest
  property_count: 4
  slug: supportsheep-com-mcp-json-rpc-request
- name: McpJsonRpcResponse
  property_count: 4
  slug: supportsheep-com-mcp-json-rpc-response
jsonld:
- class_count: 5
  name: Supportsheep Com Context
  property_count: 18
  slug: supportsheep-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at supportsheep.com.
  name: Supportsheep MCP Server
  slug: supportsheep-com-mcp-yml
modified: '2026-11-25'
name: Supportsheep
nav: Providers
network: true
overview: 'Supportsheep publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: MCP API and Signup API. Tagged areas include Artificial Intelligence, Customer Service, Voice, Chatbots, and Knowledge Base.


  The Supportsheep catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Supportsheep''s developer surface includes engineering blog, authentication, documentation, and 18 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Supportsheep API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: supportsheep-com-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 17.9
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.71
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 71.8
    developer_ergonomics: 25.0
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Supportsheep Authentication
  slug: supportsheep-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Supportsheep Domain Security
  slug: supportsheep-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: supportsheep-com
tags:
- Artificial Intelligence
- Customer Service
- Voice
- Chatbots
- Knowledge Base
website: https://supportsheep.com/
---
