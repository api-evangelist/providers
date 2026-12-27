---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 1
  name: Google Calendar Agentic Access
  operation_count: 38
  slug: google-calendar-agentic-access
  summary_line: 38 operations · 26 acting · 1 human-in-the-loop
api_count: 9
apis:
- baseURL: https://www.googleapis.com/calendar/v3
  baseurl_source: declared
  description: The Calendars API from Google Calendar — 6 operation(s) for calendars.
  name: Google Calendar Calendars API
  phrasing_intents:
  - id: calendar.calendars.transferOwnership
    intent: Transfer ownership of a secondary calendar
    question: How do I hand over a secondary calendar to another user in my Workspace?
  - id: calendar.calendars.get
    intent: Get a calendar's metadata
    question: What title, time zone and description does a calendar have?
  - id: calendar.calendars.delete
    intent: Delete a secondary calendar
    question: How do I delete a secondary calendar?
  - id: calendar.calendars.update
    intent: Replace a calendar's metadata
    question: How do I change a calendar's time zone or description?
  - id: calendar.calendars.patch
    intent: Change selected fields of a calendar
    question: Can I change just a calendar's title without resending the rest of its metadata?
  - id: calendar.calendars.insert
    intent: Create a secondary calendar
    question: How do I create a new secondary calendar?
  - id: calendar.calendars.clear
    intent: Clear all events from a primary calendar
    question: How do I wipe every event off my primary calendar?
  phrasing_ops: 7
  slug: google-calendar-calendars-api
- baseURL: https://www.googleapis.com/calendar/v3
  baseurl_source: declared
  description: The Colors API from Google Calendar — 1 operation(s) for colors.
  name: Google Calendar Colors API
  phrasing_intents:
  - id: calendar.colors.get
    intent: Get calendar and event color definitions
    question: What color palette does Google Calendar use for calendars and events?
  phrasing_ops: 1
  slug: google-calendar-colors-api
- description: Remote Model Context Protocol server for Google Calendar (Google Workspace Developer Preview) exposing nine tools such as list_events, create_event and suggest_time, authorized with OAuth.
  name: Google Calendar MCP Server
  slug: google-calendar-mcp-server
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Acl API from Google Calendar — 3 operation(s) for acl.
  name: Google Calendar Acl API
  phrasing_intents:
  - id: calendar.acl.watch
    intent: Watch a calendar's ACL for changes
    question: How do I get notified when someone's access to my calendar changes?
  - id: calendar.acl.patch
    intent: Change a calendar ACL rule
    question: Can I change just the role of an ACL rule without resending the rest?
  - id: calendar.acl.delete
    intent: Remove a calendar ACL rule
    question: How do I revoke someone's access to my calendar?
  - id: calendar.acl.get
    intent: Get one calendar ACL rule
    question: What role does a particular ACL rule give someone on my calendar?
  - id: calendar.acl.update
    intent: Replace a calendar ACL rule
    question: How do I change the role of an existing calendar ACL rule?
  - id: calendar.acl.insert
    intent: Add an ACL rule to a calendar
    question: How do I share my calendar with a colleague by email?
  - id: calendar.acl.list
    intent: List a calendar's ACL rules
    question: Who currently has access to my calendar and with what role?
  phrasing_ops: 7
  slug: google-calendar-acl-api
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Channels API from Google Calendar — 1 operation(s) for channels.
  name: Google Calendar Channels API
  phrasing_intents:
  - id: calendar.channels.stop
    intent: Stop a watch channel
    question: How do I stop watching a calendar resource through a channel?
  phrasing_ops: 1
  slug: google-calendar-channels-api
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Events API from Google Calendar — 7 operation(s) for events.
  name: Google Calendar Events API
  phrasing_intents:
  - id: calendar.events.patch
    intent: Partially update an event
    question: How do I change just the description of an event?
  - id: calendar.events.update
    intent: Replace an event's details
    question: How do I overwrite an event's title, start and end time?
  - id: calendar.events.delete
    intent: Delete an event
    question: How do I delete an event from a calendar?
  - id: calendar.events.get
    intent: Get an event by ID
    question: How do I fetch a single event from a calendar by its ID?
  - id: calendar.events.import
    intent: Import an event as a private copy
    question: How do I add an existing event as a private copy to my calendar?
  - id: calendar.events.move
    intent: Move an event to another calendar
    question: How do I change an event's organizer by moving it to another calendar?
  - id: calendar.events.list
    intent: List events on a calendar
    question: How do I list all the events on a calendar?
  - id: calendar.events.insert
    intent: Create an event on a calendar
    question: How do I add a new event to a calendar?
  phrasing_ops: 11
  slug: google-calendar-events-api
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Settings API from Google Calendar — 3 operation(s) for settings.
  name: Google Calendar Settings API
  phrasing_intents:
  - id: calendar.settings.get
    intent: Get a single calendar setting
    question: How do I read one of my calendar settings by its name?
  - id: calendar.settings.list
    intent: List all calendar settings
    question: What settings are configured on my calendar account?
  - id: calendar.settings.watch
    intent: Watch calendar settings for changes
    question: Can I get notified when a calendar setting changes?
  phrasing_ops: 3
  slug: google-calendar-settings-api
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Calendar Calendar List API from Google Calendar — 3 operation(s) for calendar calendar list.
  name: Google Calendar Calendar Calendar List API
  phrasing_intents:
  - id: calendar.calendarList.delete
    intent: Remove a calendar from my list
    question: How do I remove a calendar from my calendar list?
  - id: calendar.calendarList.update
    intent: Update a calendar in my list
    question: How do I change the color of a calendar in my list?
  - id: calendar.calendarList.get
    intent: Get a calendar from my list
    question: How do I look up one calendar by its ID in my list?
  - id: calendar.calendarList.patch
    intent: Partially update a calendar in my list
    question: Can I change just the description of a calendar in my list without resending the rest?
  - id: calendar.calendarList.insert
    intent: Add an existing calendar to my list
    question: How do I add a calendar I already have access to into my calendar list?
  - id: calendar.calendarList.list
    intent: List calendars on my list
    question: Which calendars are on my calendar list?
  - id: calendar.calendarList.watch
    intent: Watch my calendar list for changes
    question: How do I get notified when calendars are added or removed from my list?
  phrasing_ops: 7
  slug: google-calendar-calendar-list-api
