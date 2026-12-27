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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.zeroentropy.dev/v1
  baseurl_source: declared
  description: The Admin API from ZeroEntropy — 7 operation(s) for admin.
  name: ZeroEntropy Admin API
  phrasing_intents:
  - id: create_organization_admin_create_organization_post
    intent: Create an organization
    question: How do I create a new organization in ZeroEntropy?
  - id: add_api_key_admin_add_api_key_post
    intent: Create an API key for an organization
    question: How do I generate a new API key for my organization?
  - id: list_api_keys_admin_list_api_keys_post
    intent: List an organization's API keys
    question: Which API keys exist for my organization?
  - id: delete_api_key_admin_delete_api_key_post
    intent: Delete an organization API key
    question: How do I revoke an API key from an organization?
  - id: get_organization_admin_get_organization_post
    intent: Get an organization's details
    question: What rate limits and ZDR state does my organization have?
  - id: update_organization_admin_update_organization_post
    intent: Update an organization's subscription and limits
    question: How do I change my organization's subscription tier?
  - id: update_api_key_admin_update_api_key_post
    intent: Rename or change an API key's permission
    question: How do I rename an existing API key?
  phrasing_ops: 7
  slug: zeroentropy-admin-api
- baseURL: https://api.zeroentropy.dev/v1
  baseurl_source: declared
  description: The Collections API from ZeroEntropy — 3 operation(s) for collections.
  name: ZeroEntropy Collections API
  phrasing_intents:
  - id: add_collection_collections_add_collection_post
    intent: Create a vector collection
    question: How do I create a new collection to store my vectors?
  - id: get_collection_list_collections_get_collection_list_post
    intent: List my collections
    question: Which collections do I have?
  - id: delete_collection_collections_delete_collection_post
    intent: Delete a collection
    question: How do I delete a collection I no longer need?
  phrasing_ops: 3
  slug: zeroentropy-collections-api
- baseURL: https://api.zeroentropy.dev/v1
  baseurl_source: declared
  description: The Documents API from ZeroEntropy — 8 operation(s) for documents.
  name: ZeroEntropy Documents API
  phrasing_intents:
  - id: add_document_documents_add_document_post
    intent: Add a document to a collection
    question: How do I add a PDF or text file to a collection?
  - id: update_document_documents_update_document_post
    intent: Update a document's metadata or index status
    question: How do I change the metadata on a document that is already indexed?
  - id: get_document_info_documents_get_document_info_post
    intent: Get a document's metadata
    question: What metadata is stored on a document in a collection?
  - id: get_document_info_list_documents_get_document_info_list_post
    intent: List documents in a collection
    question: Which documents are in a collection?
  - id: delete_document_documents_delete_document_post
    intent: Delete a document from a collection
    question: How do I remove a document from a collection?
  - id: get_page_info_documents_get_page_info_post
    intent: Get a page's metadata
    question: What metadata is stored on a page of a document?
  - id: get_document_documents_get_document_get
    intent: Download a document's content
    question: How do I download the full text or binary content of a document?
  - id: get_page_image_documents_get_page_image_get
    intent: Get a page as a JPEG image
    question: How do I get a thumbnail image of a page?
  phrasing_ops: 8
  slug: zeroentropy-documents-api
- baseURL: https://api.zeroentropy.dev/v1
  baseurl_source: declared
  description: The Models API from ZeroEntropy — 2 operation(s) for models.
  name: ZeroEntropy Models API
  phrasing_intents:
  - id: rerank_models_rerank_post
    intent: Rerank a list of documents for a query
    question: How do I rank a batch of documents by relevance to a query?
  - id: embed_models_embed_post
    intent: Embed text into vectors
    question: How do I turn a query or document into embedding vectors?
  phrasing_ops: 2
  slug: zeroentropy-models-api
