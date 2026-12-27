---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- description: The Southwest Gas My Account API powers the online customer portal and mobile application for natural gas utility customers in Arizona, Nevada, and California. Customers can view usage history, pay bi
  name: Southwest Gas My Account API
  slug: southwest-gas-my-account-api
- description: The Southwest Gas Agency Portal provides access for charitable organizations and assistance agencies to look up customer accounts and submit utility assistance pledges on behalf of customers in need.
  name: Southwest Gas Agency Portal API
  slug: southwest-gas-agency-portal-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/southwest-gas/plans/southwest-gas-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/southwest-gas-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/southwest-gas/rate-limits/southwest-gas-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/southwest-gas-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/southwest-gas/finops/southwest-gas-finops.yml
  title: ''
  type: FinOps
  url: finops/southwest-gas-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.swgas.com/news/
- group: auth
  href: https://artifacts.apis.io/southwest-gas/security/southwest-gas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/southwest-gas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.swgas.com
- group: start
  title: ''
  type: Customer Portal
  url: https://myaccount.swgas.com/
- group: start
  title: ''
  type: Agency Portal
  url: https://agency.swgas.com/Portal/
- group: other
  title: ''
  type: Mobile App
  url: https://www.swgas.com/en/mobile-app
- group: company
  title: ''
  type: Investor Relations
  url: https://investors.swgasholdings.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/southwest-gas
- group: other
  title: ''
  type: X
  url: https://twitter.com/SouthwestGas
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/southwest-gas/refs/heads/main/json-ld/southwest-gas-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/southwest-gas/refs/heads/main/vocabulary/southwest-gas-vocabulary.yml
created: '2026-03-24'
description: Southwest Gas Holdings is a natural gas distribution company that purchases, distributes, and transports natural gas for customers in Arizona, Nevada, and California. As a Fortune 1000 utility company headquartered in Las Vegas, Nevada, Southwest Gas serves over 2 million customers through its regulated utility segment and also operates Centuri Group, a full-service utility infrastructure services company.
examples:
- key_count: 12
  name: Southwest Gas Account Example
  slug: southwest-gas-account-example
- key_count: 11
  name: Southwest Gas Usage Example
  slug: southwest-gas-usage-example
finops:
- has_sources: true
  method: generated
  name: Southwest Gas Finops
  primary_unit: ''
  service_category: Utility (Natural Gas)
  slug: southwest-gas-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/southwest-gas.png
json_schemas:
- name: Southwest Gas Customer Account
  property_count: 12
  slug: southwest-gas-account
- name: Southwest Gas Usage Record
  property_count: 11
  slug: southwest-gas-usage
json_structures:
- name: Southwest Gas Account Structure
  property_count: 0
  slug: southwest-gas-account-structure
jsonld:
- class_count: 8
  name: Southwest Gas Context
  property_count: 13
  slug: southwest-gas-context
layout: provider
modified: '2026-10-06'
name: Southwest Gas
nav: Providers
network: true
overview: 'Southwest Gas is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 1000, Natural Gas, Utility, and Energy.


  The Southwest Gas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Southwest Gas'' developer surface includes engineering blog and 13 more developer resources.'
plans:
- name: Southwest Gas Plans Pricing
  plan_count: 1
  slug: southwest-gas-plans-pricing
press:
- date: ''
  title: Southwest Gas Holdings, Inc. Reports First Quarter 2026 ...
  url: https://www.prnewswire.com/news-releases/southwest-gas-holdings-inc-reports-first-quarter-2026-financial-results-affirms-full-year-2026-and-long-term-guidance-302761931.html
- date: ''
  title: Southwest Gas Holdings Announces Decision to Separate ...
  url: https://www.prnewswire.com/news-releases/southwest-gas-holdings-announces-decision-to-separate-centuri-creating-two-focused-independent-companies-to-unlock-value-for-stockholders-301493318.html
- date: ''
  title: Southwest Gas Gets Upgrade Ahead of Strong 2026 Earnings
  url: https://www.ainvest.com/news/southwest-gas-upgrade-strong-2026-earnings-2605/
- date: ''
  title: XBRL Viewer
  url: https://www.sec.gov/ix?doc=/Archives/edgar/data/92416/000169211520000031/swx0331208k.htm
- date: ''
  title: 2024 Sustainability Report
  url: https://www.swgas.com/1409224719685/SWG-2024-SR.pdf
random_paper: 14
rate_limits:
- limit_count: 1
  name: Southwest Gas Rate Limits
  slug: southwest-gas-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Southwest Gas — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: southwest-gas-jsonschema-spectral-rules
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 13.2
      score: 6.7
      weight: 0.15
    base: 16.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.78
  coverage:
    artifact_dirs: 16
    catalog_earned: 59.3
    catalog_earned_first_party: 0.0
    catalog_gap: 55.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 31.7
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/southwest-gas/southwest-gas-2026-06-20T194233.png
security:
- kind: domain-security
  name: Southwest Gas Domain Security
  slug: southwest-gas-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: southwest-gas
tags:
- Fortune 1000
- Natural Gas
- Utility
- Energy
website: https://www.swgas.com
---
