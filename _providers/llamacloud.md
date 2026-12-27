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
- acting_count: 7
  human_in_the_loop: 0
  name: LlamaCloud Agentic Access
  operation_count: 19
  slug: llamacloud-agentic-access
  summary_line: 19 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.cloud.llamaindex.ai/api/v1
  baseurl_source: declared
  description: Files and pipeline documents.
  name: LlamaCloud Documents API
  slug: llamacloud-documents-api
- baseURL: https://api.cloud.llamaindex.ai/api/v1
  baseurl_source: declared
  description: LlamaExtract schema-driven structured extraction.
  name: LlamaCloud Extraction API
  slug: llamacloud-extraction-api
- baseURL: https://api.cloud.llamaindex.ai/api/v1
  baseurl_source: declared
  description: LlamaParse document parsing jobs and results.
  name: LlamaCloud Parsing API
  slug: llamacloud-parsing-api
- baseURL: https://api.cloud.llamaindex.ai/api/v1
  baseurl_source: declared
  description: Managed ingestion and indexing pipelines.
  name: LlamaCloud Pipelines API
  slug: llamacloud-pipelines-api
- baseURL: https://api.cloud.llamaindex.ai/api/v1
  baseurl_source: declared
  description: Query a managed index for relevant chunks.
  name: LlamaCloud Retrieval API
  slug: llamacloud-retrieval-api
artifact_total: 18
collections:
- collection_type: open
  name: LlamaCloud Documents API
  slug: open-llamacloud-documents-api
- collection_type: open
  name: LlamaCloud Documents Extraction API
  slug: open-llamacloud-extraction-api
- collection_type: open
  name: LlamaCloud Documents Parsing API
  slug: open-llamacloud-parsing-api
- collection_type: open
  name: LlamaCloud Documents Pipelines API
  slug: open-llamacloud-pipelines-api
- collection_type: open
  name: LlamaCloud Documents Retrieval API
  slug: open-llamacloud-retrieval-api
- collection_type: open
  name: LlamaCloud API
  slug: open-llamacloud
common:
- group: agent
  href: https://artifacts.apis.io/llamacloud/agentic-access/llamacloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/llamacloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/llamacloud/security/llamacloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llamacloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/llamacloud/authentication/llamacloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/llamacloud-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/run-llama
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/llamaindex
- group: company
  title: ''
  type: Website
  url: https://cloud.llamaindex.ai
- group: docs
  title: ''
  type: Documentation
  url: https://developers.llamaindex.ai
- group: commercial
  href: https://artifacts.apis.io/llamacloud/plans/llamacloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/llamacloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/llamacloud/rate-limits/llamacloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/llamacloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/llamacloud/finops/llamacloud-finops.yml
  title: ''
  type: FinOps
  url: finops/llamacloud-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.llamaindex.ai/blog
created: '2026-06-20'
description: LlamaCloud is the managed document parsing, extraction, indexing, and retrieval platform from LlamaIndex. It exposes REST APIs at https://api.cloud.llamaindex.ai for LlamaParse (document parsing to Markdown/JSON), managed ingestion pipelines and indexes, document management, retrieval, and LlamaExtract (schema-driven structured extraction), all secured with a Bearer API key. This is the hosted cloud platform, distinct from the open-source LlamaIndex framework.
finops:
- has_sources: true
  method: generated
  name: LlamaCloud Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: llamacloud-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/llamacloud.png
layout: provider
modified: '2026-06-20'
name: LlamaCloud
nav: Providers
network: true
overview: 'LlamaCloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Documents API, Extraction API, Parsing API, and 2 more. Tagged areas include Artificial Intelligence, Document Parsing, Extraction, Indexing, and Retrieval.


  The LlamaCloud catalog on APIs.io includes 1 Spectral governance ruleset.


  LlamaCloud''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: LlamaCloud Plans Pricing
  plan_count: 5
  slug: llamacloud-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: LlamaCloud Rate Limits
  slug: llamacloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: LlamaCloud API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: llamacloud-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 30.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.65
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.9
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 30.7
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
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/llamacloud/llamacloud-2026-06-20T184622.png
security:
- kind: authentication
  name: LlamaCloud Authentication
  slug: llamacloud-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LlamaCloud Domain Security
  slug: llamacloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: llamacloud
tags:
- Artificial Intelligence
- Document Parsing
- Extraction
- Indexing
- Retrieval
- RAG
website: https://cloud.llamaindex.ai
---
