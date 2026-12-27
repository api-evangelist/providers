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
api_count: 4
apis:
- description: TIAA's retirement plan services for individual participants, covering 403(b), 457(b), 401(k), and IRA accounts. Products include TIAA Traditional fixed annuity, CREF variable annuities (stock, bond, m
  name: TIAA Retirement Plans
  slug: tiaa-retirement-plans
- description: 'TIAA''s flagship annuity products for retirement income, including TIAA Traditional (a participating fixed annuity with guaranteed minimum plus historical above-floor credits), CREF variable annuities '
  name: TIAA Annuities
  slug: tiaa-annuities
- description: Nuveen is TIAA's wholly owned institutional asset management subsidiary with $1.5 trillion AUM (as of March 2026). Nuveen provides mutual funds, ETFs, closed-end funds, target-date series with embedde
  name: Nuveen Investments
  slug: nuveen-investments
- description: TIAA's wealth management services for individuals, including managed accounts, brokerage services, financial advisory services, life insurance, educational savings (529 plans), and banking products.
  name: TIAA Wealth Management
  slug: tiaa-wealth-management
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/tiaa-cref/plans/tiaa-cref-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tiaa-cref-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tiaa-cref/rate-limits/tiaa-cref-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tiaa-cref-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tiaa-cref/finops/tiaa-cref-finops.yml
  title: ''
  type: FinOps
  url: finops/tiaa-cref-finops.yml
- group: auth
  href: https://artifacts.apis.io/tiaa-cref/security/tiaa-cref-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiaa-cref-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tiaa
- group: company
  title: ''
  type: Website
  url: https://www.tiaa.org/public
- group: company
  title: ''
  type: About
  url: https://www.tiaa.org/public/about-tiaa
- group: commercial
  title: ''
  type: Plan Sponsors
  url: https://www.tiaa.org/public/plansponsors
- group: company
  title: ''
  type: Individual Investors
  url: https://www.tiaa.org/public
- group: start
  title: ''
  type: Login
  url: https://auth.tiaa.org/public/authentication/login
- group: other
  title: ''
  type: Nuveen
  url: https://www.nuveen.com/
- group: other
  title: ''
  type: Annual Report
  url: https://www.tiaa.org/public/about-tiaa/corporate-governance
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/TIAA
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/tiaa-cref/refs/heads/main/json-schema/tiaa-cref-retirement-account-schema.json
- group: design
  title: ''
  type: JSONStructure
  url: https://raw.githubusercontent.com/api-evangelist/tiaa-cref/refs/heads/main/json-structure/tiaa-cref-retirement-account-structure.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/tiaa-cref/refs/heads/main/json-ld/tiaa-cref-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/tiaa-cref/refs/heads/main/vocabulary/tiaa-cref-vocabulary.yml
created: '2026-03-24'
description: TIAA (Teachers Insurance and Annuity Association of America, formerly TIAA-CREF) is a Fortune 100 leading provider of financial services for people in the academic, research, medical, cultural, and government fields. With $1.5 trillion in assets under management, TIAA serves over 4.7 million individual customers and more than 12,000 institutional clients. Founded in 1918, TIAA invented the variable annuity in 1952 via the College Retirement Equities Fund (CREF) and is known for its TIAA Traditional fixed annuity and lifetime income solutions. TIAA wholly owns Nuveen Investments, a major institutional asset management firm. TIAA serves primarily non-profit organizations, universities, hospitals, and government entities with retirement plans including 403(b), 457(b), and 401(k) plans.
finops:
- has_sources: true
  method: generated
  name: TIAA-CREF Finops
  primary_unit: ''
  service_category: Financial Services
  slug: tiaa-cref-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tiaa-cref.png
json_schemas:
- name: TIAA Retirement Account
  property_count: 10
  slug: tiaa-cref-retirement-account
json_structures:
- name: TIAA-CREF Retirement Account Structure
  property_count: 0
  slug: tiaa-cref-retirement-account-structure
jsonld:
- class_count: 21
  name: Tiaa Cref Context
  property_count: 22
  slug: tiaa-cref-context
layout: provider
modified: '2026-05-03'
name: TIAA-CREF
nav: Providers
network: true
overview: 'TIAA-CREF is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include 403b, Annuities, Asset Management, Fortune 100, and Higher Education.


  The TIAA-CREF catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: TIAA-CREF Plans Pricing
  plan_count: 1
  slug: tiaa-cref-plans-pricing
press:
- date: ''
  title: TIAA Teams Up with Google Cloud to Enhance Client ...
  url: https://www.tiaa.org/public/about-tiaa/news-press/news/2022/09-07
- date: ''
  title: TIAA Launches TIAA gAIt to Delight Clients and Deliver ...
  url: https://www.tiaa.org/public/about-tiaa/news-press/news/2024/07-17
- date: ''
  title: SEC Announces $97 Million Enforcement Action Against ...
  url: https://www.sec.gov/newsroom/press-releases/2021-123
- date: ''
  title: TIAA's Digital, Data, And AI Transformation
  url: https://www.forbes.com/sites/randybean/2023/06/11/tackling-retirement-inequality-tiaas-digital-data-and-ai-transformation/
- date: ''
  title: Participation in TIAA's Lifetime Income Solutions ...
  url: https://www.prnewswire.com/news-releases/participation-in-tiaas-lifetime-income-solutions-accelerates-as-plan-sponsors-embrace-annuity-embedded-defaults-302730672.html
random_paper: 36
rate_limits:
- limit_count: 1
  name: TIAA-CREF Rate Limits
  slug: tiaa-cref-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TIAA-CREF — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tiaa-cref-jsonschema-spectral-rules
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 18.4
      score: 8.0
      weight: 0.15
    base: 16.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.78
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 17.5
    developer_ergonomics: 4.7
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tiaa-cref/tiaa-cref-2026-06-20T195327.png
security:
- kind: domain-security
  name: TIAA-CREF Domain Security
  slug: tiaa-cref-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tiaa-cref
tags:
- 403b
- Annuities
- Asset Management
- Fortune 100
- Higher Education
- Institutional
- Insurance
- Investment
- Non-Profit
- Nuveen
- Retirement
- TIAA
website: https://www.tiaa.org/public
---
