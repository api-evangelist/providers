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
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Jina AI Agentic Access
  operation_count: 24
  slug: jina-ai-agentic-access
  summary_line: 24 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.jina.ai/v1
  baseurl_source: declared
  description: URL-to-markdown extraction
  name: Jina AI Reader API
  phrasing_intents:
  - id: reader_get_root
    intent: Read a web page or PDF as Markdown
    question: How do I turn a web page into LLM-friendly Markdown?
  - id: reader_post_root
    intent: Read a web page or PDF as Markdown
    question: How do I turn a web page into clean Markdown?
  - id: reader_get_url
    intent: Read a web page as LLM-friendly Markdown
    question: How do I turn a web page into clean Markdown for an LLM?
  - id: reader_post_url
    intent: Read a web page as clean Markdown
    question: How do I turn a news article into clean, LLM-readable Markdown?
  - id: reader_get_ephemeral_encodedFid
    intent: Download an ephemeral resource link
    question: How do I download a file from an ephemeral link?
  - id: reader_post_ephemeral_encodedFid
    intent: Download an ephemeral resource by POST
    question: Can I fetch an ephemeral resource with a POST request?
  phrasing_ops: 6
  slug: jina-ai-reader-api
- baseURL: https://api.jina.ai
  baseurl_source: declared
  description: 'Asynchronous embedding for large workloads: up to 50,000 inputs from a GCS file URL, or 10,000 inline. Submit with `POST /v1/batch/embeddings`, poll `GET /v1/batch/{batch_id}` until the status is `com'
  name: Jina AI Batch Embeddings API
  phrasing_intents:
  - id: create_batch_job_v1_batch_embeddings_post
    intent: Embed a large batch of texts asynchronously
    question: How do I embed a huge list of texts without waiting for each one?
  - id: get_batch_status_v1_batch__batch_id__get
    intent: Check a batch embedding job's status
    question: Has my batch embedding job finished yet?
  - id: cancel_batch_job_v1_batch__batch_id__delete
    intent: Cancel a pending batch embedding job
    question: Can I stop a batch embedding job that's still running?
  - id: list_batch_jobs_v1_batches_get
    intent: List my batch embedding jobs
    question: Which batch embedding jobs have I submitted recently?
  - id: download_batch_output_v1_batch__batch_id__output_get
    intent: Download a batch job's output
    question: Where do I download the embeddings from a completed batch job?
  - id: download_batch_errors_v1_batch__batch_id__errors_get
    intent: Download a batch job's error file
    question: Which lines failed in my batch embedding job?
  phrasing_ops: 6
  slug: jina-ai-batch-embeddings-api
- baseURL: https://api.jina.ai
  baseurl_source: declared
  description: 'Document transcription over the OpenAI chat completions schema. Point any OpenAI-compatible client at the server URL above with `/v1` appended, set `model`, and send a page image; the response is the '
  name: Jina AI Generative Models API
  phrasing_intents:
  - id: chat_completions_v1_chat_completions_post
    intent: Transcribe a document image into text
    question: How do I extract the text from a scanned document image?
  phrasing_ops: 1
  slug: jina-ai-generative-models-api
- baseURL: https://api.jina.ai
  baseurl_source: declared
  conformant_ops: 2
  description: 'Every model this API serves, in OpenRouter-compatible form: identifiers, input and output modalities, context lengths and prices. Read it before hardcoding a model name — the catalogue moves.'
  name: Jina AI Model List API
  phrasing_intents:
  - id: list_models_v1_models_get
    intent: List all models in the catalogue
    question: Which embedding, rerank and transcription models are available?
  - id: get_model_v1_models__model_id__get
    intent: Get a model by id
    question: How do I look up one model by its id?
  phrasing_ops: 2
  slug: jina-ai-model-list-api
- baseURL: https://api.jina.ai
  baseurl_source: declared
  description: Search the web and get the result pages back in an LLM-friendly format.
  name: Jina AI Search API
  phrasing_intents:
  - id: search_get_q
    intent: Search the web and return result pages as text
    question: How do I search the web and get each result page's content as text?
  - id: search_post_q
    intent: Search the web and return result pages as text
    question: How do I search the web and get the result pages as plain text?
  - id: search_get_search
    intent: Read a web page as LLM-friendly Markdown
    question: How do I turn a web page into clean Markdown for an LLM?
  - id: search_post_search
    intent: Search the web
    question: Can I search the web and get the result pages as plain text?
  phrasing_ops: 4
  slug: jina-ai-search-api
