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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.misterbandb.com/gay-blog/feed
- group: company
  title: ''
  type: Website
  url: https://www.misterbandb.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/misterbnb
- group: auth
  href: https://artifacts.apis.io/misterbnb/security/misterbnb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/misterbnb-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/misterbnb/well-known/misterbnb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/misterbnb-well-known.yml
created: '2026-07-17'
description: 'misterb&b (operated by SFO84 inc.) is the world''s largest LGBTQ-focused travel and accommodation booking platform, connecting gay and queer travelers with LGBTQ-friendly rentable lodging including private rooms, apartments, hotels, and homestays across more than 200,000 cities worldwide. Founded in Paris in 2014 by Matthieu Jost, François de Landes, Marc Dedonder, and Julien Delon and now headquartered in San Francisco, the company was surfaced as a portfolio company of 500 Global. Enrichment found no public developer/API surface: the consumer site is Cloudflare-protected (403 to non-browser clients), the github.com/misterbnb organization holds only open-source Ruby/JS forks, and no well-known, OpenAPI, SDK, or MCP artifacts are published. Host-partner connectivity is offered indirectly via channel managers such as Guesty rather than a documented public API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/misterbnb.png
layout: provider
modified: '2026-10-06'
name: MisterBnB
nav: Providers
network: true
overview: MisterBnB is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Accommodation, Booking, and Vacation Rentals.
random_paper: 6
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.39
  coverage:
    artifact_dirs: 7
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.4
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
screenshot: https://apis.io/screenshots/misterbnb/misterbnb-2026-08-07T183757.png
security:
- kind: domain-security
  name: MisterBnB Domain Security
  slug: misterbnb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: misterbnb
tags:
- Company
- Travel
- Accommodation
- Booking
- Vacation Rentals
- Marketplace
- LGBTQ
- Hospitality
website: https://www.misterbandb.com
---
