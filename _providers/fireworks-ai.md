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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: platform
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 110
  human_in_the_loop: 1
  name: Fireworks AI Agentic Access
  operation_count: 206
  slug: fireworks-ai-agentic-access
  summary_line: 206 operations · 110 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL: https://api.fireworks.ai/inference/v1
  baseurl_source: declared
  description: The anthropic-messages.openapi_other API from Fireworks AI — 1 operation(s) for anthropic-messages.openapi_other.
  name: Fireworks AI anthropic-messages.openapi_other API
  phrasing_intents:
  - id: messages_post
    intent: Send a message in a conversation
    question: How do I send a user message to a model and get a reply back?
  phrasing_ops: 1
  slug: fireworks-ai-anthropic-messages-openapi-other-api
- baseURL: https://api.fireworks.ai/inference/v1
  baseurl_source: declared
  description: The gateway-extra.openapi_Gateway API from Fireworks AI — 1 operation(s) for gateway-extra.openapi_gateway.
  name: Fireworks AI gateway-extra.openapi_Gateway API
  phrasing_intents:
  - id: Gateway_UploadDatasetFile
    intent: Upload a file into a dataset
    question: How do I add a file to an existing dataset?
  phrasing_ops: 1
  slug: fireworks-ai-gateway-extra-openapi-gateway-api
- baseURL: https://api.fireworks.ai/inference/v1
  baseurl_source: declared
  description: The gateway.openapi_Gateway API from Fireworks AI — 126 operation(s) for gateway.openapi_gateway.
  name: Fireworks AI Gateway.openapi Gateway API
  slug: fireworks-ai-gateway-openapi-gateway-api
- baseURL: https://api.fireworks.ai/inference/v1
  baseurl_source: declared
  description: The responses.openapi_other API from Fireworks AI — 2 operation(s) for responses.openapi_other.
  name: Fireworks AI Responses.openapi Other API
  phrasing_intents:
  - id: create_response_v1_responses_post
    intent: Generate a model response
    question: How do I get a model to answer a question?
  - id: list_responses_v1_responses_get
    intent: List my model responses
    question: Which model responses have I generated?
  - id: get_response_v1_responses__response_id__get
    intent: Get a model response
    question: What did a specific response say?
  - id: delete_response_v1_responses__response_id__delete
    intent: Delete a model response
    question: Can I permanently delete a response?
  phrasing_ops: 4
  slug: fireworks-ai-responses-openapi-other-api
- baseURL: https://api.fireworks.ai/inference/v1
  baseurl_source: declared
  description: The text-completion.openapi_other API from Fireworks AI — 2 operation(s) for text-completion.openapi_other.
  name: Fireworks AI Text Completion.openapi Other API
  phrasing_intents:
  - id: create_completion_v1_completions_post
    intent: Generate a text completion from a prompt
    question: How do I get a model to finish a piece of text I give it?
  - id: create_chat_completion_v1_chat_completions_post
    intent: Send a chat message and get a model reply
    question: How do I have a chat conversation with a model over the API?
  phrasing_ops: 2
  slug: fireworks-ai-text-completion-openapi-other-api
