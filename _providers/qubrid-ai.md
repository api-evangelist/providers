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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 2
  name: Qubrid AI Agentic Access
  operation_count: 33
  slug: qubrid-ai-agentic-access
  summary_line: 33 operations · 17 acting · 2 human-in-the-loop
api_count: 4
apis:
- baseURL: https://platform.qubrid.com/v1
  baseurl_source: contract
  description: Generate chat-based completions using open-source large language models hosted on NVIDIA GPU infrastructure. Compatible with the OpenAI chat completions request and response format.
  name: Qubrid AI Chat Completions API
  slug: qubrid-ai-chat-completions-api
- baseURL: https://platform.qubrid.com/api/v1
  baseurl_source: declared
  description: Upload and manage CSV training datasets used for fine-tuning models. Datasets must be in CSV format with columns appropriate for the selected task type (QA or non-QA).
  name: Qubrid AI Datasets API
  slug: qubrid-ai-datasets-api
- baseURL: https://platform.qubrid.com/api/v1
  baseurl_source: declared
  description: Upload, list, and manage documents within a knowledge base. Supported formats include PDF, text, CSV, and other common document types. Documents are automatically processed, chunked, and embedded upon
  name: Qubrid AI Documents API
  slug: qubrid-ai-documents-api
- baseURL: https://platform.qubrid.com/v1
  baseurl_source: contract
  description: Generate vector embeddings from text input using embedding models hosted on the Qubrid AI platform, suitable for semantic search, clustering, and retrieval-augmented generation workflows.
  name: Qubrid AI Embeddings API
  slug: qubrid-ai-embeddings-api
- baseURL: https://platform.qubrid.com/api/v1
  baseurl_source: declared
  description: Create, monitor, and manage fine-tuning jobs that customize pre-deployed text generation and code generation models using uploaded training datasets on GPU infrastructure.
  name: Qubrid AI Fine-Tuning Jobs API
  slug: qubrid-ai-fine-tuning-jobs-api
- baseURL: https://platform.qubrid.com/api/v1
  baseurl_source: declared
  description: Browse available GPU types, configurations, and pricing tiers including on-demand, weekly, monthly, and reserved options for NVIDIA, AMD, and Intel accelerators.
  name: Qubrid AI GPU Catalog API
  slug: qubrid-ai-gpu-catalog-api
- baseURL: https://platform.qubrid.com/api/v1
  baseurl_source: declared
  description: Provision, manage, start, stop, and terminate GPU compute instances on the Qubrid AI platform. Instances include NVIDIA H100, H200, and B200 accelerators with configurable memory, storage, and network
  name: Qubrid AI Instances API
  slug: qubrid-ai-instances-api
- baseURL: https://platform.qubrid.com/api/v1
  baseurl_source: declared
  description: Create and manage knowledge bases that store enterprise and departmental data for retrieval-augmented generation. Each knowledge base contains ingested documents that are chunked, embedded, and stored
  name: Qubrid AI Knowledge Bases API
  slug: qubrid-ai-knowledge-bases-api
- baseURL: https://platform.qubrid.com/v1
  baseurl_source: contract
  conformant_ops: 2
  description: List and retrieve details about the open-source AI models available for inference on the Qubrid AI platform, including text generation, code generation, vision-language, and image generation models.
  name: Qubrid AI Models API
  slug: qubrid-ai-models-api
- baseURL: https://platform.qubrid.com/api/v1
  baseurl_source: declared
  description: 'Query a knowledge base using natural language with retrieval-augmented generation. The API retrieves relevant document chunks from the knowledge base and uses them as context for generating accurate, '
  name: Qubrid AI RAG Queries API
  slug: qubrid-ai-rag-queries-api
- baseURL: https://platform.qubrid.com/api/v1
  baseurl_source: declared
  description: Manage SSH keys for secure access to GPU compute instances. Users get full root access to their instances for installing custom libraries, running scripts, and managing workloads.
  name: Qubrid AI SSH Keys API
  slug: qubrid-ai-ssh-keys-api
- baseURL: https://platform.qubrid.com/api/v1
  baseurl_source: declared
  description: List and deploy pre-configured AI and ML environment templates including PyTorch, TensorFlow, ComfyUI, n8n, and Langflow, all optimized to run on Qubrid GPU instances.
  name: Qubrid AI Templates API
  slug: qubrid-ai-templates-api
- baseURL: https://platform.qubrid.com/api/v1
  baseurl_source: declared
  description: List and manage fine-tuned model artifacts produced by completed fine-tuning jobs. Fine-tuned models can be deployed for inference on the Qubrid AI platform.
  name: Qubrid AI Finetuned Models API
  slug: qubrid-ai-finetuned-models-api
artifact_total: 43
collections:
- collection_type: open
  name: Qubrid AI Compute Chat Completions API
  slug: open-qubrid-ai-chat-completions-api
- collection_type: open
  name: Qubrid AI Compute API
  slug: open-qubrid-ai-compute
- collection_type: open
  name: Qubrid AI Compute Chat Completions Datasets API
  slug: open-qubrid-ai-datasets-api
- collection_type: open
  name: Qubrid AI Compute Chat Completions Documents API
  slug: open-qubrid-ai-documents-api
- collection_type: open
  name: Qubrid AI Compute Chat Completions Embeddings API
  slug: open-qubrid-ai-embeddings-api
