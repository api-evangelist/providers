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
  type: Website
  url: https://eventup.com
- group: start
  title: ''
  type: SignUp
  url: https://eventup.com/accounts/signup/
- group: start
  title: ''
  type: Login
  url: https://eventup.com/accounts/signin/
- group: operate
  title: ''
  type: Support
  url: https://eventup.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://eventupblog.tripleseat.com
- group: auth
  href: https://artifacts.apis.io/eventup/security/eventup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eventup-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/eventup/well-known/eventup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eventup-well-known.yml
created: '2026-07-17'
description: EventUp is a global online marketplace and directory for event venues, operated by Tripleseat. It lists over 15,000 restaurants, hotels, breweries, rooftop bars, museums, libraries, and other unique spaces that people can browse and request quotes from for parties, weddings, corporate events, and meetings. Event planners and consumers search venues by city, capacity, event type, and amenities and submit free quote requests directly to venue owners, while venue owners list and market their spaces to receive booking inquiries. A companion product, EventUp Planner, adds marketing, planning, and analytics tooling. EventUp is a consumer-facing web marketplace and does not publish a public developer API, OpenAPI specification, SDKs, or agent/MCP surface. This API Evangelist profile was seeded as a 500 Global portfolio lead and enriched with the discoverability, identity, and domain-security signals that are publicly observable.
image: https://eventup.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Eventup
nav: Providers
network: true
overview: 'Eventup is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Event, Venues, Marketplace, and Event Planning.


  Eventup''s developer surface includes signup flow, support, engineering blog, and 4 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.72
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.7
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
screenshot: https://apis.io/screenshots/eventup/eventup-2026-07-25T213723.png
security:
- kind: domain-security
  name: Eventup Domain Security
  slug: eventup-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eventup
tags:
- Company
- Event
- Venues
- Marketplace
- Event Planning
- Weddings
- Hospitality
- Directory
website: https://eventup.com
---
