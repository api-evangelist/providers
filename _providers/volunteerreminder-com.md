---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 2
  name: Tall Timbers Group LLC Agentic Access
  operation_count: 29
  slug: volunteerreminder-com-agentic-access
  summary_line: 29 operations · 18 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://volunteerreminder.com
  baseurl_source: declared
  description: Plan, entitlements, reminder mode, and usage.
  name: Tall Timbers Group LLC Account API
  slug: volunteerreminder-com-account-api
- baseURL: https://volunteerreminder.com
  baseurl_source: declared
  description: Hand the human a Stripe Checkout URL to subscribe — the agent never takes payment.
  name: Tall Timbers Group LLC Billing API
  slug: volunteerreminder-com-billing-api
- baseURL: https://volunteerreminder.com
  baseurl_source: declared
  description: Volunteer roster and per-schedule roster assignment.
  name: Tall Timbers Group LLC Contacts API
  slug: volunteerreminder-com-contacts-api
- baseURL: https://volunteerreminder.com
  baseurl_source: declared
  description: Parse a pasted volunteer roster + schedule (CSV or table) and preview or create contacts, schedules, and assignments. Does not change reminder mode.
  name: Tall Timbers Group LLC Imports API
  slug: volunteerreminder-com-imports-api
- baseURL: https://volunteerreminder.com
  baseurl_source: declared
  description: Scoped API-key minting, listing, and revocation.
  name: Tall Timbers Group LLC Keys API
  slug: volunteerreminder-com-keys-api
- baseURL: https://volunteerreminder.com
  baseurl_source: declared
  description: Public plan catalog (no authentication).
  name: Tall Timbers Group LLC Pricing API
  slug: volunteerreminder-com-pricing-api
- baseURL: https://volunteerreminder.com
  baseurl_source: declared
  description: Reminder lead times, channel availability, open days, and send history.
  name: Tall Timbers Group LLC Reminders API
  slug: volunteerreminder-com-reminders-api
- baseURL: https://volunteerreminder.com
  baseurl_source: declared
  description: Recurring volunteer schedules, occurrences, and previews.
  name: Tall Timbers Group LLC Schedules API
  slug: volunteerreminder-com-schedules-api
- baseURL: https://volunteerreminder.com
  baseurl_source: declared
  description: Public agent signup (pending human email verification).
  name: Tall Timbers Group LLC Signups API
  slug: volunteerreminder-com-signups-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/volunteerreminder-com/capabilities/volunteerreminder-com-capability-edges.yml
  title: Tall Timbers Group LLC Business Capability Map
  type: CapabilityMap
  url: capabilities/volunteerreminder-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/volunteerreminder-com/agentic-access/volunteerreminder-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/volunteerreminder-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/volunteerreminder-com/plans/volunteerreminder-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/volunteerreminder-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/volunteerreminder-com/rules/volunteerreminder-com-rules.yml
  title: ''
  type: Spectral
  url: rules/volunteerreminder-com-rules.yml
- group: design
  href: https://artifacts.apis.io/volunteerreminder-com/json-ld/volunteerreminder-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/volunteerreminder-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/volunteerreminder-com/vocabulary/volunteerreminder-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/volunteerreminder-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/volunteerreminder-com/data-model/volunteerreminder-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/volunteerreminder-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/volunteerreminder-com/authentication/volunteerreminder-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/volunteerreminder-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/volunteerreminder-com/errors/volunteerreminder-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/volunteerreminder-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/volunteerreminder-com/conformance/volunteerreminder-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/volunteerreminder-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/volunteerreminder-com/llms/volunteerreminder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/volunteerreminder-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/volunteerreminder-com/well-known/volunteerreminder-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/volunteerreminder-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/volunteerreminder-com/hosts/volunteerreminder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/volunteerreminder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/volunteerreminder-com/vendors/volunteerreminder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/volunteerreminder-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://volunteerreminder.com/terms
- group: operate
  title: ''
  type: Support
  url: https://volunteerreminder.com/support
- group: auth
  title: ''
  type: Security
  url: https://volunteerreminder.com/account/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://volunteerreminder.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://volunteerreminder.com/pricing
- group: start
  title: ''
  type: Login
  url: https://volunteerreminder.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://volunteerreminder.com/alternatives/volunteerhub
- group: docs
  title: ''
  type: APIReference
  url: https://volunteerreminder.com/docs
- group: auth
  href: https://artifacts.apis.io/volunteerreminder-com/security/volunteerreminder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volunteerreminder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://volunteerreminder.com/
created: '2026-11-28'
description: VolunteerReminder provides automated volunteer shift reminders via text, email, and calendar invites. It helps organizations reduce no‑shows by sending scheduled shift notifications. Plans start at $3/month, with SMS included in higher tiers. The service is offered by Tall Timbers Group LLC and targets nonprofits and volunteer‑based groups.
image: https://volunteerreminder.com/assets/img/og-default.png
json_schemas:
- name: AccountResponse
  property_count: 6
  slug: volunteerreminder-com-account-response
- name: PutReminderSettingsRequest
  property_count: 5
  slug: volunteerreminder-com-put-reminder-settings-request
- name: ScheduleCreateRequest
  property_count: 15
  slug: volunteerreminder-com-schedule-create-request
- name: SchedulePreviewRequest
  property_count: 11
  slug: volunteerreminder-com-schedule-preview-request
- name: Schedule
  property_count: 21
  slug: volunteerreminder-com-schedule
- name: ScheduleUpdateRequest
  property_count: 16
  slug: volunteerreminder-com-schedule-update-request
jsonld:
- class_count: 48
  name: Volunteerreminder Com Context
  property_count: 127
  slug: volunteerreminder-com-context
layout: provider
modified: '2026-11-28'
name: Tall Timbers Group LLC
nav: Providers
network: true
overview: 'Tall Timbers Group LLC publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Billing API, Contacts API, and 6 more. Tagged areas include Company.


  The Tall Timbers Group LLC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tall Timbers Group LLC''s developer surface includes authentication, support, pricing, getting-started guide, API reference, and 19 more developer resources.'
plans:
- name: Tall Timbers Group LLC Plans Pricing
  plan_count: 3
  slug: volunteerreminder-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Tall Timbers Group LLC API Rules
  rule_count: 62
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 9
  slug: volunteerreminder-com-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.16
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tall Timbers Group LLC Authentication
  slug: volunteerreminder-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tall Timbers Group LLC Domain Security
  slug: volunteerreminder-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: volunteerreminder-com
tags:
- Company
website: https://volunteerreminder.com/
---
