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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: ZenZap Agentic Access
  operation_count: 28
  slug: zenzap-agentic-access
  summary_line: 28 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.zenzap.co
  baseurl_source: declared
  description: Endpoints for AI agents to programmatically set up Zenzap organizations. Use `POST /v2/agentic/organization/create` to create an organization, install a bot, and invite a human user in a single reques
  name: ZenZap Agentic API
  slug: zenzap-agentic-api
- baseURL: https://api.zenzap.co
  baseurl_source: declared
  description: 'Long polling allows your integration to fetch outbound events instead of receiving webhooks. Use `GET /v2/updates` with: - `offset`: value returned as `nextOffset` from the previous response - `limit`'
  name: ZenZap Long Polling API
  slug: zenzap-long-polling-api
- baseURL: https://api.zenzap.co
  baseurl_source: declared
  description: Operations for retrieving organization members
  name: ZenZap Members API
  slug: zenzap-members-api
- baseURL: https://api.zenzap.co
  baseurl_source: declared
  description: Operations for sending messages
  name: ZenZap Messages API
  slug: zenzap-messages-api
- baseURL: https://api.zenzap.co
  baseurl_source: declared
  description: Operations for creating polls, recording votes, and retracting votes. Polls are posted as messages in a topic. When you create a poll, each option is assigned a server-generated 6-character ID — use t
  name: ZenZap Polls API
  slug: zenzap-polls-api
- baseURL: https://api.zenzap.co
  baseurl_source: declared
  description: Operations for managing tasks
  name: ZenZap Tasks API
  slug: zenzap-tasks-api
- baseURL: https://api.zenzap.co
  baseurl_source: declared
  description: Operations for managing topics (group chats/channels/conversations)
  name: ZenZap Topics (group chats/channels/conversations) API
  slug: zenzap-topics-group-chats-channels-conversations-api
- baseURL: https://api.zenzap.co
  baseurl_source: declared
  description: 'OAuth 2.0 `client_credentials` grant. Used by API-key bots that were created with `credentialType: oauth` to mint short-lived bearer access tokens. **In a nutshell:** 1. Get a `clientId` and `clientSe'
  name: ZenZap O Auth API
  slug: zenzap-oauth-api
artifact_total: 30
asyncapis:
- description: ''
  name: Zenzap Webhooks
  slug: zenzap-webhooks
collections:
- collection_type: open
  name: Zenzap External Integration Agentic API
  slug: open-zenzap-agentic-api
- collection_type: open
  name: Zenzap External Integration Agentic Long Polling API
  slug: open-zenzap-long-polling-api
- collection_type: open
  name: Zenzap External Integration Agentic Members API
  slug: open-zenzap-members-api
- collection_type: open
  name: Zenzap External Integration Agentic Messages API
  slug: open-zenzap-messages-api
- collection_type: open
  name: Zenzap External Integration Agentic OAuth API
  slug: open-zenzap-oauth-api
- collection_type: open
  name: Zenzap External Integration Agentic Polls API
  slug: open-zenzap-polls-api
- collection_type: open
  name: Zenzap External Integration Agentic Tasks API
  slug: open-zenzap-tasks-api
- collection_type: open
  name: Zenzap External Integration Agentic Topics (group chats/channels/conversations) API
  slug: open-zenzap-topics-group-chats-channels-conversations-api
common:
- group: other
  href: https://artifacts.apis.io/zenzap/capabilities/zenzap-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/zenzap-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/zenzap/plans/zenzap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zenzap-plans-pricing.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.zenzap.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zenzap.co/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zenzap.co/api-reference/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zenzap.co/api-reference/getting-started
- group: start
  title: ''
  type: Quickstart
  url: https://docs.zenzap.co/quickstart
- group: operate
  title: ''
  type: Support
  url: https://knowledge.zenzap.co/
- group: company
  title: ''
  type: Blog
  url: https://www.zenzap.co/blog-posts
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zenzap.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://onelink-invites.zenzap.co/7Aqe/7f0o4ql4
- group: start
  title: ''
  type: Login
  url: https://app.zenzap.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zenzap.co/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zenzap.co/privacy-policy
- group: auth
  href: https://artifacts.apis.io/zenzap/authentication/zenzap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zenzap-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zenzap/scopes/zenzap-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zenzap-scopes.yml
