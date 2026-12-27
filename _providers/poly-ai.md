---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 183
  human_in_the_loop: 0
  name: PolyAI Agentic Access
  operation_count: 312
  slug: poly-ai-agentic-access
  summary_line: 312 operations · 183 acting
api_count: 15
apis:
- baseURL: https://api.us.poly.ai
  baseurl_source: declared
  description: The alert-rules API from PolyAI, for alert-rules.
  name: PolyAI Alert Rules API
  slug: poly-ai-alert-rules-api
- baseURL: https://api.us.poly.ai
  baseurl_source: declared
  description: The alerts API from PolyAI, for alerts.
  name: PolyAI Alerts API
  slug: poly-ai-alerts-api
- baseURL: https://api.us-1.platform.polyai.app
  baseurl_source: declared
  description: The Chat API from PolyAI, for chat.
  name: PolyAI Chat API
  slug: poly-ai-chat-api
- baseURL: https://api.us-1.platform.polyai.app
  baseurl_source: declared
  description: The External Events API from PolyAI, for external events.
  name: PolyAI External Events API
  slug: poly-ai-external-events-api
- baseURL: https://api.us-1.platform.polyai.app
  baseurl_source: declared
  description: The Handoff State API from PolyAI, for handoff state.
  name: PolyAI Handoff State API
  slug: poly-ai-handoff-state-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Models API from PolyAI, for models.
  name: PolyAI Models API
  slug: poly-ai-models-api
- baseURL: https://api.us-1.platform.polyai.app
  baseurl_source: declared
  description: The Outbound Calling API from PolyAI, for outbound calling.
  name: PolyAI Outbound Calling API
  slug: poly-ai-outbound-calling-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: Read, dismiss and answer the recommendations Wren raises on a project.
  name: PolyAI Recommendations API
  slug: poly-ai-recommendations-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: An Extension binds a dialed number on a trunk to a PolyAI agent. When a call reaches a trunk, the dialed user part is matched against that trunk's extensions to pick the agent.
  name: PolyAI SIP Trunk Extensions API
  slug: poly-ai-sip-trunk-extensions-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: A SIP Trunk is a virtual connection between your telephony platform and PolyAI. It authenticates callers, accepts inbound calls, and holds the list of Extensions that map a dialed number to a PolyAI a
  name: PolyAI SIP Trunks API
  slug: poly-ai-sip-trunks-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Source Hub API from PolyAI, for source hub.
  name: PolyAI Source Hub API
  slug: poly-ai-source-hub-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: Run Wren from your own code.
  name: PolyAI Turns API
  slug: poly-ai-turns-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Webhook Endpoints API from PolyAI, for webhook endpoints.
  name: PolyAI Webhook Endpoints API
  slug: poly-ai-webhook-endpoints-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Agent Behavior API from PolyAI, for agent behavior.
  name: PolyAI Agent Behavior API
  slug: poly-ai-agent-behavior-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Agents API from PolyAI, for agents.
  name: PolyAI Agents API
  slug: poly-ai-agents-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Audio Cache API from PolyAI, for audio cache.
  name: PolyAI Audio Cache API
  slug: poly-ai-audio-cache-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Branches API from PolyAI, for branches.
  name: PolyAI Branches API
  slug: poly-ai-branches-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Builder Knowledge API from PolyAI, for builder knowledge.
  name: PolyAI Builder Knowledge API
  slug: poly-ai-builder-knowledge-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Connectors API from PolyAI, for connectors.
  name: PolyAI Connectors API
  slug: poly-ai-connectors-api
- baseURL: https://api.us.poly.ai
  baseurl_source: declared
  description: The Conversations API from PolyAI, for conversations.
  name: PolyAI Conversations API
  slug: poly-ai-conversations-api
