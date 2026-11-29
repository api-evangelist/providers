---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 52
  human_in_the_loop: 1
  name: Mixedbread Agentic Access
  operation_count: 93
  slug: mixedbread-ai-agentic-access
  summary_line: 93 operations · 52 acting · 1 human-in-the-loop
api_count: 12
apis:
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The admin API from Mixedbread — 1 operation(s) for admin.
  name: Mixedbread Admin API
  slug: mixedbread-ai-admin-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The api_keys API from Mixedbread — 4 operation(s) for api_keys.
  name: Mixedbread API Keys API
  slug: mixedbread-ai-api-keys-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The billing API from Mixedbread — 4 operation(s) for billing.
  name: Mixedbread Billing API
  slug: mixedbread-ai-billing-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The completions API from Mixedbread — 1 operation(s) for completions.
  name: Mixedbread Completions API
  slug: mixedbread-ai-completions-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The data_sources API from Mixedbread — 6 operation(s) for data_sources.
  name: Mixedbread Data Sources API
  slug: mixedbread-ai-data-sources-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The deprecated_vector_stores API from Mixedbread — 10 operation(s) for deprecated_vector_stores.
  name: Mixedbread Deprecated Vector Stores API
  slug: mixedbread-ai-deprecated-vector-stores-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The Embeddings API from Mixedbread — 1 operation(s) for embeddings.
  name: Mixedbread Embeddings API
  slug: mixedbread-ai-embeddings-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The extractions API from Mixedbread — 6 operation(s) for extractions.
  name: Mixedbread Extractions API
  slug: mixedbread-ai-extractions-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The files API from Mixedbread — 7 operation(s) for files.
  name: Mixedbread Files API
  slug: mixedbread-ai-files-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Mixedbread Embeddings API API from Mixedbread — 1 operation(s) for mixedbread embeddings api.
  name: Mixedbread Embeddings API
  slug: mixedbread-ai-mixedbread-embeddings-api-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The parsing API from Mixedbread — 2 operation(s) for parsing.
  name: Mixedbread Parsing API
  slug: mixedbread-ai-parsing-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The Reranking API from Mixedbread — 1 operation(s) for reranking.
  name: Mixedbread Reranking API
  slug: mixedbread-ai-reranking-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  conformant_ops: 0
  description: The schemas API from Mixedbread — 1 operation(s) for schemas.
  name: Mixedbread Schemas API
  slug: mixedbread-ai-schemas-api
- baseURL: https://api.mixedbread.com
  baseurl_source: declared
  description: The stores API from Mixedbread — 17 operation(s) for stores.
  name: Mixedbread Stores API
  slug: mixedbread-ai-stores-api
artifact_total: 71
collections:
- collection_type: postman
  name: Mixedbread admin API
  slug: postman-mixedbread-ai-admin-api
- collection_type: postman
  name: Mixedbread admin api_keys API
  slug: postman-mixedbread-ai-api-keys-api
- collection_type: postman
  name: Mixedbread admin billing API
  slug: postman-mixedbread-ai-billing-api
- collection_type: postman
  name: Mixedbread admin completions API
  slug: postman-mixedbread-ai-completions-api
- collection_type: postman
  name: Mixedbread admin data_sources API
  slug: postman-mixedbread-ai-data-sources-api
- collection_type: postman
  name: Mixedbread admin deprecated_vector_stores API
  slug: postman-mixedbread-ai-deprecated-vector-stores-api
- collection_type: postman
  name: Mixedbread admin Embeddings API
  slug: postman-mixedbread-ai-embeddings-api
- collection_type: postman
  name: Mixedbread admin extractions API
  slug: postman-mixedbread-ai-extractions-api
- collection_type: postman
  name: Mixedbread admin files API
  slug: postman-mixedbread-ai-files-api
- collection_type: postman
  name: Mixedbread admin Mixedbread Embeddings API API
  slug: postman-mixedbread-ai-mixedbread-embeddings-api-api
- collection_type: postman
  name: Mixedbread admin parsing API
  slug: postman-mixedbread-ai-parsing-api
- collection_type: postman
  name: Mixedbread admin Reranking API
  slug: postman-mixedbread-ai-reranking-api
- collection_type: postman
  name: Mixedbread admin schemas API
  slug: postman-mixedbread-ai-schemas-api
