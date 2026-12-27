---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://api.nextiva.com
  baseurl_source: declared
  description: User login and token management operations.
  name: Nextiva Authentication API
  phrasing_intents:
  - id: generateTokenWithAuthorities
    intent: Log in a user and return a full JWT
    question: How do I log in a user with a username and password and get their authorities?
  - id: refreshToken
    intent: Refresh an existing authentication token
    question: How do I get a new token when my current one is about to expire?
  - id: getTokenWithAuthorities
    intent: Generate a test token with authorities
    question: Is there a test endpoint that returns a token with authorities?
  - id: generateToken
    intent: Generate a basic token without authorities
    question: Can I get a lightweight JWT without authorities?
  - id: authenticate
    intent: Authenticate and redirect to the users service
    question: How do I authenticate a user and send them to the tenant login portal?
  - id: generatePortalToken
    intent: Generate a 3-hour portal access token
    question: How do I get a time-limited token for portal access?
  phrasing_ops: 6
  slug: nextiva-authentication-api
- baseURL: https://api.nextiva.com
  baseurl_source: declared
  description: Actions specific to managing calls within workitems
  name: Nextiva Call Management API
  phrasing_intents:
  - id: activeWorkitemCall
    intent: Bridge a call on a workitem
    question: How do I bridge a call for a workitem?
  - id: holdWorkitemCall
    intent: Put a workitem call on hold
    question: How do I put a workitem call on hold?
  - id: hangUpWorkitemCall
    intent: End a workitem call
    question: How do I end a call on a workitem?
  - id: muteWorkitemCall
    intent: Mute a workitem call
    question: How do I mute a call on a workitem?
  - id: unMuteWorkitemCall
    intent: Unmute a call on a workitem
    question: How do I unmute a call that a contact is on?
  phrasing_ops: 5
  slug: nextiva-call-management-api
- baseURL: https://api.nextiva.com
  baseurl_source: declared
  description: The Campaigns API from Nextiva — 1 operation(s) for campaigns.
  name: Nextiva Campaigns API
  phrasing_intents:
  - id: fetchConversationByCampaignId
    intent: List recent conversations for a campaign
    question: What recent conversations are open in a campaign?
  phrasing_ops: 1
  slug: nextiva-campaigns-api
- baseURL: https://api.nextiva.com
  baseurl_source: declared
  description: Operations related to conversations
  name: Nextiva Conversations API
  phrasing_intents:
  - id: fetchConversations
    intent: List all conversations
    question: How do I pull every conversation in my account?
  - id: fetchConversationById
    intent: Get a conversation with its workitems
    question: How do I see every message in one conversation?
  - id: fetchConversationWorkItemsByStatus
    intent: List a conversation's workitems by status
    question: How do I see only the draft messages in a conversation?
  - id: fetchConversationByCampaignId
    intent: List a campaign's recent conversations
    question: How do I see the latest conversations from a campaign?
  - id: fetchRecentConversationWorkitemEngagements
    intent: List recent conversation workitem engagements
    question: What are the most recent conversation engagements across my account?
  - id: fetchConversationHistoryByParticipantId
    intent: Get messages with one participant
    question: How do I see all messages between me and a specific contact?
  - id: fetchTicketConversations
    intent: List conversations on a ticket
    question: How do I see every conversation attached to a support ticket?
  - id: fetchUnreadCounts
    intent: Get unread conversation counts
    question: How many unread conversations, mentions and voicemails do I have?
  phrasing_ops: 10
  slug: nextiva-conversations-api
- baseURL: https://api.nextiva.com
  baseurl_source: declared
  description: DTMF tone sending for calls
  name: Nextiva DTMF API
  phrasing_intents:
  - id: sendDtmfTones
    intent: Send DTMF tones during a call
    question: How do I send digits to an IVR during a call?
  phrasing_ops: 1
  slug: nextiva-dtmf-api
- baseURL: https://api.nextiva.com
  baseurl_source: declared
  description: Email-related workitem operations
  name: Nextiva Email API
  phrasing_intents:
  - id: sendEmailResponse
    intent: Send an email reply to a workitem
    question: How do I reply to an email-based workitem with a structured message?
  phrasing_ops: 1
  slug: nextiva-email-api
- baseURL: https://api.nextiva.com
  baseurl_source: declared
  description: Operations for sending and managing SMS messages.
  name: Nextiva SMS Messaging API
  phrasing_intents:
  - id: sendSmsMessage
    intent: Send an SMS message to a contact
    question: How do I send a text message to a customer's phone number?
  phrasing_ops: 1
  slug: nextiva-sms-messaging-api
