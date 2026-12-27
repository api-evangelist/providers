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
- description: MSC provides a Direct Integrations program with REST APIs and EDI for shipment management, track & trace, booking, and instant quote.
  name: MSC API
  slug: msc-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/msc-cargo/hosts/msc-cargo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/msc-cargo-hosts.yml
- group: build
  href: https://artifacts.apis.io/msc-cargo/integrations/msc-cargo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/msc-cargo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/msc-cargo/vendors/msc-cargo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/msc-cargo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/msc-cargo/security/msc-cargo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/msc-cargo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.msc.com
- group: company
  title: ''
  type: About
  url: https://www.msc.com/en/about-us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developerportal.msc.com/
- group: other
  title: ''
  type: APICatalogue
  url: https://developerportal.msc.com/api-catalogue
- group: other
  title: ''
  type: APIDetails
  url: https://developerportal.msc.com/api-details/
- group: docs
  title: ''
  type: EDIGuidelines
  url: https://developerportal.msc.com/edi-guideline
- group: operate
  title: ''
  type: FAQ
  url: https://developerportal.msc.com/faq
- group: other
  title: ''
  type: Subscription
  url: https://developerportal.msc.com/subscription
- group: build
  title: ''
  type: DirectIntegrations
  url: https://www.msc.com/en/solutions/digital-solutions/direct-integrations
- group: other
  title: ''
  type: eBusiness
  url: https://www.msc.com/en/ebusiness
- group: docs
  title: ''
  type: eDocs
  url: https://www.msc.com/en/about-us/edocs
- group: other
  title: ''
  type: TrackAndTrace
  url: https://www.msc.com/en/track-a-shipment
- group: other
  title: ''
  type: InstantQuote
  url: https://www.msc.com/en/newsroom/press-releases/2020/july/msc-introduces-instant-quote-function-for-online-cargo-bookings
- group: start
  title: ''
  type: TrackAndTraceOnboarding
  url: https://developerportal.msc.com/content/TnT_Subscription_Customer_Onboarding.pdf
- group: other
  title: ''
  type: BookingConfirmationX12301
  url: https://developerportal.msc.com/content/MSC_MIG_X12_301_Booking_Confirmation.pdf
- group: company
  title: ''
  type: BlogAdoptsDCSACommercialScheduleAPI
  url: https://www.msc.com/en/lp/blog/technology/msc-adopts-dcsa-commercial-schedule-api
- group: company
  title: ''
  type: Newsroom
  url: https://www.msc.com/en/newsroom
- group: other
  title: ''
  type: Solutions
  url: https://www.msc.com/en/solutions
- group: other
  title: ''
  type: DigitalSolutions
  url: https://www.msc.com/en/solutions/digital-solutions
- group: other
  title: ''
  type: Sustainability
  url: https://www.msc.com/en/sustainability
- group: company
  title: ''
  type: Careers
  url: https://www.msc.com/en/careers
- group: operate
  title: ''
  type: ContactUs
  url: https://www.msc.com/en/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mediterranean-shipping-company
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/MSCCargo
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@MSCCargo
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Mediterranean_Shipping_Company
- group: docs
  title: ''
  type: Documentation
  url: https://developerportal.msc.com/
coverage:
  checked: '2026-12-10'
  detail: Developer portal pages are JavaScript‑rendered SPAs, so no machine‑readable spec is exposed.
  evidence:
  - status: 200
    url: https://developerportal.msc.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25'
description: 'MSC (Mediterranean Shipping Company) is a privately-held, family-owned global container shipping and logistics group headquartered in Geneva, Switzerland, founded in 1970 by Gianluigi Aponte and now led by CEO Soren Toft under the Aponte-Diamant family. MSC is the world''s largest container shipping line by fleet size and capacity, operating roughly 900 cargo vessels with a combined intake of about 7 million TEU and controlling more than a fifth of global container capacity as of late 2025. The carrier offers a portfolio of digital shipment-management products through its myMSC e-business platform — including Instant Quote for online rate generation, online booking, electronic Bill of Lading and Sea Waybill issuance via eDocs, container Track & Trace, and the myMSC mobile app — and exposes a Direct Integrations program for shippers, freight forwarders, and NVOCCs that combines REST APIs and EDI message exchange. The MSC Developer Portal (developerportal.msc.com), hosted on
  Microsoft Azure API Management, publishes documentation and EDI message implementation guides for products such as the DCSA-aligned Track & Trace API (v1.2 and v2.2), Booking, Booking Confirmation (X12 301 / EDIFACT IFTMIN), and Shipping Instructions, alongside ANSI X12 and EDIFACT IFTMIN / IFTMBC / COPRAR reference documents. MSC also runs direct-integration partnerships with INTTRA, Infor Nexus, and CargoSmart. API and EDI access is not self-service: prospective integrators must submit a Direct Integration request, and fees may apply.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/msc-cargo.png
layout: provider
modified: '2026-05-25'
name: MSC Mediterranean Shipping Company
nav: Providers
network: true
overview: 'MSC Mediterranean Shipping Company is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Shipping, Container Shipping, Ocean Freight, Logistics, and Supply Chain.


  MSC Mediterranean Shipping Company''s developer surface includes FAQ, YouTube channel, documentation, and 28 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 7.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/msc-cargo/msc-cargo-2026-08-07T184417.png
security:
- kind: domain-security
  name: MSC Mediterranean Shipping Company Domain Security
  slug: msc-cargo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: msc-cargo
tags:
- Shipping
- Container Shipping
- Ocean Freight
- Logistics
- Supply Chain
- Maritime
- Cargo
- Bill of Lading
- Track and Trace
- Booking
- Instant Quote
- EDI
- EDIFACT
- IFTMIN
- DCSA
- Direct Integrations
- myMSC
- EDocs
- Geneva
website: https://www.msc.com
---