- collection_type: postman
  name: Mixedbread admin stores API
  slug: postman-mixedbread-ai-stores-api
- collection_type: open
  name: Mixedbread Admin API
  slug: open-mixedbread-admin-api
- collection_type: open
  name: Mixedbread admin API
  slug: open-mixedbread-ai-admin-api
- collection_type: open
  name: Mixedbread admin api_keys API
  slug: open-mixedbread-ai-api-keys-api
- collection_type: open
  name: Mixedbread admin billing API
  slug: open-mixedbread-ai-billing-api
- collection_type: open
  name: Mixedbread admin completions API
  slug: open-mixedbread-ai-completions-api
- collection_type: open
  name: Mixedbread admin data_sources API
  slug: open-mixedbread-ai-data-sources-api
- collection_type: open
  name: Mixedbread admin deprecated_vector_stores API
  slug: open-mixedbread-ai-deprecated-vector-stores-api
- collection_type: open
  name: Mixedbread admin Embeddings API
  slug: open-mixedbread-ai-embeddings-api
- collection_type: open
  name: Mixedbread admin extractions API
  slug: open-mixedbread-ai-extractions-api
- collection_type: open
  name: Mixedbread admin files API
  slug: open-mixedbread-ai-files-api
- collection_type: open
  name: Mixedbread admin Mixedbread Embeddings API API
  slug: open-mixedbread-ai-mixedbread-embeddings-api-api
- collection_type: open
  name: Mixedbread admin parsing API
  slug: open-mixedbread-ai-parsing-api
- collection_type: open
  name: Mixedbread admin Reranking API
  slug: open-mixedbread-ai-reranking-api
- collection_type: open
  name: Mixedbread admin schemas API
  slug: open-mixedbread-ai-schemas-api
- collection_type: open
  name: Mixedbread admin stores API
  slug: open-mixedbread-ai-stores-api
- collection_type: open
  name: Mixedbread API Keys API
  slug: open-mixedbread-api-keys-api
- collection_type: open
  name: Mixedbread Billing API
  slug: open-mixedbread-billing-api
- collection_type: open
  name: Mixedbread Chat Completions API
  slug: open-mixedbread-completions-api
- collection_type: open
  name: Mixedbread Data Sources API
  slug: open-mixedbread-data-sources-api
- collection_type: open
  name: Mixedbread Embeddings API
  slug: open-mixedbread-embeddings-api
- collection_type: open
  name: Mixedbread Extractions API
  slug: open-mixedbread-extractions-api
- collection_type: open
  name: Mixedbread Files API
  slug: open-mixedbread-files-api
- collection_type: open
  name: Mixedbread Parsing API
  slug: open-mixedbread-parsing-api
- collection_type: open
  name: Mixedbread Reranking API
  slug: open-mixedbread-reranking-api
- collection_type: open
  name: Mixedbread Schemas API
  slug: open-mixedbread-schemas-api
- collection_type: open
  name: Mixedbread Stores API
  slug: open-mixedbread-stores-api
common:
- group: other
  href: https://artifacts.apis.io/mixedbread-ai/capabilities/mixedbread-ai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/mixedbread-ai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.mixedbread.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/mixedbread/overview
- group: agent
  href: https://artifacts.apis.io/mixedbread-ai/agentic-access/mixedbread-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mixedbread-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mixedbread-ai/security/mixedbread-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mixedbread-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mixedbread-ai/authentication/mixedbread-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mixedbread-ai-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.mixedbread.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mixedbread.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.mixedbread.com/api-reference
- group: start
  title: ''
  type: Signup
  url: https://platform.mixedbread.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mixedbread.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.mixedbread.com/blog
- group: build
  title: ''
  type: GitHub
  url: https://github.com/mixedbread-ai
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/mixedbread-ai
- group: build
  title: ''
  type: SDKs
  url: https://github.com/mixedbread-ai/mixedbread-python
- group: build
  title: ''
  type: SDKs
  url: https://github.com/mixedbread-ai/mixedbread-ts
- group: build
  title: ''
  type: SDKs
  url: https://github.com/mixedbread-ai/python-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/mixedbread-ai/typescript-sdk
- group: build
  title: ''
  type: CLI
  url: https://www.mixedbread.com/docs/cli
