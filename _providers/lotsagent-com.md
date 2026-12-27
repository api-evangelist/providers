---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.lotsagent.com/api/v1/lotsagent
  baseurl_source: declared
  description: 'REST API to build and run LotsAgent agents: agents, knowledge, tools and actions, skills, deploy settings, schedules and tasks, workspaces, keys, billing and usage, plus per-agent chat and asynchronou'
  name: LotsAgent API
  slug: lotsagent-com-api
- description: Remote MCP server (Streamable HTTP) exposing the same tools as the REST API, with OAuth 2.1 PKCE and dynamic client registration using the LotsTech sign-in; listed in the official MCP Registry as com.
  name: LotsAgent MCP Server
  slug: lotsagent-com-mcp
artifact_total: 18
common:
- group: auth
  href: https://artifacts.apis.io/lotsagent-com/well-known/lotsagent-com-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsagent-com-trust-security.txt
- group: commercial
  href: https://artifacts.apis.io/lotsagent-com/plans/lotsagent-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lotsagent-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lotsagent-com/rules/lotsagent-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lotsagent-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lotsagent-com/json-ld/lotsagent-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lotsagent-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lotsagent-com/vocabulary/lotsagent-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lotsagent-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lotsagent-com/data-model/lotsagent-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lotsagent-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/lotsagent-com/conventions/lotsagent-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lotsagent-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lotsagent-com/authentication/lotsagent-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lotsagent-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lotsagent-com/scopes/lotsagent-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lotsagent-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/lotsagent-com/errors/lotsagent-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lotsagent-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lotsagent-com/conformance/lotsagent-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lotsagent-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lotsagent-com/llms/lotsagent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lotsagent-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/lotsagent-com/well-known/lotsagent-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsagent-com-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lotsagent-com/well-known/lotsagent-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsagent-com-security.txt
- group: auth
  href: https://artifacts.apis.io/lotsagent-com/well-known/lotsagent-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsagent-com-help-security.txt
- group: auth
  href: https://artifacts.apis.io/lotsagent-com/well-known/lotsagent-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsagent-com-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/lotsagent-com/well-known/lotsagent-com-doc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsagent-com-doc-security.txt
- group: auth
  href: https://artifacts.apis.io/lotsagent-com/well-known/lotsagent-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsagent-com-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/lotsagent-com/well-known/lotsagent-com-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsagent-com-dashboard-security.txt
- group: auth
  href: https://artifacts.apis.io/lotsagent-com/well-known/lotsagent-com-console-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsagent-com-console-security.txt
- group: auth
  href: https://artifacts.apis.io/lotsagent-com/well-known/lotsagent-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsagent-com-app-security.txt
- group: auth
  href: https://artifacts.apis.io/lotsagent-com/well-known/lotsagent-com-apis-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsagent-com-apis-security.txt
- group: auth
  href: https://artifacts.apis.io/lotsagent-com/well-known/lotsagent-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsagent-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/lotsagent-com/well-known/lotsagent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lotsagent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lotsagent-com/hosts/lotsagent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lotsagent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lotsagent-com/vendors/lotsagent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lotsagent-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://blog.lotsagent.com/topic/security
- group: auth
  href: https://artifacts.apis.io/lotsagent-com/security/lotsagent-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lotsagent-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lotsagent-com/security/lotsagent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lotsagent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lotsagent.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.lotsagent.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://lotsagent.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://lotsagent.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.lotsagent.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lotsagent.com/changelog
- group: operate
  title: ''
  type: Support
  url: https://support.lotsagent.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://lotsagent.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lotsagent.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lotsagent.com/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://lotsagent.com/llms.txt
- group: agent
  title: ''
  type: AgentSkill
  url: https://lotsagent.com/skill.md
created: '2026-12-18'
description: LotsAgent, from LotsTech AI Solutions Private Limited, builds AI agents from a customer's docs, skills and tools, and deploys them as an in-product sidebar, a standalone web address, or into workflows through its REST API, MCP and schedules. The agents act as the signed-in person and ask for confirmation before sending, deleting or moving money. LotsAgent publishes a remote MCP server (Streamable HTTP, OAuth 2.1 with PKCE and dynamic client registration, listed in the official MCP Registry), a REST management API, a per-agent chat/runs API, an llms.txt and an agent skill file.
image: https://lotsagent.com/og/lotsagent-home-2026-11-30.jpg
json_schemas:
- name: GetApiV1AgentRunsRunidResponse
  property_count: 7
  slug: lotsagent-com-get-api-v1-agent-runs-runid-response
- name: PostApiV1AgentRunsRequest
  property_count: 4
  slug: lotsagent-com-post-api-v1-agent-runs-request
- name: PostApiV1AgentRunsResponse
  property_count: 5
  slug: lotsagent-com-post-api-v1-agent-runs-response
- name: PostApiV1AgentsAgentTasksRequest
  property_count: 5
  slug: lotsagent-com-post-api-v1-agents-agent-tasks-request
- name: PostApiV1AgentsAgentTasksResponse
  property_count: 5
  slug: lotsagent-com-post-api-v1-agents-agent-tasks-response
- name: PostApiV1TasksTaskExecuteResponse
  property_count: 5
  slug: lotsagent-com-post-api-v1-tasks-task-execute-response
jsonld:
- class_count: 47
  name: Lotsagent Com Context
  property_count: 59
  slug: lotsagent-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.lotsagent.com over streamable HTTP requiring OAuth; 111 tools listed.
  name: LotsAgent MCP server
  slug: lotsagent-mcp-server
modified: '2026-12-18'
name: LotsAgent
nav: Providers
network: true
overview: 'LotsAgent is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Agent Builder, MCP, Chatbots, and Knowledge Base.


  The LotsAgent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsAgent''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, changelog, support, and 34 more developer resources.'
plans:
- name: LotsAgent Plans Pricing
  plan_count: 4
  slug: lotsagent-com-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: LotsAgent Rate Limits
  slug: lotsagent-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: LotsAgent API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: lotsagent-com-rules
scopes:
- name: LotsAgent Scopes
  scope_count: 6
  slug: lotsagent-com-scopes
  summary_line: 6 scopes
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.63
      facet: regulatory
      mean: 17.9
      score: 42.1
      weight: 0.15
    base: 40.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.85
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 41.2
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.8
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 42.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: LotsAgent Authentication
  slug: lotsagent-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LotsAgent Domain Security
  slug: lotsagent-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsAgent Vulnerability Disclosure
  slug: lotsagent-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: lotsagent-com-skill-provider
  slug: lotsagent-com-skill-provider
  url: https://artifacts.apis.io/lotsagent-com/skills/lotsagent-com-skill-provider.md
slug: lotsagent-com
tags:
- AI Agents
- Agent Builder
- MCP
- Chatbots
- Knowledge Base
- Automation
- Company
website: https://lotsagent.com
---
