---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 0
  name: AgentPhone Agentic Access
  operation_count: 93
  slug: agentphone-agentic-access
  summary_line: 93 operations · 49 acting
api_count: 2
apis:
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The agent-webhooks API from AgentPhone — 3 operation(s) for agent-webhooks.
  name: AgentPhone Agent Webhooks API
  slug: agentphone-agent-webhooks-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The agents API from AgentPhone — 7 operation(s) for agents.
  name: AgentPhone Agents API
  slug: agentphone-agents-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The calls API from AgentPhone — 8 operation(s) for calls.
  name: AgentPhone Calls API
  slug: agentphone-calls-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The contacts API from AgentPhone — 3 operation(s) for contacts.
  name: AgentPhone Contacts API
  slug: agentphone-contacts-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The conversations API from AgentPhone — 5 operation(s) for conversations.
  name: AgentPhone Conversations API
  slug: agentphone-conversations-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The location API from AgentPhone — 2 operation(s) for location.
  name: AgentPhone Location API
  slug: agentphone-location-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The messages API from AgentPhone — 2 operation(s) for messages.
  name: AgentPhone Messages API
  slug: agentphone-messages-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The numbers API from AgentPhone — 3 operation(s) for numbers.
  name: AgentPhone Numbers API
  slug: agentphone-numbers-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The registration API from AgentPhone — 2 operation(s) for registration.
  name: AgentPhone Registration API
  slug: agentphone-registration-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The usage API from AgentPhone — 5 operation(s) for usage.
  name: AgentPhone Usage API
  slug: agentphone-usage-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The webhooks API from AgentPhone — 5 operation(s) for webhooks.
  name: AgentPhone Webhooks API
  slug: agentphone-webhooks-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The agent-signup API from AgentPhone — 2 operation(s) for agent-signup.
  name: AgentPhone Agent Signup API
  slug: agentphone-agent-signup-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The contact cards API from AgentPhone — 1 operation(s) for contact cards.
  name: AgentPhone contact cards API
  slug: agentphone-contact-cards-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The feedback API from AgentPhone — 1 operation(s) for feedback.
  name: AgentPhone Feedback API
  slug: agentphone-feedback-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The integrations API from AgentPhone — 4 operation(s) for integrations.
  name: AgentPhone Integrations API
  slug: agentphone-integrations-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The sip-trunks API from AgentPhone — 2 operation(s) for sip-trunks.
  name: AgentPhone Sip Trunks API
  slug: agentphone-sip-trunks-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The verification API from AgentPhone — 2 operation(s) for verification.
  name: AgentPhone Verification API
  slug: agentphone-verification-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The whatsapp API from AgentPhone — 6 operation(s) for whatsapp.
  name: AgentPhone WhatsApp API
  slug: agentphone-whatsapp-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The caller name API from AgentPhone — 1 operation(s) for caller name.
  name: AgentPhone caller name API
  slug: agentphone-caller-name-api
- baseURL: https://api.agentphone.ai
  baseurl_source: declared
  description: The Subaccounts API from AgentPhone, for subaccounts.
  name: AgentPhone Subaccounts API
  slug: agentphone-subaccounts-api
