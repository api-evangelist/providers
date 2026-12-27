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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 1
  name: Newscatcher Agentic Access
  operation_count: 76
  slug: newscatcher-agentic-access
  summary_line: 76 operations · 31 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://v3-api.newscatcherapi.com/api
  baseurl_source: declared
  description: Operations to aggregate news counts.
  name: Newscatcher AggregationCount API
  slug: newscatcher-aggregationcount-api
- baseURL: https://v3-api.newscatcherapi.com/api
  baseurl_source: declared
  description: Operations to search by author.
  name: Newscatcher Authors API
  slug: newscatcher-authors-api
- baseURL: https://v3-api.newscatcherapi.com/api
  baseurl_source: declared
  description: Operations to retrieve breaking news articles.
  name: Newscatcher BreakingNews API
  slug: newscatcher-breakingnews-api
- baseURL: https://v3-api.newscatcherapi.com/api
  baseurl_source: declared
  description: Operations to create and manage datasets of entities. A dataset is a named collection of entities — think of it as a watchlist or portfolio. Connect a dataset to a job via `connected_dataset_ids` to a
  name: Newscatcher Datasets API
  slug: newscatcher-datasets-api
- baseURL: https://v3-api.newscatcherapi.com/api
  baseurl_source: declared
  description: Operations to create, update, and delete company entities. Entities are the building blocks of Company Watchlist. Each entity represents a company (or person) you want to track. Add identifying inform
  name: Newscatcher Entities API
  slug: newscatcher-entities-api
- baseURL: https://v3-api.newscatcherapi.com/api
  baseurl_source: declared
  description: Operations to create, monitor, and retrieve job results.
  name: Newscatcher Jobs API
  slug: newscatcher-jobs-api
- baseURL: https://v3-api.newscatcherapi.com/api
  baseurl_source: declared
  description: Operations to retrieve local news latest headlines. Includes both standard location filtering and advanced GeoNames filtering.
  name: Newscatcher LatestHeadlines API
  slug: newscatcher-latestheadlines-api
- baseURL: https://v3-api.newscatcherapi.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: Operations to check API health and version.
  name: Newscatcher Meta API
  slug: newscatcher-meta-api
- baseURL: https://v3-api.newscatcherapi.com/api
  baseurl_source: declared
  description: Operations to create, operate and retrieve monitor results.
  name: Newscatcher Monitors API
  slug: newscatcher-monitors-api
- baseURL: https://v3-api.newscatcherapi.com/api
  baseurl_source: declared
  description: Operations to create, organize, and manage projects. A project is a named container for jobs, monitors, and datasets. Group related resources by use case, team, or client, and share them with teammate
  name: Newscatcher Projects API
  slug: newscatcher-projects-api
- baseURL: https://v3-api.newscatcherapi.com/api
  baseurl_source: declared
  description: Operations to search for local news articles. Includes both standard location filtering and advanced GeoNames filtering.
  name: Newscatcher Search API
  slug: newscatcher-search-api
- baseURL: https://v3-api.newscatcherapi.com/api
  baseurl_source: declared
  description: Operations to search local news by link, ID or RSS GUID.
  name: Newscatcher SearchBy API
  slug: newscatcher-searchby-api
- baseURL: https://v3-api.newscatcherapi.com/api
  baseurl_source: declared
  description: Operations to search by link or ID.
  name: Newscatcher SearchByLink API
  slug: newscatcher-searchbylink-api
- baseURL: https://v3-api.newscatcherapi.com/api
  baseurl_source: declared
  description: Operations to retrieve local news sources.
  name: Newscatcher Sources API
  slug: newscatcher-sources-api
- baseURL: https://v3-api.newscatcherapi.com/api
  baseurl_source: declared
  description: Operations to get subscription info.
  name: Newscatcher Subscription API
  slug: newscatcher-subscription-api
- baseURL: https://v3-api.newscatcherapi.com/api
  baseurl_source: declared
  description: Operations to create and manage reusable webhook endpoints. A webhook is a named HTTP endpoint that receives a POST notification when a job or monitor completes. Create webhooks once at the organizati
  name: Newscatcher Webhooks API
  slug: newscatcher-webhooks-api
artifact_total: 45
collections:
- collection_type: open
  name: Local News AggregationCount API
  slug: open-newscatcher-aggregationcount-api
- collection_type: open
  name: Local News AggregationCount Authors API
  slug: open-newscatcher-authors-api
- collection_type: open
  name: Local News AggregationCount BreakingNews API
  slug: open-newscatcher-breakingnews-api
- collection_type: open
  name: Local News AggregationCount Datasets API
  slug: open-newscatcher-datasets-api
- collection_type: open
  name: Local News AggregationCount Entities API
  slug: open-newscatcher-entities-api
- collection_type: open
  name: Local News AggregationCount Jobs API
  slug: open-newscatcher-jobs-api
- collection_type: open
  name: Local News AggregationCount LatestHeadlines API
  slug: open-newscatcher-latestheadlines-api
- collection_type: open
  name: Local News AggregationCount Meta API
  slug: open-newscatcher-meta-api
- collection_type: open
  name: Local News AggregationCount Monitors API
  slug: open-newscatcher-monitors-api
