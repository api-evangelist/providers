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
- description: Mars exposes a public Azure-API-Management developer portal at developer.mars.com that hosts APIs and API Products for partners, suppliers, and B2B integrations. The catalog itself sits behind a regis
  name: Mars Developer Portal
  slug: developer-portal
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/mars/plans/mars-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mars-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mars/rate-limits/mars-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mars-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mars/finops/mars-finops.yml
  title: ''
  type: FinOps
  url: finops/mars-finops.yml
- group: auth
  href: https://artifacts.apis.io/mars/security/mars-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mars-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mars
- group: company
  title: ''
  type: Website
  url: https://www.mars.com/
- group: company
  title: ''
  type: AboutUs
  url: https://www.mars.com/about
- group: other
  title: ''
  type: Brands
  url: https://www.mars.com/made-by-mars
- group: company
  title: ''
  type: News
  url: https://www.mars.com/news-and-stories
- group: other
  title: ''
  type: Sustainability
  url: https://www.mars.com/sustainability-plan
- group: company
  title: ''
  type: Careers
  url: https://www.mars.com/careers
- group: other
  title: ''
  type: SupplierGateway
  url: https://www.mars.com/suppliers
- group: other
  title: ''
  type: PetCare
  url: https://www.marspetcare.com/
- group: other
  title: ''
  type: RoyalCanin
  url: https://www.royalcanin.com/
- group: other
  title: ''
  type: Banfield
  url: https://www.banfield.com/
- group: other
  title: ''
  type: VCAAnimalHospitals
  url: https://vcahospitals.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.mars.com/
- group: company
  title: ''
  type: Blog
  url: https://www.mars.com/news-and-stories
created: '2026-05-05'
description: Mars, Incorporated is one of the world's largest privately held companies, producing confectionery, pet food, food, and providing veterinary care. The company owns iconic brands including M&M's, Snickers, Twix, Milky Way, Skittles, Wrigley, Orbit, Extra, Pedigree, Whiskas, Royal Canin, IAMS, and Sheba, and operates Mars Petcare clinical brands including Banfield Pet Hospital, VCA Animal Hospitals, BluePearl, and Antech Diagnostics. Mars operates in over 80 countries. Mars operates a public Azure-API-Management developer portal at developer.mars.com for partner and B2B integrations, alongside closed channels such as the Mars Supplier Gateway.
finops:
- has_sources: false
  method: generated
  name: Mars Finops
  primary_unit: ''
  service_category: API
  slug: mars-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mars.png
layout: provider
modified: '2026-05-16'
name: Mars
nav: Providers
network: true
overview: 'Mars is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Confectionery, Consumer Packaged Goods, Food, Pet Care, and Pet Food.


  Mars'' developer surface includes product news, engineering blog, and 16 more developer resources.'
plans:
- name: Mars Plans Pricing
  plan_count: 1
  slug: mars-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: Mars Rate Limits
  slug: mars-rate-limits
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 10.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.9
  coverage:
    artifact_dirs: 8
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mars/mars-2026-06-20T185004.png
security:
- kind: domain-security
  name: Mars Domain Security
  slug: mars-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mars
tags:
- Confectionery
- Consumer Packaged Goods
- Food
- Pet Care
- Pet Food
- Veterinary
- Food and Beverage
website: https://www.mars.com/
---
