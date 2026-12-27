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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    openapi_examples: documented
    operation_distinctiveness: mostly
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
  score: 0.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Flowdock (Discontinued) Agentic Access
  operation_count: 54
  slug: flowdock-agentic-access
  summary_line: 54 operations · 27 acting
api_count: 2
apis:
- baseURL: https://stream.flowdock.com
  baseurl_source: declared
  description: 'Long-lived HTTP connection to stream.flowdock.com delivering real-time flow events. Two content types: newline-delimited JSON (`application/json`, `\r` delimited) or HTML5 Server-Sent Events (`text/ev'
  name: Flowdock Streaming API
  slug: streaming-api
- baseURL: https://api.flowdock.com
  baseurl_source: declared
  description: Partial SCIM 1.x user provisioning API for CA Flowdock Enterprise customers with Single Sign-On configured. Bearer-token authenticated. Now offline.
  name: Flowdock SCIM Provisioning API
  slug: scim-api
- baseURL: https://api.flowdock.com
  baseurl_source: declared
  description: OAuth 2.0 authorization-code grant for user delegation.
  name: Flowdock (Discontinued) Authentication API
  slug: flowdock-authentication-api
- baseURL: https://api.flowdock.com
  baseurl_source: declared
  description: Chat-style messages posted as an external user.
  name: Flowdock (Discontinued) Chat API
  slug: flowdock-chat-api
- baseURL: https://api.flowdock.com
  baseurl_source: declared
  description: File uploads and downloads attached to messages.
  name: Flowdock (Discontinued) Files API
  slug: flowdock-files-api
- baseURL: https://api.flowdock.com
  baseurl_source: declared
  description: Team workspaces combining chat and a shared team inbox.
  name: Flowdock (Discontinued) Flows API
  slug: flowdock-flows-api
- baseURL: https://api.flowdock.com
  baseurl_source: declared
  description: Open and accepted invitations to join a flow.
  name: Flowdock (Discontinued) Invitations API
  slug: flowdock-invitations-api
- baseURL: https://api.flowdock.com
  baseurl_source: declared
  description: Chat messages, comments, status, activity, discussion, and file events posted to a flow.
  name: Flowdock (Discontinued) Messages API
  slug: flowdock-messages-api
- baseURL: https://api.flowdock.com
  baseurl_source: declared
  description: Account-level container that owns flows and bills users.
  name: Flowdock (Discontinued) Organizations API
  slug: flowdock-organizations-api
- baseURL: https://api.flowdock.com
  baseurl_source: declared
  description: One-to-one direct message channels between two users.
  name: Flowdock (Discontinued) Private Conversations API
  slug: flowdock-private-conversations-api
- baseURL: https://api.flowdock.com
  baseurl_source: declared
  description: Messages within a private conversation.
  name: Flowdock (Discontinued) Private Messages API
  slug: flowdock-private-messages-api
- baseURL: https://api.flowdock.com
  baseurl_source: declared
  description: External integrations (GitHub, Jira, Zendesk, etc.) that post into a flow.
  name: Flowdock (Discontinued) Sources API
  slug: flowdock-sources-api
- baseURL: https://api.flowdock.com
  baseurl_source: declared
  description: Mail-like messages posted into a flow's team inbox.
  name: Flowdock (Discontinued) Team Inbox API
  slug: flowdock-team-inbox-api
- baseURL: https://api.flowdock.com
  baseurl_source: declared
  description: Threaded conversations rooted on a parent message.
  name: Flowdock (Discontinued) Threads API
  slug: flowdock-threads-api
- baseURL: https://api.flowdock.com
  baseurl_source: declared
  description: User accounts that may belong to multiple organizations and flows.
  name: Flowdock (Discontinued) Users API
  slug: flowdock-users-api
artifact_total: 59
asyncapis:
- description: 'Historical streaming surface for CA Flowdock. Long-lived HTTP connection that emitted real-time message events from one or more flows. Two content types were supported: a newline-delimited JSON stream'
  name: Flowdock Streaming API
  slug: flowdock-streaming-api-asyncapi
