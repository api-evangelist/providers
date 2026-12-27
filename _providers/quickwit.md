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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: Quickwit Agentic Access
  operation_count: 26
  slug: quickwit-agentic-access
  summary_line: 26 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://your-quickwit-node/api/v1
  baseurl_source: declared
  description: Monitor cluster state and node health
  name: Quickwit Cluster API
  slug: quickwit-cluster-api
- baseURL: https://your-quickwit-node/api/v1
  baseurl_source: declared
  description: Remove documents matching queries from indexes
  name: Quickwit Delete Tasks API
  slug: quickwit-delete-tasks-api
- baseURL: https://your-quickwit-node/api/v1
  baseurl_source: declared
  description: Manage index templates for automatic index creation
  name: Quickwit Index Templates API
  slug: quickwit-index-templates-api
- baseURL: https://your-quickwit-node/api/v1
  baseurl_source: declared
  description: Create, update, retrieve, and manage search indexes
  name: Quickwit Indexes API
  slug: quickwit-indexes-api
- baseURL: https://your-quickwit-node/api/v1
  baseurl_source: declared
  description: Add documents to indexes via NDJSON format
  name: Quickwit Ingest API
  slug: quickwit-ingest-api
- baseURL: https://your-quickwit-node/api/v1
  baseurl_source: declared
  description: Query documents across indexes using full-text and aggregation queries
  name: Quickwit Search API
  slug: quickwit-search-api
- baseURL: https://your-quickwit-node/api/v1
  baseurl_source: declared
  description: Configure data sources such as Kafka, Kinesis, and Pulsar
  name: Quickwit Sources API
  slug: quickwit-sources-api
artifact_total: 20
collections:
- collection_type: open
  name: Quickwit REST Cluster API
  slug: open-quickwit-cluster-api
- collection_type: open
  name: Quickwit REST Cluster Delete Tasks API
  slug: open-quickwit-delete-tasks-api
- collection_type: open
  name: Quickwit REST Cluster Index Templates API
  slug: open-quickwit-index-templates-api
- collection_type: open
  name: Quickwit REST Cluster Indexes API
  slug: open-quickwit-indexes-api
- collection_type: open
  name: Quickwit REST Cluster Ingest API
  slug: open-quickwit-ingest-api
- collection_type: open
  name: Quickwit REST Cluster Search API
  slug: open-quickwit-search-api
- collection_type: open
  name: Quickwit REST Cluster Sources API
  slug: open-quickwit-sources-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/quickwit-oss/quickwit/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/quickwit-oss/quickwit/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/quickwit-oss/quickwit/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/quickwit-oss/quickwit/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/quickwit-oss/quickwit/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/quickwit-oss/quickwit/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/quickwit/agentic-access/quickwit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quickwit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/quickwit/security/quickwit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quickwit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quickwit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://quickwit.io/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/quickwit-oss
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/quickwit-oss/quickwit
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quickwit-inc/
- group: company
  title: ''
  type: Blog
  url: https://quickwit.io/blog
- group: other
  title: ''
  type: X
  url: https://twitter.com/quickwit_inc
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/MT27AG5EVE
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@quickwit8103
- group: commercial
  title: ''
  type: Pricing
  url: https://quickwit.io/
- group: commercial
  href: https://artifacts.apis.io/quickwit/plans/quickwit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quickwit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quickwit/rate-limits/quickwit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quickwit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quickwit/finops/quickwit-finops.yml
  title: ''
  type: FinOps
  url: finops/quickwit-finops.yml
- group: commercial
  href: https://artifacts.apis.io/quickwit/terms/quickwit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quickwit-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/quickwit/data-license/quickwit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quickwit-data-license.yml
created: '2026-06-13'
description: Cloud-native search engine for log management and full-text search with a REST API for indexing documents, running queries, and managing search indexes at petabyte scale. Quickwit decouples compute from storage, enabling sub-second search and analytics directly on cloud object storage (S3, GCS, Azure Blob). It is open-source (Apache 2.0), written in Rust, and supports OpenTelemetry, Jaeger tracing, and an Elasticsearch-compatible API. Quickwit joined Datadog in January 2025.
finops:
- has_sources: false
  method: generated
  name: Quickwit Finops
  primary_unit: ''
  service_category: ''
  slug: quickwit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quickwit.png
layout: provider
modified: '2026-06-13'
name: Quickwit
nav: Providers
network: true
overview: 'Quickwit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Cluster API, Delete Tasks API, Index Templates API, and 4 more. Tagged areas include Search, Log Management, Observability, Full-Text Search, and Cloud-Native.


  The Quickwit catalog on APIs.io includes 1 Spectral governance ruleset.


  Quickwit''s developer surface includes documentation, engineering blog, YouTube channel, pricing, and 19 more developer resources.'
plans:
- name: Quickwit Plans Pricing
  plan_count: 1
  slug: quickwit-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 4
  name: Quickwit Rate Limits
  slug: quickwit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Quickwit API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 2
  slug: quickwit-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: base
      contribution: 6.65
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 33.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.33
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 54.3
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 39.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/quickwit/quickwit-2026-06-20T192434.png
security:
- kind: domain-security
  name: Quickwit Domain Security
  slug: quickwit-domain-security
  summary_line: TLSv1.3 · HSTS
slug: quickwit
tags:
- Search
- Log Management
- Observability
- Full-Text Search
- Cloud-Native
- Open Source
- Distributed Tracing
- Analytics
website: https://quickwit.io/
---
