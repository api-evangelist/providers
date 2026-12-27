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
api_count: 3
apis:
- description: REST API described on the public Rentsync Partners portal (branded "LIFT System API") as giving partners "access to the underlying data structures of the LIFT System" with "detailed Canadian rental in
  name: Rentsync Partners REST API
  slug: rentsync-partners-rest-api
- description: Ad syndication API described on the public Rentsync Partners portal as programming interfaces used to "interact with rental industry professionals using Rentsync's Ad Syndication to manage their onlin
  name: Rentsync Ad Syndication API
  slug: rentsync-ad-syndication-api
- description: Search API described on the public Rentsync Partners portal as a way to "query the LIFT platform for specific information", positioned by the vendor as "a great way to get data for mapping application
  name: Rentsync Search API
  slug: rentsync-search-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://rentals.ca/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://rentals.ca/blog/feed
- group: auth
  href: https://artifacts.apis.io/rentals-ca/security/rentals-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rentals-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rentals.ca/
- group: start
  title: ''
  type: Portal
  url: https://partners.rentsync.ca/
- group: start
  title: ''
  type: Signup
  url: https://partners.rentsync.ca/users/sign_up
- group: start
  title: ''
  type: Login
  url: https://partners.rentsync.ca/users/sign_in
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rentals.ca/
- group: company
  title: ''
  type: Blog
  url: https://rentals.ca/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/rentals.ca
- group: company
  title: ''
  type: Website
  url: https://rentsync.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rentsync.com/integrations
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rentsync.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rentsync.com/terms-of-use
- group: agent
  href: https://artifacts.apis.io/rentals-ca/llms/rentals-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rentals-ca-llms.txt
- group: commercial
  href: https://artifacts.apis.io/rentals-ca/terms/rentals-ca-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rentals-ca-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rentals-ca/privacy/rentals-ca-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rentals-ca-privacy-policy.yml
created: '2026-07-26'
description: 'Rentals.ca is a Toronto-headquartered residential rental marketplace and the flagship brand of the Rentals.ca Network, which also operates Rentfaster.ca, Louer.ca, Rentboard.ca, RentCanada.com and TorontoRentals.com across more than 100 Canadian cities. The network is owned and operated by Rentsync (formerly Landlord Web Solutions Inc.), which also acquired the research firm Urbanation in January 2026 and co-publishes the monthly Rentals.ca / Urbanation National Rent Report; Rentals.ca listing data also feeds a Statistics Canada rental housing index. In the Canadian real estate value chain it sits on the rentals side of the market, outside CREA''s REALTOR.ca and Data Distribution Facility, which syndicate member boards'' for-sale listings. Its API posture is honest but closed: rentals.ca itself publishes no developer portal, no OpenAPI, and no documented public endpoint, and the entire consumer site sits behind a Cloudflare managed challenge that returns HTTP 403 to anonymous
  clients. The real developer surface belongs to the parent, at the Rentsync Partners portal (partners.rentsync.ca, branded "LIFT System API"), which publicly names a REST API, an Ad Syndication API and a Search API but places all documentation behind an account whose registration form requires a written application explaining what you intend to build. There is no RESO Web API or Data Dictionary certification, no OData $metadata document, no Universal Property Identifier, and no open dataset published by the company.'
image: https://rentals.ca/static/fe/img/favicon/apple-touch-icon.png
layout: provider
modified: '2026-10-06'
name: Rentals.ca
nav: Providers
network: true
overview: 'Rentals.ca is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Canada, Rentals, Property Listings, and Rental Marketplace.


  Rentals.ca''s developer surface includes engineering blog, developer portal, signup flow, documentation, and 13 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.73
      facet: regulatory
      mean: 20.6
      score: 9.1
      weight: 0.15
    base: 19.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 69.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rentals-ca/rentals-ca-2026-09-02T153431.png
security:
- kind: domain-security
  name: Rentals.ca Domain Security
  slug: rentals-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rentals-ca
tags:
- Real Estate
- Canada
- Rentals
- Property Listings
- Rental Marketplace
- PropTech
- Listing Syndication
- Market Data
website: https://rentals.ca/
---
