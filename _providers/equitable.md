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
- description: An API capability that acts as a digital bridge between systems, enabling automatic creation and configuration of employee benefits plans for small and medium-sized businesses. Integrated with Employe
  name: Equitable Benefits Plan Setup API
  slug: benefits-plan-setup
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/equitable/plans/equitable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/equitable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/equitable/rate-limits/equitable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/equitable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/equitable/finops/equitable-finops.yml
  title: ''
  type: FinOps
  url: finops/equitable-finops.yml
- group: auth
  href: https://artifacts.apis.io/equitable/security/equitable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/equitable-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Equitable
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/equitable-financial
- group: company
  title: ''
  type: Website
  url: https://equitable.com/
- group: operate
  title: ''
  type: Technical Support
  url: https://equitable.com/support/technical-support
created: '2025-03-01'
description: Equitable Holdings, Inc. is a financial services holding company offering individual retirement, group retirement, life insurance, and employee benefits solutions. In 2025, Equitable launched API capabilities for benefits plan setup integration, partnering with platforms such as Employee Navigator to streamline broker workflows.
finops:
- has_sources: false
  method: generated
  name: Equitable Finops
  primary_unit: request
  service_category: API
  slug: equitable-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/equitable.png
layout: provider
modified: '2026-07-25'
name: Equitable
nav: Providers
network: true
overview: Equitable is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Benefits, Financial Services, Insurance, Retirement, and Employee Benefits.
plans:
- name: Equitable Plans Pricing
  plan_count: 3
  slug: equitable-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Equitable Rate Limits
  slug: equitable-rate-limits
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.34
      facet: regulatory
      mean: 16.6
      score: 1.0
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.96
  coverage:
    artifact_dirs: 7
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/equitable/equitable-2026-06-20T180805.png
security:
- kind: domain-security
  name: Equitable Domain Security
  slug: equitable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: equitable
tags:
- Benefits
- Financial Services
- Insurance
- Retirement
- Employee Benefits
website: https://equitable.com/
---
