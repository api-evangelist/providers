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
  href: https://artifacts.apis.io/catchback-cards/security/catchback-cards-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/catchback-cards-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://catchbackcards.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CatchBack-Cards
created: '2026-07-17'
description: 'Catchback Cards (CatchBack) is a Y Combinator (Winter 2026) company building a mobile and web platform for trading card collectors, focused on Pokemon and sports cards. Collectors open digital mystery packs to receive physical cards, receive instant buyback offers paid out via Venmo or PayPal, and trade cards through a $1 marketplace. The platform differentiates on transparency: it lets creators build custom mystery packs with personalized chases and customized odds using cryptographically trusted tooling, and publishes open-source verification so collectors can independently validate pack randomness and odds. The company launched its iOS app on January 25, 2026 and is a seven-person team based in San Francisco. Catchback Cards is a consumer application and does not currently publish a public API, developer portal, or OpenAPI definition; this profile is maintained in the API Evangelist network as a portfolio lead and is enriched only with independently verifiable facts.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/catchback-cards.png
layout: provider
modified: '2026-07-18'
name: Catchback Cards
nav: Providers
network: true
overview: Catchback Cards is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading Cards, Collectibles, Marketplace, and Consumer.
random_paper: 6
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 19.5
      score: 3.1
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.7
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
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/catchback-cards/catchback-cards-2026-07-25T204805.png
security:
- kind: domain-security
  name: Catchback Cards Domain Security
  slug: catchback-cards-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: catchback-cards
tags:
- Company
- Trading Cards
- Collectibles
- Marketplace
- Consumer
- Mobile
- Payments
- Y Combinator
website: https://catchbackcards.com
---
