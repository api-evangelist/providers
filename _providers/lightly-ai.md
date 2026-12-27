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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Lightly Agentic Access
  operation_count: 31
  slug: lightly-ai-agentic-access
  summary_line: 31 operations · 11 acting
api_count: 1
apis:
- description: The open-source (Apache-2.0) lightly Python library for self-supervised representation learning on images (SimCLR, MoCo, DINO, BYOL, and more). It is a pip-installable PyTorch SDK and is distinct from
  name: Lightly Self-Supervised Learning SDK (OSS)
  slug: lightly-oss-sdk
- baseURL: https://api.lightly.ai/v1
  baseurl_source: declared
  description: Create and manage LightlyOne datasets.
  name: Lightly Datasets API
  slug: lightly-ai-datasets-api
- baseURL: https://api.lightly.ai/v1
  baseurl_source: declared
  description: Manage dataset embeddings and trigger 2D projection jobs.
  name: Lightly Embeddings API
  slug: lightly-ai-embeddings-api
- baseURL: https://api.lightly.ai/v1
  baseurl_source: declared
  description: Poll asynchronous platform jobs.
  name: Lightly Jobs API
  slug: lightly-ai-jobs-api
- baseURL: https://api.lightly.ai/v1
  baseurl_source: declared
  description: Manage samples and their signed read / write URLs within a dataset.
  name: Lightly Samples API
  slug: lightly-ai-samples-api
- baseURL: https://api.lightly.ai/v1
  baseurl_source: declared
  description: Register LightlyOne Workers and schedule selection / active-learning runs.
  name: Lightly Selection API
  slug: lightly-ai-selection-api
- baseURL: https://api.lightly.ai/v1
  baseurl_source: declared
  description: Manage and export dataset tags.
  name: Lightly Tags API
  slug: lightly-ai-tags-api
- baseURL: https://api.lightly.ai
  baseurl_source: declared
  description: Configure and inspect the cloud datasource backing a dataset.
  name: Lightly Data Sources API
  slug: lightly-ai-data-sources-api
artifact_total: 23
collections:
- collection_type: open
  name: LightlyOne Platform Datasets API
  slug: open-lightly-ai-datasets-api
- collection_type: open
  name: LightlyOne Platform Datasets Datasources API
  slug: open-lightly-ai-datasources-api
- collection_type: open
  name: LightlyOne Platform Datasets Embeddings API
  slug: open-lightly-ai-embeddings-api
- collection_type: open
  name: LightlyOne Platform Datasets Jobs API
  slug: open-lightly-ai-jobs-api
- collection_type: open
  name: LightlyOne Platform Datasets Samples API
  slug: open-lightly-ai-samples-api
- collection_type: open
  name: LightlyOne Platform Datasets Selection API
  slug: open-lightly-ai-selection-api
- collection_type: open
  name: LightlyOne Platform Datasets Tags API
  slug: open-lightly-ai-tags-api
- collection_type: open
  name: LightlyOne Platform API
  slug: open-lightly-ai
common:
- group: other
  href: https://artifacts.apis.io/lightly-ai/capabilities/lightly-ai-capability-edges.yml
  title: Lightly Business Capability Map
  type: CapabilityMap
  url: capabilities/lightly-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lightly-ai/agentic-access/lightly-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lightly-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lightly-ai/security/lightly-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightly-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lightly-ai/authentication/lightly-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lightly-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lightly-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lightly-tech
- group: company
  title: ''
  type: Website
  url: https://www.lightly.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lightly.ai/
- group: commercial
  href: https://artifacts.apis.io/lightly-ai/plans/lightly-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lightly-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lightly-ai/rate-limits/lightly-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lightly-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lightly-ai/finops/lightly-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/lightly-ai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.lightly.ai/blog
created: '2026-06-21'
description: Lightly is a data-curation and active-learning platform for computer vision. The LightlyOne platform exposes a REST API at https://api.lightly.ai for managing datasets, samples, embeddings, cloud datasources, selection / active-learning runs (the LightlyOne Worker), tags, and jobs. Lightly also maintains the open-source lightly self-supervised learning SDK, plus LightlyTrain and LightlyEdge products.
finops:
- has_sources: true
  method: generated
  name: Lightly Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: lightly-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lightly-ai.png
layout: provider
modified: '2026-06-21'
name: Lightly
nav: Providers
network: true
overview: 'Lightly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Datasets API, Embeddings API, Jobs API, and 5 more. Tagged areas include Artificial Intelligence, Computer Vision, Data Curation, Active Learning, and Embeddings.


  The Lightly catalog on APIs.io includes 1 Spectral governance ruleset.


  Lightly''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Lightly Plans Pricing
  plan_count: 4
  slug: lightly-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Lightly Rate Limits
  slug: lightly-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Lightly API Rules
  rule_count: 68
  severity_counts:
    error: 61
    hint: 0
    info: 3
    warn: 4
  slug: lightly-ai-rules
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.2
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.3
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
    score: 0.0
screenshot: https://apis.io/screenshots/lightly-ai/lightly-ai-2026-07-25T225121.png
security:
- kind: authentication
  name: Lightly Authentication
  slug: lightly-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Lightly Domain Security
  slug: lightly-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lightly-ai
tags:
- Artificial Intelligence
- Computer Vision
- Data Curation
- Active Learning
- Embeddings
website: https://www.lightly.ai
---
