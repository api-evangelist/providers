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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 3
  name: Cisco Webex Meetings Agentic Access
  operation_count: 171
  slug: cisco-webex-meetings-agentic-access
  summary_line: 171 operations · 71 acting · 3 human-in-the-loop
api_count: 3
apis:
- description: Manage invitee lists for scheduled Webex meetings. Endpoints support adding, updating, and removing meeting invitees and bulk-inviting attendees by email.
  name: Webex Meeting Invitees API
  slug: meeting-invitees-api
- description: List and update participants in active or completed Webex meetings. Supports admin-mute, lobby admit, and participant removal operations during in-progress meetings.
  name: Webex Meeting Participants API
  slug: meeting-participants-api
- description: Manage host meeting preferences including personal room URLs, audio defaults, scheduling templates, and site preferences.
  name: Webex Meeting Preferences API
  slug: meeting-preferences-api
- description: List and manage meeting recordings. Provides access to recording details, download links, and metadata, with separate endpoints for admin and compliance officer access.
  name: Webex Recordings API
  slug: recordings-api
- description: Retrieve and manage meeting transcripts including download endpoints for VTT and TXT transcript formats. Supports compliance officer access for governance workflows.
  name: Webex Meeting Transcripts API
  slug: meeting-transcripts-api
- description: Retrieve questions and answers from Webex meetings and webinars for engagement reporting and post-event follow-up workflows.
  name: Webex Meeting Q and A API
  slug: meeting-qa-api
- description: Retrieve polls and poll responses from Webex meetings and webinars for engagement analytics and post-event reporting.
  name: Webex Meeting Polls API
  slug: meeting-polls-api
- description: Retrieve chat transcripts from completed Webex meetings for compliance and post-meeting reporting.
  name: Webex Meeting Chats API
  slug: meeting-chats-api
- description: The Webex XML API is the legacy SOAP-style interface for deep integration with Webex Meetings. It supports site administration, user provisioning, and meeting management for scenarios that pre-date th
  name: Webex XML API
  slug: webex-xml-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Invitees API from Cisco Webex Meetings — 2 operation(s) for invitees.
  name: Cisco Webex Meetings Invitees API
  slug: cisco-webex-meetings-invitees-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Meetings API from Cisco Webex Meetings — 2 operation(s) for meetings.
  name: Cisco Webex Meetings API
  slug: cisco-webex-meetings-meetings-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Recordings API from Cisco Webex Meetings — 2 operation(s) for recordings.
  name: Cisco Webex Meetings Recordings API
  slug: cisco-webex-meetings-recordings-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Transcripts API from Cisco Webex Meetings — 1 operation(s) for transcripts.
  name: Cisco Webex Meetings Transcripts API
  slug: cisco-webex-meetings-transcripts-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Chats API from Cisco Webex Meetings — 1 operation(s) for chats.
  name: Cisco Webex Meetings Chats API
  slug: cisco-webex-meetings-chats-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Closed Captions API from Cisco Webex Meetings — 3 operation(s) for closed captions.
  name: Cisco Webex Meetings Closed Captions API
  slug: cisco-webex-meetings-closed-captions-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Meeting Polls API from Cisco Webex Meetings — 3 operation(s) for meeting polls.
  name: Cisco Webex Meetings Meeting Polls API
  slug: cisco-webex-meetings-meeting-polls-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Meeting Q and A API from Cisco Webex Meetings — 2 operation(s) for meeting q and a.
  name: Cisco Webex Meetings Meeting Q and A API
  slug: cisco-webex-meetings-meeting-q-and-a-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Meeting Qualities API from Cisco Webex Meetings — 1 operation(s) for meeting qualities.
  name: Cisco Webex Meetings Meeting Qualities API
  slug: cisco-webex-meetings-meeting-qualities-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Meetings Summary Report API from Cisco Webex Meetings — 2 operation(s) for meetings summary report.
  name: Cisco Webex Meetings Meetings Summary Report API
  slug: cisco-webex-meetings-meetings-summary-report-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Messages API from Cisco Webex Meetings — 1 operation(s) for messages.
  name: Cisco Webex Meetings Messages API
  slug: cisco-webex-meetings-messages-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Participants API from Cisco Webex Meetings — 6 operation(s) for participants.
  name: Cisco Webex Meetings Participants API
  slug: cisco-webex-meetings-participants-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The People API from Cisco Webex Meetings — 3 operation(s) for people.
  name: Cisco Webex Meetings People API
  slug: cisco-webex-meetings-people-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Preferences API from Cisco Webex Meetings — 9 operation(s) for preferences.
  name: Cisco Webex Meetings Preferences API
  slug: cisco-webex-meetings-preferences-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Recording Report API from Cisco Webex Meetings — 4 operation(s) for recording report.
  name: Cisco Webex Meetings Recording Report API
  slug: cisco-webex-meetings-recording-report-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Session Types API from Cisco Webex Meetings — 2 operation(s) for session types.
  name: Cisco Webex Meetings Session Types API
  slug: cisco-webex-meetings-session-types-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Site API from Cisco Webex Meetings — 1 operation(s) for site.
  name: Cisco Webex Meetings Site API
  slug: cisco-webex-meetings-site-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: APIs for Slido Secure Premium integration with Webex Meetings.
  name: Cisco Webex Meetings Slido Secure Premium API
  slug: cisco-webex-meetings-slidosecurepremium-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Summaries API from Cisco Webex Meetings — 3 operation(s) for summaries.
  name: Cisco Webex Meetings Summaries API
  slug: cisco-webex-meetings-summaries-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Tracking Codes API from Cisco Webex Meetings — 3 operation(s) for tracking codes.
  name: Cisco Webex Meetings Tracking Codes API
  slug: cisco-webex-meetings-tracking-codes-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Video Mesh API from Cisco Webex Meetings — 29 operation(s) for video mesh.
  name: Cisco Webex Meetings Video Mesh API
  slug: cisco-webex-meetings-video-mesh-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Webhooks API from Cisco Webex Meetings — 2 operation(s) for webhooks.
  name: Cisco Webex Meetings Webhooks API
  slug: cisco-webex-meetings-webhooks-api
