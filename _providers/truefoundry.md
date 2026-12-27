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
    agent_card: near-conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: TrueFoundry Agentic Access
  operation_count: 14
  slug: truefoundry-agentic-access
  summary_line: 14 operations · 10 acting
api_count: 1
apis:
- description: The TrueFoundry MCP (Model Context Protocol) Gateway provides a centralized registry and proxy for managing MCP servers accessible to AI agents. It handles authentication, access control, schema valid
  name: TrueFoundry MCP Gateway API
  slug: truefoundry-mcp-gateway-api
- description: The TrueFoundry Platform API provides programmatic access to the TrueFoundry MLOps platform for managing applications, deployments, users, and infrastructure resources. It enables automation of servic
  name: TrueFoundry Platform API
  slug: truefoundry-platform-api
- description: TrueFoundry's Model Serving capability enables deployment and management of LLM and embedding models using backends like vLLM and Triton on Kubernetes infrastructure. It provides APIs for deploying mo
  name: TrueFoundry Model Serving API
  slug: truefoundry-model-serving-api
- description: 'The TrueFoundry Model Registry provides a versioned repository for storing and managing machine learning models backed by cloud storage such as S3, GCS, Azure Blob, or Minio. It supports programmatic '
  name: TrueFoundry Model Registry API
  slug: truefoundry-model-registry-api
- baseURL: https://gateway.truefoundry.ai/api/llm
  baseurl_source: declared
  description: Speech and audio processing
  name: TrueFoundry Audio API
  phrasing_intents:
  - id: createSpeech
    intent: Convert text to speech
    question: How do I turn a text prompt into spoken audio?
  - id: createTranscription
    intent: Transcribe speech to text
    question: How do I turn an audio file into text?
  phrasing_ops: 2
  slug: truefoundry-audio-api
- baseURL: https://gateway.truefoundry.ai/api/llm
  baseurl_source: declared
  description: Batch request processing
  name: TrueFoundry Batches API
  phrasing_intents:
  - id: createBatch
    intent: Submit a batch of async requests
    question: How do I send a large number of requests to the AI Gateway asynchronously?
  - id: getBatch
    intent: Check a batch's status
    question: Has my batch finished processing?
  phrasing_ops: 2
  slug: truefoundry-batches-api
- baseURL: https://gateway.truefoundry.ai/api/llm
  baseurl_source: declared
  description: Text embedding operations
  name: TrueFoundry Embeddings API
  phrasing_intents:
  - id: createEmbeddings
    intent: Generate vector embeddings for text
    question: How do I turn a search phrase into vector embeddings for semantic similarity?
  phrasing_ops: 1
  slug: truefoundry-embeddings-api
- baseURL: https://gateway.truefoundry.ai/api/llm
  baseurl_source: declared
  description: File upload and management
  name: TrueFoundry Files API
  phrasing_intents:
  - id: listFiles
    intent: List uploaded files
    question: Which files have I uploaded to the AI Gateway?
  - id: uploadFile
    intent: Upload a file for the API
    question: How do I upload a file so I can use it with the API?
  - id: getFile
    intent: Get a file's metadata
    question: What purpose and size does a particular uploaded file have?
  - id: deleteFile
    intent: Delete an uploaded file
    question: How do I remove a file I uploaded?
  phrasing_ops: 4
  slug: truefoundry-files-api
- baseURL: https://gateway.truefoundry.ai/api/llm
  baseurl_source: declared
  description: Image generation and manipulation
  name: TrueFoundry Images API
  phrasing_intents:
  - id: generateImages
    intent: Generate images from text prompts
    question: How do I generate a picture from a text prompt?
  phrasing_ops: 1
  slug: truefoundry-images-api
- baseURL: https://gateway.truefoundry.ai/api/llm
  baseurl_source: declared
  description: Available model listing
  name: TrueFoundry Models API
  phrasing_intents:
  - id: listModels
    intent: List models available through the gateway
    question: Which language models can I call through the TrueFoundry AI Gateway?
  phrasing_ops: 1
  slug: truefoundry-models-api
- baseURL: https://gateway.truefoundry.ai/api/llm
  baseurl_source: declared
  description: Content moderation
  name: TrueFoundry Moderations API
  phrasing_intents:
  - id: createModeration
    intent: Moderate text for policy violations
    question: Does this text violate content policy?
  phrasing_ops: 1
  slug: truefoundry-moderations-api
