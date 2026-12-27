---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: AI21 Labs Agentic Access
  operation_count: 5
  slug: ai21-labs-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 3
apis:
- description: The primary AI21 Studio REST API providing chat completions, library, batch, fine‑tuning, and Maestro endpoints.
  name: AI21 Studio API
  slug: studio-api
- description: Conversational completions endpoint backed by the Jamba family of hybrid Mamba/Transformer models (Jamba 1.5 Mini, Jamba 1.5 Large, Jamba 1.6). Accepts a message array, system prompts, temperature, ma
  name: AI21 Jamba Chat Completions API
  slug: chat-completions
- description: Dynamic planning system that, at inference time, determines the optimal sequence of actions to solve a task. Exposes run creation and retrieval endpoints, supports validated output for strict instruct
  name: AI21 Maestro API
  slug: maestro
- description: Managed file storage for RAG workflows. Upload, list, retrieve, update, and delete documents that Maestro and Jamba endpoints can ground on at inference time.
  name: AI21 File Library API
  slug: library
- description: Asynchronous batch processing for large volumes of Jamba completions. Submit a batch job, poll for status, and download results when the run completes.
  name: AI21 Batch API
  slug: batch
- description: Fine-tuning service for Jamba models supporting full, LoRA, and QLoRA strategies. Create training jobs from uploaded datasets and deploy the resulting model variants behind the standard chat completio
  name: AI21 Fine-Tuning API
  slug: fine-tuning
- description: Official Python SDK (ai21 on PyPI) wrapping the AI21 Studio REST API with sync and async clients, streaming support, LangChain / LlamaIndex integrations, and helpers for chat, Maestro, library, and ba
  name: AI21 Python SDK
  slug: python-sdk
- description: Official TypeScript and JavaScript client for the AI21 Studio API, with typed request and response models and streaming helpers for browser and Node.js runtimes.
  name: AI21 TypeScript / JavaScript SDK
  slug: typescript-sdk
- description: Open-weight releases of the Jamba family on Hugging Face for self-hosted inference via vLLM, Transformers, and other runtimes.
  name: AI21 Jamba on Hugging Face
  slug: huggingface
- baseURL: https://api.ai21.com/studio/v1
  baseurl_source: declared
  description: The Library API from AI21 Labs — 1 operation(s) for library.
  name: AI21 Labs Library API
  phrasing_intents:
  - id: getStudioV1LibraryFiles
    intent: List documents in the file library
    question: Which documents are in my file library?
  - id: postStudioV1LibraryFiles
    intent: Upload a file to the file library
    question: How do I upload a document to the file library?
  phrasing_ops: 2
  slug: ai21-labs-library-api
- baseURL: https://api.ai21.com/studio/v1
  baseurl_source: declared
  description: The Maestro API from AI21 Labs — 2 operation(s) for maestro.
  name: AI21 Labs Maestro API
  phrasing_intents:
  - id: postStudioV1MaestroRuns
    intent: Run a Maestro planning agent
    question: How do I kick off a Maestro planning run with a system prompt?
  - id: getStudioV1MaestroRunsByRunId
    intent: Get a Maestro run
    question: What did a Maestro run return?
  phrasing_ops: 2
  slug: ai21-labs-maestro-api
- baseURL: https://api.ai21.com/studio/v1
  baseurl_source: declared
  description: The Gateway API from AI21 Labs, for gateway.
  name: AI21 Labs Gateway API
  slug: ai21-labs-gateway-api
- baseURL: https://api.ai21.com/studio/v1
  baseurl_source: declared
  description: The Harness API from AI21 Labs, for harness.
  name: AI21 Labs Harness API
  slug: ai21-labs-harness-api
- baseURL: https://api.ai21.com/studio/v1
  baseurl_source: declared
  description: The Jamba Complete API from AI21 Labs, for jamba complete.
  name: AI21 Labs Jamba Complete API
  slug: ai21-labs-jamba-complete-api
- baseURL: https://api.ai21.com/studio/v1
  baseurl_source: declared
  description: The Library management API from AI21 Labs, for library management.
  name: AI21 Labs Library management API
  slug: ai21-labs-library-management-api
