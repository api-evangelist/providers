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
  href: https://artifacts.apis.io/cooper-tire-and-rubber/security/cooper-tire-and-rubber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cooper-tire-and-rubber-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coopertire.com/
- group: other
  title: ''
  type: Tires
  url: https://www.coopertire.com/en_US/tires
- group: other
  title: ''
  type: Shop
  url: https://www.coopertire.com/en_US/shop.html
- group: other
  title: ''
  type: Offers
  url: https://www.coopertire.com/en_US/offers.html
- group: other
  title: ''
  type: TireRegistration
  url: https://www.coopertire.com/en_US/support/register-tires.html
- group: other
  title: ''
  type: TruckTires
  url: https://www.coopertrucktires.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.goodyear.com/
- group: operate
  title: ''
  type: PressRelease
  url: https://corporate.goodyear.com/us/en/news-events/news-releases/news-archive-content/2021/the-goodyear-tire---rubber-company-completes-acquisition-of-coo.html
- group: other
  title: ''
  type: Spanish
  url: https://es.coopertire.com/
- group: operate
  title: ''
  type: Support
  url: https://www.coopertire.com/en_US/support.html
created: '2026-03-23'
description: Cooper Tire & Rubber Company is an American manufacturer of replacement tires for passenger cars, light trucks, SUVs, and commercial vehicles, founded in 1914 and headquartered in Findlay, Ohio. Cooper was acquired by The Goodyear Tire & Rubber Company in June 2021 and now operates as a subsidiary, retaining the Cooper brand alongside Goodyear. The Cooper brand portfolio covers all-season, winter, all-terrain, and sport performance tires distributed through retailers and dealers worldwide. Cooper Tire does not publish a public developer program or REST APIs. Its digital presence is consumer-facing tire selection, retailer locators, and post-purchase tire registration.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cooper-tire-and-rubber.png
layout: provider
modified: '2026-04-28'
name: Cooper Tire & Rubber
nav: Providers
network: true
overview: 'Cooper Tire & Rubber is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Acquired, Aftermarket, Automotive, Consumer, and Goodyear.


  Cooper Tire & Rubber''s developer surface includes support and 10 more developer resources.'
press:
- date: ''
  title: Goodyear to buy Cooper Tire for $2.8 bln, nearly doubling ...
  url: https://www.reuters.com/world/china/goodyear-buy-cooper-tire-28-bln-nearly-doubling-china-presence-2021-02-22/
- date: ''
  title: Goodyear agrees to buy Cooper Tire for about $2.8 billion
  url: https://www.autonews.com/suppliers/goodyear-agrees-buy-cooper-tire-about-28-billion/
- date: ''
  title: Cooper Tire & Rubber Archives
  url: https://www.tyrepress.com/tag/cooper-tire-rubber/
- date: ''
  title: Goodyear to Acquire Cooper, Creating Stronger U.S.- ...
  url: https://www.prnewswire.com/news-releases/goodyear-to-acquire-cooper-creating-stronger-us-based-leader-in-global-tire-industry-301232406.html
- date: ''
  title: Goodyear acquires Cooper in all-American tire deal
  url: https://fox11online.com/news/nation-world/goodyear-acquires-cooper-in-all-american-tire-deal
random_paper: 8
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.83
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.8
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
screenshot: https://apis.io/screenshots/cooper-tire-and-rubber/cooper-tire-and-rubber-2026-06-20T175016.png
security:
- kind: domain-security
  name: Cooper Tire & Rubber Domain Security
  slug: cooper-tire-and-rubber-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cooper-tire-and-rubber
tags:
- Acquired
- Aftermarket
- Automotive
- Consumer
- Goodyear
- Manufacturing
- Replacement Tires
- Tires
- Fortune 1000
website: https://www.coopertire.com/
---
