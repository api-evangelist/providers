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
  href: https://artifacts.apis.io/fora/security/fora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fora-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foratravel.com
- group: company
  title: ''
  type: Blog
  url: https://www.foratravel.com/the-journal
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.foratravel.com/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.foratravel.com/join/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.foratravel.com/join
- group: start
  title: ''
  type: Login
  url: https://advisor.fora.travel
created: '2026-07-17'
description: Fora is a modern, tech-enabled host travel agency headquartered in New York City, founded in 2021 by Henley Vazquez, Evan Frank and Jake Peters. It equips independent travel advisors with a custom booking portal, 700+ training videos, live support, preferred supplier partnerships, an IATA number, E&O insurance and automated commission collection, powered by a Travelport-backed booking platform and integrations such as Tablet Hotels. Fora runs a consumer traveler app plus an advisor portal and is building agentic AI tooling (Via / Sidekick) to streamline advisor workflows. Backed by Forerunner Ventures and Insight Partners, Fora does not currently publish a public developer API; this profile tracks its identity and web properties within the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fora.png
layout: provider
modified: '2026-07-19'
name: Fora
nav: Providers
network: true
overview: 'Fora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Travel, Travel Agency, and Hospitality.


  Fora''s developer surface includes engineering blog, pricing, signup flow, and 4 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.34
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 9.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fora/fora-2026-10-11T185036.png
security:
- kind: domain-security
  name: Fora Domain Security
  slug: fora-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fora
tags:
- Company
- Consumer
- Travel
- Travel Agency
- Hospitality
- Booking
- Travel Advisors
website: https://foratravel.com
---