collections:
- collection_type: open
  name: Flowdock Push Authentication API
  slug: open-flowdock-authentication-api
- collection_type: open
  name: Flowdock Push Authentication Chat API
  slug: open-flowdock-chat-api
- collection_type: open
  name: Flowdock Push Authentication Files API
  slug: open-flowdock-files-api
- collection_type: open
  name: Flowdock Push Authentication Flows API
  slug: open-flowdock-flows-api
- collection_type: open
  name: Flowdock Push Authentication Invitations API
  slug: open-flowdock-invitations-api
- collection_type: open
  name: Flowdock Push Authentication Messages API
  slug: open-flowdock-messages-api
- collection_type: open
  name: Flowdock Push Authentication Organizations API
  slug: open-flowdock-organizations-api
- collection_type: open
  name: Flowdock Push Authentication Private Conversations API
  slug: open-flowdock-private-conversations-api
- collection_type: open
  name: Flowdock Push Authentication Private Messages API
  slug: open-flowdock-private-messages-api
- collection_type: open
  name: Flowdock Push API
  slug: open-flowdock-push-api
- collection_type: open
  name: Flowdock REST API
  slug: open-flowdock-rest-api
- collection_type: open
  name: Flowdock Push Authentication SCIM API
  slug: open-flowdock-scim-api
- collection_type: open
  name: Flowdock Push Authentication Sources API
  slug: open-flowdock-sources-api
- collection_type: open
  name: Flowdock Push Authentication Team Inbox API
  slug: open-flowdock-team-inbox-api
- collection_type: open
  name: Flowdock Push Authentication Threads API
  slug: open-flowdock-threads-api
- collection_type: open
  name: Flowdock Push Authentication Users API
  slug: open-flowdock-users-api
common:
- group: design
  href: https://artifacts.apis.io/flowdock/rules/flowdock-rules.yml
  title: ''
  type: Spectral
  url: rules/flowdock-rules.yml
- group: design
  href: https://artifacts.apis.io/flowdock/rules/flowdock-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/flowdock-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/flowdock/rules/flowdock-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/flowdock-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/flowdock/data-model/flowdock-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flowdock-data-model.yml
- group: auth
  href: https://artifacts.apis.io/flowdock/security/flowdock-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/flowdock-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/flowdock/errors/flowdock-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flowdock-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flowdock/conformance/flowdock-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flowdock-conformance.yml
- group: other
  href: https://artifacts.apis.io/flowdock/hosts/flowdock-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowdock-hosts.yml
- group: other
  href: https://artifacts.apis.io/flowdock/vendors/flowdock-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flowdock-vendors.yml
- group: build
  href: https://artifacts.apis.io/flowdock/packages/flowdock-packages.yml
  title: ''
  type: Packages
  url: packages/flowdock-packages.yml
- group: other
  href: https://artifacts.apis.io/flowdock/capabilities/flowdock-capability-edges.yml
  title: Flowdock (Discontinued) Business Capability Map
  type: CapabilityMap
  url: capabilities/flowdock-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flowdock/agentic-access/flowdock-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flowdock-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flowdock/security/flowdock-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flowdock-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flowdock/security/flowdock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowdock-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flowdock/authentication/flowdock-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flowdock-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flowdock/scopes/flowdock-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flowdock-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://web.archive.org/web/2022/https://www.flowdock.com/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/flowdock/api-docs
- group: company
  title: ''
  type: Blog
  url: https://web.archive.org/web/2022/https://blog.flowdock.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/flowdock
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/flowdock
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/flowdock
- group: other
  title: Broadcom (via CA Technologies acquisition)
  type: ParentCompany
  url: https://www.broadcom.com
- group: other
  title: Flowdock end-of-life 2023-08-15
  type: SunsetNotice
  url: https://www.broadcom.com
- group: design
  href: https://artifacts.apis.io/flowdock/vocabulary/flowdock-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flowdock-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flowdock/json-ld/flowdock-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flowdock-context.jsonld
- group: build
  title: Ruby gem (flowdock-api)
  type: SDKs
  url: https://github.com/flowdock/flowdock-api
