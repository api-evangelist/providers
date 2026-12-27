---
access_model:
  confidence: high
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
  - rate-limits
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: PromptLayer Agentic Access
  operation_count: 16
  slug: promptlayer-agentic-access
  summary_line: 16 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.promptlayer.com
  baseurl_source: declared
  description: Create, run, and score evaluation reports against datasets.
  name: PromptLayer Evaluations & Datasets API
  slug: promptlayer-evaluations-datasets-api
- baseURL: https://api.promptlayer.com
  baseurl_source: declared
  description: Log and track LLM requests, scores, and metadata.
  name: PromptLayer Logging & Tracking API
  slug: promptlayer-logging-tracking-api
- baseURL: https://api.promptlayer.com
  baseurl_source: declared
  description: Retrieve and publish versioned prompt templates.
  name: PromptLayer Prompt Registry API
  slug: promptlayer-prompt-registry-api
- baseURL: https://api.promptlayer.com
  baseurl_source: declared
  description: Ingest spans and manage traces for LLM observability.
  name: PromptLayer Spans & Traces API
  slug: promptlayer-spans-traces-api
artifact_total: 16
collections:
- collection_type: open
  name: PromptLayer Evaluations & Datasets API
  slug: open-promptlayer-evaluations-datasets-api
- collection_type: open
  name: PromptLayer Evaluations & Datasets Logging & Tracking API
  slug: open-promptlayer-logging-tracking-api
- collection_type: open
  name: PromptLayer Evaluations & Datasets Prompt Registry API
  slug: open-promptlayer-prompt-registry-api
- collection_type: open
  name: PromptLayer Evaluations & Datasets Spans & Traces API
  slug: open-promptlayer-spans-traces-api
- collection_type: open
  name: PromptLayer API
  slug: open-promptlayer
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.promptlayer.com/pricing/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.promptlayer.com/rss/
- group: agent
  href: https://artifacts.apis.io/promptlayer/agentic-access/promptlayer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/promptlayer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/promptlayer/security/promptlayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptlayer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/promptlayer/authentication/promptlayer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/promptlayer-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MagnivOrg
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/promptlayer
- group: company
  title: ''
  type: Website
  url: https://www.promptlayer.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.promptlayer.com
- group: commercial
  href: https://artifacts.apis.io/promptlayer/plans/promptlayer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/promptlayer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/promptlayer/rate-limits/promptlayer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/promptlayer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/promptlayer/finops/promptlayer-finops.yml
  title: ''
  type: FinOps
  url: finops/promptlayer-finops.yml
created: '2026-06-20'
description: PromptLayer is a prompt engineering, prompt management, and LLM observability platform. Its REST API logs and tracks LLM requests, manages a versioned prompt registry with release labels, ingests OpenTelemetry-style spans and traces, and runs evaluations and datasets so teams can monitor, debug, and improve their LLM applications.
finops:
- has_sources: true
  method: generated
  name: PromptLayer Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: promptlayer-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/promptlayer.png
layout: provider
modified: '2026-10-06'
name: PromptLayer
nav: Providers
network: true
overview: 'PromptLayer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Evaluations & Datasets API, Logging & Tracking API, Prompt Registry API, and 1 more. Tagged areas include Artificial Intelligence, LLM, Prompt Engineering, Prompt Management, and Observability.


  The PromptLayer catalog on APIs.io includes 1 Spectral governance ruleset.


  PromptLayer''s developer surface includes pricing, authentication, documentation, and 9 more developer resources.'
plans:
- name: PromptLayer Plans Pricing
  plan_count: 4
  slug: promptlayer-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: PromptLayer Rate Limits
  slug: promptlayer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: PromptLayer API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 4
    warn: 1
  slug: promptlayer-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 38.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.4
  coverage:
    artifact_dirs: 16
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 29.1
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 39.4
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
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/promptlayer/promptlayer-2026-06-20T192157.png
security:
- kind: authentication
  name: PromptLayer Authentication
  slug: promptlayer-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PromptLayer Domain Security
  slug: promptlayer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: promptlayer
tags:
- Artificial Intelligence
- LLM
- Prompt Engineering
- Prompt Management
- Observability
- Evaluation
website: https://www.promptlayer.com
---
