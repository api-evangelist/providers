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
- description: Kata Containers is an open source container runtime that uses lightweight virtual machines to provide the speed of containers with the security of traditional VMs. It is compatible with the OCI runtim
  name: Kata Containers
  slug: kata-containers
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/kata-containers/plans/kata-containers-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kata-containers-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kata-containers/rate-limits/kata-containers-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kata-containers-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kata-containers/finops/kata-containers-finops.yml
  title: ''
  type: FinOps
  url: finops/kata-containers-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/kata-containers/kata-containers/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/kata-containers/kata-containers/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/kata-containers/kata-containers/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/kata-containers/kata-containers/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/kata-containers/kata-containers/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/kata-containers/kata-containers/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/kata-containers/security/kata-containers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kata-containers-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/katacontainers
- group: company
  title: ''
  type: Website
  url: https://katacontainers.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kata-containers
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/kata-containers/kata-containers
- group: docs
  title: ''
  type: Documentation
  url: https://katacontainers.io/docs/
- group: company
  title: ''
  type: Blog
  url: https://katacontainers.io/blog/
- group: operate
  title: ''
  type: Slack
  url: https://katacontainers.slack.com/
- group: commercial
  href: https://artifacts.apis.io/kata-containers/terms/kata-containers-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kata-containers-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/kata-containers/data-license/kata-containers-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kata-containers-data-license.yml
created: '2026-03-26'
description: Kata Containers is an open source project that builds lightweight virtual machines that seamlessly plug into the container ecosystem. It combines the speed of containers with the security isolation of virtual machines, providing a hardware-level isolation boundary for each container or pod.
finops:
- has_sources: false
  method: generated
  name: Kata Containers Finops
  primary_unit: request
  service_category: API
  slug: kata-containers-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kata-containers.png
layout: provider
modified: '2026-04-28'
name: Kata Containers
nav: Providers
network: true
overview: 'Kata Containers is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Containers, Isolation, Kubernetes, Open Source, and Security.


  Kata Containers'' developer surface includes documentation, engineering blog, and 17 more developer resources.'
plans:
- name: Kata Containers Plans Pricing
  plan_count: 3
  slug: kata-containers-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Kata Containers Rate Limits
  slug: kata-containers-rate-limits
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: base
      contribution: 8.34
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 16.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.71
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 23.7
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
screenshot: https://apis.io/screenshots/kata-containers/kata-containers-2026-06-20T183924.png
security:
- kind: domain-security
  name: Kata Containers Domain Security
  slug: kata-containers-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kata-containers
tags:
- Containers
- Isolation
- Kubernetes
- Open Source
- Security
- Virtual Machines
website: https://katacontainers.io/
---
