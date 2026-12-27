---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Chatwork Agentic Access
  operation_count: 32
  slug: chatwork-agentic-access
  summary_line: 32 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.chatwork.com/v2
  baseurl_source: declared
  description: The Contacts API from Chatwork — 1 operation(s) for contacts.
  name: Chatwork Contacts API
  slug: chatwork-contacts-api
- baseURL: https://api.chatwork.com/v2
  baseurl_source: declared
  description: The Files API from Chatwork — 2 operation(s) for files.
  name: Chatwork Files API
  slug: chatwork-files-api
- baseURL: https://api.chatwork.com/v2
  baseurl_source: declared
  description: The Incoming Requests API from Chatwork — 2 operation(s) for incoming requests.
  name: Chatwork Incoming Requests API
  slug: chatwork-incoming-requests-api
- baseURL: https://api.chatwork.com/v2
  baseurl_source: declared
  description: The Link API from Chatwork — 1 operation(s) for link.
  name: Chatwork Link API
  slug: chatwork-link-api
- baseURL: https://api.chatwork.com/v2
  baseurl_source: declared
  description: The Me API from Chatwork — 3 operation(s) for me.
  name: Chatwork Me API
  slug: chatwork-me-api
- baseURL: https://api.chatwork.com/v2
  baseurl_source: declared
  description: The Members API from Chatwork — 1 operation(s) for members.
  name: Chatwork Members API
  slug: chatwork-members-api
- baseURL: https://api.chatwork.com/v2
  baseurl_source: declared
  description: The Messages API from Chatwork — 4 operation(s) for messages.
  name: Chatwork Messages API
  slug: chatwork-messages-api
- baseURL: https://api.chatwork.com/v2
  baseurl_source: declared
  description: The Rooms API from Chatwork — 2 operation(s) for rooms.
  name: Chatwork Rooms API
  slug: chatwork-rooms-api
- baseURL: https://api.chatwork.com/v2
  baseurl_source: declared
  description: The Tasks API from Chatwork — 3 operation(s) for tasks.
  name: Chatwork Tasks API
  slug: chatwork-tasks-api
artifact_total: 45
asyncapis:
- description: ''
  name: Chatwork Webhooks
  slug: chatwork-webhooks
collections:
- collection_type: open
  name: Chatwork API v2 Contacts API
  slug: open-chatwork-contacts-api
- collection_type: open
  name: Chatwork API v2 Contacts Files API
  slug: open-chatwork-files-api
- collection_type: open
  name: Chatwork API v2 Contacts Incoming Requests API
  slug: open-chatwork-incoming-requests-api
- collection_type: open
  name: Chatwork API v2 Contacts Link API
  slug: open-chatwork-link-api
- collection_type: open
  name: Chatwork API v2 Contacts Me API
  slug: open-chatwork-me-api
- collection_type: open
  name: Chatwork API v2 Contacts Members API
  slug: open-chatwork-members-api
- collection_type: open
  name: Chatwork API v2 Contacts Messages API
  slug: open-chatwork-messages-api
- collection_type: open
  name: Chatwork API v2 Contacts Rooms API
  slug: open-chatwork-rooms-api
- collection_type: open
  name: Chatwork API v2 Contacts Tasks API
  slug: open-chatwork-tasks-api
- collection_type: open
  name: Chatwork API v2
  slug: open-chatwork
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://go.chatwork.com/en/pricing/
- group: commercial
  href: https://artifacts.apis.io/chatwork/plans/chatwork-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chatwork-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chatwork/rules/chatwork-rules.yml
  title: ''
  type: Spectral
  url: rules/chatwork-rules.yml
- group: design
  href: https://artifacts.apis.io/chatwork/json-ld/chatwork-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chatwork-context.jsonld
- group: design
  href: https://artifacts.apis.io/chatwork/vocabulary/chatwork-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chatwork-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chatwork/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chatwork/asyncapi/chatwork-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/chatwork-webhooks.yml
- group: design
  href: https://artifacts.apis.io/chatwork/data-model/chatwork-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chatwork-data-model.yml
- group: operate
  href: https://artifacts.apis.io/chatwork/changelog/chatwork-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chatwork-changelog.yml
- group: design
  href: https://artifacts.apis.io/chatwork/conformance/chatwork-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chatwork-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chatwork/llms/chatwork-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chatwork-llms.txt
- group: agent
  href: https://artifacts.apis.io/chatwork/well-known/chatwork-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chatwork-well-known.yml
- group: other
  href: https://artifacts.apis.io/chatwork/hosts/chatwork-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chatwork-hosts.yml
