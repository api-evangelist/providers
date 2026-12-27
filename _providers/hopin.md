---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: RingCentral Events Agentic Access
  operation_count: 31
  slug: hopin-agentic-access
  summary_line: 31 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.events.ringcentral.com
  baseurl_source: declared
  description: Bank question management
  name: RingCentral Events Bank Questions API
  slug: hopin-bank-questions-api
- baseURL: https://api.events.ringcentral.com
  baseurl_source: declared
  description: Booth management
  name: RingCentral Events Booths API
  slug: hopin-booths-api
- baseURL: https://api.events.ringcentral.com
  baseurl_source: declared
  description: Data subscription webhooks
  name: RingCentral Events Data Subscriptions API
  slug: hopin-data-subscriptions-api
- baseURL: https://api.events.ringcentral.com
  baseurl_source: declared
  description: Event management
  name: RingCentral Events API
  slug: hopin-events-api
- baseURL: https://api.events.ringcentral.com
  baseurl_source: declared
  description: Health check endpoints
  name: RingCentral Events Health API
  slug: hopin-health-api
- baseURL: https://api.events.ringcentral.com
  baseurl_source: declared
  description: Magic link management
  name: RingCentral Events Magic Links API
  slug: hopin-magic-links-api
- baseURL: https://api.events.ringcentral.com
  baseurl_source: declared
  description: Organization management
  name: RingCentral Events Organizations API
  slug: hopin-organizations-api
- baseURL: https://api.events.ringcentral.com
  baseurl_source: declared
  description: Event registration management
  name: RingCentral Events Registrations API
  slug: hopin-registrations-api
- baseURL: https://api.events.ringcentral.com
  baseurl_source: declared
  description: Event reporting
  name: RingCentral Events Reports API
  slug: hopin-reports-api
- baseURL: https://api.events.ringcentral.com
  baseurl_source: declared
  description: Event schedule management
  name: RingCentral Events Schedule Items API
  slug: hopin-schedule-items-api
- baseURL: https://api.events.ringcentral.com
  baseurl_source: declared
  description: Event session management
  name: RingCentral Events Sessions API
  slug: hopin-sessions-api
- baseURL: https://api.events.ringcentral.com
  baseurl_source: declared
  description: Event stage management
  name: RingCentral Events Stages API
  slug: hopin-stages-api
- baseURL: https://api.events.ringcentral.com
  baseurl_source: declared
  description: Event template management
  name: RingCentral Events Templates API
  slug: hopin-templates-api
- baseURL: https://api.events.ringcentral.com
  baseurl_source: declared
  description: Ticket management
  name: RingCentral Events Tickets API
  slug: hopin-tickets-api
artifact_total: 43
collections:
- collection_type: open
  name: RingCentral Events Bank Questions API
  slug: open-hopin-bank-questions-api
- collection_type: open
  name: RingCentral Events Bank Questions Booths API
  slug: open-hopin-booths-api
- collection_type: open
  name: RingCentral Events Bank Questions Data Subscriptions API
  slug: open-hopin-data-subscriptions-api
- collection_type: open
  name: RingCentral Bank Questions Events API
  slug: open-hopin-events-api
- collection_type: open
  name: RingCentral Events Bank Questions Health API
  slug: open-hopin-health-api
- collection_type: open
  name: RingCentral Events Bank Questions Magic Links API
  slug: open-hopin-magic-links-api
- collection_type: open
  name: RingCentral Events Bank Questions Organizations API
  slug: open-hopin-organizations-api
- collection_type: open
  name: RingCentral Events Bank Questions Registrations API
  slug: open-hopin-registrations-api
- collection_type: open
  name: RingCentral Events Bank Questions Reports API
  slug: open-hopin-reports-api
- collection_type: open
  name: RingCentral Events Bank Questions Schedule Items API
  slug: open-hopin-schedule-items-api
- collection_type: open
  name: RingCentral Events Bank Questions Sessions API
  slug: open-hopin-sessions-api