- group: agent
  href: https://artifacts.apis.io/zenzap/agentic-access/zenzap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zenzap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zenzap/security/zenzap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenzap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zenzap/security/zenzap-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zenzap-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.zenzap.co/trust-center
- group: design
  href: https://artifacts.apis.io/zenzap/conformance/zenzap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zenzap-conformance.yml
- group: design
  href: https://artifacts.apis.io/zenzap/errors/zenzap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zenzap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zenzap/lifecycle/zenzap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zenzap-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zenzap/conventions/zenzap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zenzap-conventions.yml
- group: design
  href: https://artifacts.apis.io/zenzap/conventions/zenzap-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zenzap-conventions.yml
- group: design
  href: https://artifacts.apis.io/zenzap/data-model/zenzap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zenzap-data-model.yml
- group: agent
  href: https://artifacts.apis.io/zenzap/mcp/zenzap-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zenzap-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zenzap/llms/zenzap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zenzap-llms.txt
- group: other
  href: https://artifacts.apis.io/zenzap/overlays/zenzap-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zenzap-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/zenzap/asyncapi/zenzap-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zenzap-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/zenzap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.zenzap.co/
- group: commercial
  href: https://artifacts.apis.io/zenzap/terms/zenzap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zenzap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zenzap/privacy/zenzap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zenzap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zenzap/eligibility/zenzap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zenzap-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zenzap/ai-preferences/zenzap-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zenzap-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zenzap/data-license/zenzap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zenzap-data-license.yml
created: '2026-07-17'
description: 'Zenzap is an AI-native work communication platform — "Work Chat Built for the AI Era" — used by teams in healthcare, hospitality, construction, food service, retail, franchise, manufacturing, and non-profit operations. It organizes work into topics (group chats / channels / conversations) carrying messages, tasks, polls, reactions, and file attachments, with HIPAA and SOC 2 compliance, SAML SSO, and SCIM provisioning for enterprises. The Zenzap External Integration API (v2) lets external applications and AI agents act as bots: create topics, send and manage messages, run tasks and polls, manage members, and receive events by webhook or long polling. Backed by Bessemer Venture Partners.'
finops:
- has_sources: true
  method: derived
  name: ZenZap Finops
  primary_unit: workspace
  service_category: ''
  slug: zenzap-finops
  template: false
image: https://cdn.prod.website-files.com/6559c53afcb17d5a5995bfc0/683d76d5c705aada2bab4c9e_Open%20graph%20visual.png
layout: provider
modified: '2026-07-21'
name: ZenZap
nav: Providers
network: true
overview: 'ZenZap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agentic API, Long Polling API, Members API, and 5 more. Tagged areas include Company, Artificial Intelligence, Messaging, Team Communication, and Collaboration.


  The ZenZap catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ZenZap''s developer surface includes documentation, API reference, getting-started guide, quickstart, support, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: ZenZap Plans Pricing
  plan_count: 4
  slug: zenzap-plans-pricing
- name: ZenZap Price Estimates
  plan_count: 0
  slug: zenzap-price-estimates
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: ZenZap API Rules
  rule_count: 68
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 8
  slug: zenzap-rules
scopes:
- name: ZenZap Scopes
  scope_count: 12
  slug: zenzap-scopes
  summary_line: 12 scopes · clientCredentials
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 57.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.49
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 18.2
    contract_quality: 62.8
    developer_ergonomics: 58.9
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/zenzap/zenzap-2026-08-17T083047.png
security:
- kind: authentication
  name: ZenZap Authentication
  slug: zenzap-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: ZenZap Domain Security
  slug: zenzap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ZenZap Trust Center
  slug: zenzap-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 4
skills:
- name: Build an event-driven bot with long polling
  slug: zenzap-event-bot
- name: Create and track tasks in a topic
  slug: zenzap-manage-tasks
- name: Create a topic and post a message
  slug: zenzap-post-to-topic
- name: Run a poll and collect votes
  slug: zenzap-run-poll
slug: zenzap
tags:
- Company
- Artificial Intelligence
- Messaging
- Team Communication
- Collaboration
- Chat
- Bots
- Webhook
- Productivity
- Task
website: https://www.zenzap.co/
---
