---
access_model:
  confidence: high
  label: Partner-only · Advertising contract + approved feed vendor
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - documentation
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Digital Feeds Program – a closed, partner‑only API for approved feed vendors. Documentation is limited to support pages without a public spec.
  name: Apartments.com API
  slug: apartmentscom-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/apartments-com/hosts/apartments-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apartments-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/apartments-com/integrations/apartments-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apartments-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/apartments-com/vendors/apartments-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apartments-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/apartments-com/security/apartments-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apartments-com-domain-security.yml
- group: design
  href: https://artifacts.apis.io/apartments-com/conformance/apartments-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apartments-com-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://www.apartments.com
- group: company
  title: ''
  type: About
  url: https://www.apartments.com/about
- group: other
  title: ''
  type: Parent
  url: https://www.costargroup.com/about-us/brands/apartmentscom
- group: operate
  title: ''
  type: Support
  url: https://propertyhelp.apartments.com/
- group: docs
  title: ''
  type: Documentation
  url: https://propertyhelp.apartments.com/collection/1044-ils-integrations
- group: docs
  title: ''
  type: Documentation
  url: https://propertyhelp.apartments.com/collection/1201-mls-integrations
- group: docs
  title: ''
  type: Documentation
  url: https://propertyhelp.apartments.com/article/439-what-is-a-feed
- group: docs
  title: ''
  type: Documentation
  url: https://ecom.apartments.com/advertise/resources/listings-feed-program
- group: company
  title: ''
  type: Partners
  url: https://www.apartments.com/advertise/advfeeds
- group: operate
  title: ''
  type: Contact
  url: mailto:Feeds@apartments.com
- group: operate
  title: ''
  type: Support
  url: https://renterhelp.apartments.com/
- group: other
  title: ''
  type: Product
  url: https://www.apartments.com/rental-manager
- group: start
  title: ''
  type: Login
  url: https://www.apartments.com/prosumer/login/
- group: start
  title: ''
  type: SignUp
  url: https://www.apartments.com/rental-manager/list-property-for-rent
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apartments.com/grow/about/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apartments.com/grow/about/privacy-notice
- group: commercial
  title: ''
  type: Legal
  url: https://www.apartments.com/grow/about/legal-terms
- group: operate
  title: ''
  type: Contact
  url: mailto:advertise@apartments.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AptsCom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apartments-com
- group: company
  title: ''
  type: Twitter
  url: https://x.com/apartmentscom
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@apartmentscom
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/apartmentscom/
coverage:
  checked: '2026-12-06'
  detail: Main site blocks bots (403) and API hosts return 403; the renterhelp support page returns HTML without a discoverable spec.
  evidence:
  - status: 403
    url: https://www.apartments.com
  - status: 403
    url: https://api.apartments.com/openapi.json
  - status: 200
    url: https://renterhelp.apartments.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-26'
description: 'Apartments.com is the largest United States rental-listings marketplace, owned by CoStar Group since its 2014 acquisition and operated from Arlington, Virginia as the anchor of the Apartments.com Network — a group of consumer rental sites that also includes ApartmentFinder.com, ApartmentHomeLiving.com, ForRent.com, ForRentUniversity.com, WestsideRentals.com, Apartamentos.com, After55.com and CorporateHousing.com. It sits on the demand side of the US residential value chain as an Internet Listing Service (ILS): apartment owners and property managers buy advertising, and their inventory, availability, pricing, media, concessions and fee data flows in from property management systems (Yardi, RealPage, Entrata, MRI, AppFolio, ResMan, Rent Manager, Funnel, EliseAI and others) rather than from any public API, while leads flow back out to the advertiser''s CRM. Its API posture is closed. Apartments.com publishes no developer portal, no OpenAPI or OData $metadata contract, no SDK,
  no webhooks and no Postman collection; developer.apartments.com, developers.apartments.com and docs.apartments.com do not resolve in DNS, and api.apartments.com resolves only to the same Akamai edge that returns HTTP 403 Access Denied to every non-browser request, including robots.txt. The one documented machine-to-machine seam is the Digital Feeds Program — an approval-and-contract path in which an approved third-party feed vendor syndicates a paying advertiser''s listings into Apartments.com over FTP using an XML listings feed whose specification guide is available only on request to Feeds@apartments.com. A second inbound seam lets licensed agents opt in to rental-listing syndication through their own MLS (Bright MLS, ARMLS, REcolorado, OneKey MLS, SmartMLS, NorthstarMLS, MLS PIN, Garden State MLS, New Jersey MLS and Aspen Glenwood MLS are documented), which requires MLS membership. On RESO, the honest reading is absence rather than "certified but unreachable": Apartments.com does not
  appear anywhere in the RESO certificates list, and its own property-manager help centre returns zero results for "RESO". It is a consumer of MLS rental feeds, not a certified RESO endpoint, and no unlicensed open dataset is published.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apartments-com.png
layout: provider
modified: '2026-07-26'
name: Apartments.com
nav: Providers
network: true
overview: 'Apartments.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, United States, Rentals, Property Listings, and Multifamily.


  Apartments.com''s developer surface includes support, documentation, signup flow, legal docs, YouTube channel, and 23 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 15.1
      score: 12.7
      weight: 0.15
    base: 16.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.5
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apartments-com/apartments-com-2026-08-07T161441.png
security:
- kind: authentication
  name: Apartments.com Authentication
  slug: apartments-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Apartments.com Domain Security
  slug: apartments-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: apartments-com
tags:
- Real Estate
- United States
- Rentals
- Property Listings
- Multifamily
- Internet Listing Service
- Listings Syndication
- Property Management
- MLS
- PropTech
- CoStar Group
website: https://www.apartments.com
---
