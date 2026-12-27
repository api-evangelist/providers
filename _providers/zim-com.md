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
  href: https://artifacts.apis.io/zim-com/security/zim-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zim-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zim.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.zim.com
- group: operate
  title: ''
  type: APISupport
  url: https://www.zim.com/contact-us/zim-api-support
- group: commercial
  title: ''
  type: APITerms
  url: https://www.zim.com/help/api-terms-and-conditions
- group: build
  title: ''
  type: Tools
  url: https://www.zim.com/tools
- group: other
  title: ''
  type: TrackShipment
  url: https://www.zim.com/tools/track-a-shipment
- group: build
  title: ''
  type: EDIIntegrations
  url: https://www.zim.com/tools/ecommerce-partners
- group: other
  title: ''
  type: MyZIM
  url: https://www.zim.com/tools/myzim-personal-area
- group: other
  title: ''
  type: eBL
  url: https://www.zim.com/tools/ebl
- group: other
  title: ''
  type: ZIMonitor
  url: https://www.zim.com/tools/zimonitor
- group: other
  title: ''
  type: MobileApp
  url: https://www.zim.com/tools/zim-mobile-app
- group: other
  title: ''
  type: BookingRequirements
  url: https://www.zim.com/customer-updates/booking-request-requirements
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.zim.com
- group: operate
  title: ''
  type: PressReleases
  url: https://www.zim.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.zim.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.zim.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zim
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ZIM_Update
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/ZIMIntegrated
created: '2026-05-25'
description: 'ZIM Integrated Shipping Services Ltd. (NYSE: ZIM) is a global container liner shipping company founded in 1945 and headquartered in Haifa, Israel. ZIM operates in more than 90 countries, serving over 30,000 customers across more than 300 ports worldwide with a differentiated global-niche strategy focused on agile fleet management and select trade lanes. The company is publicly traded on the New York Stock Exchange and, as of 2026, is the subject of a pending acquisition by Hapag-Lloyd at approximately $35.00 per share. ZIM''s digital surface includes the myZIM customer area, ZIMonitor cargo visibility, an electronic Bill of Lading (eB/L) service, a Draft B/L tool, EDI integrations for booking and shipping instructions, a mobile application, and a developer API portal at api.zim.com hosted on Microsoft Azure API Management. Access to the ZIM API requires registering through ZIM API Support and obtaining a security token; rate limits are set per organization at registration.
  No public OpenAPI specification, SDKs, or GitHub organization are published, so ZIM is profiled here as a Tier-3 catalog entry pending spec disclosure or partner access.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zim-com.png
layout: provider
modified: '2026-05-25'
name: ZIM Integrated Shipping Services
nav: Providers
network: true
overview: 'ZIM Integrated Shipping Services is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Shipping, Container Shipping, Ocean Freight, Logistics, and Supply Chain.


  ZIM Integrated Shipping Services'' developer surface includes tooling, YouTube channel, and 18 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.93
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 4.9
  provenance: null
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
screenshot: https://apis.io/screenshots/zim-com/zim-com-2026-06-20T201909.png
security:
- kind: domain-security
  name: ZIM Integrated Shipping Services Domain Security
  slug: zim-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zim-com
tags:
- Shipping
- Container Shipping
- Ocean Freight
- Logistics
- Supply Chain
- Maritime
- Container Tracking
- EDI
- Electronic Bill of Lading
- Cargo Visibility
- Israel
- Transportation
website: https://www.zim.com
---
