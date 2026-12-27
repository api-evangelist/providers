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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 59
  human_in_the_loop: 14
  name: ForeverLearning AI Agentic Access
  operation_count: 113
  slug: foreverlearning-ai-agentic-access
  summary_line: 113 operations · 59 acting · 14 human-in-the-loop
api_count: 5
apis:
- baseURL: https://developers-api.foreverlearning.ai
  baseurl_source: declared
  description: The API-key runtime API from ForeverLearning AI, for api-key runtime.
  name: ForeverLearning AI API-key runtime API
  slug: foreverlearning-ai-api-key-runtime-api
- baseURL: https://developers-api.foreverlearning.ai
  baseurl_source: declared
  description: Send your app's events; we turn them into memory.
  name: ForeverLearning AI Attention API
  slug: foreverlearning-ai-attention-api
- baseURL: https://developers-api.foreverlearning.ai
  baseurl_source: declared
  description: The Chat API from ForeverLearning AI, for chat.
  name: ForeverLearning AI Chat API
  slug: foreverlearning-ai-chat-api
- baseURL: https://developers-api.foreverlearning.ai
  baseurl_source: declared
  description: The Console runtime API from ForeverLearning AI, for console runtime.
  name: ForeverLearning AI Console runtime API
  slug: foreverlearning-ai-console-runtime-api
- baseURL: https://developers-api.foreverlearning.ai
  baseurl_source: declared
  description: The Conversation API from ForeverLearning AI, for conversation.
  name: ForeverLearning AI Conversation API
  slug: foreverlearning-ai-conversation-api
- baseURL: https://developers-api.foreverlearning.ai
  baseurl_source: declared
  description: No more sessions. Memory that is safe to keep.
  name: ForeverLearning AI Memory API
  slug: foreverlearning-ai-memory-api
- baseURL: https://developers-api.foreverlearning.ai
  baseurl_source: declared
  description: The Quest API from ForeverLearning AI, for quest.
  name: ForeverLearning AI Quest API
  slug: foreverlearning-ai-quest-api
- baseURL: https://developers-api.foreverlearning.ai
  baseurl_source: declared
  description: Safety that remembers. Reads the conversation, not just the message.
  name: ForeverLearning AI Safety API
  slug: foreverlearning-ai-safety-api
- baseURL: https://developers-api.foreverlearning.ai
  baseurl_source: declared
  description: The Sessions API from ForeverLearning AI, for sessions.
  name: ForeverLearning AI Sessions API
  slug: foreverlearning-ai-sessions-api
- baseURL: https://developers-api.foreverlearning.ai
  baseurl_source: declared
  description: The Data API from ForeverLearning AI, for data.
  name: ForeverLearning AI Data API
  slug: foreverlearning-ai-data-api
artifact_total: 33
asyncapis:
- description: ''
  name: Foreverlearning Ai Webhooks
  slug: foreverlearning-ai-webhooks
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://developers.foreverlearning.ai/mcp/learn
- group: agent
  title: ''
  type: MCPServer
  url: https://developers.foreverlearning.ai/mcp/conversations
- group: agent
  title: ''
  type: MCPServer
  url: https://developers.foreverlearning.ai/mcp/safety
- group: agent
  title: ''
  type: MCPServer
  url: https://developers.foreverlearning.ai/mcp/memory
- group: build
  href: https://artifacts.apis.io/foreverlearning-ai/integrations/foreverlearning-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/foreverlearning-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/foreverlearning-ai/agentic-access/foreverlearning-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/foreverlearning-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/foreverlearning-ai/rate-limits/foreverlearning-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/foreverlearning-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/foreverlearning-ai/plans/foreverlearning-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foreverlearning-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/foreverlearning-ai/rules/foreverlearning-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/foreverlearning-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/foreverlearning-ai/vocabulary/foreverlearning-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/foreverlearning-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/foreverlearning-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/foreverlearning-ai/asyncapi/foreverlearning-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/foreverlearning-ai-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/foreverlearning-ai/changelog/foreverlearning-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/foreverlearning-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/foreverlearning-ai/conventions/foreverlearning-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/foreverlearning-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/foreverlearning-ai/conventions/foreverlearning-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/foreverlearning-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://developers.foreverlearning.ai/security/
- group: auth
  href: https://artifacts.apis.io/foreverlearning-ai/security/foreverlearning-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/foreverlearning-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/foreverlearning-ai/lifecycle/foreverlearning-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/foreverlearning-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/foreverlearning-ai/errors/foreverlearning-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/foreverlearning-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/foreverlearning-ai/errors/foreverlearning-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/foreverlearning-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/foreverlearning-ai/conformance/foreverlearning-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foreverlearning-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foreverlearning-ai/llms/foreverlearning-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foreverlearning-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/foreverlearning-ai/mcp/foreverlearning-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/foreverlearning-ai-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/foreverlearning-ai/hosts/foreverlearning-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/foreverlearning-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/foreverlearning-ai/vendors/foreverlearning-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/foreverlearning-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/foreverlearning-ai/packages/foreverlearning-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/foreverlearning-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/foreverlearning-ai/packages/foreverlearning-ai-packages.yml
  title: ''
  type: Packages
  url: packages/foreverlearning-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://developers.foreverlearning.ai/status