- group: build
  title: Node.js client (node-flowdock)
  type: SDKs
  url: https://github.com/flowdock/node-flowdock
- group: build
  title: JavaScript text/tag parser (flowdock-text)
  type: SDKs
  url: https://github.com/flowdock/flowdock-text
- group: build
  title: Ruby text/tag parser (flowdock-text-rb)
  type: SDKs
  url: https://github.com/flowdock/flowdock-text-rb
- group: build
  title: markdown-it Flowdock
  type: SDKs
  url: https://github.com/flowdock/markdown-it-flowdock
- group: build
  title: Ruby OmniAuth strategy (omniauth-flowdock)
  type: SDKs
  url: https://github.com/flowdock/omniauth-flowdock
- group: build
  title: Hubot adapter for Flowdock
  type: SDKs
  url: https://github.com/flowdock/hubot-flowdock
- group: build
  title: Jenkins notifier
  type: Integrations
  url: https://github.com/flowdock/jenkins-flowdock-plugin
- group: build
  title: JIRA notifier
  type: Integrations
  url: https://github.com/flowdock/flowdock-jira-plugin
- group: build
  title: Git post-receive hook
  type: Integrations
  url: https://github.com/flowdock/flowdock-git-hook
- group: build
  title: Subversion hook
  type: Integrations
  url: https://github.com/flowdock/flowdock-svn-hook
- group: build
  title: Confluence integration
  type: Integrations
  url: https://github.com/flowdock/flowdock-confluence-plugin
- group: build
  title: Capistrano notifier
  type: Integrations
  url: https://github.com/flowdock/capistrano-flowdock
- group: build
  title: Dropbox integration
  type: Integrations
  url: https://github.com/flowdock/dropbox-flowdock
- group: build
  title: Redmine integration (unmaintained)
  type: Integrations
  url: https://github.com/flowdock/redmine_flowdock
- group: build
  title: Oulu — Flowdock IRC Gateway
  type: Integrations
  url: https://github.com/flowdock/oulu
- group: build
  title: Example integration scaffold
  type: Integrations
  url: https://github.com/flowdock/flowdock-example-integration
- group: build
  title: Erlang (eflowdock)
  type: SDKs
  url: https://github.com/0xAX/eflowdock
- group: build
  title: Go (wm/go-flowdock)
  type: SDKs
  url: https://github.com/wm/go-flowdock
- group: build
  title: Go (njern/flowdock)
  type: SDKs
  url: https://github.com/njern/flowdock
- group: build
  title: Haskell (flowdock)
  type: SDKs
  url: https://hackage.haskell.org/package/flowdock
- group: build
  title: Haskell (flowdock-api)
  type: SDKs
  url: https://hackage.haskell.org/package/flowdock-api
- group: build
  title: PHP (mremi/Flowdock)
  type: SDKs
  url: https://github.com/mremi/Flowdock
- group: build
  title: PHP (flim/PHPFlow)
  type: SDKs
  url: https://github.com/flim/PHPFlow
- group: build
  title: Python (PyFlowdock)
  type: SDKs
  url: https://github.com/Aeron/PyFlowdock
- group: build
  title: R (flowdockr)
  type: SDKs
  url: https://github.com/hrbrmstr/flowdockr
- group: build
  title: Perl (Net::Flowdock)
  type: SDKs
  url: https://github.com/gphat/net-flowdock
- group: build
  title: Perl (p5-Flowdock)
  type: SDKs
  url: https://github.com/samvtran/p5-Flowdock
coverage:
  checked: '2026-11-25'
  detail: Flowdock's hosted service and every public API (REST, Push, Streaming, SCIM) were shut down by Broadcom on 2023-08-15; www.flowdock.com and api.flowdock.com no longer answer, and only the archived flowdock/api-docs GitHub repo survives.
  evidence:
  - status: 0
    url: https://www.flowdock.com
  - status: 0
    url: https://api.flowdock.com/
  - status: 200
    url: https://github.com/flowdock/api-docs
  reason: defunct
  state: none
