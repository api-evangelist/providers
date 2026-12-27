---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Ticket Tailor Agentic Access
  operation_count: 26
  slug: tickettailor-agentic-access
  summary_line: 26 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.tickettailor.com/v1
  baseurl_source: declared
  description: Attendee check-ins recorded at the door.
  name: Ticket Tailor Check-ins API
  slug: tickettailor-check-ins-api
- baseURL: https://api.tickettailor.com/v1
  baseurl_source: declared
  description: Parent containers that group one or more event dates.
  name: Ticket Tailor Event Series API
  slug: tickettailor-event-series-api
- baseURL: https://api.tickettailor.com/v1
  baseurl_source: declared
  description: Individual scheduled event dates in a box office.
  name: Ticket Tailor Events API
  slug: tickettailor-events-api
- baseURL: https://api.tickettailor.com/v1
  baseurl_source: declared
  description: Individual tickets issued to attendees.
  name: Ticket Tailor Issued Tickets API
  slug: tickettailor-issued-tickets-api
- baseURL: https://api.tickettailor.com/v1
  baseurl_source: declared
  description: Orders belonging to a box office.
  name: Ticket Tailor Orders API
  slug: tickettailor-orders-api
- baseURL: https://api.tickettailor.com/v1
  baseurl_source: declared
  description: Ticket types and ticket groups scoped to an event series.
  name: Ticket Tailor Ticket Types API
  slug: tickettailor-ticket-types-api
- baseURL: https://api.tickettailor.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Connectivity and account overview.
  name: Ticket Tailor Utility API
  slug: tickettailor-utility-api
- baseURL: https://api.tickettailor.com/v1
  baseurl_source: declared
  description: Vouchers and their redeemable codes.
  name: Ticket Tailor Vouchers API
  slug: tickettailor-vouchers-api
artifact_total: 25
collections:
- collection_type: open
  name: Ticket Tailor Check-ins API
  slug: open-tickettailor-check-ins-api
- collection_type: open
  name: Ticket Tailor Check-ins Event Series API
  slug: open-tickettailor-event-series-api
- collection_type: open
  name: Ticket Tailor Check-ins Events API
  slug: open-tickettailor-events-api
- collection_type: open
  name: Ticket Tailor Check-ins Issued Tickets API
  slug: open-tickettailor-issued-tickets-api
- collection_type: open
  name: Ticket Tailor Check-ins Orders API
  slug: open-tickettailor-orders-api
- collection_type: open
  name: Ticket Tailor Check-ins Ticket Types API
  slug: open-tickettailor-ticket-types-api
- collection_type: open
  name: Ticket Tailor Check-ins Utility API
  slug: open-tickettailor-utility-api
- collection_type: open
  name: Ticket Tailor Check-ins Vouchers API
  slug: open-tickettailor-vouchers-api
- collection_type: open
  name: Ticket Tailor API
  slug: open-tickettailor
common:
- group: company
  title: ''
  type: Blog
  url: https://www.tickettailor.com/blog
- group: other
  href: https://artifacts.apis.io/tickettailor/capabilities/tickettailor-capability-edges.yml
  title: Ticket Tailor Business Capability Map
  type: CapabilityMap
  url: capabilities/tickettailor-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tickettailor/agentic-access/tickettailor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tickettailor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tickettailor/security/tickettailor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tickettailor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tickettailor/security/tickettailor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tickettailor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tickettailor/authentication/tickettailor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tickettailor-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ticket-tailor
- group: company
  title: ''
  type: Website
  url: https://www.tickettailor.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.tickettailor.com/docs/intro/
- group: commercial
  href: https://artifacts.apis.io/tickettailor/plans/tickettailor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tickettailor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tickettailor/rate-limits/tickettailor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tickettailor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tickettailor/finops/tickettailor-finops.yml
  title: ''
  type: FinOps
  url: finops/tickettailor-finops.yml
created: '2026-07-05'
description: Ticket Tailor is an online event ticketing platform that lets organizers sell tickets and manage box offices for events, from single dates to recurring event series. Its public REST API (base https://api.tickettailor.com/v1) exposes the box office programmatically - events, event series, orders, issued tickets, ticket types, vouchers, and check-ins - authenticated with an API key over HTTP Basic Auth. The API is read-and-write, supports cursor-based pagination, and is rate limited to 5000 requests per 30 minutes.
finops:
- has_sources: true
  method: generated
  name: Ticket Tailor Finops
  primary_unit: ''
  service_category: Event Ticketing
  slug: tickettailor-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tickettailor.png
layout: provider
modified: '2026-10-06'
name: Ticket Tailor
nav: Providers
network: true
overview: 'Ticket Tailor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Check-ins API, Event Series API, Events API, and 5 more. Tagged areas include Event Ticketing, Event, Ticketing, Box Office, and Payments.


  The Ticket Tailor catalog on APIs.io includes 1 Spectral governance ruleset.


  Ticket Tailor''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Ticket Tailor Plans Pricing
  plan_count: 3
  slug: tickettailor-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Ticket Tailor Rate Limits
  slug: tickettailor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Ticket Tailor API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 4
  slug: tickettailor-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 19.5
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.86
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.7
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tickettailor/tickettailor-2026-09-02T163709.png
security:
- kind: authentication
  name: Ticket Tailor Authentication
  slug: tickettailor-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ticket Tailor Domain Security
  slug: tickettailor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ticket Tailor Vulnerability Disclosure
  slug: tickettailor-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tickettailor
tags:
- Event Ticketing
- Event
- Ticketing
- Box Office
- Payments
- Registration
website: https://www.tickettailor.com
---
