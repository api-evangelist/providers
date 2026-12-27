---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://time-api.findtime.io
  baseurl_source: declared
  description: 'Read-only REST API for time intelligence: natural-language time questions (/time/answer), packaged time snapshots, current time, DST schedules, conversion, overlap hours, meeting finding, proposed-tim'
  name: findtime.io Time Intelligence API
  slug: time-intelligence-api
- baseURL: https://api.findtime.io
  baseurl_source: declared
  description: 'Agent booking routes on the findtime.io booking server: guests'' agents read a host profile, list open times and request, track, cancel or reschedule a booking; hosts'' agents read and change their book'
  name: findtime.io Booking API
  slug: booking-api
- description: Model Context Protocol server exposing findtime.io time, DST, conversion, overlap, meeting-planning, location and saved-team tools, plus guest and host booking tools on the hosted connector. Hosted at
  name: findtime.io MCP Server
  slug: mcp-server
artifact_total: 25
common:
- group: operate
  href: https://artifacts.apis.io/findtime-io/rate-limits/findtime-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/findtime-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/findtime-io/plans/findtime-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/findtime-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/findtime-io/rules/findtime-io-rules.yml
  title: ''
  type: Spectral
  url: rules/findtime-io-rules.yml
- group: design
  href: https://artifacts.apis.io/findtime-io/json-ld/findtime-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/findtime-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/findtime-io/vocabulary/findtime-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/findtime-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/findtime-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/findtime-io/data-model/findtime-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/findtime-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/findtime-io/changelog/findtime-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/findtime-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/findtime-io/conventions/findtime-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/findtime-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/findtime-io/conventions/findtime-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/findtime-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/findtime-io/authentication/findtime-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/findtime-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/findtime-io/scopes/findtime-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/findtime-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/findtime-io/errors/findtime-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/findtime-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/findtime-io/conformance/findtime-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/findtime-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/findtime-io/llms/findtime-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findtime-io-llms.txt
- group: build
  href: https://artifacts.apis.io/findtime-io/mcp/findtime-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/findtime-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/findtime-io/mcp/findtime-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/findtime-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/findtime-io/well-known/findtime-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/findtime-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/findtime-io/hosts/findtime-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/findtime-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/findtime-io/integrations/findtime-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/findtime-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/findtime-io/vendors/findtime-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/findtime-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/findtime-io/packages/findtime-io-packages.yml
  title: ''
  type: SDKs
  url: packages/findtime-io-packages.yml
- group: build
  href: https://artifacts.apis.io/findtime-io/packages/findtime-io-packages.yml
  title: ''
  type: Packages
  url: packages/findtime-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/findtime-io/security/findtime-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findtime-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findtime.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://findtime.io/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://findtime.io/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://findtime.io/developers/#quickstart
- group: operate
  title: ''
  type: Support
  url: https://findtime.io/help/
- group: commercial
  title: ''
  type: Pricing
  url: https://findtime.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://findtime.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://findtime.io/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://findtime.io/learn/news/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/hkchao/findtime-mcp-server
- group: build
  title: ''
  type: Integrations
  url: https://findtime.io/apps/
- group: company
  title: ''
  type: About
  url: https://findtime.io/about/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://findtime.io/privacy/
created: '2026-12-25'
description: 'findtime.io is a time-intelligence and meeting-planning service: a world clock, time zone converter and cross-timezone meeting planner on the web, with booking links that let guests request a time in their own zone. For developers it publishes the findtime.io Time Intelligence API (time-api.findtime.io) for ambiguity-safe location resolution, current time, DST schedules, conversion, overlap hours and meeting suggestions; an agent Booking API (api.findtime.io) for guests'' and hosts'' agents; and an MCP server available both as a hosted Streamable HTTP endpoint (mcp.findtime.io/mcp, OAuth 2.1 with PKCE or a bearer API key) and as the @findtime/mcp-server npm package for local stdio use.'
image: https://findtime.io/og/default-v4.png
json_schemas:
- name: GetApiBookingAgentHostPageResponse
  property_count: 10
  slug: findtime-io-get-api-booking-agent-host-page-response
- name: GetApiBookingAgentHostRequestsResponse
  property_count: 3
  slug: findtime-io-get-api-booking-agent-host-requests-response
- name: GetApiBookingAgentHostsHandleResponse
  property_count: 6
  slug: findtime-io-get-api-booking-agent-hosts-handle-response
- name: GetMeetingAwakeResponse
  property_count: 7
  slug: findtime-io-get-meeting-awake-response
- name: GetMeetingCheckResponse
  property_count: 9
  slug: findtime-io-get-meeting-check-response
- name: GetMeetingFindResponse
  property_count: 8
  slug: findtime-io-get-meeting-find-response
- name: GetMeetingRecurringResponse
  property_count: 8
  slug: findtime-io-get-meeting-recurring-response
- name: GetTimeAnswerResponse
  property_count: 10
  slug: findtime-io-get-time-answer-response
- name: GetTimeCurrentResponse
  property_count: 6
  slug: findtime-io-get-time-current-response
- name: PostApiBookingAgentRequestsRequest
  property_count: 6
  slug: findtime-io-post-api-booking-agent-requests-request
- name: PostApiBookingAgentRequestsRequestidRescheduleRequest
  property_count: 4
  slug: findtime-io-post-api-booking-agent-requests-requestid-reschedule-request
- name: PutApiBookingAgentHostPageRequest
  property_count: 5
  slug: findtime-io-put-api-booking-agent-host-page-request
jsonld:
- class_count: 23
  name: Findtime Io Context
  property_count: 34
  slug: findtime-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.findtime.io over streamable HTTP requiring OAuth; 31 tools listed.
  name: findtime.io MCP Server
  slug: findtime
modified: '2026-12-25'
name: findtime.io
nav: Providers
network: true
overview: 'findtime.io is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Time Intelligence API, Booking API, and 1 more. Tagged areas include Company, Timezone, Scheduling, Meeting Planning, and Calendar.


  The findtime.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  findtime.io''s developer surface includes changelog, authentication, documentation, getting-started guide, support, pricing, and 31 more developer resources.'
plans:
- name: findtime.io Plans Pricing
  plan_count: 2
  slug: findtime-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: findtime.io Rate Limits
  slug: findtime-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: findtime.io API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 1
  slug: findtime-io-rules
scopes:
- name: findtime.io Scopes
  scope_count: 4
  slug: findtime-io-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    base: 44.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.0
  coverage:
    artifact_dirs: 25
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 55.2
    discoverability: 81.7
    operational_transparency: 38.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: findtime.io Authentication
  slug: findtime-io-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: findtime.io Domain Security
  slug: findtime-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: find-meeting-time
  slug: findtime-io-find-meeting-time
  url: https://artifacts.apis.io/findtime-io/skills/findtime-io-find-meeting-time.md
- name: request-a-booking
  slug: findtime-io-request-a-booking
  url: https://artifacts.apis.io/findtime-io/skills/findtime-io-request-a-booking.md
slug: findtime-io
tags:
- Company
- Timezone
- Scheduling
- Meeting Planning
- Calendar
- MCP
- Booking
- Date & Time
website: https://findtime.io/
---