artifact_total: 55
asyncapis:
- description: ''
  name: Cisco Webex Meetings Webhooks
  slug: cisco-webex-meetings-webhooks
collections:
- collection_type: open
  name: Cisco Webex Meetings Invitees API
  slug: open-cisco-webex-meetings-invitees-api
- collection_type: open
  name: Cisco Webex Invitees Meetings API
  slug: open-cisco-webex-meetings-meetings-api
- collection_type: open
  name: Cisco Webex Meetings Invitees Recordings API
  slug: open-cisco-webex-meetings-recordings-api
- collection_type: open
  name: Cisco Webex Meetings Invitees Transcripts API
  slug: open-cisco-webex-meetings-transcripts-api
- collection_type: open
  name: Cisco Webex Meetings API
  slug: open-cisco-webex-meetings
common:
- group: design
  href: https://artifacts.apis.io/cisco-webex-meetings/conventions/cisco-webex-meetings-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-webex-meetings-conventions.yml
- group: design
  href: https://artifacts.apis.io/cisco-webex-meetings/lifecycle/cisco-webex-meetings-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-webex-meetings-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cisco-webex-meetings/rate-limits/cisco-webex-meetings-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-webex-meetings-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cisco-webex-meetings/vocabulary/cisco-webex-meetings-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cisco-webex-meetings-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cisco-webex-meetings/asyncapi/cisco-webex-meetings-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cisco-webex-meetings-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cisco-webex-meetings/data-model/cisco-webex-meetings-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-webex-meetings-data-model.yml
- group: design
  href: https://artifacts.apis.io/cisco-webex-meetings/errors/cisco-webex-meetings-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-webex-meetings-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cisco-webex-meetings/conformance/cisco-webex-meetings-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-webex-meetings-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cisco-webex-meetings/well-known/cisco-webex-meetings-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-webex-meetings-www-security.txt
- group: agent
  href: https://artifacts.apis.io/cisco-webex-meetings/well-known/cisco-webex-meetings-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cisco-webex-meetings-well-known.yml
- group: other
  href: https://artifacts.apis.io/cisco-webex-meetings/hosts/cisco-webex-meetings-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cisco-webex-meetings-hosts.yml
- group: build
  href: https://artifacts.apis.io/cisco-webex-meetings/integrations/cisco-webex-meetings-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cisco-webex-meetings-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cisco-webex-meetings/vendors/cisco-webex-meetings-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cisco-webex-meetings-vendors.yml
- group: build
  href: https://artifacts.apis.io/cisco-webex-meetings/packages/cisco-webex-meetings-packages.yml
  title: ''
  type: SDKs
  url: packages/cisco-webex-meetings-packages.yml
- group: build
  href: https://artifacts.apis.io/cisco-webex-meetings/packages/cisco-webex-meetings-packages.yml
  title: ''
  type: Packages
  url: packages/cisco-webex-meetings-packages.yml
- group: company
  title: ''
  type: Website
  url: https://developer.webex.com/meeting/docs/meetings
- group: start
  title: ''
  type: SignUp
  url: https://developer.webex.com/signup
- group: docs
  title: ''
  type: Documentation
  url: https://developer.webex.com/mcp/docs/webex-mcp-server-overview
- group: other
  href: https://artifacts.apis.io/cisco-webex-meetings/capabilities/cisco-webex-meetings-capability-edges.yml
  title: Cisco Webex Meetings Business Capability Map
  type: CapabilityMap
  url: capabilities/cisco-webex-meetings-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cisco-webex-meetings/overview
- group: commercial
  href: https://artifacts.apis.io/cisco-webex-meetings/plans/cisco-webex-meetings-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-webex-meetings-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-webex-meetings/finops/cisco-webex-meetings-finops.yml
  title: ''
  type: FinOps
  url: finops/cisco-webex-meetings-finops.yml
