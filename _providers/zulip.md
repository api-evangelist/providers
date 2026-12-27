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
  band: agent-aware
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 25.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 110
  human_in_the_loop: 2
  name: Zulip Agentic Access
  operation_count: 161
  slug: zulip-agentic-access
  summary_line: 161 operations · 110 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The Zulip REST API powers the Zulip web and mobile apps. It provides programmatic access to messages, streams, users, organizations, and all other Zulip functionality. Anything you can do in Zulip, yo
  name: Zulip REST API
  slug: rest-api
- description: The Zulip Events API delivers real-time updates from a Zulip server to a client via an HTTPS long-poll. Clients register an event queue via POST /api/v1/register, then call GET /api/v1/events with the
  name: Zulip Events API
  slug: events-api
- description: Zulip supports both incoming webhooks (allowing third-party services to push data to Zulip) and outgoing webhooks (allowing Zulip to send HTTP POST payloads to external services when messages are sent
  name: Zulip Webhooks
  slug: webhooks
- baseURL_template: https://{subdomain}.zulipchat.com/api/v1
  baseurl_source: spec_template
  description: The authentication API from Zulip — 4 operation(s) for authentication.
  name: Zulip Authentication API
  phrasing_intents:
  - id: fetch-api-key
    intent: Get an API key from a username and password
    question: How does a mobile app get an API key for a user's email and password?
  - id: jwt-fetch-api-key
    intent: Get an API key from a JSON Web Token
    question: How do I turn a JWT into a Zulip API key?
  - id: dev-fetch-api-key
    intent: Get an API key for a user on a development server
    question: How can I get an API key for any user on a development server without logging in?
  - id: dev-list-users
    intent: List users on a development server
    question: How do I get a list of all users for the dev login flow?
  phrasing_ops: 4
  slug: zulip-authentication-api
- baseURL_template: https://{subdomain}.zulipchat.com/api/v1
  baseurl_source: spec_template
  description: The bots API from Zulip — 1 operation(s) for bots.
  name: Zulip Bots API
  phrasing_intents:
  - id: get-bot-storage
    intent: Get a bot's stored data
    question: How do I read the data a bot has stored?
  - id: update-bot-storage
    intent: Store or update data for a bot
    question: How do I save data for a bot to read later?
  - id: remove-bot-storage
    intent: Delete a bot's stored data
    question: How do I clear a bot's stored data?
  phrasing_ops: 3
  slug: zulip-bots-api
- baseURL_template: https://{subdomain}.zulipchat.com/api/v1
  baseurl_source: spec_template
  description: The channels API from Zulip — 23 operation(s) for channels.
  name: Zulip Channels API
  phrasing_intents:
  - id: get-stream-id
    intent: Get a channel's ID from its name
    question: How do I get the numeric ID of a channel by its name?
  - id: add-default-stream
    intent: Add a channel to new users' default channels
    question: How do I make a new channel appear automatically in every new user's sidebar?
  - id: remove-default-stream
    intent: Remove a channel from new users' default channels
    question: How do I stop new users from seeing a particular channel in their default stream list?
  - id: get-stream-topics
    intent: List topics in a channel
    question: What topics exist in a channel I'm subscribed to?
  - id: get-subscriptions
    intent: List channels I'm subscribed to
    question: Which channels am I subscribed to?
  - id: subscribe
    intent: Subscribe to channels
    question: How do I subscribe a new user to a channel?
  - id: update-subscriptions
    intent: Add and remove subscriptions in one call
    question: Can I add some channels and remove others in a single request?
  - id: unsubscribe
    intent: Unsubscribe from channels
    question: How do I unsubscribe a user from a channel?
  phrasing_ops: 30
  slug: zulip-channels-api
- baseURL_template: https://{subdomain}.zulipchat.com/api/v1
  baseurl_source: spec_template
  description: The drafts API from Zulip — 4 operation(s) for drafts.
  name: Zulip Drafts API
  phrasing_intents:
  - id: get-drafts
    intent: List my unsent drafts
    question: Which drafts have I started but not sent yet?
  - id: create-drafts
    intent: Save a draft message
    question: How do I save a draft of a message I'm composing?
  - id: edit-draft
    intent: Edit an existing draft
    question: Can I change a draft after I've saved it?
  - id: delete-draft
    intent: Delete one draft
    question: Can I delete a single draft I no longer want?
  - id: get-saved-snippets
    intent: List my saved message snippets
    question: What saved snippets do I have for quick replies?
  - id: create-saved-snippet
    intent: Save a reusable message snippet
    question: How do I save a frequently used message as a snippet?
  - id: edit-saved-snippet
    intent: Edit a saved snippet
    question: Can I change the title or content of a saved snippet?
  - id: delete-saved-snippet
    intent: Delete a saved snippet
    question: Can I remove a saved snippet I no longer use?
  phrasing_ops: 8
  slug: zulip-drafts-api
- baseURL_template: https://{subdomain}.zulipchat.com/api/v1
  baseurl_source: spec_template
  description: The invites API from Zulip — 5 operation(s) for invites.
  name: Zulip Invites API
  phrasing_intents:
  - id: get-invites
    intent: List my organization's invitations
    question: Which email invitations and reusable links can I manage?
  - id: send-invites
    intent: Invite people to my organization
    question: How do I invite new users to my Zulip organization by email?
  - id: create-invite-link
    intent: Create a reusable invitation link
    question: How do I generate a link anyone can use to join my organization?
  - id: revoke-email-invite
    intent: Revoke an email invitation
    question: How do I cancel an email invitation I sent?
  - id: revoke-invite-link
    intent: Revoke a reusable invitation link
    question: How do I disable a reusable invite link?
  - id: resend-email-invite
    intent: Resend an email invitation
    question: How do I send an invitation again to someone who didn't accept it?
  phrasing_ops: 6
  slug: zulip-invites-api
- baseURL_template: https://{subdomain}.zulipchat.com/api/v1
  baseurl_source: spec_template
  description: The messages API from Zulip — 16 operation(s) for messages.
  name: Zulip Messages API
  phrasing_intents:
  - id: mark-all-as-read
    intent: Mark all unread messages as read
    question: How do I mark every unread message as read in Zulip?
  - id: mark-stream-as-read
    intent: Mark all messages in a channel as read
    question: How do I mark every unread message in a channel as read?
  - id: mark-topic-as-read
    intent: Mark all messages in a topic as read
    question: How do I mark every unread message in a topic as read?
  - id: get-messages
    intent: Fetch messages matching a narrow
    question: How do I fetch the messages in a narrow, like a topic or user?
  - id: send-message
    intent: Send a channel or direct message
    question: How do I send a message to a channel or to a user?
  - id: get-message-history
    intent: Get a message's edit history
    question: How do I see who edited a message and what they changed?
  - id: update-message-flags
    intent: Star or mark messages read
    question: How do I star a message or mark it read for myself?
  - id: update-message-flags-for-narrow
    intent: Star or mark messages read in a narrow
    question: How do I mark all messages in a narrow as read?
  phrasing_ops: 20
  slug: zulip-messages-api
- baseURL_template: https://{subdomain}.zulipchat.com/api/v1
  baseurl_source: spec_template
  description: The mobile API from Zulip — 6 operation(s) for mobile.
  name: Zulip Mobile API
  phrasing_intents:
  - id: test-notify
    intent: Send a test push notification to mobile devices
    question: How do I test that push notifications reach a user's mobile device?
  - id: e2ee-test-notify
    intent: Send an end-to-end encrypted test push notification
    question: How do I test end-to-end encrypted push notifications on my mobile device?
  - id: register-push-device
    intent: Register a mobile push device for encrypted notifications
    question: How do I register a push token so my app gets end-to-end encrypted notifications?
  - id: register-remote-push-device
    intent: Register a push device with the bouncer server
    question: How does a self-hosted Zulip server register a push device with the bouncer?
  - id: register-client-device
    intent: Register a logged-in mobile device
    question: What do I need to do before registering a mobile device for push notifications?
  - id: remove-client-device
    intent: Remove a registered mobile device
    question: How do I unregister a mobile device when a user logs out?
  phrasing_ops: 6
  slug: zulip-mobile-api
- baseURL_template: https://{subdomain}.zulipchat.com/api/v1
  baseurl_source: spec_template
  description: The navigation_views API from Zulip — 2 operation(s) for navigation_views.
  name: Zulip Navigation Views API
  phrasing_intents:
  - id: get-navigation-views
    intent: List my custom navigation views
    question: Which custom navigation views have I configured?
  - id: add-navigation-view
    intent: Add a custom navigation view
    question: How do I add a new navigation view for a custom URL hash?
  - id: edit-navigation-view
    intent: Rename or re-pin a navigation view
    question: Can I rename an existing navigation view?
  - id: remove-navigation-view
    intent: Remove a navigation view
    question: How do I remove a navigation view I no longer use?
  phrasing_ops: 4
  slug: zulip-navigation-views-api
- baseURL_template: https://{subdomain}.zulipchat.com/api/v1
  baseurl_source: spec_template
  description: The real_time_events API from Zulip — 4 operation(s) for real_time_events.
  name: Zulip Real Time Events API
  phrasing_intents:
  - id: get-events
    intent: Read events from an event queue
    question: How do I read new messages and events from a Zulip event queue?
  - id: delete-queue
    intent: Delete an event queue
    question: How do I unregister and delete an event queue?
  - id: register-queue
    intent: Register an event queue
    question: How do I register a long-lived event queue to receive real-time updates?
  - id: postRealTime
    intent: Create a real-time event stream
    question: How do I create a real-time stream of events for a narrow filter?
  - id: rest-error-handling
    intent: Handle common REST errors
    question: What error responses do Zulip REST endpoints return?
  phrasing_ops: 5
  slug: zulip-real-time-events-api
- baseURL_template: https://{subdomain}.zulipchat.com/api/v1
  baseurl_source: spec_template
  description: The reminders API from Zulip — 2 operation(s) for reminders.
  name: Zulip Reminders API
  phrasing_intents:
  - id: get-reminders
    intent: List my reminders
    question: What reminders have I scheduled to be sent to myself?
  - id: create-message-reminder
    intent: Schedule a reminder to myself
    question: How do I get a reminder sent to myself about a message I already sent?
  - id: delete-reminder
    intent: Cancel a scheduled reminder
    question: Can I cancel a reminder I scheduled before it goes out?
  phrasing_ops: 3
  slug: zulip-reminders-api
- baseURL_template: https://{subdomain}.zulipchat.com/api/v1
  baseurl_source: spec_template
  description: The scheduled_messages API from Zulip — 2 operation(s) for scheduled_messages.
  name: Zulip Scheduled Messages API
  phrasing_intents:
  - id: get-scheduled-messages
    intent: List my scheduled messages
    question: Which messages have I scheduled to send later?
  - id: create-scheduled-message
    intent: Schedule a message to send later
    question: How do I send a message at a set time in the future?
  - id: update-scheduled-message
    intent: Edit a scheduled message
    question: Can I change the text of a message I already scheduled?
  - id: delete-scheduled-message
    intent: Cancel a scheduled message
    question: Can I stop a scheduled message from being sent?
  phrasing_ops: 4
  slug: zulip-scheduled-messages-api
- baseURL_template: https://{subdomain}.zulipchat.com/api/v1
  baseurl_source: spec_template
  description: The server_and_organizations API from Zulip — 16 operation(s) for server_and_organizations.
  name: Zulip Server And Organizations API
  phrasing_intents:
  - id: upload-custom-emoji
    intent: Upload a custom emoji
    question: How do I add a custom emoji to my Zulip organization?
  - id: deactivate-custom-emoji
    intent: Deactivate a custom emoji
    question: How do I stop a custom emoji from being used?
  - id: get-custom-emoji
    intent: List custom emoji
    question: Which custom emoji are available in my organization?
  - id: get-presence
    intent: Get presence for all users
    question: Is everyone in the organization online right now?
  - id: get-realm-domains
    intent: List allowed email domains
    question: Which email domains are allowed to join my organization?
  - id: add-realm-domain
    intent: Add an allowed email domain
    question: How do I restrict new accounts to a specific email domain?
  - id: patch-realm-domain
    intent: Update subdomain allowance for a domain
    question: How do I change whether subdomains are allowed for an email domain?
  - id: delete-realm-domain
    intent: Remove an allowed email domain
    question: How do I stop a domain from being allowed to join?
  phrasing_ops: 24
  slug: zulip-server-and-organizations-api
- baseURL_template: https://{subdomain}.zulipchat.com/api/v1
  baseurl_source: spec_template
  description: The users API from Zulip — 29 operation(s) for users.
  name: Zulip Users API
  phrasing_intents:
  - id: get-attachments
    intent: List my uploaded attachments
    question: Which files have I uploaded to Zulip?
  - id: remove-attachment
    intent: Delete one of my uploaded files
    question: How do I delete a file I uploaded to Zulip?
  - id: get-users
    intent: List or fetch users in the organization
    question: Who are the users in my Zulip organization?
  - id: create-user
    intent: Create a new user account
    question: How do I add a new user to my organization through the API?
  - id: reactivate-user
    intent: Reactivate a deactivated user
    question: How do I bring a deactivated user back into my organization?
  - id: update-status-for-user
    intent: Set another user's status as admin
    question: Can an administrator change another user's status text?
  - id: get-user-status
    intent: Get a user's status
    question: What status is a user currently showing?
  - id: get-user-presence
    intent: Get a user's presence status
    question: Is a particular user online or away right now?
  phrasing_ops: 43
  slug: zulip-users-api
- baseURL_template: https://{subdomain}.zulipchat.com/api/v1
  baseurl_source: spec_template
  description: The webhooks API from Zulip — 1 operation(s) for webhooks.
  name: Zulip Webhooks API
  phrasing_intents:
  - id: zulip-outgoing-webhooks
    intent: Set up an outgoing webhook
    question: How do I get notified when certain messages are sent in Zulip?
  phrasing_ops: 1
  slug: zulip-webhooks-api
artifact_total: 42
asyncapis:
- description: The Zulip Events API delivers real-time updates from a Zulip server to a client via an HTTPS long-poll. Clients first register an event queue by calling POST /api/v1/register, then repeatedly call GET
  name: Zulip Events API
  slug: zulip-events-asyncapi
collections:
- collection_type: open
  name: Zulip REST authentication API
  slug: open-zulip-authentication-api
- collection_type: open
  name: Zulip REST authentication bots API
  slug: open-zulip-bots-api
- collection_type: open
  name: Zulip REST authentication channels API
  slug: open-zulip-channels-api
- collection_type: open
  name: Zulip REST authentication drafts API
  slug: open-zulip-drafts-api
- collection_type: open
  name: Zulip REST authentication invites API
  slug: open-zulip-invites-api
- collection_type: open
  name: Zulip REST authentication messages API
  slug: open-zulip-messages-api
- collection_type: open
  name: Zulip REST authentication mobile API
  slug: open-zulip-mobile-api
- collection_type: open
  name: Zulip REST authentication navigation_views API
  slug: open-zulip-navigation-views-api
- collection_type: open
  name: Zulip REST authentication real_time_events API
  slug: open-zulip-real-time-events-api
- collection_type: open
  name: Zulip REST authentication reminders API
  slug: open-zulip-reminders-api
- collection_type: open
  name: Zulip REST authentication scheduled_messages API
  slug: open-zulip-scheduled-messages-api
- collection_type: open
  name: Zulip REST authentication server_and_organizations API
  slug: open-zulip-server-and-organizations-api
- collection_type: open
  name: Zulip REST authentication users API
  slug: open-zulip-users-api
- collection_type: open
  name: Zulip REST authentication webhooks API
  slug: open-zulip-webhooks-api
- collection_type: open
  name: Zulip REST API
  slug: open-zulip
common:
- group: other
  href: https://artifacts.apis.io/zulip/capabilities/zulip-capability-edges.yml
  title: Zulip Business Capability Map
  type: CapabilityMap
  url: capabilities/zulip-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/zulip/plans/zulip-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zulip-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zulip/rate-limits/zulip-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zulip-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zulip/finops/zulip-finops.yml
  title: ''
  type: FinOps
  url: finops/zulip-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.zulip.com/rss.xml
- group: agent
  href: https://artifacts.apis.io/zulip/agentic-access/zulip-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zulip-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zulip/security/zulip-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zulip-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zulip/security/zulip-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zulip-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zulip/security/zulip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zulip-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zulip/authentication/zulip-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zulip-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zulip-by-kandra-labs
- group: company
  title: Zulip - Team Chat
  type: Website
  url: https://zulip.com/
- group: docs
  title: Zulip API Documentation
  type: Documentation
  url: https://zulip.com/api/
- group: build
  title: Zulip Integrations Overview
  type: Integrations
  url: https://zulip.com/api/integrations-overview
- group: build
  title: Zulip GitHub Organization
  type: GitHubOrganization
  url: https://github.com/zulip
- group: other
  href: https://artifacts.apis.io/zulip/compliance/zulip-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zulip-compliance.yml
created: '2026-01-02'
description: Zulip is an open-source team chat application with a unique topic-based threading model. Zulip's APIs power the web and mobile apps and provide REST endpoints, incoming webhooks, outgoing webhooks, and event-driven integrations to connect Zulip with external services.
finops:
- has_sources: false
  method: generated
  name: Zulip Finops
  primary_unit: request
  service_category: API
  slug: zulip-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zulip.png
layout: provider
modified: '2026-10-06'
name: Zulip
nav: Providers
network: true
overview: 'Zulip publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including REST API, Events API, Authentication API, and 14 more. Tagged areas include Collaboration, Messaging, Team Chat, and Webhook.


  The Zulip catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Zulip''s developer surface includes authentication, documentation, and 14 more developer resources.'
plans:
- name: Zulip Plans Pricing
  plan_count: 3
  slug: zulip-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Zulip Rate Limits
  slug: zulip-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Zulip — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: zulip-asyncapi-spectral-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.46
  coverage:
    artifact_dirs: 24
    catalog_earned: 36.8
    catalog_earned_first_party: 0.0
    catalog_gap: 78.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 11.4
    contract_quality: 58.5
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 21.4
  previous_composite: 33.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zulip/zulip-2026-06-20T201957.png
security:
- kind: authentication
  name: Zulip Authentication
  slug: zulip-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zulip Domain Security
  slug: zulip-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zulip Vulnerability Disclosure
  slug: zulip-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Zulip Trust Center
  slug: zulip-trust-center
  summary_line: HIPAA, GDPR
slug: zulip
tags:
- Collaboration
- Messaging
- Team Chat
- Webhook
website: https://zulip.com/
---
