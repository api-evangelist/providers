---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: OpenEBS is an open source Container Native Storage solution that provides persistent storage for Kubernetes workloads. It enables dynamic provisioning of storage using containerized storage controller
  name: OpenEBS
  slug: openebs
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/openebs/plans/openebs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openebs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openebs/rate-limits/openebs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openebs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openebs/finops/openebs-finops.yml
  title: ''
  type: FinOps
  url: finops/openebs-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/openebs/openebs/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/openebs/openebs/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/openebs/openebs/blob/develop/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/openebs/openebs/blob/develop/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/openebs/openebs/blob/develop/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/openebs/openebs/blob/develop/LICENSE
- group: auth
  href: https://artifacts.apis.io/openebs/security/openebs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openebs-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openebs
- group: company
  title: ''
  type: Website
  url: https://openebs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://openebs.io/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openebs
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/openebs/openebs
- group: company
  title: ''
  type: Blog
  url: https://openebs.io/blog/
- group: operate
  title: ''
  type: Community
  url: https://openebs.io/docs/community
- group: agent
  title: ''
  type: LlmsText
  url: https://openebs.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/openebs/terms/openebs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openebs-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/openebs/data-license/openebs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openebs-data-license.yml
created: '2026-03-26'
description: OpenEBS is a popular and widely deployed open source Container Native Storage platform for stateful persistent applications on Kubernetes. It provides dynamic provisioning of storage resources using containerized storage controllers, making it highly flexible and cloud-native.
finops:
- has_sources: false
  method: generated
  name: OpenEBS Finops
  primary_unit: request
  service_category: API
  slug: openebs-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openebs.png
layout: provider
modified: '2026-04-28'
name: OpenEBS
nav: Providers
network: true
overview: 'OpenEBS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud-Native, Containers, Kubernetes, Open Source, and Persistent Storage.


  OpenEBS''s developer surface includes documentation, engineering blog, and 18 more developer resources.'
plans:
- name: OpenEBS Plans Pricing
  plan_count: 3
  slug: openebs-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: OpenEBS Rate Limits
  slug: openebs-rate-limits
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: base
      contribution: 8.12
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 18.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.62
  coverage:
    artifact_dirs: 12
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 25.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openebs/openebs-2026-06-20T190956.png
security:
- kind: domain-security
  name: OpenEBS Domain Security
  slug: openebs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: openebs
tags:
- Cloud-Native
- Containers
- Kubernetes
- Open Source
- Persistent Storage
- Storage
website: https://openebs.io/
---
