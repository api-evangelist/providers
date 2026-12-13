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
    auth_clarity: bound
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Vespa Agentic Access
  operation_count: 18
  slug: vespa-ai-agentic-access
  summary_line: 18 operations · 8 acting
api_count: 3
apis:
- description: The Vespa Deploy API (/application/v2) manages application packages on a Vespa configuration server. It supports preparing, activating, and tearing down application packages, session-based deployments
  name: Vespa Deploy API
  slug: vespa-deploy-api
- description: 'The Vespa Tenant API (/application/v2/tenant) manages tenants and applications hosted on a Vespa configuration server or Vespa Cloud control plane. It exposes operations for creating tenants, listing '
  name: Vespa Tenant and Application API
  slug: vespa-tenant-api
- description: The Vespa Config API (/config/v2) lets services in a Vespa application retrieve their configuration from a Vespa configuration server using the config-server / config-proxy protocol. It is primarily u
  name: Vespa Config API
  slug: vespa-config-api
- description: The Vespa Cluster Controller API (/cluster/v2) exposes runtime state and management endpoints for a Vespa content cluster — including node state queries, maintenance-mode transitions, and storage clus
  name: Vespa Cluster Controller API
  slug: vespa-cluster-api
- description: 'The Vespa State API (/state/v1) exposes per-service health, version, and metrics endpoints for any Vespa node — used by orchestration tooling, monitoring agents, and load balancers to check liveness, '
  name: Vespa State API
  slug: vespa-state-api
- description: Vespa exposes a family of metrics endpoints (/metrics/v1, /metrics/v2, /prometheus/v1) that publish Vespa engine and application metrics in JSON or Prometheus exposition format for scraping by Prometh
  name: Vespa Metrics API
  slug: vespa-metrics-api
- baseURL: http://localhost:8080
  baseurl_source: spec
  description: The Query API from Vespa — 1 operation(s) for query.
  name: Vespa Query API
  slug: vespa-ai-query-api
- baseURL_template: http://{vespa_endpoint}/document/v1
  baseurl_source: spec_template
  description: Single-document GET, POST, PUT, DELETE operations
  name: Vespa Documents API
  slug: vespa-ai-documents-api
- baseURL_template: http://{vespa_endpoint}/document/v1
  baseurl_source: spec_template
  description: Bulk visit (iteration) operations
  name: Vespa Visit API
  slug: vespa-ai-visit-api
artifact_total: 68
collections:
- collection_type: postman
  name: Vespa Query API
  slug: postman-vespa-ai-query-api
- collection_type: open
  name: Vespa Ai Documents API
  slug: open-vespa-ai-documents-api
- collection_type: open
  name: Vespa Query API
  slug: open-vespa-ai-query-api
- collection_type: open
  name: Vespa Ai Visit API
  slug: open-vespa-ai-visit-api
- collection_type: open
  name: Vespa Query API
  slug: open-vespa-query-api
- collection_type: open
  name: Vespa Document API
  slug: open-vespa
common:
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/vespa-engine/vespa/blob/master/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/vespa-engine/vespa/blob/master/CONTRIBUTING.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/vespa/overview
- group: agent
  href: https://artifacts.apis.io/vespa-ai/agentic-access/vespa-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vespa-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vespa-ai/security/vespa-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vespa-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vespa-ai/security/vespa-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vespa-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vespa-ai/authentication/vespa-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vespa-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://vespa.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vespa.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vespa.ai/en/getting-started.html
- group: learn
  title: ''
  type: Tutorials
  url: https://docs.vespa.ai/en/learn/tutorials/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vespa-engine
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/vespa-engine/vespa
- group: commercial
  title: ''
  type: License
  url: https://github.com/vespa-engine/vespa/blob/master/LICENSE
- group: company
  title: ''
  type: Blog
  url: https://blog.vespa.ai/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.vespa.ai/feed.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.vespa.ai/pricing
