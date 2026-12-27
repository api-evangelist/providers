---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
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
  score: 20.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Marqo Agentic Access
  operation_count: 16
  slug: marqo-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 1
apis:
- baseURL: http://localhost:8882
  baseurl_source: declared
  description: Add, update, get, and delete documents in an index.
  name: Marqo Documents API
  slug: marqo-documents-api
- baseURL: http://localhost:8882
  baseurl_source: declared
  description: Generate embedding vectors using engine-loaded models.
  name: Marqo Embeddings API
  slug: marqo-embeddings-api
- baseURL: http://localhost:8882
  baseurl_source: declared
  description: Create, list, inspect, and delete tensor / lexical indexes.
  name: Marqo Indexes API
  slug: marqo-indexes-api
- baseURL: http://localhost:8882
  baseurl_source: declared
  description: Inspect, load, and eject embedding models from the engine.
  name: Marqo Models API
  slug: marqo-models-api
- baseURL: http://localhost:8882
  baseurl_source: declared
  description: Return documents similar to one or more reference documents.
  name: Marqo Recommendations API
  slug: marqo-recommendations-api
- baseURL: http://localhost:8882
  baseurl_source: declared
  description: Tensor, lexical, and hybrid search across an index.
  name: Marqo Search API
  slug: marqo-search-api
- baseURL: http://localhost:8882
  baseurl_source: declared
  description: Health, readiness, and engine-level metadata.
  name: Marqo Telemetry API
  slug: marqo-telemetry-api
artifact_total: 49
collections:
- collection_type: open
  name: Marqo REST Documents API
  slug: open-marqo-documents-api
- collection_type: open
  name: Marqo REST Documents Embeddings API
  slug: open-marqo-embeddings-api
- collection_type: open
  name: Marqo REST Documents Indexes API
  slug: open-marqo-indexes-api
- collection_type: open
  name: Marqo REST Documents Models API
  slug: open-marqo-models-api
- collection_type: open
  name: Marqo REST Documents Recommendations API
  slug: open-marqo-recommendations-api
- collection_type: open
  name: Marqo REST Documents Search API
  slug: open-marqo-search-api
- collection_type: open
  name: Marqo REST Documents Telemetry API
  slug: open-marqo-telemetry-api
- collection_type: open
  name: Marqo REST API
  slug: open-marqo
common:
- group: other
  href: https://artifacts.apis.io/marqo/capabilities/marqo-capability-edges.yml
  title: Marqo Business Capability Map
  type: CapabilityMap
  url: capabilities/marqo-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/marqo-ai/marqo/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/marqo-ai/marqo/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/marqo-ai/marqo/blob/mainline/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/marqo-ai/marqo/blob/mainline/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/marqo-ai/marqo/blob/mainline/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/marqo/agentic-access/marqo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marqo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/marqo/security/marqo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marqo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/marqo/authentication/marqo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marqo-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.marqo.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/marqo-ai
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/marqo-ai/marqo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/marqo-ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.marqo.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/marqo-ai/marqo#getting-started
- group: commercial
  title: ''
  type: License
  url: https://github.com/marqo-ai/marqo/blob/mainline/LICENSE
- group: company
  title: ''
  type: Blog
  url: https://www.marqo.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marqo.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/marqo/plans/marqo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marqo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/marqo/rate-limits/marqo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marqo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/marqo/finops/marqo-finops.yml
  title: ''
  type: FinOps
  url: finops/marqo-finops.yml
- group: build
  title: py-marqo (Python client)
  type: SDKs
  url: https://github.com/marqo-ai/py-marqo
- group: build
  title: marqo-instantsearch-client (TypeScript)
  type: SDKs
  url: https://github.com/marqo-ai/marqo-instantsearch-client
- group: build
  title: terraform-provider-marqo
  type: Tools
  url: https://github.com/marqo-ai/terraform-provider-marqo
- group: build
  title: marqo-base (Docker base image)
  type: Tools
  url: https://github.com/marqo-ai/marqo-base
- group: build
  title: ingrain_server (Sentence Transformers / CLIP serving)
  type: Tools
  url: https://github.com/marqo-ai/ingrain_server
- group: other
  title: marqo-ecommerce-embeddings
  type: Models
  url: https://github.com/marqo-ai/marqo-ecommerce-embeddings
- group: other
  title: marqo-FashionCLIP
  type: Models
  url: https://github.com/marqo-ai/marqo-FashionCLIP
- group: other
  title: Generalised Contrastive Learning (GCL)
  type: Research
  url: https://github.com/marqo-ai/GCL
- group: build
  title: local-image-search-demo
  type: Examples
  url: https://github.com/marqo-ai/local-image-search-demo
- group: learn
  title: Fine-Tuning Embedding Models for Semantic Search
  type: Course
  url: https://github.com/marqo-ai/fine-tuning-embedding-models-course
