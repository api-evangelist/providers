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
api_count: 1
apis:
- description: Evri does not publish a public developer API; the site provides business portals and help centre but no machine‑readable API specification.
  name: Evri API
  slug: evri-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/evri/conformance/evri-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evri-conformance.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evri.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evri.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/evri/hosts/evri-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evri-hosts.yml
- group: build
  href: https://artifacts.apis.io/evri/integrations/evri-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/evri-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/evri/vendors/evri-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evri-vendors.yml
- group: build
  href: https://artifacts.apis.io/evri/packages/evri-packages.yml
  title: ''
  type: SDKs
  url: packages/evri-packages.yml
- group: build
  href: https://artifacts.apis.io/evri/packages/evri-packages.yml
  title: ''
  type: Packages
  url: packages/evri-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.evri.com/sign-in
- group: auth
  href: https://artifacts.apis.io/evri/security/evri-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evri-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.evri.com/news
- group: company
  title: ''
  type: Website
  url: https://www.evri.com/
- group: start
  title: Evri Business Portal
  type: BusinessPortal
  url: https://business.evri.com/
- group: docs
  title: Help Centre
  type: Documentation
  url: https://www.evri.com/help-and-support/help-centre
- group: other
  title: Business Accounts
  type: BusinessAccounts
  url: https://www.evri.com/business-accounts
- group: build
  title: Bulk Send Marketplace Connectors
  type: Integrations
  url: https://www.evri.com/our-services/bulk-send
- group: other
  title: International Send
  type: InternationalServices
  url: https://www.evri.com/international-send
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://www.evri.com/responsible-disclosure-policy
- group: auth
  title: ''
  type: Security
  url: https://www.evri.com/cyber-security
- group: operate
  title: ''
  type: StatusPage
  url: https://www.evri.com/service-status
- group: other
  title: Track a Parcel
  type: Tracking
  url: https://www.evri.com/track-a-parcel
- group: company
  title: ''
  type: About
  url: https://www.evri.com/about-us
- group: other
  title: ''
  type: Leadership
  url: https://www.evri.com/leadership
- group: other
  title: ''
  type: AnnualReports
  url: https://www.evri.com/annual-reports
- group: company
  title: ''
  type: Press
  url: https://www.evri.com/press
coverage:
  checked: '2026-12-08'
  detail: Evri provides no public developer portal or machine‑readable API specification; only a health check endpoint is reachable.
  evidence:
  - status: 404
    url: https://api.evri.com/health
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-30'
description: 'Evri is the United Kingdom''s largest dedicated parcel delivery company, formerly Hermes UK, headquartered in Leeds and majority owned by Apollo-managed funds. Following the CMA-cleared 2025 merger with DHL eCommerce UK, the combined group delivers more than a billion parcels a year across a courier network of 30,000+ couriers and van drivers, thousands of ParcelShops and lockers, and domestic, returns and international services for retailers and marketplace sellers. Evri sits at the last-mile end of the supply chain — the carrier a shipper, retailer or e-commerce platform hands a parcel to for final delivery in the UK. Its API posture is customer-contract portal only: Evri publishes no developer portal, no public API reference and no machine-readable specification. The host api.evri.com resolves to a live Tyk API Gateway (5.13.0) whose only publicly reachable path is an unauthenticated health check; every other probed path returns 404 and no listen path is discoverable without
  credentials. Shipment, label, ParcelShop, Print in Store and tracking credentials are issued by an Evri account manager or sales representative to contracted Corporate or Business accounts, with sandbox and production credentials handed over by email. In practice most integrators reach Evri indirectly through shipping-API aggregators such as EasyPost, ShipEngine / ShipStation, Sendcloud, AfterShip and Intersoft Sapient rather than directly.'
layout: provider
modified: '2026-10-06'
name: Evri
nav: Providers
network: true
overview: 'Evri is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Supply Chain, United Kingdom, Parcel, and Last Mile Delivery.


  Evri''s developer surface includes engineering blog, documentation, and 23 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 17.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.86
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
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
  previous_composite: 17.9
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evri/evri-2026-08-07T165054.png
security:
- kind: domain-security
  name: Evri Domain Security
  slug: evri-domain-security
  summary_line: TLSv1.3 · DMARC
slug: evri
tags:
- Logistics
- Supply Chain
- United Kingdom
- Parcel
- Last Mile Delivery
- Couriers
- Track and Trace
- Returns
- E-Commerce
- Shipping
website: https://www.evri.com/
---
