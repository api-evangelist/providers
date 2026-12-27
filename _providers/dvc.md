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
api_count: 1
apis:
- description: DVC ships as a CLI plus a Python API (`dvc.api`). It tracks data and model files via pointers stored in Git and pushes payloads to remote storage backends (S3, Azure, GCS, SSH, HDFS, HTTP, etc.). Ther
  name: DVC CLI and Python API
  slug: dvc-cli
artifact_total: 5
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/iterative/dvc/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/iterative/dvc/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/treeverse/dvc/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/treeverse/dvc/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/dvc/security/dvc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dvc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dvc.org/
- group: start
  title: ''
  type: Portal
  url: https://doc.dvc.org/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/iterative/dvc
- group: other
  title: Iterative.ai
  type: ParentOrg
  url: https://iterative.ai/
- group: build
  title: ''
  type: VSCodeExtension
  url: https://marketplace.visualstudio.com/items?itemName=Iterative.dvc
- group: commercial
  href: https://artifacts.apis.io/dvc/plans/dvc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dvc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dvc/rate-limits/dvc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dvc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dvc/finops/dvc-finops.yml
  title: ''
  type: FinOps
  url: finops/dvc-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://dvc.org/feed/
- group: commercial
  href: https://artifacts.apis.io/dvc/terms/dvc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dvc-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/dvc/data-license/dvc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dvc-data-license.yml
created: '2026-05-08'
description: DVC (Data Version Control) is an Apache 2.0 open-source CLI and Python library for versioning datasets, models, pipelines, and ML experiments on top of Git. It is not a network service — there is no DVC REST API.
finops:
- has_sources: true
  method: generated
  name: DVC Finops
  primary_unit: ''
  service_category: ML
  slug: dvc-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dvc.png
layout: provider
modified: '2026-05-08'
name: DVC
nav: Providers
network: true
overview: 'DVC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Machine Learning, MLOps, Versioning, CLI, and Open Source.


  DVC''s developer surface includes developer portal, engineering blog, and 14 more developer resources.'
plans:
- name: DVC Plans Pricing
  plan_count: 1
  slug: dvc-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: DVC Rate Limits
  slug: dvc-rate-limits
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 15.1
      score: 4.1
      weight: 0.15
    - against: base
      contribution: 4.76
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 17.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.51
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 65.0
  previous_composite: 20.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dvc/dvc-2026-06-20T180328.png
security:
- kind: domain-security
  name: DVC Domain Security
  slug: dvc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dvc
tags:
- Machine Learning
- MLOps
- Versioning
- CLI
- Open Source
website: https://dvc.org/
---