- baseURL: https://api.nextiva.com
  baseurl_source: declared
  description: The Tickets API from Nextiva — 1 operation(s) for tickets.
  name: Nextiva Tickets API
  phrasing_intents:
  - id: fetchTicketConversations
    intent: List conversations on a ticket
    question: What conversations have been logged on a support ticket?
  phrasing_ops: 1
  slug: nextiva-tickets-api
- baseURL: https://api.nextiva.com
  baseurl_source: declared
  description: Operations for transferring workitems
  name: Nextiva Transfers API
  phrasing_intents:
  - id: transferWorkitemToAgent
    intent: Transfer a workitem to an agent
    question: How do I hand an active call over to another agent?
  - id: transferWorkitemToInbox
    intent: Transfer a workitem to a queue
    question: How do I send an active call to a queue instead of an agent?
  phrasing_ops: 2
  slug: nextiva-transfers-api
- baseURL: https://api.nextiva.com
  baseurl_source: declared
  description: The Work Items API from Nextiva — 4 operation(s) for work items.
  name: Nextiva Work Items API
  phrasing_intents:
  - id: fetchTranscriptionsAndRecordings
    intent: Get transcriptions and recordings for a workitem
    question: Can I pull the transcription and recording for one workitem in a conversation?
  - id: fetchWorkitems
    intent: List workitems
    question: What workitems are in my account?
  - id: fetchWorkitemById
    intent: Get a workitem
    question: How do I look up one workitem by its ID?
  - id: changeWorkitemPriority
    intent: Change a workitem's priority
    question: Can I bump a workitem's priority in the ACD queue?
  phrasing_ops: 4
  slug: nextiva-work-items-api
artifact_total: 27
asyncapis:
- description: ''
  name: Nextiva Events
  slug: nextiva-events
collections:
- collection_type: open
  name: Provider Authentication API
  slug: open-nextiva-authentication
- collection_type: open
  name: Conversation API
  slug: open-nextiva-conversation
- collection_type: open
  name: Provider Authentication API
  slug: open-nextiva-provider-authentication
- collection_type: open
  name: SMS Messaging API
  slug: open-nextiva-sms-messaging
- collection_type: open
  name: Workitem Service API
  slug: open-nextiva-workitem-service
common:
- group: commercial
  href: https://artifacts.apis.io/nextiva/plans/nextiva-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nextiva-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.nextiva.com/blog/feed
- group: other
  href: https://artifacts.apis.io/nextiva/capabilities/nextiva-capability-edges.yml
  title: Nextiva Business Capability Map
  type: CapabilityMap
  url: capabilities/nextiva-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nextiva/overlays/nextiva-authentication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nextiva-authentication-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nextiva/overlays/nextiva-provider-authentication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nextiva-provider-authentication-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nextiva/overlays/nextiva-workitem-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nextiva-workitem-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nextiva/overlays/nextiva-conversation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nextiva-conversation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nextiva/overlays/nextiva-sms-messaging-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nextiva-sms-messaging-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.nextiva.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.nextiva.com/nextiva/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.nextiva.com/nextiva/docs/overview-of-sdks
- group: docs
  title: ''
  type: APIReference
  url: https://developer.nextiva.com/nextiva/reference/generatetokenwithauthorities
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.nextiva.com/nextiva/docs/sdk-installation
- group: operate
  title: ''
  type: Support
  url: https://help.nextiva.com/
- group: company
  title: ''
  type: Blog
  url: https://www.nextiva.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nextiva
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nextiva.com/nextivapricing
- group: start
  title: ''
  type: Login
  url: https://login.nextiva.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nextiva.com/legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nextiva.com/privacy-policy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nextiva.com/
- group: auth
  title: ''
  type: Security
  url: https://www.nextiva.com/security-policy.html
- group: auth
  title: ''
  type: Compliance
  url: https://www.nextiva.com/resources/learn/security-certification-overview
- group: build
  title: ''
  type: Integrations
  url: https://www.nextiva.com/integrations
- group: build
  href: https://artifacts.apis.io/nextiva/packages/nextiva-packages.yml
  title: ''
  type: Packages
  url: packages/nextiva-packages.yml
- group: build
  href: https://artifacts.apis.io/nextiva/packages/nextiva-packages.yml
  title: ''
  type: SDKs
  url: packages/nextiva-packages.yml
- group: auth
  href: https://artifacts.apis.io/nextiva/authentication/nextiva-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nextiva-authentication.yml
