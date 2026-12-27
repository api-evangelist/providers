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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: MoveMate Agentic Access
  operation_count: 4
  slug: movemate-app-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.movemate.app
  baseurl_source: declared
  description: Unauthenticated liveness
  name: MoveMate Health API
  slug: movemate-app-health-api
- baseURL: https://api.movemate.app
  baseurl_source: declared
  description: Streamable HTTP JSON-RPC transport
  name: MoveMate MCP API
  slug: movemate-app-mcp-api
- baseURL: https://api.movemate.app
  baseurl_source: declared
  description: RFC 8414 / RFC 9728 discovery, used by MCP clients before the first authenticated call.
  name: MoveMate OAuth API
  slug: movemate-app-oauth-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/movemate-app/capabilities/movemate-app-capability-edges.yml
  title: MoveMate Business Capability Map
  type: CapabilityMap
  url: capabilities/movemate-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/movemate-app/agentic-access/movemate-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/movemate-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/movemate-app/rules/movemate-app-rules.yml
  title: ''
  type: Spectral
  url: rules/movemate-app-rules.yml
- group: design
  href: https://artifacts.apis.io/movemate-app/json-ld/movemate-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/movemate-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/movemate-app/vocabulary/movemate-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/movemate-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/movemate-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/movemate-app/data-model/movemate-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/movemate-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/movemate-app/errors/movemate-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/movemate-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/movemate-app/conformance/movemate-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/movemate-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/movemate-app/llms/movemate-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/movemate-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/movemate-app/mcp/movemate-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/movemate-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/movemate-app/well-known/movemate-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/movemate-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/movemate-app/hosts/movemate-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/movemate-app-hosts.yml
- group: auth
  href: https://artifacts.apis.io/movemate-app/scopes/movemate-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/movemate-app-scopes.yml
- group: auth
  href: https://artifacts.apis.io/movemate-app/authentication/movemate-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/movemate-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/movemate-app/security/movemate-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/movemate-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://movemate.app/
- group: docs
  title: ''
  type: Documentation
  url: https://movemate.app/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://movemate.app/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://movemate.app/terms-of-use
created: '2026-11-18'
description: MoveMate is an AI‑powered workout tracker and gym log designed to integrate with ChatGPT, Claude, and other large language models. It offers personalized workout plans, AI‑driven insights, and detailed fitness data tracking, helping users achieve their health goals faster. The platform provides seamless connections to multiple AI assistants, a modern UI, and privacy‑focused policies for handling personal and health information.
image: https://movemate.app/ogg.png
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: movemate-app-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: movemate-app-json-rpc-response
jsonld:
- class_count: 3
  name: Movemate App Context
  property_count: 8
  slug: movemate-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.movemate.app requiring OAuth.
  name: MoveMate MCP Server
  slug: movemate-app-mcp-yml
modified: '2026-11-18'
name: MoveMate
nav: Providers
network: true
overview: 'MoveMate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Health API, MCP API, and OAuth API. Tagged areas include Fitness, Artificial Intelligence, Workouts, Health, and Mobile.


  The MoveMate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MoveMate''s developer surface includes authentication, documentation, and 18 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: MoveMate API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: movemate-app-rules
scopes:
- name: MoveMate Scopes
  scope_count: 4
  slug: movemate-app-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 12.1
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.11
  coverage:
    artifact_dirs: 22
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 64.8
    developer_ergonomics: 27.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MoveMate Authentication
  slug: movemate-app-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: MoveMate Domain Security
  slug: movemate-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: movemate-app-mcp
  slug: movemate-app-mcp
  url: https://artifacts.apis.io/movemate-app/skills/movemate-app-mcp.md
slug: movemate-app
tags:
- Fitness
- Artificial Intelligence
- Workouts
- Health
- Mobile
website: https://movemate.app/
---
