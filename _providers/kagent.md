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
    agent_skills: verified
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
  score: 3.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: kagent open-source framework for running AI agents in Kubernetes, automating DevOps operations and troubleshooting through intelligent agent workflows.
  name: kagent
  slug: kagent
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/kagent/plans/kagent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kagent-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kagent/rate-limits/kagent-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kagent-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kagent/finops/kagent-finops.yml
  title: ''
  type: FinOps
  url: finops/kagent-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/kagent-dev/kagent/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/kagent-dev/kagent/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/kagent-dev/kagent/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/kagent-dev/kagent/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/kagent-dev/kagent/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/kagent-dev/kagent/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/kagent/security/kagent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kagent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kagent.dev
- group: docs
  title: ''
  type: Documentation
  url: https://kagent.dev/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kagent-dev
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/kagent-dev/kagent
- group: company
  title: ''
  type: Blog
  url: https://kagent.dev/blog
- group: commercial
  href: https://artifacts.apis.io/kagent/terms/kagent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kagent-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/kagent/data-license/kagent-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kagent-data-license.yml
created: '2025-01-01'
description: kagent is an open-source framework for running AI agents in Kubernetes, automating complex DevOps operations and troubleshooting tasks with intelligent workflows. It is a Cloud Native Computing Foundation sandbox project that brings agentic AI to cloud-native environments.
finops:
- has_sources: false
  method: generated
  name: kagent Finops
  primary_unit: request
  service_category: API
  slug: kagent-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kagent.png
layout: provider
modified: '2026-04-28'
name: kagent
nav: Providers
network: true
overview: 'kagent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Cloud-Native, DevOps, Framework, and Kubernetes.


  kagent''s developer surface includes documentation, engineering blog, and 15 more developer resources.'
plans:
- name: kagent Plans Pricing
  plan_count: 3
  slug: kagent-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: kagent Rate Limits
  slug: kagent-rate-limits
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: base
      contribution: 8.48
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 15.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.45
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
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 22.4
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
screenshot: https://apis.io/screenshots/kagent/kagent-2026-06-20T183852.png
security:
- kind: domain-security
  name: kagent Domain Security
  slug: kagent-domain-security
  summary_line: TLSv1.3
slug: kagent
tags:
- AI Agents
- Cloud-Native
- DevOps
- Framework
- Kubernetes
website: https://kagent.dev
---
