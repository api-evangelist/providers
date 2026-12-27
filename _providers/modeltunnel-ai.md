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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://modeltunnel.ai/v1
  baseurl_source: declared
  description: OpenAI-compatible API (base https://modeltunnel.ai/v1, Bearer or x-api-key sk-mt- keys) exposing GET /models, GET /balance and POST /chat/completions with SSE streaming across ModelTunnel's frontier m
  name: ModelTunnel Chat Completions API
  slug: modeltunnel-ai-api
- description: x402 payment facilitator that verifies and settles EIP-3009 stablecoin payments on-chain for third-party APIs; documented base https://modeltunnel.ai/x402 with public GET /supported and POST /verify a
  name: ModelTunnel x402 Facilitator
  slug: x402-facilitator
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/modeltunnel-ai/plans/modeltunnel-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/modeltunnel-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/modeltunnel-ai/rules/modeltunnel-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/modeltunnel-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/modeltunnel-ai/json-ld/modeltunnel-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/modeltunnel-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/modeltunnel-ai/vocabulary/modeltunnel-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/modeltunnel-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/modeltunnel-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/modeltunnel-ai/data-model/modeltunnel-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modeltunnel-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/modeltunnel-ai/cli/modeltunnel-ai-cli.yml
  title: ''
  type: CLI
  url: cli/modeltunnel-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/modeltunnel-ai/conventions/modeltunnel-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/modeltunnel-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/modeltunnel-ai/authentication/modeltunnel-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modeltunnel-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/modeltunnel-ai/lifecycle/modeltunnel-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/modeltunnel-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/modeltunnel-ai/errors/modeltunnel-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/modeltunnel-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/modeltunnel-ai/errors/modeltunnel-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/modeltunnel-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/modeltunnel-ai/conformance/modeltunnel-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modeltunnel-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/modeltunnel-ai/overlays/modeltunnel-ai-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/modeltunnel-ai-openapi-generated-overlay.yaml
- group: build
  href: https://artifacts.apis.io/modeltunnel-ai/mcp/modeltunnel-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/modeltunnel-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/modeltunnel-ai/mcp/modeltunnel-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/modeltunnel-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/modeltunnel-ai/hosts/modeltunnel-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/modeltunnel-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/modeltunnel-ai/integrations/modeltunnel-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/modeltunnel-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/modeltunnel-ai/packages/modeltunnel-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/modeltunnel-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/modeltunnel-ai/packages/modeltunnel-ai-packages.yml
  title: ''
  type: Packages
  url: packages/modeltunnel-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/modeltunnel-ai/security/modeltunnel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modeltunnel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://modeltunnel.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://modeltunnel.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://modeltunnel.ai/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://modeltunnel.ai/docs/quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://modeltunnel.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://modeltunnel.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ModelTunnel
- group: start
  title: ''
  type: Login
  url: https://modeltunnel.ai/sign-in
- group: start
  title: ''
  type: Sandbox
  url: https://modeltunnel.ai/studio
- group: operate
  title: ''
  type: StatusPage
  url: https://modeltunnel.ai/status
- group: operate
  title: ''
  type: FAQ
  url: https://modeltunnel.ai/docs/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://modeltunnel.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modeltunnel.ai/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/modeltunnel
created: '2026-12-24'
description: ModelTunnel (modeltunnel.ai) is a unified AI API gateway and chat workspace that puts frontier text, image and video models (Claude, GPT, Gemini, DeepSeek, Grok, GLM, Seedream, Seedance, Wan, MiniMax and others) behind a single API key, listing each model's price next to the official one. Its Chat Completions API is compatible with the OpenAI and Anthropic SDKs and with tools such as Claude Code and Cursor, and the service offers a browser studio/playground, an auto mode for model routing, MCP and x402 documentation, and billing through Stripe or Web3 stablecoins (USDT/USDC).
image: https://modeltunnel.ai/opengraph-image?121d9f706c7bb43e
json_schemas:
- name: GetV1BalanceResponse
  property_count: 8
  slug: modeltunnel-ai-get-v1-balance-response
- name: GetV1ModelsResponse
  property_count: 8
  slug: modeltunnel-ai-get-v1-models-response
- name: PostV1ChatCompletionsRequest
  property_count: 3
  slug: modeltunnel-ai-post-v1-chat-completions-request
- name: PostV1ChatCompletionsResponse
  property_count: 5
  slug: modeltunnel-ai-post-v1-chat-completions-response
jsonld:
- class_count: 4
  name: Modeltunnel Ai Context
  property_count: 14
  slug: modeltunnel-ai-context
layout: provider
mcp_servers:
- description: ModelTunnel runs a remote Model Context Protocol server, documented at https://modeltunnel.ai/docs/mcp, that lets an agent call every ModelTunnel model as a tool and check its own balance and spend. C
  name: ModelTunnel MCP Server
  slug: modeltunnel
modified: '2026-12-24'
name: ModelTunnel
nav: Providers
network: true
overview: 'ModelTunnel is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Chat Completions API, and 1 more. Tagged areas include Company, Artificial Intelligence, AI Gateway, LLM, and Image Generation.


  The ModelTunnel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ModelTunnel''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 28 more developer resources.'
plans:
- name: ModelTunnel Plans Pricing
  plan_count: 3
  slug: modeltunnel-ai-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: ModelTunnel Rate Limits
  slug: modeltunnel-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: ModelTunnel API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: modeltunnel-ai-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    base: 45.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.89
  coverage:
    artifact_dirs: 25
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 26.1
    developer_ergonomics: 66.9
    discoverability: 68.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ModelTunnel Authentication
  slug: modeltunnel-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ModelTunnel Domain Security
  slug: modeltunnel-ai-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: modeltunnel-chat-with-auto-routing
  slug: modeltunnel-ai-chat-with-auto-routing
  url: https://artifacts.apis.io/modeltunnel-ai/skills/modeltunnel-ai-chat-with-auto-routing.md
- name: modeltunnel-check-spend
  slug: modeltunnel-ai-check-spend
  url: https://artifacts.apis.io/modeltunnel-ai/skills/modeltunnel-ai-check-spend.md
slug: modeltunnel-ai
tags:
- Company
- Artificial Intelligence
- AI Gateway
- LLM
- Image Generation
- Video Generation
- Chat Completions
- OpenAI-Compatible
website: https://modeltunnel.ai/
---
