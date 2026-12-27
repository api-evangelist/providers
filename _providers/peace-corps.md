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
- description: API for accessing Peace Corps volunteer statistics, country programs, and development data.
  name: Peace Corps Data API
  slug: peace-corps-data-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/peace-corps/plans/peace-corps-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peace-corps-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/peace-corps/rate-limits/peace-corps-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/peace-corps-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/peace-corps/finops/peace-corps-finops.yml
  title: ''
  type: FinOps
  url: finops/peace-corps-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.peacecorps.gov/connect/blog/
- group: auth
  href: https://artifacts.apis.io/peace-corps/security/peace-corps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peace-corps-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/peacecorps
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/peace-corps
- group: company
  title: ''
  type: Website
  url: https://www.peacecorps.gov/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.peacecorps.gov/privacy/
- group: other
  href: https://artifacts.apis.io/peace-corps/privacy/peace-corps-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/peace-corps-privacy-policy.yml
created: '2026-03-16'
description: The Peace Corps is a U.S. government agency that sends American volunteers abroad to work with communities on development projects. They provide data APIs for accessing Peace Corps volunteer data, country information, and project statistics.
finops:
- has_sources: false
  method: generated
  name: Peace Corps Finops
  primary_unit: request
  service_category: API
  slug: peace-corps-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/peace-corps.png
layout: provider
modified: '2026-10-06'
name: Peace Corps
nav: Providers
network: true
overview: 'Peace Corps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Government, International Development, and Volunteers.


  Peace Corps'' developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Peace Corps Plans Pricing
  plan_count: 3
  slug: peace-corps-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Peace Corps Rate Limits
  slug: peace-corps-rate-limits
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 13.3
      score: 7.0
      weight: 0.15
    base: 13.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/peace-corps/peace-corps-2026-06-20T191524.png
security:
- kind: domain-security
  name: Peace Corps Domain Security
  slug: peace-corps-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: peace-corps
tags:
- Government
- International Development
- Volunteers
website: https://www.peacecorps.gov/
---