artifact_total: 115
asyncapis:
- description: Event surface AgentPhone delivers to a project-level or per-agent webhook URL. Generated by the API Evangelist enrichment pipeline from the published webhook documentation (https://docs.agentphone.ai/
  name: AgentPhone Webhooks
  slug: agentphone-webhooks-asyncapi
- description: ''
  name: Agentphone Webhooks
  slug: agentphone-webhooks
collections:
- collection_type: open
  name: API Reference agent-webhooks API
  slug: open-agentphone-agent-webhooks-api
- collection_type: open
  name: API Reference agent-webhooks agents API
  slug: open-agentphone-agents-api
- collection_type: open
  name: API Reference agent-webhooks calls API
  slug: open-agentphone-calls-api
- collection_type: open
  name: API Reference agent-webhooks contactCards API
  slug: open-agentphone-contactcards-api
- collection_type: open
  name: API Reference agent-webhooks contacts API
  slug: open-agentphone-contacts-api
- collection_type: open
  name: API Reference agent-webhooks conversations API
  slug: open-agentphone-conversations-api
- collection_type: open
  name: API Reference agent-webhooks location API
  slug: open-agentphone-location-api
- collection_type: open
  name: API Reference agent-webhooks messages API
  slug: open-agentphone-messages-api
- collection_type: open
  name: API Reference agent-webhooks numbers API
  slug: open-agentphone-numbers-api
- collection_type: open
  name: API Reference agent-webhooks registration API
  slug: open-agentphone-registration-api
- collection_type: open
  name: API Reference agent-webhooks sub-accounts API
  slug: open-agentphone-sub-accounts-api
- collection_type: open
  name: API Reference agent-webhooks usage API
  slug: open-agentphone-usage-api
- collection_type: open
  name: API Reference agent webhooks API
  slug: open-agentphone-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/agentphone/finops/agentphone-finops.yml
  title: ''
  type: FinOps
  url: finops/agentphone-finops.yml
- group: design
  href: https://artifacts.apis.io/agentphone/rules/agentphone-rules.yml
  title: ''
  type: Spectral
  url: rules/agentphone-rules.yml
- group: design
  href: https://artifacts.apis.io/agentphone/json-ld/agentphone-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentphone-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentphone/vocabulary/agentphone-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentphone-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agentphone/asyncapi/agentphone-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/agentphone-webhooks.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.agentphone.ai/trust
- group: operate
  href: https://artifacts.apis.io/agentphone/lifecycle/agentphone-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/agentphone-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentphone/errors/agentphone-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentphone-problem-types.yml
- group: other
  href: https://artifacts.apis.io/agentphone/hosts/agentphone-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentphone-hosts.yml
- group: build
  href: https://artifacts.apis.io/agentphone/integrations/agentphone-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/agentphone-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agentphone/vendors/agentphone-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentphone-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.agentphone.ai/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.agentphone.ai/api-reference/llms.txt
- group: auth
  href: https://artifacts.apis.io/agentphone/security/agentphone-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/agentphone-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/agentphone/mcp/agentphone-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/agentphone-hosted-mcp.yml
- group: company
  title: ''
  type: Blog
  url: https://www.agentphone.ai/blog
- group: commercial
  href: https://artifacts.apis.io/agentphone/plans/agentphone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentphone-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.agentphone.ai/
- group: other
  href: https://artifacts.apis.io/agentphone/capabilities/agentphone-capability-edges.yml
  title: AgentPhone Business Capability Map
  type: CapabilityMap
  url: capabilities/agentphone-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/agentphone/overlays/agentphone-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agentphone-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/agentphone/security/agentphone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentphone-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/agentphone/agentic-access/agentphone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentphone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/agentphone/authentication/agentphone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentphone-authentication.yml
- group: build
  href: https://artifacts.apis.io/agentphone/packages/agentphone-packages.yml
  title: ''
  type: Packages
  url: packages/agentphone-packages.yml
- group: build
  href: https://artifacts.apis.io/agentphone/packages/agentphone-packages.yml
  title: ''
  type: SDKs
  url: packages/agentphone-packages.yml
- group: agent
  href: https://artifacts.apis.io/agentphone/well-known/agentphone-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentphone-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentphone/well-known/agentphone-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/agentphone-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/agentphone/mcp/agentphone-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentphone-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agentphone/llms/agentphone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentphone-llms.txt
- group: design
  href: https://artifacts.apis.io/agentphone/conformance/agentphone-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentphone-conformance.yml
- group: design
  href: https://artifacts.apis.io/agentphone/errors/agentphone-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentphone-error-codes.yml
- group: design
  href: https://artifacts.apis.io/agentphone/lifecycle/agentphone-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentphone-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentphone/conventions/agentphone-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentphone-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentphone/conventions/agentphone-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agentphone-conventions.yml
- group: operate
  href: https://artifacts.apis.io/agentphone/rate-limits/agentphone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentphone-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/agentphone/sandbox/agentphone-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/agentphone-sandbox.yml
- group: design
  href: https://artifacts.apis.io/agentphone/data-model/agentphone-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentphone-data-model.yml
- group: docs
  href: https://artifacts.apis.io/agentphone/asyncapi/agentphone-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/agentphone-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/agentphone/asyncapi/agentphone-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/agentphone-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/agentphone/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.agentphone.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agentphone.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agentphone.ai/welcome
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgentPhone-AI
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/sbNJDZbYmn
- group: commercial
  title: ''
  type: Pricing
  url: https://agentphone.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://agentphone.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentphone.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentphone.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/agentphone/terms/agentphone-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentphone-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentphone/privacy/agentphone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentphone-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentphone/eligibility/agentphone-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentphone-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentphone/ai-preferences/agentphone-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentphone-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentphone/data-license/agentphone-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentphone-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agentphone-ai/skills
coverage:
  checked: '2026-12-07'
  detail: Domain agentphone.com does not resolve, indicating no public API surface.
  evidence:
  - status: DNS lookup failed
    url: https://agentphone.com
  reason: not-a-software-company
  state: none
created: '2026-07-17'
description: AgentPhone provides a comprehensive telephony infrastructure layer designed for AI agents and developers building conversational applications. Through a single RESTful API, it offers provisioning of real US and Canada phone numbers, voice calling, SMS, MMS, and iMessage capabilities, along with unified webhooks, automatic conversation threading, and real-time call transcription. The platform supports hosted LLM or webhook voice modes and handles 10DLC/A2P compliance out‑of‑the‑box. Official Python and TypeScript SDKs, as well as a published MCP server, enable agents to purchase numbers, initiate calls, and send messages using natural language commands. Founded in 2026 as a Y Combinator company, AgentPhone is used by teams at Google ADK, Replit, LangChain, Sim AI, Alchemy, and other leading AI platforms, positioning it as a core service for scalable, AI‑driven communications.
finops:
- has_sources: true
  method: derived
  name: AgentPhone Finops
  primary_unit: ''
  service_category: ''
  slug: agentphone-finops
  template: true
image: https://agentphone.ai/favicon.png?v=3
json_schemas:
- name: AgentListResponse
  property_count: 2
  slug: agentphone-agent-list-response
- name: AgentResponse
  property_count: 24
  slug: agentphone-agent-response
- name: AgentSignUpRequest
  property_count: 2
  slug: agentphone-agent-sign-up-request
- name: AgentUsageResponse
  property_count: 5
  slug: agentphone-agent-usage-response
- name: AgentVerifyRequest
  property_count: 3
  slug: agentphone-agent-verify-request
- name: AllTimeStatsResponse
  property_count: 4
  slug: agentphone-all-time-stats-response
- name: ConversationListResponse
  property_count: 3
  slug: agentphone-app-routes-agents-conversation-list-response
- name: ConversationListResponse
  property_count: 3
  slug: agentphone-app-routes-conversations-conversation-list-response
- name: AvailableNumberListResponse
  property_count: 2
  slug: agentphone-available-number-list-response
- name: CallListResponse
  property_count: 3
  slug: agentphone-call-list-response
- name: CallerNameResponse
  property_count: 7
  slug: agentphone-caller-name-response
- name: CallerNameWriteRequest
  property_count: 1
  slug: agentphone-caller-name-write-request
- name: CampaignStatusResponse
  property_count: 5
  slug: agentphone-campaign-status-response
- name: CheckVerificationResponse
  property_count: 2
  slug: agentphone-check-verification-response
- name: ContactCapabilitiesResponse
  property_count: 3
  slug: agentphone-contact-capabilities-response
- name: ContactCardResponse
  property_count: 4
  slug: agentphone-contact-card-response
- name: ContactCardWriteRequest
  property_count: 4
  slug: agentphone-contact-card-write-request
- name: ContactListResponse
  property_count: 3
  slug: agentphone-contact-list-response
- name: ContactResponse
  property_count: 7
  slug: agentphone-contact-response
- name: ConversationDetail
  property_count: 17
  slug: agentphone-conversation-detail
- name: CreateAgentRequest
  property_count: 21
  slug: agentphone-create-agent-request
- name: CreateContactRequest
  property_count: 4
  slug: agentphone-create-contact-request
- name: CreateNumberRequest
  property_count: 7
  slug: agentphone-create-number-request
- name: CreateOutboundCallRequest
  property_count: 11
  slug: agentphone-create-outbound-call-request
- name: CreateSubAccountRequest
  property_count: 1
  slug: agentphone-create-sub-account-request
- name: CreateWebCallRequest
  property_count: 3
  slug: agentphone-create-web-call-request
- name: DailyUsageResponse
  property_count: 3
  slug: agentphone-daily-usage-response
- name: LocationRefreshResponse
  property_count: 2
  slug: agentphone-location-refresh-response
- name: LocationResponse
  property_count: 5
  slug: agentphone-location-response
- name: MessageListResponse
  property_count: 2
  slug: agentphone-message-list-response
- name: MonthlyUsageResponse
  property_count: 3
  slug: agentphone-monthly-usage-response
- name: NumberUsageResponse
  property_count: 2
  slug: agentphone-number-usage-response
- name: PaginatedDeliveriesResponse
  property_count: 4
  slug: agentphone-paginated-deliveries-response
- name: PhoneNumberListResponse
  property_count: 3
  slug: agentphone-phone-number-list-response
- name: PhoneNumberResponse
  property_count: 15
  slug: agentphone-phone-number-response
- name: RegistrationDetailResponse
  property_count: 6
  slug: agentphone-registration-detail-response
- name: RegistrationRequest
  property_count: 32
  slug: agentphone-registration-request
- name: RegistrationResponse
  property_count: 5
  slug: agentphone-registration-response
- name: RegistrationUpdateRequest
  property_count: 29
  slug: agentphone-registration-update-request
- name: RegistrationUpdateResponse
  property_count: 5
  slug: agentphone-registration-update-response
- name: SendMessageRequest
  property_count: 15
  slug: agentphone-send-message-request
- name: SendMessageResponse
  property_count: 9
  slug: agentphone-send-message-response
- name: SendReactionRequest
  property_count: 1
  slug: agentphone-send-reaction-request
- name: SendReactionResponse
  property_count: 4
  slug: agentphone-send-reaction-response
- name: SendTypingResponse
  property_count: 3
  slug: agentphone-send-typing-response
- name: SendVerificationResponse
  property_count: 2
  slug: agentphone-send-verification-response
- name: SetBackgroundRequest
  property_count: 1
  slug: agentphone-set-background-request
- name: SetBackgroundResponse
  property_count: 6
  slug: agentphone-set-background-response
- name: SipTrunkDeleteResponse
  property_count: 2
  slug: agentphone-sip-trunk-delete-response
- name: SipTrunkListResponse
  property_count: 1
  slug: agentphone-sip-trunk-list-response
- name: SipTrunkResponse
  property_count: 14
  slug: agentphone-sip-trunk-response
- name: SubmitFeedbackRequest
  property_count: 5
  slug: agentphone-submit-feedback-request
- name: SubmitFeedbackResponse
  property_count: 3
  slug: agentphone-submit-feedback-response
- name: TestWebhookRequest
  property_count: 4
  slug: agentphone-test-webhook-request
- name: UpdateAgentRequest
  property_count: 21
  slug: agentphone-update-agent-request
- name: UpdateContactRequest
  property_count: 4
  slug: agentphone-update-contact-request
- name: UpdateConversationRequest
  property_count: 2
  slug: agentphone-update-conversation-request
- name: UpdateNumberRequest
  property_count: 2
  slug: agentphone-update-number-request
- name: UpdateSubAccountRequest
  property_count: 1
  slug: agentphone-update-sub-account-request
- name: UsageResponse
  property_count: 5
  slug: agentphone-usage-response
- name: WebhookCreateRequest
  property_count: 3
  slug: agentphone-webhook-create-request
- name: WebhookDeliveryResponse
  property_count: 12
  slug: agentphone-webhook-delivery-response
- name: WebhookDeliveryStatsResponse
  property_count: 7
  slug: agentphone-webhook-delivery-stats-response
- name: WebhookResponse
  property_count: 7
  slug: agentphone-webhook-response
- name: WhatsAppConnectRequest
  property_count: 5
  slug: agentphone-whats-app-connect-request
- name: WhatsAppNumberConnectRequest
  property_count: 2
  slug: agentphone-whats-app-number-connect-request
- name: WhatsAppTemplateCreateRequest
  property_count: 8
  slug: agentphone-whats-app-template-create-request
jsonld:
- class_count: 114
  name: Agentphone Context
  property_count: 295
  slug: agentphone-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 26 tools listed.
  name: AgentPhone MCP Server
  slug: agentphone
modified: '2026-10-06'
name: AgentPhone
nav: Providers
network: true
overview: 'AgentPhone publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Agent Webhooks API, Agents API, Calls API, and 17 more. Tagged areas include Company, Telephony, Phone Numbers, SMS, and Voice.


  The AgentPhone catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AgentPhone''s developer surface includes changelog, API reference, engineering blog, authentication, sandbox, documentation, getting-started guide, and 48 more developer resources.'
plans:
- name: AgentPhone Plans Pricing
  plan_count: 0
  slug: agentphone-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: AgentPhone Rate Limits
  slug: agentphone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: AgentPhone API Rules
  rule_count: 52
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 14
  slug: agentphone-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 20.4
      score: 21.0
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 59.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.98
  coverage:
    artifact_dirs: 45
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 76.7
    developer_ergonomics: 76.0
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/agentphone/agentphone-2026-07-25T195242.png
security:
- kind: authentication
  name: AgentPhone Authentication
  slug: agentphone-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: AgentPhone Domain Security
  slug: agentphone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AgentPhone Trust Center
  slug: agentphone-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: place-an-outbound-call-and-read-the-transcript
  slug: agentphone-place-call-and-get-transcript
  url: https://artifacts.apis.io/agentphone/skills/agentphone-place-call-and-get-transcript.md
- name: provision-a-number-and-send-an-sms
  slug: agentphone-provision-and-text
  url: https://artifacts.apis.io/agentphone/skills/agentphone-provision-and-text.md
- name: agentphone
  slug: agentphone-published-skill
  url: https://artifacts.apis.io/agentphone/skills/agentphone-published-skill.md
slug: agentphone
tags:
- Company
- Telephony
- Phone Numbers
- SMS
- Voice
- AI Agents
- Messaging
- Communications
- Webhook
- MCP
- I Message
website: https://www.agentphone.ai/
---
