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
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/ellis-coffee/security/ellis-coffee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ellis-coffee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.elliscoffee.com
- group: company
  title: ''
  type: Blog
  url: https://www.elliscoffee.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.elliscoffee.com/contact
- group: start
  title: ''
  type: OrderPortal
  url: https://deliver.elliscoffee.com
- group: start
  title: ''
  type: ServicePortal
  url: https://onupkeep.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ellis-coffee-company
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/elliscoffee
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/EllisCoffeeCompany
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/elliscoffee_1854
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/elliscoffee
- group: other
  title: ''
  type: Customers
  url: ''
created: '2026-05-23'
description: Ellis Coffee Company is a Philadelphia-based wholesale coffee roaster founded in 1854 and now in its fourth generation of family ownership. Ellis supplies coffee, tea, hot chocolate, brewing equipment, and POS materials to restaurants, hotels, resorts, office coffee service (OCS) programs, convenience stores, universities, distributors, and vending operators. Customers place and manage orders through deliver.elliscoffee.com and request brewing equipment service through the OnUpkeep portal. Ellis Coffee Company does not publish a public developer API, OpenAPI definition, webhook program, SDK, or status page.
features:
- description: Whole bean, ground, flavored, espresso, cold brew, filter pack, and E-Cup coffee programs roasted in Philadelphia
  name: Coffee Roasting
- description: Sweet Brew Tea and Lemonades, hot chocolate, and Smartfruit Refreshers for foodservice and office accounts
  name: Tea And Beverages
- description: Brewing equipment placement and service through the OnUpkeep service portal
  name: Equipment And Service
- description: Sustainable coffee sourcing options across the wholesale catalog
  name: Sustainability Programs
- description: Point-of-sale materials and branded signage supplied to wholesale customers
  name: POS And Signage
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ellis-coffee.png
layout: provider
modified: '2026-05-23'
name: Ellis Coffee Company
nav: Providers
network: true
overview: 'Ellis Coffee Company is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Coffee, Beverages, Food Service, Wholesale, and Hospitality.


  Ellis Coffee Company''s developer surface includes engineering blog, YouTube channel, and 9 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.18
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ellis-coffee/ellis-coffee-2026-06-20T180617.png
security:
- kind: domain-security
  name: Ellis Coffee Company Domain Security
  slug: ellis-coffee-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ellis-coffee
tags:
- Coffee
- Beverages
- Food Service
- Wholesale
- Hospitality
use_cases:
- description: Wholesale coffee, tea, and equipment supply for restaurant and quick-service operators
  name: Restaurant Coffee Programs
- description: Branded coffee programs for hotels, resorts, and hospitality groups
  name: Hotel And Resort Beverage Service
- description: Office Coffee Service (OCS) programs with brewing equipment and recurring delivery
  name: Office Coffee Service
- description: C-store coffee programs including filter pack and flavored coffee
  name: Convenience Store Coffee
- description: Coffee supply for university dining services and vending operators
  name: University And Vending
website: https://www.elliscoffee.com
---
