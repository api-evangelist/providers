---
access_model:
  confidence: medium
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
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Sendbird Agentic Access
  operation_count: 13
  slug: sendbird-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 1
apis:
- description: The Sendbird Calls API provides voice and video calling capabilities, enabling real-time one-on-one and group calls within applications.
  name: Sendbird Calls API
  slug: sendbird-calls-api
- description: The Sendbird Business Messaging API enables omnichannel customer engagement through SMS, WhatsApp, and other messaging channels, supporting customer support and marketing use cases.
  name: Sendbird Business Messaging API
  slug: sendbird-business-messaging-api
- description: The Sendbird AI Chatbot API enables building and deploying AI-powered chatbots within chat applications, supporting automated customer support and conversational AI experiences.
  name: Sendbird AI Chatbot API
  slug: sendbird-ai-chatbot-api
- baseURL: https://api-{application_id}.sendbird.com/v3
  baseurl_source: declared
  description: Operations for managing group and open channels.
  name: Sendbird Channels API
  phrasing_intents:
  - id: listGroupChannels
    intent: List group channels
    question: Which group channels exist in my app?
  - id: createGroupChannel
    intent: Create a group channel
    question: How do I create a new group channel for a set of users?
  - id: getGroupChannel
    intent: Get a group channel
    question: What are the details of a specific group channel?
  - id: deleteGroupChannel
    intent: Delete a group channel
    question: How do I delete a group channel?
  phrasing_ops: 4
  slug: sendbird-channels-api
- baseURL: https://api-{application_id}.sendbird.com/v3
  baseurl_source: declared
  description: Operations for sending and managing messages.
  name: Sendbird Messages API
  phrasing_intents:
  - id: listMessages
    intent: List messages in a group channel
    question: How do I read the messages in a group channel?
  - id: sendMessage
    intent: Send a message to a group channel
    question: How do I post a text message to a group channel?
  phrasing_ops: 2
  slug: sendbird-messages-api
- baseURL: https://api-{application_id}.sendbird.com/v3
  baseurl_source: declared
  description: Operations for content moderation and user management.
  name: Sendbird Moderation API
  phrasing_intents:
  - id: banUser
    intent: Ban a user from a channel
    question: How do I ban a user from a channel for a set number of seconds?
  - id: muteUser
    intent: Mute a user in a channel
    question: How do I silence a user in a channel so they can't send messages?
  phrasing_ops: 2
  slug: sendbird-moderation-api
- baseURL: https://api-{application_id}.sendbird.com/v3
  baseurl_source: declared
  description: Operations for managing Sendbird users.
  name: Sendbird Users API
  phrasing_intents:
  - id: listUsers
    intent: List registered users
    question: Which users are registered in my Sendbird app?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to my chat app?
  - id: getUser
    intent: Get a user's profile
    question: What nickname and avatar does a user have?
  - id: updateUser
    intent: Update a user's profile
    question: How do I change a user's nickname or avatar?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from my app?
  phrasing_ops: 5
  slug: sendbird-users-api
arazzos:
- description: Confirm a channel, recreate it as distinct with an expanded member set, and notify.
  name: Sendbird Add Members to an Existing Channel
  slug: sendbird-add-members-to-existing-channel-workflow
- description: Read a channel's recent messages for archival, then delete the channel.
  name: Sendbird Archive and Delete a Channel
  slug: sendbird-archive-and-delete-channel-workflow
- description: List channels for a member, then read details and recent messages for one.
  name: Sendbird Audit a Channel and Its Recent Activity
  slug: sendbird-audit-channel-membership-workflow
- description: Confirm a user and channel exist, then ban the user from the channel.
  name: Sendbird Ban a User from a Channel
  slug: sendbird-ban-user-from-channel-workflow
- description: Create a group channel with a member set and immediately broadcast a message.
  name: Sendbird Create a Channel and Broadcast a Message
  slug: sendbird-create-channel-and-broadcast-workflow
- description: Confirm a user exists, then delete the user account from the application.
  name: Sendbird Deactivate and Clean Up a User
  slug: sendbird-deactivate-user-cleanup-workflow
- description: Create a distinct 1:1 channel for two users and send the first message.
  name: Sendbird Open a Direct Message Between Two Users
  slug: sendbird-direct-message-between-users-workflow
