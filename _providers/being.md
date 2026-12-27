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
  href: https://artifacts.apis.io/being/security/being-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/being-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beingjuice.com
- group: company
  title: ''
  type: About
  url: https://beingjuice.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://beingjuice.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://beingjuice.com/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beingjuice.com/privacy
- group: company
  title: ''
  type: Careers
  url: https://beingjuice.com/career
- group: other
  title: ''
  type: Locations
  url: https://beingjuice.com/locations
- group: other
  title: ''
  type: Menu
  url: https://beingjuice.com/menu
- group: other
  title: ''
  type: Rewards
  url: https://beingjuice.com/rewards
- group: other
  title: ''
  type: X
  url: https://twitter.com/drinkbeing
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/profile.php?id=61557084607118
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/drinkbeing/
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@drinkbeing
- group: other
  href: https://artifacts.apis.io/being/privacy/being-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/being-privacy-policy.yml
created: '2026-07-17'
description: Being (Being Juice, operated by Being Global Sdn Bhd) is a Malaysian smoothie and cold-pressed juice brand founded by Sayantan Das, the former CEO of foodpanda Malaysia and Brunei, on the promise that "you are what you drink." The company sources ingredients from local farmers and handcrafts fresh, feel-good smoothies and juices daily, sold through physical outlets across the Klang Valley and through a mobile rewards app. Being is backed by 500 Global and was added to the API Evangelist network as a portfolio company profile awaiting enrichment. It publishes a consumer web presence but no public developer API surface at this time.
image: https://beingjuice.com/logo.svg
layout: provider
modified: '2026-07-18'
name: Being
nav: Providers
network: true
overview: 'Being is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beverages, Juice, Smoothies, and Cold-Pressed Juice.


  Being''s developer surface includes support and 14 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.09
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/being/being-2026-07-25T202704.png
security:
- kind: domain-security
  name: Being Domain Security
  slug: being-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: being
tags:
- Company
- Beverages
- Juice
- Smoothies
- Cold-Pressed Juice
- Food and Beverage
- Consumer
- Retail
- Health and Wellness
- Malaysia
website: https://beingjuice.com
---
