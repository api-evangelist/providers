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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 110
  human_in_the_loop: 1
  name: Fireworks AI Agentic Access
  operation_count: 206
  slug: fireworks-ai-agentic-access
  summary_line: 206 operations · 110 acting · 1 human-in-the-loop
api_count: 6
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
artifact_total: 54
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
- group: design
  href: https://artifacts.apis.io/fireworks-ai/rules/fireworks-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/fireworks-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/fireworks-ai/rules/fireworks-ai-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fireworks-ai-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fireworks-ai/json-ld/fireworks-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fireworks-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/fireworks-ai/vocabulary/fireworks-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fireworks-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fireworks-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fireworks-ai/data-model/fireworks-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fireworks-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/fireworks-ai/cli/fireworks-ai-cli.yml
  title: ''
  type: CLI
  url: cli/fireworks-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/fireworks-ai/changelog/fireworks-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fireworks-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/fireworks-ai/conventions/fireworks-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fireworks-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://fireworks.ai/security
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.fireworks.ai/updates/changelog
- group: design
  href: https://artifacts.apis.io/fireworks-ai/lifecycle/fireworks-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fireworks-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fireworks-ai/errors/fireworks-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fireworks-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fireworks-ai/conformance/fireworks-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fireworks-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/fireworks-ai/overlays/fireworks-ai-anthropic-messages-openapi-other-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fireworks-ai-anthropic-messages-openapi-other-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fireworks-ai/llms/fireworks-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fireworks-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/fireworks-ai/a2a/fireworks-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fireworks-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/fireworks-ai/mcp/fireworks-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fireworks-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fireworks-ai/well-known/fireworks-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fireworks-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/fireworks-ai/hosts/fireworks-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fireworks-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/fireworks-ai/integrations/fireworks-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fireworks-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fireworks-ai/vendors/fireworks-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fireworks-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fireworks.ai/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fireworks.ai/
- group: auth
  title: ''
  type: Security
  url: https://fireworks.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fireworks.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://fireworks.ai/news/
- group: start
  title: ''
  type: Login
  url: https://app.fireworks.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.fireworks.ai/account/home
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.fireworks.ai/updates/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fireworks.ai/getting-started/quickstart
- group: auth
  href: https://artifacts.apis.io/fireworks-ai/security/fireworks-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fireworks-ai-trust-center.yml
- group: other
  href: https://artifacts.apis.io/fireworks-ai/capabilities/fireworks-ai-capability-edges.yml
  title: Fireworks AI Business Capability Map
  type: X-CapabilityMap
  url: capabilities/fireworks-ai-capability-edges.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fireworks.ai/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://docs.fireworks.ai/serverless/us-only-serverless
- group: operate
  title: ''
  type: IncidentNotification
  url: https://fireworks.ai/security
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
- group: build
  title: ''
  type: Integrations
  url: https://fireworks.ai/partners
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.fireworks.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://fireworks.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fireworks.ai/api-reference/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fw-ai-external
- group: start
  title: ''
  type: SignUp
  url: https://app.fireworks.ai/signup
- group: operate
  title: ''
  type: Support
  url: https://support.fireworks.ai/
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
json_schemas:
- name: CreateMessageParams
  property_count: 15
  slug: fireworks-ai-anthropic-create-message-params
- name: Message
  property_count: 8
  slug: fireworks-ai-anthropic-message
- name: ChatCompletionRequest
  property_count: 46
  slug: fireworks-ai-chat-completion-request
- name: ChatCompletionResponse
  property_count: 8
  slug: fireworks-ai-chat-completion-response
- name: ChatCompletionStreamResponse
  property_count: 8
  slug: fireworks-ai-chat-completion-stream-response
- name: CompletionRequest
  property_count: 40
  slug: fireworks-ai-completion-request
- name: CompletionResponse
  property_count: 7
  slug: fireworks-ai-completion-response
- name: CompletionStreamResponse
  property_count: 7
  slug: fireworks-ai-completion-stream-response
- name: CreateResponse
  property_count: 18
  slug: fireworks-ai-create-response
- name: DeleteResponse
  property_count: 1
  slug: fireworks-ai-delete-response
- name: FileUploadResponse
  property_count: 6
  slug: fireworks-ai-file-upload-response
- name: 'BaseTrainingConfig contains common configuration fields shared across

    different training job types.'
  property_count: 21
  slug: fireworks-ai-gateway-base-training-config
- name: gatewayBatchInferenceJob
  property_count: 21
  slug: fireworks-ai-gateway-batch-inference-job
- name: gatewayDeployment
  property_count: 56
  slug: fireworks-ai-gateway-deployment
- name: gatewayModel
  property_count: 44
  slug: fireworks-ai-gateway-model
- name: gatewayRlorTrainerJob
  property_count: 33
  slug: fireworks-ai-gateway-rlor-trainer-job
- name: gatewaySupervisedFineTuningJob
  property_count: 50
  slug: fireworks-ai-gateway-supervised-fine-tuning-job
- name: ResponseList
  property_count: 5
  slug: fireworks-ai-response-list
- name: Response
  property_count: 24
  slug: fireworks-ai-response
jsonld:
- class_count: 120
  name: Fireworks Ai Context
  property_count: 193
  slug: fireworks-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.fireworks.ai over HTTP; 3 tools listed.
  name: Fireworks AI MCP Server
  slug: fireworks-ai
modified: '2026-12-16'
name: Fireworks AI
nav: Providers
network: true
overview: 'Fireworks AI publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including anthropic-messages.openapi_other API, gateway-extra.openapi_Gateway API, Gateway.openapi Gateway API, and 2 more. Tagged areas include Artificial Intelligence, LLM, Inference, Multi-Modal, and Fine-Tuning.


  The Fireworks AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Fireworks AI''s developer surface includes CLI, changelog, getting-started guide, pricing, authentication, documentation, engineering blog, and 47 more developer resources.'
plans:
- name: Fireworks AI Plans Pricing
  plan_count: 22
  slug: fireworks-ai-plans-pricing
random_paper: 35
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
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Fireworks AI API Rules
  rule_count: 46
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 11
  slug: fireworks-ai-rules
score:
  band: exemplar
  composite: 71.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.06
      facet: regulatory
      mean: 17.9
      score: 38.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 67.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.76
  coverage:
    artifact_dirs: 38
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 71.4
    discoverability: 81.7
    operational_transparency: 78.6
  previous_composite: 71.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 20.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 38.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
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
- kind: trust-center
  name: Fireworks AI Trust Center
  slug: fireworks-ai-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 3
skills:
- name: fireworks-ai-batch-inference
  slug: fireworks-ai-batch-inference
  url: https://artifacts.apis.io/fireworks-ai/skills/fireworks-ai-batch-inference.md
- name: fireworks-ai-deploy-model
  slug: fireworks-ai-deploy-model
  url: https://artifacts.apis.io/fireworks-ai/skills/fireworks-ai-deploy-model.md
- name: public
  slug: fireworks-ai-public-SKILL
  url: https://artifacts.apis.io/fireworks-ai/skills/fireworks-ai-public-SKILL.md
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