- group: build
  href: https://artifacts.apis.io/chatwork/integrations/chatwork-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chatwork-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chatwork/vendors/chatwork-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chatwork-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://go.chatwork.com/en/terms.html
- group: auth
  title: ''
  type: Security
  url: https://go.chatwork.com/en/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://go.chatwork.com/en/privacy.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.chatwork.com/docs/getting-started
- group: agent
  href: https://artifacts.apis.io/chatwork/agentic-access/chatwork-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chatwork-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chatwork/security/chatwork-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chatwork-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chatwork/security/chatwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chatwork-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chatwork/authentication/chatwork-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chatwork-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://go.chatwork.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.chatwork.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.chatwork.com/reference
- group: auth
  title: ''
  type: Authentication
  url: https://developer.chatwork.com/docs/oauth
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chatwork
- group: other
  title: ''
  type: API Source
  url: https://github.com/chatwork/api
- group: operate
  title: ''
  type: Support
  url: https://help.chatwork.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chatwork.com
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/chatwork/chatwork-mcp-server
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.chatwork.com/llms.txt
coverage:
  checked: '2026-12-08'
  detail: All OpenAPI spec endpoints on api.chatwork.com return 403 Missing Authentication Token, indicating the API is gated behind authentication.
  evidence:
  - status: 403
    url: https://api.chatwork.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-05-11'
description: Chatwork is a Japanese business messaging and collaboration platform similar to Slack, providing group chat rooms, task management, file sharing, and video calls for teams and organizations. The Chatwork REST API v2 enables programmatic access to user info, contacts, chat rooms, messages, tasks, and files, authenticated via an API token sent in the X-ChatWorkToken HTTP header.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chatwork.png
json_schemas:
- name: Contact
  property_count: 5
  slug: chatwork-contact
- name: File
  property_count: 7
  slug: chatwork-file
- name: IncomingRequest
  property_count: 4
  slug: chatwork-incoming-request
- name: InviteLink
  property_count: 4
  slug: chatwork-invite-link
- name: Me
  property_count: 9
  slug: chatwork-me
- name: Member
  property_count: 5
  slug: chatwork-member
- name: Message
  property_count: 5
  slug: chatwork-message
- name: MyStatus
  property_count: 6
  slug: chatwork-my-status
- name: RoomCreate
  property_count: 9
  slug: chatwork-room-create
- name: Room
  property_count: 13
  slug: chatwork-room
- name: RoomUpdate
  property_count: 3
  slug: chatwork-room-update
- name: Task
  property_count: 8
  slug: chatwork-task
jsonld:
- class_count: 12
  name: Chatwork Context
  property_count: 51
  slug: chatwork-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Chatwork
nav: Providers
network: true
overview: 'Chatwork publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Contacts API, Files API, Incoming Requests API, and 6 more. Tagged areas include Messaging, Chat, Collaboration, Productivity, and Task.


  The Chatwork catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Chatwork''s developer surface includes pricing, changelog, getting-started guide, authentication, documentation, API reference, support, and 26 more developer resources.'
plans:
- name: Chatwork Plans Pricing
  plan_count: 3
  slug: chatwork-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Chatwork API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 2
  slug: chatwork-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.19
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 71.3
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chatwork/chatwork-2026-06-20T174238.png
security:
- kind: authentication
  name: Chatwork Authentication
  slug: chatwork-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Chatwork Domain Security
  slug: chatwork-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Chatwork Vulnerability Disclosure
  slug: chatwork-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 5
skills:
- name: chatwork-create-room
  slug: chatwork-create-room
  url: https://artifacts.apis.io/chatwork/skills/chatwork-create-room.md
- name: chatwork-manage-room-link
  slug: chatwork-manage-room-link
  url: https://artifacts.apis.io/chatwork/skills/chatwork-manage-room-link.md
- name: chatwork-post-and-list-messages
  slug: chatwork-post-and-list-messages
  url: https://artifacts.apis.io/chatwork/skills/chatwork-post-and-list-messages.md
- name: chatwork-task-workflow
  slug: chatwork-task-workflow
  url: https://artifacts.apis.io/chatwork/skills/chatwork-task-workflow.md
- name: chatwork-upload-and-list-files
  slug: chatwork-upload-and-list-files
  url: https://artifacts.apis.io/chatwork/skills/chatwork-upload-and-list-files.md
slug: chatwork
tags:
- Messaging
- Chat
- Collaboration
- Productivity
- Task
website: https://go.chatwork.com
---
