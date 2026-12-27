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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 69.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 1
  name: Corebee Agentic Access
  operation_count: 57
  slug: corebee-ai-agentic-access
  summary_line: 57 operations · 28 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://corebee.ai/api/v1
  baseurl_source: declared
  description: Credential and organization resolution
  name: Corebee Auth API
  slug: corebee-ai-auth-api
- baseURL: https://corebee.ai/api/v1
  baseurl_source: declared
  description: End-user contact records
  name: Corebee Contacts API
  slug: corebee-ai-contacts-api
- baseURL: https://corebee.ai/api/v1
  baseurl_source: declared
  description: Support conversations and messages
  name: Corebee Conversations API
  slug: corebee-ai-conversations-api
- baseURL: https://corebee.ai/api/v1
  baseurl_source: declared
  description: Conversation labels
  name: Corebee Labels API
  slug: corebee-ai-labels-api
- baseURL: https://corebee.ai/api/v1
  baseurl_source: declared
  description: Two-party telephony bridge. The voice configuration operations (/voice/bridge/voices, /voices/{voice_id}, /voices/{voice_id}/preview, /voice/bridge/settings, /voice/bridge/numbers) answer an unsupport
  name: Corebee Voice API
  slug: corebee-ai-voice-api
- baseURL: https://corebee.ai/api/v1
  baseurl_source: declared
  description: Outbound event webhooks
  name: Corebee Webhooks API
  slug: corebee-ai-webhooks-api
artifact_total: 43
asyncapis:
- description: ''
  name: Corebee Ai Webhooks
  slug: corebee-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/corebee-ai/capabilities/corebee-ai-capability-edges.yml
  title: Corebee Business Capability Map
  type: CapabilityMap
  url: capabilities/corebee-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/corebee-ai/agentic-access/corebee-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/corebee-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/corebee-ai/rate-limits/corebee-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corebee-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corebee-ai/plans/corebee-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corebee-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/corebee-ai/rules/corebee-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/corebee-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/corebee-ai/json-ld/corebee-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/corebee-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/corebee-ai/vocabulary/corebee-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/corebee-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/corebee-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/corebee-ai/asyncapi/corebee-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/corebee-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/corebee-ai/data-model/corebee-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/corebee-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/corebee-ai/changelog/corebee-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/corebee-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/corebee-ai/conventions/corebee-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/corebee-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/corebee-ai/conventions/corebee-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corebee-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/corebee-ai/sandbox/corebee-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/corebee-ai-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://corebee.ai/trust
- group: auth
  href: https://artifacts.apis.io/corebee-ai/scopes/corebee-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/corebee-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/corebee-ai/lifecycle/corebee-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/corebee-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/corebee-ai/lifecycle/corebee-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/corebee-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/corebee-ai/errors/corebee-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/corebee-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/corebee-ai/errors/corebee-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/corebee-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/corebee-ai/conformance/corebee-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corebee-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/corebee-ai/overlays/corebee-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/corebee-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/corebee-ai/llms/corebee-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corebee-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/corebee-ai/mcp/corebee-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/corebee-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/corebee-ai/mcp/corebee-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corebee-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/corebee-ai/well-known/corebee-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/corebee-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/corebee-ai/well-known/corebee-ai-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/corebee-ai-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/corebee-ai/well-known/corebee-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corebee-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/corebee-ai/hosts/corebee-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corebee-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/corebee-ai/integrations/corebee-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/corebee-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/corebee-ai/vendors/corebee-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corebee-ai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://corebee.ai/blog/customer-onboarding-support-complete-playbook
- group: docs
  title: ''
  type: Documentation
  url: https://dev.corebee.ai/
- group: auth
  href: https://artifacts.apis.io/corebee-ai/authentication/corebee-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corebee-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/corebee-ai/security/corebee-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/corebee-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/corebee-ai/security/corebee-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/corebee-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/corebee-ai/security/corebee-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corebee-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corebee.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://corebee.ai/docs/api
- group: company
  title: ''
  type: Blog
  url: https://corebee.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://corebee.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://corebee.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://corebee.ai/auth/signup?ref=lp&plan=free
- group: start
  title: ''
  type: Login
  url: https://corebee.ai/auth/login
- group: operate
  title: ''
  type: Support
  url: https://corebee.ai/help
- group: operate
  title: ''
  type: Contact
  url: https://corebee.ai/contact
- group: company
  title: ''
  type: About
  url: https://corebee.ai/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corebee.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corebee.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://corebee.ai/status
- group: auth
  title: ''
  type: Security
  url: https://corebee.ai/security
- group: agent
  title: ''
  type: LLMsTxt
  url: https://corebee.ai/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/corebee
- group: other
  title: ''
  type: Shopify
  url: https://apps.shopify.com/corebee
- group: commercial
  href: https://artifacts.apis.io/corebee-ai/terms/corebee-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corebee-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corebee-ai/privacy/corebee-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corebee-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corebee-ai/eligibility/corebee-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corebee-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/corebee-ai/ai-preferences/corebee-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/corebee-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/corebee-ai/data-license/corebee-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corebee-ai-data-license.yml