- baseURL: https://gateway.truefoundry.ai/api/llm
  baseurl_source: declared
  description: Reranking for search relevance
  name: TrueFoundry Rerank API
  phrasing_intents:
  - id: rerankDocuments
    intent: Rerank documents by relevance to a query
    question: How do I rank a list of documents by how relevant they are to a search?
  phrasing_ops: 1
  slug: truefoundry-rerank-api
- baseURL: https://app.truefoundry.com/api/llm
  baseurl_source: declared
  description: Chat completion operations for LLM conversation
  name: TrueFoundry Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate chat completions across 1000+ models
    question: How do I send a chat message to a model through TrueFoundry?
  phrasing_ops: 1
  slug: truefoundry-chat-completions-api
artifact_total: 68
collections:
- collection_type: postman
  name: TrueFoundry AI Gateway Audio API
  slug: postman-truefoundry-audio-api
- collection_type: postman
  name: TrueFoundry AI Gateway Audio Batches API
  slug: postman-truefoundry-batches-api
- collection_type: postman
  name: TrueFoundry AI Gateway Audio Chat API
  slug: postman-truefoundry-chat-api
- collection_type: postman
  name: TrueFoundry AI Gateway Audio Embeddings API
  slug: postman-truefoundry-embeddings-api
- collection_type: postman
  name: TrueFoundry AI Gateway Audio Files API
  slug: postman-truefoundry-files-api
- collection_type: postman
  name: TrueFoundry AI Gateway Audio Images API
  slug: postman-truefoundry-images-api
- collection_type: postman
  name: TrueFoundry AI Gateway Audio Models API
  slug: postman-truefoundry-models-api
- collection_type: postman
  name: TrueFoundry AI Gateway Audio Moderations API
  slug: postman-truefoundry-moderations-api
- collection_type: postman
  name: TrueFoundry AI Gateway Audio Rerank API
  slug: postman-truefoundry-rerank-api
- collection_type: open
  name: TrueFoundry AI Gateway API
  slug: open-truefoundry-ai-gateway
- collection_type: open
  name: TrueFoundry AI Gateway Audio API
  slug: open-truefoundry-audio-api
- collection_type: open
  name: TrueFoundry AI Gateway Audio Batches API
  slug: open-truefoundry-batches-api
- collection_type: open
  name: TrueFoundry AI Gateway Audio Chat API
  slug: open-truefoundry-chat-api
- collection_type: open
  name: TrueFoundry AI Gateway Audio Embeddings API
  slug: open-truefoundry-embeddings-api
- collection_type: open
  name: TrueFoundry AI Gateway Audio Files API
  slug: open-truefoundry-files-api
- collection_type: open
  name: TrueFoundry AI Gateway Audio Images API
  slug: open-truefoundry-images-api
- collection_type: open
  name: TrueFoundry AI Gateway Audio Models API
  slug: open-truefoundry-models-api
- collection_type: open
  name: TrueFoundry AI Gateway Audio Moderations API
  slug: open-truefoundry-moderations-api
- collection_type: open
  name: TrueFoundry AI Gateway Audio Rerank API
  slug: open-truefoundry-rerank-api
common:
- group: design
  href: https://artifacts.apis.io/truefoundry/rules/truefoundry-rules.yml
  title: ''
  type: Spectral
  url: rules/truefoundry-rules.yml
- group: design
  href: https://artifacts.apis.io/truefoundry/rules/truefoundry-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/truefoundry-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/truefoundry/json-ld/truefoundry-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/truefoundry-context.jsonld
- group: design
  href: https://artifacts.apis.io/truefoundry/vocabulary/truefoundry-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/truefoundry-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/truefoundry/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/truefoundry/data-model/truefoundry-data-model.yml
  title: ''
  type: DataModel
  url: data-model/truefoundry-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.truefoundry.com/security
- group: operate
  title: ''
  type: Deprecation
  url: https://changelogs.truefoundry.com/announcements/deprecation-of-common-tools-v0-135-0/
