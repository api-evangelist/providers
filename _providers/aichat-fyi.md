---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: aichat.fyi Agentic Access
  operation_count: 30
  slug: aichat-fyi-agentic-access
  summary_line: 30 operations · 9 acting
api_count: 1
apis:
- description: Remote MCP Streamable HTTP server for the aichat.fyi gateway exposing tools to list self-hosted models, list OpenRouter-schema models, return localhost proxy setup configuration, and send chat complet
  name: aichat.fyi MCP Server
  slug: aichat-fyi-mcp-server
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The Anthropic API from aichat.fyi, for anthropic.
  name: aichat.fyi Anthropic API
  slug: aichat-fyi-anthropic-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The Catalog API from aichat.fyi, for catalog.
  name: aichat.fyi Catalog API
  slug: aichat-fyi-catalog-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The Endpoints API from aichat.fyi, for endpoints.
  name: aichat.fyi Endpoints API
  slug: aichat-fyi-endpoints-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The Health API from aichat.fyi, for health.
  name: aichat.fyi Health API
  slug: aichat-fyi-health-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The Key API from aichat.fyi, for key.
  name: aichat.fyi Key API
  slug: aichat-fyi-key-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The Llms.txt API from aichat.fyi, for llms.txt.
  name: aichat.fyi Llms.txt API
  slug: aichat-fyi-llms-txt-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The Mcp API from aichat.fyi, for mcp.
  name: aichat.fyi MCP API
  slug: aichat-fyi-mcp-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The Messages API from aichat.fyi, for messages.
  name: aichat.fyi Messages API
  slug: aichat-fyi-messages-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The Models API from aichat.fyi, for models.
  name: aichat.fyi Models API
  slug: aichat-fyi-models-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The OpenAI API from aichat.fyi, for openai.
  name: aichat.fyi Open AI API
  slug: aichat-fyi-openai-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The Pow Challenge API from aichat.fyi, for pow challenge.
  name: aichat.fyi Pow Challenge API
  slug: aichat-fyi-pow-challenge-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The Pricing API from aichat.fyi, for pricing.
  name: aichat.fyi Pricing API
  slug: aichat-fyi-pricing-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The Proxy.mjs API from aichat.fyi, for proxy.mjs.
  name: aichat.fyi Proxy.mjs API
  slug: aichat-fyi-proxy-mjs-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The Responses API from aichat.fyi, for responses.
  name: aichat.fyi Responses API
  slug: aichat-fyi-responses-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The Run.sh API from aichat.fyi, for run.sh.
  name: aichat.fyi Run.sh API
  slug: aichat-fyi-run-sh-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The .well Known API from aichat.fyi, for .well known.
  name: aichat.fyi .well Known API
  slug: aichat-fyi-well-known-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The Workers API from aichat.fyi, for workers.
  name: aichat.fyi Workers API
  slug: aichat-fyi-workers-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The x402 API from aichat.fyi, for x402.
  name: aichat.fyi X402 API
  slug: aichat-fyi-x402-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The Chat Completions API from aichat.fyi, for chat completions.
  name: aichat.fyi Chat Completions API
  slug: aichat-fyi-chat-completions-api
- baseURL: https://aichat.fyi
  baseurl_source: declared
  description: The Open Router API from aichat.fyi, for open router.
  name: aichat.fyi Open Router API
  slug: aichat-fyi-open-router-api
artifact_total: 37
common:
- group: build
  href: https://artifacts.apis.io/aichat-fyi/integrations/aichat-fyi-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aichat-fyi-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/aichat-fyi/agentic-access/aichat-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aichat-fyi-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/aichat-fyi/plans/aichat-fyi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aichat-fyi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aichat-fyi/rules/aichat-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/aichat-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/aichat-fyi/json-ld/aichat-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aichat-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/aichat-fyi/vocabulary/aichat-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aichat-fyi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aichat-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aichat-fyi/data-model/aichat-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aichat-fyi-data-model.yml
- group: design
  href: https://artifacts.apis.io/aichat-fyi/conventions/aichat-fyi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aichat-fyi-conventions.yml
- group: design
  href: https://artifacts.apis.io/aichat-fyi/errors/aichat-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aichat-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aichat-fyi/conformance/aichat-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aichat-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aichat-fyi/llms/aichat-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aichat-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/aichat-fyi/a2a/aichat-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aichat-fyi-a2a.yml
- group: build
  href: https://artifacts.apis.io/aichat-fyi/mcp/aichat-fyi-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/aichat-fyi-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aichat-fyi/mcp/aichat-fyi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aichat-fyi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aichat-fyi/well-known/aichat-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aichat-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/aichat-fyi/hosts/aichat-fyi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aichat-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/aichat-fyi/vendors/aichat-fyi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aichat-fyi-vendors.yml
