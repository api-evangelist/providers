---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides up-to-hourly CO2 intensity and emissions data from the power sector for countries worldwide. Data is sourced from transmission system operators, market operators, and statistical agencies, co
  name: IEA Real-Time Emissions Factors API
  slug: iea-real-time-emissions-factors-api
- description: Programmatic access to IEA's suite of purchased data products including World Energy Balances, World Energy Statistics, Monthly Electricity Statistics, Energy Prices, and Emissions Factors. Uses beare
  name: IEA Data Products API
  slug: iea-data-products-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/iea/well-known/iea-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iea-well-known.yml
- group: other
  href: https://artifacts.apis.io/iea/hosts/iea-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iea-hosts.yml
- group: other
  href: https://artifacts.apis.io/iea/vendors/iea-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iea-vendors.yml
- group: auth
  href: https://artifacts.apis.io/iea/security/iea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iea.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.iea.org/documentation
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/IEA-Paris
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/international-energy-agency
- group: company
  title: ''
  type: Blog
  url: https://www.iea.org/newsroom
- group: commercial
  title: ''
  type: Pricing
  url: https://www.iea.org/data-and-statistics/data-sets
- group: operate
  title: ''
  type: StatusPage
  url: https://www.iea.org/help-centre/accessing-iea-products-and-services
- group: other
  title: ''
  type: X
  url: https://x.com/IEA
- group: commercial
  href: https://artifacts.apis.io/iea/plans/iea-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iea-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/iea/rate-limits/iea-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/iea-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/iea/finops/iea-finops.yml
  title: ''
  type: FinOps
  url: finops/iea-finops.yml
created: '2026-06-13'
description: The International Energy Agency (IEA) provides a REST API for accessing global energy statistics, renewables data, CO2 emissions factors, monthly electricity generation data, oil market reports, and energy policy information. The IEA API enables programmatic access to authoritative energy data covering 150+ countries and offering up-to-hourly real-time emissions factors alongside comprehensive historical datasets.
finops:
- has_sources: false
  method: generated
  name: International Energy Agency (IEA) Finops
  primary_unit: ''
  service_category: ''
  slug: iea-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iea.png
layout: provider
modified: '2026-06-13'
name: International Energy Agency (IEA)
nav: Providers
network: true
overview: 'International Energy Agency (IEA) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Electricity, CO2, Emissions, and Renewables.


  International Energy Agency (IEA)''s developer surface includes documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: International Energy Agency (IEA) Plans Pricing
  plan_count: 5
  slug: iea-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: International Energy Agency (IEA) Rate Limits
  slug: iea-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 13.2
      score: 6.6
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.01
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: International Energy Agency (IEA) Domain Security
  slug: iea-domain-security
  summary_line: TLSv1.3 · DMARC
slug: iea
tags:
- Energy
- Electricity
- CO2
- Emissions
- Renewables
- Oil
- Statistics
- Climate
website: https://www.iea.org
---
