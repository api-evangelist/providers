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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: http://localhost:1234
  baseurl_source: declared
  description: Anthropic-compatible messages endpoint.
  name: LM Studio Anthropic Compatibility API
  phrasing_intents:
  - id: anthropicMessages
    intent: Send a message to a local model
    question: How do I send a prompt to a local model running in LM Studio?
  phrasing_ops: 1
  slug: lm-studio-anthropic-compatibility-api
- baseURL: http://localhost:1234
  baseurl_source: declared
  description: Native LM Studio chat inference with generation stats.
  name: LM Studio Chat API
  phrasing_intents:
  - id: createChat
    intent: Run chat inference with a loaded model
    question: How do I send a chat completion request to a model loaded in LM Studio?
  phrasing_ops: 1
  slug: lm-studio-chat-api
- baseURL: http://localhost:1234
  baseurl_source: declared
  description: List, load, unload, and download local models.
  name: LM Studio Models API
  phrasing_intents:
  - id: listModels
    intent: List loaded and downloaded models
    question: Which models are currently loaded into LM Studio?
  - id: loadModel
    intent: Load a model into memory
    question: How do I load a model into memory for local inference?
  - id: unloadModel
    intent: Unload a model from memory
    question: How do I free memory by unloading a model?
  - id: downloadModel
    intent: Download a model from the catalog
    question: How do I download a model from the Hugging Face catalog?
  - id: getDownloadStatus
    intent: Check model download progress
    question: Is my model download still in progress?
  phrasing_ops: 5
  slug: lm-studio-models-api
- baseURL: http://localhost:1234
  baseurl_source: declared
  description: OpenAI-compatible endpoints for reuse of existing OpenAI clients.
  name: LM Studio OpenAI Compatibility API
  phrasing_intents:
  - id: openaiListModels
    intent: List loaded models
    question: Which models have I loaded into LM Studio?
  - id: openaiChatCompletions
    intent: Chat with a loaded model
    question: How do I send a chat prompt to a model I loaded?
  - id: openaiCompletions
    intent: Generate a text completion via OpenAI-compatible endpoint
    question: How do I ask LM Studio to continue a prompt over the OpenAI /completions endpoint?
  - id: openaiEmbeddings
    intent: Create embeddings for text
    question: How do I turn a piece of text into vector embeddings?
  - id: openaiResponses
    intent: Create a chat response with the Responses API
    question: Can I use the Responses API to generate a chat response?
  phrasing_ops: 5
  slug: lm-studio-openai-compatibility-api
artifact_total: 14
collections:
- collection_type: open
  name: LM Studio Local Server Anthropic Compatibility API
  slug: open-lm-studio-anthropic-compatibility-api
- collection_type: open
  name: LM Studio Local Server Anthropic Compatibility Chat API
  slug: open-lm-studio-chat-api
- collection_type: open
  name: LM Studio Local Server Anthropic Compatibility Models API
  slug: open-lm-studio-models-api
- collection_type: open
  name: LM Studio Local Server Anthropic Compatibility OpenAI Compatibility API
  slug: open-lm-studio-openai-compatibility-api
common:
- group: other
  href: https://artifacts.apis.io/lm-studio/capabilities/lm-studio-capability-edges.yml
  title: LM Studio Business Capability Map
  type: CapabilityMap
  url: capabilities/lm-studio-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://lmstudio.ai/rss.xml
- group: other
  href: https://artifacts.apis.io/lm-studio/overlays/lm-studio-server-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lm-studio-server-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://lmstudio.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lmstudio.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://lmstudio.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://lmstudio.ai/docs/app/api/endpoints/rest
- group: start
  title: ''
  type: GettingStarted
  url: https://lmstudio.ai/docs/app
- group: company
  title: ''
  type: Blog
  url: https://lmstudio.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lmstudio-ai
- group: operate
  title: ''
  type: Support
  url: https://github.com/lmstudio-ai/lmstudio-bug-tracker
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lmstudio.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lmstudio.ai/privacy
- group: build
  href: https://artifacts.apis.io/lm-studio/packages/lm-studio-packages.yml
  title: ''
  type: Packages
  url: packages/lm-studio-packages.yml