- group: build
  href: https://artifacts.apis.io/aichat-fyi/packages/aichat-fyi-packages.yml
  title: ''
  type: SDKs
  url: packages/aichat-fyi-packages.yml
- group: build
  href: https://artifacts.apis.io/aichat-fyi/packages/aichat-fyi-packages.yml
  title: ''
  type: Packages
  url: packages/aichat-fyi-packages.yml
- group: auth
  href: https://artifacts.apis.io/aichat-fyi/authentication/aichat-fyi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aichat-fyi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://aichat.fyi/
- group: auth
  href: https://artifacts.apis.io/aichat-fyi/security/aichat-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aichat-fyi-domain-security.yml
- group: docs
  title: ''
  type: APIReference
  url: https://aichat.fyi/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://aichat.fyi/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://aichat.fyi/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aichat.fyi/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/staccDOTsol
- group: operate
  title: ''
  type: Support
  url: https://github.com/staccDOTsol/holosol-claude-plugin/issues
created: '2026-12-23'
description: 'aichat.fyi is a zero-account, multimodal AI inference gateway that exposes OpenAI-compatible (Chat Completions, Responses, Models), Anthropic Messages and OpenRouter-compatible endpoints in front of its own self-hosted staccs/* Qwen "Qwencoin" open-weight models, with optional bring-your-own-key passthrough. Access is keyless: a free SHA-256 micro proof-of-work tier, x402 v2 pay-per-call settlement in USDC/USDt0 on Base, Solana and X Layer, or Holosol prepaid API keys bought by card or USDC. It also runs a remote MCP Streamable HTTP server, an A2A JSON-RPC endpoint and a zero-dependency localhost proxy script, and publishes OpenAPI 3.1, llms.txt, an A2A agent card, an MCP server card, an x402 manifest and an RFC 9727 API catalog.'
json_schemas:
- name: AnthropicMessageRequest
  property_count: 6
  slug: aichat-fyi-anthropic-message-request
- name: ChatCompletionRequest
  property_count: 8
  slug: aichat-fyi-chat-completion-request
- name: JsonRpcRequest
  property_count: 4
  slug: aichat-fyi-json-rpc-request
- name: ResponsesRequest
  property_count: 5
  slug: aichat-fyi-responses-request
jsonld:
- class_count: 5
  name: Aichat Fyi Context
  property_count: 18
  slug: aichat-fyi-context
layout: provider
mcp_servers:
- description: Remote MCP server at aichat.fyi; 4 tools listed.
  name: aichat.fyi MCP Server
  slug: aichat-fyi-mcp-server
modified: '2026-12-23'
name: aichat.fyi
nav: Providers
network: true
overview: 'aichat.fyi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Anthropic API, Catalog API, Endpoints API, and 18 more. Tagged areas include Artificial Intelligence, Chat, Credit, Pricing, and Models.


  The aichat.fyi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  aichat.fyi''s developer surface includes authentication, API reference, documentation, pricing, support, and 24 more developer resources.'
plans:
- name: aichat.fyi Plans Pricing
  plan_count: 6
  slug: aichat-fyi-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: aichat.fyi Rate Limits
  slug: aichat-fyi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: aichat.fyi API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 3
  slug: aichat-fyi-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 15.1
      score: 12.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.45
  coverage:
    artifact_dirs: 25
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 65.1
    developer_ergonomics: 41.3
    discoverability: 81.7
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: aichat.fyi Authentication
  slug: aichat-fyi-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: aichat.fyi Domain Security
  slug: aichat-fyi-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: aichat-fyi-create-chat-completion
  slug: aichat-fyi-create-chat-completion
  url: https://artifacts.apis.io/aichat-fyi/skills/aichat-fyi-create-chat-completion.md
- name: aichat-fyi-free-pow-chat
  slug: aichat-fyi-free-pow-chat
  url: https://artifacts.apis.io/aichat-fyi/skills/aichat-fyi-free-pow-chat.md
- name: aichat-fyi-prepaid-key-anthropic-messages
  slug: aichat-fyi-prepaid-key-anthropic-messages
  url: https://artifacts.apis.io/aichat-fyi/skills/aichat-fyi-prepaid-key-anthropic-messages.md
- name: aichat-fyi-x402-paid-chat
  slug: aichat-fyi-x402-paid-chat
  url: https://artifacts.apis.io/aichat-fyi/skills/aichat-fyi-x402-paid-chat.md
slug: aichat-fyi
tags:
- Artificial Intelligence
- Chat
- Credit
- Pricing
- Models
website: https://aichat.fyi/
---
