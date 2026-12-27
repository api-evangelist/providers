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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 1
  name: UncensoredLLM Agentic Access
  operation_count: 88
  slug: uncensoredllm-ai-agentic-access
  summary_line: 88 operations · 41 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote Model Context Protocol server over Streamable HTTP exposing the model catalog, cost estimates, daily proof, chat, multi-model compare, search, embeddings, rerank, transcription and media genera
  name: UncensoredLLM MCP Server
  slug: uncensoredllm-mcp-server
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: 'Speech to text: transcription and translation into English.'
  name: UncensoredLLM Audio API
  slug: uncensoredllm-ai-audio-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: The account's available balance, read by any of its keys.
  name: UncensoredLLM Balance API
  slug: uncensoredllm-ai-balance-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: 'Batch API: upload a JSONL file of requests, run it within 24 hours, download the answers.'
  name: UncensoredLLM Batch API
  slug: uncensoredllm-ai-batch-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: Model requests in the OpenAI, Anthropic and Gemini wire formats.
  name: UncensoredLLM Chat API
  slug: uncensoredllm-ai-chat-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: 'Log export: every request, host-free, to your own webhook, Langfuse or any OpenTelemetry (OTLP/HTTP) backend. An admin key or a console sign-in.'
  name: UncensoredLLM Exports API
  slug: uncensoredllm-ai-exports-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: 'Opt-in checks on your own traffic: blocked patterns, prompt injection detection and a tool policy, per key or as the organization''s default.'
  name: UncensoredLLM Guardrails API
  slug: uncensoredllm-ai-guardrails-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: 'Invoices: a PDF per credited top-up, numbered INV-<year>-<n> per organization, with the billing details the organization saved. An admin key or a console sign-in.'
  name: UncensoredLLM Invoices API
  slug: uncensoredllm-ai-invoices-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: 'The key API: hand out keys that each carry their own prepaid budget, and manage them with an admin key.'
  name: UncensoredLLM Keys API
  slug: uncensoredllm-ai-keys-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: 'The organization MCP gateway: your MCP servers behind one endpoint, on your API key.'
  name: UncensoredLLM MCP API
  slug: uncensoredllm-ai-mcp-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: Images, video, speech and 3D.
  name: UncensoredLLM Media API
  slug: uncensoredllm-ai-media-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: This document.
  name: UncensoredLLM Meta API
  slug: uncensoredllm-ai-meta-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: What a key can call, and the public catalog with prices.
  name: UncensoredLLM Models API
  slug: uncensoredllm-ai-models-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: 'Saved presets: a model, fallbacks, params, a system prompt and tools under one name, called as `model: "@preset/<name>"`.'
  name: UncensoredLLM Presets API
  slug: uncensoredllm-ai-presets-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: Cost before sending.
  name: UncensoredLLM Pricing API
  slug: uncensoredllm-ai-pricing-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: What a finished request cost, and the signed proof of it.
  name: UncensoredLLM Receipts API
  slug: uncensoredllm-ai-receipts-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: 'Web search on its own: the chat tools'' web_search as one request, billed per search.'
  name: UncensoredLLM Search API
  slug: uncensoredllm-ai-search-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: 'Session traces: requests grouped by the x-session-id they carried, and the usage log as CSV. An admin key or a console sign-in.'
  name: UncensoredLLM Sessions API
  slug: uncensoredllm-ai-sessions-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: 'Sign in with UncensoredLLM: an app gets a key for its user through OAuth with PKCE.'
  name: UncensoredLLM Sign In API
  slug: uncensoredllm-ai-sign-in-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: 'Public feeds: service status with 90 days of incidents, status emails by subscription, and the daily real-model check.'
  name: UncensoredLLM Status API
  slug: uncensoredllm-ai-status-api
