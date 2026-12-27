---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 46.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.chatley.ai
  baseurl_source: declared
  description: The Chatley Developer API lets you create chat sessions with your Chatley agents and send them messages from your own application (POST /api/developer/chat/sessions, POST /api/developer/chat/messages)
  name: Chatley Developer API
  slug: developer-api
- description: Remote MCP server that lets Claude, Cursor, ChatGPT or any MCP client manage Chatley AI voice agents, read calls and transcripts, and work with knowledge bases, contacts and campaigns; clients connect
  name: Chatley MCP Server
  slug: mcp-server
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/chatley-ai/rate-limits/chatley-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chatley-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chatley-ai/plans/chatley-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chatley-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chatley-ai/rules/chatley-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/chatley-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/chatley-ai/json-ld/chatley-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chatley-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/chatley-ai/vocabulary/chatley-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chatley-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chatley-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chatley-ai/data-model/chatley-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chatley-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/chatley-ai/changelog/chatley-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chatley-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/chatley-ai/conventions/chatley-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chatley-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chatley-ai/authentication/chatley-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chatley-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chatley-ai/scopes/chatley-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chatley-ai-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.chatley.ai/mcp/whats-new
- group: design
  href: https://artifacts.apis.io/chatley-ai/lifecycle/chatley-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chatley-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chatley-ai/errors/chatley-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/chatley-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/chatley-ai/errors/chatley-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chatley-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chatley-ai/conformance/chatley-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chatley-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/chatley-ai/overlays/chatley-ai-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chatley-ai-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chatley-ai/llms/chatley-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chatley-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/chatley-ai/mcp/chatley-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/chatley-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chatley-ai/well-known/chatley-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chatley-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/chatley-ai/hosts/chatley-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chatley-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/chatley-ai/integrations/chatley-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chatley-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chatley-ai/vendors/chatley-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chatley-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/chatley-ai/security/chatley-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chatley-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chatley.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chatley.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.chatley.ai/developer-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.chatley.ai/getting-started
- group: agent
  title: ''
  type: MCPServer
  url: https://docs.chatley.ai/mcp
- group: company
  title: ''
  type: Partners
  url: https://docs.chatley.ai/partner/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://chatley.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.chatley.ai/blogs
- group: operate
  title: ''
  type: Support
  url: https://chatley.ai/contact-us
- group: company
  title: ''
  type: About
  url: https://chatley.ai/about-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chatley.ai
- group: auth
  title: ''
  type: TrustCenter
  url: https://chatley.ai/trust-portal
- group: start
  title: ''
  type: SignUp
  url: https://app.chatley.ai/register
- group: start
  title: ''
  type: Login
  url: https://app.chatley.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chatley.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chatley.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chatley-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chatley-ai
- group: other
  title: ''
  type: X
  url: https://x.com/Chatley_ai
- group: commercial
  href: https://artifacts.apis.io/chatley-ai/terms/chatley-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chatley-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chatley-ai/privacy/chatley-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chatley-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chatley-ai/compliance/chatley-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/chatley-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/chatley-ai/eligibility/chatley-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chatley-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chatley-ai/ai-preferences/chatley-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chatley-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chatley-ai/data-license/chatley-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chatley-ai-data-license.yml
created: '2026-11-03'
description: Chatley AI (Chatley AI, Inc., Miami, FL) is an AI agent platform whose voice agents answer customer calls, book appointments, qualify and capture leads, and follow up across voice, SMS/text, chat and email 24/7, with a white-label platform for agencies and MSPs. Developers can use the Chatley Developer API (Bearer API keys) to create chat sessions and send messages to their agents, receive lead events via webhooks and Zapier, and connect Claude, Cursor, ChatGPT or other MCP clients to the Chatley MCP Server to manage agents, calls and knowledge bases.
image: https://chatley.ai/assets/svg/chatley-logo.svg
json_schemas:
- name: PostApiDeveloperChatMessagesRequest
  property_count: 3
  slug: chatley-ai-post-api-developer-chat-messages-request
- name: PostApiDeveloperChatMessagesResponse
  property_count: 2
  slug: chatley-ai-post-api-developer-chat-messages-response
- name: PostApiDeveloperChatSessionsRequest
  property_count: 1
  slug: chatley-ai-post-api-developer-chat-sessions-request
- name: PostApiDeveloperChatSessionsResponse
  property_count: 2
  slug: chatley-ai-post-api-developer-chat-sessions-response
jsonld:
- class_count: 4
  name: Chatley Ai Context
  property_count: 5
  slug: chatley-ai-context
layout: provider
mcp_servers:
- description: ''
  name: Chatley AI MCP Server
  slug: mcp
modified: '2026-11-03'
name: Chatley AI
nav: Providers
network: true
overview: 'Chatley AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Chatley Developer API, and 1 more. Tagged areas include Company, Artificial Intelligence, Voice Agents, Conversational AI, and AI Receptionist.


  The Chatley AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Chatley AI''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 42 more developer resources.'
plans:
- name: Chatley AI Plans Pricing
  plan_count: 5
  slug: chatley-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: Chatley AI Rate Limits
  slug: chatley-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Chatley AI API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: chatley-ai-rules
scopes:
- name: Chatley AI Scopes
  scope_count: 2
  slug: chatley-ai-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 20.4
      score: 27.2
      weight: 0.15
    base: 51.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.68
  coverage:
    artifact_dirs: 37
    catalog_earned: 76.8
    catalog_earned_first_party: 20.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.7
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
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chatley-ai/chatley-ai-2026-12-08T195841.png
security:
- kind: authentication
  name: Chatley AI Authentication
  slug: chatley-ai-authentication
  summary_line: http-bearer/oauth2 · 2 schemes
- kind: domain-security
  name: Chatley AI Domain Security
  slug: chatley-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: chat-with-chatley-agent
  slug: chatley-ai-chat-with-chatley-agent
  url: https://artifacts.apis.io/chatley-ai/skills/chatley-ai-chat-with-chatley-agent.md
slug: chatley-ai
tags:
- Company
- Artificial Intelligence
- Voice Agents
- Conversational AI
- AI Receptionist
- Telephony
- SMS
- White Label
- MCP
- Lead Generation
website: https://chatley.ai/
---
