---
access_model:
  confidence: high
  label: No published developer surface · contact only
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - probes
  - website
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
  href: https://artifacts.apis.io/savills/security/savills-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/savills-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.savills.com/
- group: company
  title: Savills United Kingdom
  type: Website
  url: https://www.savills.co.uk/
- group: company
  title: Savills United States
  type: Website
  url: https://www.savills.us/
- group: other
  title: Savills Property Search
  type: PropertySearch
  url: https://search.savills.com/list
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.savills.com/
- group: other
  title: Insight & Opinion
  type: Research
  url: https://www.savills.com/insight-and-opinion/
- group: operate
  title: ''
  type: Contact
  url: https://www.savills.com/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/savills
- group: other
  title: Savills Investment Management
  type: Subsidiary
  url: https://savillsim.com/
- group: company
  title: Savills Global Blog
  type: Blog
  url: https://www.savills.com/blog/
- group: company
  title: Savills UK Blog
  type: Blog
  url: https://www.savills.co.uk/blog/
- group: company
  title: ''
  type: News
  url: https://www.savills.com/news/
- group: company
  title: ''
  type: Careers
  url: https://www.savills.com/why-savills/careers.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.savills.com/footer/privacy-policy.aspx
- group: commercial
  title: Terms and Conditions
  type: TermsOfService
  url: https://www.savills.com/footer/terms-and-conditions.aspx
- group: other
  title: ''
  type: SiteMap
  url: https://www.savills.com/footer/site-map.aspx
- group: agent
  href: https://artifacts.apis.io/savills/llms/savills-llms.txt
  title: Generated llms.txt
  type: LLMsTxt
  url: llms/savills-llms.txt
- group: commercial
  href: https://artifacts.apis.io/savills/terms/savills-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/savills-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/savills/privacy/savills-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/savills-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/savills/eligibility/savills-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/savills-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/savills/data-license/savills-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/savills-data-license.yml
created: '2026-07-26'
description: 'Savills plc is a London-headquartered global real estate advisor, established in 1855, listed on the London Stock Exchange, with more than 42,000 people in over 70 countries. It sits on the advisory side of the property value chain rather than the data-platform side: commercial and prime residential agency, transaction advisory and capital markets, valuation and professional services, building and project consultancy, property and facilities management, rural and agricultural advisory, occupier services, the Savills Research publication programme, and a separate fund manager in Savills Investment Management. Its home market is the United Kingdom, where there is no MLS and no cooperative listing standard — residential stock reaches consumers through the Rightmove and Zoopla duopoly by way of agency CRM software (Reapit, Alto, Street, Apex27) rather than a shared cooperative pool. Savills is a supplier into that pipe, not an operator of it. Its API posture is the honest null
  case for this sector. Savills publishes no developer portal, no API documentation, no SDK, no Postman collection and no machine-readable contract of any kind: developer., developers., docs. and apis.savills.com do not resolve, /developers, /api, /docs, /openapi.json, /swagger.json and /api-docs on savills.com, savills.co.uk and savills.us all return 404, and no OpenID Connect discovery document is served. Undocumented internal service hosts do exist behind the consumer property search — livev6-searchapi, livev6-authentication and livev6-profile.savills.com, named in the search application''s own endpoints.js — but every one of them returns 404 to an anonymous client and none is described anywhere public. There is no RESO Web API or Data Dictionary certification, no OData $metadata document and no Universal Property Identifier anywhere in the Savills estate; RESO is a North American NAR/MLS construct and the UK has nothing to certify against. Savills publishes no open data either — its
  research output is PDF and web narrative, and the genuinely open UK property layer belongs to the public sector (HM Land Registry Price Paid Data and Ordnance Survey), not to the brokerage. For a developer there is no gate to pass, because there is no door: the only published route is the corporate contact form.'
image: https://www.savills.com/favicon-32x32.png
layout: provider
modified: '2026-07-26'
name: Savills
nav: Providers
network: true
overview: 'Savills is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, United Kingdom, Commercial Real Estate, Property Listings, and Valuation.


  Savills'' developer surface includes engineering blog, product news, and 20 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 12.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.2
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/savills/savills-2026-09-02T154447.png
security:
- kind: domain-security
  name: Savills Domain Security
  slug: savills-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: savills
tags:
- Real Estate
- United Kingdom
- Commercial Real Estate
- Property Listings
- Valuation
- Property Management
- Brokerage
- Rentals
- PropTech
- Investment Management
website: https://www.savills.com/
---
