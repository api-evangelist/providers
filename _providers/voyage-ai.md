---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Reranking endpoint that scores a list of candidate documents against a query and returns relevance scores. Powered by the voyage-rerank-2 model family, used downstream of vector search to improve retr
  name: Voyage AI Rerank API
  slug: rerank
- description: Multimodal embeddings endpoint backed by voyage-multimodal-3 that accepts interleaved text and images in a single request and returns embeddings in a shared vector space, enabling cross-modal retrieva
  name: Voyage AI Multimodal Embeddings API
  slug: multimodal-embeddings
- description: Endpoint that embeds chunks while conditioning on surrounding document context, improving recall for long-document RAG workflows where chunk embeddings would otherwise lose document-level signal.
  name: Voyage AI Contextualized Embeddings API
  slug: contextualized-embeddings
- description: Official Python client (voyageai) wrapping the embeddings, multimodal, contextualized, and reranking endpoints with batching, retries, and async support.
  name: Voyage AI Python SDK
  slug: python-sdk
- description: Official TypeScript / JavaScript client for the Voyage AI REST API.
  name: Voyage AI TypeScript SDK
  slug: typescript-sdk
- baseURL: https://api.voyageai.com/v1
  baseurl_source: declared
  description: Embed chunks conditioned on surrounding document context.
  name: Voyage AI Contextualized API
  phrasing_intents:
  - id: createContextualizedEmbeddings
    intent: Embed chunks with contextualized embeddings
    question: How do I get contextualized embeddings for a list of chunks?
  phrasing_ops: 1
  slug: voyage-ai-contextualized-api
- baseURL: https://api.voyageai.com/v1
  baseurl_source: declared
  description: Dense text embeddings.
  name: Voyage AI Embeddings API
  phrasing_intents:
  - id: createEmbeddings
    intent: Create text embeddings
    question: How do I turn a search query into vector embeddings?
  phrasing_ops: 1
  slug: voyage-ai-embeddings-api
- baseURL: https://api.voyageai.com/v1
  baseurl_source: declared
  description: Embed interleaved text and images in a shared vector space.
  name: Voyage AI Multimodal API
  phrasing_intents:
  - id: createMultimodalEmbeddings
    intent: Embed text and images together
    question: How do I get vector embeddings for text and images in one call?
  phrasing_ops: 1
  slug: voyage-ai-multimodal-api
- baseURL: https://api.voyageai.com/v1
  baseurl_source: declared
  description: Cross-encoder reranking of candidate documents.
  name: Voyage AI Rerank API
  phrasing_intents:
  - id: rerank
    intent: Rerank documents for a query
    question: How do I reorder a list of search results by relevance to a query?
  phrasing_ops: 1
  slug: voyage-ai-rerank-api
artifact_total: 18
collections:
- collection_type: open
  name: Voyage AI Contextualized API
  slug: open-voyage-ai-contextualized-api
- collection_type: open
  name: Voyage AI Embeddings API
  slug: open-voyage-ai-embeddings-api
- collection_type: open
  name: Voyage AI Multimodal API
  slug: open-voyage-ai-multimodal-api
- collection_type: open
  name: Voyage AI Rerank API
  slug: open-voyage-ai-rerank-api
common:
- group: other
  href: https://artifacts.apis.io/voyage-ai/capabilities/voyage-ai-capability-edges.yml
  title: Voyage AI Business Capability Map
  type: CapabilityMap
  url: capabilities/voyage-ai-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/voyage-ai/voyageai-python/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/voyage-ai/voyageai-python/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/voyage-ai/voyageai-python/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/voyage-ai/security/voyage-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voyage-ai-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/voyage-ai
- group: company
  title: ''
  type: Website
  url: https://www.voyageai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.voyageai.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/voyage-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.voyageai.com/docs/pricing
- group: other
  title: ''
  type: Parent
  url: https://www.mongodb.com/
- group: commercial
  href: https://artifacts.apis.io/voyage-ai/plans/voyage-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voyage-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/voyage-ai/rate-limits/voyage-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/voyage-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/voyage-ai/finops/voyage-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/voyage-ai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.voyageai.com/feed
created: '2026-05-23'
description: Voyage AI builds state-of-the-art embedding and reranker models for retrieval-augmented generation (RAG) and semantic search. The platform exposes an OpenAI-style REST API at api.voyageai.com/v1 for text embeddings, multimodal embeddings, contextualized embeddings, and reranking, with Python and TypeScript SDKs. Model families include voyage-3.x and voyage-4.x text embeddings, voyage-code-3, domain-specialised models (voyage-finance-2, voyage-law-2), voyage-multimodal-3, and the voyage-rerank-2 reranker family. Voyage AI was acquired by MongoDB in February 2024 and is integrated into MongoDB Atlas Vector Search; models are also distributed via AWS Marketplace, Azure Marketplace, and Snowflake.
finops:
- has_sources: false
  method: generated
  name: Voyage AI Finops
  primary_unit: ''
  service_category: API
  slug: voyage-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/voyage-ai.png
layout: provider
modified: '2026-05-23'
name: Voyage AI
nav: Providers
network: true
overview: 'Voyage AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Contextualized API, Embeddings API, Multimodal API, and 6 more. Tagged areas include Embeddings, Rerankers, RAG, Semantic Search, and AI Models.


  The Voyage AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Voyage AI''s developer surface includes documentation, GitHub presence, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Voyage AI Plans Pricing
  plan_count: 1
  slug: voyage-ai-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Voyage AI Rate Limits
  slug: voyage-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Voyage AI API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: voyage-ai-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    - against: base
      contribution: -0.5
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.3
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 25.0
  previous_composite: 26.3
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/voyage-ai/voyage-ai-2026-06-20T201141.png
security:
- kind: domain-security
  name: Voyage AI Domain Security
  slug: voyage-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: voyage-ai
tags:
- Embeddings
- Rerankers
- RAG
- Semantic Search
- AI Models
- Vector Search
- Multi-Modal
website: https://www.voyageai.com/
---
