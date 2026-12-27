---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/freight-farms/security/freight-farms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freight-farms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freightfarms.com/
- group: company
  title: ''
  type: Blog
  url: https://freightfarms.com/blog-home
- group: operate
  title: ''
  type: Support
  url: https://freightfarms.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://freightfarms.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.freightfarms.com/terms-conditions-of-sale-growcer
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thegrowcer.ca/privacy-policy
- group: company
  title: ''
  type: About
  url: https://freightfarms.com/company
- group: commercial
  href: https://artifacts.apis.io/freight-farms/terms/freight-farms-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/freight-farms-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/freight-farms/privacy/freight-farms-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/freight-farms-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/freight-farms/eligibility/freight-farms-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/freight-farms-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/freight-farms/data-license/freight-farms-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/freight-farms-data-license.yml
created: '2026-07-17'
description: Freight Farms is a Boston-based vertical farming company that builds the Greenery container farm, a commercial-scale, modular, hydroponic farm assembled inside a shipping container so growers can produce hyper-local produce 365 days a year in any climate. Its Farmhand software platform provides remote farm control, farm data analytics and insights, crop planning, and pre-set growing recipes, backed by certified training, onboarding, logistics, and technical support. The company reports 800+ farms across 50 U.S. states and 3 territories and 2,100+ farmers in 42 countries. Freight Farms currently publishes no public developer API, portal, or OpenAPI surface; this API Evangelist profile captures its public web, brand, and legal properties plus a domain-security probe while a programmatic surface is monitored for.
image: https://static1.squarespace.com/static/54ec7e4fe4b0866fef062b8b/t/69f391f8319a0c25a7126301/1777570296467/FREIGHT+FARMS_Logo-RGB-BLACK.png?format=1500w
layout: provider
modified: '2026-07-19'
name: Freight Farms
nav: Providers
network: true
overview: 'Freight Farms is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vertical Farming, Agriculture, AgTech, and Hydroponics.


  Freight Farms'' developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freight-farms/freight-farms-2026-07-25T215156.png
security:
- kind: domain-security
  name: Freight Farms Domain Security
  slug: freight-farms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freight-farms
tags:
- Company
- Vertical Farming
- Agriculture
- AgTech
- Hydroponics
- Controlled Environment Agriculture
- Container Farming
- Farm Automation
- IoT
- Food Technology
website: https://freightfarms.com/
---
