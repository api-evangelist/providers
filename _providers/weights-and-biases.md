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
    consent_identity: signal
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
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
  score: 29.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Weights & Biases Agentic Access
  operation_count: 29
  slug: weights-and-biases-agentic-access
  summary_line: 29 operations · 27 acting
api_count: 1
apis:
- description: The W&B Public API is a GraphQL endpoint at `https://api.wandb.ai/graphql`. It backs the Python `wandb.Api()` SDK and exposes runs, projects, sweeps, artifacts, reports, registries, and automations. A
  name: W&B GraphQL API
  slug: wandb-graphql-api
- description: The wandb client uses an HTTP file/import endpoint to push run metrics, system stats, and artifacts. Generally accessed through the SDK rather than directly.
  name: W&B Import API (HTTP)
  slug: wandb-import-api
- baseURL: https://api.wandb.ai/graphql
  baseurl_source: declared
  description: The Calls API from Weights & Biases — 8 operation(s) for calls.
  name: Weights & Biases Calls API
  slug: weights-and-biases-calls-api
- baseURL: https://api.wandb.ai/graphql
  baseurl_source: declared
  description: The Costs API from Weights & Biases — 3 operation(s) for costs.
  name: Weights & Biases Costs API
  slug: weights-and-biases-costs-api
- baseURL: https://api.wandb.ai/graphql
  baseurl_source: declared
  description: The Feedback API from Weights & Biases — 4 operation(s) for feedback.
  name: Weights & Biases Feedback API
  slug: weights-and-biases-feedback-api
- baseURL: https://api.wandb.ai/graphql
  baseurl_source: declared
  description: The Files API from Weights & Biases — 2 operation(s) for files.
  name: Weights & Biases Files API
  slug: weights-and-biases-files-api
- baseURL: https://api.wandb.ai/graphql
  baseurl_source: declared
  description: The Objects API from Weights & Biases — 4 operation(s) for objects.
  name: Weights & Biases Objects API
  slug: weights-and-biases-objects-api
- baseURL: https://api.wandb.ai/graphql
  baseurl_source: declared
  description: The Refs API from Weights & Biases — 1 operation(s) for refs.
  name: Weights & Biases Refs API
  slug: weights-and-biases-refs-api
- baseURL: https://api.wandb.ai/graphql
  baseurl_source: declared
  conformant_ops: 1
  description: The Service API from Weights & Biases — 2 operation(s) for service.
  name: Weights & Biases Service API
  slug: weights-and-biases-service-api
- baseURL: https://api.wandb.ai/graphql
  baseurl_source: declared
  description: The Table API from Weights & Biases — 1 operation(s) for table.
  name: Weights & Biases Table API
  slug: weights-and-biases-table-api
- baseURL: https://api.wandb.ai/graphql
  baseurl_source: declared
  description: The Tables API from Weights & Biases — 4 operation(s) for tables.
  name: Weights & Biases Tables API
  slug: weights-and-biases-tables-api
artifact_total: 31
collections:
- collection_type: open
  name: Fast Calls API
  slug: open-weights-and-biases-calls-api
- collection_type: open
  name: Fast Calls Costs API
  slug: open-weights-and-biases-costs-api
- collection_type: open
  name: Fast Calls Feedback API
  slug: open-weights-and-biases-feedback-api
- collection_type: open
  name: Fast Calls Files API
  slug: open-weights-and-biases-files-api
- collection_type: open
  name: Fast Calls Objects API
  slug: open-weights-and-biases-objects-api
- collection_type: open
  name: Fast Calls Refs API
  slug: open-weights-and-biases-refs-api
- collection_type: open
  name: Fast Calls Service API
  slug: open-weights-and-biases-service-api
- collection_type: open
  name: Fast Calls Table API
  slug: open-weights-and-biases-table-api
- collection_type: open
  name: Fast Calls Tables API
  slug: open-weights-and-biases-tables-api
- collection_type: open
  name: FastAPI
  slug: open-weights-and-biases
