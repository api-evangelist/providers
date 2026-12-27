---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    markdown_negotiation: true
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Kin Insurance platform provides data-driven home insurance services including property data enrichment, automated underwriting, online quote generation, policy binding, and claims management for h
  name: Kin Insurance Platform API
  slug: kin-insurance-platform
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/kin/security/kin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kin.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.kin.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/kin-insurance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kin-insurance
- group: company
  title: ''
  type: Blog
  url: https://www.kin.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kin.com/homeowners-insurance/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kin.com
- group: other
  title: ''
  type: X
  url: https://x.com/kin
- group: commercial
  href: https://artifacts.apis.io/kin/plans/kin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kin/rate-limits/kin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kin/finops/kin-finops.yml
  title: ''
  type: FinOps
  url: finops/kin-finops.yml
created: '2026-06-13'
description: Kin Insurance is a direct-to-consumer home insurance platform founded in 2016 that leverages data and artificial intelligence to provide homeowners insurance in high-risk coastal and weather-exposed markets. The platform uses thousands of property data points for automated underwriting, enabling online quote generation, policy binding, and claims management without the need for traditional agents. Kin offers homeowners, condo, flood, and auto insurance across multiple states with a focus on affordability and accessibility in markets traditionally underserved by major carriers.
finops:
- has_sources: false
  method: generated
  name: Kin Insurance Finops
  primary_unit: ''
  service_category: ''
  slug: kin-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kin.png https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-06-13'
name: Kin Insurance
nav: Providers
network: true
overview: 'Kin Insurance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Home Insurance, Insure Tech, Property Data, and Underwriting.


  Kin Insurance''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Kin Insurance Plans Pricing
  plan_count: 4
  slug: kin-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Kin Insurance Rate Limits
  slug: kin-rate-limits
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.67
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kin/kin-2026-06-20T184037.png
security:
- kind: domain-security
  name: Kin Insurance Domain Security
  slug: kin-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: kin
tags:
- Insurance
- Home Insurance
- Insure Tech
- Property Data
- Underwriting
- Claims
- Direct to Consumer
website: https://www.kin.com
---