- baseURL: https://api.ai21.com/studio/v1
  baseurl_source: declared
  description: The RAG Engine API from AI21 Labs, for rag engine.
  name: AI21 Labs RAG Engine API
  slug: ai21-labs-rag-engine-api
- baseURL: https://api.ai21.com/studio/v1
  baseurl_source: declared
  description: The Secrets API from AI21 Labs, for secrets.
  name: AI21 Labs Secrets API
  slug: ai21-labs-secrets-api
- baseURL: https://api.ai21.com/studio/v1
  baseurl_source: declared
  description: The Solutions API from AI21 Labs, for solutions.
  name: AI21 Labs Solutions API
  slug: ai21-labs-solutions-api
- baseURL: https://api.ai21.com/studio/v1
  baseurl_source: declared
  description: The Solutions Preview API from AI21 Labs, for solutions preview.
  name: AI21 Labs Solutions Preview API
  slug: ai21-labs-solutions-preview-api
- baseURL: https://api.ai21.com/studio/v1
  baseurl_source: declared
  description: The Studio API from AI21 Labs, for studio.
  name: AI21 Labs Studio API
  slug: ai21-labs-studio-api
- baseURL: https://api.ai21.com/studio/v1
  baseurl_source: declared
  description: The Tokenwise API from AI21 Labs, for tokenwise.
  name: AI21 Labs Tokenwise API
  slug: ai21-labs-tokenwise-api
- baseURL: https://api.ai21.com/studio/v1
  baseurl_source: declared
  description: The Website Connector API from AI21 Labs, for website connector.
  name: AI21 Labs Website Connector API
  slug: ai21-labs-website-connector-api
- baseURL: https://api.ai21.com
  baseurl_source: declared
  description: The Chat Completions API from AI21 Labs — 1 operation(s) for chat completions.
  name: AI21 Labs Chat Completions API
  phrasing_intents:
  - id: postStudioV1ChatCompletions
    intent: Get a chat completion with Jamba
    question: How do I send a chat message to Jamba and get a reply?
  phrasing_ops: 1
  slug: ai21-labs-chat-completions-api
artifact_total: 67
asyncapis:
- description: AsyncAPI description of AI21 Labs' documented streaming surface. The AI21 Studio Jamba chat completions endpoint streams partial responses over HTTP using Server-Sent Events (SSE) when the `stream` re
  name: AI21 Studio Streaming API
  slug: ai21-labs-asyncapi
collections:
- collection_type: open
  name: AI21 Studio Chat API
  slug: open-ai21-labs-chat-api
- collection_type: open
  name: AI21 Studio Chat Library API
  slug: open-ai21-labs-library-api
- collection_type: open
  name: AI21 Studio Chat Maestro API
  slug: open-ai21-labs-maestro-api
- collection_type: open
  name: AI21 Studio API
  slug: open-ai21-labs
common:
- group: agent
  href: https://artifacts.apis.io/ai21-labs/well-known/ai21-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ai21-labs-well-known.yml
- group: design
  href: https://artifacts.apis.io/ai21-labs/rules/ai21-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/ai21-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/ai21-labs/rules/ai21-labs-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ai21-labs-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ai21-labs/json-ld/ai21-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ai21-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/ai21-labs/vocabulary/ai21-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ai21-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ai21-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/ai21-labs/asyncapi/ai21-labs-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/ai21-labs-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/ai21-labs/data-model/ai21-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ai21-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/ai21-labs/errors/ai21-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ai21-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ai21-labs/conformance/ai21-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ai21-labs-conformance.yml
- group: other
  href: https://artifacts.apis.io/ai21-labs/overlays/ai21-labs-chat-completions-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ai21-labs-chat-completions-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ai21-labs/llms/ai21-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ai21-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/ai21-labs/a2a/ai21-labs-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ai21-labs-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ai21-labs/mcp/ai21-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ai21-labs-mcp.yml
