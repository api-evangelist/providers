---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Recal Agentic Access
  operation_count: 38
  slug: recal-agentic-access
  summary_line: 38 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.recal.dev
  baseurl_source: declared
  description: The Organization API from Recal — 3 operation(s) for organization.
  name: Recal Organization API
  slug: recal-organization-api
- baseURL: https://api.recal.dev
  baseurl_source: declared
  description: Routes for the Organization Scheduling
  name: Recal Organization Scheduling API
  slug: recal-organization-scheduling-api
- baseURL: https://api.recal.dev
  baseurl_source: declared
  description: The Organizations Calendar API from Recal — 1 operation(s) for organizations calendar.
  name: Recal Organizations Calendar API
  slug: recal-organizations-calendar-api
- baseURL: https://api.recal.dev
  baseurl_source: declared
  description: Routes for the User Calendar
  name: Recal User Calendar API
  slug: recal-user-calendar-api
- baseURL: https://api.recal.dev
  baseurl_source: declared
  description: Routes for the User OAuth
  name: Recal User OAuth API
  slug: recal-user-oauth-api
- baseURL: https://api.recal.dev
  baseurl_source: declared
  description: Routes for the User Scheduling
  name: Recal User Scheduling API
  slug: recal-user-scheduling-api
- baseURL: https://api.recal.dev
  baseurl_source: declared
  description: Routes for the Users
  name: Recal Users API
  slug: recal-users-api
artifact_total: 29
asyncapis:
- description: ''
  name: Recal Webhooks
  slug: recal-webhooks
common:
- group: other
  href: https://artifacts.apis.io/recal/capabilities/recal-capability-edges.yml
  title: Recal Business Capability Map
  type: CapabilityMap
  url: capabilities/recal-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/recal/agentic-access/recal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/recal-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/recal/rules/recal-rules.yml
  title: ''
  type: Spectral
  url: rules/recal-rules.yml
- group: design
  href: https://artifacts.apis.io/recal/json-ld/recal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/recal-context.jsonld
- group: design
  href: https://artifacts.apis.io/recal/vocabulary/recal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/recal-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/recal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/recal/asyncapi/recal-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/recal-webhooks.yml
- group: design
  href: https://artifacts.apis.io/recal/data-model/recal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/recal-data-model.yml
- group: auth
  href: https://artifacts.apis.io/recal/authentication/recal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recal-authentication.yml
- group: design
  href: https://artifacts.apis.io/recal/errors/recal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/recal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/recal/conformance/recal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recal-conformance.yml
- group: other
  href: https://artifacts.apis.io/recal/overlays/recal-openapi-overlay.yml
  title: ''
  type: Overlay
  url: overlays/recal-openapi-overlay.yml
- group: agent
  href: https://artifacts.apis.io/recal/well-known/recal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recal-well-known.yml
- group: other
  href: https://artifacts.apis.io/recal/hosts/recal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recal-hosts.yml
- group: other
  href: https://artifacts.apis.io/recal/vendors/recal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recal-vendors.yml
- group: build
  href: https://artifacts.apis.io/recal/packages/recal-packages.yml
  title: ''
  type: SDKs
  url: packages/recal-packages.yml
- group: build
  href: https://artifacts.apis.io/recal/packages/recal-packages.yml
  title: ''
  type: Packages
  url: packages/recal-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recal.dev/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recal.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: http://github.com/recal-dev/
- group: company
  title: ''
  type: Blog
  url: https://recal.dev/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.recal.dev/core/oauth/setup-prompt
- group: docs
  title: ''
  type: Documentation
  url: https://docs.recal.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://api.recal.dev/v1/swagger
- group: auth
  href: https://artifacts.apis.io/recal/security/recal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recal.dev/
- group: commercial
  href: https://artifacts.apis.io/recal/terms/recal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/recal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/recal/privacy/recal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/recal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/recal/eligibility/recal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/recal-eligibility.yml
created: '2026-10-18'
description: Recal provides a unified Calendar & Scheduling Integration API and SDK that lets developers connect to Google Calendar, Microsoft Outlook, and other calendar services through a single API, eliminating provider‑specific code. The platform offers REST endpoints, SDKs, and a developer dashboard for managing integrations, OAuth flows, and scheduling features.
image: https://framerusercontent.com/images/z5OtQokcjGqQ9XkYSVX3HxjSLg.png
json_schemas:
- name: AuthConnection
  property_count: 8
  slug: recal-auth-connection
- name: CreateEvent
  property_count: 10
  slug: recal-create-event
- name: CreateMetaEvent
  property_count: 9
  slug: recal-create-meta-event
- name: Event
  property_count: 10
  slug: recal-event
- name: FailedCalendar
  property_count: 4
  slug: recal-failed-calendar
- name: FailedFreeBusyUser
  property_count: 4
  slug: recal-failed-free-busy-user
- name: FreeBusyFailureReason
  property_count: 0
  slug: recal-free-busy-failure-reason
- name: MetaEvent
  property_count: 8
  slug: recal-meta-event
- name: Organization
  property_count: 4
  slug: recal-organization
- name: TimeRange
  property_count: 2
  slug: recal-time-range
- name: UpdateEvent
  property_count: 10
  slug: recal-update-event
- name: UpdateMetaEvent
  property_count: 9
  slug: recal-update-meta-event
jsonld:
- class_count: 14
  name: Recal Context
  property_count: 36
  slug: recal-context
layout: provider
modified: '2026-10-18'
name: Recal
nav: Providers
network: true
overview: 'Recal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Organization API, Organization Scheduling API, Organizations Calendar API, and 4 more. Tagged areas include Calendar API, Scheduling, SDK, Multi-Tenant, and Recruiting.


  The Recal catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Recal''s developer surface includes authentication, engineering blog, getting-started guide, documentation, API reference, and 24 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Recal API Rules
  rule_count: 61
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 5
  slug: recal-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.76
  coverage:
    artifact_dirs: 33
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 77.6
    developer_ergonomics: 50.6
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/recal/recal-2026-11-03T142038.png
security:
- kind: authentication
  name: Recal Authentication
  slug: recal-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Recal Domain Security
  slug: recal-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: recal-create-organization-with-members
  slug: recal-create-organization-with-members
  url: https://artifacts.apis.io/recal/skills/recal-create-organization-with-members.md
- name: recal-user-calendar-manage-event
  slug: recal-user-calendar-manage-event
  url: https://artifacts.apis.io/recal/skills/recal-user-calendar-manage-event.md
- name: recal-user-scheduling
  slug: recal-user-scheduling
  url: https://artifacts.apis.io/recal/skills/recal-user-scheduling.md
- name: recal-verify-and-get-token
  slug: recal-verify-and-get-token
  url: https://artifacts.apis.io/recal/skills/recal-verify-and-get-token.md
slug: recal
tags:
- Calendar API
- Scheduling
- SDK
- Multi-Tenant
- Recruiting
- Marketplace
- AI Agents
website: https://recal.dev/
---
