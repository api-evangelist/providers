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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Pushbullet Agentic Access
  operation_count: 23
  slug: pushbullet-agentic-access
  summary_line: 23 operations · 17 acting
api_count: 1
apis:
- description: 'REST API for sending and managing pushes, devices, chats, channels, subscriptions, and file uploads across the Pushbullet ecosystem. Authentication uses an access token from account settings supplied '
  name: Pushbullet HTTP API
  slug: http-api
- description: Secure WebSocket stream that delivers realtime events to a Pushbullet account, including periodic `nop` keep-alives, `tickle` notifications that signal changes to pushes or devices, and `push` ephemer
  name: Pushbullet Realtime Event Stream
  slug: realtime-event-stream
- baseURL: https://api.pushbullet.com/v2
  baseurl_source: declared
  description: The Channels API from Pushbullet — 2 operation(s) for channels.
  name: Pushbullet Channels API
  phrasing_intents:
  - id: createChannel
    intent: Create a Pushbullet channel
    question: How do I create a new channel for my blog feed?
  - id: getChannelInfo
    intent: Get a channel's info
    question: What is the feed URL of a channel with a given tag?
  phrasing_ops: 2
  slug: pushbullet-channels-api
- baseURL: https://api.pushbullet.com/v2
  baseurl_source: declared
  description: The Chats API from Pushbullet — 2 operation(s) for chats.
  name: Pushbullet Chats API
  phrasing_intents:
  - id: listChats
    intent: List my chats
    question: Which chats do I have set up with people?
  - id: createChat
    intent: Start a chat with an email
    question: How do I start a chat with someone by their email?
  - id: updateChat
    intent: Mute or unmute a chat
    question: Can I mute a chat so I stop getting notifications?
  - id: deleteChat
    intent: Delete a chat
    question: How do I delete a chat I no longer need?
  phrasing_ops: 4
  slug: pushbullet-chats-api
- baseURL: https://api.pushbullet.com/v2
  baseurl_source: declared
  description: The Devices API from Pushbullet — 2 operation(s) for devices.
  name: Pushbullet Devices API
  phrasing_intents:
  - id: listDevices
    intent: List my devices
    question: Which devices are registered to my Pushbullet account?
  - id: createDevice
    intent: Add a new device
    question: How do I register a new phone or tablet as a device?
  - id: updateDevice
    intent: Rename or update a device
    question: Can I rename a device I already registered?
  - id: deleteDevice
    intent: Remove a device
    question: How do I unregister a device from my account?
  phrasing_ops: 4
  slug: pushbullet-devices-api
- baseURL: https://api.pushbullet.com/v2
  baseurl_source: declared
  description: The Ephemerals API from Pushbullet — 1 operation(s) for ephemerals.
  name: Pushbullet Ephemerals API
  phrasing_intents:
  - id: sendEphemeral
    intent: Send an ephemeral push
    question: How do I send a short-lived ephemeral notification?
  phrasing_ops: 1
  slug: pushbullet-ephemerals-api
- baseURL: https://api.pushbullet.com/v2
  baseurl_source: declared
  description: The Pushes API from Pushbullet — 2 operation(s) for pushes.
  name: Pushbullet Pushes API
  phrasing_intents:
  - id: listPushes
    intent: List my pushes
    question: Which pushes have I sent recently?
  - id: createPush
    intent: Send a push to a device or email
    question: How do I send a link to a device?
  - id: deleteAllPushes
    intent: Delete all my pushes
    question: Can I clear every push from my account?
  - id: updatePush
    intent: Dismiss a push
    question: How do I dismiss a push I already sent?
  - id: deletePush
    intent: Delete one push
    question: How do I delete a single push?
  phrasing_ops: 5
  slug: pushbullet-pushes-api
- baseURL: https://api.pushbullet.com/v2
  baseurl_source: declared
  description: The Subscriptions API from Pushbullet — 2 operation(s) for subscriptions.
  name: Pushbullet Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List my channel subscriptions
    question: Which channels am I subscribed to?
  - id: subscribe
    intent: Subscribe to a channel
    question: How do I get push notifications from a channel?
  - id: updateSubscription
    intent: Mute or unmute a channel subscription
    question: Can I mute a channel I'm subscribed to?
  - id: unsubscribe
    intent: Unsubscribe from a channel
    question: How do I stop following a channel?
  phrasing_ops: 4
  slug: pushbullet-subscriptions-api
- baseURL: https://api.pushbullet.com/v2
  baseurl_source: declared
  description: The Texts API from Pushbullet — 1 operation(s) for texts.
  name: Pushbullet Texts API
  phrasing_intents:
  - id: sendText
    intent: Send an SMS or MMS text
    question: How do I send a text message to a device or chat?
  phrasing_ops: 1
  slug: pushbullet-texts-api