- description: Look up a user by ID and create them only if they do not already exist.
  name: Sendbird Find or Create a User
  slug: sendbird-find-or-create-user-workflow
- description: Create a user with an issued access token and send them a private channel greeting.
  name: Sendbird Issue an Access Token and Greet the User
  slug: sendbird-issue-access-token-and-greet-workflow
- description: Read a channel's latest message, identify its author, and mute that user.
  name: Sendbird Moderate the Author of the Latest Channel Message
  slug: sendbird-moderate-channel-message-author-workflow
- description: Mute a user in a channel and post an admin notice explaining the action.
  name: Sendbird Mute a User and Post a Moderation Notice
  slug: sendbird-mute-then-warn-user-workflow
- description: Create a user, open a group channel for them, and post a welcome message.
  name: Sendbird Onboard a User and Start a Group Channel
  slug: sendbird-onboard-user-and-start-channel-workflow
- description: Update a user's nickname and announce the change in a channel.
  name: Sendbird Rename a User and Notify a Channel
  slug: sendbird-rename-user-and-notify-channel-workflow
- description: Read the most recent messages in a channel and post a reply.
  name: Sendbird Reply to the Latest Message in a Channel
  slug: sendbird-reply-to-latest-message-workflow
- description: Fetch a user, then merge nickname, profile, and metadata updates onto them.
  name: Sendbird Update User Metadata
  slug: sendbird-update-user-metadata-workflow
artifact_total: 46
collections:
- collection_type: postman
  name: Sendbird Platform API
  slug: postman-sendbird-platform
- collection_type: open
  name: Sendbird Platform Channels API
  slug: open-sendbird-channels-api
- collection_type: open
  name: Sendbird Platform Channels Messages API
  slug: open-sendbird-messages-api
- collection_type: open
  name: Sendbird Platform Channels Moderation API
  slug: open-sendbird-moderation-api
- collection_type: open
  name: Sendbird Platform API
  slug: open-sendbird-platform
- collection_type: open
  name: Sendbird Platform Channels Users API
  slug: open-sendbird-users-api
common:
- group: other
  href: https://artifacts.apis.io/sendbird/capabilities/sendbird-capability-edges.yml
  title: Sendbird Business Capability Map
  type: CapabilityMap
  url: capabilities/sendbird-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/sendbird/plans/sendbird-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendbird-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/sendbird/finops/sendbird-finops.yml
  title: ''
  type: FinOps
  url: finops/sendbird-finops.yml
- group: build
  href: https://artifacts.apis.io/sendbird/packages/sendbird-packages.yml
  title: ''
  type: Packages
  url: packages/sendbird-packages.yml
- group: agent
  href: https://artifacts.apis.io/sendbird/well-known/sendbird-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendbird-well-known.yml
- group: agent
  href: https://artifacts.apis.io/sendbird/mcp/sendbird-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sendbird-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sendbird/llms/sendbird-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendbird-llms.txt
- group: other
  href: https://artifacts.apis.io/sendbird/overlays/sendbird-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sendbird-platform-overlay.yaml
- group: design
  href: https://artifacts.apis.io/sendbird/conformance/sendbird-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendbird-conformance.yml
- group: design
  href: https://artifacts.apis.io/sendbird/errors/sendbird-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendbird-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sendbird/errors/sendbird-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendbird-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendbird/lifecycle/sendbird-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sendbird-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sendbird/conventions/sendbird-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendbird-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendbird/components/sendbird-components.yml
  title: ''
  type: Components
  url: components/sendbird-components.yml
- group: design
  href: https://artifacts.apis.io/sendbird/data-model/sendbird-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendbird-data-model.yml
- group: agent
  href: https://artifacts.apis.io/sendbird/agentic-access/sendbird-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sendbird-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sendbird/security/sendbird-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sendbird-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sendbird/security/sendbird-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sendbird-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sendbird/security/sendbird-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendbird-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sendbird/authentication/sendbird-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendbird-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sendbird/overview
- group: design
  href: https://artifacts.apis.io/sendbird/arazzo/sendbird-add-members-to-existing-channel-workflow.yml
  title: Sendbird Add Members to an Existing Channel
  type: Arazzo
  url: arazzo/sendbird-add-members-to-existing-channel-workflow.yml
