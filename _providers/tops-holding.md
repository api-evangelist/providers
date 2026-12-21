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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 17
common:
- group: company
  title: ''
  type: Blog
  url: https://www.topsmarkets.com/Newsroom
- group: auth
  href: https://artifacts.apis.io/tops-holding/security/tops-holding-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tops-holding-domain-security.yml
- group: company
  title: Tops Friendly Markets Website
  type: Website
  url: https://www.topsmarkets.com
- group: other
  title: Tops Mobile App
  type: MobileApp
  url: https://www.topsmarkets.com/MobileApp
- group: other
  title: BonusPlus Loyalty Program
  type: LoyaltyProgram
  url: https://www.topsmarkets.com/BonusPlus
- group: other
  title: Online Grocery Shopping
  type: ECommerce
  url: https://www.topsmarkets.com/ShopOnline
- group: other
  title: Weekly Ad
  type: WeeklyAd
  url: https://www.topsmarkets.com/WeeklyAd
- group: other
  title: Tops Pharmacy
  type: Pharmacy
  url: https://www.topsmarkets.com/Pharmacy
- group: other
  title: Gift Cards
  type: GiftCards
  url: https://www.topsmarkets.com/GiftCards
- group: other
  title: Northeast Grocery Inc
  type: ParentCompany
  url: https://www.northeastgrocery.com
- group: start
  title: Northeast Shared Services
  type: VendorPortal
  url: https://www.northeastsharedservices.com
- group: other
  title: Tops Friendly Markets Wikipedia
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Tops_Friendly_Markets
created: '2026-03-24'
description: Tops Friendly Markets is a regional supermarket chain headquartered in Amherst, New York operating 152 grocery stores and 58 gas station and convenience stores across upstate New York, northern Pennsylvania, and Vermont. In November 2021 Tops Holding II merged with Price Chopper / Market 32 to form Northeast Grocery Inc, a roughly 300-store regional alliance under common ownership. The Tops consumer brand continues to operate an e-commerce platform with online grocery pickup and DoorDash delivery, the BonusPlus loyalty card program with digital coupons and gas rewards, the MoolahVille cash back rewards program, in-store pharmacies, gift cards, and iOS and Android mobile apps. Vendor and supplier engagement is handled through Northeast Shared Services. No public developer API, OpenAPI specification, SDK, webhook, EDI portal, status page, RSS feed, or changelog is published for the Tops brand.
features:
- name: Online Grocery Ordering
- name: Grocery Pickup Service
- name: DoorDash Delivery Partnership
- name: BonusPlus Loyalty Card
- name: Digital Coupons
- name: Gas Rewards Points
- name: MoolahVille Cash Back Rewards
- name: Mobile App (iOS and Android)
- name: Gift Card E-Commerce
- name: In-Store Pharmacy
- name: Weekly Digital Ad
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tops-holding.png
layout: provider
modified: '2026-10-06'
name: Tops Friendly Markets
nav: Providers
network: true
overview: 'Tops Friendly Markets is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Grocery, Loyalty Programs, Retail, Supermarkets, and Northeast Grocery.


  Tops Friendly Markets'' developer surface includes engineering blog and 11 more developer resources.'
press:
- date: ''
  title: Media & Events
  url: https://www.mckoolsmith.com/newsroom
- date: ''
  title: How AI can boost communicators' impact
  url: https://www.linkedin.com/posts/stephaneaknin_internalcomms-aiincomms-employeeexperience-activity-7332534557277093888-EX6S
- date: ''
  title: Morgan Stanley, HSBC Settle Tops Grocery Dividend ...
  url: https://news.bloomberglaw.com/bankruptcy-law/morgan-stanley-hsbc-settle-tops-grocery-dividend-awards-suit
- date: ''
  title: Register of Interests - Members of the House of Lords
  url: https://members.parliament.uk/members/lords/interests/register-of-lords-interests?SearchTerm=health&ShowAmendments=False&page=6
- date: ''
  title: Tops parent narrows net loss in second quarter
  url: https://rbj.net/2014/08/26/tops-parent-narrows-net-loss-in-second-quarter/
random_paper: 0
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
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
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
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tops-holding/tops-holding-2026-06-20T195456.png
security:
- kind: domain-security
  name: Tops Friendly Markets Domain Security
  slug: tops-holding-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tops-holding
tags:
- Grocery
- Loyalty Programs
- Retail
- Supermarkets
- Northeast Grocery
- Post-Merger
use_cases:
- name: Online Grocery Shopping
- name: Digital Coupon Clipping
- name: Loyalty Rewards Accumulation
- name: Grocery Pickup and Delivery
- name: Weekly Deals Discovery
website: https://www.topsmarkets.com
---
