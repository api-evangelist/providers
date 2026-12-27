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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Mendable Agentic Access
  operation_count: 6
  slug: mendable-agentic-access
  summary_line: 6 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.mendable.ai/v1
  baseurl_source: declared
  description: Ask grounded questions over ingested content.
  name: Mendable Chat API
  slug: mendable-chat-api
- baseURL: https://api.mendable.ai/v1
  baseurl_source: declared
  description: Create conversation sessions.
  name: Mendable Conversations API
  slug: mendable-conversations-api
- baseURL: https://api.mendable.ai/v1
  baseurl_source: declared
  description: Ingest and track data sources.
  name: Mendable Ingestion API
  slug: mendable-ingestion-api
- baseURL: https://api.mendable.ai/v1
  baseurl_source: declared
  description: Rate answer messages.
  name: Mendable Ratings API
  slug: mendable-ratings-api
artifact_total: 17
collections:
- collection_type: open
  name: Mendable Chat API
  slug: open-mendable-chat-api
- collection_type: open
  name: Mendable Chat Conversations API
  slug: open-mendable-conversations-api
- collection_type: open
  name: Mendable Chat Ingestion API
  slug: open-mendable-ingestion-api
- collection_type: open
  name: Mendable Chat Ratings API
  slug: open-mendable-ratings-api
- collection_type: open
  name: Mendable API
  slug: open-mendable
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mendable.ai/pricing
- group: agent
  href: https://artifacts.apis.io/mendable/agentic-access/mendable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mendable-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mendable/security/mendable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mendable-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mendable/security/mendable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mendable-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mendable/authentication/mendable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mendable-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mendableai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mendable
- group: company
  title: ''
  type: Website
  url: https://www.mendable.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mendable.ai
- group: commercial
  href: https://artifacts.apis.io/mendable/plans/mendable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mendable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mendable/rate-limits/mendable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mendable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mendable/finops/mendable-finops.yml
  title: ''
  type: FinOps
  url: finops/mendable-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://mendable.ai/blog
- group: other
  href: https://artifacts.apis.io/mendable/compliance/mendable-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mendable-compliance.yml
created: '2026-06-20'
description: Mendable is an AI answers and enterprise search platform that lets teams ingest their documentation, websites, and knowledge sources and serve grounded, cited AI chat answers over them. Built by the Firecrawl / Mendable team, it exposes a REST API at https://api.mendable.ai/v1 for creating conversations, asking questions over ingested content with streaming, ingesting and managing data sources, and rating answers.
finops:
- has_sources: true
  method: generated
  name: Mendable Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: mendable-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mendable.png
layout: provider
modified: '2026-06-20'
name: Mendable
nav: Providers
network: true
overview: 'Mendable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Chat API, Conversations API, Ingestion API, and 1 more. Tagged areas include Artificial Intelligence, Answers, Enterprise Search, RAG, and Support.


  The Mendable catalog on APIs.io includes 1 Spectral governance ruleset.


  Mendable''s developer surface includes pricing, authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Mendable Plans Pricing
  plan_count: 2
  slug: mendable-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 4
  name: Mendable Rate Limits
  slug: mendable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Mendable API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: mendable-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.36
  coverage:
    artifact_dirs: 15
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 13.6
    contract_quality: 53.8
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 35.4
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
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mendable/mendable-2026-06-20T185156.png
security:
- kind: authentication
  name: Mendable Authentication
  slug: mendable-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Mendable Domain Security
  slug: mendable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mendable Trust Center
  slug: mendable-trust-center
  summary_line: SOC 2, GDPR
slug: mendable
tags:
- Artificial Intelligence
- Answers
- Enterprise Search
- RAG
- Support
website: https://www.mendable.ai
---