- group: design
  href: https://artifacts.apis.io/sendbird/arazzo/sendbird-archive-and-delete-channel-workflow.yml
  title: Sendbird Archive and Delete a Channel
  type: Arazzo
  url: arazzo/sendbird-archive-and-delete-channel-workflow.yml
- group: design
  href: https://artifacts.apis.io/sendbird/arazzo/sendbird-audit-channel-membership-workflow.yml
  title: Sendbird Audit a Channel and Its Recent Activity
  type: Arazzo
  url: arazzo/sendbird-audit-channel-membership-workflow.yml
- group: design
  href: https://artifacts.apis.io/sendbird/arazzo/sendbird-ban-user-from-channel-workflow.yml
  title: Sendbird Ban a User from a Channel
  type: Arazzo
  url: arazzo/sendbird-ban-user-from-channel-workflow.yml
- group: design
  href: https://artifacts.apis.io/sendbird/arazzo/sendbird-create-channel-and-broadcast-workflow.yml
  title: Sendbird Create a Channel and Broadcast a Message
  type: Arazzo
  url: arazzo/sendbird-create-channel-and-broadcast-workflow.yml
- group: design
  href: https://artifacts.apis.io/sendbird/arazzo/sendbird-deactivate-user-cleanup-workflow.yml
  title: Sendbird Deactivate and Clean Up a User
  type: Arazzo
  url: arazzo/sendbird-deactivate-user-cleanup-workflow.yml
- group: design
  href: https://artifacts.apis.io/sendbird/arazzo/sendbird-direct-message-between-users-workflow.yml
  title: Sendbird Open a Direct Message Between Two Users
  type: Arazzo
  url: arazzo/sendbird-direct-message-between-users-workflow.yml
- group: design
  href: https://artifacts.apis.io/sendbird/arazzo/sendbird-find-or-create-user-workflow.yml
  title: Sendbird Find or Create a User
  type: Arazzo
  url: arazzo/sendbird-find-or-create-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/sendbird/arazzo/sendbird-issue-access-token-and-greet-workflow.yml
  title: Sendbird Issue an Access Token and Greet the User
  type: Arazzo
  url: arazzo/sendbird-issue-access-token-and-greet-workflow.yml
- group: design
  href: https://artifacts.apis.io/sendbird/arazzo/sendbird-moderate-channel-message-author-workflow.yml
  title: Sendbird Moderate the Author of the Latest Channel Message
  type: Arazzo
  url: arazzo/sendbird-moderate-channel-message-author-workflow.yml
- group: design
  href: https://artifacts.apis.io/sendbird/arazzo/sendbird-mute-then-warn-user-workflow.yml
  title: Sendbird Mute a User and Post a Moderation Notice
  type: Arazzo
  url: arazzo/sendbird-mute-then-warn-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/sendbird/arazzo/sendbird-onboard-user-and-start-channel-workflow.yml
  title: Sendbird Onboard a User and Start a Group Channel
  type: Arazzo
  url: arazzo/sendbird-onboard-user-and-start-channel-workflow.yml
- group: design
  href: https://artifacts.apis.io/sendbird/arazzo/sendbird-rename-user-and-notify-channel-workflow.yml
  title: Sendbird Rename a User and Notify a Channel
  type: Arazzo
  url: arazzo/sendbird-rename-user-and-notify-channel-workflow.yml
- group: design
  href: https://artifacts.apis.io/sendbird/arazzo/sendbird-reply-to-latest-message-workflow.yml
  title: Sendbird Reply to the Latest Message in a Channel
  type: Arazzo
  url: arazzo/sendbird-reply-to-latest-message-workflow.yml
- group: design
  href: https://artifacts.apis.io/sendbird/arazzo/sendbird-update-user-metadata-workflow.yml
  title: Sendbird Update User Metadata
  type: Arazzo
  url: arazzo/sendbird-update-user-metadata-workflow.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sendbird
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sendbird
- group: start
  title: ''
  type: Portal
  url: https://sendbird.com/docs/
- group: auth
  title: ''
  type: Authentication
  url: https://sendbird.com/docs/chat/platform-api/v3/authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://sendbird.com/docs/chat/platform-api/v3/rate-limits