- group: start
  title: ''
  type: Console
  url: https://console.vespa-cloud.com/
- group: operate
  title: ''
  type: Slack
  url: https://slack.vespa.ai/
- group: operate
  title: ''
  type: Support
  url: https://github.com/vespa-engine/vespa/issues
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/vespa-engine/vespa/releases
- group: build
  title: ''
  type: SDKs
  url: https://github.com/vespa-engine/vespa/tree/master/client/go
- group: build
  title: ''
  type: SDKs
  url: https://github.com/vespa-engine/pyvespa
- group: build
  title: ''
  type: SDKs
  url: https://vespa-engine.github.io/pyvespa/
- group: build
  title: ''
  type: SDKs
  url: https://github.com/vespa-engine/vespa/tree/master/vespa-feed-client
- group: build
  title: ''
  type: SDKs
  url: https://github.com/vespa-engine/vespa-search
- group: build
  title: ''
  type: SampleApps
  url: https://github.com/vespa-engine/sample-apps
- group: other
  title: ''
  type: PrometheusExporter
  url: https://github.com/vespa-engine/vespa_exporter
- group: other
  title: ''
  type: DockerImage
  url: https://github.com/vespa-engine/docker-image
- group: build
  title: ''
  type: GitHubAction
  url: https://github.com/vespa-engine/setup-vespa-cli-action
- group: design
  href: https://artifacts.apis.io/vespa-ai/rules/vespa-ai-rules.yml
  title: ''
  type: SpectralRules
  url: rules/vespa-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/vespa-ai/vocabulary/vespa-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vespa-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vespa-ai/json-ld/vespa-ai-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/vespa-ai-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/vespa-ai/plans/vespa-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vespa-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vespa-ai/rate-limits/vespa-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vespa-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vespa-ai/finops/vespa-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/vespa-ai-finops.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vespa-ai
- group: start
  title: ''
  type: Portal
  url: https://docs.vespa.ai/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/vespa-engine/vespa
- group: other
  title: Vespa Cloud
  type: CommercialOffering
  url: https://cloud.vespa.ai/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.vespa.ai/llms.txt
- group: docs
  title: ''
  type: MCPDocumentation
  url: https://blog.vespa.ai/public-mcp-interns/
- group: commercial
  href: https://artifacts.apis.io/vespa-ai/terms/vespa-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vespa-ai-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/vespa-ai/data-license/vespa-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vespa-ai-data-license.yml
created: '2026-05-25'
description: Vespa is an open-source AI search engine, big-data serving engine, and vector database originally developed inside Yahoo and spun out as Vespa.ai AS. Vespa combines vector search, text search (BM25), structured filtering, and machine-learned ranking — including native tensor inference — into a single distributed serving engine that scales to billions of documents with sub-100ms latency. Vespa Cloud is the fully managed commercial offering operated by the Vespa.ai team across AWS and GCP, with Startup, Basic, Commercial, and Enterprise plans plus a Self-Managed option for customers running the open-source engine on their own infrastructure. Vespa is widely used at Spotify, Perplexity, Yahoo, Farfetch, and Elicit for search, recommendation, personalization, and Retrieval-Augmented Generation (RAG).
examples:
- key_count: 2
  name: Vespa Document Put Example
  slug: vespa-ai-document-put-example
- key_count: 2
  name: Vespa Query Example
  slug: vespa-ai-query-example
