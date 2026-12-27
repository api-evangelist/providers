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
    openapi_examples: documented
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
  score: 1.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/jack-in-the-box/security/jack-in-the-box-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jack-in-the-box-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jackinthebox.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.jackinthebox.com
- group: other
  title: ''
  type: MobileApp
  url: https://www.jackinthebox.com/jack-app
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jack-in-the-box
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/JackBox
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/jackinthebox
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/jackinthebox
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/jackinthebox
- group: other
  title: ''
  type: Franchising
  url: https://www.jackinthebox.com/franchising
- group: company
  title: ''
  type: Careers
  url: https://careers.jackinthebox.com
- group: build
  title: Jack in the Box IT (no public repositories)
  type: GitHubOrganization
  url: https://github.com/Jackinthebox-IT
- group: operate
  title: ''
  type: PressReleases
  url: https://investors.jackinthebox.com/news-and-events/press-releases
- group: other
  title: ''
  type: SECFilings
  url: https://investors.jackinthebox.com/financials/sec-filings
- group: design
  href: https://artifacts.apis.io/jack-in-the-box/json-ld/jack-in-the-box-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/jack-in-the-box-context.jsonld
- group: design
  href: https://artifacts.apis.io/jack-in-the-box/vocabulary/jack-in-the-box-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jack-in-the-box-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/jack-in-the-box/examples/jack-in-the-box-restaurant-menu-item-example.json
  title: Menu Item Example
  type: Examples
  url: examples/jack-in-the-box-restaurant-menu-item-example.json
created: '2026-05-23'
description: 'Jack in the Box Inc. (NASDAQ: JACK), founded in 1951 and headquartered in San Diego, California, is a quick-service restaurant company operating and franchising approximately 2,200 Jack in the Box hamburger restaurants across 21 U.S. states. In December 2021 the company acquired Del Taco for $575M; in August 2025 it announced a strategic review of Del Taco and on October 2025 agreed to divest Del Taco (~600 locations) to Yadav Enterprises for $115M, with the transaction closing December 22, 2025. Digital channels include the Jack in the Box mobile app, Jack Pack loyalty program, online ordering, and integrations with third-party delivery platforms (DoorDash, Grubhub, Uber Eats). The company does not publish a public developer API; all digital ordering, loyalty, and franchise systems are operated via internal platforms and partner integrations.'
examples:
- key_count: 2
  name: Jack in the Box Restaurant Menu Item Example
  slug: jack-in-the-box-restaurant-menu-item-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jack-in-the-box.png
jsonld:
- class_count: 6
  name: Jack In The Box Context
  property_count: 21
  slug: jack-in-the-box-context
layout: provider
modified: '2026-06-02'
name: Jack in the Box
nav: Providers
network: true
overview: 'Jack in the Box is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Quick Service Restaurant, Fast Food, Restaurant, Digital Ordering, and Loyalty.


  The Jack in the Box catalog on APIs.io includes 1 JSON-LD context.


  Jack in the Box''s developer surface includes YouTube channel, code examples, and 15 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 13.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.49
  coverage:
    artifact_dirs: 7
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 25.2
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jack-in-the-box/jack-in-the-box-2026-06-20T183649.png
security:
- kind: domain-security
  name: Jack in the Box Domain Security
  slug: jack-in-the-box-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jack-in-the-box
tags:
- Quick Service Restaurant
- Fast Food
- Restaurant
- Digital Ordering
- Loyalty
- Franchise
- Mobile App
- Delivery
website: https://www.jackinthebox.com
---
