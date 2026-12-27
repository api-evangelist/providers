---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/datalogue/security/datalogue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datalogue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.datalogue.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datalogue
- group: build
  href: https://artifacts.apis.io/datalogue/packages/datalogue-packages.yml
  title: ''
  type: Packages
  url: packages/datalogue-packages.yml
- group: build
  href: https://artifacts.apis.io/datalogue/packages/datalogue-packages.yml
  title: ''
  type: SDKs
  url: packages/datalogue-packages.yml
created: '2026-07-17'
description: Datalogue was a self-service data integration and preparation startup founded in 2015 that used machine learning to automatically classify, transform, and standardize data from disparate sources for analytics teams. Backed by Bloomberg Beta, the company was acquired by Nike in February 2019 and its standalone product was discontinued; the datalogue.io domain now serves an unrelated blog. This profile is retained for the API Evangelist network as a historical/portfolio record. The only surviving first-party developer artifacts are the company's public GitHub organization and an unmaintained Python SDK ("datalogue") still published on PyPI.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/datalogue.png
layout: provider
modified: '2026-07-18'
name: Datalogue
nav: Providers
network: true
overview: Datalogue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Integration, Data Preparation, Machine Learning, and Analytics.
random_paper: 30
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.58
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datalogue/datalogue-2026-10-11T184728.png
security:
- kind: domain-security
  name: Datalogue Domain Security
  slug: datalogue-domain-security
  summary_line: TLSv1.3
slug: datalogue
tags:
- Company
- Data Integration
- Data Preparation
- Machine Learning
- Analytics
- Acquired
- Bloomberg Beta
website: https://www.datalogue.io/
---
