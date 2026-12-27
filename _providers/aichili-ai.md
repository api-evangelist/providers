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
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 2
  name: AI Chili Agentic Access
  operation_count: 65
  slug: aichili-ai-agentic-access
  summary_line: 65 operations · 39 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: Remote Streamable HTTP Model Context Protocol server (registry ID io.github.AI-Chili/aichili) exposing tools to inspect models, estimate and dry-run credit costs, submit video generations and poll res
  name: AI Chili MCP Server
  slug: aichili-mcp-server
- baseURL: https://aichili.ai/api/v1
  baseurl_source: declared
  description: The account API from AI Chili, for account.
  name: AI Chili Account API
  slug: aichili-ai-account-api
- baseURL: https://aichili.ai/api/v1
  baseurl_source: declared
  description: The agent API from AI Chili, for agent.
  name: AI Chili Agent API
  slug: aichili-ai-agent-api
- baseURL: https://aichili.ai/api/v1
  baseurl_source: declared
  description: The assets API from AI Chili, for assets.
  name: AI Chili Assets API
  slug: aichili-ai-assets-api
- baseURL: https://aichili.ai/api/v1
  baseurl_source: declared
  description: The audio API from AI Chili, for audio.
  name: AI Chili Audio API
  slug: aichili-ai-audio-api
- baseURL: https://aichili.ai/api/v1
  baseurl_source: declared
  description: The llm API from AI Chili, for llm.
  name: AI Chili Llm API
  slug: aichili-ai-llm-api
- baseURL: https://aichili.ai/api/v1
  baseurl_source: declared
  description: The router-jobs API from AI Chili, for router-jobs.
  name: AI Chili Router Jobs API
  slug: aichili-ai-router-jobs-api
- baseURL: https://aichili.ai/api/v1
  baseurl_source: declared
  description: The token-gateway API from AI Chili, for token-gateway.
  name: AI Chili Token Gateway API
  slug: aichili-ai-token-gateway-api
- baseURL: https://aichili.ai/api/v1
  baseurl_source: declared
  description: The uploads API from AI Chili, for uploads.
  name: AI Chili Uploads API
  slug: aichili-ai-uploads-api
- baseURL: https://aichili.ai/api/v1
  baseurl_source: declared
  description: The Credits API from AI Chili, for credits.
  name: AI Chili Credits API
  slug: aichili-ai-credits-api
- baseURL: https://aichili.ai/api/v1
  baseurl_source: declared
  description: The Generations API from AI Chili, for generations.
  name: AI Chili Generations API
  slug: aichili-ai-generations-api
- baseURL: https://aichili.ai/api/v1
  baseurl_source: declared
  description: The Registry API from AI Chili, for registry.
  name: AI Chili Registry API
  slug: aichili-ai-registry-api
artifact_total: 36
common:
- group: build
  href: https://artifacts.apis.io/aichili-ai/integrations/aichili-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aichili-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/aichili-ai/agentic-access/aichili-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aichili-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/aichili-ai/rate-limits/aichili-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aichili-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aichili-ai/plans/aichili-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aichili-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aichili-ai/rules/aichili-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/aichili-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/aichili-ai/json-ld/aichili-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aichili-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/aichili-ai/vocabulary/aichili-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aichili-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aichili-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aichili-ai/data-model/aichili-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aichili-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/aichili-ai/cli/aichili-ai-cli.yml
  title: ''
  type: CLI
  url: cli/aichili-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/aichili-ai/changelog/aichili-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aichili-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/aichili-ai/conventions/aichili-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aichili-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/aichili-ai/conventions/aichili-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aichili-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/aichili-ai/sandbox/aichili-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aichili-ai-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://aichili.ai/ai-policy.html
- group: operate
  title: ''
  type: Deprecation
  url: https://aichili.ai/developers
- group: design
  href: https://artifacts.apis.io/aichili-ai/lifecycle/aichili-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aichili-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aichili-ai/errors/aichili-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/aichili-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/aichili-ai/errors/aichili-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aichili-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aichili-ai/conformance/aichili-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aichili-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aichili-ai/llms/aichili-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aichili-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/aichili-ai/a2a/aichili-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aichili-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/aichili-ai/mcp/aichili-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/aichili-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aichili-ai/mcp/aichili-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aichili-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/aichili-ai/well-known/aichili-ai-videoapi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aichili-ai-videoapi-security.txt
- group: auth
  href: https://artifacts.apis.io/aichili-ai/well-known/aichili-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aichili-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/aichili-ai/well-known/aichili-ai-chilicut-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aichili-ai-chilicut-security.txt
- group: agent
  href: https://artifacts.apis.io/aichili-ai/well-known/aichili-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aichili-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/aichili-ai/hosts/aichili-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aichili-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/aichili-ai/vendors/aichili-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aichili-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/aichili-ai/packages/aichili-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/aichili-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/aichili-ai/packages/aichili-ai-packages.yml
  title: ''
  type: Packages
  url: packages/aichili-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/aichili-ai/authentication/aichili-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aichili-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aichili-ai/security/aichili-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aichili-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aichili-ai/security/aichili-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aichili-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aichili.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aichili.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://aichili.ai/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://videoplatform.aichili.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AI-Chili