- collection_type: open
  name: RingCentral Events Bank Questions Stages API
  slug: open-hopin-stages-api
- collection_type: open
  name: RingCentral Events Bank Questions Templates API
  slug: open-hopin-templates-api
- collection_type: open
  name: RingCentral Events Bank Questions Tickets API
  slug: open-hopin-tickets-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ringcentral-events/overview
- group: commercial
  href: https://artifacts.apis.io/hopin/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/hopin/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hopin/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.ringcentral.com/
- group: agent
  href: https://artifacts.apis.io/hopin/agentic-access/hopin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hopin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hopin/security/hopin-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hopin-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hopin/security/hopin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hopin-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hopin/authentication/hopin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hopin-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hopin/scopes/hopin-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hopin-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hopin-team
- group: docs
  title: ''
  type: Documentation
  url: https://developer.events.ringcentral.com/external-api
- group: start
  title: ''
  type: Portal
  url: https://developer.events.ringcentral.com/
- group: build
  title: ''
  type: PostmanCollection
  url: https://github.com/hopin-team/hopin-external-api-collection
- group: auth
  title: ''
  type: Authentication
  url: https://developer.events.ringcentral.com/external-api/guides/authentication
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.events.ringcentral.com/external-api/changelog
- group: operate
  title: ''
  type: Status
  url: https://status.ringcentral.com/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://support.ringcentral.com/release-notes/ringex/video/events.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ringcentral.com/pricing/events.html
- group: company
  title: ''
  type: Blog
  url: https://www.ringcentral.com/us/en/blog/
- group: operate
  title: ''
  type: Support
  url: https://events-support.ringcentral.com/
created: '2024-01-01'
description: RingCentral Events (formerly Hopin) is a virtual and hybrid event management platform with REST APIs for managing organizations, events, sessions, stages, booths, registrations, attendees, tickets, reports, and data subscriptions. Acquired by RingCentral from Hopin in August 2023, the platform enables planning and producing engaging virtual, hybrid, and in-person event experiences. API access is available on the Enterprise plan.
examples:
- key_count: 4
  name: Create Data Subscription
  slug: create-data-subscription
- key_count: 4
  name: Create Magic Link
  slug: create-magic-link
- key_count: 4
  name: Create Registration
  slug: create-registration
- key_count: 4
  name: List Events
  slug: list-events
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hopin.png
json_schemas:
- name: RingCentral Events API Schema
  property_count: 0
  slug: ringcentral-events
jsonld:
- class_count: 44
  name: Ringcentral Events Context
  property_count: 8
  slug: ringcentral-events-context
layout: provider
modified: '2026-09-16'
name: RingCentral Events
nav: Providers
network: true
overview: 'RingCentral Events publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Bank Questions API, Booths API, Data Subscriptions API, and 11 more. Tagged areas include Event, Virtual Events, Hybrid Events, Webinars, and Event Management.


  The RingCentral Events catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RingCentral Events'' developer surface includes authentication, documentation, developer portal, changelog, status page, release notes, pricing, and 14 more developer resources.'
plans:
- name: Plans
  plan_count: 4
  slug: plans
random_paper: 22
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: RingCentral Events — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: hopin-jsonschema-spectral-rules
scopes:
- name: RingCentral Events Scopes
  scope_count: 2
  slug: hopin-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.91
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.7
    catalog_earned_first_party: 0.0
    catalog_gap: 58.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 9.8
    contract_quality: 61.5
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 33.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hopin/hopin-2026-06-20T182829.png
security:
- kind: authentication
  name: RingCentral Events Authentication
  slug: hopin-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: RingCentral Events Domain Security
  slug: hopin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: RingCentral Events Trust Center
  slug: hopin-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, GDPR
slug: hopin
tags:
- Event
- Virtual Events
- Hybrid Events
- Webinars
- Event Management
- Registration
- Sessions
- Networking
website: https://www.ringcentral.com/
---
