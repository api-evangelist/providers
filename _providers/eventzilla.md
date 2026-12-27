---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    openapi_examples: partial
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
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Eventzilla Agentic Access
  operation_count: 19
  slug: eventzilla-agentic-access
  summary_line: 19 operations · 7 acting
api_count: 1
apis:
- baseURL: https://www.eventzillaapi.net/api/v2/
  baseurl_source: declared
  description: Attendee management and check-in operations
  name: Eventzilla Attendees API
  slug: eventzilla-attendees-api
- baseURL: https://www.eventzillaapi.net/api/v2/
  baseurl_source: declared
  conformant_ops: 1
  description: Event category operations
  name: Eventzilla Categories API
  slug: eventzilla-categories-api
- baseURL: https://www.eventzillaapi.net/api/v2/
  baseurl_source: declared
  description: Checkout workflow operations
  name: Eventzilla Checkout API
  slug: eventzilla-checkout-api
- baseURL: https://www.eventzillaapi.net/api/v2/
  baseurl_source: declared
  description: Event listing and detail operations
  name: Eventzilla Events API
  slug: eventzilla-events-api
- baseURL: https://www.eventzillaapi.net/api/v2/
  baseurl_source: declared
  description: Ticket type operations
  name: Eventzilla Tickets API
  slug: eventzilla-tickets-api
- baseURL: https://www.eventzillaapi.net/api/v2/
  baseurl_source: declared
  description: Transaction and order operations
  name: Eventzilla Transactions API
  slug: eventzilla-transactions-api
- baseURL: https://www.eventzillaapi.net/api/v2/
  baseurl_source: declared
  description: Organizer and sub-organizer operations
  name: Eventzilla Users API
  slug: eventzilla-users-api
artifact_total: 35
collections:
- collection_type: open
  name: Eventzilla Attendees API
  slug: open-eventzilla-attendees-api
- collection_type: open
  name: Eventzilla Attendees Categories API
  slug: open-eventzilla-categories-api
- collection_type: open
  name: Eventzilla Attendees Checkout API
  slug: open-eventzilla-checkout-api
- collection_type: open
  name: Eventzilla Attendees Events API
  slug: open-eventzilla-events-api
- collection_type: open
  name: Eventzilla Attendees Tickets API
  slug: open-eventzilla-tickets-api
- collection_type: open
  name: Eventzilla Attendees Transactions API
  slug: open-eventzilla-transactions-api
- collection_type: open
  name: Eventzilla Attendees Users API
  slug: open-eventzilla-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/eventzilla/plans/basic.yml
  title: ''
  type: Plans
  url: plans/basic.yml
- group: operate
  href: https://artifacts.apis.io/eventzilla/rate-limits/default.yml
  title: ''
  type: RateLimits
  url: rate-limits/default.yml
- group: commercial
  href: https://artifacts.apis.io/eventzilla/finops/overview.yml
  title: ''
  type: FinOps
  url: finops/overview.yml
- group: company
  title: ''
  type: Website
  url: https://www.eventzilla.net/
- group: agent
  href: https://artifacts.apis.io/eventzilla/agentic-access/eventzilla-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eventzilla-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eventzilla/security/eventzilla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eventzilla-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/eventzilla/authentication/eventzilla-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eventzilla-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.eventzilla.net/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.eventzilla.net/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.eventzilla.net/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.eventzilla.net/blog/
- group: operate
  title: ''
  type: Support
  url: https://community.eventzilla.net/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eventzilla.net/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eventzilla.net/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://app.eventzilla.net/us/login
- group: start
  title: ''
  type: Signup
  url: https://www.eventzilla.net/
- group: company
  title: ''
  type: About
  url: https://www.eventzilla.net/about/
- group: commercial
  href: https://artifacts.apis.io/eventzilla/terms/eventzilla-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eventzilla-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eventzilla/eligibility/eventzilla-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eventzilla-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eventzilla/ai-preferences/eventzilla-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eventzilla-ai-preferences.yml
description: Eventzilla is an event registration and ticketing platform that provides a REST API for managing events, ticket types, registrations, discounts, and attendee check-in workflows. The API uses predictable, resource-oriented URLs organized around the JSON format, enabling integrations for event creation, attendee management, order processing, and check-in operations.
examples:
- key_count: 2
  name: Checkin Request
  slug: checkin-request
- key_count: 6
  name: Checkin Response
  slug: checkin-response
- key_count: 4
  name: Checkout Create Request
  slug: checkout-create-request
- key_count: 8
  name: Checkout Create Response
  slug: checkout-create-response
- key_count: 2
  name: List Events
  slug: list-events
finops:
- has_sources: false
  method: generated
  name: Overview
  primary_unit: ''
  service_category: ''
  slug: overview
  template: true
image: https://www.eventzilla.net/favicon.ico
json_schemas:
- name: Attendee
  property_count: 20
  slug: attendee
- name: Event
  property_count: 25
  slug: event
- name: Ticket
  property_count: 23
  slug: ticket
- name: Transaction
  property_count: 20
  slug: transaction
- name: User
  property_count: 20
  slug: user
jsonld:
- class_count: 56
  name: context Context
  property_count: 6
  slug: context
layout: provider
modified: '2026-06-13'
name: Eventzilla
nav: Providers
network: true
overview: 'Eventzilla publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Attendees API, Categories API, Checkout API, and 4 more. Tagged areas include Event, Ticketing, Registration, Attendees, and Event Management.


  The Eventzilla catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eventzilla''s developer surface includes authentication, developer portal, documentation, pricing, engineering blog, support, signup flow, and 13 more developer resources.'
plans:
- name: Basic
  plan_count: 0
  slug: basic
- name: Plus
  plan_count: 0
  slug: plus
- name: Pro
  plan_count: 0
  slug: pro
- name: Unlimited
  plan_count: 0
  slug: unlimited
random_paper: 6
rate_limits:
- limit_count: 2
  name: Default
  slug: default
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Eventzilla — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: eventzilla-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.51
  coverage:
    artifact_dirs: 23
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 9.8
    contract_quality: 59.6
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/eventzilla/eventzilla-2026-06-20T180909.png
security:
- kind: authentication
  name: Eventzilla Authentication
  slug: eventzilla-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Eventzilla Domain Security
  slug: eventzilla-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eventzilla
tags:
- Event
- Ticketing
- Registration
- Attendees
- Event Management
website: https://www.eventzilla.net/
---
