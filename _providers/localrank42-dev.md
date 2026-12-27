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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: near-conformant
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: localrank42 Agentic Access
  operation_count: 6
  slug: localrank42-dev-agentic-access
  summary_line: 6 operations · 5 acting
api_count: 2
apis:
- description: 'Remote Streamable HTTP MCP server exposing the local_answer and get_pricing tools with the same inputs, outputs and pricing as the REST API, protected by OAuth 2.1 with dynamic client registration or '
  name: localrank42 MCP Server
  slug: localrank42-mcp
- description: A2A (Agent2Agent) JSON-RPC door, protocol version 0.3.0, offering the local answer check skill to other agents, described by the agent card at /.well-known/agent-card.json.
  name: localrank42 A2A Agent
  slug: localrank42-a2a
- baseURL: https://localrank42.dev
  baseurl_source: declared
  description: The A2A (Agent2Agent) JSON-RPC door
  name: localrank42 A2a API
  slug: localrank42-dev-a2a-api
- baseURL: https://localrank42.dev
  baseurl_source: declared
  description: Self-serve signup and prepaid credit top-ups
  name: localrank42 Account API
  slug: localrank42-dev-account-api
- baseURL: https://localrank42.dev
  baseurl_source: declared
  description: Buying the local answer
  name: localrank42 Answers API
  slug: localrank42-dev-answers-api
- baseURL: https://localrank42.dev
  baseurl_source: declared
  description: The published price book
  name: localrank42 Pricing API
  slug: localrank42-dev-pricing-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/localrank42-dev/agentic-access/localrank42-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/localrank42-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/localrank42-dev/rate-limits/localrank42-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/localrank42-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/localrank42-dev/plans/localrank42-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/localrank42-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/localrank42-dev/rules/localrank42-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/localrank42-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/localrank42-dev/json-ld/localrank42-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/localrank42-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/localrank42-dev/vocabulary/localrank42-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/localrank42-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/localrank42-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/localrank42-dev/data-model/localrank42-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/localrank42-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/localrank42-dev/conventions/localrank42-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/localrank42-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/localrank42-dev/conventions/localrank42-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/localrank42-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/localrank42-dev/sandbox/localrank42-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/localrank42-dev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/localrank42-dev/authentication/localrank42-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/localrank42-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/localrank42-dev/scopes/localrank42-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/localrank42-dev-scopes.yml
- group: design
  href: https://artifacts.apis.io/localrank42-dev/errors/localrank42-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/localrank42-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/localrank42-dev/errors/localrank42-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/localrank42-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/localrank42-dev/conformance/localrank42-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/localrank42-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/localrank42-dev/llms/localrank42-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/localrank42-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/localrank42-dev/a2a/localrank42-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/localrank42-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/localrank42-dev/mcp/localrank42-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/localrank42-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/localrank42-dev/mcp/localrank42-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/localrank42-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/localrank42-dev/well-known/localrank42-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/localrank42-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/localrank42-dev/hosts/localrank42-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/localrank42-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/localrank42-dev/integrations/localrank42-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/localrank42-dev-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/localrank42-dev/security/localrank42-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/localrank42-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://localrank42.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://localrank42.dev/openapi.json
- group: docs
  title: ''
  type: Documentation
  url: https://localrank42.dev/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://localrank42.dev/auth.md
- group: commercial
  title: ''
  type: Pricing
  url: https://localrank42.dev/v1/pricing
- group: start
  title: ''
  type: SignUp
  url: https://localrank42.dev/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://localrank42.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://localrank42.dev/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://localrank42.dev/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://localrank42.dev/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://localrank42.dev/mcp
  - status: 200
    url: https://localrank42.dev/
  reason: partner-login
  state: gated
created: '2026-12-23'
description: localrank42, operated by SLVRFOX LLC (North Carolina), is a generative-engine-optimization (GEO) API that measures whether ChatGPT, Claude, Gemini and Grok recommend a local business when buyers in its city ask for its trade. A prepaid call per business x city x trade returns the business's share of voice across the four engines, the competitors named instead, week-over-week movement and a generated fix kit, exposed as REST, a remote OAuth-protected MCP server and an A2A agent.
json_schemas:
- name: A2aResponse
  property_count: 4
  slug: localrank42-dev-a2a-response
- name: CheckoutRequest
  property_count: 3
  slug: localrank42-dev-checkout-request
- name: LocalAnswerRequest
  property_count: 9
  slug: localrank42-dev-local-answer-request
- name: LocalAnswer
  property_count: 10
  slug: localrank42-dev-local-answer
- name: PricingResponse
  property_count: 7
  slug: localrank42-dev-pricing-response
- name: RegisterResponse
  property_count: 4
  slug: localrank42-dev-register-response
jsonld:
- class_count: 23
  name: Localrank42 Dev Context
  property_count: 76
  slug: localrank42-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at localrank42.dev requiring OAuth; 2 tools listed.
  name: localrank42 MCP server
  slug: localrank42-mcp-server
modified: '2026-12-23'
name: localrank42
nav: Providers
network: true
overview: 'localrank42 publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including A2a API, Account API, Answers API, and 3 more. Tagged areas include Company, AI Visibility, Generative Engine Optimization, Local SEO, and Marketing.


  The localrank42 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  localrank42''s developer surface includes sandbox, authentication, API reference, documentation, getting-started guide, pricing, signup flow, and 27 more developer resources.'
plans:
- name: localrank42 Plans Pricing
  plan_count: 9
  slug: localrank42-dev-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: localrank42 Rate Limits
  slug: localrank42-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: localrank42 API Rules
  rule_count: 67
  severity_counts:
    error: 63
    hint: 0
    info: 3
    warn: 1
  slug: localrank42-dev-rules
scopes:
- name: localrank42 Scopes
  scope_count: 1
  slug: localrank42-dev-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.13
  coverage:
    artifact_dirs: 26
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 85.7
    developer_ergonomics: 48.3
    discoverability: 71.7
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: localrank42 Authentication
  slug: localrank42-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: localrank42 Domain Security
  slug: localrank42-dev-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: localrank42-dev-buy-local-answer
  slug: localrank42-dev-buy-local-answer
  url: https://artifacts.apis.io/localrank42-dev/skills/localrank42-dev-buy-local-answer.md
- name: localrank42-dev-onboard-and-check
  slug: localrank42-dev-onboard-and-check
  url: https://artifacts.apis.io/localrank42-dev/skills/localrank42-dev-onboard-and-check.md
slug: localrank42-dev
tags:
- Company
- AI Visibility
- Generative Engine Optimization
- Local SEO
- Marketing
- Competitor Analysis
- MCP
- A2A
website: https://localrank42.dev/
---