- group: start
  title: ''
  type: Login
  url: https://videoplatform.aichili.ai/login
- group: commercial
  title: ''
  type: Pricing
  url: https://aichili.ai/pricing.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aichili.ai/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aichili.ai/terms.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://aichili.ai/changelog
- group: operate
  title: ''
  type: Support
  url: https://aichili.ai/contact
- group: build
  title: ''
  type: Integrations
  url: https://aichili.ai/integrations
- group: company
  title: ''
  type: About
  url: https://aichili.ai/about
- group: other
  title: ''
  type: AITransparency
  url: https://aichili.ai/ai-policy.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aichili.ai/privacy.html
- group: other
  title: ''
  type: Subprocessors
  url: https://aichili.ai/privacy.html
- group: other
  title: ''
  type: DataResidency
  url: https://aichili.ai/privacy.html
- group: operate
  title: ''
  type: IncidentNotification
  url: https://aichili.ai/privacy.html
- group: other
  title: ''
  type: NoticeAndAction
  url: https://aichili.ai/ai-policy.html
created: '2026-12-24'
description: AI Chili (AIChili), operated by AI Chili Inc. of Vancouver, BC, Canada, is a cinematic AI video generation studio and developer platform. It generates text-to-video and image-to-video cinema shots and long-form lip-synced talking avatars across several production engines from one non-expiring pay-as-you-go credit wallet. Developers reach it through an OpenAPI 3.1 REST gateway authenticated with chili_sk_ API keys (with a zero-cost dry-run plan endpoint for exact credit quotes), a broader control-plane API covering uploads, assets, audio, LLM gateway and agent sessions, a remote Streamable HTTP MCP server, and official npm, Homebrew, Docker and Python CLI/MCP packages. The company also runs the OnlyChili / ChiliCut creator streaming storefront.
image: https://aichili.ai/showcase/hero-promo.jpg
json_schemas:
- name: AgentSessionOut
  property_count: 26
  slug: aichili-ai-agent-session-out
- name: AnthropicMessagesIn
  property_count: 17
  slug: aichili-ai-anthropic-messages-in
- name: CreditBalanceResponse
  property_count: 7
  slug: aichili-ai-credit-balance-response
- name: GenerationCreateRequest
  property_count: 5
  slug: aichili-ai-generation-create-request
- name: GenerationCreate
  property_count: 11
  slug: aichili-ai-generation-create
- name: GenerationJobResponse
  property_count: 7
  slug: aichili-ai-generation-job-response
- name: GenerationOut
  property_count: 32
  slug: aichili-ai-generation-out
- name: GenerationPlanResponse
  property_count: 6
  slug: aichili-ai-generation-plan-response
- name: OpenAiChatCompletionsIn
  property_count: 17
  slug: aichili-ai-open-ai-chat-completions-in
- name: OpenAiResponsesIn
  property_count: 15
  slug: aichili-ai-open-ai-responses-in
- name: RegistryResponse
  property_count: 2
  slug: aichili-ai-registry-response
jsonld:
- class_count: 120
  name: Aichili Ai Context
  property_count: 348
  slug: aichili-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at aichili.ai over streamable HTTP requiring an API key; 7 tools listed.
  name: AI Chili MCP Server
  slug: ai-chili-mcp-server
modified: '2026-12-24'
name: AI Chili
nav: Providers
network: true
overview: 'AI Chili publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Agent API, Assets API, and 9 more. Tagged areas include Company, Artificial Intelligence, Video Generation, Generative AI, and Talking Avatars.


  The AI Chili catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AI Chili''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, pricing, and 47 more developer resources.'
plans:
- name: AI Chili Plans Pricing
  plan_count: 4
  slug: aichili-ai-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 3
  name: AI Chili Rate Limits
  slug: aichili-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: AI Chili API Rules
  rule_count: 65
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 20
  slug: aichili-ai-rules
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.74
      facet: regulatory
      mean: 17.9
      score: 49.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.57
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 71.5
    discoverability: 85.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 27.3
      derived: 0
      marker_coverage: 72.7
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 49.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AI Chili Authentication
  slug: aichili-ai-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: AI Chili Domain Security
  slug: aichili-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AI Chili Vulnerability Disclosure
  slug: aichili-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: aichili-ai-cancel-generation
  slug: aichili-ai-cancel-generation
  url: https://artifacts.apis.io/aichili-ai/skills/aichili-ai-cancel-generation.md
- name: aichili-ai-check-credits
  slug: aichili-ai-check-credits
  url: https://artifacts.apis.io/aichili-ai/skills/aichili-ai-check-credits.md
- name: aichili-ai-generate-video
  slug: aichili-ai-generate-video
  url: https://artifacts.apis.io/aichili-ai/skills/aichili-ai-generate-video.md
- name: aichili-ai-upload-reference
  slug: aichili-ai-upload-reference
  url: https://artifacts.apis.io/aichili-ai/skills/aichili-ai-upload-reference.md
slug: aichili-ai
tags:
- Company
- Artificial Intelligence
- Video Generation
- Generative AI
- Talking Avatars
- MCP
- Media
website: https://aichili.ai/
---
