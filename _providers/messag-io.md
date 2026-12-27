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
  - sandbox
  trial: false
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 199
  human_in_the_loop: 4
  name: Messagio Agentic Access
  operation_count: 414
  slug: messag-io-agentic-access
  summary_line: 414 operations · 199 acting · 4 human-in-the-loop
api_count: 1
apis:
- description: Official remote MCP server (streamable HTTP, OAuth 2.0 protected) at api.messag.io/v2/mcp for preparing CRM forms, email drafts, messaging workflows and sends with workspace permissions, plus an offic
  name: Messagio MCP Server
  slug: messagio-mcp
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: Automation workflows, routines and commerce connections.
  name: Messagio Automation API
  slug: messag-io-automation-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: Wallet, pricing, funding, refunds, settlement and proofs.
  name: Messagio Billing API
  slug: messag-io-billing-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: Email broadcasts to a CRM segment or contact group and their recipients.
  name: Messagio Broadcasts API
  slug: messag-io-broadcasts-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: Kakao profiles and RCS brand and chatbot administration.
  name: Messagio Channels API
  slug: messag-io-channels-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: Address book, groups, imports, blocks/080, recipient files and email contacts.
  name: Messagio Contacts API
  slug: messag-io-contacts-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: CRM tags, segments, attributes, events, profiles and growth.
  name: Messagio CRM API
  slug: messag-io-crm-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: CRM event and identity ingest (separate ingest keys).
  name: Messagio CRM Ingest API
  slug: messag-io-crmingest-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: Email sending domains, the DNS records they publish, DNS auto-configure, BIMI and DMARC reports.
  name: Messagio Domains API
  slug: messag-io-domains-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: The emailImages API from Messagio, for emailimages.
  name: Messagio Email Images API
  slug: messag-io-emailimages-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: Email sends, batches, schedules and reads.
  name: Messagio Emails API
  slug: messag-io-emails-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: 'Inbound email routes: what happens to mail a receiving host accepts.'
  name: Messagio Inbound Routes API
  slug: messag-io-inboundroutes-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: Messages, message groups, Kakao and RCS sends.
  name: Messagio Messages API
  slug: messag-io-messages-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: 'Push notifications to app and web devices: sends, batches, schedules and reads.'
  name: Messagio Push API
  slug: messag-io-push-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: Push apps, their FCM, APNs and Web Push credentials, health and test sends.
  name: Messagio Push Apps API
  slug: messag-io-pushapps-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: Push broadcasts to a CRM segment, contact group or app subscribers, their recipients and estimates.
  name: Messagio Push Broadcasts API
  slug: messag-io-pushbroadcasts-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: Push devices of CRM profiles.
  name: Messagio Push Devices API
  slug: messag-io-pushdevices-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: Received emails, their attachments and raw messages.
  name: Messagio Received Emails API
  slug: messag-io-receivedemails-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: Scheduled, split and repeat sends.
  name: Messagio Reservations API
  slug: messag-io-reservations-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: Sender numbers, registration and send restrictions.
  name: Messagio Senders API
  slug: messag-io-senders-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: 'Customer suppression lists: message recipients and email addresses.'
  name: Messagio Suppressions API
  slug: messag-io-suppressions-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: Saved texts, Kakao and RCS templates, and email templates.
  name: Messagio Templates API
  slug: messag-io-templates-api
- baseURL: https://api.messag.io
  baseurl_source: declared
  description: 'Delivery-result webhook endpoints and the events they receive. A workspace API key manages them without a console session: webhook:read lists endpoints, deliveries and replays; webhook:write creates, '
  name: Messagio Webhooks API
  slug: messag-io-webhooks-api
artifact_total: 42
asyncapis:
- description: ''
  name: Messag Io Webhooks
  slug: messag-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/messag-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/messag-io/mcp/messag-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/messag-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/messag-io/agentic-access/messag-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/messag-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/messag-io/rate-limits/messag-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/messag-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/messag-io/plans/messag-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/messag-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/messag-io/rules/messag-io-rules.yml
  title: ''
  type: Spectral
  url: rules/messag-io-rules.yml
- group: design
  href: https://artifacts.apis.io/messag-io/json-ld/messag-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/messag-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/messag-io/vocabulary/messag-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/messag-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/messag-io/asyncapi/messag-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/messag-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/messag-io/data-model/messag-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/messag-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/messag-io/changelog/messag-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/messag-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/messag-io/conventions/messag-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/messag-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/messag-io/conventions/messag-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/messag-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/messag-io/lifecycle/messag-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/messag-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/messag-io/errors/messag-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/messag-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/messag-io/conformance/messag-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/messag-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/messag-io/llms/messag-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/messag-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/messag-io/mcp/messag-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/messag-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/messag-io/well-known/messag-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/messag-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/messag-io/hosts/messag-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/messag-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/messag-io/integrations/messag-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/messag-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/messag-io/vendors/messag-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/messag-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/messag-io/packages/messag-io-packages.yml
  title: ''
  type: Packages
  url: packages/messag-io-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://messag.io/support
