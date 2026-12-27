---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: verified
    agentic_access: false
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
    operation_distinctiveness: na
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
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://docs.voxel51.com
  baseurl_source: spec
  description: The open-source FiftyOne Python SDK is the primary interface for building and curating visual AI datasets - creating Datasets and Samples, slicing data with Views and aggregations, computing embedding
  name: FiftyOne SDK (Python)
  slug: fiftyone-sdk-python
- baseURL: https://docs.voxel51.com
  baseurl_source: spec
  description: FiftyOne Enterprise (formerly Teams) adds the fiftyone.management Python module for administering users, service accounts, API keys, dataset permissions, user groups, and cloud credentials. It operate
  name: FiftyOne Enterprise Management SDK / API
  slug: fiftyone-enterprise-management-sdk
- baseURL: https://docs.voxel51.com
  baseurl_source: spec
  description: The plugin and operator framework extends FiftyOne with custom Python (and JavaScript/React) functionality - new App panels, operators, and integrations that run inside the FiftyOne App and SDK. Plugi
  name: FiftyOne Plugins & Operators
  slug: fiftyone-plugins-operators
artifact_total: 9
collections:
- collection_type: open
  name: Voxel51 FiftyOne
  slug: open-voxel51
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://voxel51.com/pricing
- group: auth
  href: https://artifacts.apis.io/voxel51/security/voxel51-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voxel51-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/voxel51/authentication/voxel51-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voxel51-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/voxel51
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/voxel51
- group: company
  title: ''
  type: Website
  url: https://voxel51.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.voxel51.com
- group: commercial
  href: https://artifacts.apis.io/voxel51/plans/voxel51-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voxel51-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/voxel51/rate-limits/voxel51-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/voxel51-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/voxel51/finops/voxel51-finops.yml
  title: ''
  type: FinOps
  url: finops/voxel51-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://voxel51.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/voxel51/fiftyone-skills
created: '2026-06-21'
description: Voxel51 builds FiftyOne, the open-source toolkit for building high-quality computer-vision and multimodal datasets and models. FiftyOne's primary interface is a Python SDK (datasets, samples, views, and the FiftyOne App) rather than a broad public REST API. FiftyOne Enterprise adds a Management SDK and an authenticated API connection that lets the SDK operate over the network instead of a direct database connection.
finops:
- has_sources: true
  method: generated
  name: Voxel51 Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: voxel51-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/voxel51.png
layout: provider
modified: '2026-06-21'
name: Voxel51
nav: Providers
network: true
overview: 'Voxel51 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: FiftyOne SDK (Python), FiftyOne Enterprise Management SDK / API, and FiftyOne Plugins & Operators. Tagged areas include Artificial Intelligence, Computer Vision, Datasets, Machine Learning, and Python SDK.


  Voxel51''s developer surface includes pricing, authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Voxel51 Plans Pricing
  plan_count: 3
  slug: voxel51-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 4
  name: Voxel51 Rate Limits
  slug: voxel51-rate-limits
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 31.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.22
  coverage:
    artifact_dirs: 13
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 39.3
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 30.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/voxel51/voxel51-2026-09-02T170300.png
security:
- kind: authentication
  name: Voxel51 Authentication
  slug: voxel51-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Voxel51 Domain Security
  slug: voxel51-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: voxel51
tags:
- Artificial Intelligence
- Computer Vision
- Datasets
- Machine Learning
- Python SDK
website: https://voxel51.com
---
