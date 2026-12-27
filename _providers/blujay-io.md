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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 71.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 1
  name: Blujay Agentic Access
  operation_count: 79
  slug: blujay-io-agentic-access
  summary_line: 79 operations · 47 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Hosted remote MCP server (Streamable HTTP with OAuth 2.1, workspace owner or admin sign-in) and local stdio server (npx blujay-mcp with an API key) that let AI assistants such as Claude, ChatGPT, Curs
  name: Blujay MCP Server
  slug: blujay-mcp-server
- baseURL: https://api.blujay.io
  baseurl_source: declared
  description: Upload files once and reuse them in messages, or download files from messages.
  name: Blujay Attachments API
  slug: blujay-io-attachments-api
- baseURL: https://api.blujay.io
  baseurl_source: declared
  description: Check which workspace and credential a request is using.
  name: Blujay Auth API
  slug: blujay-io-auth-api
- baseURL: https://api.blujay.io
  baseurl_source: declared
  description: Download call recordings referenced by call webhooks.
  name: Blujay Calls API
  slug: blujay-io-calls-api
- baseURL: https://api.blujay.io
  baseurl_source: declared
  description: Check whether a phone number can be reached by iMessage, RCS or SMS before you send.
  name: Blujay Capability API
  slug: blujay-io-capability-api
- baseURL: https://api.blujay.io
  baseurl_source: declared
  description: Direct and group conversations between your Blujay numbers and your contacts.
  name: Blujay Chats API
  slug: blujay-io-chats-api
- baseURL: https://api.blujay.io
  baseurl_source: declared
  description: Create, find, update, tag, assign and opt out contacts.
  name: Blujay Contacts API
  slug: blujay-io-contacts-api
- baseURL: https://api.blujay.io
  baseurl_source: declared
  description: Send, read, edit, unsend and react to messages.
  name: Blujay Messages API
  slug: blujay-io-messages-api
- baseURL: https://api.blujay.io
  baseurl_source: declared
  description: For Blujay reseller partners. A partner runs many customer workspaces through one integration. Partner keys carry a role (`admin` or `messaging`) and name a customer in the `Blujay-Workspace` header.
  name: Blujay Partners API
  slug: blujay-io-partners-api
- baseURL: https://api.blujay.io
  baseurl_source: declared
  description: Your Blujay numbers, whether each can send right now, and their live sending limits.
  name: Blujay Phone Numbers API
  slug: blujay-io-phone-numbers-api
- baseURL: https://api.blujay.io
  baseurl_source: declared
  description: People in your workspace you can assign contacts to.
  name: Blujay Team Members API
  slug: blujay-io-team-members-api
- baseURL: https://api.blujay.io
  baseurl_source: declared
  description: Saved contact cards that you can send in a message. Recipients get a native contact card over iMessage, SMS or RCS.
  name: Blujay V Cards API
  slug: blujay-io-vcards-api
- baseURL: https://api.blujay.io
  baseurl_source: declared
  description: Subscribe to events, inspect delivery attempts and verify signatures.
  name: Blujay Webhooks API
  slug: blujay-io-webhooks-api
- baseURL: https://api.blujay.io
  baseurl_source: declared
  description: Enroll contacts in workflows you start manually.
  name: Blujay Workflows API
  slug: blujay-io-workflows-api
artifact_total: 35
asyncapis:
- description: ''
  name: Blujay Io Webhooks
  slug: blujay-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/blujay-io/agentic-access/blujay-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blujay-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/blujay-io/rate-limits/blujay-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blujay-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blujay-io/plans/blujay-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blujay-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/blujay-io/rules/blujay-io-rules.yml
  title: ''
  type: Spectral
  url: rules/blujay-io-rules.yml
- group: design
  href: https://artifacts.apis.io/blujay-io/json-ld/blujay-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blujay-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/blujay-io/vocabulary/blujay-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blujay-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/blujay-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/blujay-io/asyncapi/blujay-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/blujay-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/blujay-io/data-model/blujay-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blujay-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/blujay-io/components/blujay-io-components.yml
  title: ''
  type: Components
  url: components/blujay-io-components.yml
- group: operate
  href: https://artifacts.apis.io/blujay-io/changelog/blujay-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blujay-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/blujay-io/conventions/blujay-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/blujay-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/blujay-io/conventions/blujay-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blujay-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/blujay-io/sandbox/blujay-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/blujay-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/blujay-io/scopes/blujay-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/blujay-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/blujay-io/lifecycle/blujay-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blujay-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blujay-io/errors/blujay-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/blujay-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/blujay-io/errors/blujay-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blujay-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blujay-io/conformance/blujay-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blujay-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/blujay-io/overlays/blujay-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/blujay-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/blujay-io/llms/blujay-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blujay-io-llms.txt
