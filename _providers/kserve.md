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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: KServe Agentic Access
  operation_count: 10
  slug: kserve-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- description: KServe's standardized model inference protocol for serving predictions across multiple ML frameworks on Kubernetes.
  name: KServe Inference API
  slug: inference-api
- baseURL_template: http://{host}
  baseurl_source: spec_template
  description: The Health API from KServe — 2 operation(s) for health.
  name: KServe Health API
  slug: kserve-health-api
- baseURL_template: http://{host}
  baseurl_source: spec_template
  description: The KServe Inference Protocol API from KServe — 1 operation(s) for kserve inference protocol.
  name: KServe Inference Protocol API
  slug: kserve-kserve-inference-protocol-api
- baseURL_template: http://{host}
  baseurl_source: spec_template
  description: The Models API from KServe — 7 operation(s) for models.
  name: KServe Models API
  slug: kserve-models-api
artifact_total: 14
collections:
- collection_type: open
  name: KServe Inference Protocol Health API
  slug: open-kserve-health-api
- collection_type: open
  name: Health KServe Inference Protocol API
  slug: open-kserve-kserve-inference-protocol-api
- collection_type: open
  name: KServe Inference Protocol Health Models API
  slug: open-kserve-models-api
- collection_type: open
  name: KServe Inference Protocol
  slug: open-kserve
common:
- group: commercial
  href: https://artifacts.apis.io/kserve/plans/kserve-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kserve-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kserve/rate-limits/kserve-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kserve-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kserve/finops/kserve-finops.yml
  title: ''
  type: FinOps
  url: finops/kserve-finops.yml
- group: other
  href: https://artifacts.apis.io/kserve/capabilities/kserve-capability-edges.yml
  title: KServe Business Capability Map
  type: CapabilityMap
  url: capabilities/kserve-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kserve/agentic-access/kserve-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kserve-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kserve/authentication/kserve-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kserve-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kserve-project
- group: company
  title: ''
  type: Website
  url: https://kserve.github.io/website/
- group: docs
  title: ''
  type: Documentation
  url: https://kserve.github.io/website/latest/
- group: start
  title: ''
  type: GettingStarted
  url: https://kserve.github.io/website/latest/get_started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kserve/kserve
- group: company
  title: ''
  type: Blog
  url: https://kserve.github.io/website/blog/atom.xml
created: '2025-01-01'
description: KServe is a standard model inference platform on Kubernetes, built for highly scalable use cases. It provides performant, standardized inference protocol across ML frameworks including TensorFlow, PyTorch, scikit-learn, XGBoost, and more.
finops:
- has_sources: false
  method: generated
  name: KServe Finops
  primary_unit: request
  service_category: API
  slug: kserve-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kserve.png
layout: provider
modified: '2026-09-16'
name: KServe
nav: Providers
network: true
overview: 'KServe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Health API, Inference Protocol API, Models API, and 1 more. Tagged areas include Inference, Kubernetes, Machine Learning, MLOps, and Model Serving.


  The KServe catalog on APIs.io includes 1 Spectral governance ruleset.


  KServe''s developer surface includes authentication, documentation, getting-started guide, engineering blog, and 8 more developer resources.'
plans:
- name: KServe Plans Pricing
  plan_count: 3
  slug: kserve-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: KServe Rate Limits
  slug: kserve-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: KServe API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: kserve-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.9
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 46.0
    developer_ergonomics: 41.9
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 27.9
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
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kserve/kserve-2026-06-20T184201.png
security:
- kind: authentication
  name: KServe Authentication
  slug: kserve-authentication
  summary_line: http · 1 scheme
slug: kserve
tags:
- Inference
- Kubernetes
- Machine Learning
- MLOps
- Model Serving
website: https://kserve.github.io/website/
---
