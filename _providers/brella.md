---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Brella Agentic Access
  operation_count: 6
  slug: brella-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: Outbound HTTP webhooks that notify a subscriber URL when invites, attendees, speakers, sponsors, ticket purchases, or ticket types are created, updated, or deleted. Server-to-endpoint HTTP POST callba
  name: Brella Webhooks
  slug: brella-webhooks
- baseURL: https://api.brella.io/api/integration
  baseurl_source: declared
  description: The Attendees API from Brella — 1 operation(s) for attendees.
  name: Brella Attendees API
  slug: brella-attendees-api
- baseURL: https://api.brella.io/api/integration
  baseurl_source: declared
  description: The Events API from Brella — 1 operation(s) for events.
  name: Brella Events API
  slug: brella-events-api
- baseURL: https://api.brella.io/api/integration
  baseurl_source: declared
  description: The Invites API from Brella — 1 operation(s) for invites.
  name: Brella Invites API
  slug: brella-invites-api
- baseURL: https://api.brella.io/api/integration
  baseurl_source: declared
  description: The Schedule API from Brella — 1 operation(s) for schedule.
  name: Brella Schedule API
  slug: brella-schedule-api
- baseURL: https://api.brella.io/api/integration
  baseurl_source: declared
  description: The Speakers API from Brella — 1 operation(s) for speakers.
  name: Brella Speakers API
  slug: brella-speakers-api
- baseURL: https://api.brella.io/api/integration
  baseurl_source: declared
  description: The Sponsors API from Brella — 1 operation(s) for sponsors.
  name: Brella Sponsors API
  slug: brella-sponsors-api
artifact_total: 21
collections:
- collection_type: open
  name: Brella Integration Attendees API
  slug: open-brella-attendees-api
- collection_type: open
  name: Brella Integration Attendees Events API
  slug: open-brella-events-api
- collection_type: open
  name: Brella Integration Attendees Invites API
  slug: open-brella-invites-api
- collection_type: open
  name: Brella Integration Attendees Schedule API
  slug: open-brella-schedule-api
- collection_type: open
  name: Brella Integration Attendees Speakers API
  slug: open-brella-speakers-api
- collection_type: open
  name: Brella Integration Attendees Sponsors API
  slug: open-brella-sponsors-api
- collection_type: open
  name: Brella Integration API
  slug: open-brella
common:
- group: agent
  href: https://artifacts.apis.io/brella/agentic-access/brella-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brella-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/brella/security/brella-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brella-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/brella/authentication/brella-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brella-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brella
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brella
- group: company
  title: ''
  type: Website
  url: https://www.brella.io
- group: docs
  title: ''
  type: Documentation
  url: https://developer.brella.io/
- group: commercial
  href: https://artifacts.apis.io/brella/plans/brella-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brella-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/brella/rate-limits/brella-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brella-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brella/finops/brella-finops.yml
  title: ''
  type: FinOps
  url: finops/brella-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.brella.io/blog
created: '2026-07-12'
description: Brella is an event networking and engagement platform for conferences, trade shows, livestreams, and hybrid events, best known for AI-powered attendee matchmaking and one-to-one meeting booking. Organizers manage events, attendees, speakers, sponsors, schedules, and networking through the Brella web and mobile apps. Brella exposes a documented public REST Integration API and outbound webhooks so organizers can read event data (events, attendees, speakers, sponsors, timeslots, invites) and sync it to registration, CRM, and analytics tools. API access is gated - an organization admin generates an API key from the Brella admin panel after the integration feature is enabled for the account.
finops:
- has_sources: true
  method: generated
  name: Brella Finops
  primary_unit: ''
  service_category: Events and Engagement
  slug: brella-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brella.png
layout: provider
modified: '2026-07-12'
name: Brella
nav: Providers
network: true
overview: 'Brella publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Attendees API, Events API, Invites API, and 4 more. Tagged areas include Event, Event Networking, Matchmaking, Event Platform, and Attendees.


  The Brella catalog on APIs.io includes 1 Spectral governance ruleset.


  Brella''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Brella Plans Pricing
  plan_count: 1
  slug: brella-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: Brella Rate Limits
  slug: brella-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Brella API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: brella-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 31.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.17
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 55.1
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/brella/brella-2026-07-25T203750.png
security:
- kind: authentication
  name: Brella Authentication
  slug: brella-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Brella Domain Security
  slug: brella-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brella
tags:
- Event
- Event Networking
- Matchmaking
- Event Platform
- Attendees
- Engagement
- Conferences
- Software-as-a-Service
website: https://www.brella.io
---
