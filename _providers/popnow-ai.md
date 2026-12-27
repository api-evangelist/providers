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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: PopNow AI Agentic Access
  operation_count: 43
  slug: popnow-ai-agentic-access
  summary_line: 43 operations · 21 acting
api_count: 1
apis:
- baseURL: https://api.popnow.ai
  baseurl_source: declared
  description: The Account API from PopNow AI — 2 operation(s) for account.
  name: PopNow AI Account API
  slug: popnow-ai-account-api
- baseURL: https://api.popnow.ai
  baseurl_source: declared
  description: 'Installable skill presets for AI coding agents (Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, Windsurf and more than 20 others): list and search the catalog, read one skill''s install folders'
  name: PopNow AI Agent Skills API
  slug: popnow-ai-agent-skills-api
- baseURL: https://api.popnow.ai
  baseurl_source: declared
  description: Long-term private asset library. Saved files are kept until you delete them and are referenced as popnow://a/<id> in generation requests made with keys of the same workspace. A personal key reaches yo
  name: PopNow AI Assets API
  slug: popnow-ai-assets-api
- baseURL: https://api.popnow.ai
  baseurl_source: declared
  description: The Media API from PopNow AI — 4 operation(s) for media.
  name: PopNow AI Media API
  slug: popnow-ai-media-api
- baseURL: https://api.popnow.ai
  baseurl_source: declared
  description: The Models API from PopNow AI — 2 operation(s) for models.
  name: PopNow AI Models API
  slug: popnow-ai-models-api
- baseURL: https://api.popnow.ai
  baseurl_source: declared
  description: Chat models through the standard protocols (OpenAI Chat Completions and Responses, Anthropic Messages, Gemini generateContent), the OpenAI Videos protocol shell under `/v1` (create, retrieve and downl
  name: PopNow AI OpenAI Compatible API
  slug: popnow-ai-openai-compatible-api
- baseURL: https://api.popnow.ai
  baseurl_source: declared
  description: Your saved recipes and workflows from popnow.ai (and the ones your team shares with you), runnable with one call; and your Poppie skills, readable as instructions. Runs require explicit USD approval a
  name: PopNow AI Recipes API
  slug: popnow-ai-recipes-api
- baseURL: https://api.popnow.ai
  baseurl_source: declared
  description: The Tasks API from PopNow AI — 6 operation(s) for tasks.
  name: PopNow AI Tasks API
  slug: popnow-ai-tasks-api
artifact_total: 22
asyncapis:
- description: ''
  name: Popnow Ai Webhooks
  slug: popnow-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/popnow-ai/capabilities/popnow-ai-capability-edges.yml
  title: PopNow AI Business Capability Map
  type: CapabilityMap
  url: capabilities/popnow-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/popnow-ai/agentic-access/popnow-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/popnow-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/popnow-ai/rate-limits/popnow-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/popnow-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/popnow-ai/plans/popnow-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/popnow-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/popnow-ai/rules/popnow-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/popnow-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/popnow-ai/json-ld/popnow-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/popnow-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/popnow-ai/vocabulary/popnow-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/popnow-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/popnow-ai/asyncapi/popnow-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/popnow-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/popnow-ai/data-model/popnow-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/popnow-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/popnow-ai/conventions/popnow-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/popnow-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/popnow-ai/conventions/popnow-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/popnow-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/popnow-ai/errors/popnow-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/popnow-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/popnow-ai/conformance/popnow-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/popnow-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/popnow-ai/llms/popnow-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/popnow-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/popnow-ai/well-known/popnow-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/popnow-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/popnow-ai/hosts/popnow-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/popnow-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/popnow-ai/vendors/popnow-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/popnow-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://popnow.ai/terms
- group: start
  title: ''
  type: Sandbox
  url: https://popnow.ai/api/console
- group: build
  title: ''
  type: SDKs
  url: https://popnow.ai/api/sdks
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://popnow.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://popnow.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/popnow-ai
- group: docs
  title: ''
  type: Documentation
  url: https://popnow.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://popnow.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://popnow.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://popnow.ai/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://popnow.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/popnow-ai/authentication/popnow-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/popnow-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/popnow-ai/security/popnow-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/popnow-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://popnow.ai/
created: '2026-11-21'
description: PopNow AI is a browser‑based AI creative studio that lets users generate images, videos, audio, and music using over 210 AI models. Users pay per run with credit packs that never expire and there is no subscription fee. The platform offers tools for ads, films, games, comics, and other content, providing price protection and refunds for failed or off‑spec runs.
image: https://popnow.ai/og/default/en-0b87589a.jpg
json_schemas:
- name: AgentSkillDetail
  property_count: 16
  slug: popnow-ai-agent-skill-detail
- name: AgentSkill
  property_count: 15
  slug: popnow-ai-agent-skill
- name: ChatCompletionRequest
  property_count: 14
  slug: popnow-ai-chat-completion-request
- name: CreateTaskRequest
  property_count: 8
  slug: popnow-ai-create-task-request
- name: OpenAIModelList
  property_count: 2
  slug: popnow-ai-open-aimodel-list
- name: SavedUSDRun
  property_count: 12
  slug: popnow-ai-saved-usdrun
jsonld:
- class_count: 56
  name: Popnow Ai Context
  property_count: 240
  slug: popnow-ai-context
layout: provider
modified: '2026-11-21'
name: PopNow AI
nav: Providers
network: true
overview: 'PopNow AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Agent Skills API, Assets API, and 5 more. Tagged areas include Pay-as-you-go and Creative Studio.


  The PopNow AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PopNow AI''s developer surface includes sandbox, pricing, documentation, changelog, engineering blog, getting-started guide, API reference, and 24 more developer resources.'
plans:
- name: PopNow AI Plans Pricing
  plan_count: 4
  slug: popnow-ai-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 6
  name: PopNow AI Rate Limits
  slug: popnow-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: PopNow AI API Rules
  rule_count: 56
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 14
  slug: popnow-ai-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.3
  coverage:
    artifact_dirs: 27
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 78.9
    developer_ergonomics: 55.8
    discoverability: 64.3
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PopNow AI Authentication
  slug: popnow-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PopNow AI Domain Security
  slug: popnow-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: popnow-ai
tags:
- Pay-as-you-go
- Creative Studio
website: https://popnow.ai/
---