- collection_type: open
  name: Qubrid AI Compute Chat Completions Fine-Tuned Models API
  slug: open-qubrid-ai-fine-tuned-models-api
- collection_type: open
  name: Qubrid AI Compute Chat Completions Fine-Tuning Jobs API
  slug: open-qubrid-ai-fine-tuning-jobs-api
- collection_type: open
  name: Qubrid AI Fine-Tuning API
  slug: open-qubrid-ai-fine-tuning
- collection_type: open
  name: Qubrid AI Compute Chat Completions GPU Catalog API
  slug: open-qubrid-ai-gpu-catalog-api
- collection_type: open
  name: Qubrid AI Inference API
  slug: open-qubrid-ai-inference
- collection_type: open
  name: Qubrid AI Compute Chat Completions Instances API
  slug: open-qubrid-ai-instances-api
- collection_type: open
  name: Qubrid AI Compute Chat Completions Knowledge Bases API
  slug: open-qubrid-ai-knowledge-bases-api
- collection_type: open
  name: Qubrid AI Compute Chat Completions Models API
  slug: open-qubrid-ai-models-api
- collection_type: open
  name: Qubrid AI Compute Chat Completions RAG Queries API
  slug: open-qubrid-ai-rag-queries-api
- collection_type: open
  name: Qubrid AI RAG API
  slug: open-qubrid-ai-rag
- collection_type: open
  name: Qubrid AI Compute Chat Completions SSH Keys API
  slug: open-qubrid-ai-ssh-keys-api
- collection_type: open
  name: Qubrid AI Compute Chat Completions Templates API
  slug: open-qubrid-ai-templates-api
common:
- group: operate
  href: https://artifacts.apis.io/qubrid-ai/rate-limits/qubrid-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qubrid-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qubrid-ai/finops/qubrid-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/qubrid-ai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://qubrid.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://qubrid.com/pricing
- group: commercial
  href: https://artifacts.apis.io/qubrid-ai/plans/qubrid-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qubrid-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/qubrid-ai/capabilities/qubrid-ai-capability-edges.yml
  title: Qubrid AI Business Capability Map
  type: CapabilityMap
  url: capabilities/qubrid-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/qubrid-ai/agentic-access/qubrid-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qubrid-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/qubrid-ai/security/qubrid-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qubrid-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/qubrid-ai/authentication/qubrid-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qubrid-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/QubridAI-Inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qubrid
- group: start
  title: ''
  type: Portal
  url: https://platform.qubrid.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.platform.qubrid.com
- group: company
  title: ''
  type: Website
  url: https://qubrid.com
- group: start
  title: ''
  type: Login
  url: https://platform.qubrid.com/login
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/qubrid-ai/refs/heads/main/json-ld/qubrid-ai-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://qubrid.com/partners
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.platform.qubrid.com/llms.txt
created: '2026-03-24'
description: Qubrid AI is a cloud platform that provides GPU-accelerated infrastructure and AI services for enterprise developers. Their developer platform offers OpenAI-compatible inference endpoints, GPU compute provisioning, model fine-tuning, and retrieval-augmented generation capabilities, all running on NVIDIA GPU infrastructure.
finops:
- has_sources: true
  method: derived
  name: Qubrid AI Finops
  primary_unit: server
  service_category: ''
  slug: qubrid-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qubrid-ai.png
json_schemas:
- name: Qubrid AI Compute Entities
  property_count: 0
  slug: qubrid-ai-compute
- name: Qubrid AI Fine-Tuning Entities
  property_count: 0
  slug: qubrid-ai-fine-tuning
- name: Qubrid AI Inference Entities
  property_count: 0
  slug: qubrid-ai-inference
- name: Qubrid AI RAG Entities
  property_count: 0
  slug: qubrid-ai-rag
jsonld:
- class_count: 0
  name: Qubrid Ai Context
  property_count: 8
  slug: qubrid-ai-context
layout: provider
modified: '2026-10-06'
name: Qubrid AI
nav: Providers
network: true
overview: 'Qubrid AI publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Chat Completions API, Datasets API, Documents API, and 10 more. Tagged areas include Artificial Intelligence, Cloud Computing, GPU, Inference, and LLM.


  The Qubrid AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Qubrid AI''s developer surface includes engineering blog, pricing, authentication, developer portal, documentation, and 13 more developer resources.'
plans:
- name: Qubrid AI Plans Pricing
  plan_count: 5
  slug: qubrid-ai-plans-pricing
- name: Qubrid AI Price Estimates
  plan_count: 0
  slug: qubrid-ai-price-estimates
random_paper: 14
rate_limits:
- limit_count: 2
  name: Qubrid AI Rate Limits
  slug: qubrid-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Qubrid AI — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: qubrid-ai-jsonschema-spectral-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 15.1
      score: 13.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.33
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.3
    catalog_earned_first_party: 12.0
    catalog_gap: 40.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 9.8
    contract_quality: 69.0
    developer_ergonomics: 32.6
    discoverability: 78.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qubrid-ai/qubrid-ai-2026-06-20T192419.png
security:
- kind: authentication
  name: Qubrid AI Authentication
  slug: qubrid-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Qubrid AI Domain Security
  slug: qubrid-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qubrid-ai
tags:
- Artificial Intelligence
- Cloud Computing
- GPU
- Inference
- LLM
- Machine Learning
- NVIDIA
- Serverless
website: https://qubrid.com
---