- group: other
  href: https://artifacts.apis.io/ai21-labs/hosts/ai21-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ai21-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/ai21-labs/integrations/ai21-labs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ai21-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ai21-labs/vendors/ai21-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ai21-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/ai21-labs/packages/ai21-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/ai21-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/ai21-labs/packages/ai21-labs-packages.yml
  title: ''
  type: Packages
  url: packages/ai21-labs-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.ai21.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ai21.com/terms-policies/terms-of-use/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ai21.com/
- group: auth
  title: ''
  type: Security
  url: https://www.ai21.com/security/vdp/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ai21.com/terms-policies/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.ai21.com/newsroom/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ai21.com/docs/maestro-rag-quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ai21.com\
- group: operate
  href: https://artifacts.apis.io/ai21-labs/rate-limits/ai21-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ai21-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ai21-labs/finops/ai21-labs-finops.yml
  title: ''
  type: FinOps
  url: finops/ai21-labs-finops.yml
- group: commercial
  href: https://artifacts.apis.io/ai21-labs/plans/ai21-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ai21-labs-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ai21-labs/capabilities/ai21-labs-capability-edges.yml
  title: AI21 Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/ai21-labs-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/AI21Labs/ai21-python/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/AI21Labs/ai21-python/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/AI21Labs/ai21-python/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/AI21Labs/ai21-python/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/ai21-labs/agentic-access/ai21-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ai21-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ai21-labs/security/ai21-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai21-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ai21-labs/authentication/ai21-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ai21-labs-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.ai21.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ai21.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ai21.com/reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AI21Labs
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/ai21labs
- group: company
  title: ''
  type: Blog
  url: https://www.ai21.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ai21.com/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.ai21.com/changelog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ai21/
- group: other
  title: ''
  type: X
  url: https://x.com/AI21Labs
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.ai21.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/ai21-labs/terms/ai21-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ai21-labs-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/ai21-labs/data-license/ai21-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ai21-labs-data-license.yml
- group: company
  title: ''
  type: Website
  url: https://www.ai21.com
created: '2026-05-23'
description: AI21 Labs is an enterprise foundation-model company best known for the Jamba family of open-weight hybrid Mamba/Transformer models and AI21 Maestro, a dynamic planning system that orchestrates tools, retrieval, and validated output during inference. The platform exposes a Bearer-token REST API at api.ai21.com covering chat completions, conversational RAG over a managed file library, batch processing, fine-tuning, and function calling. Official Python and TypeScript SDKs wrap the API with sync and async clients and integrate natively into LangChain and LlamaIndex. Jamba weights are also published on Hugging Face for self-hosted vLLM deployment.
finops:
- has_sources: true
  method: derived
  name: AI21 Labs Finops
  primary_unit: 1m input tokens
  service_category: ''
  slug: ai21-labs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ai21-labs.png
json_schemas:
- name: AgentOptimization
  property_count: 7
  slug: ai21-labs-agent-optimization
- name: AgentOut
  property_count: 13
  slug: ai21-labs-agent-out
- name: Assistant
  property_count: 24
  slug: ai21-labs-assistant
- name: Body_v1_library_upload
  property_count: 9
  slug: ai21-labs-body-v1-library-upload
- name: ChatCompletion
  property_count: 4
  slug: ai21-labs-chat-completion
- name: ChatCompletionVllmStreamingMessage
  property_count: 4
  slug: ai21-labs-chat-completion-vllm-streaming-message
- name: ChatRequest
  property_count: 12
  slug: ai21-labs-chat-request
- name: ConfigProfileOut
  property_count: 9
  slug: ai21-labs-config-profile-out
- name: CreateAssistantRequest
  property_count: 13
  slug: ai21-labs-create-assistant-request
- name: CreateMaestroRunsPayload
  property_count: 17
  slug: ai21-labs-create-maestro-runs-payload
- name: CreateSecretPayload
  property_count: 2
  slug: ai21-labs-create-secret-payload
- name: FileResponse
  property_count: 12
  slug: ai21-labs-file-response
- name: FilesUpdateRequest
  property_count: 2
  slug: ai21-labs-files-update-request
- name: GenerateAssistantResponse
  property_count: 26
  slug: ai21-labs-generate-assistant-response
