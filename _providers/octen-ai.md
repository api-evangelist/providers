---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Octen Agentic Access
  operation_count: 18
  slug: octen-ai-agentic-access
  summary_line: 18 operations · 15 acting
api_count: 1
apis:
- description: Hosted Model Context Protocol server exposing Octen broad_search, search, image_search, video_search and extract tools at https://mcp.octen.ai/mcp (x-api-key or OAuth), also runnable locally via npx o
  name: Octen MCP Server
  slug: octen-mcp-server
- baseURL: https://api.octen.ai
  baseurl_source: declared
  description: The Answer API from Octen — 1 operation(s) for answer.
  name: Octen Answer API
  phrasing_intents:
  - id: answer
    intent: Answer a complex question with search and synthesis
    question: How do I get an answer to a long, multi-part question by decomposing it and searching?
  phrasing_ops: 1
  slug: octen-ai-answer-api
- baseURL: https://api.octen.ai
  baseurl_source: declared
  description: The Broad Search API from Octen — 1 operation(s) for broad search.
  name: Octen Broad Search API
  phrasing_intents:
  - id: broad-search
    intent: Decompose and search a query from many angles
    question: How do I break a complex question into several search angles?
  phrasing_ops: 1
  slug: octen-ai-broad-search-api
- baseURL: https://api.octen.ai
  baseurl_source: declared
  description: The Business Search API from Octen — 1 operation(s) for business search.
  name: Octen Business Search API
  phrasing_intents:
  - id: business-search
    intent: Search the web for business content
    question: How do I find companies and people mentioned in news articles?
  phrasing_ops: 1
  slug: octen-ai-business-search-api
- baseURL: https://api.octen.ai
  baseurl_source: declared
  description: The Embedding API from Octen — 1 operation(s) for embedding.
  name: Octen Embedding API
  phrasing_intents:
  - id: embedding
    intent: Convert text to vector embeddings
    question: How do I turn a search query into a vector for retrieval?
  phrasing_ops: 1
  slug: octen-ai-embedding-api
- baseURL: https://api.octen.ai
  baseurl_source: declared
  description: The Extract API from Octen — 1 operation(s) for extract.
  name: Octen Extract API
  phrasing_intents:
  - id: extract
    intent: Extract clean content from URLs
    question: How do I pull clean markdown text out of a web page?
  phrasing_ops: 1
  slug: octen-ai-extract-api
- baseURL: https://api.octen.ai
  baseurl_source: declared
  description: The Grounded Generation API from Octen — 2 operation(s) for grounded generation.
  name: Octen Grounded Generation API
  phrasing_intents:
  - id: post-grounded-generation
    intent: Generate an image or video from a prompt
    question: Can I generate a video from a text prompt that is grounded in search results?
  - id: get-grounded-generation
    intent: Get a grounded generation result
    question: Has my grounded generation finished, and what did it produce?
  phrasing_ops: 2
  slug: octen-ai-grounded-generation-api
- baseURL: https://api.octen.ai
  baseurl_source: declared
  description: The Image Search API from Octen — 1 operation(s) for image search.
  name: Octen Image Search API
  phrasing_intents:
  - id: image-search
    intent: Search the web for images
    question: How do I find images on the web with Octen?
  phrasing_ops: 1
  slug: octen-ai-image-search-api
- baseURL: https://api.octen.ai
  baseurl_source: declared
  description: The Images API from Octen — 1 operation(s) for images.
  name: Octen Images API
  phrasing_intents:
  - id: images-generations
    intent: Generate an image from a text prompt
    question: How do I generate an image from a text prompt?
  phrasing_ops: 1
  slug: octen-ai-images-api
- baseURL: https://api.octen.ai
  baseurl_source: declared
  description: The Messages API from Octen — 1 operation(s) for messages.
  name: Octen Messages API
  phrasing_intents:
  - id: messages
    intent: Send a message to the model
    question: How do I send a message to Claude and get a streamed response?
  phrasing_ops: 1
  slug: octen-ai-messages-api
