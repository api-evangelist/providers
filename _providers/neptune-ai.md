---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Neptune REST API backs the Neptune Python client. It exposes runs, projects, fields, and metadata logging. Authentication uses an API token from the user profile.
  name: Neptune.ai REST API
  slug: neptune-rest-api
- description: Neptune Scale is the higher-throughput logging surface designed for foundation model training jobs. Same API-token authentication; SDK support in `neptune-scale`.
  name: Neptune Scale API (foundation-model tier)
  slug: neptune-scale-api
artifact_total: 6
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/neptune-ai/neptune-client/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/neptune-ai/neptune-client/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/neptune-ai/neptune-client/blob/master/.github/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/neptune-ai/neptune-client/blob/master/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/neptune-ai/neptune-client/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/neptune-ai/security/neptune-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neptune-ai-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/neptuneai
- group: company
  title: ''
  type: Website
  url: https://neptune.ai/
- group: other
  title: ''
  type: Acquisition
  url: https://openai.com/index/openai-to-acquire-neptune/
- group: build
  title: neptune client
  type: SourceCode
  url: https://github.com/neptune-ai/neptune-client
- group: commercial
  href: https://artifacts.apis.io/neptune-ai/plans/neptune-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neptune-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/neptune-ai/rate-limits/neptune-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/neptune-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/neptune-ai/finops/neptune-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/neptune-ai-finops.yml
- group: commercial
  href: https://artifacts.apis.io/neptune-ai/terms/neptune-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neptune-ai-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/neptune-ai/data-license/neptune-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/neptune-ai-data-license.yml
created: '2026-05-08'
description: Neptune.ai is an experiment tracker for ML and foundation-model training. As of 2025, Neptune.ai is being acquired by OpenAI and the public pricing page redirects to the OpenAI announcement. Customers continue to use the Neptune Python client and REST API during the transition.
finops:
- has_sources: true
  method: generated
  name: Neptune.ai Finops
  primary_unit: ''
  service_category: ML
  slug: neptune-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/neptune-ai.png
layout: provider
modified: '2026-05-08'
name: Neptune.ai
nav: Providers
network: true
overview: Neptune.ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Machine Learning, MLOps, Experiment Tracking, Foundation Models, and Acquired.
plans:
- name: Neptune.ai Plans Pricing
  plan_count: 1
  slug: neptune-ai-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Neptune.ai Rate Limits
  slug: neptune-ai-rate-limits
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 17.9
      score: 8.3
      weight: 0.15
    - against: base
      contribution: 2.46
      facet: open_source
      score: 40.0
      weight: 0.1
    base: 15.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 40.0
  previous_composite: 16.4
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/neptune-ai/neptune-ai-2026-06-20T190137.png
security:
- kind: domain-security
  name: Neptune.ai Domain Security
  slug: neptune-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neptune-ai
tags:
- Machine Learning
- MLOps
- Experiment Tracking
- Foundation Models
- Acquired
website: https://neptune.ai/
---
