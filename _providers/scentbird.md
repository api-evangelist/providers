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
- group: company
  title: ''
  type: Blog
  url: https://www.scentbird.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.scentbird.com/blog/feed/
- group: auth
  href: https://artifacts.apis.io/scentbird/security/scentbird-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scentbird-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scentbird.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scentbird
created: '2026-07-17'
description: Scentbird is a New York City-based monthly fragrance subscription service, founded in 2014 and backed by 500 Global and Y Combinator. Members receive a travel-size (8ml) designer fragrance each month for a flat subscription fee, selecting from a rotating catalog of hundreds of designer and niche perfume and cologne brands, and can also purchase full-size bottles, candles, and beauty products through the direct-to-consumer storefront. Scentbird operates as a consumer e-commerce and subscription brand; its public engineering presence is a GitHub organization of internal tooling and open-source forks (data-integration taps, shipping-API clients, Grails plugins), and it does not currently publish a public developer API, OpenAPI specification, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scentbird.png
layout: provider
modified: '2026-10-06'
name: ScentBird
nav: Providers
network: true
overview: 'ScentBird is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fragrance, Perfume, Subscription, and E-Commerce.


  ScentBird''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.13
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scentbird/scentbird-2026-09-02T154519.png
security:
- kind: domain-security
  name: ScentBird Domain Security
  slug: scentbird-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scentbird
tags:
- Company
- Fragrance
- Perfume
- Subscription
- E-Commerce
- Beauty
- Consumer
- Direct to Consumer
website: https://scentbird.com
---
