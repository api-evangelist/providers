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
  type: BlogRSS
  url: https://www.mixt.com/feed/
- group: company
  title: ''
  type: Website
  url: https://mixt.com
- group: other
  title: ''
  type: Ordering
  url: https://www.order.mixt.com/
- group: other
  title: ''
  type: Locations
  url: https://www.mixt.com/locations/
- group: other
  title: ''
  type: Catering
  url: https://www.mixt.com/catering/
- group: start
  title: ''
  type: SignUp
  url: https://www.mixt.com/loyalty/
- group: auth
  href: https://artifacts.apis.io/mixt/security/mixt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mixt-domain-security.yml
created: '2026-07-17'
description: MIXT is a chef-driven fast-casual salad and grain-bowl restaurant chain operating across the San Francisco Bay Area and Los Angeles. Founded on sourcing fresh, local, seasonal, and organic ingredients, MIXT prepares its greens, grains, grilled meats, dressings, and drinks in-house and offers customizable salads (80+ ingredients), warm grain bowls, sandwiches, catering, and a rewards loyalty program. MIXT is a Certified B Corporation (since 2018), reflecting a commitment to sustainable sourcing and environmental responsibility. It was surfaced as a portfolio company of Obvious Ventures and added to the API Evangelist network. MIXT is a consumer restaurant brand and does not publish a public developer platform, API, or SDKs; online ordering is offered through a hosted ordering surface at order.mixt.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mixt.png
layout: provider
modified: '2026-10-06'
name: Mixt
nav: Providers
network: true
overview: 'Mixt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Food and Beverage, Salad, and Catering.


  Mixt''s developer surface includes signup flow and 6 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.01
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.0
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
screenshot: https://apis.io/screenshots/mixt/mixt-2026-08-07T183831.png
security:
- kind: domain-security
  name: Mixt Domain Security
  slug: mixt-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mixt
tags:
- Company
- Restaurant
- Food and Beverage
- Salad
- Catering
- Sustainable Food
- B Corporation
- Consumer
website: https://mixt.com
---