- group: build
  href: https://artifacts.apis.io/lm-studio/packages/lm-studio-packages.yml
  title: ''
  type: SDKs
  url: packages/lm-studio-packages.yml
- group: build
  href: https://artifacts.apis.io/lm-studio/cli/lm-studio-cli.yml
  title: ''
  type: CLI
  url: cli/lm-studio-cli.yml
- group: agent
  href: https://artifacts.apis.io/lm-studio/mcp/lm-studio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/lm-studio-mcp.yml
- group: auth
  href: https://artifacts.apis.io/lm-studio/authentication/lm-studio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lm-studio-authentication.yml
- group: design
  href: https://artifacts.apis.io/lm-studio/conventions/lm-studio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lm-studio-conventions.yml
- group: design
  href: https://artifacts.apis.io/lm-studio/errors/lm-studio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lm-studio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lm-studio/lifecycle/lm-studio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lm-studio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lm-studio/conformance/lm-studio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lm-studio-conformance.yml
- group: design
  href: https://artifacts.apis.io/lm-studio/data-model/lm-studio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lm-studio-data-model.yml
- group: agent
  href: https://artifacts.apis.io/lm-studio/llms/lm-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lm-studio-llms.txt
- group: agent
  href: https://artifacts.apis.io/lm-studio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/lm-studio/security/lm-studio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lm-studio-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://lmstudio.ai/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/lm-studio/security/lm-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lm-studio-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/lm-studio/terms/lm-studio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lm-studio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lm-studio/privacy/lm-studio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lm-studio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lm-studio/eligibility/lm-studio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lm-studio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lm-studio/data-license/lm-studio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lm-studio-data-license.yml
created: '2026-07-17'
description: 'LM Studio is a desktop application for discovering, downloading, and running large language models (Llama, DeepSeek, Phi, Qwen, gpt-oss, and others) locally on macOS, Windows, and Linux. It runs GGUF and MLX models via llama.cpp and Apple''s MLX engine, and ships a local HTTP server that developers can drive from their own apps: a native LM Studio REST API (beta) under /api/v1 with generation stats, model load/unload/download and MCP-via-API, an OpenAI-compatible surface under /v1 (chat/completions, completions, embeddings, models, responses), and an Anthropic-compatible /v1/messages endpoint. It is complemented by Python (lmstudio) and TypeScript (@lmstudio/sdk) SDKs, the MIT-licensed lms command-line tool, headless/daemon operation, LM Link cross-device routing, and MCP host support. Backed by Matrix Partners.'
image: https://files.lmstudio.ai/bionic/lm-studio-bionic-og.jpg
layout: provider
modified: '2026-10-06'
name: LM Studio
nav: Providers
network: true
overview: 'LM Studio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Anthropic Compatibility API, Chat API, Models API, and 1 more. Tagged areas include Company, Artificial Intelligence, Local LLM, Machine Learning, and Inference.


  The LM Studio catalog on APIs.io includes 1 Spectral governance ruleset.


  LM Studio''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, CLI, authentication, and 25 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: LM Studio API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: lm-studio-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.83
  coverage:
    artifact_dirs: 32
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 13.5
    developer_ergonomics: 73.8
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 34.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lm-studio/lm-studio-2026-07-25T225416.png
security:
- kind: authentication
  name: LM Studio Authentication
  slug: lm-studio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LM Studio Domain Security
  slug: lm-studio-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LM Studio Vulnerability Disclosure
  slug: lm-studio-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: Load a model and run a chat
  slug: lm-studio-load-and-chat
  url: https://artifacts.apis.io/lm-studio/skills/lm-studio-load-and-chat.md
- name: Use LM Studio as an OpenAI drop-in
  slug: lm-studio-openai-drop-in
  url: https://artifacts.apis.io/lm-studio/skills/lm-studio-openai-drop-in.md
slug: lm-studio
tags:
- Company
- Artificial Intelligence
- Local LLM
- Machine Learning
- Inference
- Developer Tools
- LLM
- MCP
- SDK
- Desktop Application
website: https://lmstudio.ai
---