features:
- Open-source under Apache 2.0
- Vector search with HNSW indexes
- BM25 text search and hybrid search
- Native tensor and ML model inference at serving time
- YQL (Vespa Query Language) for structured queries
- Multi-phase ranking (match-phase, first-phase, second-phase, global-phase)
- Document API with conditional writes, visits, and JSON Lines streaming
- Multi-tenant namespaces and document groups
- Real-time indexing with sub-100ms query latency
- Distributed content clusters with automatic sharding and replication
- Streaming search mode for personal/private corpora
- Built-in machine learning inference (TensorFlow, ONNX, XGBoost, LightGBM)
- Approximate nearest neighbor and exact nearest neighbor operators
- Application packages with schemas, services.xml, and rank profiles
- Container API for custom searchers, document processors, and handlers
- Self-managed (Apache 2.0) or fully managed Vespa Cloud (AWS, GCP)
- Vespa Cloud Startup plan from $0.05 / vCPU-hour, $0.005 / GiB-memory-hour
- Vespa Cloud Commercial plan with 24/7 1-hour SLA support
- Vespa Cloud Enterprise plan with $20k/month minimum and 15-minute SLA
- Up to 50% volume discounts and 15% committed-spend discount
finops:
- has_sources: true
  method: derived
  name: Vespa Finops
  primary_unit: vcpu hour
  service_category: ''
  slug: vespa-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vespa-ai.png
integrations:
- name: AWS
- name: Google Cloud
- name: Prometheus
- name: Grafana
- name: TensorFlow
- name: ONNX Runtime
- name: XGBoost
- name: LightGBM
- name: Kubernetes
- name: LangChain
- name: LlamaIndex
- name: Haystack
json_schemas:
- name: VespaDocument
  property_count: 3
  slug: vespa-ai-document
- name: VespaQuery
  property_count: 10
  slug: vespa-ai-query
json_structures:
- name: Vespa Document Structure
  property_count: 0
  slug: vespa-ai-document-structure
jsonld:
- class_count: 11
  name: Vespa Ai Context
  property_count: 6
  slug: vespa-ai-context
layout: provider
modified: '2026-09-13'
name: Vespa
nav: Providers
network: true
overview: 'Vespa publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Query API, Documents API, Visit API, and 6 more. Tagged areas include Artificial Intelligence, Search, Vector Search, Big Data, and Machine Learning.


  The Vespa catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Vespa''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, developer console, support, and 37 more developer resources.'
plans:
- name: Vespa Plans Pricing
  plan_count: 5
  slug: vespa-ai-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 6
  name: Vespa Rate Limits
  slug: vespa-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vespa — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: vespa-ai-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Vespa API Rules
  rule_count: 7
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 7
  slug: vespa-ai-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: base
      contribution: 3.62
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.58
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.0
    catalog_earned_first_party: 12.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 46.8
    contract_governance: 27.3
    contract_quality: 56.4
    developer_ergonomics: 52.3
    discoverability: 69.6
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 85.0
  previous_composite: 52.8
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
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vespa-ai/vespa-ai-2026-06-20T201005.png
security:
- kind: authentication
  name: Vespa Authentication
  slug: vespa-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vespa Domain Security
  slug: vespa-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vespa Vulnerability Disclosure
  slug: vespa-ai-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
slug: vespa-ai
tags:
- Artificial Intelligence
- Search
- Vector Search
- Big Data
- Machine Learning
- Semantic Search
- RAG
- Open Source
- Tensor
- Recommendations
use_cases:
- description: Combine BM25 text relevance with vector similarity and structured filters in a single query executed by Vespa's multi-phase ranking pipeline.
  name: Hybrid Search
- description: Serve grounded context to large language models by indexing documents, chunks, and embeddings in Vespa and retrieving them with hybrid search at sub-100ms latency.
  name: Retrieval Augmented Generation
- description: Power recommendation systems with machine-learned ranking, real-time feature updates, and tensor inference over user and item embeddings.
  name: Recommendation and Personalization
- description: Match candidate ads against user context and serve ranked impressions within tight latency budgets using Vespa's distributed serving engine.
  name: Ad Targeting and Real-Time Bidding
- description: Combine faceted navigation, structured filters, text relevance, and learned ranking for large product catalogs with frequent updates.
  name: E-Commerce Search and Browse
- description: Run "streaming search" mode that scans a user's personal corpus on demand — ideal for mail, messaging, and document search where each user has their own private index.
  name: Streaming Search for Personal Data
website: https://vespa.ai
---
