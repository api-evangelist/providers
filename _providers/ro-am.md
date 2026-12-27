---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 90
  human_in_the_loop: 3
  name: Roam Agentic Access
  operation_count: 159
  slug: ro-am-agentic-access
  summary_line: 159 operations · 90 acting · 3 human-in-the-loop
api_count: 6
apis:
- description: A remote Model Context Protocol server that exposes the Roam API as tools for AI assistants (Claude, ChatGPT, Codex, Grok and custom clients), covering chat, meetings and transcripts, calendar, On-Air
  name: Roam MCP Server
  slug: roam-mcp-server
- description: 'A public, unauthenticated agent API for Roam Lobby Link scheduling pages: AI agents read bookable slots for a lobby handle and slug and book a meeting on behalf of a person identified by email, with n'
  name: Roam Lobby Booking API for AI Agents
  slug: roam-lobby-booking-api
- baseURL: https://api.ro.am/v1
  baseurl_source: declared
  description: Token info and app management
  name: Roam App API
  slug: ro-am-app-api
- baseURL: https://api.ro.am/v1
  baseurl_source: declared
  description: The Attendance API from Roam, for attendance.
  name: Roam Attendance API
  slug: ro-am-attendance-api
- baseURL: https://api.ro.am/v1
  baseurl_source: declared
  description: Send and receive messages, manage reactions
  name: Roam Chat API
  slug: ro-am-chat-api
- baseURL: https://api.ro.am/v1
  baseurl_source: declared
  description: Create and manage folders, their members, and the meetings and Magicasts filed in them
  name: Roam Folders API
  slug: ro-am-folders-api
- baseURL: https://api.ro.am/v1
  baseurl_source: declared
  description: Grant and revoke Guest Badges for non-member emails
  name: Roam Guest Badges API
  slug: ro-am-guest-badges-api
- baseURL: https://api.ro.am/v1
  baseurl_source: declared
  description: The Guests API from Roam, for guests.
  name: Roam Guests API
  slug: ro-am-guests-api
- baseURL: https://api.ro.am/v1
  baseurl_source: declared
  description: List and look up magicasts
  name: Roam Magicasts API
  slug: ro-am-magicasts-api
- baseURL: https://api.ro.am/v1
  baseurl_source: declared
  description: List meetings, view transcripts, and search meeting content
  name: Roam Meetings API
  slug: ro-am-meetings-api
- baseURL: https://api.ro.am/scim/v2
  baseurl_source: declared
  description: SCIM discovery endpoints
  name: Roam Metadata API
  slug: ro-am-metadata-api
- baseURL: https://api.ro.am/v1
  baseurl_source: declared
  description: Post announcements, goals, and wins to the ticker that scrolls across the Roam
  name: Roam Ticker API
  slug: ro-am-ticker-api
- baseURL: https://api.ro.am/v1
  baseurl_source: declared
  description: Send recognition points and view your own points summary
  name: Roam W!N Points API
  slug: ro-am-w-n-points-api
- baseURL: https://api.ro.am/v1
  baseurl_source: declared
  description: The Webhook.deliveries API from Roam, for webhook.deliveries.
  name: Roam Webhook.deliveries API
  slug: ro-am-webhook-deliveries-api
- baseURL: https://api.ro.am/v1
  baseurl_source: declared
  description: The Webhook.list API from Roam, for webhook.list.
  name: Roam Webhook.list API
  slug: ro-am-webhook-list-api
- baseURL: https://api.ro.am/v1
  baseurl_source: declared
  description: The Webhook.subscribe API from Roam, for webhook.subscribe.
  name: Roam Webhook.subscribe API
  slug: ro-am-webhook-subscribe-api
- baseURL: https://api.ro.am/v1
  baseurl_source: declared
  description: The Webhook.unsubscribe API from Roam, for webhook.unsubscribe.
  name: Roam Webhook.unsubscribe API
  slug: ro-am-webhook-unsubscribe-api
- baseURL: https://api.ro.am/v1
  baseurl_source: declared
  description: The Events API from Roam, for events.
  name: Roam Events API
  slug: ro-am-events-api
- baseURL: https://api.ro.am/v1
  baseurl_source: declared
  description: Create and manage groups
  name: Roam Groups API
  slug: ro-am-groups-api
- baseURL: https://api.ro.am/v1
  baseurl_source: declared
  description: List and look up users; set external activity indicators
  name: Roam Users API
  slug: ro-am-users-api