- baseURL: https://api.us.poly.ai
  baseurl_source: declared
  description: The Debug Chat API from PolyAI, for debug chat.
  name: PolyAI Debug Chat API
  slug: poly-ai-debug-chat-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Deployments API from PolyAI, for deployments.
  name: PolyAI Deployments API
  slug: poly-ai-deployments-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Flows API from PolyAI, for flows.
  name: PolyAI Flows API
  slug: poly-ai-flows-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Functions API from PolyAI, for functions.
  name: PolyAI Functions API
  slug: poly-ai-functions-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Knowledge Base API from PolyAI, for knowledge base.
  name: PolyAI Knowledge Base API
  slug: poly-ai-knowledge-base-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The MCP Servers API from PolyAI, for mcp servers.
  name: PolyAI MCP Servers API
  slug: poly-ai-mcp-servers-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Outbound Calls API from PolyAI, for outbound calls.
  name: PolyAI Outbound Calls API
  slug: poly-ai-outbound-calls-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Phone Numbers API from PolyAI, for phone numbers.
  name: PolyAI Phone Numbers API
  slug: poly-ai-phone-numbers-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Real-Time Configs API from PolyAI, for real-time configs.
  name: PolyAI Real-Time Configs API
  slug: poly-ai-real-time-configs-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Secrets API from PolyAI, for secrets.
  name: PolyAI Secrets API
  slug: poly-ai-secrets-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Testing API from PolyAI, for testing.
  name: PolyAI Testing API
  slug: poly-ai-testing-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Variants API from PolyAI, for variants.
  name: PolyAI Variants API
  slug: poly-ai-variants-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Voice Library API from PolyAI, for voice library.
  name: PolyAI Voice Library API
  slug: poly-ai-voice-library-api
- baseURL: https://api.studio.poly.ai
  baseurl_source: declared
  description: The Voices API from PolyAI, for voices.
  name: PolyAI Voices API
  slug: poly-ai-voices-api
artifact_total: 95
common:
- group: agent
  href: https://artifacts.apis.io/poly-ai/agentic-access/poly-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/poly-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/poly-ai/rate-limits/poly-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/poly-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/poly-ai/plans/poly-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/poly-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/poly-ai/rules/poly-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/poly-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/poly-ai/json-ld/poly-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/poly-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/poly-ai/vocabulary/poly-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/poly-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/poly-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/poly-ai/data-model/poly-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/poly-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/poly-ai/cli/poly-ai-cli.yml
  title: ''
  type: CLI
  url: cli/poly-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/poly-ai/changelog/poly-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/poly-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/poly-ai/conventions/poly-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/poly-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/poly-ai/sandbox/poly-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/poly-ai-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://poly.ai/security
- group: design
  href: https://artifacts.apis.io/poly-ai/lifecycle/poly-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/poly-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/poly-ai/errors/poly-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/poly-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/poly-ai/errors/poly-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/poly-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/poly-ai/conformance/poly-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/poly-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/poly-ai/overlays/poly-ai-agents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/poly-ai-agents-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/poly-ai/llms/poly-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poly-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/poly-ai/a2a/poly-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/poly-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/poly-ai/mcp/poly-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/poly-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/poly-ai/mcp/poly-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/poly-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/poly-ai/well-known/poly-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/poly-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/poly-ai/hosts/poly-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/poly-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/poly-ai/integrations/poly-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/poly-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/poly-ai/vendors/poly-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/poly-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/poly-ai/packages/poly-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/poly-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/poly-ai/packages/poly-ai-packages.yml
  title: ''
  type: Packages
  url: packages/poly-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/poly-ai/authentication/poly-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/poly-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/poly-ai/security/poly-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/poly-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/poly-ai/security/poly-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poly-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://poly.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://poly.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.poly.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.poly.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.poly.ai/get-started/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.poly.ai/releases/overview
- group: agent
  title: ''
  type: MCP
  url: https://docs.poly.ai/mcp/builder/introduction
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.poly.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://poly.ai/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://poly.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://studio.poly.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/polyai
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/wvyMKEpjkX
- group: operate
  title: ''
  type: Contact
  url: https://poly.ai/contact
- group: auth
  title: ''
  type: Security
  url: https://poly.ai/security
- group: auth
  title: ''
  type: TrustCenterPage
  url: https://trust.poly.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://poly.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://poly.ai/privacy-policy
