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
  band: agent-ready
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
    markdown_negotiation: true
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
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Athina AI Agentic Access
  operation_count: 18
  slug: athina-agentic-access
  summary_line: 18 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.athina.ai/api/v1
  baseurl_source: declared
  description: Create and manage datasets used for evals and experiments.
  name: Athina AI Datasets API
  slug: athina-datasets-api
- baseURL: https://api.athina.ai/api/v1
  baseurl_source: declared
  description: Run evaluations against datasets and logged inferences.
  name: Athina AI Evaluations API
  slug: athina-evaluations-api
- baseURL: https://api.athina.ai/api/v1
  baseurl_source: declared
  description: Log LLM inferences and prompt runs.
  name: Athina AI Logging API
  slug: athina-logging-api
- baseURL: https://api.athina.ai/api/v1
  baseurl_source: declared
  description: Create, version, fetch, and run prompt templates.
  name: Athina AI Prompts API
  slug: athina-prompts-api
- baseURL: https://api.athina.ai/api/v1
  baseurl_source: declared
  description: Create and manage traces and spans.
  name: Athina AI Tracing API
  slug: athina-tracing-api
artifact_total: 18
collections:
- collection_type: open
  name: Athina AI Datasets API
  slug: open-athina-datasets-api
- collection_type: open
  name: Athina AI Datasets Evaluations API
  slug: open-athina-evaluations-api
- collection_type: open
  name: Athina AI Datasets Logging API
  slug: open-athina-logging-api
- collection_type: open
  name: Athina AI Datasets Prompts API
  slug: open-athina-prompts-api
- collection_type: open
  name: Athina AI Datasets Tracing API
  slug: open-athina-tracing-api
- collection_type: open
  name: Athina AI API
  slug: open-athina
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.athina.ai/_feather/rss.xml
- group: other
  href: https://artifacts.apis.io/athina/capabilities/athina-capability-edges.yml
  title: Athina AI Business Capability Map
  type: CapabilityMap
  url: capabilities/athina-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/athina/agentic-access/athina-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/athina-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/athina/security/athina-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/athina-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/athina/authentication/athina-authentication.yml
  title: ''
  type: Authentication
  url: authentication/athina-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/athina-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/athina-ai
- group: company
  title: ''
  type: Website
  url: https://www.athina.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.athina.ai
- group: commercial
  href: https://artifacts.apis.io/athina/plans/athina-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/athina-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/athina/rate-limits/athina-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/athina-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/athina/finops/athina-finops.yml
  title: ''
  type: FinOps
  url: finops/athina-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.athina.ai/rss.xml
created: '2026-06-20'
description: Athina AI is an LLM monitoring, evaluation, and experimentation platform for building production-grade AI applications. Its REST API lets teams log inferences and traces, manage datasets, run 50+ preset and custom evaluations, version and run prompt templates, and collaborate on experiments across the full LLM development lifecycle.
finops:
- has_sources: true
  method: generated
  name: Athina AI Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: athina-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/athina.png
layout: provider
modified: '2026-10-06'
name: Athina AI
nav: Providers
network: true
overview: 'Athina AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Datasets API, Evaluations API, Logging API, and 2 more. Tagged areas include Artificial Intelligence, LLM, Observability, Evaluation, and Monitoring.


  The Athina AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Athina AI''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Athina AI Plans Pricing
  plan_count: 3
  slug: athina-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 4
  name: Athina AI Rate Limits
  slug: athina-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Athina AI API Rules
  rule_count: 68
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 1
  slug: athina-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.98
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.7
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 30.0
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
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/athina/athina-2026-06-20T172520.png
security:
- kind: authentication
  name: Athina AI Authentication
  slug: athina-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Athina AI Domain Security
  slug: athina-domain-security
  summary_line: TLSv1.3 · HSTS
slug: athina
tags:
- Artificial Intelligence
- LLM
- Observability
- Evaluation
- Monitoring
website: https://www.athina.ai
---