- collection_type: open
  name: Local News AggregationCount Projects API
  slug: open-newscatcher-projects-api
- collection_type: open
  name: Local News AggregationCount Search API
  slug: open-newscatcher-search-api
- collection_type: open
  name: Local News AggregationCount SearchBy API
  slug: open-newscatcher-searchby-api
- collection_type: open
  name: Local News AggregationCount SearchByLink API
  slug: open-newscatcher-searchbylink-api
- collection_type: open
  name: Local News AggregationCount Sources API
  slug: open-newscatcher-sources-api
- collection_type: open
  name: Local News AggregationCount Subscription API
  slug: open-newscatcher-subscription-api
- collection_type: open
  name: Local News AggregationCount Webhooks API
  slug: open-newscatcher-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/newscatcher/capabilities/newscatcher-capability-edges.yml
  title: Newscatcher Business Capability Map
  type: CapabilityMap
  url: capabilities/newscatcher-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/newscatcher/agentic-access/newscatcher-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/newscatcher-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/newscatcher/security/newscatcher-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newscatcher-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/newscatcher/authentication/newscatcher-authentication.yml
  title: ''
  type: Authentication
  url: authentication/newscatcher-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.newscatcherapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.newscatcherapi.com/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Newscatcher
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/newscatcherapi
- group: company
  title: ''
  type: Blog
  url: https://www.newscatcherapi.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.newscatcherapi.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.newscatcherapi.com
- group: other
  title: ''
  type: X
  url: https://x.com/newscatcherapi
- group: commercial
  href: https://artifacts.apis.io/newscatcher/plans/newscatcher-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/newscatcher-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/newscatcher/rate-limits/newscatcher-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/newscatcher-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/newscatcher/finops/newscatcher-finops.yml
  title: ''
  type: FinOps
  url: finops/newscatcher-finops.yml
- group: design
  href: https://artifacts.apis.io/newscatcher/vocabulary/newscatcher-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/newscatcher-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/newscatcher/json-schema/newscatcher-article-schema.json
  title: ''
  type: JSONSchemaCollection
  url: json-schema/newscatcher-article-schema.json
- group: docs
  href: https://artifacts.apis.io/newscatcher/json-schema/newscatcher-search-response-schema.json
  title: ''
  type: JSONSchemaCollection
  url: json-schema/newscatcher-search-response-schema.json
- group: design
  href: https://artifacts.apis.io/newscatcher/json-ld/newscatcher-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/newscatcher-context.jsonld
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/newscatcher/newscatcher-mcp
created: '2026-06-12'
description: Newscatcher is a news search and aggregation API platform that provides access to over 120,000 news sources worldwide with full-text search, NLP enrichment, entity extraction, sentiment analysis, and automated clustering. The platform offers three core products — a News API for structured article retrieval, a Web Search (CatchAll) API for recall-first AI-grade web search, and a Local News API for hyper-local geographic news coverage. All APIs return clean, enriched, and deduplication-ready data designed for enterprise risk teams, financial services, AI platforms, and media intelligence workflows. The company is backed by Y Combinator (S22) and holds ISO certifications and SOC2 Type II compliance.
examples:
- key_count: 2
  name: Newscatcher Catchall Submit Example
  slug: newscatcher-catchall-submit-example
- key_count: 12
  name: Newscatcher Search Request Example
  slug: newscatcher-search-request-example
- key_count: 9
  name: Newscatcher Search Response Example
  slug: newscatcher-search-response-example
finops:
- has_sources: false
  method: generated
  name: Newscatcher Finops
  primary_unit: ''
  service_category: ''
  slug: newscatcher-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/newscatcher.png
json_schemas:
- name: Newscatcher Article
  property_count: 31
  slug: newscatcher-article
- name: Newscatcher Search Response
  property_count: 9
  slug: newscatcher-search-response
jsonld:
- class_count: 34
  name: Newscatcher Context
  property_count: 36
  slug: newscatcher-context
layout: provider
modified: '2026-06-12'
name: Newscatcher
nav: Providers
network: true
overview: 'Newscatcher publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including AggregationCount API, Authors API, BreakingNews API, and 13 more. Tagged areas include News, Search, Natural Language Processing, Sentiment Analysis, and Entity Extraction.


  The Newscatcher catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Newscatcher''s developer surface includes authentication, documentation, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Newscatcher Plans Pricing
  plan_count: 7
  slug: newscatcher-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 11
  name: Newscatcher Rate Limits
  slug: newscatcher-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Newscatcher — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: newscatcher-jsonschema-spectral-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.08
  coverage:
    artifact_dirs: 21
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 74.9
    developer_ergonomics: 29.5
    discoverability: 78.6
    operational_transparency: 31.0
  previous_composite: 41.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 43.8
      total: 16
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/newscatcher/newscatcher-2026-06-20T190251.png
security:
- kind: authentication
  name: Newscatcher Authentication
  slug: newscatcher-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Newscatcher Domain Security
  slug: newscatcher-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: newscatcher
tags:
- News
- Search
- Natural Language Processing
- Sentiment Analysis
- Entity Extraction
- Clustering
- Media Intelligence
- Financial Intelligence
- Artificial Intelligence
- Enterprise
website: https://www.newscatcherapi.com
---