created: '2026-12-24'
description: 'PolyAI (PolyAI Ltd.) builds enterprise voice AI: dialog agents running on PolyAI''s own models that answer customer calls, act in back-office systems and improve with every conversation. Developers build and operate agents through Dialog Studio, the PolyAI APIs, the Agent Development Kit (ADK) and the poly CLI, mobile SDKs for iOS and Android, and authenticated MCP servers: Builder MCP for building, testing and publishing agents from an IDE or MCP client, and Data MCP for querying conversation transcripts, metrics and analytics. This record was first surfaced through the MCP registry as PolyAI Builder MCP.'
image: https://poly.ai/og/polyai.jpg
json_schemas:
- name: ActiveAlertsListResponse
  property_count: 1
  slug: poly-ai-active-alerts-list-response
- name: AgentConversationsResponse
  property_count: 4
  slug: poly-ai-agent-conversations-response
- name: AlertRuleCreateRequest
  property_count: 7
  slug: poly-ai-alert-rule-create-request
- name: AlertRuleListResponse
  property_count: 1
  slug: poly-ai-alert-rule-list-response
- name: AlertRuleResponse
  property_count: 14
  slug: poly-ai-alert-rule-response
- name: AlertRuleUpdateRequest
  property_count: 7
  slug: poly-ai-alert-rule-update-request
- name: AnswerRecommendationBody
  property_count: 2
  slug: poly-ai-answer-recommendation-body
- name: BranchLlmModelResponse
  property_count: 0
  slug: poly-ai-branch-llm-model-response
- name: CallStatusResponse
  property_count: 4
  slug: poly-ai-call-status-response
- name: CloseChatRequest
  property_count: 1
  slug: poly-ai-close-chat-request
- name: CloseChatResponse
  property_count: 1
  slug: poly-ai-close-chat-response
- name: ConversationDetailResponse
  property_count: 31
  slug: poly-ai-conversation-detail-response
- name: Conversation
  property_count: 22
  slug: poly-ai-conversation
- name: CreateChatRequest
  property_count: 5
  slug: poly-ai-create-chat-request
- name: CreateChatResponse
  property_count: 2
  slug: poly-ai-create-chat-response
- name: CreateDebugChatBody
  property_count: 7
  slug: poly-ai-create-debug-chat-body
- name: CreateFlowPublicBody
  property_count: 5
  slug: poly-ai-create-flow-public-body
- name: CreateFlowPublicResponse
  property_count: 6
  slug: poly-ai-create-flow-public-response
- name: CreateSipTrunkRequest
  property_count: 6
  slug: poly-ai-create-sip-trunk-request
- name: CreateWebhookEndpointRequest
  property_count: 6
  slug: poly-ai-create-webhook-endpoint-request
- name: DebugChatResponse
  property_count: 6
  slug: poly-ai-debug-chat-response
- name: DismissRecommendationBody
  property_count: 4
  slug: poly-ai-dismiss-recommendation-body
- name: DismissRecommendationResponse
  property_count: 19
  slug: poly-ai-dismiss-recommendation-response
- name: Extension
  property_count: 4
  slug: poly-ai-extension
- name: GetBranchLlmModelsResponse
  property_count: 0
  slug: poly-ai-get-branch-llm-models-response
- name: GetConversationsResponse
  property_count: 3
  slug: poly-ai-get-conversations-response
- name: GetSourceResponse
  property_count: 21
  slug: poly-ai-get-source-response
- name: HandoffState
  property_count: 3
  slug: poly-ai-handoff-state
- name: Answer a question
  property_count: 5
  slug: poly-ai-input-response-turn
- name: ListFlowsPublicResponse
  property_count: 0
  slug: poly-ai-list-flows-public-response
- name: ListRecommendationsResponse
  property_count: 2
  slug: poly-ai-list-recommendations-response
- name: ListTestCasesPublicResponse
  property_count: 2
  slug: poly-ai-list-test-cases-public-response
- name: OutboundCallRequest
  property_count: 5
  slug: poly-ai-outbound-call-request
- name: RecommendationDetail
  property_count: 18
  slug: poly-ai-recommendation-detail