- group: design
  href: https://artifacts.apis.io/truefoundry/lifecycle/truefoundry-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/truefoundry-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/truefoundry/errors/truefoundry-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/truefoundry-problem-types.yml
- group: design
  href: https://artifacts.apis.io/truefoundry/conformance/truefoundry-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truefoundry-conformance.yml
- group: other
  href: https://artifacts.apis.io/truefoundry/overlays/truefoundry-audio-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/truefoundry-audio-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/truefoundry/llms/truefoundry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truefoundry-llms.txt
- group: auth
  href: https://artifacts.apis.io/truefoundry/well-known/truefoundry-truefoundry-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truefoundry-truefoundry-security.txt
- group: auth
  href: https://artifacts.apis.io/truefoundry/well-known/truefoundry-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truefoundry-security.txt
- group: agent
  href: https://artifacts.apis.io/truefoundry/well-known/truefoundry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truefoundry-well-known.yml
- group: other
  href: https://artifacts.apis.io/truefoundry/hosts/truefoundry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/truefoundry-hosts.yml
- group: build
  href: https://artifacts.apis.io/truefoundry/integrations/truefoundry-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/truefoundry-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/truefoundry/vendors/truefoundry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/truefoundry-vendors.yml
- group: build
  href: https://artifacts.apis.io/truefoundry/packages/truefoundry-packages.yml
  title: ''
  type: Packages
  url: packages/truefoundry-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.truefoundry.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.truefoundry.com/security
- group: operate
  title: ''
  type: Roadmap
  url: https://www.truefoundry.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truefoundry.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.truefoundry.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://www.truefoundry.com/docs/api-reference/image/edit-images
- group: auth
  href: https://artifacts.apis.io/truefoundry/security/truefoundry-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/truefoundry-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/truefoundry/plans/truefoundry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truefoundry-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/truefoundry/rate-limits/truefoundry-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/truefoundry-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/truefoundry/finops/truefoundry-finops.yml
  title: ''
  type: FinOps
  url: finops/truefoundry-finops.yml
- group: other
  href: https://artifacts.apis.io/truefoundry/capabilities/truefoundry-capability-edges.yml
  title: TrueFoundry Business Capability Map
  type: CapabilityMap
  url: capabilities/truefoundry-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/truefoundry/truefoundry-python-sdk/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/truefoundry/truefoundry-python-sdk/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/truefoundry/truefoundry-python-sdk/blob/main/CONTRIBUTING.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/truefoundry/overview
- group: other
  href: https://artifacts.apis.io/truefoundry/a2a/truefoundry-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/truefoundry-a2a.yml
- group: agent
  href: https://artifacts.apis.io/truefoundry/agentic-access/truefoundry-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/truefoundry-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/truefoundry/security/truefoundry-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/truefoundry-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/truefoundry/security/truefoundry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truefoundry-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/truefoundry/authentication/truefoundry-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truefoundry-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/truefoundry
- group: company
  title: ''
  type: Website
  url: https://www.truefoundry.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.truefoundry.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.truefoundry.com/docs/ai-gateway/quick-start
- group: auth
  title: ''
  type: Authentication
  url: https://www.truefoundry.com/docs/ai-gateway/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://www.truefoundry.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.truefoundry.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.truefoundry.com/docs/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/truefoundry
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/truefoundry/truefoundry-python-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/truefoundry/truefoundry-python-sdk
- group: start
  title: ''
  type: Signup
  url: https://app.truefoundry.com/signup
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/truefoundry/mcp-servers
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/truefoundry/skills
- group: operate
  title: ''
  type: Support
  url: https://www.truefoundry.com/book-demo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/truefoundry/tfy-ai-gateway-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/truefoundry/tfy-hermes-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/truefoundry/tfy-local-ai-setup
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.truefoundry.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.truefoundry.com/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://truefoundry.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://truefoundry.com/.well-known/skills/index.json
coverage:
  checked: '2026-12-12'
  detail: Documentation pages are served as HTML with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://www.truefoundry.com/docs/api-reference/image/edit-images
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-16'
description: TrueFoundry is a Kubernetes-native enterprise AI platform for deploying and managing agentic AI workloads. It provides an AI Gateway, MCP Gateway, model serving, fine-tuning, and a full MLOps platform that works across on-premises, VPC, hybrid, or public cloud environments.
examples:
- key_count: 2
  name: TrueFoundry Chat Completion Example
  slug: truefoundry-chat-completion-example