- baseURL: https://api.zeroentropy.dev/v1
  baseurl_source: declared
  description: The Queries API from ZeroEntropy — 3 operation(s) for queries.
  name: ZeroEntropy Queries API
  phrasing_intents:
  - id: top_documents_queries_top_documents_post
    intent: Get the top documents matching a query
    question: How do I get the top K documents from a collection that match my search?
  - id: top_pages_queries_top_pages_post
    intent: Get the top pages matching a query
    question: Can I get the full page content back along with the top pages?
  - id: top_snippets_queries_top_snippets_post
    intent: Get the top snippets matching a query
    question: Can I get short, precise snippets instead of coarse ones?
  phrasing_ops: 3
  slug: zeroentropy-queries-api
- baseURL: https://api.zeroentropy.dev/v1
  baseurl_source: declared
  description: The Status API from ZeroEntropy — 1 operation(s) for status.
  name: ZeroEntropy Status API
  phrasing_intents:
  - id: get_status_status_get_status_post
    intent: Get indexing status across collections
    question: How far along is ZeroEntropy indexing my documents?
  phrasing_ops: 1
  slug: zeroentropy-status-api
- baseURL: https://api.zeroentropy.dev/v1
  baseurl_source: declared
  description: The Usage API from ZeroEntropy — 6 operation(s) for usage.
  name: ZeroEntropy Usage API
  phrasing_intents:
  - id: get_document_usage_usage_documents_post
    intent: Get document usage events
    question: How many documents were added, deleted or parsed in a time window?
  - id: get_query_usage_usage_queries_post
    intent: Get query usage events
    question: How many fine, coarse, page and document queries did I run?
  - id: get_models_reranker_usage_usage_models_reranker_post
    intent: Get reranker model usage
    question: How much reranking is my account doing, broken down by model?
  - id: get_models_embed_usage_usage_models_embed_post
    intent: Get embedding model usage
    question: How much embedding is my account doing, broken down by model?
  - id: get_models_usage_counters_usage_models_counters_post
    intent: Get all-time and billing-cycle model counters
    question: What are my all-time and current billing cycle model usage counters?
  - id: get_usage_counters_usage_counters_post
    intent: Get all-time and billing-cycle usage counters
    question: What are my all-time and current billing cycle usage counters?
  phrasing_ops: 6
  slug: zeroentropy-usage-api
artifact_total: 22
collections:
- collection_type: open
  name: ZeroEntropy Admin API
  slug: open-zeroentropy-admin-api
- collection_type: open
  name: ZeroEntropy Admin Collections API
  slug: open-zeroentropy-collections-api
- collection_type: open
  name: ZeroEntropy Admin Documents API
  slug: open-zeroentropy-documents-api
- collection_type: open
  name: ZeroEntropy Admin Models API
  slug: open-zeroentropy-models-api
- collection_type: open
  name: ZeroEntropy Admin Queries API
  slug: open-zeroentropy-queries-api
- collection_type: open
  name: ZeroEntropy Admin Status API
  slug: open-zeroentropy-status-api
- collection_type: open
  name: ZeroEntropy Admin Usage API
  slug: open-zeroentropy-usage-api
common:
- group: commercial
  href: https://artifacts.apis.io/zeroentropy/plans/zeroentropy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zeroentropy-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/zeroentropy/capabilities/zeroentropy-capability-edges.yml
  title: ZeroEntropy Business Capability Map
  type: CapabilityMap
  url: capabilities/zeroentropy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zeroentropy/mcp/zeroentropy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zeroentropy-mcp.yml
- group: other
  href: https://artifacts.apis.io/zeroentropy/overlays/zeroentropy-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zeroentropy-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/zeroentropy/packages/zeroentropy-packages.yml
  title: ''
  type: Packages
  url: packages/zeroentropy-packages.yml
- group: build
  href: https://artifacts.apis.io/zeroentropy/packages/zeroentropy-packages.yml
  title: ''
  type: SDKs
  url: packages/zeroentropy-packages.yml