- baseURL: https://api.pushbullet.com/v2
  baseurl_source: declared
  description: The Upload API from Pushbullet — 1 operation(s) for upload.
  name: Pushbullet Upload API
  phrasing_intents:
  - id: uploadRequest
    intent: Request an upload authorization for a file
    question: How do I get a link to upload a file to Pushbullet?
  phrasing_ops: 1
  slug: pushbullet-upload-api
- baseURL: https://api.pushbullet.com/v2
  baseurl_source: declared
  description: The Users API from Pushbullet — 1 operation(s) for users.
  name: Pushbullet Users API
  phrasing_intents:
  - id: getMe
    intent: Get the current user
    question: Which user is my access token signed in as?
  phrasing_ops: 1
  slug: pushbullet-users-api
artifact_total: 27
collections:
- collection_type: open
  name: Pushbullet Realtime Event Stream
  slug: open-pushbullet-asyncapi
- collection_type: open
  name: Pushbullet HTTP Channels API
  slug: open-pushbullet-channels-api
- collection_type: open
  name: Pushbullet HTTP Channels Chats API
  slug: open-pushbullet-chats-api
- collection_type: open
  name: Pushbullet HTTP Channels Devices API
  slug: open-pushbullet-devices-api
- collection_type: open
  name: Pushbullet HTTP Channels Ephemerals API
  slug: open-pushbullet-ephemerals-api
- collection_type: open
  name: Pushbullet HTTP Channels Pushes API
  slug: open-pushbullet-pushes-api
- collection_type: open
  name: Pushbullet HTTP Channels Subscriptions API
  slug: open-pushbullet-subscriptions-api
- collection_type: open
  name: Pushbullet HTTP Channels Texts API
  slug: open-pushbullet-texts-api
- collection_type: open
  name: Pushbullet HTTP Channels Upload API
  slug: open-pushbullet-upload-api
- collection_type: open
  name: Pushbullet HTTP Channels Users API
  slug: open-pushbullet-users-api
- collection_type: open
  name: Pushbullet HTTP API
  slug: open-pushbullet
common:
- group: other
  href: https://artifacts.apis.io/pushbullet/capabilities/pushbullet-capability-edges.yml
  title: Pushbullet Business Capability Map
  type: CapabilityMap
  url: capabilities/pushbullet-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pushbullet/agentic-access/pushbullet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pushbullet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pushbullet/security/pushbullet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pushbullet-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pushbullet/authentication/pushbullet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pushbullet-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pushbullet/scopes/pushbullet-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pushbullet-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pushbullet
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pushbullet
- group: company
  title: ''
  type: Website
  url: https://www.pushbullet.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pushbullet.com
- group: start
  title: ''
  type: Signup
  url: https://www.pushbullet.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pushbullet.com/pro
- group: other
  title: ''
  type: Account Settings
  url: https://www.pushbullet.com/#settings/account
- group: operate
  title: ''
  type: Help
  url: https://help.pushbullet.com
- group: company
  title: ''
  type: Blog
  url: http://blog.pushbullet.com/feed.xml
created: '2026-05-11'
description: Pushbullet is a cross-device messaging and notification service that lets users sync notifications, links, files, and SMS between phones, tablets, and computers. The Pushbullet HTTP API enables developers to send pushes, manage devices and contacts, transfer files, subscribe to channels, and stream real-time events over WebSockets. Authentication uses access tokens passed in the `Access-Token` header, with optional OAuth 2.0 for third-party applications.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pushbullet.png
layout: provider
modified: '2026-05-30'
name: Pushbullet
nav: Providers
network: true
overview: 'Pushbullet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Realtime Event Stream, Channels API, Chats API, and 8 more. Tagged areas include Notification, Messaging, Push Notifications, Device Sync, and SMS.


  The Pushbullet catalog on APIs.io includes 1 Spectral governance ruleset.


  Pushbullet''s developer surface includes authentication, documentation, signup flow, pricing, engineering blog, and 9 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Pushbullet API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: pushbullet-rules
scopes:
- name: Pushbullet Scopes
  scope_count: 1
  slug: pushbullet-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 20.4
      score: 13.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.84
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 28.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pushbullet/pushbullet-2026-06-20T192316.png
security:
- kind: authentication
  name: Pushbullet Authentication
  slug: pushbullet-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Pushbullet Domain Security
  slug: pushbullet-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pushbullet
tags:
- Notification
- Messaging
- Push Notifications
- Device Sync
- SMS
- File Transfer
website: https://www.pushbullet.com
---
