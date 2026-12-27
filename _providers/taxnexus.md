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
- description: RESTful HTTPS-based API for cannabis tax compliance. Enables calculation of state, county, and local cannabis excise taxes, storage of tax data, and support for monthly cannabis tax return filing acro
  name: TaxNexus API
  slug: taxnexus-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/taxnexus/security/taxnexus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taxnexus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taxnexus.io/
- group: docs
  title: ''
  type: Documentation
  url: https://taxnexus.io/index.php/taxnexus-api/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/taxnexus
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/taxnexus-ai
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@taxnexus
- group: commercial
  title: ''
  type: Pricing
  url: https://taxnexus.io/
- group: other
  title: ''
  type: X
  url: https://x.com/taxnexus
- group: commercial
  href: https://artifacts.apis.io/taxnexus/plans/taxnexus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taxnexus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/taxnexus/rate-limits/taxnexus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/taxnexus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/taxnexus/finops/taxnexus-finops.yml
  title: ''
  type: FinOps
  url: finops/taxnexus-finops.yml
created: 2026-06-13
description: TaxNexus is a cannabis tax compliance REST API and financial technology service that automates calculation of state, county, and local cannabis excise taxes across supported jurisdictions including California and Oregon. Cannabis POS and ERP software developers can integrate with the TaxNexus API to calculate excise taxes, track and store tax data, and file monthly cannabis tax returns. The platform serves cannabis businesses, software makers, and accountants seeking to automate real-world cannabis tax compliance problems for recreational and medical cannabis taxpayers.
finops:
- has_sources: false
  method: generated
  name: TaxNexus Finops
  primary_unit: ''
  service_category: ''
  slug: taxnexus-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/taxnexus.png
layout: provider
modified: '2026-06-13'
name: TaxNexus
nav: Providers
network: true
overview: 'TaxNexus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tax, Cannabis, Sales Tax, Tax Compliance, and Excise Tax.


  TaxNexus'' developer surface includes documentation, engineering blog, pricing, and 8 more developer resources.'
plans:
- name: TaxNexus Plans Pricing
  plan_count: 3
  slug: taxnexus-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: TaxNexus Rate Limits
  slug: taxnexus-rate-limits
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 11.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.31
  coverage:
    artifact_dirs: 9
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TaxNexus Domain Security
  slug: taxnexus-domain-security
  summary_line: TLSv1.2
slug: taxnexus
tags:
- Tax
- Cannabis
- Sales Tax
- Tax Compliance
- Excise Tax
- Fintech
- Cannabis Industry
website: https://taxnexus.io/
---