- baseURL: https://www.googleapis.com
  baseurl_source: declared
  description: The Calendar Freebusy API from Google Calendar — 1 operation(s) for calendar freebusy.
  name: Google Calendar Calendar Freebusy API
  phrasing_intents:
  - id: calendar.freebusy.query
    intent: Check free and busy time across calendars
    question: Can I find when a group of people are free across their calendars?
  phrasing_ops: 1
  slug: google-calendar-freebusy-api
artifact_total: 35
collections:
- collection_type: postman
  name: Google Calendar Calendars API
  slug: postman-google-calendar-calendars-api
- collection_type: postman
  name: Google Calendar Calendars Colors API
  slug: postman-google-calendar-colors-api
- collection_type: postman
  name: Google Calendar Calendars freeBusy API
  slug: postman-google-calendar-freebusy-api
- collection_type: postman
  name: Google Calendar Calendars Users API
  slug: postman-google-calendar-users-api
- collection_type: open
  name: Google Calendar Calendars API
  slug: open-google-calendar-calendars-api
- collection_type: open
  name: Google Calendar Calendars Colors API
  slug: open-google-calendar-colors-api
- collection_type: open
  name: Google Calendar Calendars freeBusy API
  slug: open-google-calendar-freebusy-api
- collection_type: open
  name: Google Calendar Calendars Users API
  slug: open-google-calendar-users-api
- collection_type: open
  name: Google Calendar API
  slug: open-openapi
common:
- group: other
  href: https://artifacts.apis.io/google-calendar/capabilities/google-calendar-capability-edges.yml
  title: Google Calendar Business Capability Map
  type: CapabilityMap
  url: capabilities/google-calendar-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/google-calendar/rules/google-calendar-rules.yml
  title: ''
  type: Spectral
  url: rules/google-calendar-rules.yml
- group: design
  href: https://artifacts.apis.io/google-calendar/rules/google-calendar-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-calendar-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-calendar/json-ld/google-calendar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-calendar-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-calendar/vocabulary/google-calendar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-calendar-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-calendar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-calendar/data-model/google-calendar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-calendar-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-calendar/conventions/google-calendar-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-calendar-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-calendar/conventions/google-calendar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-calendar-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-calendar/lifecycle/google-calendar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-calendar-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-calendar/errors/google-calendar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-calendar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-calendar/conformance/google-calendar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-calendar-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-calendar/llms/google-calendar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-calendar-llms.txt
- group: build
  href: https://artifacts.apis.io/google-calendar/mcp/google-calendar-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-calendar-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-calendar/mcp/google-calendar-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-calendar-mcp.yml
- group: auth
  href: https://artifacts.apis.io/google-calendar/well-known/google-calendar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-calendar-security.txt
- group: agent
  href: https://artifacts.apis.io/google-calendar/well-known/google-calendar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-calendar-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-calendar/hosts/google-calendar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-calendar-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-calendar/integrations/google-calendar-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-calendar-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-calendar/packages/google-calendar-packages.yml
  title: ''
  type: SDKs
  url: packages/google-calendar-packages.yml
- group: build
  href: https://artifacts.apis.io/google-calendar/packages/google-calendar-packages.yml
  title: ''
  type: Packages
  url: packages/google-calendar-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-1708942444:1794444129086303
