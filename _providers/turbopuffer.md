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
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: turbopuffer Agentic Access
  operation_count: 14
  slug: turbopuffer-agentic-access
  summary_line: 14 operations · 10 acting
api_count: 1
apis:
- description: Endpoints for upserting, patching, and deleting documents within a namespace. Writes are batched into a per-namespace write-ahead log and become queryable once committed to object storage. Supports bo
  name: turbopuffer Write API
  slug: write
- description: Unified query endpoint that runs vector ANN, full-text BM25, and hybrid queries against a namespace, with attribute filters, top-k, aggregation groups, and ranking controls. Supports multi-query (up t
  name: turbopuffer Query API
  slug: query
- description: Namespace lifecycle and metadata endpoints — list namespaces, read schema / dimensions / row count, warm the cache, export contents, branch_from (copy-on-write clones in constant time), copy_from, and
  name: turbopuffer Namespaces API
  slug: namespaces
- description: Official Python client library for the turbopuffer REST API, Stainless-generated from the public OpenAPI spec.
  name: turbopuffer Python SDK
  slug: python-sdk
- description: Official TypeScript / JavaScript client library for the turbopuffer REST API, Stainless-generated and published to npm.
  name: turbopuffer TypeScript SDK
  slug: typescript-sdk
- description: Official Go client library for the turbopuffer REST API, Stainless-generated from the public OpenAPI spec.
  name: turbopuffer Go SDK
  slug: go-sdk
- description: Official Java / Kotlin client library for the turbopuffer REST API, Stainless-generated from the public OpenAPI spec.
  name: turbopuffer Java SDK
  slug: java-sdk
- description: Official Ruby client library for the turbopuffer REST API, Stainless-generated from the public OpenAPI spec.
  name: turbopuffer Ruby SDK
  slug: ruby-sdk
- description: Official C# / .NET client library for the turbopuffer REST API, Stainless-generated from the public OpenAPI spec.
  name: turbopuffer C# SDK
  slug: csharp-sdk
- description: Open-source general-purpose benchmarking tool for turbopuffer deployments. Useful for validating recall, latency, and throughput on a given workload.
  name: tpuf-benchmark
  slug: benchmark
- baseURL: https://api.turbopuffer.com
  baseurl_source: declared
  description: The Namespaces API from turbopuffer — 12 operation(s) for namespaces.
  name: turbopuffer Namespaces API
  slug: turbopuffer-namespaces-api
artifact_total: 21
collections:
- collection_type: open
  name: turbopuffer Namespaces API
  slug: open-turbopuffer-namespaces-api
- collection_type: open
  name: turbopuffer API
  slug: open-turbopuffer
common:
- group: commercial
  href: https://artifacts.apis.io/turbopuffer/plans/turbopuffer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/turbopuffer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/turbopuffer/rate-limits/turbopuffer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/turbopuffer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/turbopuffer/finops/turbopuffer-finops.yml
  title: ''
  type: FinOps
  url: finops/turbopuffer-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/turbopuffer/turbopuffer-python/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/turbopuffer/turbopuffer-python/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/turbopuffer/turbopuffer-python/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/turbopuffer/turbopuffer-python/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/turbopuffer/turbopuffer-python/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/turbopuffer/agentic-access/turbopuffer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/turbopuffer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/turbopuffer/security/turbopuffer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turbopuffer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/turbopuffer/authentication/turbopuffer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/turbopuffer-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://turbopuffer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://turbopuffer.com/docs
- group: build
  title: ''
  type: GitHub
  url: https://github.com/turbopuffer
- group: docs
  title: ''
  type: OpenAPI
  url: https://github.com/turbopuffer/turbopuffer-openapi
- group: commercial
  title: ''
  type: Pricing
  url: https://turbopuffer.com/pricing
- group: other
  title: ''
  type: Architecture
  url: https://turbopuffer.com/docs/architecture
- group: other
  title: ''
  type: Regions
  url: https://turbopuffer.com/docs/regions
- group: other
  title: ''
  type: Limits
  url: https://turbopuffer.com/docs/limits
- group: company
  title: ''
  type: Blog
  url: https://turbopuffer.com/blog
- group: agent
  title: ''
  type: LlmsText
  url: https://turbopuffer.com/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://turbopuffer.com/terms-of-service
- group: other
  title: ''
  type: Customers
  url: https://turbopuffer.com/customers
- group: commercial
  href: https://artifacts.apis.io/turbopuffer/terms/turbopuffer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/turbopuffer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/turbopuffer/eligibility/turbopuffer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/turbopuffer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/turbopuffer/ai-preferences/turbopuffer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/turbopuffer-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/turbopuffer/data-license/turbopuffer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/turbopuffer-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/turbopuffer/skills
created: '2026-05-23'
description: turbopuffer is a serverless search engine that combines vector and full-text (BM25) search built from first principles directly on object storage. It exposes a single REST API organized around namespaces — each namespace stores documents with vector embeddings, attributes, and full-text indexes — and supports approximate nearest neighbor, full-text BM25, and hybrid query patterns with attribute filtering, ranking, and aggregation. The platform is used in production by Anthropic, Cursor, Notion, Linear, Superhuman, Pylon, Readwise, and Telus, and handles 4T+ documents, 10M+ writes/s, and 25k+ queries/s across customer fleets. Official client libraries ship for Python, TypeScript, Go, Java, Ruby, and C#, generated from a public OpenAPI 3.1 specification via Stainless. Pricing is tiered (Launch, Scale, Enterprise) with usage-based metering on storage, writes, and queries on top of monthly minimums.
finops:
- has_sources: true
  method: derived
  name: turbopuffer Finops
  primary_unit: minimum usage
  service_category: ''
  slug: turbopuffer-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/turbopuffer.png
layout: provider
modified: '2026-05-25'
name: turbopuffer
nav: Providers
network: true
overview: 'turbopuffer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Namespaces API, and 10 more. Tagged areas include Vector Search, Full-Text Search, Hybrid Search, BM25, and Serverless.


  The turbopuffer catalog on APIs.io includes 1 Spectral governance ruleset.


  turbopuffer''s developer surface includes authentication, documentation, GitHub presence, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: turbopuffer Plans Pricing
  plan_count: 4
  slug: turbopuffer-plans-pricing
- name: turbopuffer Price Estimates
  plan_count: 0
  slug: turbopuffer-price-estimates
random_paper: 4
rate_limits:
- limit_count: 3
  name: turbopuffer Rate Limits
  slug: turbopuffer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: turbopuffer API Rules
  rule_count: 56
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 3
  slug: turbopuffer-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    - against: base
      contribution: 4.3
      facet: open_source
      score: 90.4
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.29
  coverage:
    artifact_dirs: 26
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 59.6
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 41.2
    discoverability: 73.2
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 90.4
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/turbopuffer/turbopuffer-2026-06-20T195831.png
security:
- kind: authentication
  name: turbopuffer Authentication
  slug: turbopuffer-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: turbopuffer Domain Security
  slug: turbopuffer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: turbopuffer
tags:
- Vector Search
- Full-Text Search
- Hybrid Search
- BM25
- Serverless
- Object Storage
- RAG
- Semantic Search
- AI Infrastructure
- Embeddings
website: https://turbopuffer.com/
---
