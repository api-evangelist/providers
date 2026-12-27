---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Nomic AI Agentic Access
  operation_count: 4
  slug: nomic-ai-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- description: REST API for the Nomic Atlas platform. Exposes endpoints for creating and managing datasets, building 2D semantic maps over text and image data, querying and updating points, and orchestrating long-ru
  name: Nomic Atlas API
  slug: atlas
- description: Hosted embedding endpoint backed by the Nomic Embed model family (nomic-embed-text-v1.5 and nomic-embed-vision-v1.5). Returns dense multilingual text and image vectors with Matryoshka-style configurab
  name: Nomic Embedding API
  slug: embeddings
- description: Upload, parse, and extract endpoints for ingesting PDFs and other documents into Atlas as structured text and tables prior to embedding and map building.
  name: Nomic Atlas File Parsing API
  slug: file-parsing
- description: Polling endpoint that returns the status of long-running Atlas jobs (map builds, embeddings, dataset operations).
  name: Nomic Atlas Task Status API
  slug: task-status
- description: Official Python client (nomic) for the Atlas platform, embedding API, and dataset/map workflows.
  name: Nomic Python SDK
  slug: python-sdk
- description: Official TypeScript / JavaScript client for the Nomic Atlas API.
  name: Nomic TypeScript SDK
  slug: typescript-sdk
- description: Open-source ecosystem for running large language models locally on consumer hardware. Ships a desktop chat client, a local OpenAI-compatible HTTP server, and Python and TypeScript bindings. MIT-licens
  name: GPT4All
  slug: gpt4all
- description: Open-weights multilingual text embedding model published on Hugging Face, Apache-2.0 licensed. Supports Matryoshka-style truncatable embeddings and task-type prefixes.
  name: nomic-embed-text-v1.5 (Open Weights)
  slug: embed-text-model
- description: Open-weights vision embedding model that shares an embedding space with nomic-embed-text-v1.5 to support cross-modal retrieval. Published on Hugging Face.
  name: nomic-embed-vision-v1.5 (Open Weights)
  slug: embed-vision-model
- baseURL: https://api-atlas.nomic.ai
  baseurl_source: declared
  description: The Embeddings API from Nomic AI — 1 operation(s) for embeddings.
  name: Nomic AI Embeddings API
  slug: nomic-ai-embeddings-api
- baseURL: https://api-atlas.nomic.ai
  baseurl_source: declared
  description: The Files API from Nomic AI — 2 operation(s) for files.
  name: Nomic AI Files API
  slug: nomic-ai-files-api
- baseURL: https://api-atlas.nomic.ai
  baseurl_source: declared
  description: The Tasks API from Nomic AI — 1 operation(s) for tasks.
  name: Nomic AI Tasks API
  slug: nomic-ai-tasks-api
artifact_total: 25
collections:
- collection_type: open
  name: Nomic Atlas Embeddings API
  slug: open-nomic-ai-embeddings-api
- collection_type: open
  name: Nomic Atlas Embeddings Files API
  slug: open-nomic-ai-files-api
- collection_type: open
  name: Nomic Atlas Embeddings Tasks API
  slug: open-nomic-ai-tasks-api
- collection_type: open
  name: Nomic Atlas API
  slug: open-nomic-ai
common:
- group: company
  title: ''
  type: Blog
  url: https://www.nomic.ai/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.nomic.ai/feed.xml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/nomic-ai/nomic/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/nomic-ai/nomic/releases
- group: agent
  href: https://artifacts.apis.io/nomic-ai/agentic-access/nomic-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nomic-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nomic-ai/security/nomic-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nomic-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nomic-ai/security/nomic-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nomic-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nomic-ai/security/nomic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nomic-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nomic-ai/authentication/nomic-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nomic-ai-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nomic-ai
- group: company
  title: ''
  type: Website
  url: https://www.nomic.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nomic.ai/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/nomic-ai
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/nomic-ai
- group: commercial
  href: https://artifacts.apis.io/nomic-ai/plans/nomic-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nomic-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nomic-ai/rate-limits/nomic-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nomic-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nomic-ai/finops/nomic-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/nomic-ai-finops.yml
- group: other
  href: https://artifacts.apis.io/nomic-ai/compliance/nomic-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nomic-ai-compliance.yml
created: '2026-05-23'
description: Nomic AI builds open and accessible AI infrastructure. The company is known for the open-source Nomic Embed family (nomic-embed-text-v1.5, nomic-embed-vision-v1.5) of multilingual text and vision embedding models, the Nomic Atlas platform for exploring, labelling, and operationalising unstructured data via interactive 2D maps, and the GPT4All open-source ecosystem for running large language models locally on consumer CPUs and GPUs. The Nomic Atlas REST API at api-atlas.nomic.ai exposes endpoints for datasets, maps, embeddings, file parsing, and task status, with official Python and TypeScript SDKs.
finops:
- has_sources: false
  method: generated
  name: Nomic AI Finops
  primary_unit: ''
  service_category: API
  slug: nomic-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nomic-ai.png
layout: provider
modified: '2026-10-06'
name: Nomic AI
nav: Providers
network: true
overview: 'Nomic AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Embeddings API, Files API, Tasks API, and 9 more. Tagged areas include Embeddings, Data Exploration, LLM, Open Source, and RAG.


  The Nomic AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Nomic AI''s developer surface includes engineering blog, authentication, documentation, GitHub presence, and 14 more developer resources.'
plans:
- name: Nomic AI Plans Pricing
  plan_count: 1
  slug: nomic-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Nomic AI Rate Limits
  slug: nomic-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Nomic AI API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: nomic-ai-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.81
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 58.9
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nomic-ai/nomic-ai-2026-06-20T190456.png
security:
- kind: authentication
  name: Nomic AI Authentication
  slug: nomic-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nomic AI Domain Security
  slug: nomic-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nomic AI Vulnerability Disclosure
  slug: nomic-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Nomic AI Trust Center
  slug: nomic-ai-trust-center
  summary_line: SOC 2
slug: nomic-ai
tags:
- Embeddings
- Data Exploration
- LLM
- Open Source
- RAG
- Atlas
website: https://www.nomic.ai/
---
