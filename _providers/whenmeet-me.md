---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Cross‑provider group scheduling API providing availability ranking, personal and team booking links, and integrations.
  name: WhenMeet.me API
  slug: whenmeetme-api
- baseURL: https://whenmeet.me
  baseurl_source: declared
  description: 'Cross-provider group scheduling: rank meeting times when everyone is free (Google Calendar + Microsoft Outlook live data, hand-marked availability for everyone else — published only for a proven addre'
  name: WhenMeet.me API API
  slug: whenmeet-me-api-api
artifact_total: 14
asyncapis:
- description: ''
  name: Whenmeet Me Webhooks
  slug: whenmeet-me-webhooks
common:
- group: design
  href: https://artifacts.apis.io/whenmeet-me/rules/whenmeet-me-rules.yml
  title: ''
  type: Spectral
  url: rules/whenmeet-me-rules.yml
- group: design
  href: https://artifacts.apis.io/whenmeet-me/json-ld/whenmeet-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/whenmeet-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/whenmeet-me/vocabulary/whenmeet-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whenmeet-me-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/whenmeet-me/conventions/whenmeet-me-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/whenmeet-me-conventions.yml
- group: design
  href: https://artifacts.apis.io/whenmeet-me/conventions/whenmeet-me-conventions.yml
  title: ''
  type: Conventions
  url: conventions/whenmeet-me-conventions.yml
- group: design
  href: https://artifacts.apis.io/whenmeet-me/conformance/whenmeet-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whenmeet-me-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/whenmeet-me/plans/whenmeet-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whenmeet-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/whenmeet-me/asyncapi/whenmeet-me-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/whenmeet-me-webhooks.yml
- group: design
  href: https://artifacts.apis.io/whenmeet-me/data-model/whenmeet-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whenmeet-me-data-model.yml
- group: auth
  href: https://artifacts.apis.io/whenmeet-me/security/whenmeet-me-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/whenmeet-me-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/whenmeet-me/errors/whenmeet-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whenmeet-me-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/whenmeet-me/llms/whenmeet-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whenmeet-me-llms.txt
- group: auth
  href: https://artifacts.apis.io/whenmeet-me/well-known/whenmeet-me-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/whenmeet-me-security.txt
- group: agent
  href: https://artifacts.apis.io/whenmeet-me/well-known/whenmeet-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whenmeet-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/whenmeet-me/hosts/whenmeet-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whenmeet-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/whenmeet-me/vendors/whenmeet-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whenmeet-me-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://whenmeet.me/integrations/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whenmeet.me/terms
- group: operate
  title: ''
  type: Support
  url: https://whenmeet.me/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whenmeet.me/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://whenmeet.me/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://whenmeet.me/docs
- group: auth
  href: https://artifacts.apis.io/whenmeet-me/security/whenmeet-me-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/whenmeet-me-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/whenmeet-me/security/whenmeet-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whenmeet-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whenmeet.me/
created: '2026-11-28'
description: WhenMeet.me provides a free group scheduling platform that lets users find a common meeting time across multiple calendar providers such as Google Calendar, Microsoft Outlook/365, and public iCloud feeds. Users can create booking links without signing up, connect calendars optionally, and share links that automatically generate Google Meet or Microsoft Teams calls. The service supports team links, integrations with HubSpot, Salesforce, Pipedrive, Slack, and webhooks, and offers a Pro plan for unlimited calendars and advanced integrations. It emphasizes privacy by only storing busy‑interval data and not full event details.
image: https://whenmeet.me/og-image.png
json_schemas:
- name: EventTypeInput
  property_count: 19
  slug: whenmeet-me-event-type-input
- name: EventType
  property_count: 23
  slug: whenmeet-me-event-type
- name: HostBooking
  property_count: 18
  slug: whenmeet-me-host-booking
- name: ImportPreview
  property_count: 5
  slug: whenmeet-me-import-preview
- name: ManagedBooking
  property_count: 16
  slug: whenmeet-me-managed-booking
- name: WeeklyHours
  property_count: 7
  slug: whenmeet-me-weekly-hours
jsonld:
- class_count: 24
  name: Whenmeet Me Context
  property_count: 106
  slug: whenmeet-me-context
layout: provider
modified: '2026-11-28'
name: WhenMeet.me
nav: Providers
network: true
overview: 'WhenMeet.me publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Scheduling, Calendar, Group Meetings, Free Plan, and Integration.


  The WhenMeet.me catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  WhenMeet.me''s developer surface includes support, pricing, API reference, and 22 more developer resources.'
plans:
- name: WhenMeet.me Plans Pricing
  plan_count: 2
  slug: whenmeet-me-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: WhenMeet.me API Rules
  rule_count: 47
  severity_counts:
    error: 34
    hint: 0
    info: 3
    warn: 10
  slug: whenmeet-me-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.93
  coverage:
    artifact_dirs: 19
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 11.6
    discoverability: 83.9
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: WhenMeet.me Domain Security
  slug: whenmeet-me-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: WhenMeet.me Vulnerability Disclosure
  slug: whenmeet-me-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: whenmeet-me
tags:
- Scheduling
- Calendar
- Group Meetings
- Free Plan
- Integration
website: https://whenmeet.me/
---
