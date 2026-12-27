---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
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
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 78
  human_in_the_loop: 1
  name: Cisco Collaboration Hybrid Solutions Agentic Access
  operation_count: 174
  slug: cisco-collaboration-hybrid-solutions-agentic-access
  summary_line: 174 operations · 78 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Schedule, list, update, and cancel Webex meetings; manage participants, recordings, transcripts, and meeting templates.
  name: Webex Meetings API
  slug: webex-meetings
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: Manage Webex Hybrid Calendar, Hybrid Call Service, Hybrid Message, Video Mesh nodes, and other connectors that bridge on-premises collaboration infrastructure to the Webex cloud.
  name: Webex Hybrid Services API
  slug: webex-hybrid-services
- description: Cloud calling capabilities including call control, dial plans, voicemail, voice portals, queues, hunt groups, and number provisioning.
  name: Webex Calling API
  slug: webex-calling
- description: Administer Webex organizations, users, licenses, audit events, and service settings programmatically.
  name: Control Hub API
  slug: control-hub
- description: Manage and control Webex Room and Desk Devices including remote configuration, status queries, and the device-side xAPI.
  name: Webex Devices API
  slug: webex-devices
- description: Create and manage Webex Webinars and large-format virtual events, including registration, panelists, and analytics.
  name: Webex Events API
  slug: webex-events
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Devices API from Cisco Collaboration Hybrid Solutions — 1 operation(s) for devices.
  name: Cisco Collaboration Hybrid Solutions Devices API
  slug: cisco-collaboration-hybrid-solutions-devices-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Memberships API from Cisco Collaboration Hybrid Solutions — 2 operation(s) for memberships.
  name: Cisco Collaboration Hybrid Solutions Memberships API
  slug: cisco-collaboration-hybrid-solutions-memberships-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Messages API from Cisco Collaboration Hybrid Solutions — 2 operation(s) for messages.
  name: Cisco Collaboration Hybrid Solutions Messages API
  slug: cisco-collaboration-hybrid-solutions-messages-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Rooms API from Cisco Collaboration Hybrid Solutions — 2 operation(s) for rooms.
  name: Cisco Collaboration Hybrid Solutions Rooms API
  slug: cisco-collaboration-hybrid-solutions-rooms-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Teams API from Cisco Collaboration Hybrid Solutions — 2 operation(s) for teams.
  name: Cisco Collaboration Hybrid Solutions Teams API
  slug: cisco-collaboration-hybrid-solutions-teams-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Webhooks API from Cisco Collaboration Hybrid Solutions — 2 operation(s) for webhooks.
  name: Cisco Collaboration Hybrid Solutions Webhooks API
  slug: cisco-collaboration-hybrid-solutions-webhooks-api
artifact_total: 40
asyncapis:
- description: ''
  name: Cisco Collaboration Hybrid Solutions Webhooks
  slug: cisco-collaboration-hybrid-solutions-webhooks
collections:
- collection_type: open
  name: Cisco Webex Platform API (Collaboration Hybrid Solutions) Devices API
  slug: open-cisco-collaboration-hybrid-solutions-devices-api
- collection_type: open
  name: Cisco Webex Platform API (Collaboration Hybrid Solutions) Devices Memberships API
  slug: open-cisco-collaboration-hybrid-solutions-memberships-api
- collection_type: open
  name: Cisco Webex Platform API (Collaboration Hybrid Solutions) Devices Messages API
  slug: open-cisco-collaboration-hybrid-solutions-messages-api
- collection_type: open
  name: Cisco Webex Platform API (Collaboration Hybrid Solutions) Devices Rooms API
  slug: open-cisco-collaboration-hybrid-solutions-rooms-api
- collection_type: open
  name: Cisco Webex Platform API (Collaboration Hybrid Solutions) Devices Teams API
  slug: open-cisco-collaboration-hybrid-solutions-teams-api
- collection_type: open
  name: Cisco Webex Platform API (Collaboration Hybrid Solutions) Devices Webhooks API
  slug: open-cisco-collaboration-hybrid-solutions-webhooks-api
- collection_type: open
  name: Cisco Webex Platform API (Collaboration Hybrid Solutions)
  slug: open-cisco-collaboration-hybrid-solutions
common:
- group: design
  href: https://artifacts.apis.io/cisco-collaboration-hybrid-solutions/rules/cisco-collaboration-hybrid-solutions-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-collaboration-hybrid-solutions-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco-collaboration-hybrid-solutions/json-ld/cisco-collaboration-hybrid-solutions-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cisco-collaboration-hybrid-solutions-context.jsonld
- group: design
  href: https://artifacts.apis.io/cisco-collaboration-hybrid-solutions/json-ld/cisco-collaboration-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cisco-collaboration-context.jsonld
- group: design
  href: https://artifacts.apis.io/cisco-collaboration-hybrid-solutions/vocabulary/cisco-collaboration-hybrid-solutions-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cisco-collaboration-hybrid-solutions-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cisco-collaboration-hybrid-solutions/asyncapi/cisco-collaboration-hybrid-solutions-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cisco-collaboration-hybrid-solutions-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cisco-collaboration-hybrid-solutions/data-model/cisco-collaboration-hybrid-solutions-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-collaboration-hybrid-solutions-data-model.yml
- group: design
  href: https://artifacts.apis.io/cisco-collaboration-hybrid-solutions/errors/cisco-collaboration-hybrid-solutions-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-collaboration-hybrid-solutions-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cisco-collaboration-hybrid-solutions/conformance/cisco-collaboration-hybrid-solutions-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-collaboration-hybrid-solutions-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cisco-collaboration-hybrid-solutions/llms/cisco-collaboration-hybrid-solutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cisco-collaboration-hybrid-solutions-llms.txt