- name: IngestionBatchStatusResponse
  property_count: 3
  slug: ai21-labs-ingestion-batch-status-response
- name: InsightFeedbackIn
  property_count: 2
  slug: ai21-labs-insight-feedback-in
- name: InsightOut
  property_count: 16
  slug: ai21-labs-insight-out
- name: MCPStorageResponse
  property_count: 10
  slug: ai21-labs-mcpstorage-response
- name: ModifyAssistantRequest
  property_count: 14
  slug: ai21-labs-modify-assistant-request
- name: ProviderKeyOut
  property_count: 4
  slug: ai21-labs-provider-key-out
- name: UpdateSecretPayload
  property_count: 2
  slug: ai21-labs-update-secret-payload
- name: WebsiteConnectorCreateConfigPayload
  property_count: 6
  slug: ai21-labs-website-connector-create-config-payload
- name: WebsiteConnectorIngestUrlPayload
  property_count: 1
  slug: ai21-labs-website-connector-ingest-url-payload
- name: WebsiteConnectorIngestWebsitePayload
  property_count: 3
  slug: ai21-labs-website-connector-ingest-website-payload
- name: WebsiteConnectorRetryIngestWebsitePayload
  property_count: 1
  slug: ai21-labs-website-connector-retry-ingest-website-payload
jsonld:
- class_count: 120
  name: Ai21 Labs Context
  property_count: 191
  slug: ai21-labs-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.ai21.com over HTTP.
  name: AI21 Labs MCP Server
  slug: ai21-labs
modified: '2026-05-29'
name: AI21 Labs
nav: Providers
network: true
overview: 'AI21 Labs publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including AI21 Jamba Chat Completions API, Library API, Maestro API, and 20 more. Tagged areas include Artificial Intelligence, Foundation Models, LLM, Jamba, and Mamba.


  The AI21 Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  AI21 Labs'' developer surface includes getting-started guide, authentication, documentation, API reference, engineering blog, pricing, changelog, and 45 more developer resources.'
plans:
- name: AI21 Labs Plans Pricing
  plan_count: 7
  slug: ai21-labs-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: AI21 Labs Rate Limits
  slug: ai21-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: AI21 Labs — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: ai21-labs-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: AI21 Labs API Rules
  rule_count: 51
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 9
  slug: ai21-labs-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 17.9
      score: 27.9
      weight: 0.15
    - against: base
      contribution: -1.06
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.35
  coverage:
    artifact_dirs: 41
    catalog_earned: 82.8
    catalog_earned_first_party: 12.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 70.4
    developer_ergonomics: 59.9
    discoverability: 81.7
    operational_transparency: 47.6
  open_source:
    applies: true
    score: 50.0
  previous_composite: 60.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 21.4
      derived: 0
      marker_coverage: 92.9
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ai21-labs/ai21-labs-2026-06-20T170826.png
security:
- kind: authentication
  name: AI21 Labs Authentication
  slug: ai21-labs-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AI21 Labs Domain Security
  slug: ai21-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: ai21-labs-create-and-retrieve-maestro-run
  slug: ai21-labs-create-and-retrieve-maestro-run
  url: https://artifacts.apis.io/ai21-labs/skills/ai21-labs-create-and-retrieve-maestro-run.md
- name: ai21-labs-library-manage-files
  slug: ai21-labs-library-manage-files
  url: https://artifacts.apis.io/ai21-labs/skills/ai21-labs-library-manage-files.md
- name: ai21-labs-library-management
  slug: ai21-labs-library-management
  url: https://artifacts.apis.io/ai21-labs/skills/ai21-labs-library-management.md
- name: ai21-labs-website-connector-ingest-and-monitor
  slug: ai21-labs-website-connector-ingest-and-monitor
  url: https://artifacts.apis.io/ai21-labs/skills/ai21-labs-website-connector-ingest-and-monitor.md
slug: ai21-labs
tags:
- Artificial Intelligence
- Foundation Models
- LLM
- Jamba
- Mamba
- RAG
- Agents
- Maestro
- Inference
- Enterprise AI
- Fine-Tuning
website: https://www.ai21.com/
---