- baseURL: https://api.jina.ai
  baseurl_source: declared
  description: '**Embeddings** turn text, images, audio, video and PDFs into dense vectors for semantic search, RAG, clustering and classification. Task-specific variants (`retrieval.query`, `retrieval.passage`, `tex'
  name: Jina AI Search Foundation Models API
  phrasing_intents:
  - id: embeddings_v1_embeddings_post
    intent: Embed text, images, audio, video or PDFs
    question: How do I turn a long document into dense vectors for semantic search?
  - id: rerank_v1_rerank_post
    intent: Rerank documents against a query
    question: How do I reorder a list of documents by relevance to my query?
  phrasing_ops: 2
  slug: jina-ai-search-foundation-models-api
artifact_total: 22
collections:
- collection_type: open
  name: Jina AI Embeddings Batch API
  slug: open-jina-ai-batch-api
- collection_type: open
  name: Jina AI Batch Embeddings API
  slug: open-jina-ai-embeddings-api
- collection_type: open
  name: Jina AI Embeddings API
  slug: open-jina-ai-embeddings
- collection_type: open
  name: Jina AI Embeddings Batch Reader API
  slug: open-jina-ai-reader-api
- collection_type: open
  name: Jina AI Reader API
  slug: open-jina-ai-reader
- collection_type: open
  name: Jina AI Embeddings Batch Reranker API
  slug: open-jina-ai-reranker-api
- collection_type: open
  name: Jina AI Reranker API
  slug: open-jina-ai-reranker
common:
- group: commercial
  href: https://artifacts.apis.io/jina-ai/plans/jina-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jina-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jina-ai/rate-limits/jina-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jina-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jina-ai/finops/jina-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/jina-ai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://jina.ai/news/
- group: other
  href: https://artifacts.apis.io/jina-ai/capabilities/jina-ai-capability-edges.yml
  title: Jina AI Business Capability Map
  type: CapabilityMap
  url: capabilities/jina-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jina-ai/agentic-access/jina-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jina-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jina-ai/security/jina-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jina-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jina-ai/authentication/jina-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jina-ai-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jinaai
- group: company
  title: ''
  type: Website
  url: https://jina.ai
- group: start
  title: ''
  type: Portal
  url: https://jina.ai/api-dashboard/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jina.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.jina.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jina-ai
- group: start
  title: ''
  type: Signup
  url: https://jina.ai/api-dashboard/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/jina-ai/MCP
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.jina.ai/llms.txt
created: '2025-02-06'
description: Jina AI provides Search Foundation APIs for AI-powered applications, offering embeddings, reranking, and web reading capabilities. Their Reader API converts URLs to LLM-friendly input by simply adding r.jina.ai in front.
finops:
- has_sources: true
  method: generated
  name: Jina AI Finops
  primary_unit: ''
  service_category: AI Infrastructure
  slug: jina-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jina-ai.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.jina.ai over HTTP; 22 tools listed.
  name: Jina AI MCP Server
  slug: jina-ai
modified: '2026-10-06'
name: Jina AI
nav: Providers
network: true
overview: 'Jina AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Reader API, Batch Embeddings API, Generative Models API, and 3 more. Tagged areas include Artificial Intelligence, Embeddings, Machine Learning, Reranking, and Search.


  The Jina AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Jina AI''s developer surface includes engineering blog, authentication, developer portal, documentation, getting-started guide, signup flow, and 11 more developer resources.'
plans:
- name: Jina AI Plans Pricing
  plan_count: 5
  slug: jina-ai-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 9
  name: Jina AI Rate Limits
  slug: jina-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Jina AI API Rules
  rule_count: 56
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 11
  slug: jina-ai-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.55
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 66.1
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jina-ai/jina-ai-2026-06-20T183733.png
security:
- kind: authentication
  name: Jina AI Authentication
  slug: jina-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Jina AI Domain Security
  slug: jina-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jina-ai
tags:
- Artificial Intelligence
- Embeddings
- Machine Learning
- Reranking
- Search
website: https://jina.ai
---
