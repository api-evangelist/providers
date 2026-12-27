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
- description: API for accessing OpenAPI Initiative resources, specifications, and tooling ecosystem documentation for defining standard interfaces to RESTful APIs.
  name: OpenAPI Initiative API
  slug: openapi-initiative-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/openapi-initiative/plans/openapi-initiative-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openapi-initiative-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openapi-initiative/rate-limits/openapi-initiative-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openapi-initiative-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openapi-initiative/finops/openapi-initiative-finops.yml
  title: ''
  type: FinOps
  url: finops/openapi-initiative-finops.yml
- group: auth
  href: https://artifacts.apis.io/openapi-initiative/security/openapi-initiative-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openapi-initiative-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/open-api-initiative
- group: docs
  title: OpenAPI Initiative Documentation
  type: Documentation
  url: https://spec.openapis.org/
- group: build
  title: OpenAPI Initiative GitHub
  type: GitHubOrg
  url: https://github.com/OAI
created: '2026-03-16'
description: The OpenAPI Initiative is a Linux Foundation project that promotes the OpenAPI Specification for defining standard, language-agnostic interfaces to RESTful APIs. It provides governance, tooling ecosystem support, and community collaboration for the most widely adopted API description format.
finops:
- has_sources: false
  method: generated
  name: OpenAPI Initiative Finops
  primary_unit: request
  service_category: API
  slug: openapi-initiative-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openapi-initiative.png
layout: provider
modified: '2026-04-28'
name: OpenAPI Initiative
nav: Providers
network: true
overview: 'OpenAPI Initiative is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Linux Foundation, Specification, and Standards.


  OpenAPI Initiative''s developer surface includes documentation and 6 more developer resources.'
plans:
- name: OpenAPI Initiative Plans Pricing
  plan_count: 3
  slug: openapi-initiative-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: OpenAPI Initiative Rate Limits
  slug: openapi-initiative-rate-limits
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.57
  coverage:
    artifact_dirs: 15
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openapi-initiative/openapi-initiative-2026-06-20T190907.png
security:
- kind: domain-security
  name: OpenAPI Initiative Domain Security
  slug: openapi-initiative-domain-security
  summary_line: TLSv1.3 · DMARC
slug: openapi-initiative
tags:
- Linux Foundation
- Specification
- Standards
---