- group: build
  title: ''
  type: Tools
  url: https://github.com/mixedbread-ai/skills
- group: build
  title: ''
  type: Tools
  url: https://github.com/mixedbread-ai/mxbai-rerank
- group: build
  title: ''
  type: Tools
  url: https://github.com/mixedbread-ai/baguetter
- group: build
  title: ''
  type: Tools
  url: https://github.com/mixedbread-ai/batched
- group: build
  title: ''
  type: Tools
  url: https://github.com/mixedbread-ai/maxsim-cpu
- group: build
  title: ''
  type: Tools
  url: https://github.com/mixedbread-ai/mgrep
- group: auth
  title: ''
  type: Authentication
  url: https://www.mixedbread.com/api-reference
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mixedbread-ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/mixedbreadai
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/mixedbread
- group: commercial
  href: https://artifacts.apis.io/mixedbread-ai/plans/mixedbread-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mixedbread-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mixedbread-ai/rate-limits/mixedbread-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mixedbread-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mixedbread-ai/finops/mixedbread-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/mixedbread-ai-finops.yml
created: '2026-05-25'
description: Mixedbread is a Berlin-based AI search and retrieval platform. It provides embeddings (mxbai-embed, Wholembed v3), rerankers (mxbai-rerank v1/v2/v3-listwise), multimodal stores, document parsing, structured extraction, and connector-based ingestion. Models are published as open weights on Hugging Face and consumed via a hosted REST API at api.mixedbread.com. The platform powers RAG and agent retrieval over text, PDFs, images, audio, and video across 100+ languages.
examples:
- key_count: 2
  name: Mixedbread Embeddings Example
  slug: mixedbread-embeddings-example
- key_count: 2
  name: Mixedbread Reranking Example
  slug: mixedbread-reranking-example
- key_count: 2
  name: Mixedbread Stores Search Example
  slug: mixedbread-stores-search-example
finops:
- has_sources: true
  method: derived
  name: Mixedbread Finops
  primary_unit: 1k queries
  service_category: ''
  slug: mixedbread-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mixedbread-ai.png
json_schemas:
- name: Mixedbread Embedding
  property_count: 0
  slug: mixedbread-embedding
- name: Mixedbread Rerank
  property_count: 0
  slug: mixedbread-rerank
- name: Mixedbread Store
  property_count: 0
  slug: mixedbread-store
jsonld:
- class_count: 0
  name: Mixedbread Ai Context
  property_count: 9
  slug: mixedbread-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.mcp.mixedbread.com over HTTP.
  name: Mixedbread MCP Server
  slug: mixedbread-ai
modified: '2026-09-16'
name: Mixedbread
nav: Providers
network: true
overview: 'Mixedbread publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Admin API, API Keys API, Billing API, and 11 more. Tagged areas include Artificial Intelligence, Embeddings, Reranking, Search, and Retrieval.


  The Mixedbread catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Mixedbread''s developer surface includes authentication, developer portal, documentation, signup flow, pricing, engineering blog, GitHub presence, and 25 more developer resources.'
plans:
- name: Mixedbread Plans Pricing
  plan_count: 12
  slug: mixedbread-ai-plans-pricing
- name: Mixedbread Price Estimates
  plan_count: 0
  slug: mixedbread-ai-price-estimates
random_paper: 18
rate_limits:
- limit_count: 4
  name: Mixedbread Rate Limits
  slug: mixedbread-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Mixedbread — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: mixedbread-ai-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Mixedbread API Rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 3
  slug: mixedbread-ai-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 50.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.42
  coverage:
    artifact_dirs: 28
    catalog_earned: 73.5
    catalog_earned_first_party: 12.0
    catalog_gap: 41.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 13.6
    contract_quality: 67.6
    developer_ergonomics: 63.1
    discoverability: 75.0
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/mixedbread-ai/mixedbread-ai-2026-08-17T124213.png
security:
- kind: authentication
  name: Mixedbread Authentication
  slug: mixedbread-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mixedbread Domain Security
  slug: mixedbread-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mixedbread-ai
tags:
- Artificial Intelligence
- Embeddings
- Reranking
- Search
- Retrieval
- RAG
- Vector Search
- Multi-Modal
- Parsing
- Open Weights
website: https://www.mixedbread.com/
---