- group: auth
  href: https://artifacts.apis.io/google-calendar/authentication/google-calendar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-calendar-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-calendar/scopes/google-calendar-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-calendar-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/google-calendar/plans/google-calendar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-calendar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-calendar/rate-limits/google-calendar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-calendar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-calendar/finops/google-calendar-finops.yml
  title: ''
  type: FinOps
  url: finops/google-calendar-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-calendar/overview
- group: agent
  href: https://artifacts.apis.io/google-calendar/agentic-access/google-calendar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-calendar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-calendar/security/google-calendar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-calendar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-calendar/security/google-calendar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-calendar-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleworkspace
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/workspace/calendar
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/workspace/calendar/api/guides/overview
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/workspace/calendar/api/v3/reference
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/identity/protocols/oauth2
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.google.com/workspace/calendar/api/guides/quota
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.google.com/appsstatus/dashboard/
- group: operate
  title: ''
  type: Support
  url: https://developers.google.com/workspace/calendar/api/support
- group: company
  title: ''
  type: Blog
  url: https://workspaceupdates.googleblog.com/
- group: design
  href: https://artifacts.apis.io/google-calendar/json-ld/json-ld.jsonld
  title: ''
  type: JSONLD
  url: json-ld/json-ld.jsonld
- group: commercial
  href: https://artifacts.apis.io/google-calendar/terms/google-calendar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-calendar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-calendar/eligibility/google-calendar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-calendar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-calendar/ai-preferences/google-calendar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-calendar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-calendar/data-license/google-calendar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-calendar-data-license.yml
created: '2026-03-13'
description: The Google Calendar API provides RESTful access to Google Calendar data, enabling applications to create, view, and manage calendar events, access control lists, and user settings. It supports creating and managing multiple calendars, querying free/busy information, setting up push notifications for changes, and integrating calendar functionality into third-party applications.
finops:
- has_sources: true
  method: derived
  name: Google Calendar Finops
  primary_unit: ''
  service_category: ''
  slug: google-calendar-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-calendar.png
jsonld:
- class_count: 36
  name: Google Calendar Context
  property_count: 97
  slug: google-calendar-context
- class_count: 4
  name: Json Ld Context
  property_count: 4
  slug: json-ld
layout: provider
mcp_servers:
- description: Remote MCP server at calendarmcp.googleapis.com requiring OAuth; 9 tools listed.
  name: Google Calendar MCP server
  slug: google-calendar-mcp-server
modified: '2026-05-19'
name: Google Calendar
nav: Providers
network: true
overview: 'Google Calendar is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Calendars API, Colors API, Acl API, and 6 more. Tagged areas include Availability, Calendar, Event, Google, and Google Workspace.


  The Google Calendar catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Calendar''s developer surface includes sandbox, authentication, developer portal, getting-started guide, documentation, pricing, support, and 43 more developer resources.'
plans:
- name: Google Calendar Plans Pricing
  plan_count: 1
  slug: google-calendar-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Google Calendar Rate Limits
  slug: google-calendar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Calendar — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-calendar-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Google Calendar API Rules
  rule_count: 61
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 4
  slug: google-calendar-rules
scopes:
- name: Google Calendar Scopes
  scope_count: 18
  slug: google-calendar-scopes
  summary_line: 18 scopes · authorizationCode
score:
  band: exemplar
  composite: 67.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.94
  coverage:
    artifact_dirs: 45
    catalog_earned: 82.2
    catalog_earned_first_party: 20.0
    catalog_gap: 32.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 79.0
    developer_ergonomics: 65.7
    discoverability: 90.0
    operational_transparency: 57.1
  previous_composite: 67.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-calendar/google-calendar-2026-06-20T182032.png
security:
- kind: authentication
  name: Google Calendar Authentication
  slug: google-calendar-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Calendar Domain Security
  slug: google-calendar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Calendar Vulnerability Disclosure
  slug: google-calendar-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: list-and-read-events
  slug: google-calendar-list-and-read-events
  url: https://artifacts.apis.io/google-calendar/skills/google-calendar-list-and-read-events.md
- name: schedule-a-meeting
  slug: google-calendar-schedule-a-meeting
  url: https://artifacts.apis.io/google-calendar/skills/google-calendar-schedule-a-meeting.md
- name: share-a-calendar
  slug: google-calendar-share-a-calendar
  url: https://artifacts.apis.io/google-calendar/skills/google-calendar-share-a-calendar.md
- name: sync-calendar-changes
  slug: google-calendar-sync-calendar-changes
  url: https://artifacts.apis.io/google-calendar/skills/google-calendar-sync-calendar-changes.md
slug: google-calendar
tags:
- Availability
- Calendar
- Event
- Google
- Google Workspace
- Scheduling
website: https://www.google.com/
---