created: '2026-05-08'
description: Marqo is an open-source, multimodal vector search engine that lets developers index text and images, generate embeddings on the fly, and run tensor, lexical, and hybrid search through a single REST API. Built on Vespa for storage and retrieval and FastAPI for the HTTP surface, Marqo bundles model inference (Sentence Transformers, OpenCLIP, ONNX) inside the engine so a single `docker run` produces a working semantic search stack. The Apache 2.0 open-source engine has been marked deprecated by the maintainers as Marqo pivots to a hosted ecommerce search product, but the project remains widely forked, downloaded, and self-hosted, with active sibling repositories for the Python client, Terraform provider, InstantSearch client, ecommerce embedding models, and Generalised Contrastive Learning research.
features:
- Open-source Apache 2.0 vector search engine (project marked deprecated by maintainers; still 5,000+ stars and actively forked)
- Single `docker run` install bundling Vespa storage and embedding model inference
- Tensor, lexical, and hybrid search through a unified REST API
- Multimodal indexing of text and images with on-engine inference
- Embedding generation via Sentence Transformers, OpenCLIP, and ONNX models
- Generalised Contrastive Learning (GCL) framework for fine-tuned retrieval
- Marqo-FashionCLIP and marqo-ecommerce-embeddings open-weight models
- Recommendations, filters, and structured + unstructured fields
- FastAPI runtime exposing live `/openapi.json` and Swagger UI at `/docs`
- Compose files for inference, model management, and Triton-backed serving
- Python client (py-marqo), Terraform provider, and InstantSearch client
- Hosted Marqo Cloud surface preserves API parity for legacy users
finops:
- has_sources: true
  method: derived
  name: Marqo Finops
  primary_unit: ''
  service_category: ''
  slug: marqo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marqo.png
integrations:
- description: Vespa is the underlying storage and retrieval engine that backs every Marqo index.
  name: Vespa
- description: Default text embedding model family loaded by the engine for tensor search.
  name: Sentence Transformers
- description: Multimodal text-and-image embedding family used for visual and cross-modal search.
  name: OpenCLIP
- description: Models are pulled from Hugging Face hubs at first use unless preloaded.
  name: Hugging Face
- description: '`compose-triton.yaml` ships a Triton-backed model server profile for GPU inference.'
  name: NVIDIA Triton
- description: terraform-provider-marqo manages Marqo Cloud indexes as infrastructure-as-code.
  name: Terraform
- description: marqo-instantsearch-client adapts Marqo to the InstantSearch.js front-end conventions.
  name: Algolia InstantSearch
- description: Hosted Marqo product offers one-click integration for Shopify catalogs.
  name: Shopify
- description: Hosted Marqo product offers Adobe Commerce / Magento connector.
  name: Adobe Commerce
- description: Hosted Marqo product offers Salesforce Commerce Cloud connector.
  name: Salesforce Commerce Cloud
layout: provider
modified: '2026-05-25'
name: Marqo
nav: Providers
network: true
overview: 'Marqo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Documents API, Embeddings API, Indexes API, and 4 more. Tagged areas include Vector Search, Multi-Modal, Semantic Search, Embeddings, and Artificial Intelligence.


  The Marqo catalog on APIs.io includes 1 Spectral governance ruleset.


  Marqo''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, tooling, code examples, and 24 more developer resources.'
plans:
- name: Marqo Plans Pricing
  plan_count: 0
  slug: marqo-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Marqo Rate Limits
  slug: marqo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Marqo API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: marqo-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.82
      facet: regulatory
      mean: 17.9
      score: 12.4
      weight: 0.15
    - against: base
      contribution: 6.38
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 36.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.23
  coverage:
    artifact_dirs: 21
    catalog_earned: 38.5
    catalog_earned_first_party: 0.0
    catalog_gap: 76.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 13.6
    contract_quality: 51.0
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 40.5
  open_source:
    applies: true
    score: 100.0
  previous_composite: 43.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/marqo/marqo-2026-06-20T185006.png
security:
- kind: authentication
  name: Marqo Authentication
  slug: marqo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Marqo Domain Security
  slug: marqo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marqo
tags:
- Vector Search
- Multi-Modal
- Semantic Search
- Embeddings
- Artificial Intelligence
- Machine Learning
- Open Source
- Ecommerce Search
use_cases:
- description: Index text and images into a single tensor store and query with natural-language or image inputs, with embedding inference running inside the engine.
  name: Multimodal Semantic Search
- description: Power RAG pipelines by serving the nearest-neighbor retrieval layer for LLM context windows over private corpora.
  name: Retrieval-Augmented Generation
- description: Drive product search, recommendations, and merchandising-aware ranking using semantic relevance plus structured filters and boosts.
  name: Ecommerce Product Discovery
- description: Search product catalogs and image libraries using image-to-image and text-to-image similarity through OpenCLIP / Marqo-FashionCLIP.
  name: Visual Search
- description: Stand up an Apache 2.0 vector search service alongside your application stack with `docker run`, no separate embedding service required.
  name: Self-Hosted Vector Backend
website: https://www.marqo.ai/
---