- baseURL: https://api.uncensoredllm.ai
  baseurl_source: declared
  description: 'Account-event webhooks: balance.low, balance.empty, key.budget_reached, key.limit_reached, topup.credited, payment.failed, incident.opened and incident.resolved, signed to up to three HTTPS URLs.'
  name: UncensoredLLM Webhooks API
  slug: uncensoredllm-ai-webhooks-api
artifact_total: 41
asyncapis:
- description: ''
  name: Uncensoredllm Ai Webhooks
  slug: uncensoredllm-ai-webhooks
common:
- group: design
  href: https://artifacts.apis.io/uncensoredllm-ai/asyncapi/uncensoredllm-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/uncensoredllm-ai-webhooks.yml
- group: company
  title: ''
  type: Newsroom
  url: https://uncensoredllm.ai/media
- group: agent
  href: https://artifacts.apis.io/uncensoredllm-ai/agentic-access/uncensoredllm-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uncensoredllm-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/uncensoredllm-ai/rate-limits/uncensoredllm-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uncensoredllm-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uncensoredllm-ai/plans/uncensoredllm-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uncensoredllm-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/uncensoredllm-ai/rules/uncensoredllm-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/uncensoredllm-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/uncensoredllm-ai/json-ld/uncensoredllm-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uncensoredllm-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/uncensoredllm-ai/vocabulary/uncensoredllm-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uncensoredllm-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/uncensoredllm-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/uncensoredllm-ai/data-model/uncensoredllm-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uncensoredllm-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/uncensoredllm-ai/changelog/uncensoredllm-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/uncensoredllm-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/uncensoredllm-ai/conventions/uncensoredllm-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/uncensoredllm-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/uncensoredllm-ai/conventions/uncensoredllm-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uncensoredllm-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/uncensoredllm-ai/sandbox/uncensoredllm-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/uncensoredllm-ai-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://uncensoredllm.ai/acceptable-use
- group: design
  href: https://artifacts.apis.io/uncensoredllm-ai/lifecycle/uncensoredllm-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uncensoredllm-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/uncensoredllm-ai/errors/uncensoredllm-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/uncensoredllm-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/uncensoredllm-ai/errors/uncensoredllm-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uncensoredllm-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uncensoredllm-ai/conformance/uncensoredllm-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uncensoredllm-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/uncensoredllm-ai/llms/uncensoredllm-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uncensoredllm-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/uncensoredllm-ai/a2a/uncensoredllm-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/uncensoredllm-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/uncensoredllm-ai/mcp/uncensoredllm-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/uncensoredllm-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/uncensoredllm-ai/mcp/uncensoredllm-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uncensoredllm-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/uncensoredllm-ai/well-known/uncensoredllm-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uncensoredllm-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/uncensoredllm-ai/well-known/uncensoredllm-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uncensoredllm-ai-app-security.txt
- group: auth
  href: https://artifacts.apis.io/uncensoredllm-ai/well-known/uncensoredllm-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uncensoredllm-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/uncensoredllm-ai/well-known/uncensoredllm-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uncensoredllm-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/uncensoredllm-ai/hosts/uncensoredllm-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uncensoredllm-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/uncensoredllm-ai/integrations/uncensoredllm-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/uncensoredllm-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/uncensoredllm-ai/vendors/uncensoredllm-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/uncensoredllm-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/uncensoredllm-ai/packages/uncensoredllm-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/uncensoredllm-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/uncensoredllm-ai/packages/uncensoredllm-ai-packages.yml
  title: ''
  type: Packages
  url: packages/uncensoredllm-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://uncensoredllm.ai/status
- group: start
  title: ''
  type: Sandbox
  url: https://uncensoredllm.ai/playground
- group: auth
  href: https://artifacts.apis.io/uncensoredllm-ai/authentication/uncensoredllm-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uncensoredllm-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/uncensoredllm-ai/security/uncensoredllm-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uncensoredllm-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/uncensoredllm-ai/security/uncensoredllm-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uncensoredllm-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uncensoredllm.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://uncensoredllm.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://uncensoredllm.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://uncensoredllm.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://uncensoredllm.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://uncensoredllm.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.uncensoredllm.ai/console
