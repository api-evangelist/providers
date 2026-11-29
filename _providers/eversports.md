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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.7
  scored_at: '2026-11-28'
api_count: 3
apis:
- description: Read-only GraphQL API serving a venue's activity schedules — classes, trainings, workshops, courses, events, retreats, camps, and educations — with venue, teacher, room, sport, and availability detail
  name: Eversports Provider API
  slug: eversports-provider-api
- description: GraphQL API for aggregator partners exposing venues, classes, sessions, and reservations, plus mutations to make, cancel, and check in reservations. Separate test and production hosts. Bearer auth, Re
  name: Eversports Aggregator API
  slug: eversports-aggregator-api
- description: Legacy JSON:API REST integration API used by aggregator and partner systems to manage users, venues, courts, and orders on the Eversports platform. Requests and responses follow the jsonapi.org format
  name: Eversports Integration API (v2)
  slug: eversports-integration-api-v2
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://www.eversports.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aggregator.eversports.io/
- group: docs
  title: ''
  type: Documentation
  url: https://helpcenter.eversportsmanager.com/what-is-the-provider-api
- group: operate
  title: ''
  type: Support
  url: https://helpcenter.eversportsmanager.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eversport
- group: commercial
  title: ''
  type: Pricing
  url: https://www.eversportsmanager.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.eversportsmanager.com/demo
- group: start
  title: ''
  type: Login
  url: https://app.eversportsmanager.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eversportsmanager.com/gtc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eversportsmanager.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/eversports/authentication/eversports-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eversports-authentication.yml
- group: design
  href: https://artifacts.apis.io/eversports/conventions/eversports-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eversports-conventions.yml
- group: design
  href: https://artifacts.apis.io/eversports/conformance/eversports-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eversports-conformance.yml
- group: design
  href: https://artifacts.apis.io/eversports/errors/eversports-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/eversports-error-codes.yml
- group: design
  href: https://artifacts.apis.io/eversports/lifecycle/eversports-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eversports-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/eversports/sandbox/eversports-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/eversports-sandbox.yml
- group: design
  href: https://artifacts.apis.io/eversports/data-model/eversports-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eversports-data-model.yml
- group: agent
  href: https://artifacts.apis.io/eversports/mcp/eversports-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/eversports-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eversports/llms/eversports-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eversports-llms.txt
- group: agent
  href: https://artifacts.apis.io/eversports/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/eversports/security/eversports-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eversports-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/eversports/terms/eversports-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eversports-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eversports/privacy/eversports-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eversports-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eversports/eligibility/eversports-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eversports-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eversports/ai-preferences/eversports-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eversports-ai-preferences.yml
created: '2026-07-17'
description: 'Eversports is a European sports and fitness platform that lets consumers discover and book classes, courts, and memberships across studios, gyms, and clubs, and gives those businesses a back-office management suite (Eversports Manager) for scheduling, bookings, payments, and customer management. Eversports Manager exposes two public GraphQL APIs: a read-only Provider API that serves a venue''s activity schedules (classes, trainings, workshops, courses, events, retreats, camps, educations) with venue, teacher, room, sport, and availability detail; and an Aggregator API that exposes venues, classes, sessions, and reservations plus mutations to make, cancel, and check in reservations for aggregator partners. Both APIs authenticate with a Bearer token issued by Eversports and use Relay-style cursor pagination.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eversports.png
layout: provider
modified: '2026-07-19'
name: Eversports
nav: Providers
network: true
overview: 'Eversports is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Fitness, Booking, and Scheduling.


  Eversports'' developer surface includes documentation, support, pricing, signup flow, authentication, sandbox, and 19 more developer resources.'
random_paper: 25
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 37.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.3
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 4.5
    contract_quality: 40.2
    developer_ergonomics: 44.6
    discoverability: 78.6
    operational_transparency: 4.8
  previous_composite: 38.3
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eversports/eversports-2026-07-25T213739.png
security:
- kind: authentication
  name: Eversports Authentication
  slug: eversports-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Eversports Domain Security
  slug: eversports-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: List sessions and make a reservation
  slug: eversports-book-a-session
- name: Sync a venue's activity schedule
  slug: eversports-sync-activity-schedule
slug: eversports
tags:
- Company
- Sports
- Fitness
- Booking
- Scheduling
- Wellness
- GraphQL
- Reservations
- Event
website: https://www.eversports.com
---