- group: design
  href: https://artifacts.apis.io/nextiva/conventions/nextiva-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nextiva-conventions.yml
- group: design
  href: https://artifacts.apis.io/nextiva/errors/nextiva-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nextiva-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nextiva/conformance/nextiva-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nextiva-conformance.yml
- group: design
  href: https://artifacts.apis.io/nextiva/lifecycle/nextiva-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nextiva-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/nextiva/security/nextiva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextiva-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nextiva/security/nextiva-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nextiva-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/nextiva/asyncapi/nextiva-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/nextiva-events.yml
- group: design
  href: https://artifacts.apis.io/nextiva/data-model/nextiva-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nextiva-data-model.yml
- group: agent
  href: https://artifacts.apis.io/nextiva/mcp/nextiva-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nextiva-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nextiva/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nextiva/llms/nextiva-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nextiva-llms.txt
- group: commercial
  href: https://artifacts.apis.io/nextiva/terms/nextiva-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nextiva-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nextiva/privacy/nextiva-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nextiva-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nextiva/compliance/nextiva-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nextiva-compliance.yml
- group: other
  href: https://artifacts.apis.io/nextiva/eligibility/nextiva-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nextiva-eligibility.yml
created: '2026-07-31'
description: 'Nextiva is a Scottsdale, Arizona based cloud communications and customer experience company whose NextOS / NEXT platform combines UCaaS business phone service, contact center (NCX), SMS and team messaging, voice AI agents, and conversation analytics for small business through enterprise. Its developer surface is the Nextiva Contact Center platform: a ReadMe-hosted developer portal at developer.nextiva.com publishing five REST OpenAPI 3.0 contracts (Provider Authentication, Provider Token Service, Workitem Service, Conversation, SMS Messaging) served from api.nextiva.com, alongside four frontend SDKs (Core, Web, React, React Native) that wrap the same backend over HTTP plus two WebSocket channels — an events socket for real-time workitem, offer, phone-state and live-transcription notifications, and an analytics socket for supervisory data.'
finops:
- has_sources: true
  method: derived
  name: Nextiva Finops
  primary_unit: user
  service_category: ''
  slug: nextiva-finops
  template: false
image: https://files.readme.io/c57cfd17e3ed303431732141b3a42eaff618f7682e4cd2c42e12470ba7ce8878-nextiva_logo_rgb_dark.svg
layout: provider
modified: '2026-10-06'
name: Nextiva
nav: Providers
network: true
overview: 'Nextiva publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Authentication API, Call Management API, Campaigns API, and 7 more. Tagged areas include Company, Communications, Voice, Contact Center, and Customer Experience.


  The Nextiva catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Nextiva''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 35 more developer resources.'
plans:
- name: Nextiva Plans Pricing
  plan_count: 6
  slug: nextiva-plans-pricing
- name: Nextiva Price Estimates
  plan_count: 0
  slug: nextiva-price-estimates
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Nextiva API Rules
  rule_count: 60
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 10
  slug: nextiva-rules
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 20.4
      score: 30.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.53
  coverage:
    artifact_dirs: 35
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 52.7
    developer_ergonomics: 59.9
    discoverability: 78.6
    operational_transparency: 35.7
  previous_composite: 58.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nextiva/nextiva-2026-08-07T185215.png
security:
- kind: authentication
  name: Nextiva Authentication
  slug: nextiva-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Nextiva Domain Security
  slug: nextiva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nextiva Vulnerability Disclosure
  slug: nextiva-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 4
skills:
- name: Authenticate and control a live Nextiva call
  slug: nextiva-authenticate-and-call-control
  url: https://artifacts.apis.io/nextiva/skills/nextiva-authenticate-and-call-control.md
- name: Read Nextiva conversation history, transcripts and recordings
  slug: nextiva-conversation-history-and-transcripts
  url: https://artifacts.apis.io/nextiva/skills/nextiva-conversation-history-and-transcripts.md
- name: Send an SMS from Nextiva
  slug: nextiva-send-sms
  url: https://artifacts.apis.io/nextiva/skills/nextiva-send-sms.md
- name: Transfer a Nextiva workitem or send an email response
  slug: nextiva-transfer-and-respond
  url: https://artifacts.apis.io/nextiva/skills/nextiva-transfer-and-respond.md
slug: nextiva
tags:
- Company
- Communications
- Voice
- Contact Center
- Customer Experience
- SMS
- Messaging
- Unified Communications
- VoIP
- Telephony
- Conversational AI
- Call Center
website: https://www.nextiva.com/
---
