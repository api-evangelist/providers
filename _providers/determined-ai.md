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
- acting_count: 2
  human_in_the_loop: 0
  name: Determined AI Agentic Access
  operation_count: 10
  slug: determined-ai-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- baseURL: https://master.example.com
  baseurl_source: spec
  description: Log in to and out of the cluster
  name: Determined AI Authentication API
  slug: determined-ai-authentication-api
- baseURL: https://master.example.com
  baseurl_source: spec
  description: Manage checkpoints
  name: Determined AI Checkpoints API
  slug: determined-ai-checkpoints-api
- baseURL: https://master.example.com
  baseurl_source: spec
  description: Manage cluster components
  name: Determined AI Cluster API
  slug: determined-ai-cluster-api
- baseURL: https://master.example.com
  baseurl_source: spec
  description: Manage experiments
  name: Determined AI Experiments API
  slug: determined-ai-experiments-api
- baseURL: https://master.example.com
  baseurl_source: spec
  description: Manage models
  name: Determined AI Models API
  slug: determined-ai-models-api
- baseURL: https://master.example.com
  baseurl_source: spec
  description: Manage templates
  name: Determined AI Templates API
  slug: determined-ai-templates-api
- baseURL: https://master.example.com
  baseurl_source: spec
  description: Manage tokens
  name: Determined AI Tokens API
  slug: determined-ai-tokens-api
- baseURL: https://master.example.com
  baseurl_source: spec
  description: Manage users
  name: Determined AI Users API
  slug: determined-ai-users-api
artifact_total: 24
collections:
- collection_type: open
  name: Determined AI REST Authentication API
  slug: open-determined-ai-authentication-api
- collection_type: open
  name: Determined AI REST Authentication Checkpoints API
  slug: open-determined-ai-checkpoints-api
- collection_type: open
  name: Determined AI REST Authentication Cluster API
  slug: open-determined-ai-cluster-api
- collection_type: open
  name: Determined AI REST Authentication Experiments API
  slug: open-determined-ai-experiments-api
- collection_type: open
  name: Determined AI REST Authentication Models API
  slug: open-determined-ai-models-api
- collection_type: open
  name: Determined AI REST Authentication Templates API
  slug: open-determined-ai-templates-api
- collection_type: open
  name: Determined AI REST Authentication Tokens API
  slug: open-determined-ai-tokens-api
- collection_type: open
  name: Determined AI REST Authentication Users API
  slug: open-determined-ai-users-api
- collection_type: open
  name: Determined AI REST API
  slug: open-determined-ai
common:
- group: commercial
  href: https://artifacts.apis.io/determined-ai/plans/determined-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/determined-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/determined-ai/rate-limits/determined-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/determined-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/determined-ai/finops/determined-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/determined-ai-finops.yml
- group: other
  href: https://artifacts.apis.io/determined-ai/capabilities/determined-ai-capability-edges.yml
  title: Determined AI Business Capability Map
  type: CapabilityMap
  url: capabilities/determined-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/determined-ai/agentic-access/determined-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/determined-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/determined-ai/security/determined-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/determined-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/determined-ai/authentication/determined-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/determined-ai-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/determined-ai
- group: company
  title: ''
  type: Website
  url: https://www.determined.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.determined.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/determined-ai
- group: commercial
  title: ''
  type: License
  url: https://github.com/determined-ai/determined/blob/main/LICENSE
created: '2024-07-02'
description: Determined helps deep learning teams train models more quickly, easily share GPU resources, and effectively collaborate. Determined allows deep learning engineers to focus on building and training models at scale, without needing to worry about DevOps or writing custom code for common tasks like fault tolerance or experiment tracking. It bridges the gap between tools like TensorFlow and PyTorch for single researchers to the challenges that arise when doing deep learning at scale.
finops:
- has_sources: false
  method: generated
  name: Determined AI Finops
  primary_unit: request
  service_category: API
  slug: determined-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/determined-ai.png
layout: provider
modified: '2026-05-19'
name: Determined AI
nav: Providers
network: true
overview: 'Determined AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Checkpoints API, Cluster API, and 5 more. Tagged areas include Artificial Intelligence, Deep Learning, Machine Learning, and MLOps.


  The Determined AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Determined AI''s developer surface includes authentication, documentation, and 10 more developer resources.'
plans:
- name: Determined AI Plans Pricing
  plan_count: 3
  slug: determined-ai-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Determined AI Rate Limits
  slug: determined-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Determined AI API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: determined-ai-rules
score:
  band: emerging
  composite: 23.0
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
    base: 24.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.98
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 44.7
    developer_ergonomics: 22.1
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 23.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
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
screenshot: https://apis.io/screenshots/determined-ai/determined-ai-2026-07-25T211812.png
security:
- kind: authentication
  name: Determined AI Authentication
  slug: determined-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Determined AI Domain Security
  slug: determined-ai-domain-security
  summary_line: TLSv1.2 · DMARC
slug: determined-ai
tags:
- Artificial Intelligence
- Deep Learning
- Machine Learning
- MLOps
website: https://www.determined.ai/
---