- group: other
  href: https://artifacts.apis.io/blujay-io/a2a/blujay-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/blujay-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/blujay-io/mcp/blujay-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/blujay-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/blujay-io/mcp/blujay-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/blujay-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/blujay-io/well-known/blujay-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blujay-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/blujay-io/hosts/blujay-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/blujay-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/blujay-io/integrations/blujay-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/blujay-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/blujay-io/vendors/blujay-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/blujay-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/blujay-io/packages/blujay-io-packages.yml
  title: ''
  type: SDKs
  url: packages/blujay-io-packages.yml
- group: build
  href: https://artifacts.apis.io/blujay-io/packages/blujay-io-packages.yml
  title: ''
  type: Packages
  url: packages/blujay-io-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.blujay.io`
- group: auth
  href: https://artifacts.apis.io/blujay-io/authentication/blujay-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blujay-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://blujay.io/
- group: auth
  href: https://artifacts.apis.io/blujay-io/security/blujay-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blujay-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blujay.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.blujay.io/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.blujay.io/quickstart
- group: operate
  title: ''
  type: Support
  url: https://support.blujay.io
- group: commercial
  title: ''
  type: Pricing
  url: https://blujay.io/#pricing
- group: start
  title: ''
  type: Login
  url: https://app.blujay.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blujay.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blujay.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blujayhq
- group: build
  title: ''
  type: Postman
  url: https://docs.blujay.io/api-reference/blujay.postman_collection.json
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://support.blujay.io/account/privacy-requests
created: '2026-12-24'
description: Blujay is an iMessage platform for sales teams that lets businesses send blue-bubble iMessages, RCS and SMS from dedicated phone numbers inside the CRM they already use. Its developer API sends and receives messages, manages chats, group chats, contacts, notes, opt-outs, vCards, attachments, workflows and call recordings, delivers signed real-time webhooks, and offers reseller partner accounts with an embeddable messaging view, plus official Node.js and Python SDKs and a hosted and local MCP server.
image: https://blujay.io/apple-touch-icon.png
json_schemas:
- name: ContactCardProfile
  property_count: 7
  slug: blujay-io-contact-card-profile
- name: CreateChatRequest
  property_count: 5
  slug: blujay-io-create-chat-request
- name: PublicChat
  property_count: 11
  slug: blujay-io-public-chat
- name: PublicContact
  property_count: 22
  slug: blujay-io-public-contact
- name: PublicMessage
  property_count: 30
  slug: blujay-io-public-message
- name: PublicPhoneNumber
  property_count: 14
  slug: blujay-io-public-phone-number
jsonld:
- class_count: 120
  name: Blujay Io Context
  property_count: 189
  slug: blujay-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.blujay.io requiring OAuth; 24 tools listed.
  name: Blujay MCP Server
  slug: blujay-mcp-server
modified: '2026-12-24'
name: Blujay
nav: Providers
network: true
overview: 'Blujay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Attachments API, Auth API, Calls API, and 11 more. Tagged areas include Company, Messaging, I Message, SMS, and RCS.


  The Blujay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Blujay''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 38 more developer resources.'
plans:
- name: Blujay Plans Pricing
  plan_count: 4
  slug: blujay-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 6
  name: Blujay Rate Limits
  slug: blujay-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Blujay API Rules
  rule_count: 58
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 10
  slug: blujay-io-rules
scopes:
- name: Blujay Scopes
  scope_count: 6
  slug: blujay-io-scopes
  summary_line: 6 scopes
score:
  band: exemplar
  composite: 72.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 20.4
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 65.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.17
  coverage:
    artifact_dirs: 32
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 85.0
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Blujay Authentication
  slug: blujay-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Blujay Domain Security
  slug: blujay-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: edit-or-unsend-message
  slug: blujay-io-edit-or-unsend-message
  url: https://artifacts.apis.io/blujay-io/skills/blujay-io-edit-or-unsend-message.md
- name: manage-contacts-and-opt-outs
  slug: blujay-io-manage-contacts-and-opt-outs
  url: https://artifacts.apis.io/blujay-io/skills/blujay-io-manage-contacts-and-opt-outs.md
- name: onboard-partner-customer
  slug: blujay-io-onboard-partner-customer
  url: https://artifacts.apis.io/blujay-io/skills/blujay-io-onboard-partner-customer.md
- name: reply-to-inbound-messages
  slug: blujay-io-reply-to-inbound-messages
  url: https://artifacts.apis.io/blujay-io/skills/blujay-io-reply-to-inbound-messages.md
- name: send-first-message
  slug: blujay-io-send-first-message
  url: https://artifacts.apis.io/blujay-io/skills/blujay-io-send-first-message.md
slug: blujay-io
tags:
- Company
- Messaging
- I Message
- SMS
- RCS
- Sales
- CRM
- Webhook
- MCP
website: https://blujay.io/
---
