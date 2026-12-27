---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/rapidlasso-gmbh-lastools-lidar-processing/plans/rapidlasso-gmbh-lastools-lidar-processing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rapidlasso-gmbh-lastools-lidar-processing-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rapidlasso-gmbh-lastools-lidar-processing/changelog/rapidlasso-gmbh-lastools-lidar-processing-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rapidlasso-gmbh-lastools-lidar-processing-changelog.yml
- group: other
  href: https://artifacts.apis.io/rapidlasso-gmbh-lastools-lidar-processing/hosts/rapidlasso-gmbh-lastools-lidar-processing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rapidlasso-gmbh-lastools-lidar-processing-hosts.yml
- group: build
  href: https://artifacts.apis.io/rapidlasso-gmbh-lastools-lidar-processing/packages/rapidlasso-gmbh-lastools-lidar-processing-packages.yml
  title: ''
  type: SDKs
  url: packages/rapidlasso-gmbh-lastools-lidar-processing-packages.yml
- group: build
  href: https://artifacts.apis.io/rapidlasso-gmbh-lastools-lidar-processing/packages/rapidlasso-gmbh-lastools-lidar-processing-packages.yml
  title: ''
  type: Packages
  url: packages/rapidlasso-gmbh-lastools-lidar-processing-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://rapidlasso.de/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://rapidlasso.de/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://rapidlasso.de/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://rapidlasso.de/changelog/
- group: company
  title: ''
  type: Blog
  url: https://rapidlasso.de/category/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rapidlasso
- group: auth
  href: https://artifacts.apis.io/rapidlasso-gmbh-lastools-lidar-processing/security/rapidlasso-gmbh-lastools-lidar-processing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rapidlasso-gmbh-lastools-lidar-processing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rapidlasso.de/
coverage:
  checked: '2026-10-23'
  detail: The public website provides only HTML pages with no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://rapidlasso.de/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-23'
description: rapidlasso GmbH provides LAStools, a suite of efficient LiDAR processing tools for point cloud data. The company offers high-performance software for filtering, classification, tiling, and visualization of massive LiDAR datasets, serving industries such as surveying, forestry, and autonomous vehicle mapping. Their tools are widely used for extracting accurate terrain models and feature extraction from raw LiDAR point clouds.
layout: provider
modified: '2026-10-23'
name: rapidlasso GmbH - LAStools LiDAR processing
nav: Providers
network: true
overview: 'rapidlasso GmbH - LAStools LiDAR processing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, LiDAR, Geospatial, Point Cloud, and Surveying.


  rapidlasso GmbH - LAStools LiDAR processing''s developer surface includes changelog, support, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: rapidlasso GmbH - LAStools LiDAR processing Plans Pricing
  plan_count: 5
  slug: rapidlasso-gmbh-lastools-lidar-processing-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 16.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 46.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rapidlasso-gmbh-lastools-lidar-processing/rapidlasso-gmbh-lastools-lidar-processing-2026-11-03T141931.png
security:
- kind: domain-security
  name: rapidlasso GmbH - LAStools LiDAR processing Domain Security
  slug: rapidlasso-gmbh-lastools-lidar-processing-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rapidlasso-gmbh-lastools-lidar-processing
tags:
- Company
- LiDAR
- Geospatial
- Point Cloud
- Surveying
website: https://rapidlasso.de/
---
