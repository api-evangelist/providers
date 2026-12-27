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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://pass.wafer.ai/v1
  baseurl_source: declared
  description: 'OpenAI-compatible Chat Completions and Responses and Anthropic-compatible Messages APIs for open models hosted by Wafer, with streaming, tool calls, structured outputs, vision and reasoning, a public '
  name: Wafer Serverless API
  slug: wafer-serverless-api
- baseURL: https://api.wafer.ai/v1
  baseurl_source: declared
  description: 'Account-level API on api.wafer.ai for reading usage and billed cost over time, the per-model Reserved Throughput committed to an account, and reading or changing the minimum and maximum replicas of a '
  name: Wafer Account API
  slug: wafer-account-api
- baseURL: https://www.wafer.ai/api
  baseurl_source: declared
  description: 'Public, keyless pricing endpoint that returns Wafer on-demand list prices per million tokens for every model as JSON, and estimates monthly or yearly cost for a stated usage profile against Wafer and '
  name: Wafer Pricing API
  slug: wafer-pricing-api
- description: Remote Model Context Protocol server, needing no key, that searches and reads the Wafer documentation for coding agents such as Claude Code, Cursor, VS Code and Gemini CLI.
  name: Wafer Documentation MCP Server
  slug: wafer-docs-mcp
artifact_total: 22
common:
- group: build
  href: https://artifacts.apis.io/wafer/integrations/wafer-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wafer-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/wafer/rate-limits/wafer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wafer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wafer/plans/wafer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wafer-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wafer/rules/wafer-rules.yml
  title: ''
  type: Spectral
  url: rules/wafer-rules.yml
- group: design
  href: https://artifacts.apis.io/wafer/json-ld/wafer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wafer-context.jsonld
- group: design
  href: https://artifacts.apis.io/wafer/vocabulary/wafer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wafer-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wafer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wafer/data-model/wafer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wafer-data-model.yml
- group: design
  href: https://artifacts.apis.io/wafer/conventions/wafer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wafer-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://compliance.wafer.ai/
- group: auth
  href: https://artifacts.apis.io/wafer/authentication/wafer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wafer-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.wafer.ai/serverless/models#model-retirement
- group: design
  href: https://artifacts.apis.io/wafer/lifecycle/wafer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wafer-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wafer/errors/wafer-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/wafer-error-codes.yml
- group: design
  href: https://artifacts.apis.io/wafer/errors/wafer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wafer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wafer/conformance/wafer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wafer-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wafer/llms/wafer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wafer-llms.txt
- group: other
  href: https://artifacts.apis.io/wafer/a2a/wafer-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/wafer-a2a.yml
- group: build
  href: https://artifacts.apis.io/wafer/mcp/wafer-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/wafer-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/wafer/mcp/wafer-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wafer-mcp.yml
- group: auth
  href: https://artifacts.apis.io/wafer/well-known/wafer-wafer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wafer-wafer-security.txt
- group: auth
  href: https://artifacts.apis.io/wafer/well-known/wafer-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wafer-status-security.txt
- group: auth
  href: https://artifacts.apis.io/wafer/well-known/wafer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wafer-security.txt
- group: auth
  href: https://artifacts.apis.io/wafer/well-known/wafer-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wafer-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/wafer/well-known/wafer-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wafer-app-security.txt
- group: auth
  href: https://artifacts.apis.io/wafer/well-known/wafer-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wafer-api-security.txt
- group: agent
  href: https://artifacts.apis.io/wafer/well-known/wafer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wafer-well-known.yml
- group: other
  href: https://artifacts.apis.io/wafer/hosts/wafer-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wafer-hosts.yml
- group: other
  href: https://artifacts.apis.io/wafer/vendors/wafer-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wafer-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wafer/security/wafer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wafer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wafer/security/wafer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wafer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wafer/security/wafer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wafer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wafer.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wafer.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.wafer.ai/serverless
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wafer.ai/serverless/coding-agents
- group: company
  title: ''
  type: Blog
  url: https://www.wafer.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wafer-ai
