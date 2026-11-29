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
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/noon/security/noon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.noon.com
- group: company
  title: ''
  type: WebsiteUAE
  url: https://www.noon.com/uae-en/
- group: company
  title: ''
  type: WebsiteKSA
  url: https://www.noon.com/saudi-en/
- group: company
  title: ''
  type: WebsiteEgypt
  url: https://www.noon.com/egypt-en/
- group: other
  title: ''
  type: NoonFood
  url: https://food.noon.com/uae-en/
- group: other
  title: ''
  type: NoonMinutes
  url: https://minutes.noon.com/uae-en/
- group: other
  title: ''
  type: NoonPay
  url: https://www.noonpayments.com
- group: start
  title: ''
  type: SellerPortal
  url: https://sell.withnoon.com/en/
- group: start
  title: ''
  type: PartnersPortal
  url: https://partners.noon.com
- group: company
  title: ''
  type: FoodPartners
  url: https://food-partners.noon.com/
- group: operate
  title: ''
  type: SellerHelpCenter
  url: https://support.noon.partners/portal/en/kb/seller-help-center
- group: docs
  title: ''
  type: FBPIDocumentation
  url: https://support.noon.partners/portal/en/kb/articles/fulfilled-by-partner-integration-a-comprehensive-guide
- group: operate
  title: ''
  type: CustomerHelp
  url: https://help.noon.com/portal/en/home
- group: operate
  title: ''
  type: MinutesHelp
  url: https://helpminutes.noon.com/
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.noon.buyerapp
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/noon-shopping-food-grocery/id1269038866
- group: company
  title: ''
  type: Careers
  url: https://careers.noon.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nooncom
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/noon
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/noon/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@noon
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/noon/
created: '2026-05-24'
description: Noon is a Dubai-headquartered e-commerce marketplace and digital ecosystem launched in 2017 as a joint venture between Saudi Arabia's Public Investment Fund and Emirati businessman Mohamed Alabbar. Frequently described as the Amazon of the MENA region, Noon operates as the leading online shopping destination across the Kingdom of Saudi Arabia, the United Arab Emirates, and Egypt, offering electronics, mobiles, fashion, beauty, home, appliances, baby, and grocery categories through a hybrid first-party and third-party seller marketplace. Beyond the core marketplace, Noon has expanded into a lifestyle super-app spanning Noon Food (quick-service restaurant delivery competing with Talabat and Deliveroo), Noon Daily (next-day grocery delivery), Noon Minutes (15-minute instant grocery and essentials delivery), Noon Pay and the Noon mobile wallet (QR payments, bill pay, and a co-branded credit card), Noon VIP (loyalty/subscription), NowNow (on-demand delivery in KSA), and SIVVI (acquired
  regional fashion brand). Noon operates its own last-mile logistics arm and warehouses across the region, and provides a Fulfilled by Partner Integration (FBPI) program with commercial APIs that allow third-party sellers and channel-integration partners (ChannelEngine, Unicommerce, Vinculum, Ecom Energize and others) to programmatically publish catalog, sync inventory, and manage shipments. These APIs are gated to onboarded sellers and certified integrators inside the noon.partners environment — there is no general public developer portal, no published OpenAPI specification, and no Noon-maintained SDKs, CLIs, or open-source repositories.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/noon.png
layout: provider
modified: '2026-05-24'
name: Noon
nav: Providers
network: true
overview: 'Noon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Marketplace, Retail, Online Shopping, and MENA.


  Noon''s developer surface includes YouTube channel and 22 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 1.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 19.5
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.9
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    - saudi-arabia
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - middle-east
    - north-africa
  previous_composite: 1.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/noon/noon-2026-08-07T185509.png
security:
- kind: domain-security
  name: Noon Domain Security
  slug: noon-domain-security
  summary_line: TLSv1.3 · DMARC
slug: noon
tags:
- E-Commerce
- Marketplace
- Retail
- Online Shopping
- MENA
- Middle East
- United Arab Emirates
- Saudi Arabia
- Egypt
- Dubai
- Sellers
- Food Delivery
- Q-Commerce
- Grocery Delivery
- Payments
- Digital Wallet
- Logistics
- Last Mile Delivery
- Super App
website: https://www.noon.com
---
