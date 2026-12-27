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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 21.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: UpTrain Agentic Access
  operation_count: 11
  slug: uptrain-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 1
apis:
- baseURL: https://demo.uptrain.ai/api/public
  baseurl_source: declared
  description: The Auth API from UpTrain — 1 operation(s) for auth.
  name: UpTrain Auth API
  slug: uptrain-auth-api
- baseURL: https://demo.uptrain.ai/api/public
  baseurl_source: declared
  description: The Checksets API from UpTrain — 1 operation(s) for checksets.
  name: UpTrain Checksets API
  slug: uptrain-checksets-api
- baseURL: https://demo.uptrain.ai/api/public
  baseurl_source: declared
  description: The Datasets API from UpTrain — 1 operation(s) for datasets.
  name: UpTrain Datasets API
  slug: uptrain-datasets-api
- baseURL: https://demo.uptrain.ai/api/public
  baseurl_source: declared
  description: The Evaluation API from UpTrain — 3 operation(s) for evaluation.
  name: UpTrain Evaluation API
  slug: uptrain-evaluation-api
- baseURL: https://demo.uptrain.ai/api/public
  baseurl_source: declared
  description: The Root Cause Analysis API from UpTrain — 1 operation(s) for root cause analysis.
  name: UpTrain Root Cause Analysis API
  slug: uptrain-root-cause-analysis-api
- baseURL: https://demo.uptrain.ai/api/public
  baseurl_source: declared
  description: The Runs API from UpTrain — 3 operation(s) for runs.
  name: UpTrain Runs API
  slug: uptrain-runs-api
artifact_total: 20
collections:
- collection_type: open
  name: UpTrain Managed Evaluation Auth API
  slug: open-uptrain-auth-api
- collection_type: open
  name: UpTrain Managed Evaluation Auth Checksets API
  slug: open-uptrain-checksets-api
- collection_type: open
  name: UpTrain Managed Evaluation Auth Datasets API
  slug: open-uptrain-datasets-api
- collection_type: open
  name: UpTrain Managed Auth Evaluation API
  slug: open-uptrain-evaluation-api
- collection_type: open
  name: UpTrain Managed Evaluation Auth Root Cause Analysis API
  slug: open-uptrain-root-cause-analysis-api
- collection_type: open
  name: UpTrain Managed Evaluation Auth Runs API
  slug: open-uptrain-runs-api
- collection_type: open
  name: UpTrain Managed Evaluation API
  slug: open-uptrain
common:
- group: company
  title: ''
  type: Blog
  url: https://uptrain.ai/blog
- group: other
  href: https://artifacts.apis.io/uptrain/capabilities/uptrain-capability-edges.yml
  title: UpTrain Business Capability Map
  type: CapabilityMap
  url: capabilities/uptrain-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/uptrain/agentic-access/uptrain-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uptrain-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uptrain/security/uptrain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uptrain-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uptrain/authentication/uptrain-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uptrain-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uptrain-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uptrain-ai
- group: company
  title: ''
  type: Website
  url: https://uptrain.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.uptrain.ai/
- group: commercial
  href: https://artifacts.apis.io/uptrain/plans/uptrain-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uptrain-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uptrain/rate-limits/uptrain-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uptrain-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uptrain/finops/uptrain-finops.yml
  title: ''
  type: FinOps
  url: finops/uptrain-finops.yml
created: '2026-06-20'
description: UpTrain is an open-source (Apache-2.0) unified platform to evaluate and improve generative AI and LLM applications. It ships a Python framework plus a managed evaluation API that grades responses against 20+ preconfigured checks - context relevance, factual accuracy, response completeness, hallucination, tonality, prompt injection and more - and performs root cause analysis on failure cases.
finops:
- has_sources: true
  method: generated
  name: UpTrain Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: uptrain-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uptrain.png
layout: provider
modified: '2026-10-06'
name: UpTrain
nav: Providers
network: true
overview: 'UpTrain publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Auth API, Checksets API, Datasets API, and 3 more. Tagged areas include Artificial Intelligence, LLM, Evaluation, LLM Evaluation, and Observability.


  The UpTrain catalog on APIs.io includes 1 Spectral governance ruleset.


  UpTrain''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: UpTrain Plans Pricing
  plan_count: 2
  slug: uptrain-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: UpTrain Rate Limits
  slug: uptrain-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: UpTrain API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: uptrain-rules
score:
  band: thin
  composite: 27.8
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
    base: 29.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.84
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 53.4
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 27.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
screenshot: https://apis.io/screenshots/uptrain/uptrain-2026-06-20T200550.png
security:
- kind: authentication
  name: UpTrain Authentication
  slug: uptrain-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: UpTrain Domain Security
  slug: uptrain-domain-security
  summary_line: TLSv1.3 · HSTS
slug: uptrain
tags:
- Artificial Intelligence
- LLM
- Evaluation
- LLM Evaluation
- Observability
- Open Source
website: https://uptrain.ai/
---