artifact_total: 58
asyncapis:
- description: ''
  name: Ro Am Webhooks
  slug: ro-am-webhooks
common:
- group: build
  href: https://artifacts.apis.io/ro-am/integrations/ro-am-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ro-am-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/ro-am/agentic-access/ro-am-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ro-am-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ro-am/rate-limits/ro-am-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ro-am-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ro-am/plans/ro-am-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ro-am-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ro-am/rules/ro-am-rules.yml
  title: ''
  type: Spectral
  url: rules/ro-am-rules.yml
- group: design
  href: https://artifacts.apis.io/ro-am/json-ld/ro-am-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ro-am-context.jsonld
- group: design
  href: https://artifacts.apis.io/ro-am/vocabulary/ro-am-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ro-am-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ro-am/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ro-am/asyncapi/ro-am-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ro-am-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ro-am/data-model/ro-am-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ro-am-data-model.yml
- group: design
  href: https://artifacts.apis.io/ro-am/components/ro-am-components.yml
  title: ''
  type: Components
  url: components/ro-am-components.yml
- group: operate
  href: https://artifacts.apis.io/ro-am/changelog/ro-am-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ro-am-changelog.yml
- group: design
  href: https://artifacts.apis.io/ro-am/conventions/ro-am-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ro-am-conventions.yml
- group: design
  href: https://artifacts.apis.io/ro-am/conventions/ro-am-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ro-am-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ro-am/scopes/ro-am-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ro-am-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.ro.am/docs/guides/api-versioning
- group: design
  href: https://artifacts.apis.io/ro-am/lifecycle/ro-am-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ro-am-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ro-am/errors/ro-am-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ro-am-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ro-am/errors/ro-am-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ro-am-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ro-am/conformance/ro-am-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ro-am-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ro-am/llms/ro-am-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ro-am-llms.txt
- group: build
  href: https://artifacts.apis.io/ro-am/mcp/ro-am-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ro-am-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ro-am/well-known/ro-am-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ro-am-well-known.yml
- group: other
  href: https://artifacts.apis.io/ro-am/hosts/ro-am-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ro-am-hosts.yml
- group: other
  href: https://artifacts.apis.io/ro-am/vendors/ro-am-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ro-am-vendors.yml
- group: build
  href: https://artifacts.apis.io/ro-am/packages/ro-am-packages.yml
  title: ''
  type: SDKs
  url: packages/ro-am-packages.yml
- group: build
  href: https://artifacts.apis.io/ro-am/packages/ro-am-packages.yml
  title: ''
  type: Packages
  url: packages/ro-am-packages.yml
- group: auth
  href: https://artifacts.apis.io/ro-am/authentication/ro-am-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ro-am-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ro-am/security/ro-am-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ro-am-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ro.am/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ro.am/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ro.am/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://developer.ro.am/docs/api/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ro.am/docs/intro
- group: operate
  title: ''
  type: Support
  url: https://ro.am/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WonderInventions
- group: commercial
  title: ''
  type: Pricing
  url: https://ro.am/pricing
- group: start
  title: ''
  type: Login
  url: https://ro.am/l/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ro.am/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ro.am/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://ro.am/release-notes
- group: company
  title: ''
  type: Newsroom
  url: https://ro.am/news
- group: other
  title: ''
  type: Leadership
  url: https://ro.am/about/team
- group: operate
  title: ''
  type: StatusPage
  url: https://www.roamstatus.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/roam-hq-inc
- group: other
  title: ''
  type: Subprocessors
  url: https://ro.am/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ro.am/privacy
created: '2026-12-23'
description: Roam (Roam HQ) is an AI-powered virtual office platform for remote companies that bundles drop-in meetings, an office map, enterprise messaging (AInbox), the Theater all-hands space, Lobby meeting scheduling, Magicast screen recording, Magic Minutes AI meeting summaries, W!N recognition and On-Air events. Its developer platform at developer.ro.am exposes a versioned REST API at api.ro.am for chat, users, groups, meetings and transcripts, calendar, lobbies and folders, a webhooks API, an On-Air events API, a SCIM 2.0 provisioning API, official TypeScript, Go and Python SDKs, and a remote OAuth-protected MCP server at api.ro.am/mcp for AI assistants such as Claude, ChatGPT and Grok.
image: https://ro.am/website/hero-opengraph.png
json_schemas:
- name: Address
  property_count: 9
  slug: ro-am-address
