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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: Vectorize Agentic Access
  operation_count: 37
  slug: vectorize-io-agentic-access
  summary_line: 37 operations · 21 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.vectorize.io/v1
  baseurl_source: declared
  description: Manage AI platform (embedding / model) connectors.
  name: Vectorize AI Platform Connectors API
  slug: vectorize-io-ai-platform-connectors-api
- baseURL: https://api.vectorize.io/v1
  baseurl_source: declared
  description: Manage destination (vector database) connectors.
  name: Vectorize Destination Connectors API
  slug: vectorize-io-destination-connectors-api
- baseURL: https://api.vectorize.io/v1
  baseurl_source: declared
  description: Vectorize Iris document extraction.
  name: Vectorize Extraction API
  slug: vectorize-io-extraction-api
- baseURL: https://api.vectorize.io/v1
  baseurl_source: declared
  description: Upload generic files to the platform.
  name: Vectorize Files API
  slug: vectorize-io-files-api
- baseURL: https://api.vectorize.io/v1
  baseurl_source: declared
  description: Create and operate RAG pipelines, retrieval, and deep research.
  name: Vectorize Pipelines API
  slug: vectorize-io-pipelines-api
- baseURL: https://api.vectorize.io/v1
  baseurl_source: declared
  description: Manage data source connectors.
  name: Vectorize Source Connectors API
  slug: vectorize-io-source-connectors-api
- baseURL: https://api.vectorize.io/v1
  baseurl_source: declared
  description: Push and manage files against File Upload connectors.
  name: Vectorize Uploads API
  slug: vectorize-io-uploads-api
- baseURL: https://api.vectorize.io/v1
  baseurl_source: declared
  description: List and retrieve workspaces.
  name: Vectorize Workspaces API
  slug: vectorize-io-workspaces-api
artifact_total: 24
collections:
- collection_type: open
  name: Vectorize AI Platform Connectors API
  slug: open-vectorize-io-ai-platform-connectors-api
- collection_type: open
  name: Vectorize AI Platform Connectors Destination Connectors API
  slug: open-vectorize-io-destination-connectors-api
- collection_type: open
  name: Vectorize AI Platform Connectors Extraction API
  slug: open-vectorize-io-extraction-api
- collection_type: open
  name: Vectorize AI Platform Connectors Files API
  slug: open-vectorize-io-files-api
- collection_type: open
  name: Vectorize AI Platform Connectors Pipelines API
  slug: open-vectorize-io-pipelines-api
- collection_type: open
  name: Vectorize AI Platform Connectors Source Connectors API
  slug: open-vectorize-io-source-connectors-api
- collection_type: open
  name: Vectorize AI Platform Connectors Uploads API
  slug: open-vectorize-io-uploads-api
- collection_type: open
  name: Vectorize AI Platform Connectors Workspaces API
  slug: open-vectorize-io-workspaces-api
- collection_type: open
  name: Vectorize API
  slug: open-vectorize-io
common:
- group: other
  href: https://artifacts.apis.io/vectorize-io/capabilities/vectorize-io-capability-edges.yml
  title: Vectorize Business Capability Map
  type: CapabilityMap
  url: capabilities/vectorize-io-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://vectorize.io/pricing
- group: company
  title: ''
  type: BlogRSS
  url: https://vectorize.io/feed.xml
- group: agent
  href: https://artifacts.apis.io/vectorize-io/agentic-access/vectorize-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vectorize-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vectorize-io/security/vectorize-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vectorize-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vectorize-io/authentication/vectorize-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vectorize-io-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vectorize-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vectorize-io
- group: company
  title: ''
  type: Website
  url: https://vectorize.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vectorize.io
- group: commercial
  href: https://artifacts.apis.io/vectorize-io/plans/vectorize-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vectorize-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vectorize-io/rate-limits/vectorize-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vectorize-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vectorize-io/finops/vectorize-io-finops.yml
  title: ''
  type: FinOps
  url: finops/vectorize-io-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.vectorize.io/feed/
created: '2026-06-20'
description: Vectorize is a RAG (retrieval-augmented generation) pipeline platform that ingests unstructured data, chunks and embeds it, and serves low-latency retrieval against a managed vector database. The Vectorize API lets developers create, start, and stop RAG pipelines, run retrieval, manage source / destination / AI-platform connectors, upload files, extract documents with Iris, and run deep research.
finops:
- has_sources: true
  method: generated
  name: Vectorize Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: vectorize-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vectorize-io.png
layout: provider
modified: '2026-10-06'
name: Vectorize
nav: Providers
network: true
overview: 'Vectorize publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including AI Platform Connectors API, Destination Connectors API, Extraction API, and 5 more. Tagged areas include Artificial Intelligence, RAG, Vectorization, Embeddings, and Retrieval.


  The Vectorize catalog on APIs.io includes 1 Spectral governance ruleset.


  Vectorize''s developer surface includes pricing, authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Vectorize Plans Pricing
  plan_count: 10
  slug: vectorize-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 6
  name: Vectorize Rate Limits
  slug: vectorize-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Vectorize API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 3
    warn: 1
  slug: vectorize-io-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.55
  coverage:
    artifact_dirs: 17
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 50.3
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 33.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vectorize-io/vectorize-io-2026-06-20T200845.png
security:
- kind: authentication
  name: Vectorize Authentication
  slug: vectorize-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vectorize Domain Security
  slug: vectorize-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vectorize-io
tags:
- Artificial Intelligence
- RAG
- Vectorization
- Embeddings
- Retrieval
- Vector Search
website: https://vectorize.io/
---
