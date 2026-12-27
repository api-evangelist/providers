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
api_count: 2
apis:
- description: The Lura Framework is an open-source Go library for building ultra-high-performance API gateways with middleware support. It provides core packages for configuration, routing, proxying, logging, plugi
  name: Lura Framework
  slug: lura-framework
- description: Lura Project is an open source framework for building ultra-performant API gateways with middlewares.
  name: Lura Project
  slug: lura
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/lura-project/plans/lura-project-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lura-project-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lura-project/rate-limits/lura-project-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lura-project-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lura-project/finops/lura-project-finops.yml
  title: ''
  type: FinOps
  url: finops/lura-project-finops.yml
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/luraproject/lura/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/luraproject/lura/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/luraproject/lura/blob/master/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/lura-project/security/lura-project-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lura-project-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://luraproject.org/
- group: docs
  title: ''
  type: Documentation
  url: https://luraproject.org/docs/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/luraproject/lura
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/luraproject
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/luraproject/lura/releases
- group: operate
  title: ''
  type: Community
  url: https://luraproject.org/community/
- group: operate
  title: ''
  type: Issue Tracker
  url: https://github.com/luraproject/lura/issues
- group: docs
  title: ''
  type: Documentation
  url: https://luraproject.org/docs/overview/
created: '2026-03-16'
description: The Lura Project is an open-source, ultra-high-performance API Gateway framework hosted under the Linux Foundation. Originally known as the KrakenD framework, it provides an extendable, stateless middleware layer for building API gateways that aggregate multiple backend microservice responses into single endpoints, supporting HTTP/HTTPS, response transformation, filtering, and plugin-based extensibility via Go.
finops:
- has_sources: false
  method: generated
  name: Lura Project Finops
  primary_unit: request
  service_category: API
  slug: lura-project-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lura-project.png
layout: provider
modified: '2026-03-18'
name: Lura Project
nav: Providers
network: true
overview: 'Lura Project is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Gateway, Go, Linux Foundation, Microservices, and Open Source.


  Lura Project''s developer surface includes documentation, changelog, and 13 more developer resources.'
plans:
- name: Lura Project Plans Pricing
  plan_count: 3
  slug: lura-project-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Lura Project Rate Limits
  slug: lura-project-rate-limits
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 16.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.49
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 35.7
  previous_composite: 15.5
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
screenshot: https://apis.io/screenshots/lura-project/lura-project-2026-06-20T184802.png
security:
- kind: domain-security
  name: Lura Project Domain Security
  slug: lura-project-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lura-project
tags:
- API Gateway
- Go
- Linux Foundation
- Microservices
- Open Source
website: https://luraproject.org/
---
