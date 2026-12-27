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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/yards-brewing/security/yards-brewing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yards-brewing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yardsbrewing.com
- group: other
  title: ''
  type: Shop
  url: https://yardsbrewing.com/shop
- group: other
  title: ''
  type: BeerFinder
  url: https://yardsbrewing.com/beer-finder
- group: other
  title: ''
  type: Tours
  url: https://yardsbrewing.com/tours
- group: other
  title: ''
  type: Events
  url: https://yardsbrewing.com/events
- group: other
  title: ''
  type: PrivateEvents
  url: https://yardsbrewing.com/private-events
- group: other
  title: ''
  type: Wholesale
  url: https://yardsbrewing.com/wholesale
- group: other
  title: ''
  type: ContractBrewing
  url: https://yardsbrewing.com/co-packing
- group: other
  title: ''
  type: GiftCards
  url: https://www.toasttab.com/yards-brewing-co-500-spring-garden-st/giftcards
- group: other
  title: ''
  type: Eventbrite
  url: https://www.eventbrite.com/o/yards-brewing-company
- group: operate
  title: ''
  type: Contact
  url: https://yardsbrewing.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yards-brewing-company
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/yardsbrew
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/yardsbrew
- group: other
  title: ''
  type: X
  url: https://x.com/yardsbrew
created: '2026-05-23'
description: Yards Brewing Company is an independent craft brewery founded in 1995 and headquartered in Philadelphia, Pennsylvania. Yards operates a brewery and taproom at 500 Spring Garden Street and distributes its classic and seasonal beers across the Mid-Atlantic. The company emphasizes local craftsmanship, community, and Philadelphia identity, summed up in their tagline that things are not made in Philadelphia but made BY Philadelphia.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yards-brewing.png
layout: provider
modified: '2026-05-23'
name: Yards Brewing
nav: Providers
network: true
overview: Yards Brewing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Brewing, Beverages, Craft Beer, Philadelphia, and Hospitality.
random_paper: 22
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.77
  coverage:
    artifact_dirs: 3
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.8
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
screenshot: https://apis.io/screenshots/yards-brewing/yards-brewing-2026-06-20T201734.png
security:
- kind: domain-security
  name: Yards Brewing Domain Security
  slug: yards-brewing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yards-brewing
tags:
- Brewing
- Beverages
- Craft Beer
- Philadelphia
- Hospitality
website: https://yardsbrewing.com
---
