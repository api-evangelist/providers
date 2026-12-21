---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/ritas-italian-ice/security/ritas-italian-ice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ritas-italian-ice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ritasice.com
- group: operate
  title: ''
  type: ContactUs
  url: https://www.ritasice.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://www.ritasice.com/careers/
- group: other
  title: ''
  type: Franchise
  url: https://ownaritasfranchise.com/
- group: other
  title: ''
  type: Rewards
  url: https://www.ritasice.com/rewards/
- group: other
  title: ''
  type: GiftCards
  url: https://www.ritasice.com/gift-cards
- group: company
  title: ''
  type: Press
  url: https://www.ritasice.com/press-contact/
- group: start
  title: Rewards Account Login
  type: Login
  url: https://api.ritasice.com/login
- group: commercial
  title: Loyalty Terms and Conditions
  type: TermsOfService
  url: https://www.ritasice.com/loyalty-terms-and-conditions/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/RitasItalianIceCompany
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/ritasice
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ritasitalianice
- group: commercial
  href: https://artifacts.apis.io/ritas-italian-ice/terms/ritas-italian-ice-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ritas-italian-ice-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ritas-italian-ice/eligibility/ritas-italian-ice-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ritas-italian-ice-eligibility.yml
description: Rita's Italian Ice is a Philadelphia-area founded franchise chain of frozen treat shops known for Italian Ice, Frozen Custard, Gelati, and Misto, operating approximately 550-590 locations across the United States under the tagline "Ice Custard Happiness." The brand is privately held under MTY Food Group (acquired 2021). Rita's maintains a consumer-facing loyalty mobile app and a franchise development site, but exposes no public developer API, OpenAPI specification, SDK, webhooks, status page, or developer portal at this time. The loyalty program runs on the third-party Punchh customer engagement platform, and the mobile app was developed with Relevant Mobile; the only network-facing endpoint (api.ritasice.com) is a private backend for the consumer app and returns HTTP 403 to unauthenticated requests.
features:
- description: Consumer loyalty program where guests earn credit per visit and unlock a free treat reward, accessible via the Rita's Ice mobile app, phone number, or email at the point of sale.
  name: Rita's Rewards Loyalty
- description: Native iOS and Android app providing a store locator, rewards tracking, mobile check-in, and personalized offers.
  name: Mobile App
- description: Find Rita's locations across the United States, surfaced in the mobile app and on the public website.
  name: Store Locator
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ritas-italian-ice.png
integrations:
- description: Cloud-based customer loyalty and engagement platform powering the Rita's Rewards program and its point-of-sale integration. Third-party vendor; Rita's exposes no public API for this integration.
  name: Punchh
- description: Mobile app development partner behind the revamped Rita's Ice app, including beacon-based targeting and social check-in features.
  name: Relevant Mobile
- description: Distribution channel for the Rita's Ice iOS app (apps.apple.com/us/app/ritas-ice/id532627057).
  name: Apple App Store
- description: Distribution channel for the Rita's Ice Android app (play.google.com/store/apps/details?id=com.app.ritas).
  name: Google Play
layout: provider
modified: '2026-06-03'
name: Rita's Italian Ice
nav: Providers
network: true
overview: Rita's Italian Ice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Food and Beverage, Frozen Desserts, Franchise, and Quick Service Restaurant.
random_paper: 0
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 10.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.56
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ritas-italian-ice/ritas-italian-ice-2026-10-11T192943.png
security:
- kind: domain-security
  name: Rita's Italian Ice Domain Security
  slug: ritas-italian-ice-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ritas-italian-ice
tags:
- Restaurant
- Food and Beverage
- Frozen Desserts
- Franchise
- Quick Service Restaurant
use_cases:
- description: Guests present the mobile app, phone number, or email at checkout to earn visit credit and redeem a free Italian Ice, Frozen Custard, or Gelati reward.
  name: Earn and Redeem Rewards
- description: Customers locate nearby Rita's shops using the in-app and website store locator.
  name: Find a Location
- description: Prospective franchisees research and apply to operate a Rita's Italian Ice location through the franchise development site.
  name: Own a Franchise
website: https://www.ritasice.com
---