common:
- group: other
  href: https://artifacts.apis.io/weights-and-biases/capabilities/weights-and-biases-capability-edges.yml
  title: Weights & Biases Business Capability Map
  type: CapabilityMap
  url: capabilities/weights-and-biases-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/wandb/wandb/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/wandb/wandb/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/wandb/wandb/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/wandb/wandb/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/wandb/wandb/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/wandb/wandb/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/weights-and-biases/agentic-access/weights-and-biases-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weights-and-biases-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/weights-and-biases/security/weights-and-biases-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/weights-and-biases-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/weights-and-biases/security/weights-and-biases-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weights-and-biases-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/weights-and-biases/authentication/weights-and-biases-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weights-and-biases-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://wandb.ai/
- group: start
  title: ''
  type: Portal
  url: https://docs.wandb.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://wandb.ai/site/pricing
- group: build
  title: wandb client
  type: SourceCode
  url: https://github.com/wandb/wandb
- group: commercial
  href: https://artifacts.apis.io/weights-and-biases/plans/weights-and-biases-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weights-and-biases-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/weights-and-biases/rate-limits/weights-and-biases-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/weights-and-biases-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/weights-and-biases/finops/weights-and-biases-finops.yml
  title: ''
  type: FinOps
  url: finops/weights-and-biases-finops.yml
- group: commercial
  href: https://artifacts.apis.io/weights-and-biases/data-license/weights-and-biases-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/weights-and-biases-data-license.yml
created: '2026-05-08'
description: Weights & Biases is the ML developer platform for experiment tracking, model registry, artifact management, sweeps, reports, and (Weave) GenAI evaluation. The W&B API is primarily a GraphQL endpoint, surfaced through a Python `wandb.Api` SDK.
finops:
- has_sources: true
  method: derived
  name: Weights & Biases Finops
  primary_unit: subscription
  service_category: ''
  slug: weights-and-biases-finops
  template: false
graphqls:
- description: The W&B Public API is a GraphQL endpoint at `https://api.wandb.ai/graphql`. It backs the Python `wandb.Api()` SDK and exposes runs, projects, sweeps, artifacts, reports, registries, and automations. A
  name: Weights & Biases GraphQL API
  slug: weights-and-biases-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/weights-and-biases.png
layout: provider
modified: '2026-05-08'
name: Weights & Biases
nav: Providers
network: true
overview: 'Weights & Biases publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Calls API, Costs API, Feedback API, and 8 more. Tagged areas include Machine Learning, MLOps, Experiment Tracking, Model Registry, and Generative AI.


  The Weights & Biases catalog on APIs.io includes 1 Spectral governance ruleset.


  Weights & Biases'' developer surface includes authentication, developer portal, pricing, and 16 more developer resources.'
plans:
- name: Weights & Biases Plans Pricing
  plan_count: 4
  slug: weights-and-biases-plans-pricing
- name: Weights & Biases Price Estimates
  plan_count: 0
  slug: weights-and-biases-price-estimates
random_paper: 31
rate_limits:
- limit_count: 1
  name: Weights & Biases Rate Limits
  slug: weights-and-biases-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Weights & Biases API Rules
  rule_count: 51
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 4
  slug: weights-and-biases-rules
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.11
      facet: regulatory
      mean: 17.9
      score: 18.6
      weight: 0.15
    - against: base
      contribution: 4.65
      facet: open_source
      score: 88.5
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.08
  coverage:
    artifact_dirs: 22
    catalog_earned: 58.5
    catalog_earned_first_party: 12.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 42.6
    contract_governance: 13.6
    contract_quality: 54.0
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 88.5
  previous_composite: 46.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/weights-and-biases/weights-and-biases-2026-06-20T201349.png
security:
- kind: authentication
  name: Weights & Biases Authentication
  slug: weights-and-biases-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Weights & Biases Domain Security
  slug: weights-and-biases-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Weights & Biases Vulnerability Disclosure
  slug: weights-and-biases-vulnerability-disclosure
  summary_line: no policy recorded
slug: weights-and-biases
tags:
- Machine Learning
- MLOps
- Experiment Tracking
- Model Registry
- Generative AI
website: https://wandb.ai/
---