- group: operate
  title: ''
  type: Support
  url: https://uncensoredllm.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uncensoredllm.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uncensoredllm.ai/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://uncensoredllm.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://uncensoredllm.ai/privacy
created: '2026-12-24'
description: UncensoredLLM (operated by Uplink Switch LLC) is a prepaid, OpenAI-compatible AI model gateway serving abliterated and uncensored open-weight models alongside chat, embedding, rerank, transcription, image, video, speech and 3D models on one key and one base URL. It accepts the OpenAI, Anthropic Messages and Google Gemini wire formats, prices per token in USD with optional monthly usage plans, and also exposes a remote MCP server, x402 keyless payment, signed billing receipts, batches, webhooks and key management APIs.
image: https://uncensoredllm.ai/opengraph-image
json_schemas:
- name: Catalog
  property_count: 9
  slug: uncensoredllm-ai-catalog
- name: ChatCompletionRequest
  property_count: 13
  slug: uncensoredllm-ai-chat-completion-request
- name: KeyCreate
  property_count: 26
  slug: uncensoredllm-ai-key-create
- name: KeyPatch
  property_count: 24
  slug: uncensoredllm-ai-key-patch
- name: MessagesRequest
  property_count: 11
  slug: uncensoredllm-ai-messages-request
- name: StatusFeed
  property_count: 4
  slug: uncensoredllm-ai-status-feed
jsonld:
- class_count: 81
  name: Uncensoredllm Ai Context
  property_count: 266
  slug: uncensoredllm-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.uncensoredllm.ai requiring an API key; 15 tools listed.
  name: UncensoredLLM MCP server
  slug: uncensoredllm-mcp-server
- description: ''
  name: MCP Server Card
  slug: mcp-server-card
modified: '2026-12-24'
name: UncensoredLLM
nav: Providers
network: true
overview: 'UncensoredLLM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Audio API, Balance API, Batch API, and 18 more. Tagged areas include Company, Artificial Intelligence, LLM, AI Gateway, and OpenAI-Compatible.


  The UncensoredLLM catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  UncensoredLLM''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, engineering blog, pricing, and 42 more developer resources.'
plans:
- name: UncensoredLLM Plans Pricing
  plan_count: 5
  slug: uncensoredllm-ai-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 9
  name: UncensoredLLM Rate Limits
  slug: uncensoredllm-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: UncensoredLLM API Rules
  rule_count: 68
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 16
  slug: uncensoredllm-ai-rules
score:
  band: exemplar
  composite: 71.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.14
      facet: regulatory
      mean: 17.9
      score: 38.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 66.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.97
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 81.6
    developer_ergonomics: 55.2
    discoverability: 86.7
    operational_transparency: 73.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 38.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: UncensoredLLM Authentication
  slug: uncensoredllm-ai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: UncensoredLLM Domain Security
  slug: uncensoredllm-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: UncensoredLLM Vulnerability Disclosure
  slug: uncensoredllm-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: uncensoredllm-ai-batch-processing
  slug: uncensoredllm-ai-batch-processing
  url: https://artifacts.apis.io/uncensoredllm-ai/skills/uncensoredllm-ai-batch-processing.md
- name: uncensoredllm-ai-chat-completion
  slug: uncensoredllm-ai-chat-completion
  url: https://artifacts.apis.io/uncensoredllm-ai/skills/uncensoredllm-ai-chat-completion.md
- name: uncensoredllm-ai-media-generation
  slug: uncensoredllm-ai-media-generation
  url: https://artifacts.apis.io/uncensoredllm-ai/skills/uncensoredllm-ai-media-generation.md
slug: uncensoredllm-ai
tags:
- Company
- Artificial Intelligence
- LLM
- AI Gateway
- OpenAI-Compatible
- MCP
- Uncensored Models
- Image Generation
website: https://uncensoredllm.ai/
---