- name: ChatItem
  property_count: 10
  slug: ro-am-chat-item
- name: ChatMessage
  property_count: 18
  slug: ro-am-chat-message
- name: Group
  property_count: 9
  slug: ro-am-group
- name: ListResponse
  property_count: 5
  slug: ro-am-list-response
- name: LobbyBooking
  property_count: 11
  slug: ro-am-lobby-booking
- name: MagicastInfo
  property_count: 11
  slug: ro-am-magicast-info
- name: Meeting
  property_count: 8
  slug: ro-am-meeting
- name: OnAirAttendee
  property_count: 9
  slug: ro-am-on-air-attendee
- name: OnAirEventCreateRequest
  property_count: 10
  slug: ro-am-on-air-event-create-request
- name: OnAirEvent
  property_count: 13
  slug: ro-am-on-air-event
- name: OnAirEventUpdateRequest
  property_count: 11
  slug: ro-am-on-air-event-update-request
- name: OnAirGuestAddRequest
  property_count: 2
  slug: ro-am-on-air-guest-add-request
- name: OnAirGuest
  property_count: 8
  slug: ro-am-on-air-guest
- name: PatchOp
  property_count: 2
  slug: ro-am-patch-op
- name: Schema
  property_count: 3
  slug: ro-am-schema
- name: Sender
  property_count: 3
  slug: ro-am-sender
- name: ServiceProviderConfig
  property_count: 2
  slug: ro-am-service-provider-config
- name: Transcript
  property_count: 11
  slug: ro-am-transcript
- name: User
  property_count: 15
  slug: ro-am-user
- name: Webhook
  property_count: 10
  slug: ro-am-webhook
- name: WebhookSubscriptionFilter
  property_count: 6
  slug: ro-am-webhook-subscription-filter
- name: WebhookSubscriptionRequest
  property_count: 5
  slug: ro-am-webhook-subscription-request
- name: WebhookUnsubscribeRequest
  property_count: 1
  slug: ro-am-webhook-unsubscribe-request
jsonld:
- class_count: 79
  name: Ro Am Context
  property_count: 181
  slug: ro-am-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.ro.am over streamable HTTP requiring OAuth; 102 tools listed.
  name: Roam MCP server
  slug: roam
modified: '2026-12-23'
name: Roam
nav: Providers
network: true
overview: 'Roam publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including App API, Attendance API, Chat API, and 17 more. Tagged areas include Company, Virtual Office, Remote Work, Video Conferencing, and Messaging.


  The Roam catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Roam''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 40 more developer resources.'
plans:
- name: Roam Plans Pricing
  plan_count: 1
  slug: ro-am-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 3
  name: Roam Rate Limits
  slug: ro-am-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Roam API Rules
  rule_count: 64
  severity_counts:
    error: 44
    hint: 0
    info: 7
    warn: 13
  slug: ro-am-rules
scopes:
- name: Roam Scopes
  scope_count: 47
  slug: ro-am-scopes
  summary_line: 47 scopes
score:
  band: exemplar
  composite: 71.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.14
      facet: regulatory
      mean: 15.1
      score: 36.0
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 65.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.68
  coverage:
    artifact_dirs: 29
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 76.4
    developer_ergonomics: 62.2
    discoverability: 90.0
    operational_transparency: 76.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Roam Authentication
  slug: ro-am-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Roam Domain Security
  slug: ro-am-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: post-a-notification-to-a-channel
  slug: ro-am-post-a-notification-to-a-channel
  url: https://artifacts.apis.io/ro-am/skills/ro-am-post-a-notification-to-a-channel.md
- name: run-an-on-air-event
  slug: ro-am-run-an-on-air-event
  url: https://artifacts.apis.io/ro-am/skills/ro-am-run-an-on-air-event.md
- name: subscribe-to-roam-events
  slug: ro-am-subscribe-to-roam-events
  url: https://artifacts.apis.io/ro-am/skills/ro-am-subscribe-to-roam-events.md
- name: summarize-a-meeting
  slug: ro-am-summarize-a-meeting
  url: https://artifacts.apis.io/ro-am/skills/ro-am-summarize-a-meeting.md
slug: ro-am
tags:
- Company
- Virtual Office
- Remote Work
- Video Conferencing
- Messaging
- Meetings
- Collaboration
- Artificial Intelligence
- MCP
- SCIM
- Webhook
website: https://ro.am/
---
