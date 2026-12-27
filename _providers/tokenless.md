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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Tokenless Agentic Access
  operation_count: 15
  slug: tokenless-agentic-access
  summary_line: 15 operations · 7 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Remote Model Context Protocol server on the documentation host offering search and read-only filesystem queries over the Tokenless docs, plus a docs feedback tool.
  name: Tokenless Documentation MCP Server
  slug: tokenless-docs-mcp
- baseURL: https://api.usetokenless.com
  baseurl_source: declared
  description: The Anthropic API from Tokenless, for anthropic.
  name: Tokenless Anthropic API
  slug: tokenless-anthropic-api
- baseURL: https://api.usetokenless.com
  baseurl_source: declared
  description: The BYOK API from Tokenless, for byok.
  name: Tokenless BYOK API
  slug: tokenless-byok-api
- baseURL: https://api.usetokenless.com
  baseurl_source: declared
  description: The OpenAI API from Tokenless, for openai.
  name: Tokenless Open AI API
  slug: tokenless-openai-api
- baseURL: https://api.usetokenless.com
  baseurl_source: declared
  description: The Usage API from Tokenless, for usage.
  name: Tokenless Usage API
  slug: tokenless-usage-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/tokenless/agentic-access/tokenless-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tokenless-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tokenless/rules/tokenless-rules.yml
  title: ''
  type: Spectral
  url: rules/tokenless-rules.yml
- group: design
  href: https://artifacts.apis.io/tokenless/json-ld/tokenless-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tokenless-context.jsonld
- group: design
  href: https://artifacts.apis.io/tokenless/vocabulary/tokenless-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tokenless-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tokenless/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tokenless/data-model/tokenless-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tokenless-data-model.yml
- group: build
  href: https://artifacts.apis.io/tokenless/cli/tokenless-cli.yml
  title: ''
  type: CLI
  url: cli/tokenless-cli.yml
- group: design
  href: https://artifacts.apis.io/tokenless/conventions/tokenless-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tokenless-conventions.yml
- group: design
  href: https://artifacts.apis.io/tokenless/lifecycle/tokenless-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tokenless-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tokenless/errors/tokenless-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tokenless-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tokenless/conformance/tokenless-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tokenless-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tokenless/llms/tokenless-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tokenless-llms.txt
- group: other
  href: https://artifacts.apis.io/tokenless/a2a/tokenless-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tokenless-a2a.yml
- group: build
  href: https://artifacts.apis.io/tokenless/mcp/tokenless-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tokenless-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tokenless/mcp/tokenless-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tokenless-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tokenless/well-known/tokenless-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tokenless-well-known.yml
- group: other
  href: https://artifacts.apis.io/tokenless/hosts/tokenless-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tokenless-hosts.yml
- group: build
  href: https://artifacts.apis.io/tokenless/integrations/tokenless-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tokenless-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tokenless/vendors/tokenless-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tokenless-vendors.yml
- group: build
  href: https://artifacts.apis.io/tokenless/packages/tokenless-packages.yml
  title: ''
  type: SDKs
  url: packages/tokenless-packages.yml
- group: build
  href: https://artifacts.apis.io/tokenless/packages/tokenless-packages.yml
  title: ''
  type: Packages
  url: packages/tokenless-packages.yml
- group: auth
  href: https://artifacts.apis.io/tokenless/authentication/tokenless-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tokenless-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tokenless/security/tokenless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tokenless-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usetokenless.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usetokenless.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.usetokenless.com/reference/usage
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.usetokenless.com/quickstart
- group: company
  title: ''
  type: Blog
  url: https://usetokenless.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usetokenless/
- group: other
  title: ''
  type: X
  url: https://x.com/usetokenless
created: '2026-12-24'
description: 'Tokenless (usetokenless.com, backed by Y Combinator) describes itself as finding flaws in RL environments and evals and helping teams fix them, with tooling and benchmarks (EnvCheck, Eval3, DebunkBench) aimed at ending reward hacking. Its documentation host docs.usetokenless.com publishes the Tokenless API: an OpenAI- and Anthropic-compatible model routing API where the caller sends a routing mode (tokenless-pro, tokenless-max, tokenless-ultra-saver) instead of a model, plus cost and usage endpoints, bring-your-own-key provider key management and the tkl CLI for running coding agents through the router.'
image: https://usetokenless.com/apple-touch-icon.png
json_schemas:
- name: AnthropicMessageRequest
  property_count: 4
  slug: tokenless-anthropic-message-request
- name: AnthropicModelList
  property_count: 4
  slug: tokenless-anthropic-model-list
- name: FeedEvent
  property_count: 17
  slug: tokenless-feed-event
- name: FeedbackInput
  property_count: 4
  slug: tokenless-feedback-input
- name: OpenAIChatRequest
  property_count: 3
  slug: tokenless-open-aichat-request
- name: OpenAIResponsesRequest
  property_count: 3
  slug: tokenless-open-airesponses-request
- name: ProviderKey
  property_count: 9
  slug: tokenless-provider-key
- name: RequestPage
  property_count: 2
  slug: tokenless-request-page
- name: SessionListItem
  property_count: 5
  slug: tokenless-session-list-item
- name: SessionSummary
  property_count: 3
  slug: tokenless-session-summary
- name: SetProviderKeyRequest
  property_count: 2
  slug: tokenless-set-provider-key-request
- name: UsageSummary
  property_count: 4
  slug: tokenless-usage-summary
jsonld:
- class_count: 23
  name: Tokenless Context
  property_count: 70
  slug: tokenless-context
layout: provider
mcp_servers:
- description: Remote documentation MCP server served from the Tokenless docs host (Mintlify). It answers anonymous initialize and tools/list and exposes docs search and retrieval tools, not tools that call the Toke
  name: Tokenless MCP
  slug: tokenless-mcp
modified: '2026-12-24'
name: Tokenless
nav: Providers
network: true
overview: 'Tokenless publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Anthropic API, BYOK API, Open AI API, and 2 more. Tagged areas include Company, Artificial Intelligence, LLM Routing, OpenAI-Compatible, and Anthropic Compatible.


  The Tokenless catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tokenless'' developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, and 24 more developer resources.'
plans:
- name: Tokenless Plans Pricing
  plan_count: 0
  slug: tokenless-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Tokenless Rate Limits
  slug: tokenless-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Tokenless API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: tokenless-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.01
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 0.0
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
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tokenless Authentication
  slug: tokenless-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tokenless Domain Security
  slug: tokenless-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: tokenless-audit-routed-spend
  slug: tokenless-audit-routed-spend
  url: https://artifacts.apis.io/tokenless/skills/tokenless-audit-routed-spend.md
- name: tokenless-route-a-chat-completion
  slug: tokenless-route-a-chat-completion
  url: https://artifacts.apis.io/tokenless/skills/tokenless-route-a-chat-completion.md
slug: tokenless
tags:
- Company
- Artificial Intelligence
- LLM Routing
- OpenAI-Compatible
- Anthropic Compatible
- Reinforcement Learning
- Evaluation
- Developer Tools
website: https://usetokenless.com
---
