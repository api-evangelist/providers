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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 2
  name: Luna Agentic Access
  operation_count: 46
  slug: getmyluna-app-agentic-access
  summary_line: 46 operations · 26 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://getmyluna.app
  baseurl_source: declared
  description: Sign-up, family members, invites and account deletion.
  name: Luna Account API
  slug: getmyluna-app-account-api
- baseURL: https://getmyluna.app
  baseurl_source: declared
  description: Allowlisted, non-PII product analytics.
  name: Luna Analytics API
  slug: getmyluna-app-analytics-api
- baseURL: https://getmyluna.app
  baseurl_source: declared
  description: Luna Plus AI summaries grounded in the family's own log, plus the notes Luna remembers.
  name: Luna Ask Luna API
  slug: getmyluna-app-ask-luna-api
- baseURL: https://getmyluna.app
  baseurl_source: declared
  description: Health, identity and machine-readable descriptions of Luna.
  name: Luna Discovery API
  slug: getmyluna-app-discovery-api
- baseURL: https://getmyluna.app
  baseurl_source: declared
  description: Live state, patterns, weekly nutrition/allergen records and growth measurements derived from the log.
  name: Luna Insights API
  slug: getmyluna-app-insights-api
- baseURL: https://getmyluna.app
  baseurl_source: declared
  description: The child's profile and family settings (region, units, timezone).
  name: Luna Profile API
  slug: getmyluna-app-profile-api
- baseURL: https://getmyluna.app
  baseurl_source: declared
  description: Bearer tokens for agents, scripts and the MCP connector.
  name: Luna Tokens API
  slug: getmyluna-app-tokens-api
- baseURL: https://getmyluna.app
  baseurl_source: declared
  description: 'Log and read the family''s events: feeds, sleep, nappies, solids, notes, measurements, supplements.'
  name: Luna Tracker API
  slug: getmyluna-app-tracker-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/getmyluna-app/capabilities/getmyluna-app-capability-edges.yml
  title: Luna Business Capability Map
  type: CapabilityMap
  url: capabilities/getmyluna-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/getmyluna-app/agentic-access/getmyluna-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getmyluna-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/getmyluna-app/rules/getmyluna-app-rules.yml
  title: ''
  type: Spectral
  url: rules/getmyluna-app-rules.yml
- group: design
  href: https://artifacts.apis.io/getmyluna-app/json-ld/getmyluna-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getmyluna-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/getmyluna-app/vocabulary/getmyluna-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getmyluna-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getmyluna-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getmyluna-app/data-model/getmyluna-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getmyluna-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/getmyluna-app/cli/getmyluna-app-cli.yml
  title: ''
  type: CLI
  url: cli/getmyluna-app-cli.yml
- group: design
  href: https://artifacts.apis.io/getmyluna-app/conventions/getmyluna-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getmyluna-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/getmyluna-app/conventions/getmyluna-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getmyluna-app-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://getmyluna.app/contact
- group: design
  href: https://artifacts.apis.io/getmyluna-app/errors/getmyluna-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getmyluna-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getmyluna-app/conformance/getmyluna-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getmyluna-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getmyluna-app/llms/getmyluna-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getmyluna-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/getmyluna-app/well-known/getmyluna-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getmyluna-app-security.txt
- group: agent
  href: https://artifacts.apis.io/getmyluna-app/well-known/getmyluna-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getmyluna-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/getmyluna-app/hosts/getmyluna-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getmyluna-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/getmyluna-app/vendors/getmyluna-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getmyluna-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://getmyluna.app/login
- group: docs
  title: ''
  type: APIReference
  url: https://getmyluna.app/redoc
- group: auth
  href: https://artifacts.apis.io/getmyluna-app/authentication/getmyluna-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getmyluna-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getmyluna-app/security/getmyluna-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getmyluna-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getmyluna-app/security/getmyluna-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getmyluna-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getmyluna.app/
- group: docs
  title: ''
  type: Documentation
  url: https://getmyluna.app/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getmyluna.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getmyluna.app/terms
- group: operate
  title: ''
  type: Contact
  url: https://getmyluna.app/contact