- baseURL: https://api.octen.ai
  baseurl_source: declared
  description: The News Search API from Octen — 1 operation(s) for news search.
  name: Octen News Search API
  phrasing_intents:
  - id: news-search
    intent: Search live news articles
    question: How do I find the latest news articles about a topic?
  phrasing_ops: 1
  slug: octen-ai-news-search-api
- baseURL: https://api.octen.ai
  baseurl_source: declared
  description: The Research API from Octen — 1 operation(s) for research.
  name: Octen Research API
  phrasing_intents:
  - id: deep-research
    intent: Generate a deep research report
    question: Can I get a research report with images and videos?
  phrasing_ops: 1
  slug: octen-ai-research-api
- baseURL: https://api.octen.ai
  baseurl_source: declared
  description: The Search API from Octen — 1 operation(s) for search.
  name: Octen Search API
  phrasing_intents:
  - id: search
    intent: Search the live web and return highlights
    question: How do I search the web and get model-ready highlights?
  phrasing_ops: 1
  slug: octen-ai-search-api
- baseURL: https://api.octen.ai
  baseurl_source: declared
  description: The Video Search API from Octen — 1 operation(s) for video search.
  name: Octen Video Search API
  phrasing_intents:
  - id: video-search
    intent: Search the web for videos
    question: How do I find videos on a topic from a text query?
  phrasing_ops: 1
  slug: octen-ai-video-search-api
- baseURL: https://api.octen.ai
  baseurl_source: declared
  description: The Videos API from Octen — 2 operation(s) for videos.
  name: Octen Videos API
  phrasing_intents:
  - id: post-video
    intent: Generate a video from a prompt
    question: How do I generate a video from a text prompt?
  - id: get-video
    intent: Download a generated video
    question: How do I download a video I generated?
  phrasing_ops: 2
  slug: octen-ai-videos-api
- baseURL: https://api.octen.ai
  baseurl_source: declared
  description: The Vl Embedding API from Octen — 1 operation(s) for vl embedding.
  name: Octen Vl Embedding API
  phrasing_intents:
  - id: vl-embedding
    intent: Embed multimodal input into vectors
    question: How do I turn text, images and video into vectors in one call?
  phrasing_ops: 1
  slug: octen-ai-vl-embedding-api
- baseURL: https://mcp.octen.ai
  baseurl_source: declared
  description: The Chat Completions API from Octen — 1 operation(s) for chat completions.
  name: Octen Chat Completions API
  phrasing_intents:
  - id: chat-completions
    intent: Get a chat completion with tools
    question: How do I get a chat reply that searches the web for me?
  phrasing_ops: 1
  slug: octen-ai-chat-completions-api
artifact_total: 63
common:
- group: other
  href: https://artifacts.apis.io/octen-ai/capabilities/octen-ai-capability-edges.yml
  title: Octen Business Capability Map
  type: CapabilityMap
  url: capabilities/octen-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/octen-ai/overlays/octen-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/octen-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/octen-ai/agentic-access/octen-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/octen-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/octen-ai/rate-limits/octen-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/octen-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/octen-ai/plans/octen-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/octen-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/octen-ai/rules/octen-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/octen-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/octen-ai/json-ld/octen-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/octen-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/octen-ai/vocabulary/octen-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/octen-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/octen-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/octen-ai/data-model/octen-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/octen-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/octen-ai/cli/octen-ai-cli.yml
  title: ''
  type: CLI
  url: cli/octen-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/octen-ai/changelog/octen-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/octen-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/octen-ai/conventions/octen-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/octen-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.octen.ai/resources/security-&-compliance
- group: auth
  href: https://artifacts.apis.io/octen-ai/security/octen-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/octen-ai-trust-center.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.octen.ai
