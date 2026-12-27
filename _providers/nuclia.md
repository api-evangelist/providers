---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://nuclia.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.progress.com/agentic-rag — a different registrable domain (nuclia.com -> progress.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Nuclia Agentic Access
  operation_count: 23
  slug: nuclia-agentic-access
  summary_line: 23 operations · 12 acting
api_count: 1
apis:
- baseURL: https://{zone}.nuclia.cloud/api/v1
  baseurl_source: declared
  description: Generative RAG answers, chat and summarization grounded in a Knowledge Box.
  name: Nuclia Ask API
  slug: nuclia-ask-api
- baseURL: https://{zone}.nuclia.cloud/api/v1
  baseurl_source: declared
  description: Create, configure and inspect Knowledge Boxes and their label sets.
  name: Nuclia Knowledge Boxes API
  slug: nuclia-knowledge-boxes-api
- baseURL: https://{zone}.nuclia.cloud/api/v1
  baseurl_source: declared
  description: Nuclia Understanding API (NUA) - generation, summarize, rephrase, rerank, embeddings and tokenization.
  name: Nuclia Predict API
  slug: nuclia-predict-api
- baseURL: https://{zone}.nuclia.cloud/api/v1
  baseurl_source: declared
  description: Ingest and manage resources - files, text, links and conversations.
  name: Nuclia Resources API
  slug: nuclia-resources-api
- baseURL: https://{zone}.nuclia.cloud/api/v1
  baseurl_source: declared
  description: Hybrid search, find (RAG retrieval) and suggest over a Knowledge Box.
  name: Nuclia Search API
  slug: nuclia-search-api
artifact_total: 20
asyncapis:
- description: AsyncAPI 2.6 description of Nuclia's **ask / chat generative answer streaming** surface. Nuclia does not publish a WebSocket API. The only asynchronous / event-style transport documented at https://do
  name: Nuclia Ask / Chat Generative Answer Stream (HTTP + ndjson/SSE)
  slug: nuclia-asyncapi
collections:
- collection_type: open
  name: Nuclia RAG-as-a-Service Ask API
  slug: open-nuclia-ask-api
- collection_type: open
  name: Nuclia RAG-as-a-Service Ask Knowledge Boxes API
  slug: open-nuclia-knowledge-boxes-api
- collection_type: open
  name: Nuclia RAG-as-a-Service Ask Predict API
  slug: open-nuclia-predict-api
- collection_type: open
  name: Nuclia RAG-as-a-Service Ask Resources API
  slug: open-nuclia-resources-api
- collection_type: open
  name: Nuclia RAG-as-a-Service Ask Search API
  slug: open-nuclia-search-api
- collection_type: open
  name: Nuclia RAG-as-a-Service API
  slug: open-nuclia
common:
- group: company
  title: ''
  type: Blog
  url: https://www.progress.com/blogs
- group: other
  href: https://artifacts.apis.io/nuclia/capabilities/nuclia-capability-edges.yml
  title: Nuclia Business Capability Map
  type: CapabilityMap
  url: capabilities/nuclia-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nuclia/agentic-access/nuclia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nuclia-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nuclia/security/nuclia-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nuclia-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nuclia/security/nuclia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuclia-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nuclia/authentication/nuclia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nuclia-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nuclia
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nuclia
- group: company
  title: ''
  type: Website
  url: https://nuclia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nuclia.dev/docs
- group: commercial
  href: https://artifacts.apis.io/nuclia/plans/nuclia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nuclia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nuclia/rate-limits/nuclia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nuclia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nuclia/finops/nuclia-finops.yml
  title: ''
  type: FinOps
  url: finops/nuclia-finops.yml
- group: other
  href: https://artifacts.apis.io/nuclia/compliance/nuclia-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nuclia-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nuclia/frontend
created: '2026-06-20'
description: Nuclia is a RAG-as-a-Service / AI search platform (now part of Progress as Progress Agentic RAG). It ingests unstructured data - documents, files, audio, video, web pages and conversations - into Knowledge Boxes, automatically extracting, embedding and indexing it so applications can run hybrid (semantic, keyword, graph) search and get grounded generative answers through a regional REST API.
finops:
- has_sources: true
  method: generated
  name: Nuclia Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: nuclia-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nuclia.png
layout: provider
modified: '2026-10-06'
name: Nuclia
nav: Providers
network: true
overview: 'Nuclia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Ask API, Knowledge Boxes API, Predict API, and 2 more. Tagged areas include Artificial Intelligence, RAG, Search, Knowledge Base, and Unstructured Data.


  The Nuclia catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Nuclia''s developer surface includes engineering blog, authentication, documentation, and 12 more developer resources.'
plans:
- name: Nuclia Plans Pricing
  plan_count: 3
  slug: nuclia-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Nuclia Rate Limits
  slug: nuclia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Nuclia — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: nuclia-asyncapi-spectral-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.51
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 11.4
    contract_quality: 56.5
    developer_ergonomics: 37.7
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 33.5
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
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nuclia/nuclia-2026-06-20T190517.png
security:
- kind: authentication
  name: Nuclia Authentication
  slug: nuclia-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Nuclia Domain Security
  slug: nuclia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Nuclia Trust Center
  slug: nuclia-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: nuclia
tags:
- Artificial Intelligence
- RAG
- Search
- Knowledge Base
- Unstructured Data
- Real-Time
website: https://nuclia.com/
---
