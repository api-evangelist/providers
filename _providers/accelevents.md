---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Accelevents Agentic Access
  operation_count: 12
  slug: accelevents-agentic-access
  summary_line: 12 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.accelevents.com/rest
  baseurl_source: declared
  description: Event attendees and people.
  name: Accelevents Attendees API
  slug: accelevents-attendees-api
- baseURL: https://api.accelevents.com/rest
  baseurl_source: declared
  description: Event details and configuration.
  name: Accelevents Events API
  slug: accelevents-events-api
- baseURL: https://api.accelevents.com/rest
  baseurl_source: declared
  description: Ticketing orders and sales.
  name: Accelevents Orders API
  slug: accelevents-orders-api
- baseURL: https://api.accelevents.com/rest
  baseurl_source: declared
  description: Agenda sessions, tracks, and speakers.
  name: Accelevents Sessions API
  slug: accelevents-sessions-api
- baseURL: https://api.accelevents.com/rest
  baseurl_source: declared
  description: Ticket holders and ticket types.
  name: Accelevents Tickets API
  slug: accelevents-tickets-api
artifact_total: 20
collections:
- collection_type: open
  name: Accelevents Open Attendees API
  slug: open-accelevents-attendees-api
- collection_type: open
  name: Accelevents Open Attendees Events API
  slug: open-accelevents-events-api
- collection_type: open
  name: Accelevents Open Attendees Orders API
  slug: open-accelevents-orders-api
- collection_type: open
  name: Accelevents Open Attendees Sessions API
  slug: open-accelevents-sessions-api
- collection_type: open
  name: Accelevents Open Attendees Tickets API
  slug: open-accelevents-tickets-api
- collection_type: open
  name: Accelevents Open API
  slug: open-accelevents
common:
- group: other
  href: https://artifacts.apis.io/accelevents/capabilities/accelevents-capability-edges.yml
  title: Accelevents Business Capability Map
  type: CapabilityMap
  url: capabilities/accelevents-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.accelevents.com/blog
- group: agent
  href: https://artifacts.apis.io/accelevents/agentic-access/accelevents-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/accelevents-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/accelevents/security/accelevents-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/accelevents-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/accelevents/security/accelevents-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accelevents-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/accelevents/authentication/accelevents-authentication.yml
  title: ''
  type: Authentication
  url: authentication/accelevents-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/accelevents
- group: company
  title: ''
  type: Website
  url: https://www.accelevents.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.accelevents.com/docs/accelevents-api-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://developer.accelevents.com/reference
- group: commercial
  href: https://artifacts.apis.io/accelevents/plans/accelevents-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/accelevents-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/accelevents/rate-limits/accelevents-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/accelevents-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/accelevents/finops/accelevents-finops.yml
  title: ''
  type: FinOps
  url: finops/accelevents-finops.yml
created: '2026-07-05'
description: Accelevents is an all-in-one event management and ticketing platform for in-person, virtual, and hybrid events - covering registration, ticketing, agenda and sessions, speakers, exhibitors, networking, and engagement. The Accelevents Open API is a REST API (base https://api.accelevents.com/rest) authenticated with an organization API key generated from the account Integrations tab. It exposes event details, attendees, ticketing orders and sales, ticket holders, sessions, speakers, and attendee networking. API and webhook access is a paid-plan feature (Business tier and above), so many endpoints are documented publicly but require a provisioned key to exercise.
finops:
- has_sources: true
  method: generated
  name: Accelevents Finops
  primary_unit: ''
  service_category: Event Management and Ticketing
  slug: accelevents-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/accelevents.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.accelevents.com over HTTP.
  name: Accelevents MCP Server
  slug: accelevents
modified: '2026-10-06'
name: Accelevents
nav: Providers
network: true
overview: 'Accelevents publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Attendees API, Events API, Orders API, and 2 more. Tagged areas include Event Management, Ticketing, Event, Registration, and Virtual Events.


  The Accelevents catalog on APIs.io includes 1 Spectral governance ruleset.


  Accelevents'' developer surface includes engineering blog, authentication, documentation, API reference, and 9 more developer resources.'
plans:
- name: Accelevents Plans Pricing
  plan_count: 4
  slug: accelevents-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: Accelevents Rate Limits
  slug: accelevents-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Accelevents API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: accelevents-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.38
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/accelevents/accelevents-2026-07-25T181429.png
security:
- kind: authentication
  name: Accelevents Authentication
  slug: accelevents-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Accelevents Domain Security
  slug: accelevents-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Accelevents Trust Center
  slug: accelevents-trust-center
  summary_line: SOC 2, GDPR
slug: accelevents
tags:
- Event Management
- Ticketing
- Event
- Registration
- Virtual Events
- Sessions
website: https://www.accelevents.com
---