- group: agent
  href: https://artifacts.apis.io/zeroentropy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/zeroentropy/llms/zeroentropy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zeroentropy-llms.txt
- group: auth
  href: https://artifacts.apis.io/zeroentropy/security/zeroentropy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zeroentropy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zeroentropy/security/zeroentropy-trust-center.yml
  title: ''
  type: Compliance
  url: security/zeroentropy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zeroentropy/security/zeroentropy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeroentropy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zeroentropy/authentication/zeroentropy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zeroentropy-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.zeroentropy.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zeroentropy.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zeroentropy.dev/api-reference/
- group: start
  title: ''
  type: Quickstart
  url: https://docs.zeroentropy.dev/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.zeroentropy.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zeroentropy.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.zeroentropy.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zeroentropy-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zeroentropy.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zeroentropy.dev/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:founders@zeroentropy.dev
- group: commercial
  href: https://artifacts.apis.io/zeroentropy/terms/zeroentropy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zeroentropy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zeroentropy/privacy/zeroentropy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zeroentropy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zeroentropy/compliance/zeroentropy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zeroentropy-compliance.yml
- group: other
  href: https://artifacts.apis.io/zeroentropy/eligibility/zeroentropy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zeroentropy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zeroentropy/ai-preferences/zeroentropy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zeroentropy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zeroentropy/data-license/zeroentropy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zeroentropy-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zeroentropy-ai/zemail
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zeroentropy-ai/probe
created: '2026-07-17'
description: ZeroEntropy builds specialized, lightweight AI models for information retrieval and retrieval-augmented generation (RAG). Its zerank rerankers and zembed embedding models improve the accuracy of any search pipeline, and its hosted retrieval API lets developers create collections, index documents, and run relevance queries (top documents, pages, and snippets) with metadata filtering. The API is a versioned (/v1) HTTP JSON service with US and EU data-center endpoints, official Python and TypeScript SDKs, and API-key bearer authentication. ZeroEntropy is a portfolio company of Initialized Capital operating in the enterprise AI / search sector.
finops:
- has_sources: true
  method: derived
  name: ZeroEntropy Finops
  primary_unit: mm tokens
  service_category: ''
  slug: zeroentropy-finops
  template: false
image: https://zeroentropy.dev/assets/images/ze-logo.png
layout: provider
modified: '2026-07-21'
name: ZeroEntropy
nav: Providers
network: true
overview: 'ZeroEntropy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Admin API, Collections API, Documents API, and 4 more. Tagged areas include Company, Enterprise Saas, Artificial Intelligence, Search, and Retrieval.


  The ZeroEntropy catalog on APIs.io includes 1 Spectral governance ruleset.


  ZeroEntropy''s developer surface includes authentication, documentation, API reference, quickstart, signup flow, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: ZeroEntropy Plans Pricing
  plan_count: 5
  slug: zeroentropy-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: ZeroEntropy API Rules
  rule_count: 59
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 11
  slug: zeroentropy-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 52.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.07
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 62.5
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 54.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/zeroentropy/zeroentropy-2026-08-17T083058.png
security:
- kind: authentication
  name: ZeroEntropy Authentication
  slug: zeroentropy-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ZeroEntropy Domain Security
  slug: zeroentropy-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: ZeroEntropy Trust Center
  slug: zeroentropy-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 2
skills:
- name: zeroentropy-rerank-results
  slug: zeroentropy-rerank-results
  url: https://artifacts.apis.io/zeroentropy/skills/zeroentropy-rerank-results.md
- name: zeroentropy-search-collection
  slug: zeroentropy-search-collection
  url: https://artifacts.apis.io/zeroentropy/skills/zeroentropy-search-collection.md
slug: zeroentropy
tags:
- Company
- Enterprise Saas
- Artificial Intelligence
- Search
- Retrieval
- Embeddings
- Reranking
- RAG
website: https://www.zeroentropy.dev/
---
