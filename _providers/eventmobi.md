---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Read and update the events an Organizer manages. Confirmed request patterns include GET and PATCH on the events collection and nested resources such as /events/{event_id}/images/. Each API key is scop
  name: EventMobi Events API
  slug: eventmobi-events-api
- description: Manage the people associated with an event - attendees, speakers, and other participants - including their profile fields and visibility, which are controlled by authorization level. People are organi
  name: EventMobi People API
  slug: eventmobi-people-api
- description: Manage an event's agenda sessions - scheduling, session roles, and the speakers and content attached to each session. Endpoints are nested under an event. Exact verb/path coverage is endpointsModeled.
  name: EventMobi Sessions API
  slug: eventmobi-sessions-api
- description: Manage the companies shown in an event - sponsors, exhibitors, and vendors. Confirmed request pattern includes the nested collection /events/{event_id}/companies/. Full verb/path coverage is endpoints
  name: EventMobi Companies API
  slug: eventmobi-companies-api
- description: Create and manage people groups used to categorize attendees within an event; custom groups carry the "custom" type. Endpoints are nested under an event. Exact verb/path coverage is endpointsModeled.
  name: EventMobi Groups API
  slug: eventmobi-groups-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/eventmobi/security/eventmobi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eventmobi-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EventMobi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eventmobi
- group: company
  title: ''
  type: Website
  url: https://www.eventmobi.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.eventmobi.com/latest/
- group: commercial
  href: https://artifacts.apis.io/eventmobi/plans/eventmobi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eventmobi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eventmobi/rate-limits/eventmobi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eventmobi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eventmobi/finops/eventmobi-finops.yml
  title: ''
  type: FinOps
  url: finops/eventmobi-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.eventmobi.com/blog/
created: '2026-07-05'
description: 'EventMobi is an event management platform for in-person, virtual, and hybrid events - event apps, registration and ticketing, event websites, badges and check-in, and live engagement - all configured through its Experience Manager. EventMobi exposes a documented public Unified API (UAPI) that lets organizers programmatically read and manage the data behind an event: events, people (attendees, speakers, and other participants), sessions, companies (sponsors and exhibitors), and groups. Access is gated by an EventMobi Organizer account - API keys are generated inside Experience Manager and carry the same access rights as the Organizer they belong to - so the API is available to paying customers rather than through open self-service signup.'
finops:
- has_sources: true
  method: generated
  name: EventMobi Finops
  primary_unit: ''
  service_category: Event Management
  slug: eventmobi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eventmobi.png
layout: provider
modified: '2026-07-05'
name: EventMobi
nav: Providers
network: true
overview: 'EventMobi is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Event, Event Management, Event Apps, Attendees, and Sessions.


  EventMobi''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: EventMobi Plans Pricing
  plan_count: 3
  slug: eventmobi-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: EventMobi Rate Limits
  slug: eventmobi-rate-limits
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 14.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 12.5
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
screenshot: https://apis.io/screenshots/eventmobi/eventmobi-2026-07-25T213712.png
security:
- kind: domain-security
  name: EventMobi Domain Security
  slug: eventmobi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: eventmobi
tags:
- Event
- Event Management
- Event Apps
- Attendees
- Sessions
- Registration
website: https://www.eventmobi.com
---