- group: design
  href: https://artifacts.apis.io/octen-ai/lifecycle/octen-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/octen-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/octen-ai/errors/octen-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/octen-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/octen-ai/conformance/octen-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/octen-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/octen-ai/llms/octen-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/octen-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/octen-ai/a2a/octen-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/octen-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/octen-ai/mcp/octen-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/octen-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/octen-ai/mcp/octen-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/octen-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/octen-ai/well-known/octen-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/octen-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/octen-ai/hosts/octen-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/octen-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/octen-ai/vendors/octen-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/octen-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/octen-ai/packages/octen-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/octen-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/octen-ai/packages/octen-ai-packages.yml
  title: ''
  type: Packages
  url: packages/octen-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/octen-ai/authentication/octen-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/octen-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://octen.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.octen.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.octen.ai/api-reference/broad-search
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.octen.ai/overview/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://octen.ai/platform/api-keys
- group: start
  title: ''
  type: SignUp
  url: https://auth.octen.ai
- group: company
  title: ''
  type: Blog
  url: https://octen.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Octen-Team
- group: commercial
  title: ''
  type: Pricing
  url: https://octen.ai/pricing
- group: operate
  title: Changelog (docs)
  type: ChangeLog
  url: https://docs.octen.ai/resources/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://octen.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://octen.ai/terms-of-service
- group: operate
  title: ''
  type: SLA
  url: https://docs.octen.ai/resources/sla
- group: operate
  title: ''
  type: Support
  url: mailto:support@octen.ai
- group: auth
  href: https://artifacts.apis.io/octen-ai/security/octen-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octen-ai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/octen-ai/compliance/octen-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/octen-ai-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/octen-team/octen-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/octen-team/octen-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/octen-team/octen-antigravity-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/octen-team/octen-grok-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/octen-team/octen-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/octen-team/octen-search
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.octen.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.octen.ai/.well-known/skills/index.json
created: '2026-10-07'
description: Octen (Octen.AI) is an AI-native web search and retrieval platform built for LLM applications and agents. Its REST API at api.octen.ai exposes Broad Search (multi-angle query decomposition), Web Search, News Search, Business Search, Image Search, Video Search, URL Extract, text and vision-language Embeddings, Answer, Deep Research, Grounded Generation, and an OpenAI/Anthropic-compatible Model Gateway, alongside a hosted MCP server (mcp.octen.ai), a CLI, a Python SDK, and published agent skills.
finops:
- has_sources: true
  method: derived
  name: Octen Finops
  primary_unit: subscription
  service_category: ''
  slug: octen-ai-finops
  template: false
image: https://octen.ai/_next/static/media/octen-cover.dc74905e.png
json_schemas:
- name: AnswerChunk
  property_count: 9
  slug: octen-ai-answer-chunk
- name: AnswerRequest
  property_count: 6
  slug: octen-ai-answer-request
- name: AnswerResponse
  property_count: 9
  slug: octen-ai-answer-response
- name: BroadSearchRequest
  property_count: 3
  slug: octen-ai-broad-search-request
- name: BroadSearchResponse
  property_count: 4
  slug: octen-ai-broad-search-response
- name: BusinessSearchRequest
  property_count: 12
  slug: octen-ai-business-search-request
- name: ChatCompletionRequest
  property_count: 31
  slug: octen-ai-chat-completion-request
- name: DeepResearchChunk
  property_count: 18
  slug: octen-ai-deep-research-chunk
- name: EmbeddingRequest
  property_count: 4
  slug: octen-ai-embedding-request
- name: EmbeddingResponse
  property_count: 5
  slug: octen-ai-embedding-response
- name: ExtractRequest
  property_count: 10
  slug: octen-ai-extract-request
- name: GroundedGenerationRequest
  property_count: 5
  slug: octen-ai-grounded-generation-request
- name: GroundedGenerationResponse
  property_count: 5
  slug: octen-ai-grounded-generation-response
- name: GroundedGenerationTask
  property_count: 11
  slug: octen-ai-grounded-generation-task
- name: ImageGenerationFormRequest
  property_count: 19
  slug: octen-ai-image-generation-form-request