- group: other
  href: https://artifacts.apis.io/cisco-collaboration-hybrid-solutions/hosts/cisco-collaboration-hybrid-solutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cisco-collaboration-hybrid-solutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/cisco-collaboration-hybrid-solutions/vendors/cisco-collaboration-hybrid-solutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cisco-collaboration-hybrid-solutions-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cisco-collaboration-hybrid-solutions/scopes/cisco-collaboration-hybrid-solutions-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cisco-collaboration-hybrid-solutions-scopes.yml
- group: operate
  href: https://artifacts.apis.io/cisco-collaboration-hybrid-solutions/rate-limits/cisco-collaboration-hybrid-solutions-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-collaboration-hybrid-solutions-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-collaboration-hybrid-solutions/finops/cisco-collaboration-hybrid-solutions-finops.yml
  title: ''
  type: FinOps
  url: finops/cisco-collaboration-hybrid-solutions-finops.yml
- group: other
  title: Webex
  type: ParentCompany
  url: https://apis.io/providers/webex/
- group: agent
  href: https://artifacts.apis.io/cisco-collaboration-hybrid-solutions/agentic-access/cisco-collaboration-hybrid-solutions-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cisco-collaboration-hybrid-solutions-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cisco-collaboration-hybrid-solutions/security/cisco-collaboration-hybrid-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-collaboration-hybrid-solutions-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cisco-collaboration-hybrid-solutions/authentication/cisco-collaboration-hybrid-solutions-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-collaboration-hybrid-solutions-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.webex.com/feed/
- group: company
  title: ''
  type: Website
  url: https://developer.webex.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.webex.com/docs/api/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/webex
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.webex.com/terms-of-service
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/webexdev/webex-public-workspace/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.webex.com/mcp/docs/webex-agentic-mcp-servers
created: '2024-01-15'
description: APIs for Cisco's hybrid collaboration solutions that combine Webex cloud services with on-premises Unified Communications Manager (CUCM), Expressway, and supporting infrastructure. Hybrid Services let an organization keep calling, calendaring, and identity on-premises while using Webex for meetings, messaging, devices, and management.
finops:
- has_sources: false
  method: generated
  name: Cisco Collaboration Hybrid Solutions Finops
  primary_unit: request
  service_category: API
  slug: cisco-collaboration-hybrid-solutions-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cisco-collaboration-hybrid-solutions.png
json_schemas:
- name: Event
  property_count: 8
  slug: cisco-collaboration-hybrid-solutions-event
- name: GetUserResponse
  property_count: 22
  slug: cisco-collaboration-hybrid-solutions-get-user-response
- name: MessageCreate
  property_count: 8
  slug: cisco-collaboration-hybrid-solutions-message-create
- name: Message
  property_count: 14
  slug: cisco-collaboration-hybrid-solutions-message
- name: Person
  property_count: 29
  slug: cisco-collaboration-hybrid-solutions-person
- name: PostUser
  property_count: 20
  slug: cisco-collaboration-hybrid-solutions-post-user
- name: PutUser
  property_count: 19
  slug: cisco-collaboration-hybrid-solutions-put-user
- name: RecordingObjectWithDirectDownloadLinks
  property_count: 19
  slug: cisco-collaboration-hybrid-solutions-recording-object-with-direct-download-links
- name: RoomCreate
  property_count: 6
  slug: cisco-collaboration-hybrid-solutions-room-create
- name: Room
  property_count: 15
  slug: cisco-collaboration-hybrid-solutions-room
jsonld:
- class_count: 0
  name: Cisco Collaboration Context
  property_count: 7
  slug: cisco-collaboration-context
- class_count: 120
  name: Cisco Collaboration Hybrid Solutions Context
  property_count: 264
  slug: cisco-collaboration-hybrid-solutions-context
layout: provider
modified: '2026-08-19'
name: Cisco Collaboration Hybrid Solutions
nav: Providers
network: true
overview: 'Cisco Collaboration Hybrid Solutions publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Webex Hybrid Services API, Devices API, Memberships API, and 9 more. Tagged areas include Calling, Collaboration, Hybrid Cloud, Meetings, and Messaging.


  The Cisco Collaboration Hybrid Solutions catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 1 Spectral governance ruleset.


  Cisco Collaboration Hybrid Solutions'' developer surface includes authentication, engineering blog, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: Cisco Collaboration Hybrid Solutions Plans Pricing
  plan_count: 0
  slug: cisco-collaboration-hybrid-solutions-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: Cisco Collaboration Hybrid Solutions Rate Limits
  slug: cisco-collaboration-hybrid-solutions-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Cisco Collaboration Hybrid Solutions API Rules
  rule_count: 67
  severity_counts:
    error: 43
    hint: 0
    info: 11
    warn: 13
  slug: cisco-collaboration-hybrid-solutions-rules
scopes:
- name: Cisco Collaboration Hybrid Solutions Scopes
  scope_count: 1
  slug: cisco-collaboration-hybrid-solutions-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 42.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.81
  coverage:
    artifact_dirs: 30
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 71.8
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/cisco-collaboration-hybrid-solutions/cisco-collaboration-hybrid-solutions-2026-06-20T174354.png
security:
- kind: authentication
  name: Cisco Collaboration Hybrid Solutions Authentication
  slug: cisco-collaboration-hybrid-solutions-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Cisco Collaboration Hybrid Solutions Domain Security
  slug: cisco-collaboration-hybrid-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cisco-collaboration-hybrid-solutions
tags:
- Calling
- Collaboration
- Hybrid Cloud
- Meetings
- Messaging
- Unified Communications
- Webex
website: https://developer.webex.com/
---