artifact_total: 29
asyncapis:
- description: AsyncAPI description of the Fireworks AI streaming inference surface. Fireworks streams generation deltas over HTTP using Server-Sent Events (SSE) on a single `text/event-stream` response when `stream
  name: Fireworks AI Streaming Inference API
  slug: fireworks-ai-asyncapi
collections:
- collection_type: open
  name: Fireworks AI Anthropic Compatible Messages anthropic-messages.openapi_other API
  slug: open-fireworks-ai-anthropic-messages-openapi-other-api
- collection_type: open
  name: Fireworks AI Anthropic Compatible Messages API
  slug: open-fireworks-ai-anthropic-messages
- collection_type: open
  name: Fireworks AI Anthropic Compatible Messages anthropic-messages.openapi_other Chat API
  slug: open-fireworks-ai-chat-api
- collection_type: open
  name: Fireworks AI Anthropic Compatible Messages anthropic-messages.openapi_other Completions API
  slug: open-fireworks-ai-completions-api
- collection_type: open
  name: Fireworks AI Anthropic Compatible Messages anthropic-messages.openapi_other Gateway API
  slug: open-fireworks-ai-gateway-api
- collection_type: open
  name: Fireworks AI Anthropic Compatible Messages anthropic-messages.openapi_other gateway-extra.openapi_Gateway API
  slug: open-fireworks-ai-gateway-extra-openapi-gateway-api
- collection_type: open
  name: Fireworks AI Anthropic Compatible Messages anthropic-messages.openapi_other gateway.openapi_Gateway API
  slug: open-fireworks-ai-gateway-openapi-gateway-api
- collection_type: open
  name: Gateway REST API
  slug: open-fireworks-ai-gateway
- collection_type: open
  name: Gateway REST API
  slug: open-fireworks-ai-merged
- collection_type: open
  name: Fireworks AI Anthropic Compatible anthropic-.openapi_other Messages API
  slug: open-fireworks-ai-messages-api
- collection_type: open
  name: Fireworks AI Anthropic Compatible Messages anthropic-messages.openapi_other Responses API
  slug: open-fireworks-ai-responses-api
- collection_type: open
  name: Fireworks AI Anthropic Compatible Messages anthropic-messages.openapi_other responses.openapi_other API
  slug: open-fireworks-ai-responses-openapi-other-api
- collection_type: open
  name: Fireworks Responses API
  slug: open-fireworks-ai-responses
- collection_type: open
  name: Fireworks AI Anthropic Compatible Messages anthropic-messages.openapi_other text-completion.openapi_other API
  slug: open-fireworks-ai-text-completion-openapi-other-api
- collection_type: open
  name: Fireworks Text Completion API
  slug: open-fireworks-ai-text-completion
common:
- group: other
  href: https://artifacts.apis.io/fireworks-ai/capabilities/fireworks-ai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/fireworks-ai-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://fireworks.ai/pricing
- group: agent
  href: https://artifacts.apis.io/fireworks-ai/agentic-access/fireworks-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fireworks-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fireworks-ai/security/fireworks-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fireworks-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fireworks-ai/authentication/fireworks-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fireworks-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fw-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fireworks-ai
- group: company
  title: ''
  type: Website
  url: https://fireworks.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fireworks.ai/
- group: commercial
  href: https://artifacts.apis.io/fireworks-ai/plans/fireworks-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fireworks-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fireworks-ai/rate-limits/fireworks-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fireworks-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fireworks-ai/finops/fireworks-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/fireworks-ai-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.fireworks.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://fireworks.ai/blog
created: '2026-05-08'
description: Fireworks AI is a production-grade inference platform for open-source and proprietary generative models. The Fireworks API hosts Llama, DeepSeek, Qwen, Mixtral, Stable Diffusion, and other models with serverless pay-per-token, on-demand dedicated GPU, and batch deployment options, plus managed fine-tuning.
finops:
- has_sources: true
  method: generated
  name: Fireworks AI Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: fireworks-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fireworks-ai.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.fireworks.ai over HTTP; 3 tools listed.
  name: Fireworks AI MCP Server
  slug: fireworks-ai
modified: '2026-05-29'
name: Fireworks AI
nav: Providers
network: true
overview: 'Fireworks AI publishes 5 API contracts indexed on the [APIs.io](https://apis.io/) network, including anthropic-messages.openapi_other API, gateway-extra.openapi_Gateway API, Gateway.openapi Gateway API, and 2 more. Tagged areas include Artificial Intelligence, LLM, Inference, Multi-Modal, and Fine-Tuning.


  The Fireworks AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Fireworks AI''s developer surface includes pricing, authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Fireworks AI Plans Pricing
  plan_count: 22
  slug: fireworks-ai-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 9
  name: Fireworks AI Rate Limits
  slug: fireworks-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Fireworks AI — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: fireworks-ai-asyncapi-spectral-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 17.9
      score: 5.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.7
  coverage:
    artifact_dirs: 20
    catalog_earned: 67.8
    catalog_earned_first_party: 24.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 34.0
    contract_governance: 11.4
    contract_quality: 46.9
    developer_ergonomics: 30.2
    discoverability: 80.0
    operational_transparency: 33.3
  previous_composite: 35.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 20.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fireworks-ai/fireworks-ai-2026-06-20T181235.png
security:
- kind: authentication
  name: Fireworks AI Authentication
  slug: fireworks-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fireworks AI Domain Security
  slug: fireworks-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fireworks-ai
tags:
- Artificial Intelligence
- LLM
- Inference
- Multi-Modal
- Fine-Tuning
- GPU
website: https://fireworks.ai/
---
