---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
- acting_count: 13
  human_in_the_loop: 0
  name: Segments.ai Agentic Access
  operation_count: 23
  slug: segments-ai-agentic-access
  summary_line: 23 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.segments.ai
  baseurl_source: declared
  description: The Datasets API from Segments.ai — 4 operation(s) for datasets.
  name: Segments.ai Datasets API
  slug: segments-ai-datasets-api
- baseURL: https://api.segments.ai
  baseurl_source: declared
  description: The Labels API from Segments.ai — 1 operation(s) for labels.
  name: Segments.ai Labels API
  slug: segments-ai-labels-api
- baseURL: https://api.segments.ai
  baseurl_source: declared
  description: The Releases API from Segments.ai — 2 operation(s) for releases.
  name: Segments.ai Releases API
  slug: segments-ai-releases-api
- baseURL: https://api.segments.ai
  baseurl_source: declared
  description: The Samples API from Segments.ai — 2 operation(s) for samples.
  name: Segments.ai Samples API
  slug: segments-ai-samples-api
- baseURL: https://api.segments.ai
  baseurl_source: declared
  description: The Label Sets API from Segments.ai — 2 operation(s) for label sets.
  name: Segments.ai Label Sets API
  slug: segments-ai-label-sets-api
artifact_total: 18
collections:
- collection_type: open
  name: Segments.ai Datasets API
  slug: open-segments-ai-datasets-api
- collection_type: open
  name: Segments.ai Datasets Labels API
  slug: open-segments-ai-labels-api
- collection_type: open
  name: Segments.ai Datasets Labelsets API
  slug: open-segments-ai-labelsets-api
- collection_type: open
  name: Segments.ai Datasets Releases API
  slug: open-segments-ai-releases-api
- collection_type: open
  name: Segments.ai Datasets Samples API
  slug: open-segments-ai-samples-api
- collection_type: open
  name: Segments.ai API
  slug: open-segments-ai
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://segments.ai/pricing/
- group: agent
  href: https://artifacts.apis.io/segments-ai/agentic-access/segments-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/segments-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/segments-ai/security/segments-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/segments-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/segments-ai/authentication/segments-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/segments-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/segments-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/segments-ai
- group: company
  title: ''
  type: Website
  url: https://segments.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.segments.ai
- group: commercial
  href: https://artifacts.apis.io/segments-ai/plans/segments-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/segments-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/segments-ai/rate-limits/segments-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/segments-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/segments-ai/finops/segments-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/segments-ai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://segments.ai/blog/
created: '2026-06-21'
description: Segments.ai is a data-labeling platform for computer vision, supporting 2D image segmentation and vectors as well as 3D point cloud and multi-sensor fusion annotation. Its REST API and Python SDK let teams manage datasets, samples, labels, labelsets, and versioned releases programmatically for building training data pipelines.
finops:
- has_sources: true
  method: generated
  name: Segments.ai Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: segments-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/segments-ai.png
layout: provider
modified: '2026-06-21'
name: Segments.ai
nav: Providers
network: true
overview: 'Segments.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Datasets API, Labels API, Releases API, and 2 more. Tagged areas include Data Labeling, Computer Vision, Point Cloud, Annotation, and Machine Learning.


  The Segments.ai catalog on APIs.io includes 1 Spectral governance ruleset.


  Segments.ai''s developer surface includes pricing, authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Segments.ai Plans Pricing
  plan_count: 3
  slug: segments-ai-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: Segments.ai Rate Limits
  slug: segments-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Segments.ai API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: segments-ai-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 34.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.21
  coverage:
    artifact_dirs: 16
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 34.2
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
    score: 22.2
screenshot: https://apis.io/screenshots/segments-ai/segments-ai-2026-09-02T154805.png
security:
- kind: authentication
  name: Segments.ai Authentication
  slug: segments-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Segments.ai Domain Security
  slug: segments-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: segments-ai
tags:
- Data Labeling
- Computer Vision
- Point Cloud
- Annotation
- Machine Learning
website: https://segments.ai
---
