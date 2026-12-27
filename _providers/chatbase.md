---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Chatbase Agentic Access
  operation_count: 16
  slug: chatbase-agentic-access
  summary_line: 16 operations · 10 acting
api_count: 1
apis:
- baseURL: https://www.chatbase.co/api/v1
  baseurl_source: declared
  description: Message an agent and receive a response, with optional streaming.
  name: Chatbase Chat API
  phrasing_intents:
  - id: chat
    intent: Message a chatbot and get a response
    question: How do I send a user message to a chatbot and get its reply?
  phrasing_ops: 1
  slug: chatbase-chat-api
- baseURL: https://www.chatbase.co/api/v1
  baseurl_source: declared
  description: Create, retrain, configure, list, and delete chatbots/agents.
  name: Chatbase Chatbots API
  phrasing_intents:
  - id: createChatbot
    intent: Create a chatbot from training text
    question: How do I build a new chatbot from my own training text?
  - id: updateChatbotData
    intent: Retrain a chatbot with new text
    question: How do I retrain an existing chatbot with new training text?
  - id: updateChatbotSettings
    intent: Change a chatbot's model or temperature
    question: How do I make an existing chatbot more creative by changing its temperature?
  - id: getChatbots
    intent: List my chatbots
    question: Which chatbots have I built on Chatbase?
  - id: deleteChatbot
    intent: Delete a chatbot and its data
    question: How do I permanently delete a chatbot and all of its training data?
  phrasing_ops: 5
  slug: chatbase-chatbots-api
- baseURL: https://www.chatbase.co/api/v1
  baseurl_source: declared
  description: Manage contacts and custom attributes for a chatbot.
  name: Chatbase Contacts API
  phrasing_intents:
  - id: createContacts
    intent: Create contacts for a chatbot
    question: How do I add new contacts to my chatbot?
  - id: listContacts
    intent: List contacts for a chatbot
    question: Who are the contacts my chatbot has interacted with?
  - id: getContact
    intent: Get a chatbot contact
    question: What name and email are stored for a particular contact?
  - id: updateContact
    intent: Update a chatbot contact
    question: How do I change a contact's name or phone number?
  - id: deleteContact
    intent: Delete a chatbot contact
    question: How do I remove a contact from my chatbot?
  - id: createCustomAttribute
    intent: Add a custom attribute to contacts
    question: How do I add a new field to a chatbot's contact records?
  - id: getCustomAttributes
    intent: Get the contact custom-attribute schema
    question: Which custom attributes are defined on my chatbot's contacts?
  - id: updateCustomAttribute
    intent: Rename or retyp a custom contact attribute
    question: How do I rename a custom attribute on contacts?
  phrasing_ops: 8
  slug: chatbase-contacts-api
- baseURL: https://www.chatbase.co/api/v1
  baseurl_source: declared
  description: Retrieve conversation history for a chatbot.
  name: Chatbase Conversations API
  phrasing_intents:
  - id: getConversations
    intent: List a chatbot's conversations
    question: How do I pull all conversations for one chatbot?
  phrasing_ops: 1
  slug: chatbase-conversations-api
- baseURL: https://www.chatbase.co/api/v1
  baseurl_source: declared
  description: Retrieve leads captured by a chatbot.
  name: Chatbase Leads API
  phrasing_intents:
  - id: getLeads
    intent: Get leads captured by a chatbot
    question: How do I pull the leads a chatbot captured from its lead form?
  phrasing_ops: 1
  slug: chatbase-leads-api
artifact_total: 20
collections:
- collection_type: open
  name: Chatbase Chat API
  slug: open-chatbase-chat-api
- collection_type: open
  name: Chatbase Chat Chatbots API
  slug: open-chatbase-chatbots-api
- collection_type: open
  name: Chatbase Chat Contacts API
  slug: open-chatbase-contacts-api
- collection_type: open
  name: Chatbase Chat Conversations API
  slug: open-chatbase-conversations-api
- collection_type: open
  name: Chatbase Chat Leads API
  slug: open-chatbase-leads-api
- collection_type: open
  name: Chatbase API
  slug: open-chatbase
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chatbase.co/pricing
- group: other
  href: https://artifacts.apis.io/chatbase/capabilities/chatbase-capability-edges.yml
  title: Chatbase Business Capability Map
  type: CapabilityMap
  url: capabilities/chatbase-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/chatbase/agentic-access/chatbase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chatbase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chatbase/security/chatbase-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/chatbase-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/chatbase/security/chatbase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chatbase-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chatbase/security/chatbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chatbase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chatbase/authentication/chatbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chatbase-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chatbase
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chatbase
- group: company
  title: ''
  type: Website
  url: https://www.chatbase.co
- group: docs
  title: ''
  type: Documentation
  url: https://www.chatbase.co/docs
- group: commercial
  href: https://artifacts.apis.io/chatbase/plans/chatbase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chatbase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chatbase/rate-limits/chatbase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chatbase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chatbase/finops/chatbase-finops.yml
  title: ''
  type: FinOps
  url: finops/chatbase-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.chatbase.co/blog
- group: other
  href: https://artifacts.apis.io/chatbase/compliance/chatbase-compliance.yml
  title: ''
  type: Attestations
  url: compliance/chatbase-compliance.yml
created: '2026-06-20'
description: Chatbase is a custom AI chatbot and AI agent platform for customer support. Teams train an agent on their own content (websites, files, Q&A), embed it on their site, and connect it to channels and tools. The Chatbase REST API lets developers message agents (with streaming), create and update chatbots/agents, retrieve conversations and leads, and manage contacts.
finops:
- has_sources: true
  method: generated
  name: Chatbase Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: chatbase-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chatbase.png
layout: provider
modified: '2026-06-20'
name: Chatbase
nav: Providers
network: true
overview: 'Chatbase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Chat API, Chatbots API, Contacts API, and 2 more. Tagged areas include Artificial Intelligence, Chatbots, AI Agents, Customer Service, and Conversational AI.


  The Chatbase catalog on APIs.io includes 1 Spectral governance ruleset.


  Chatbase''s developer surface includes pricing, authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Chatbase Plans Pricing
  plan_count: 8
  slug: chatbase-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 4
  name: Chatbase Rate Limits
  slug: chatbase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Chatbase API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: chatbase-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.75
      facet: regulatory
      mean: 17.9
      score: 22.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.3
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 13.6
    contract_quality: 54.8
    developer_ergonomics: 24.4
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 39.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chatbase/chatbase-2026-06-20T174234.png
security:
- kind: authentication
  name: Chatbase Authentication
  slug: chatbase-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Chatbase Domain Security
  slug: chatbase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Chatbase Vulnerability Disclosure
  slug: chatbase-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Chatbase Trust Center
  slug: chatbase-trust-center
  summary_line: SOC 2, GDPR
slug: chatbase
tags:
- Artificial Intelligence
- Chatbots
- AI Agents
- Customer Service
- Conversational AI
website: https://www.chatbase.co
---