- group: other
  title: ''
  type: Leadership
  url: https://www.wafer.ai/team
- group: start
  title: ''
  type: Login
  url: https://app.wafer.ai/
- group: start
  title: ''
  type: SignUp
  url: https://app.wafer.ai/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wafer.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://compliance.wafer.ai/en/documents/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wafer.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wafer.ai
- group: auth
  title: ''
  type: Security
  url: https://www.wafer.ai/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://compliance.wafer.ai/en/documents/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://compliance.wafer.ai/en/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://docs.wafer.ai/serverless/zero-data-retention#regional-and-baa-routing
created: '2026-12-24'
description: Wafer (Herdora Corp, doing business as Wafer AI) is a San Francisco AI infrastructure company, backed by Y Combinator, that builds AI agents which optimize AI inference. It serves open models such as GLM, Kimi, DeepSeek and Qwen through Wafer Serverless, an OpenAI-compatible (Chat Completions, Responses) and Anthropic-compatible (Messages) API billed per token with Zero Data Retention by default, sells Reserved Throughput committed in tokens per minute, and runs dedicated endpoints whose replicas can be managed through its account API.
image: https://www.wafer.ai/favicon.ico
json_schemas:
- name: GetApiPricingResponse
  property_count: 4
  slug: wafer-get-api-pricing-response
- name: GetV1DedicatedReplicasEndpointHistoryResponse
  property_count: 7
  slug: wafer-get-v1-dedicated-replicas-endpoint-history-response
- name: PostV1ChatCompletionsRequest
  property_count: 3
  slug: wafer-post-v1-chat-completions-request
- name: PostV1ChatCompletionsResponse
  property_count: 6
  slug: wafer-post-v1-chat-completions-response
- name: PostV1MessagesRequest
  property_count: 4
  slug: wafer-post-v1-messages-request
- name: PostV1MessagesResponse
  property_count: 7
  slug: wafer-post-v1-messages-response
jsonld:
- class_count: 9
  name: Wafer Context
  property_count: 27
  slug: wafer-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.wafer.ai over streamable HTTP; 3 tools listed.
  name: Wafer Documentation MCP Server
  slug: wafer-documentation-mcp-server
modified: '2026-12-24'
name: Wafer
nav: Providers
network: true
overview: 'Wafer is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Serverless API, Account API, Pricing API, and 1 more. Tagged areas include Company, Artificial Intelligence, Inference, LLM, and OpenAI-Compatible.


  The Wafer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wafer''s developer surface includes authentication, documentation, getting-started guide, engineering blog, signup flow, pricing, and 43 more developer resources.'
plans:
- name: Wafer Plans Pricing
  plan_count: 14
  slug: wafer-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Wafer Rate Limits
  slug: wafer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Wafer API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 2
  slug: wafer-rules
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.73
      facet: regulatory
      mean: 15.1
      score: 46.6
      weight: 0.15
    base: 51.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.2
  coverage:
    artifact_dirs: 25
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 45.9
    discoverability: 91.7
    operational_transparency: 64.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Wafer Authentication
  slug: wafer-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Wafer Domain Security
  slug: wafer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Wafer Vulnerability Disclosure
  slug: wafer-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Wafer Trust Center
  slug: wafer-trust-center
  summary_line: SOC 2 Type 2, HIPAA
skill_count: 3
skills:
- name: wafer-chat-completion
  slug: wafer-chat-completion
  url: https://artifacts.apis.io/wafer/skills/wafer-chat-completion.md
- name: wafer-monitor-usage-and-capacity
  slug: wafer-monitor-usage-and-capacity
  url: https://artifacts.apis.io/wafer/skills/wafer-monitor-usage-and-capacity.md
- name: wafer-send-message-and-count-tokens
  slug: wafer-send-message-and-count-tokens
  url: https://artifacts.apis.io/wafer/skills/wafer-send-message-and-count-tokens.md
slug: wafer
tags:
- Company
- Artificial Intelligence
- Inference
- LLM
- OpenAI-Compatible
- Anthropic Compatible
- Open Models
- GPU
- Serverless
website: https://www.wafer.ai
---
