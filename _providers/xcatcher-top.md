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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Xcatcher Agentic Access
  operation_count: 22
  slug: xcatcher-top-agentic-access
  summary_line: 22 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://xcatcher.top
  baseurl_source: declared
  description: The Authentication API from Xcatcher — 3 operation(s) for authentication.
  name: Xcatcher Authentication API
  slug: xcatcher-top-authentication-api
- baseURL: https://xcatcher.top
  baseurl_source: declared
  description: The Compatibility payments API from Xcatcher — 2 operation(s) for compatibility payments.
  name: Xcatcher Compatibility payments API
  slug: xcatcher-top-compatibility-payments-api
- baseURL: https://xcatcher.top
  baseurl_source: declared
  description: The Direct x402 API from Xcatcher — 4 operation(s) for direct x402.
  name: Xcatcher Direct x402 API
  slug: xcatcher-top-direct-x402-api
- baseURL: https://xcatcher.top
  baseurl_source: declared
  description: The Discovery API from Xcatcher — 3 operation(s) for discovery.
  name: Xcatcher Discovery API
  slug: xcatcher-top-discovery-api
- baseURL: https://xcatcher.top
  baseurl_source: declared
  description: The Keys API from Xcatcher — 2 operation(s) for keys.
  name: Xcatcher Keys API
  slug: xcatcher-top-keys-api
- baseURL: https://xcatcher.top
  baseurl_source: declared
  description: The MCP API from Xcatcher — 1 operation(s) for mcp.
  name: Xcatcher MCP API
  slug: xcatcher-top-mcp-api
- baseURL: https://xcatcher.top
  baseurl_source: declared
  description: The Tasks API from Xcatcher — 5 operation(s) for tasks.
  name: Xcatcher Tasks API
  slug: xcatcher-top-tasks-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/xcatcher-top/capabilities/xcatcher-top-capability-edges.yml
  title: Xcatcher Business Capability Map
  type: CapabilityMap
  url: capabilities/xcatcher-top-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/xcatcher-top/agentic-access/xcatcher-top-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xcatcher-top-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/xcatcher-top/rules/xcatcher-top-rules.yml
  title: ''
  type: Spectral
  url: rules/xcatcher-top-rules.yml
- group: design
  href: https://artifacts.apis.io/xcatcher-top/json-ld/xcatcher-top-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xcatcher-top-context.jsonld
- group: design
  href: https://artifacts.apis.io/xcatcher-top/vocabulary/xcatcher-top-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xcatcher-top-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/xcatcher-top/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/xcatcher-top/data-model/xcatcher-top-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xcatcher-top-data-model.yml
- group: design
  href: https://artifacts.apis.io/xcatcher-top/conventions/xcatcher-top-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/xcatcher-top-conventions.yml
- group: design
  href: https://artifacts.apis.io/xcatcher-top/conventions/xcatcher-top-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xcatcher-top-conventions.yml
- group: design
  href: https://artifacts.apis.io/xcatcher-top/errors/xcatcher-top-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xcatcher-top-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xcatcher-top/conformance/xcatcher-top-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xcatcher-top-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xcatcher-top/llms/xcatcher-top-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xcatcher-top-llms.txt
- group: agent
  href: https://artifacts.apis.io/xcatcher-top/mcp/xcatcher-top-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xcatcher-top-mcp.yml
- group: other
  href: https://artifacts.apis.io/xcatcher-top/hosts/xcatcher-top-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xcatcher-top-hosts.yml
- group: other
  href: https://artifacts.apis.io/xcatcher-top/vendors/xcatcher-top-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xcatcher-top-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://xcatcher.top/login
- group: auth
  href: https://artifacts.apis.io/xcatcher-top/authentication/xcatcher-top-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xcatcher-top-authentication.yml
- group: auth
  href: https://artifacts.apis.io/xcatcher-top/security/xcatcher-top-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xcatcher-top-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xcatcher.top/
- group: docs
  title: ''
  type: Documentation
  url: https://xcatcher.top/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://xcatcher.top/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://xcatcher.top/integrations/agent-skills/
- group: auth
  title: ''
  type: Trust
  url: https://xcatcher.top/trust/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xcatcher.top/privacy/
- group: operate
  title: ''
  type: Status
  url: https://xcatcher.top/status/
- group: commercial
  title: ''
  type: Pricing
  url: https://xcatcher.top/
created: '2026-11-28'
description: Xcatcher provides an MCP server and skill for AI agents to access recent public X (formerly Twitter) posts by specified accounts. It offers pay‑per‑use access without requiring a Xcatcher account, supporting both free pre‑flight checks and paid token‑based retrievals. The service includes detailed trust and security documentation, pricing tables, and integration guides for agent developers.
json_schemas:
- name: CrawlPreflight
  property_count: 6
  slug: xcatcher-top-crawl-preflight
- name: CrawlRequest
  property_count: 3
  slug: xcatcher-top-crawl-request
- name: KeyCreate
  property_count: 3
  slug: xcatcher-top-key-create
- name: ResultPage
  property_count: 8
  slug: xcatcher-top-result-page
- name: SampleResult
  property_count: 11
  slug: xcatcher-top-sample-result
- name: Task
  property_count: 13
  slug: xcatcher-top-task
jsonld:
- class_count: 12
  name: Xcatcher Top Context
  property_count: 51
  slug: xcatcher-top-context
layout: provider
mcp_servers:
- description: Remote MCP server at xcatcher.top.
  name: Xcatcher MCP Server
  slug: xcatcher-top-mcp-yml
modified: '2026-11-28'
name: Xcatcher
nav: Providers
network: true
overview: 'Xcatcher publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authentication API, Compatibility payments API, Direct x402 API, and 4 more. Tagged areas include Artificial Intelligence, Data, Monitoring, X, and MCP.


  The Xcatcher catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Xcatcher''s developer surface includes authentication, documentation, API reference, getting-started guide, status page, pricing, and 20 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Xcatcher API Rules
  rule_count: 50
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 6
  slug: xcatcher-top-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.44
  coverage:
    artifact_dirs: 23
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 67.2
    developer_ergonomics: 41.3
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Xcatcher Authentication
  slug: xcatcher-top-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Xcatcher Domain Security
  slug: xcatcher-top-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: xcatcher-top-compatibility-payments
  slug: xcatcher-top-compatibility-payments
  url: https://artifacts.apis.io/xcatcher-top/skills/xcatcher-top-compatibility-payments.md
- name: xcatcher-top-create-and-fetch-task
  slug: xcatcher-top-create-and-fetch-task
  url: https://artifacts.apis.io/xcatcher-top/skills/xcatcher-top-create-and-fetch-task.md
- name: xcatcher-top-direct-x402-workflow
  slug: xcatcher-top-direct-x402-workflow
  url: https://artifacts.apis.io/xcatcher-top/skills/xcatcher-top-direct-x402-workflow.md
- name: xcatcher-top-register-login-getaccount
  slug: xcatcher-top-register-login-getaccount
  url: https://artifacts.apis.io/xcatcher-top/skills/xcatcher-top-register-login-getaccount.md
slug: xcatcher-top
tags:
- Artificial Intelligence
- Data
- Monitoring
- X
- MCP
website: https://xcatcher.top/
---
