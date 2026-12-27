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
  - scopes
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.p.2chat.io/open
  baseurl_source: declared
  description: The 2Chat REST API, authenticated with the X-User-API-Key header, for sending and receiving WhatsApp messages (WhatsApp Web and WhatsApp Business API), SMS, phone calls, virtual phone numbers, contact
  name: 2Chat API
  slug: 2chat-api
- description: Remote Model Context Protocol server that exposes the 2Chat REST API as MCP tools over Streamable HTTP, authenticated exclusively with OAuth 2.1 (dynamic client registration, authorization code with P
  name: 2Chat MCP Server
  slug: 2chat-mcp-server
- baseURL: https://api.p.2chat.io/open
  baseurl_source: declared
  description: 'Server-side endpoints of the 2Chat API used by the browser Voice SDK (@2chat/voice-sdk): minting short-lived SDK access tokens (JWTs) and related voice credentials, so the long-lived API key stays off'
  name: 2Chat Voice SDK API
  slug: voice-sdk-api
artifact_total: 30
asyncapis:
- description: ''
  name: 2Chat Io Webhooks
  slug: 2chat-io-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/2chat-io/well-known/2chat-io-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/2chat-io-help-security.txt
- group: build
  href: https://artifacts.apis.io/2chat-io/integrations/2chat-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/2chat-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/2chat-io/rate-limits/2chat-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/2chat-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/2chat-io/plans/2chat-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/2chat-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/2chat-io/rules/2chat-io-rules.yml
  title: ''
  type: Spectral
  url: rules/2chat-io-rules.yml
- group: design
  href: https://artifacts.apis.io/2chat-io/json-ld/2chat-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/2chat-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/2chat-io/vocabulary/2chat-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/2chat-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/2chat-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/2chat-io/asyncapi/2chat-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/2chat-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/2chat-io/data-model/2chat-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/2chat-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/2chat-io/conventions/2chat-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/2chat-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/2chat-io/authentication/2chat-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/2chat-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/2chat-io/scopes/2chat-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/2chat-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/2chat-io/errors/2chat-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/2chat-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/2chat-io/errors/2chat-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/2chat-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/2chat-io/conformance/2chat-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/2chat-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/2chat-io/llms/2chat-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/2chat-io-llms.txt
- group: build
  href: https://artifacts.apis.io/2chat-io/mcp/2chat-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/2chat-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/2chat-io/mcp/2chat-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/2chat-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/2chat-io/well-known/2chat-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/2chat-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/2chat-io/hosts/2chat-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/2chat-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/2chat-io/vendors/2chat-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/2chat-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/2chat-io/packages/2chat-io-packages.yml
  title: ''
  type: SDKs
  url: packages/2chat-io-packages.yml
- group: build
  href: https://artifacts.apis.io/2chat-io/packages/2chat-io-packages.yml
  title: ''
  type: Packages
  url: packages/2chat-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.2chat.io/en/collections/3698550-getting-started-with-2chat
- group: auth
  href: https://artifacts.apis.io/2chat-io/security/2chat-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/2chat-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://2chat.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.2chat.co/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.2chat.co/docs/intro
- group: operate
  title: ''
  type: Support
  url: https://help.2chat.io/en/
- group: company
  title: ''
  type: Blog
  url: https://blog.2chat.co
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/2ChatCo
- group: commercial
  title: ''
  type: Pricing
  url: https://2chat.co/pricing
- group: start
  title: ''
  type: Login
  url: https://app.2chat.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://2chat.co/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://2chat.co/legal/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/nagence/2chat-s-public-api
- group: build
  title: ''
  type: Integrations
  url: https://2chat.co/integrations
- group: company
  title: ''
  type: About
  url: https://2chat.co/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/2chatco/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@2ChatCo
created: '2026-12-24'
description: 2Chat (2chat.co, operated by Nagence, Inc.) is a messaging automation and phone system platform for sales, marketing and customer support teams. Its developer API lets you programmatically send and receive WhatsApp messages over WhatsApp Web numbers and the WhatsApp Business API (WABA), send SMS, place and inspect phone calls, buy and manage virtual phone numbers, manage contacts, tags, users and conversations, and subscribe to webhooks. 2Chat also runs a remote MCP server at mcp.2chat.io (OAuth 2.1), publishes agent skills on GitHub, a public Postman collection, and a browser Voice SDK on npm.
image: https://2chat.co/favicon/apple-touch-icon.png
json_schemas:
- name: GetOpenSdkSipCredentialsResponse
  property_count: 1
  slug: 2chat-io-get-open-sdk-sip-credentials-response
- name: GetOpenVoipCallCdr8B3E7A1F6C944D52Ae175F2B9D4C8E63Response
  property_count: 2
  slug: 2chat-io-get-open-voip-call-cdr8-b3-e7-a1-f6-c944-d52-ae175-f2-b9-d4-c8-e63-response
- name: GetOpenWabaConversationsChanneluuidResponse
  property_count: 21
  slug: 2chat-io-get-open-waba-conversations-channeluuid-response
- name: GetOpenWabaMessageSessionkeyMessageuuidResponse
  property_count: 38
  slug: 2chat-io-get-open-waba-message-sessionkey-messageuuid-response
- name: GetOpenWabaMessagesFromnumberResponse
  property_count: 17
  slug: 2chat-io-get-open-waba-messages-fromnumber-response
- name: GetOpenWabaNumbersWabauuidResponse
  property_count: 24
  slug: 2chat-io-get-open-waba-numbers-wabauuid-response
- name: GetOpenWhatsappGroupWag768Beeef2B964Bc79B7F045078568723Respo
  property_count: 17
  slug: 2chat-io-get-open-whatsapp-group-wag768-beeef2-b964-bc79-b7-f045078568723-respo
- name: PostOpenSdkAccessTokenResponse
  property_count: 1
  slug: 2chat-io-post-open-sdk-access-token-response
jsonld:
- class_count: 120
  name: 2Chat Io Context
  property_count: 171
  slug: 2chat-io-context
layout: provider
mcp_servers:
- description: Official remote MCP server operated by 2Chat that exposes the 2Chat REST API as MCP tools. OAuth 2.1 only (no API-key option), with dynamic client registration (RFC 7591) and authorization code + PKCE
  name: 2Chat MCP Server
  slug: 2chat
modified: '2026-12-24'
name: 2Chat
nav: Providers
network: true
overview: '2Chat is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Voice SDK API, and 2 more. Tagged areas include Company, WhatsApp, Messaging, SMS, and Voice.


  The 2Chat catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  2Chat''s developer surface includes authentication, getting-started guide, documentation, support, engineering blog, pricing, YouTube channel, and 34 more developer resources.'
plans:
- name: 2Chat Plans Pricing
  plan_count: 4
  slug: 2chat-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: 2Chat Rate Limits
  slug: 2chat-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: 2Chat API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 3
  slug: 2chat-io-rules
scopes:
- name: 2Chat Scopes
  scope_count: 2
  slug: 2chat-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 20.4
      score: 27.8
      weight: 0.15
    base: 52.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.74
  coverage:
    artifact_dirs: 26
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 33.1
    developer_ergonomics: 67.4
    discoverability: 90.0
    operational_transparency: 40.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: 2Chat Authentication
  slug: 2chat-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: 2Chat Domain Security
  slug: 2chat-io-domain-security
  summary_line: TLSv1.3
skill_count: 10
skills:
- name: 2chat-calls
  slug: 2chat-io-2chat-calls
  url: https://artifacts.apis.io/2chat-io/skills/2chat-io-2chat-calls.md
- name: 2chat-contacts
  slug: 2chat-io-2chat-contacts
  url: https://artifacts.apis.io/2chat-io/skills/2chat-io-2chat-contacts.md
- name: 2chat-numbers
  slug: 2chat-io-2chat-numbers
  url: https://artifacts.apis.io/2chat-io/skills/2chat-io-2chat-numbers.md
- name: 2chat-sms
  slug: 2chat-io-2chat-sms
  url: https://artifacts.apis.io/2chat-io/skills/2chat-io-2chat-sms.md
- name: 2chat-users
  slug: 2chat-io-2chat-users
  url: https://artifacts.apis.io/2chat-io/skills/2chat-io-2chat-users.md
- name: 2chat-webhooks
  slug: 2chat-io-2chat-webhooks
  url: https://artifacts.apis.io/2chat-io/skills/2chat-io-2chat-webhooks.md
- name: 2chat-whatsapp-catalog
  slug: 2chat-io-2chat-whatsapp-catalog
  url: https://artifacts.apis.io/2chat-io/skills/2chat-io-2chat-whatsapp-catalog.md
- name: 2chat-whatsapp-groups
  slug: 2chat-io-2chat-whatsapp-groups
  url: https://artifacts.apis.io/2chat-io/skills/2chat-io-2chat-whatsapp-groups.md
- name: 2chat-whatsapp-waba
  slug: 2chat-io-2chat-whatsapp-waba
  url: https://artifacts.apis.io/2chat-io/skills/2chat-io-2chat-whatsapp-waba.md
- name: 2chat-whatsapp
  slug: 2chat-io-2chat-whatsapp
  url: https://artifacts.apis.io/2chat-io/skills/2chat-io-2chat-whatsapp.md
slug: 2chat-io
tags:
- Company
- WhatsApp
- Messaging
- SMS
- Voice
- Phone Numbers
- Webhook
- MCP
- Customer Service
- Conversations
website: https://2chat.io/
---