- key_count: 2
  name: TrueFoundry Embeddings Example
  slug: truefoundry-embeddings-example
finops:
- has_sources: true
  method: derived
  name: TrueFoundry Finops
  primary_unit: user
  service_category: ''
  slug: truefoundry-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: BatchObject
  property_count: 9
  slug: truefoundry-batchobject
- name: Chat Completion Request
  property_count: 7
  slug: truefoundry-chat-completion
- name: ChatCompletionRequest
  property_count: 15
  slug: truefoundry-chatcompletionrequest
- name: ChatCompletionResponse
  property_count: 8
  slug: truefoundry-chatcompletionresponse
- name: EmbeddingRequest
  property_count: 5
  slug: truefoundry-embeddingrequest
- name: EmbeddingResponse
  property_count: 4
  slug: truefoundry-embeddingresponse
- name: FileObject
  property_count: 6
  slug: truefoundry-fileobject
- name: ImageGenerationRequest
  property_count: 6
  slug: truefoundry-imagegenerationrequest
- name: ImageGenerationResponse
  property_count: 2
  slug: truefoundry-imagegenerationresponse
- name: ModelObject
  property_count: 4
  slug: truefoundry-modelobject
json_structures:
- name: TrueFoundry Chat Completion Structure
  property_count: 0
  slug: truefoundry-chat-completion-structure
- name: TrueFoundry Structure
  property_count: 0
  slug: truefoundry-structure
jsonld:
- class_count: 28
  name: Truefoundry Context
  property_count: 1
  slug: truefoundry-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: TrueFoundry
nav: Providers
network: true
overview: 'TrueFoundry publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Audio API, Batches API, Embeddings API, and 10 more. Tagged areas include AI Platform, Enterprise AI, Kubernetes, LLM Gateway, and MLOps.


  The TrueFoundry catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  TrueFoundry''s developer surface includes API reference, authentication, documentation, getting-started guide, pricing, engineering blog, changelog, and 55 more developer resources.'
plans:
- name: TrueFoundry Plans Pricing
  plan_count: 3
  slug: truefoundry-plans-pricing
- name: TrueFoundry Price Estimates
  plan_count: 0
  slug: truefoundry-price-estimates
random_paper: 23
rate_limits:
- limit_count: 6
  name: TrueFoundry Rate Limits
  slug: truefoundry-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TrueFoundry — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: truefoundry-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: TrueFoundry API Rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 2
    info: 0
    warn: 4
  slug: truefoundry-rules
score:
  band: strong
  composite: 66.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.98
  coverage:
    artifact_dirs: 42
    catalog_earned: 77.4
    catalog_earned_first_party: 12.0
    catalog_gap: 37.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 45.5
    contract_quality: 64.0
    developer_ergonomics: 56.4
    discoverability: 85.0
    operational_transparency: 47.6
  previous_composite: 66.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/truefoundry/truefoundry-2026-06-20T195805.png
security:
- kind: authentication
  name: TrueFoundry Authentication
  slug: truefoundry-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TrueFoundry Domain Security
  slug: truefoundry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TrueFoundry Vulnerability Disclosure
  slug: truefoundry-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: TrueFoundry Trust Center
  slug: truefoundry-trust-center
  summary_line: HIPAA, GDPR
skill_count: 9
skills:
- name: truefoundry-agents
  slug: truefoundry-agents
- name: truefoundry-gateway
  slug: truefoundry-gateway
- name: truefoundry-integrate-gateway
  slug: truefoundry-integrate-gateway
- name: truefoundry-mcp-servers
  slug: truefoundry-mcp-servers
- name: truefoundry-observability
  slug: truefoundry-observability
- name: truefoundry-onboard
  slug: truefoundry-onboard
- name: truefoundry-platform
  slug: truefoundry-platform
- name: truefoundry-prompts
  slug: truefoundry-prompts
- name: truefoundry-skills-registry
  slug: truefoundry-skills-registry
slug: truefoundry
tags:
- AI Platform
- Enterprise AI
- Kubernetes
- LLM Gateway
- MLOps
- A2A
website: https://www.truefoundry.com/
---