- group: start
  title: ''
  type: Sandbox
  url: https://messag.io/console/email/logs
- group: auth
  href: https://artifacts.apis.io/messag-io/scopes/messag-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/messag-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/messag-io/authentication/messag-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/messag-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/messag-io/security/messag-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/messag-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://messag.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://messag.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://messag.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://messag.io/developers/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://messag.io/developers
- group: company
  title: ''
  type: Blog
  url: https://messag.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://messag.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/autopus-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://messag.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://messag.io/signup
- group: start
  title: ''
  type: Login
  url: https://messag.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://messag.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://messag.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://messag.io/status
- group: auth
  title: ''
  type: TrustCenter
  url: https://messag.io/trust
- group: agent
  title: ''
  type: LLMsTxt
  url: https://messag.io/llms.txt
- group: operate
  title: ''
  type: Contact
  url: https://messag.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://messag.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://messag.io/privacy
created: '2026-12-25'
description: Messagio (메시지오) is a Korean customer-messaging platform that combines transactional and marketing email, SMS/LMS/MMS, Kakao AlimTalk and brand messages, RCS, Naver TalkTalk and app push with a CRM for customer events, segments, forms, chat inbox and automation workflows. Developers send and track email, manage sending domains, webhooks, contacts, CRM ingest and workspace resources through a REST API at api.messag.io authenticated with workspace API keys or OAuth, plus official SDKs, a remote OAuth-protected MCP server and a local stdio MCP server.
image: https://kinlane-productions.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: Crm_profile_list_request
  property_count: 10
  slug: messag-io-crm-profile-list-request
- name: EmailBroadcasts_broadcast
  property_count: 34
  slug: messag-io-email-broadcasts-broadcast
- name: EmailReceived_received_email_detail
  property_count: 29
  slug: messag-io-email-received-received-email-detail
- name: Email_send_request
  property_count: 21
  slug: messag-io-email-send-request
- name: PushBroadcasts_broadcast
  property_count: 32
  slug: messag-io-push-broadcasts-broadcast
- name: RcsSend_group_request
  property_count: 11
  slug: messag-io-rcs-send-group-request
jsonld:
- class_count: 120
  name: Messag Io Context
  property_count: 305
  slug: messag-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.messag.io requiring OAuth; 229 tools listed.
  name: Messagio MCP Server
  slug: io-github-autopus-ai-messagio
modified: '2026-12-25'
name: Messagio
nav: Providers
network: true
overview: 'Messagio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Automation API, Billing API, Broadcasts API, and 20 more. Tagged areas include Company, Email, SMS, Messaging, and CRM.


  The Messagio catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Messagio''s developer surface includes changelog, support, sandbox, authentication, documentation, API reference, getting-started guide, and 40 more developer resources.'
plans:
- name: Messagio Plans Pricing
  plan_count: 14
  slug: messag-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Messagio Rate Limits
  slug: messag-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Messagio API Rules
  rule_count: 62
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 14
  slug: messag-io-rules
scopes:
- name: Messagio Scopes
  scope_count: 31
  slug: messag-io-scopes
  summary_line: 31 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.08
      facet: regulatory
      mean: 20.4
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 65.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.82
  coverage:
    artifact_dirs: 29
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 72.5
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Messagio Authentication
  slug: messag-io-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Messagio Domain Security
  slug: messag-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: messag-io-receive-delivery-webhooks
  slug: messag-io-receive-delivery-webhooks
  url: https://artifacts.apis.io/messag-io/skills/messag-io-receive-delivery-webhooks.md
- name: messag-io-send-and-track-email
  slug: messag-io-send-and-track-email
  url: https://artifacts.apis.io/messag-io/skills/messag-io-send-and-track-email.md
- name: messag-io-verify-sending-domain
  slug: messag-io-verify-sending-domain
  url: https://artifacts.apis.io/messag-io/skills/messag-io-verify-sending-domain.md
slug: messag-io
tags:
- Company
- Email
- SMS
- Messaging
- CRM
- Marketing Automation
- Push Notifications
- Kakao Talk
- MCP
- South Korea
website: https://messag.io/
---