- group: auth
  href: https://artifacts.apis.io/foreverlearning-ai/authentication/foreverlearning-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/foreverlearning-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/foreverlearning-ai/security/foreverlearning-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foreverlearning-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foreverlearning.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.foreverlearning.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.foreverlearning.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.foreverlearning.ai/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.foreverlearning.ai/build/1.md
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.foreverlearning.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.foreverlearning.ai/changelog
- group: start
  title: ''
  type: Console
  url: https://developers.foreverlearning.ai/console/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/foreverlearning-engineering
- group: company
  title: ''
  type: Blog
  url: https://foreverlearning.ai/articles/
- group: company
  title: ''
  type: Newsroom
  url: https://foreverlearning.ai/press/
- group: operate
  title: ''
  type: Contact
  url: https://foreverlearning.ai/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foreverlearning.ai/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foreverlearning.ai/legal/privacy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://developers.foreverlearning.ai/llms.txt
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@foreverlearningai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/109222694/
- group: other
  title: ''
  type: DataResidency
  url: https://developers.foreverlearning.ai/security/
created: '2026-12-24'
description: 'ForeverLearning AI builds the Cognitive Operating System, an operating layer for AI that works with people, and exposes it to developers as four pay-per-turn APIs: Learn (tutoring turns with Guided, Feedback, Explain and Diagnostic help, photos of learner work and saved learning records), Conversations (authored practice rooms with characters, a Coach, replay, debrief and optional audio), Safety (per-turn risk readings, session and user reads, crisis resources and signed webhooks) and Memory (context assembly, recorded turns, profiles and app events). Each API publishes an OpenAPI 3.1 contract and a no-auth documentation MCP server.'
image: https://foreverlearning.ai/media/corporate/hero-family-social.png
json_schemas:
- name: CoreTelemetrySchemaRequest
  property_count: 0
  slug: foreverlearning-ai-core-telemetry-schema-request
- name: CoreWebhookFilterChanged
  property_count: 0
  slug: foreverlearning-ai-core-webhook-filter-changed
- name: CoreWebhookFilterRequest
  property_count: 0
  slug: foreverlearning-ai-core-webhook-filter-request
- name: MemorySandboxDeleteRequest
  property_count: 0
  slug: foreverlearning-ai-memory-sandbox-delete-request
- name: ReportingSafetyEventReviewRequest
  property_count: 0
  slug: foreverlearning-ai-reporting-safety-event-review-request
- name: ReportingSafetyEventReview
  property_count: 0
  slug: foreverlearning-ai-reporting-safety-event-review
layout: provider
mcp_servers:
- description: ''
  name: ForeverLearning AI MCP Server
  slug: learn
- description: ''
  name: ForeverLearning AI MCP Server
  slug: conversations
- description: ''
  name: ForeverLearning AI MCP Server
  slug: safety
- description: ''
  name: ForeverLearning AI MCP Server
  slug: memory
modified: '2026-12-24'
name: ForeverLearning AI
nav: Providers
network: true
overview: 'ForeverLearning AI publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including API-key runtime API, Attention API, Chat API, and 7 more. Tagged areas include Company, Artificial Intelligence, Education, Tutoring, and Conversational AI.


  The ForeverLearning AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ForeverLearning AI''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, developer console, and 41 more developer resources.'
plans:
- name: ForeverLearning AI Plans Pricing
  plan_count: 5
  slug: foreverlearning-ai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 7
  name: ForeverLearning AI Rate Limits
  slug: foreverlearning-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: ForeverLearning AI API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 5
  slug: foreverlearning-ai-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 18.4
      score: 31.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.24
  coverage:
    artifact_dirs: 26
    catalog_earned: 78.8
    catalog_earned_first_party: 24.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 65.6
    developer_ergonomics: 66.9
    discoverability: 81.7
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 80.0
      derived: 0
      marker_coverage: 60.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 31.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ForeverLearning AI Authentication
  slug: foreverlearning-ai-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: ForeverLearning AI Domain Security
  slug: foreverlearning-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ForeverLearning AI Vulnerability Disclosure
  slug: foreverlearning-ai-vulnerability-disclosure
  summary_line: contact published
skill_count: 5
skills:
- name: conversation-practice-room
  slug: foreverlearning-ai-conversation-practice-room
  url: https://artifacts.apis.io/foreverlearning-ai/skills/foreverlearning-ai-conversation-practice-room.md
- name: export-and-erase-end-user
  slug: foreverlearning-ai-export-and-erase-end-user
  url: https://artifacts.apis.io/foreverlearning-ai/skills/foreverlearning-ai-export-and-erase-end-user.md
- name: learn-tutoring-session
  slug: foreverlearning-ai-learn-tutoring-session
  url: https://artifacts.apis.io/foreverlearning-ai/skills/foreverlearning-ai-learn-tutoring-session.md
- name: memory-context-loop
  slug: foreverlearning-ai-memory-context-loop
  url: https://artifacts.apis.io/foreverlearning-ai/skills/foreverlearning-ai-memory-context-loop.md
- name: safety-turn-check
  slug: foreverlearning-ai-safety-turn-check
  url: https://artifacts.apis.io/foreverlearning-ai/skills/foreverlearning-ai-safety-turn-check.md
slug: foreverlearning-ai
tags:
- Company
- Artificial Intelligence
- Education
- Tutoring
- Conversational AI
- AI Safety
- Memory
- MCP
- Learning
website: https://foreverlearning.ai/
---