- group: design
  title: ''
  type: Webhooks
  url: https://sendbird.com/docs/chat/platform-api/v3/webhooks
- group: operate
  title: ''
  type: ChangeLog
  url: https://sendbird.com/release-notes/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sendbird.com/
- group: operate
  title: ''
  type: Support
  url: https://sendbird.com/contact-us/
- group: commercial
  title: ''
  type: Pricing
  url: https://sendbird.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://sendbird.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendbird.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendbird.com/terms-of-service/
- group: company
  title: ''
  type: Website
  url: https://sendbird.com
- group: other
  title: ''
  type: Dashboard
  url: https://dashboard.sendbird.com/
- group: design
  href: https://artifacts.apis.io/sendbird/rules/sendbird-rules.yml
  title: ''
  type: SpectralRules
  url: rules/sendbird-rules.yml
- group: design
  href: https://artifacts.apis.io/sendbird/json-ld/sendbird-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/sendbird-context.jsonld
- group: design
  href: https://artifacts.apis.io/sendbird/vocabulary/sendbird-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sendbird-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://sendbird.com/partners
- group: agent
  title: ''
  type: LlmsText
  url: https://sendbird.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/sendbird/terms/sendbird-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sendbird-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sendbird/privacy/sendbird-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sendbird-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sendbird/eligibility/sendbird-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sendbird-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sendbird/ai-preferences/sendbird-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sendbird-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sendbird/data-license/sendbird-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sendbird-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sendbird/cc-plugin-codex
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sendbird/sendbird-client-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sendbird/codex-marketplace
created: '2025-01-14'
description: Sendbird provides APIs and SDKs for in-app chat, voice, video, AI chatbots, and omnichannel business messaging. Used by over 4,000 companies to build real-time communication experiences for customer support, communities, and marketplace platforms.
examples:
- key_count: 6
  name: Sendbird Create User Example
  slug: sendbird-create-user-example
- key_count: 6
  name: Sendbird Send Message Example
  slug: sendbird-send-message-example
finops:
- has_sources: true
  method: derived
  name: Sendbird Finops
  primary_unit: 5k mau
  service_category: ''
  slug: sendbird-finops
  template: false
image: https://sendbird.com/favicon.ico
json_schemas:
- name: Sendbird Group Channel
  property_count: 10
  slug: sendbird-group-channel
- name: Sendbird Message
  property_count: 10
  slug: sendbird-message
- name: Sendbird User
  property_count: 9
  slug: sendbird-user
json_structures:
- name: Sendbird User Structure
  property_count: 0
  slug: sendbird-user-structure
jsonld:
- class_count: 11
  name: Sendbird Context
  property_count: 11
  slug: sendbird-context
layout: provider
modified: '2026-09-16'
name: Sendbird
nav: Providers
network: true
overview: 'Sendbird publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Channels API, Messages API, Moderation API, and 4 more. Tagged areas include Customer Service, Voice, Video, Omnichannel, and WhatsApp.


  The Sendbird catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sendbird''s developer surface includes authentication, developer portal, changelog, support, pricing, engineering blog, and 58 more developer resources.'
plans:
- name: Sendbird Plans Pricing
  plan_count: 8
  slug: sendbird-plans-pricing
- name: Sendbird Price Estimates
  plan_count: 0
  slug: sendbird-price-estimates
random_paper: 3
rate_limits:
- limit_count: 13
  name: Sendbird Rate Limits
  slug: sendbird-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sendbird — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sendbird-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Sendbird API Rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 6
  slug: sendbird-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 20.4
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.75
  coverage:
    artifact_dirs: 44
    catalog_earned: 75.0
    catalog_earned_first_party: 12.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 63.3
    developer_ergonomics: 33.0
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sendbird/sendbird-2026-06-20T193652.png
security:
- kind: authentication
  name: Sendbird Authentication
  slug: sendbird-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sendbird Domain Security
  slug: sendbird-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sendbird Vulnerability Disclosure
  slug: sendbird-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Sendbird Trust Center
  slug: sendbird-trust-center
  summary_line: SOC 2, ISO 27001
slug: sendbird
tags:
- Customer Service
- Voice
- Video
- Omnichannel
- WhatsApp
- SMS
website: https://sendbird.com
---
