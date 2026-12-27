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
- description: Life insurance, annuities, and retirement products offered by Western & Southern Life Insurance Company. Customers can access account information, policy details, and manage their coverage through dig
  name: Western & Southern Life
  slug: western-southern-life
- description: Gerber Life Insurance Company (a W&S subsidiary) provides term life, whole life, accident protection, and college savings plans for families and children.
  name: Gerber Life Insurance
  slug: gerber-life
- description: 'Touchstone Investments provides mutual funds, separate accounts, and investment management services. Asset managers and advisors integrate fund data, performance, and documentation through the firm''s '
  name: Touchstone Investments
  slug: touchstone-investments
- description: Fort Washington Investment Advisors is the institutional asset management arm of Western & Southern, providing portfolio management and alternative investment strategies to institutional clients and i
  name: Fort Washington Investment Advisors
  slug: fort-washington-investment
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/western-and-southern-financial/plans/western-and-southern-financial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/western-and-southern-financial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/western-and-southern-financial/rate-limits/western-and-southern-financial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/western-and-southern-financial-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/western-and-southern-financial/finops/western-and-southern-financial-finops.yml
  title: ''
  type: FinOps
  url: finops/western-and-southern-financial-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.westernsouthern.com/about/newsroom
- group: auth
  href: https://artifacts.apis.io/western-and-southern-financial/security/western-and-southern-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/western-and-southern-financial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.westernsouthern.com
- group: company
  title: ''
  type: About
  url: https://www.westernsouthern.com/about
- group: start
  title: ''
  type: Portal
  url: https://www.westernsouthern.com/about/family-of-companies
- group: operate
  title: ''
  type: Contact
  url: https://www.westernsouthern.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.westernsouthern.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.westernsouthern.com/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/western-&-southern-financial-group
- group: other
  href: https://artifacts.apis.io/western-and-southern-financial/privacy/western-and-southern-financial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/western-and-southern-financial-privacy-policy.yml
description: Western & Southern Financial Group is a diversified family of financial services companies headquartered in Cincinnati, Ohio, offering life insurance, annuities, mutual funds, asset management, and other financial products through multiple subsidiary brands including Western & Southern Life, Gerber Life, Columbus Life, and Fort Washington Investment Advisors.
finops:
- has_sources: true
  method: generated
  name: Western And Southern Financial Finops
  primary_unit: ''
  service_category: Insurance
  slug: western-and-southern-financial-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/western-and-southern-financial.png
json_schemas:
- name: Annuity Contract
  property_count: 13
  slug: western-and-southern-financial-annuity
- name: Insurance Policy
  property_count: 13
  slug: western-and-southern-financial-policy
json_structures:
- name: Western And Southern Financial Policy Structure
  property_count: 0
  slug: western-and-southern-financial-policy-structure
jsonld:
- class_count: 5
  name: Western And Southern Financial Context
  property_count: 25
  slug: western-and-southern-financial-context
layout: provider
modified: '2026-10-06'
name: Western And Southern Financial
nav: Providers
network: true
overview: 'Western And Southern Financial is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Life Insurance, Asset Management, Annuities, and Retirement.


  The Western And Southern Financial catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Western And Southern Financial''s developer surface includes engineering blog, developer portal, and 11 more developer resources.'
plans:
- name: Western And Southern Financial Plans Pricing
  plan_count: 1
  slug: western-and-southern-financial-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Western And Southern Financial Rate Limits
  slug: western-and-southern-financial-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Western And Southern Financial — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: western-and-southern-financial-jsonschema-spectral-rules
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.92
      facet: regulatory
      mean: 16.6
      score: 10.5
      weight: 0.15
    base: 19.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.55
  coverage:
    artifact_dirs: 13
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 9.8
    contract_quality: 17.5
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/western-and-southern-financial/western-and-southern-financial-2026-06-20T201402.png
security:
- kind: domain-security
  name: Western And Southern Financial Domain Security
  slug: western-and-southern-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: western-and-southern-financial
tags:
- Financial Services
- Life Insurance
- Asset Management
- Annuities
- Retirement
- Children
website: https://www.westernsouthern.com
---
