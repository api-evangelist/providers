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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 17.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Trieve Agentic Access
  operation_count: 5
  slug: trieve-agentic-access
  summary_line: 5 operations · 5 acting
api_count: 1
apis:
- description: Production REST API for Trieve Cloud. Organizes resources around organizations, datasets, chunks, chunk groups, files, search, topics, messages, crawls, analytics, events, experiments, and billing. Do
  name: Trieve REST API
  slug: rest-api
- description: Manage chunks - the individual searchable units of content stored in a dataset - including create, update, delete, get, and bulk operations.
  name: Trieve Chunk API
  slug: chunk
- description: Group chunks into bookmark-style folders for organization, recommendations, and group-scoped search within a dataset.
  name: Trieve Chunk Group API
  slug: chunk-group
- description: Create and configure datasets that hold chunks, chunk groups, and search / RAG configuration for a workload.
  name: Trieve Dataset API
  slug: dataset
- description: Run vector, full-text, and hybrid search across a dataset, with filters, boosts, re-ranking, and highlights.
  name: Trieve Search API
  slug: search
- description: Upload files (up to 1 GB), extract text, and chunk them into a dataset. Asynchronous - completion is signaled via the Events API.
  name: Trieve File API
  slug: file
- description: Topics persist conversational state for generative-AI chat sessions backed by a Trieve dataset.
  name: Trieve Topic API
  slug: topic
- description: Messages are turns within a topic; the Message API drives RAG completions, streaming responses, and citation-aware chat against a dataset.
  name: Trieve Message API
  slug: message
- description: Create and manage web crawls that ingest pages into a dataset for search and RAG.
  name: Trieve Crawl API
  slug: crawl
- description: Query search and RAG analytics - top queries, no-result queries, latency, click-through, and experiment outcomes.
  name: Trieve Analytics API
  slug: analytics
- description: Server-sent notifications about asynchronous work such as file processing, crawl completion, and chunk ingestion.
  name: Trieve Events API
  slug: events
- description: Manage organizations, roles, and members.
  name: Trieve Organization API
  slug: organization
- description: Registration, login, and session handling for Trieve users.
  name: Trieve Auth API
  slug: auth
- description: Official TypeScript / JavaScript client library for the Trieve REST API.
  name: Trieve TypeScript SDK
  slug: typescript-sdk
- description: Official Python client library (trieve-py-client) for the Trieve REST API.
  name: Trieve Python SDK
  slug: python-sdk
- description: Self-hostable Trieve server (Rust / Actix-web), dashboard, search and chat UIs, ingestion / file / delete workers, batch-ETL utilities, pdf2md converter, and Helm charts for Kubernetes deployment.
  name: Trieve Open Source Server
  slug: open-source
- baseURL: https://api.trieve.ai
  baseurl_source: declared
  description: The Chunk API from Trieve — 1 operation(s) for chunk.
  name: Trieve Chunk API
  slug: trieve-chunk-api
- baseURL: https://api.trieve.ai
  baseurl_source: declared
  description: The Dataset API from Trieve — 1 operation(s) for dataset.
  name: Trieve Dataset API
  slug: trieve-dataset-api
- baseURL: https://api.trieve.ai
  baseurl_source: declared
  description: The File API from Trieve — 1 operation(s) for file.
  name: Trieve File API
  slug: trieve-file-api
- baseURL: https://api.trieve.ai
  baseurl_source: declared
  description: The Message API from Trieve — 1 operation(s) for message.
  name: Trieve Message API
  slug: trieve-message-api
- baseURL: https://api.trieve.ai
  baseurl_source: declared
  description: The Topic API from Trieve — 1 operation(s) for topic.
  name: Trieve Topic API
  slug: trieve-topic-api
artifact_total: 34
collections:
- collection_type: open
  name: Trieve REST Chunk API
  slug: open-trieve-chunk-api
- collection_type: open
  name: Trieve REST Chunk Dataset API
  slug: open-trieve-dataset-api
- collection_type: open
  name: Trieve REST Chunk File API
  slug: open-trieve-file-api
- collection_type: open
  name: Trieve REST Chunk Message API
  slug: open-trieve-message-api
- collection_type: open
  name: Trieve REST Chunk Topic API
  slug: open-trieve-topic-api
- collection_type: open
  name: Trieve REST API
  slug: open-trieve
common:
- group: commercial
  href: https://artifacts.apis.io/trieve/plans/trieve-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trieve-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trieve/rate-limits/trieve-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trieve-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trieve/finops/trieve-finops.yml
  title: ''
  type: FinOps
  url: finops/trieve-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/devflowinc/trieve/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/devflowinc/trieve/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/devflowinc/trieve/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/devflowinc/trieve/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/devflowinc/trieve/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/devflowinc/trieve/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/trieve/agentic-access/trieve-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trieve-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trieve/security/trieve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trieve-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trieve/authentication/trieve-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trieve-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://trieve.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trieve.ai/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/devflowinc
- group: commercial
  title: ''
  type: Pricing
  url: https://trieve.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://trieve.ai/blog
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.trieve.ai/llms.txt
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/devflowinc/trieve/blob/a99b21e23f21025757b44efb594676c4a7b7495f/.github/rules.yaml
created: '2026-05-23'
description: Trieve (Devflow, Inc.) is an open-source, all-in-one search, recommendations, RAG, and analytics platform delivered as a REST API. The backend is written in Rust (Actix-web) and exposes endpoints for managing organizations, datasets, chunks, chunk groups, files, search, topics / messages (LLM chat), web crawls, events, analytics, and experiments. Trieve Cloud is hosted at api.trieve.ai; the same server can be self-hosted from the devflowinc/trieve repository. Official SDKs are published for TypeScript and Python.
finops:
- has_sources: false
  method: generated
  name: Trieve Finops
  primary_unit: ''
  service_category: API
  slug: trieve-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trieve.png
layout: provider
modified: '2026-05-23'
name: Trieve
nav: Providers
network: true
overview: 'Trieve publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Chunk API, Dataset API, File API, and 18 more. Tagged areas include Search, RAG, Vector Search, Hybrid Search, and Recommendations.


  The Trieve catalog on APIs.io includes 1 Spectral governance ruleset.


  Trieve''s developer surface includes authentication, documentation, GitHub presence, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Trieve Plans Pricing
  plan_count: 1
  slug: trieve-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Trieve Rate Limits
  slug: trieve-rate-limits
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: Trieve — trieve rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: trieve-trieve-spectral-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 15.1
      score: 12.5
      weight: 0.15
    - against: base
      contribution: 6.69
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 33.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.89
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.0
    catalog_earned_first_party: 5.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 15.2
    contract_quality: 53.9
    developer_ergonomics: 22.1
    discoverability: 73.2
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 100.0
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/trieve/trieve-2026-06-20T195811.png
security:
- kind: authentication
  name: Trieve Authentication
  slug: trieve-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Trieve Domain Security
  slug: trieve-domain-security
  summary_line: no transport/DNS hardening detected
slug: trieve
tags:
- Search
- RAG
- Vector Search
- Hybrid Search
- Recommendations
- Analytics
- Open Source
website: https://trieve.ai/
---
