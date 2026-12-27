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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://ws.hibira.io/apps/APP_ID/chat
  baseurl_source: declared
  description: In-app chat with stored history - conversations, members, messages, read receipts, calls, moderation and user tokens - called with signed requests under https://ws.hibira.io/apps/APP_ID/chat. Contract
  name: Hibira Chat API
  slug: hibira-io-api
- description: Pusher Channels protocol v7 compatible HTTP API. Your server publishes events and queries channels with HMAC-SHA256 signed requests to the same host as the WebSocket, under /apps/APP_ID/ (events, batc
  name: Hibira Realtime HTTP API (Pusher-compatible)
  slug: hibira-io-realtime-http-api
- description: Create approval requests, read answers, name approvers, reply to questions, receive signed webhooks and callbacks, and manage workspace settings. The docs name three bases by credential type - workspa
  name: Hibira Approvals API
  slug: hibira-io-approvals-api
- description: 'Read, answer, assign and close Live Chat conversations from your own systems with a workspace API key or a hibira.io API token (header Hibira-Workspace), plus signed webhooks for new chats, messages, '
  name: Hibira Live Chat REST API
  slug: hibira-io-live-chat-api
artifact_total: 22
asyncapis:
- description: ''
  name: Hibira Io Webhooks
  slug: hibira-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/hibira-io/rate-limits/hibira-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hibira-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hibira-io/plans/hibira-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hibira-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hibira-io/rules/hibira-io-rules.yml
  title: ''
  type: Spectral
  url: rules/hibira-io-rules.yml
- group: design
  href: https://artifacts.apis.io/hibira-io/json-ld/hibira-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hibira-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/hibira-io/vocabulary/hibira-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hibira-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hibira-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hibira-io/asyncapi/hibira-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hibira-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hibira-io/data-model/hibira-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hibira-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/hibira-io/components/hibira-io-components.yml
  title: ''
  type: Components
  url: components/hibira-io-components.yml
- group: build
  href: https://artifacts.apis.io/hibira-io/cli/hibira-io-cli.yml
  title: ''
  type: CLI
  url: cli/hibira-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/hibira-io/changelog/hibira-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hibira-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/hibira-io/conventions/hibira-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hibira-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/hibira-io/conventions/hibira-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hibira-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hibira-io/authentication/hibira-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hibira-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/hibira-io/lifecycle/hibira-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hibira-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hibira-io/errors/hibira-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/hibira-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/hibira-io/conformance/hibira-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hibira-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/hibira-io/overlays/hibira-io-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hibira-io-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hibira-io/llms/hibira-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hibira-io-llms.txt
- group: other
  href: https://artifacts.apis.io/hibira-io/a2a/hibira-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hibira-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/hibira-io/mcp/hibira-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/hibira-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/hibira-io/well-known/hibira-io-ws-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hibira-io-ws-security.txt
- group: auth
  href: https://artifacts.apis.io/hibira-io/well-known/hibira-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hibira-io-security.txt
- group: auth
  href: https://artifacts.apis.io/hibira-io/well-known/hibira-io-illusion-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hibira-io-illusion-security.txt
- group: auth
  href: https://artifacts.apis.io/hibira-io/well-known/hibira-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hibira-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/hibira-io/well-known/hibira-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hibira-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hibira-io/hosts/hibira-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hibira-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/hibira-io/integrations/hibira-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hibira-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hibira-io/vendors/hibira-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hibira-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/hibira-io/packages/hibira-io-packages.yml
  title: ''
  type: SDKs
  url: packages/hibira-io-packages.yml
- group: build
  href: https://artifacts.apis.io/hibira-io/packages/hibira-io-packages.yml
  title: ''
  type: Packages
  url: packages/hibira-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://hibira.io/
- group: docs
  title: ''
  type: Documentation
  url: https://hibira.io/guides
- group: docs
  title: ''
  type: APIReference
  url: https://hibira.io/chat-api/reference
- group: company
  title: ''
  type: Blog
  url: https://hibira.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://hibira.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hibira-io
- group: commercial
  title: ''
  type: Pricing
  url: https://hibira.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://hibira.io/portal/signup
- group: start
  title: ''
  type: Login
  url: https://hibira.io/portal/login
- group: operate
  title: ''
  type: Support
  url: https://hibira.io/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hibira.io/?lang=en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hibira.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hibira.io/legal/privacy
- group: auth
  title: ''
  type: Security
  url: https://hibira.io/legal/security
- group: company
  title: ''
  type: About
  url: https://hibira.io/about
- group: operate
  title: ''
  type: ContactSales
  url: https://hibira.io/contact-sales
- group: agent
  title: ''
  type: MCPServer
  url: https://hibira.io/mcp-server
- group: agent
  title: ''
  type: LlmsTxt
  url: https://hibira.io/llms.txt
- group: other
  title: ''
  type: X
  url: https://x.com/hibiraio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hibira
- group: auth
  href: https://artifacts.apis.io/hibira-io/security/hibira-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hibira-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hibira-io/security/hibira-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hibira-io-domain-security.yml
created: '2026-12-24'
description: 'Hibira (Hibira Realtime) is a Pusher-compatible realtime platform for WebSocket messaging, private, presence and encrypted channels, and Beams-compatible push notifications: teams keep their existing Pusher SDKs and point them at ws.hibira.io. Hibira also offers a Chat API, Waiting Rooms, Live Chat, Approvals and the Secretary web-app assistant, plus an OAuth-authenticated MCP server at hibira.io/mcp for AI coding agents. Gaya (gaya.hibira.io), the AI group-chat app under which this record was harvested from the MCP registry, is a consumer product built on Hibira.'
image: https://hibira.io/portal/brand/icon-512.png
json_schemas:
- name: GetUsageResponse
  property_count: 6
  slug: hibira-io-get-usage-response
- name: PostConversationsIdCallsCallidJoinResponse
  property_count: 4
  slug: hibira-io-post-conversations-id-calls-callid-join-response
- name: PostConversationsIdCallsCallidTracksCloseRequest
  property_count: 4
  slug: hibira-io-post-conversations-id-calls-callid-tracks-close-request
- name: PostConversationsIdCallsCallidTracksRequest
  property_count: 3
  slug: hibira-io-post-conversations-id-calls-callid-tracks-request
- name: PostConversationsIdCallsRequest
  property_count: 4
  slug: hibira-io-post-conversations-id-calls-request
- name: PostConversationsIdMessagesRequest
  property_count: 14
  slug: hibira-io-post-conversations-id-messages-request
jsonld:
- class_count: 74
  name: Hibira Io Context
  property_count: 73
  slug: hibira-io-context
layout: provider
mcp_servers:
- description: ''
  name: Hibira MCP Server
  slug: mcp-server
modified: '2026-12-24'
name: Hibira
nav: Providers
network: true
overview: 'Hibira is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Chat API, and 3 more. Tagged areas include Company, Real-Time, WebSocket, Pusher Compatible, and Push Notifications.


  The Hibira catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Hibira''s developer surface includes CLI, changelog, authentication, documentation, API reference, engineering blog, pricing, and 46 more developer resources.'
plans:
- name: Hibira Plans Pricing
  plan_count: 8
  slug: hibira-io-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Hibira Rate Limits
  slug: hibira-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Hibira API Rules
  rule_count: 47
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 4
  slug: hibira-io-rules
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    base: 55.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.49
  coverage:
    artifact_dirs: 30
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 36.8
    developer_ergonomics: 52.9
    discoverability: 90.0
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hibira Authentication
  slug: hibira-io-authentication
  summary_line: 7 schemes
- kind: domain-security
  name: Hibira Domain Security
  slug: hibira-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hibira Vulnerability Disclosure
  slug: hibira-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: chat-browser-access
  slug: hibira-io-chat-browser-access
  url: https://artifacts.apis.io/hibira-io/skills/hibira-io-chat-browser-access.md
- name: chat-conversation-messaging
  slug: hibira-io-chat-conversation-messaging
  url: https://artifacts.apis.io/hibira-io/skills/hibira-io-chat-conversation-messaging.md
- name: chat-moderation
  slug: hibira-io-chat-moderation
  url: https://artifacts.apis.io/hibira-io/skills/hibira-io-chat-moderation.md
slug: hibira-io
tags:
- Company
- Real-Time
- WebSocket
- Pusher Compatible
- Push Notifications
- Chat
- MCP
- Messaging
website: https://hibira.io/
---