- name: ImageGenerationRequest
  property_count: 18
  slug: octen-ai-image-generation-request
- name: ImageGenerationResponse
  property_count: 10
  slug: octen-ai-image-generation-response
- name: ImageGenerationStreamEvent
  property_count: 10
  slug: octen-ai-image-generation-stream-event
- name: ImageSearchRequest
  property_count: 7
  slug: octen-ai-image-search-request
- name: ImageSearchResponse
  property_count: 5
  slug: octen-ai-image-search-response
- name: MessagesRequest
  property_count: 15
  slug: octen-ai-messages-request
- name: NewsSearchRequest
  property_count: 12
  slug: octen-ai-news-search-request
- name: SearchRequest
  property_count: 16
  slug: octen-ai-search-request
- name: SearchResponse
  property_count: 5
  slug: octen-ai-search-response
- name: VideoGenerationRequest
  property_count: 10
  slug: octen-ai-video-generation-request
- name: VideoGenerationResponse
  property_count: 4
  slug: octen-ai-video-generation-response
- name: VideoSearchRequest
  property_count: 6
  slug: octen-ai-video-search-request
- name: VideoSearchResponse
  property_count: 5
  slug: octen-ai-video-search-response
- name: VideoTask
  property_count: 11
  slug: octen-ai-video-task
- name: VLEmbeddingRequest
  property_count: 6
  slug: octen-ai-vlembedding-request
- name: VLEmbeddingResponse
  property_count: 5
  slug: octen-ai-vlembedding-response
jsonld:
- class_count: 120
  name: Octen Ai Context
  property_count: 259
  slug: octen-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.octen.ai over streamable HTTP requiring an API key; 6 tools listed.
  name: Octen MCP
  slug: octen-mcp
modified: '2026-10-07'
name: Octen
nav: Providers
network: true
overview: 'Octen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Answer API, Broad Search API, Business Search API, and 14 more. Tagged areas include Search, Web Search, Artificial Intelligence, LLM, and Embeddings.


  The Octen catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Octen''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, signup flow, and 46 more developer resources.'
plans:
- name: Octen Plans Pricing
  plan_count: 5
  slug: octen-ai-plans-pricing
- name: Octen Price Estimates
  plan_count: 0
  slug: octen-ai-price-estimates
random_paper: 24
rate_limits:
- limit_count: 17
  name: Octen Rate Limits
  slug: octen-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Octen API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: octen-ai-rules
score:
  band: exemplar
  composite: 72.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.09
  coverage:
    artifact_dirs: 40
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 35.6
    contract_quality: 81.4
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 59.5
  previous_composite: 72.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/octen-ai/octen-ai-2026-10-11T111925.png
security:
- kind: authentication
  name: Octen Authentication
  slug: octen-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Octen Domain Security
  slug: octen-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Octen Trust Center
  slug: octen-ai-trust-center
  summary_line: SOC 2 Type II (Certified), HIPAA (In progress)
skill_count: 4
skills:
- name: octen-ai-broad-search-research
  slug: octen-ai-broad-search-research
  url: https://artifacts.apis.io/octen-ai/skills/octen-ai-broad-search-research.md
- name: octen-ai-deep-research-report
  slug: octen-ai-deep-research-report
  url: https://artifacts.apis.io/octen-ai/skills/octen-ai-deep-research-report.md
- name: octen-ai-grounded-chat
  slug: octen-ai-grounded-chat
  url: https://artifacts.apis.io/octen-ai/skills/octen-ai-grounded-chat.md
- name: octen-ai-web-search-with-content
  slug: octen-ai-web-search-with-content
  url: https://artifacts.apis.io/octen-ai/skills/octen-ai-web-search-with-content.md
slug: octen-ai
tags:
- Search
- Web Search
- Artificial Intelligence
- LLM
- Embeddings
- Content Extraction
- Model Gateway
- MCP
- Agents
- Deep Research
- Company
website: https://octen.ai
---