- name: RespondChatRequest
  property_count: 2
  slug: poly-ai-respond-chat-request
- name: RespondChatResponse
  property_count: 4
  slug: poly-ai-respond-chat-response
- name: RespondDebugChatBody
  property_count: 5
  slug: poly-ai-respond-debug-chat-body
- name: RotateSigningSecretResponse
  property_count: 1
  slug: poly-ai-rotate-signing-secret-response
- name: SipTrunk
  property_count: 10
  slug: poly-ai-sip-trunk
- name: TestCasePublicResponse
  property_count: 17
  slug: poly-ai-test-case-public-response
- name: UpdateFlowPublicBody
  property_count: 5
  slug: poly-ai-update-flow-public-body
- name: UpdateSipTrunkRequest
  property_count: 6
  slug: poly-ai-update-sip-trunk-request
- name: UpdateWebhookEndpointRequest
  property_count: 6
  slug: poly-ai-update-webhook-endpoint-request
- name: WebhookEndpointCreateResponse
  property_count: 10
  slug: poly-ai-webhook-endpoint-create-response
- name: WebhookEndpointListResponse
  property_count: 1
  slug: poly-ai-webhook-endpoint-list-response
- name: WebhookEndpoint
  property_count: 9
  slug: poly-ai-webhook-endpoint
jsonld:
- class_count: 120
  name: Poly Ai Context
  property_count: 168
  slug: poly-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.us.poly.ai over streamable HTTP requiring an API key; 137 tools listed.
  name: PolyAI Builder MCP
  slug: polyai-builder-mcp
modified: '2026-12-24'
name: PolyAI
nav: Providers
network: true
overview: 'PolyAI publishes 15 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Alert Rules API, Alerts API, Chat API, and 31 more. Tagged areas include Company, Voice AI, Conversational AI, Contact Center, and AI Agents.


  The PolyAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PolyAI''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 42 more developer resources.'
plans:
- name: PolyAI Plans Pricing
  plan_count: 6
  slug: poly-ai-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 7
  name: PolyAI Rate Limits
  slug: poly-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: PolyAI API Rules
  rule_count: 58
  severity_counts:
    error: 32
    hint: 0
    info: 5
    warn: 21
  slug: poly-ai-rules
score:
  band: exemplar
  composite: 74.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 17.9
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 70.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.25
  coverage:
    artifact_dirs: 31
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 80.0
    developer_ergonomics: 80.8
    discoverability: 80.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 94.1
      total: 34
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: PolyAI Authentication
  slug: poly-ai-authentication
  summary_line: apiKey/http · 7 schemes
- kind: domain-security
  name: PolyAI Domain Security
  slug: poly-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PolyAI Trust Center
  slug: poly-ai-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 6
skills:
- name: manage-alert-rules
  slug: poly-ai-manage-alert-rules
  url: https://artifacts.apis.io/poly-ai/skills/poly-ai-manage-alert-rules.md
- name: manage-webhook-endpoints
  slug: poly-ai-manage-webhook-endpoints
  url: https://artifacts.apis.io/poly-ai/skills/poly-ai-manage-webhook-endpoints.md
- name: place-outbound-call
  slug: poly-ai-place-outbound-call
  url: https://artifacts.apis.io/poly-ai/skills/poly-ai-place-outbound-call.md
- name: provision-sip-trunk
  slug: poly-ai-provision-sip-trunk
  url: https://artifacts.apis.io/poly-ai/skills/poly-ai-provision-sip-trunk.md
- name: run-chat-session
  slug: poly-ai-run-chat-session
  url: https://artifacts.apis.io/poly-ai/skills/poly-ai-run-chat-session.md
- name: triage-wren-recommendations
  slug: poly-ai-triage-wren-recommendations
  url: https://artifacts.apis.io/poly-ai/skills/poly-ai-triage-wren-recommendations.md
slug: poly-ai
tags:
- Company
- Voice AI
- Conversational AI
- Contact Center
- AI Agents
- MCP
- Customer Service
website: https://poly.ai/
---
