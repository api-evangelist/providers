---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Crisp Agentic Access
  operation_count: 14
  slug: crisp-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.crisp.chat/v1/plugin/connect/endpoints
  baseurl_source: declared
  description: Crisp realtime surface combining HTTP Web Hooks (signed plugin hooks and unsigned website hooks) and the Socket.IO RTM API. Both deliver the same conversational, people, campaign, browsing, call, iden
  name: Crisp Realtime (Webhooks + RTM) v1
  slug: crisp-realtime-api
- baseURL: https://api.crisp.chat/v1
  baseurl_source: declared
  description: The Conversations API from Crisp — 9 operation(s) for conversations.
  name: Crisp Conversations API
  phrasing_intents:
  - id: listConversations
    intent: List a website's conversations
    question: Which conversations have happened on my website?
  - id: createConversation
    intent: Start a new conversation
    question: How do I open a new conversation with a visitor?
  - id: getConversation
    intent: Get a conversation
    question: What are the details of a specific conversation?
  - id: listConversationMessages
    intent: List messages in a conversation
    question: What has been said in a conversation?
  - id: sendConversationMessage
    intent: Send a message in a conversation
    question: How do I reply to a visitor in a conversation?
  - id: updateConversationState
    intent: Change a conversation's state
    question: How do I mark a conversation as resolved or pending?
  - id: updateConversationRouting
    intent: Assign conversation routing
    question: How do I assign a conversation to an agent or team?
  - id: getConversationMeta
    intent: Get a conversation's metadata
    question: What metadata is stored on a conversation?
  phrasing_ops: 9
  slug: crisp-conversations-api
- baseURL: https://api.crisp.chat/v1
  baseurl_source: declared
  description: The Website API from Crisp — 3 operation(s) for website.
  name: Crisp Website API
  phrasing_intents:
  - id: checkWebsite
    intent: Check whether a website exists
    question: Is a website already registered for a given domain?
  - id: createWebsite
    intent: Create a new website
    question: How do I add a new website to my Crisp account?
  - id: getWebsite
    intent: Get a website
    question: What details are stored for one website?
  - id: deleteWebsite
    intent: Schedule a website for deletion
    question: How do I remove a website from my account?
  - id: abortDeleteWebsite
    intent: Cancel a scheduled website deletion
    question: Can I undo a website deletion I scheduled?
  phrasing_ops: 5
  slug: crisp-website-api
artifact_total: 15
asyncapis:
- description: 'AsyncAPI description of Crisp''s two realtime delivery surfaces: * **Web Hooks (v1)** — HTTP POST callbacks delivered to a subscriber URL registered on a Crisp website or Crisp plugin. Payload envelope'
  name: Crisp Realtime Surface (Webhooks + RTM)
  slug: crisp-asyncapi
collections:
- collection_type: open
  name: Crisp REST API v1 Conversations API
  slug: open-crisp-conversations-api
- collection_type: open
  name: Crisp REST API v1 Conversations Website API
  slug: open-crisp-website-api
- collection_type: open
  name: Crisp REST API v1
  slug: open-crisp
common:
- group: other
  href: https://artifacts.apis.io/crisp/capabilities/crisp-capability-edges.yml
  title: Crisp Business Capability Map
  type: CapabilityMap
  url: capabilities/crisp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/crisp/agentic-access/crisp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crisp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/crisp/security/crisp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crisp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/crisp/authentication/crisp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crisp-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/crisp-im
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/crisp-im
- group: company
  title: ''
  type: Website
  url: https://crisp.chat/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.crisp.chat/references/rest-api/v1/
- group: commercial
  href: https://artifacts.apis.io/crisp/plans/crisp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crisp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crisp/rate-limits/crisp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crisp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crisp/finops/crisp-finops.yml
  title: ''
  type: FinOps
  url: finops/crisp-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://crisp.chat/en/blog/
- group: build
  title: ''
  type: Integrations
  url: https://crisp.chat/en/integrations/
created: '2026-05-08'
description: Crisp is a customer messaging platform offering live chat, shared inbox, helpdesk, chatbot, and CRM features for businesses of all sizes.
finops:
- has_sources: true
  method: generated
  name: Crisp Finops
  primary_unit: ''
  service_category: Customer Support
  slug: crisp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crisp.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.crisp.chat over HTTP; 42 tools listed.
  name: Crisp MCP Server
  slug: crisp
modified: '2026-05-30'
name: Crisp
nav: Providers
network: true
overview: 'Crisp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Realtime (Webhooks + RTM) v1, Conversations API, and Website API. Tagged areas include Customer Service, Live Chat, Help Desk, Messaging, and Chatbots.


  The Crisp catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Crisp''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Crisp Plans Pricing
  plan_count: 1
  slug: crisp-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Crisp Rate Limits
  slug: crisp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Crisp — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: crisp-asyncapi-spectral-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 17.9
      score: 11.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.21
  coverage:
    artifact_dirs: 19
    catalog_earned: 39.8
    catalog_earned_first_party: 0.0
    catalog_gap: 75.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 11.4
    contract_quality: 55.5
    developer_ergonomics: 23.3
    discoverability: 60.0
    operational_transparency: 16.7
  previous_composite: 27.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/crisp/crisp-2026-06-20T175235.png
security:
- kind: authentication
  name: Crisp Authentication
  slug: crisp-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Crisp Domain Security
  slug: crisp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: crisp
tags:
- Customer Service
- Live Chat
- Help Desk
- Messaging
- Chatbots
- Real-Time
website: https://crisp.chat/
---
