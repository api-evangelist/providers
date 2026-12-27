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
    pagination_ratio: paginated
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
  score: 23.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Spurwing Agentic Access
  operation_count: 7
  slug: spurwing-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- description: Spurwing references webhook-style event notifications for scheduling events in its integration guidance. Specific webhook event types and payloads are not reconciled in this artifact; verify against t
  name: Spurwing Webhooks API
  slug: webhooks
- baseURL: https://api.spurwing.io/api/v2
  baseurl_source: declared
  description: The Appointments API from Spurwing — 3 operation(s) for appointments.
  name: Spurwing Appointments API
  slug: spurwing-appointments-api
- baseURL: https://api.spurwing.io/api/v2
  baseurl_source: declared
  description: The Availability API from Spurwing — 2 operation(s) for availability.
  name: Spurwing Availability API
  slug: spurwing-availability-api
- baseURL: https://api.spurwing.io/api/v2
  baseurl_source: declared
  description: The Services API from Spurwing — 1 operation(s) for services.
  name: Spurwing Services API
  slug: spurwing-services-api
artifact_total: 15
collections:
- collection_type: open
  name: Spurwing Appointment Scheduling Appointments API
  slug: open-spurwing-appointments-api
- collection_type: open
  name: Spurwing Appointment Scheduling Appointments Availability API
  slug: open-spurwing-availability-api
- collection_type: open
  name: Spurwing Appointment Scheduling Appointments Services API
  slug: open-spurwing-services-api
- collection_type: open
  name: Spurwing Appointment Scheduling API
  slug: open-spurwing
common:
- group: agent
  href: https://artifacts.apis.io/spurwing/agentic-access/spurwing-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spurwing-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spurwing/security/spurwing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spurwing-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spurwing/authentication/spurwing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spurwing-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SpurwingIO
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spurwingio
- group: company
  title: ''
  type: Website
  url: https://www.spurwing.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spurwing.io/
- group: commercial
  href: https://artifacts.apis.io/spurwing/plans/spurwing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spurwing-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spurwing/rate-limits/spurwing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spurwing-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spurwing/finops/spurwing-finops.yml
  title: ''
  type: FinOps
  url: finops/spurwing-finops.yml
created: '2026-06-21'
description: Spurwing is an enterprise-grade appointment scheduling, calendar, and time-management API. Its REST API powers booking widgets, marketplaces, SaaS, and healthcare scheduling with multi-user calendars, provider availability, group meetings, time-zone handling, and client booking. Public read and booking operations are scoped by a public Provider ID, while private operations use a Bearer API key. Spurwing joined Healthie.
finops:
- has_sources: true
  method: generated
  name: Spurwing Finops
  primary_unit: ''
  service_category: Scheduling and Calendar
  slug: spurwing-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spurwing.png
layout: provider
modified: '2026-06-21'
name: Spurwing
nav: Providers
network: true
overview: 'Spurwing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Appointments API, Availability API, Services API, and 1 more. Tagged areas include Scheduling, Appointments, Booking, Calendar, and Availability.


  The Spurwing catalog on APIs.io includes 1 Spectral governance ruleset.


  Spurwing''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: Spurwing Plans Pricing
  plan_count: 1
  slug: spurwing-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Spurwing Rate Limits
  slug: spurwing-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Spurwing API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: spurwing-rules
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.81
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 52.7
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 24.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Spurwing Authentication
  slug: spurwing-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Spurwing Domain Security
  slug: spurwing-domain-security
  summary_line: no transport/DNS hardening detected
slug: spurwing
tags:
- Scheduling
- Appointments
- Booking
- Calendar
- Availability
website: https://www.spurwing.io/
---