created: '2026-11-04'
description: Corebee is an AI-native customer support platform for small businesses, solo founders and BPO/support teams, answering customers across website chat, email, WhatsApp, SMS, Instagram, Messenger, Telegram, Slack, Microsoft Teams, Discord and phone. A 3-tier AI system (instant RAG-powered answers from your existing docs, smart routing, human handoff) is sold on flat plans (Free, Pro $99/mo, Business $199/mo) with no per-seat or per-resolution fees. Corebee publishes a REST API reference, an llms.txt index and an MCP endpoint, and is operated by Corebee Chat LTD (company no. 517303483, Givatayim, Israel).
image: https://corebee.ai/og/home
json_schemas:
- name: BridgeCreate
  property_count: 11
  slug: corebee-ai-bridge-create
- name: BridgeListItem
  property_count: 19
  slug: corebee-ai-bridge-list-item
- name: BridgeStatus
  property_count: 19
  slug: corebee-ai-bridge-status
- name: BridgeVoiceSettings
  property_count: 14
  slug: corebee-ai-bridge-voice-settings
- name: CallerIdPoolNumber
  property_count: 16
  slug: corebee-ai-caller-id-pool-number
- name: ContactCreate
  property_count: 5
  slug: corebee-ai-contact-create
- name: ContactIdentify
  property_count: 9
  slug: corebee-ai-contact-identify
- name: Contact
  property_count: 8
  slug: corebee-ai-contact
- name: ContactUpdate
  property_count: 5
  slug: corebee-ai-contact-update
- name: ConversationCreate
  property_count: 8
  slug: corebee-ai-conversation-create
- name: Conversation
  property_count: 10
  slug: corebee-ai-conversation
- name: ConversationUpdate
  property_count: 3
  slug: corebee-ai-conversation-update
- name: LabelCreate
  property_count: 4
  slug: corebee-ai-label-create
- name: Label
  property_count: 7
  slug: corebee-ai-label
- name: MessageCreate
  property_count: 5
  slug: corebee-ai-message-create
- name: Message
  property_count: 9
  slug: corebee-ai-message
- name: Organization
  property_count: 3
  slug: corebee-ai-organization
- name: Pagination
  property_count: 3
  slug: corebee-ai-pagination
- name: VoiceBridgeTestCallRequest
  property_count: 5
  slug: corebee-ai-voice-bridge-test-call-request
- name: WebhookCreate
  property_count: 4
  slug: corebee-ai-webhook-create
- name: Webhook
  property_count: 6
  slug: corebee-ai-webhook
jsonld:
- class_count: 63
  name: Corebee Ai Context
  property_count: 238
  slug: corebee-ai-context
layout: provider
mcp_servers:
- description: 'Corebee''s own hosted MCP server: operate AI customer support for a connected organization (knowledge base, chat widget, conversations, contacts, metrics). Tool names below are as PUBLISHED in the prov'
  name: Corebee MCP
  slug: corebee-mcp
modified: '2026-11-04'
name: Corebee
nav: Providers
network: true
overview: 'Corebee publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Auth API, Contacts API, Conversations API, and 3 more. Tagged areas include Company, Customer Service, Artificial Intelligence, Chatbots, and Help Desk.


  The Corebee catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Corebee''s developer surface includes changelog, sandbox, getting-started guide, documentation, authentication, API reference, engineering blog, and 52 more developer resources.'
plans:
- name: Corebee Plans Pricing
  plan_count: 4
  slug: corebee-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 7
  name: Corebee Rate Limits
  slug: corebee-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Corebee API Rules
  rule_count: 62
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 11
  slug: corebee-ai-rules
scopes:
- name: Corebee Scopes
  scope_count: 12
  slug: corebee-ai-scopes
  summary_line: 12 scopes
score:
  band: exemplar
  composite: 76.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.73
      facet: regulatory
      mean: 17.9
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 71.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.9
  coverage:
    artifact_dirs: 39
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 35.6
    contract_quality: 77.7
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 81.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 76.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Corebee Authentication
  slug: corebee-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Corebee Domain Security
  slug: corebee-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Corebee Vulnerability Disclosure
  slug: corebee-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Corebee Trust Center
  slug: corebee-ai-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: corebee-ai-manage-contacts
  slug: corebee-ai-manage-contacts
  url: https://artifacts.apis.io/corebee-ai/skills/corebee-ai-manage-contacts.md
- name: corebee-ai-triage-conversations
  slug: corebee-ai-triage-conversations
  url: https://artifacts.apis.io/corebee-ai/skills/corebee-ai-triage-conversations.md
- name: corebee-ai-voice-test-call
  slug: corebee-ai-voice-test-call
  url: https://artifacts.apis.io/corebee-ai/skills/corebee-ai-voice-test-call.md
- name: corebee-ai-webhooks
  slug: corebee-ai-webhooks
  url: https://artifacts.apis.io/corebee-ai/skills/corebee-ai-webhooks.md
slug: corebee-ai
tags:
- Company
- Customer Service
- Artificial Intelligence
- Chatbots
- Help Desk
- Omnichannel Messaging
- Voice Agents
- MCP
website: https://corebee.ai/
---