created: '2026-05-22'
description: CA Flowdock was a team chat and shared team-inbox product originally founded as Flowdock in Helsinki / Tampere, Finland (Nodeta Oy spin-off, ~2010), acquired by CA Technologies in 2013, and operated under Broadcom after Broadcom's 2018 acquisition of CA. The hosted service and all public APIs (REST, Push, Streaming, SCIM) were discontinued on August 15, 2023. Broadcom's sunset notice directed customers to Microsoft Teams or Slack as successor products. This profile is an archival record assembled from the public api-docs repository and archived snapshots of the developer portal.
examples:
- key_count: 3
  name: Flowdock (Discontinued) Chat Push Request
  slug: flowdock-chat-push-request
- key_count: 5
  name: Flowdock (Discontinued) Invitation Response
  slug: flowdock-invitation-response
- key_count: 11
  name: Flowdock (Discontinued) Message Event Stream
  slug: flowdock-message-event-stream
- key_count: 6
  name: Flowdock (Discontinued) Private Conversation Response
  slug: flowdock-private-conversation-response
- key_count: 1
  name: Flowdock (Discontinued) Scim User Response
  slug: flowdock-scim-user-response
- key_count: 3
  name: Flowdock (Discontinued) Send Message Request
  slug: flowdock-send-message-request
- key_count: 5
  name: Flowdock (Discontinued) Team Inbox Push Request
  slug: flowdock-team-inbox-push-request
image: https://raw.githubusercontent.com/api-evangelist/flowdock/main/icon.png
json_schemas:
- name: Flowdock Flow
  property_count: 11
  slug: flowdock-flow
- name: Flowdock Invitation
  property_count: 5
  slug: flowdock-invitation
- name: Flowdock Message
  property_count: 14
  slug: flowdock-message
- name: Flowdock Organization
  property_count: 9
  slug: flowdock-organization
- name: ScimUser
  property_count: 7
  slug: flowdock-scim-user
- name: Flowdock Source
  property_count: 8
  slug: flowdock-source
- name: Flowdock Thread
  property_count: 8
  slug: flowdock-thread
- name: Flowdock User
  property_count: 7
  slug: flowdock-user
json_structures:
- name: Flowdock (Discontinued) Flow Structure
  property_count: 0
  slug: flowdock-flow-structure
- name: Flowdock (Discontinued) Message Structure
  property_count: 0
  slug: flowdock-message-structure
- name: Flowdock (Discontinued) Organization Structure
  property_count: 0
  slug: flowdock-organization-structure
jsonld:
- class_count: 34
  name: Flowdock Context
  property_count: 0
  slug: flowdock-context
layout: provider
modified: '2026-08-21'
name: Flowdock (Discontinued)
nav: Providers
network: true
overview: 'Flowdock (Discontinued) publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Flowdock Streaming API, Flowdock SCIM Provisioning API, Authentication API, and 12 more. Tagged areas include Team Chat, Team Inbox, Collaboration, Real-Time Messaging, and Integration.


  The Flowdock (Discontinued) catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Flowdock (Discontinued)''s developer surface includes authentication, developer portal, documentation, engineering blog, GitHub presence, and 49 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Flowdock (Discontinued) — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: flowdock-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Flowdock (Discontinued) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: flowdock-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Flowdock (Discontinued) API Rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 1
    info: 0
    warn: 5
  slug: flowdock-rules
scopes:
- name: Flowdock (Discontinued) Scopes
  scope_count: 3
  slug: flowdock-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 28
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flowdock/flowdock-2026-06-20T181333.png
security:
- kind: authentication
  name: Flowdock (Discontinued) Authentication
  slug: flowdock-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Flowdock (Discontinued) Domain Security
  slug: flowdock-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Flowdock (Discontinued) Vulnerability Disclosure
  slug: flowdock-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: flowdock
tags:
- Team Chat
- Team Inbox
- Collaboration
- Real-Time Messaging
- Integration
- Discontinued
- Defunct
website: https://web.archive.org/web/2022/https://www.flowdock.com/
---
