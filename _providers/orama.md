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
    agent_skills: partial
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
  score: 21.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Orama Agentic Access
  operation_count: 8
  slug: orama-agentic-access
  summary_line: 8 operations · 7 acting
api_count: 1
apis:
- description: The open-source @orama/orama library (Apache 2.0) - a complete in-memory search engine and RAG pipeline that runs in the browser, on the server, or at the edge in under 2kb. Exposes JavaScript functio
  name: Orama Open Source Engine
  slug: oss-engine
- baseURL: https://api.askorama.ai/api/v1
  baseurl_source: declared
  description: Generate retrieval-augmented (RAG) answers over an index.
  name: Orama Answer API
  slug: orama-answer-api
- baseURL: https://api.askorama.ai/api/v1
  baseurl_source: declared
  description: Insert, update, delete, and bulk-replace documents in an index.
  name: Orama Documents API
  slug: orama-documents-api
- baseURL: https://api.askorama.ai/api/v1
  baseurl_source: declared
  description: Manage Orama Cloud index schema and deployments.
  name: Orama Indexes API
  slug: orama-indexes-api
- baseURL: https://api.askorama.ai/api/v1
  baseurl_source: declared
  description: Run full-text, vector, and hybrid search queries.
  name: Orama Search API
  slug: orama-search-api
artifact_total: 17
collections:
- collection_type: open
  name: Orama Cloud Answer API
  slug: open-orama-answer-api
- collection_type: open
  name: Orama Cloud Answer Documents API
  slug: open-orama-documents-api
- collection_type: open
  name: Orama Cloud Answer Indexes API
  slug: open-orama-indexes-api
- collection_type: open
  name: Orama Cloud Answer Search API
  slug: open-orama-search-api
- collection_type: open
  name: Orama Cloud API
  slug: open-orama
common:
- group: agent
  href: https://artifacts.apis.io/orama/agentic-access/orama-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orama-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/orama/security/orama-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orama-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/orama/authentication/orama-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orama-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oramasearch
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/askorama
- group: company
  title: ''
  type: Website
  url: https://orama.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.orama.com
- group: commercial
  href: https://artifacts.apis.io/orama/plans/orama-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orama-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/orama/rate-limits/orama-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orama-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orama/finops/orama-finops.yml
  title: ''
  type: FinOps
  url: finops/orama-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oramasearch/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oramasearch/lake-platform
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oramasearch/marketer
created: '2026-06-21'
description: Orama is an open-source, in-memory search engine and RAG pipeline (full-text, vector, and hybrid search in under 2kb) plus Orama Cloud, a hosted REST platform for managing indexes, ingesting documents, running search, and building answer (RAG) experiences. The OSS engine is a JavaScript library; Orama Cloud is the managed API and dashboard layered on top.
finops:
- has_sources: true
  method: generated
  name: Orama Finops
  primary_unit: ''
  service_category: Analytics
  slug: orama-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/orama.png
layout: provider
modified: '2026-06-21'
name: Orama
nav: Providers
network: true
overview: 'Orama publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Answer API, Documents API, Indexes API, and 2 more. Tagged areas include Search, Vector Search, RAG, Open Source, and Search as a Service.


  The Orama catalog on APIs.io includes 1 Spectral governance ruleset.


  Orama''s developer surface includes authentication, documentation, and 11 more developer resources.'
plans:
- name: Orama Plans Pricing
  plan_count: 5
  slug: orama-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 6
  name: Orama Rate Limits
  slug: orama-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Orama API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: orama-rules
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 30.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.77
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 28.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 29.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/orama/orama-2026-08-07T190826.png
security:
- kind: authentication
  name: Orama Authentication
  slug: orama-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Orama Domain Security
  slug: orama-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orama
tags:
- Search
- Vector Search
- RAG
- Open Source
- Search as a Service
website: https://orama.com
---