- group: other
  title: Webex
  type: ParentCompany
  url: https://apis.io/providers/webex/
- group: agent
  href: https://artifacts.apis.io/cisco-webex-meetings/agentic-access/cisco-webex-meetings-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cisco-webex-meetings-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cisco-webex-meetings/security/cisco-webex-meetings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-webex-meetings-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cisco-webex-meetings/authentication/cisco-webex-meetings-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-webex-meetings-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/webex
- group: start
  title: ''
  type: Portal
  url: https://developer.webex.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.webex.com/docs/meetings
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.webex.com/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developer.webex.com/docs/integrations
- group: design
  title: ''
  type: Webhooks
  url: https://developer.webex.com/docs/webhooks
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.webex.com/docs/api/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.webex.com/
- group: operate
  title: ''
  type: Support
  url: https://developer.webex.com/support
- group: company
  title: ''
  type: Blog
  url: https://developer.webex.com/blog
- group: operate
  title: ''
  type: Community
  url: https://community.cisco.com/t5/webex-developers/bd-p/4416j-disc-dev-webex
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.webex.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: design
  href: https://artifacts.apis.io/cisco-webex-meetings/json-ld/cisco-webex-meetings-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cisco-webex-meetings-context.jsonld
- group: design
  href: https://artifacts.apis.io/cisco-webex-meetings/rules/cisco-webex-meetings-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-webex-meetings-rules.yml
created: '2024-01-01'
description: Cisco Webex Meetings is the meetings-focused subset of the Webex collaboration platform, providing scheduling, hosting, recording, transcription, and meeting administration capabilities through the Webex REST API. Authentication uses OAuth 2.0 access tokens, personal access tokens, or service apps and all endpoints respond with JSON. The legacy XML API remains available for deep integrations and enterprise scenarios that pre-date the REST surface.
finops:
- has_sources: false
  method: generated
  name: Cisco Webex Meetings Finops
  primary_unit: request
  service_category: API
  slug: cisco-webex-meetings-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cisco-webex-meetings.png
json_schemas:
- name: CreateMeetingObject
  property_count: 47
  slug: cisco-webex-meetings-create-meeting-object
- name: Invitee
  property_count: 6
  slug: cisco-webex-meetings-invitee
- name: MeetingCreate
  property_count: 15
  slug: cisco-webex-meetings-meeting-create
- name: MeetingObjectForAdminListMeeting
  property_count: 61
  slug: cisco-webex-meetings-meeting-object-for-admin-list-meeting
- name: MeetingObjectForListMeeting
  property_count: 71
  slug: cisco-webex-meetings-meeting-object-for-list-meeting
- name: Meeting
  property_count: 29
  slug: cisco-webex-meetings-meeting
- name: MeetingSeriesObject
  property_count: 59
  slug: cisco-webex-meetings-meeting-series-object
- name: PatchGroupMeetingObject
  property_count: 37
  slug: cisco-webex-meetings-patch-group-meeting-object
- name: UpdateMeetingObject
  property_count: 38
  slug: cisco-webex-meetings-update-meeting-object
jsonld:
- class_count: 18
  name: Cisco Webex Meetings Context
  property_count: 0
  slug: cisco-webex-meetings-context
layout: provider
modified: '2026-09-16'
name: Cisco Webex Meetings
nav: Providers
network: true
overview: 'Cisco Webex Meetings publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Invitees API, Recordings API, and 29 more. Tagged areas include Collaboration, Communications, Enterprise, Meetings, and Video Conferencing.


  The Cisco Webex Meetings catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cisco Webex Meetings'' developer surface includes signup flow, documentation, authentication, developer portal, getting-started guide, changelog, support, and 34 more developer resources.'
plans:
- name: Cisco Webex Meetings Plans Pricing
  plan_count: 3
  slug: cisco-webex-meetings-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Cisco Webex Meetings Rate Limits
  slug: cisco-webex-meetings-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Cisco Webex Meetings API Rules
  rule_count: 5
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 3
  slug: cisco-webex-meetings-rules
scopes:
- name: Cisco Webex Meetings Scopes
  scope_count: 0
  slug: cisco-webex-meetings-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.92
  coverage:
    artifact_dirs: 35
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 19.7
    contract_quality: 48.3
    developer_ergonomics: 57.0
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 15
      marker_coverage: 100.0
      total: 22
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cisco-webex-meetings/cisco-webex-meetings-2026-06-20T174406.png
security:
- kind: authentication
  name: Cisco Webex Meetings Authentication
  slug: cisco-webex-meetings-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Cisco Webex Meetings Domain Security
  slug: cisco-webex-meetings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cisco-webex-meetings
tags:
- Collaboration
- Communications
- Enterprise
- Meetings
- Video Conferencing
website: https://developer.webex.com/meeting/docs/meetings
---
