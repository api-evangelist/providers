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
- description: 'DapperDox is an open-source API documentation generator that renders beautiful, customizable reference docs from OpenAPI specifications with support for themes, overlays, and cross-referencing across '
  name: DapperDox
  slug: dapperdox
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/dapperdox/plans/dapperdox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dapperdox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dapperdox/rate-limits/dapperdox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dapperdox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dapperdox/finops/dapperdox-finops.yml
  title: ''
  type: FinOps
  url: finops/dapperdox-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/DapperDox/dapperdox/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/DapperDox/dapperdox/releases
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/DapperDox/dapperdox/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/dapperdox/security/dapperdox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dapperdox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dapperdox.io/
- group: docs
  title: ''
  type: Documentation
  url: https://dapperdox.io/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DapperDox
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/DapperDox/dapperdox
- group: design
  href: https://artifacts.apis.io/dapperdox/vocabulary/dapperdox-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dapperdox-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/dapperdox/terms/dapperdox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dapperdox-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/dapperdox/data-license/dapperdox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dapperdox-data-license.yml
created: '2026-03-27'
description: DapperDox is an open-source API documentation generator that creates beautiful, customizable reference documentation from OpenAPI specifications. It supports theming, overlays, and cross-referencing across multiple API specifications, making it suitable for teams managing complex API ecosystems. DapperDox is a developer tool rather than a hosted service, so it does not expose its own public web API.
finops:
- has_sources: false
  method: generated
  name: DapperDox Finops
  primary_unit: request
  service_category: API
  slug: dapperdox-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dapperdox.png
layout: provider
modified: '2026-04-28'
name: DapperDox
nav: Providers
network: true
overview: 'DapperDox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Reference, Documentation, Developer Tools, Open Source, and OpenAPI.


  DapperDox''s developer surface includes documentation and 13 more developer resources.'
plans:
- name: DapperDox Plans Pricing
  plan_count: 3
  slug: dapperdox-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: DapperDox Rate Limits
  slug: dapperdox-rate-limits
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    - against: base
      contribution: 0.96
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 15.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 10.5
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dapperdox/dapperdox-2026-06-20T175450.png
security:
- kind: domain-security
  name: DapperDox Domain Security
  slug: dapperdox-domain-security
  summary_line: no transport/DNS hardening detected
slug: dapperdox
tags:
- API Reference
- Documentation
- Developer Tools
- Open Source
- OpenAPI
- Static Sites
website: https://dapperdox.io/
---
