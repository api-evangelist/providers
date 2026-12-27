---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    error_semantics: false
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
  name: Superlinked Agentic Access
  operation_count: 4
  slug: superlinked-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- description: The open-source Apache-2.0 Python framework (pip install superlinked) used to declare Schema, Space, Index, Query, Source, and Executor objects. The same definitions run in-memory for prototyping or p
  name: Superlinked Framework (Python)
  slug: superlinked-framework
- description: Managed, production-scale hosting of Superlinked-powered apps, available in early access via a sales-led demo. Runs the same schema-generated REST surface as the self-hosted Superlinked Server without
  name: Superlinked Cloud
  slug: superlinked-cloud
- baseURL: http://localhost:8080/api/v1
  baseurl_source: declared
  description: Endpoints to trigger and monitor configured batch data loaders.
  name: Superlinked Data Loader API
  slug: superlinked-data-loader-api
- baseURL: http://localhost:8080/api/v1
  baseurl_source: declared
  description: Schema-generated endpoints that accept records and write embeddings to the connected vector database.
  name: Superlinked Ingestion API
  slug: superlinked-ingestion-api
- baseURL: http://localhost:8080/api/v1
  baseurl_source: declared
  description: Schema-generated endpoints that run registered queries against the connected vector database.
  name: Superlinked Query API
  slug: superlinked-query-api
artifact_total: 17
collections:
- collection_type: open
  name: Superlinked Server Data Loader API
  slug: open-superlinked-data-loader-api
- collection_type: open
  name: Superlinked Server Data Loader Ingestion API
  slug: open-superlinked-ingestion-api
- collection_type: open
  name: Superlinked Server Data Loader Query API
  slug: open-superlinked-query-api
- collection_type: open
  name: Superlinked Server API
  slug: open-superlinked
common:
- group: commercial
  href: https://artifacts.apis.io/superlinked/plans/superlinked-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superlinked-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/superlinked/rate-limits/superlinked-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/superlinked-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/superlinked/finops/superlinked-finops.yml
  title: ''
  type: FinOps
  url: finops/superlinked-finops.yml
- group: company
  title: ''
  type: Website
  url: https://superlinked.com
- group: agent
  href: https://artifacts.apis.io/superlinked/agentic-access/superlinked-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/superlinked-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/superlinked/security/superlinked-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/superlinked-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/superlinked/security/superlinked-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superlinked-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/superlinked/authentication/superlinked-authentication.yml
  title: ''
  type: Authentication
  url: authentication/superlinked-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://superlinked.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/superlinked/sie
created: '2026-06-20'
description: Superlinked is an open-source Python framework for building vector-compute pipelines that encode structured and unstructured data into multi-modal embeddings for retrieval, recommendations, RAG, and analytics. When deployed via the Superlinked Server, the framework auto-generates a REST API - ingestion and query endpoints derived directly from your schema, index, and query definitions - and connects to external vector databases. A managed Superlinked Cloud is available in early access.
finops:
- has_sources: true
  method: generated
  name: Superlinked Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: superlinked-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/superlinked.png
layout: provider
modified: '2026-09-16'
name: Superlinked
nav: Providers
network: true
overview: 'Superlinked publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Data Loader API, Ingestion API, Query API, and 2 more. Tagged areas include Vectors, Embeddings, Vector Search, Retrieval, and Recommendations.


  The Superlinked catalog on APIs.io includes 1 Spectral governance ruleset.


  Superlinked''s developer surface includes authentication, engineering blog, and 8 more developer resources.'
plans:
- name: Superlinked Plans Pricing
  plan_count: 2
  slug: superlinked-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 4
  name: Superlinked Rate Limits
  slug: superlinked-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Superlinked API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: superlinked-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.1
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 49.1
    developer_ergonomics: 36.5
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/superlinked/superlinked-2026-06-20T194718.png
security:
- kind: authentication
  name: Superlinked Authentication
  slug: superlinked-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Superlinked Domain Security
  slug: superlinked-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Superlinked Vulnerability Disclosure
  slug: superlinked-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: superlinked
tags:
- Vectors
- Embeddings
- Vector Search
- Retrieval
- Recommendations
- RAG
website: https://superlinked.com
---
