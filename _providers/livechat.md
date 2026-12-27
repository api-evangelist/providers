---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: LiveChat Agentic Access
  operation_count: 35
  slug: livechat-agentic-access
  summary_line: 35 operations · 29 acting
api_count: 1
apis:
- description: REST and RTM APIs for agents to manage chats, send messages, transfer conversations, and update statuses. Authenticated with OAuth 2.1 bearer tokens or Personal Access Tokens.
  name: LiveChat Agent Chat API
  slug: agent-chat-api
- description: REST and RTM APIs for customers to start and participate in chats with agents on LiveChat-powered websites. Uses customer access tokens.
  name: LiveChat Customer Chat API
  slug: customer-chat-api
- description: Manage agents, groups, bots, tags, webhooks, properties, and other account configuration for a LiveChat organization.
  name: LiveChat Configuration API
  slug: configuration-api
- description: Asynchronous event surfaces for LiveChat. HTTP webhooks registered through the Configuration API and the Agent Chat Real-Time Messaging (RTM) WebSocket API share the same event payloads (incoming_chat
  name: LiveChat Webhooks and RTM API
  slug: webhooks-and-rtm
- description: Retrieve reporting data for chats, agents, tags, and customer activity across the LiveChat organization.
  name: LiveChat Reports API
  slug: reports-api
- baseURL: https://api.livechatinc.com/v3.5/agent
  baseurl_source: declared
  description: The Chats API from LiveChat — 12 operation(s) for chats.
  name: LiveChat Chats API
  phrasing_intents:
  - id: listChats
    intent: List chats I can answer
    question: Which chats are waiting for me to answer?
  - id: getChat
    intent: Get one chat thread
    question: How do I read a single customer chat thread?
  - id: listArchives
    intent: List archived chats
    question: Where are my closed chats?
  - id: startChat
    intent: Start a new chat
    question: How do I open a new chat with a visitor?
  - id: resumeChat
    intent: Resume a chat
    question: Can I pick up a chat that was paused?
  - id: deactivateChat
    intent: Deactivate a chat
    question: How do I close a chat that's still open?
  - id: followChat
    intent: Follow a chat thread
    question: How do I start following a chat so it appears in my inbox?
  - id: unfollowChat
    intent: Stop following a chat thread
    question: How do I stop tracking a chat I no longer care about?
  phrasing_ops: 12
  slug: livechat-chats-api
- baseURL: https://api.livechatinc.com/v3.5/agent
  baseurl_source: declared
  description: The Customers API from LiveChat — 3 operation(s) for customers.
  name: LiveChat Customers API
  phrasing_intents:
  - id: getCustomer
    intent: Get a chat customer
    question: How do I look up a customer's chat history and details?
  - id: updateCustomer
    intent: Update a chat customer
    question: Can I change a customer's name or email in the chat system?
  - id: banCustomer
    intent: Ban a chat customer
    question: How do I block a customer from chatting with agents?
  phrasing_ops: 3
  slug: livechat-customers-api
- baseURL: https://api.livechatinc.com/v3.5/agent
  baseurl_source: declared
  description: The Events API from LiveChat — 5 operation(s) for events.
  name: LiveChat Events API
  phrasing_intents:
  - id: sendEvent
    intent: Send a message in a chat
    question: How do I reply to a visitor's message in a chat?
  - id: sendEventPreview
    intent: Preview an unsaved chat message
    question: Can an agent preview a message before sending it?
  - id: uploadFile
    intent: Upload a file to a chat
    question: How do I send a file to a visitor in a chat?
  - id: sendRichMessagePostback
    intent: Send a rich message postback
    question: Can an agent send a rich message postback in a chat?
  - id: markEventsAsSeen
    intent: Mark chat events as seen
    question: How do I mark chat messages as seen?
  phrasing_ops: 5
  slug: livechat-events-api
- baseURL: https://api.livechatinc.com/v3.5/agent
  baseurl_source: declared
  description: The Other API from LiveChat — 3 operation(s) for other.
  name: LiveChat Other API
  phrasing_intents:
  - id: sendThinkingIndicator
    intent: Show an AI processing message
    question: How do I show the AI is thinking while composing a reply?
  - id: sendTypingIndicator
    intent: Show a typing indicator
    question: How do I tell a visitor I'm typing a reply?
  - id: multicast
    intent: Send non-chat notifications
    question: How do I send a notification that isn't a chat message?
  phrasing_ops: 3
  slug: livechat-other-api
- baseURL: https://api.livechatinc.com/v3.5/agent
  baseurl_source: declared
  description: The Properties API from LiveChat — 6 operation(s) for properties.
  name: LiveChat Properties API
  phrasing_intents:
  - id: updateChatProperties
    intent: Update a chat's properties
    question: Can I update a customer chat's properties through the agent API?
  - id: deleteChatProperties
    intent: Delete a chat's properties
    question: How do I remove properties from a chat?
  - id: updateThreadProperties
    intent: Update a conversation thread's properties
    question: How do I update the properties of a conversation thread?
  - id: deleteThreadProperties
    intent: Delete a thread's properties
    question: How do I remove properties from a thread?
  - id: updateEventProperties
    intent: Update an event's properties
    question: Can I update the properties of an event in a chat?
  - id: deleteEventProperties
    intent: Delete an event's properties
    question: How do I remove properties from an event?
  phrasing_ops: 6
  slug: livechat-properties-api
- baseURL: https://api.livechatinc.com/v3.5/agent
  baseurl_source: declared
  description: The Status API from LiveChat — 2 operation(s) for status.
  name: LiveChat Status API
  phrasing_intents:
  - id: setRoutingStatus
    intent: Set an agent's routing status
    question: How do I make an agent available or busy for routing?
  - id: listRoutingStatuses
    intent: List routing statuses
    question: What routing statuses can an agent choose from?
  phrasing_ops: 2
  slug: livechat-status-api
- baseURL: https://api.livechatinc.com/v3.5/agent
  baseurl_source: declared
  description: The Threads API from LiveChat — 4 operation(s) for threads.
  name: LiveChat Threads API
  phrasing_intents:
  - id: listThreads
    intent: List chat threads
    question: Which chat threads are open in my workspace?
  - id: tagThread
    intent: Tag a chat thread
    question: How do I tag a conversation thread for follow-up?
  - id: untagThread
    intent: Remove a tag from a chat thread
    question: Can I remove a tag from a conversation thread?
  - id: requestThreadSummary
    intent: Generate an AI summary of a thread
    question: Can AI summarize a long chat thread?
  phrasing_ops: 4
  slug: livechat-threads-api
artifact_total: 26
collections:
- collection_type: open
  name: LiveChat Webhooks and RTM API
  slug: open-livechat-asyncapi
- collection_type: open
  name: LiveChat Agent Chat Chats API
  slug: open-livechat-chats-api
- collection_type: open
  name: LiveChat Agent Chat Chats Customers API
  slug: open-livechat-customers-api
- collection_type: open
  name: LiveChat Agent Chat Chats Events API
  slug: open-livechat-events-api
- collection_type: open
  name: LiveChat Agent Chat Chats Other API
  slug: open-livechat-other-api
- collection_type: open
  name: LiveChat Agent Chat Chats Properties API
  slug: open-livechat-properties-api
- collection_type: open
  name: LiveChat Agent Chat Chats Status API
  slug: open-livechat-status-api
- collection_type: open
  name: LiveChat Agent Chat Chats Threads API
  slug: open-livechat-threads-api
- collection_type: open
  name: LiveChat Agent Chat API
  slug: open-livechat
common:
- group: other
  href: https://artifacts.apis.io/livechat/capabilities/livechat-capability-edges.yml
  title: LiveChat Business Capability Map
  type: CapabilityMap
  url: capabilities/livechat-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/livechat/agentic-access/livechat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/livechat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/livechat/security/livechat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livechat-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/livechat/authentication/livechat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/livechat-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/livechatcom
- group: company
  title: ''
  type: Website
  url: https://www.livechat.com
- group: docs
  title: ''
  type: Documentation
  url: https://platform.text.com/docs
- group: start
  title: ''
  type: Console
  url: https://developers.livechat.com/console
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/livechat
- group: start
  title: ''
  type: Signup
  url: https://accounts.livechat.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.livechat.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.livechat.com/success/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/livechat/magento-livechat
created: '2026-05-11'
description: LiveChat is a customer service and live chat platform used by businesses to engage website visitors, run sales conversations, and route support tickets across agent teams. The Text Platform (which powers LiveChat) exposes a suite of REST APIs for chats, agents, customers, configuration, and reporting, with both Web API and RTM (real-time messaging) interfaces. Authentication uses OAuth 2.1 with Personal Access Tokens or full OAuth authorization code flow.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/livechat.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.text.com over HTTP.
  name: LiveChat MCP Server
  slug: livechat
modified: '2026-05-30'
name: LiveChat
nav: Providers
network: true
overview: 'LiveChat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Webhooks and RTM API, Chats API, Customers API, and 9 more. Tagged areas include Live Chat, Customer Service, Messaging, Sales, and Help Desk.


  The LiveChat catalog on APIs.io includes 1 Spectral governance ruleset.


  LiveChat''s developer surface includes authentication, documentation, developer console, signup flow, pricing, engineering blog, and 7 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: LiveChat API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: livechat-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.28
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 52.8
    developer_ergonomics: 36.5
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 32.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/livechat/livechat-2026-06-20T184613.png
security:
- kind: authentication
  name: LiveChat Authentication
  slug: livechat-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LiveChat Domain Security
  slug: livechat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: livechat
tags:
- Live Chat
- Customer Service
- Messaging
- Sales
- Help Desk
website: https://www.livechat.com
---