created: '2026-11-10'
description: Luna is a free baby tracker for feeds, sleep, nappies, solids and routines, built by a parent for parents in the UK. It provides a shared family log that adjusts to a child’s exact age, offering free core tracking without monetisation. Luna also offers a hosted MCP connector for AI assistants to log events and query data with user consent.
image: https://getmyluna.app/static/og-image.png?v=ceb97dad20
json_schemas:
- name: AnalyticsRequest
  property_count: 2
  slug: getmyluna-app-analytics-request
- name: AskRequest
  property_count: 1
  slug: getmyluna-app-ask-request
- name: AskResponse
  property_count: 7
  slug: getmyluna-app-ask-response
- name: LiveStatus
  property_count: 19
  slug: getmyluna-app-live-status
- name: LogEventRequest
  property_count: 13
  slug: getmyluna-app-log-event-request
- name: MeResponse
  property_count: 7
  slug: getmyluna-app-me-response
- name: NoteDeleteRequest
  property_count: 1
  slug: getmyluna-app-note-delete-request
- name: NotesResponse
  property_count: 1
  slug: getmyluna-app-notes-response
- name: OkResponse
  property_count: 1
  slug: getmyluna-app-ok-response
- name: OnboardRequest
  property_count: 15
  slug: getmyluna-app-onboard-request
- name: PatternsResponse
  property_count: 14
  slug: getmyluna-app-patterns-response
- name: Profile
  property_count: 14
  slug: getmyluna-app-profile
- name: ProfileUpdateRequest
  property_count: 8
  slug: getmyluna-app-profile-update-request
- name: TokenRequest
  property_count: 2
  slug: getmyluna-app-token-request
- name: TokenResponse
  property_count: 5
  slug: getmyluna-app-token-response
- name: TokenRevokeRequest
  property_count: 1
  slug: getmyluna-app-token-revoke-request
- name: TokensResponse
  property_count: 1
  slug: getmyluna-app-tokens-response
jsonld:
- class_count: 67
  name: Getmyluna App Context
  property_count: 165
  slug: getmyluna-app-context
layout: provider
modified: '2026-11-10'
name: Luna
nav: Providers
network: true
overview: 'Luna publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Analytics API, Ask Luna API, and 5 more. Tagged areas include Baby Tracker, Shared Log, Health Tracking, and Family Care.


  The Luna catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Luna''s developer surface includes CLI, API reference, authentication, documentation, and 24 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Luna API Rules
  rule_count: 74
  severity_counts:
    error: 63
    hint: 0
    info: 5
    warn: 6
  slug: getmyluna-app-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 12.1
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.98
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 76.2
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getmyluna-app/getmyluna-app-2026-12-08T212131.png
security:
- kind: authentication
  name: Luna Authentication
  slug: getmyluna-app-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Luna Domain Security
  slug: getmyluna-app-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Luna Vulnerability Disclosure
  slug: getmyluna-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: getmyluna-app-ask-and-manage-notes
  slug: getmyluna-app-ask-and-manage-notes
  url: https://artifacts.apis.io/getmyluna-app/skills/getmyluna-app-ask-and-manage-notes.md
- name: getmyluna-app-create-family-account
  slug: getmyluna-app-create-family-account
  url: https://artifacts.apis.io/getmyluna-app/skills/getmyluna-app-create-family-account.md
- name: getmyluna-app-log-event-workflow
  slug: getmyluna-app-log-event-workflow
  url: https://artifacts.apis.io/getmyluna-app/skills/getmyluna-app-log-event-workflow.md
- name: getmyluna-app-manage-profile
  slug: getmyluna-app-manage-profile
  url: https://artifacts.apis.io/getmyluna-app/skills/getmyluna-app-manage-profile.md
- name: getmyluna-app-token-management
  slug: getmyluna-app-token-management
  url: https://artifacts.apis.io/getmyluna-app/skills/getmyluna-app-token-management.md
slug: getmyluna-app
tags:
- Baby Tracker
- Shared Log
- Health Tracking
- Family Care
website: https://getmyluna.app/
---
