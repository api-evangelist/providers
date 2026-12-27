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
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Ragie Agentic Access
  operation_count: 38
  slug: ragie-ai-agentic-access
  summary_line: 38 operations · 21 acting
api_count: 1
apis:
- baseURL: https://api.ragie.ai
  baseurl_source: declared
  description: The Connections API from Ragie — 8 operation(s) for connections.
  name: Ragie Connections API
  slug: ragie-ai-connections-api
- baseURL: https://api.ragie.ai
  baseurl_source: declared
  description: The Documents API from Ragie — 10 operation(s) for documents.
  name: Ragie Documents API
  slug: ragie-ai-documents-api
- baseURL: https://api.ragie.ai
  baseurl_source: declared
  description: The Entities API from Ragie — 4 operation(s) for entities.
  name: Ragie Entities API
  slug: ragie-ai-entities-api
- baseURL: https://api.ragie.ai
  baseurl_source: declared
  description: The Partitions API from Ragie — 3 operation(s) for partitions.
  name: Ragie Partitions API
  slug: ragie-ai-partitions-api
- baseURL: https://api.ragie.ai
  baseurl_source: declared
  description: The Retrievals API from Ragie — 2 operation(s) for retrievals.
  name: Ragie Retrievals API
  slug: ragie-ai-retrievals-api
artifact_total: 19
collections:
- collection_type: open
  name: Ragie Connections API
  slug: open-ragie-ai-connections-api
- collection_type: open
  name: Ragie Connections Documents API
  slug: open-ragie-ai-documents-api
- collection_type: open
  name: Ragie Connections Entities API
  slug: open-ragie-ai-entities-api
- collection_type: open
  name: Ragie Connections Partitions API
  slug: open-ragie-ai-partitions-api
- collection_type: open
  name: Ragie Connections Retrievals API
  slug: open-ragie-ai-retrievals-api
- collection_type: open
  name: Ragie API
  slug: open-ragie-ai
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ragie.ai/pricing
- group: agent
  href: https://artifacts.apis.io/ragie-ai/agentic-access/ragie-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ragie-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ragie-ai/security/ragie-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ragie-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ragie-ai/security/ragie-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ragie-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ragie-ai/authentication/ragie-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ragie-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ragieai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ragie
- group: company
  title: ''
  type: Website
  url: https://www.ragie.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ragie.ai
- group: commercial
  href: https://artifacts.apis.io/ragie-ai/plans/ragie-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ragie-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ragie-ai/rate-limits/ragie-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ragie-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ragie-ai/finops/ragie-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/ragie-ai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.ragie.ai/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ragieai/skills
created: '2026-06-20'
description: Ragie is a fully-managed Retrieval-Augmented Generation (RAG) as-a-service platform. Its REST API ingests documents (file upload, raw, or from URL), processes them into searchable chunks, and serves low-latency semantic retrieval, agentic responses, entity extraction, and managed data connectors to sources like Google Drive, Notion, and Confluence.
finops:
- has_sources: true
  method: generated
  name: Ragie Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: ragie-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ragie-ai.png
layout: provider
modified: '2026-06-20'
name: Ragie
nav: Providers
network: true
overview: 'Ragie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Connections API, Documents API, Entities API, and 2 more. Tagged areas include Artificial Intelligence, RAG, Retrieval, Vector Search, and Document Ingestion.


  The Ragie catalog on APIs.io includes 1 Spectral governance ruleset.


  Ragie''s developer surface includes pricing, authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Ragie Plans Pricing
  plan_count: 5
  slug: ragie-ai-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Ragie Rate Limits
  slug: ragie-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Ragie API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 4
  slug: ragie-ai-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.9
  coverage:
    artifact_dirs: 16
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 55.2
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 37.9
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
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ragie-ai/ragie-ai-2026-06-20T192529.png
security:
- kind: authentication
  name: Ragie Authentication
  slug: ragie-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ragie Domain Security
  slug: ragie-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ragie Vulnerability Disclosure
  slug: ragie-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ragie-ai
tags:
- Artificial Intelligence
- RAG
- Retrieval
- Vector Search
- Document Ingestion
website: https://www.ragie.ai
---
