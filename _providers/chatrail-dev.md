---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 5
  name: chatrail-dev Agentic Access
  operation_count: 104
  slug: chatrail-dev-agentic-access
  summary_line: 104 operations · 63 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://www.chatrail.dev
  baseurl_source: declared
  description: Optional, per connection, off by default.
  name: chatrail-dev AI API
  phrasing_intents:
  - id: post_v1_ai_credentials
    intent: Store an AI model credential
    question: How do I connect my own AI model provider?
  - id: get_v1_ai_credentials
    intent: List AI model credentials
    question: Which AI model credentials are stored?
  - id: delete_v1_ai_credentials__id_
    intent: Delete an AI model credential
    question: How do I remove an AI credential?
  - id: post_v1_ai_credentials__id__test
    intent: Test an AI model credential
    question: Can I check that my AI credential actually works?
  - id: put_v1_ai_policies__connection_
    intent: Set the AI policy for a connection
    question: How do I turn on AI for a connection?
  - id: get_v1_ai_policies__connection_
    intent: Get the AI policy for a connection
    question: Is AI turned on for a connection?
  - id: get_v1_ai_runs
    intent: List AI draft runs
    question: What AI drafts are pending review?
  - id: post_v1_ai_runs__id__send
    intent: Send an AI draft
    question: How do I send an AI draft through the message outbox?
  phrasing_ops: 10
  slug: chatrail-dev-ai-api
- baseURL: https://www.chatrail.dev
  baseurl_source: declared
  conformant_ops: 0
  description: Dashboard sign-in. Not used by API clients.
  name: chatrail-dev Auth API
  phrasing_intents:
  - id: get_v1_profile
    intent: Read my signed-in profile
    question: What display name and email are on my signed-in account?
  - id: patch_v1_profile
    intent: Change my display name
    question: How do I change the name shown on my account?
  - id: get_v1_profile_sessions
    intent: List my active sessions
    question: Which devices am I signed in to?
  - id: post_v1_profile_sessions_revoke-others
    intent: Sign out all other devices
    question: How do I sign out every device except the one I'm using?
  - id: delete_v1_profile_sessions__sessionId_
    intent: Sign out one device
    question: How do I sign out a specific device?
  - id: get_v1_profile_notification-preferences
    intent: Read my notification preferences
    question: Which notifications am I currently getting?
  - id: patch_v1_profile_notification-preferences
    intent: Change my notification preferences
    question: How do I stop getting billing usage notifications?
  - id: put_v1_profile_heard-from
    intent: Record how I heard about ChatRail
    question: How do I tell the product how I found it?
  phrasing_ops: 15
  slug: chatrail-dev-auth-api
- baseURL: https://www.chatrail.dev
  baseurl_source: declared
  conformant_ops: 0
  description: Checkout, the customer portal and Creem webhooks.
  name: chatrail-dev Billing API
  phrasing_intents:
  - id: get_v1_billing
    intent: Get the billing account
    question: What customer, subscription and status does Creem say my workspace has?
  - id: get_v1_billing_regional-price
    intent: Get regional prices for plans
    question: What does each plan cost in a given country?
  - id: get_v1_billing_plans
    intent: List paid plans with prices
    question: Which paid plans can I buy, and how much?
  - id: post_v1_billing_checkout
    intent: Start a checkout for a paid plan
    question: How do I start a checkout for a paid plan?
  - id: post_v1_billing_plan-change-check
    intent: Check whether a plan change is allowed
    question: Can I move to a different plan, and how many numbers would I lose?
  - id: post_v1_billing_portal
    intent: Open the customer portal
    question: How do I update my payment details or cancel?
  - id: get_v1_billing_crypto
    intent: Get crypto payment options
    question: Which crypto coins can I pay with?
  - id: post_v1_billing_crypto_checkout
    intent: Start a crypto checkout
    question: How do I buy prepaid months with crypto?
  phrasing_ops: 8
  slug: chatrail-dev-billing-api
- baseURL: https://www.chatrail.dev
  baseurl_source: declared
  description: WhatsApp numbers and their pairing lifecycle.
  name: chatrail-dev Connections API
  phrasing_intents:
  - id: patch_v1_connections__connection_
    intent: Change a WhatsApp connection's settings
    question: Can I stop incoming WhatsApp calls on a number?
  - id: get_v1_connections__connection_
    intent: Get a WhatsApp connection
    question: What settings does a WhatsApp connection have?
  - id: delete_v1_connections__connection_
    intent: Delete a WhatsApp connection
    question: Can I remove a WhatsApp connection?
  - id: get_v1_connections__connection__groups
    intent: List WhatsApp groups on a connection
    question: Which WhatsApp groups does a connection belong to?
  - id: post_v1_connections
    intent: Create a WhatsApp connection
    question: How do I link a WhatsApp number to ChatRail?
  - id: get_v1_connections
    intent: List WhatsApp connections
    question: Which WhatsApp connections do I have?
  - id: post_v1_connections__connection__pair
    intent: Begin pairing a WhatsApp connection
    question: How do I pair a WhatsApp number with a device?
  - id: get_v1_connections__connection__qr__grantId_
    intent: Redeem a WhatsApp QR pairing grant
    question: Can I redeem a QR grant to pair a WhatsApp number?
  phrasing_ops: 10
  slug: chatrail-dev-connections-api
- baseURL: https://www.chatrail.dev
  baseurl_source: declared
  description: Creating and running WhatsApp groups from a connected number.
  name: chatrail-dev Groups API
  phrasing_intents:
  - id: post_v1_connections__connection__groups
    intent: Create a WhatsApp group
    question: How do I create a WhatsApp group through my connected number?
  - id: get_v1_connections__connection__groups__group_
    intent: Get a WhatsApp group
    question: Who is in a WhatsApp group and what are its settings?
  - id: patch_v1_connections__connection__groups__group_
    intent: Update a WhatsApp group
    question: How do I rename a WhatsApp group or change who can edit it?
  - id: post_v1_connections__connection__groups__group__participants
    intent: Add, remove or promote group members
    question: How do I add people to a WhatsApp group?
  - id: get_v1_connections__connection__groups__group__invite
    intent: Get a WhatsApp group invite link
    question: How do I get a link to invite people to a WhatsApp group?
  - id: post_v1_connections__connection__groups__group__invite_revoke
    intent: Revoke a WhatsApp group invite link
    question: How do I invalidate a WhatsApp group invite link?
  - id: post_v1_connections__connection__groups__group__leave
    intent: Leave a WhatsApp group
    question: How do I leave a WhatsApp group with my connected number?
  phrasing_ops: 7
  slug: chatrail-dev-groups-api
- baseURL: https://www.chatrail.dev
  baseurl_source: declared
  description: Called by the transport, not by you.
  name: chatrail-dev Internal API
  phrasing_intents:
  - id: post_v1_billing_creem_webhook
    intent: Receive Creem billing webhook
    question: How does Creem notify me of a payment?
  - id: post_v1_billing_nowpayments_webhook
    intent: Receive NOWPayments payment notifications
    question: How does NOWPayments notify me of a payment?
  - id: post_v1_provider__providerName___token_
    intent: Handle a WhatsApp transport callback
    question: How does the WhatsApp transport call my endpoint?
  - id: post_v1_provider__providerName__sessions__sessionId_
    intent: Accept signed WhatsApp session events
    question: How do I accept signed WhatsApp session events?
  phrasing_ops: 4
  slug: chatrail-dev-internal-api
- baseURL: https://www.chatrail.dev
  baseurl_source: declared
  description: Workspace tools for a coding assistant.
  name: chatrail-dev MCP API
  phrasing_intents:
  - id: post_v1_mcp
    intent: Send a message over MCP
    question: How do I send a message over MCP with a workspace API key?
  - id: get_v1_mcp_tools
    intent: List MCP tools
    question: Which MCP tools are available for setup?
  phrasing_ops: 2
  slug: chatrail-dev-mcp-api
- baseURL: https://www.chatrail.dev
  baseurl_source: declared
  description: Sending, delivery state and export.
  name: chatrail-dev Messages API
  phrasing_intents:
  - id: post_v1_messages_text
    intent: Send a WhatsApp message
    question: How do I send a text message to a customer over WhatsApp?
  - id: get_v1_messages
    intent: List sent and received messages
    question: What messages have been sent or received on a connection?
  - id: get_v1_messages__id_
    intent: Get a message
    question: What does a specific message say and what is its status?
  - id: patch_v1_messages__id_
    intent: Edit a sent message
    question: Can I edit a text message I already sent?
  - id: post_v1_messages__id__cancel
    intent: Cancel a scheduled message
    question: Can I cancel a message before it reaches WhatsApp?
  - id: post_v1_messages__id__reactions
    intent: React to a message
    question: Can I add a reaction emoji to a message?
  - id: post_v1_messages__id__read
    intent: Mark a message read
    question: How do I show a sender that I've read their message?
  - id: post_v1_connections__connection__presence
    intent: Show typing in a chat
    question: How do I show someone I'm typing a reply?
  phrasing_ops: 15
  slug: chatrail-dev-messages-api
- baseURL: https://www.chatrail.dev
  baseurl_source: declared
  conformant_ops: 0
  description: Health and metrics.
  name: chatrail-dev Operational API
  phrasing_intents:
  - id: get_healthz
    intent: Check liveness
    question: Is the service up?
  - id: get_healthz_worker
    intent: Check the worker heartbeat
    question: Has the background worker heartbeat in the last five minutes?
  - id: get_readyz
    intent: Check readiness
    question: Are the dependencies up before traffic hits me?
  - id: get_metrics
    intent: Get Prometheus metrics
    question: Where do I get metrics for the service?
  - id: get_v1_openapi_json
    intent: Get the API documentation
    question: Where do I get the OpenAPI document for the API?
  phrasing_ops: 5
  slug: chatrail-dev-operational-api
- baseURL: https://www.chatrail.dev
  baseurl_source: declared
  description: People who asked not to be messaged. Sends to them are refused.
  name: chatrail-dev Opt Outs API
  phrasing_intents:
  - id: get_v1_opt-outs
    intent: List numbers on the opt-out list
    question: Which phone numbers have opted out of receiving my WhatsApp messages?
  - id: post_v1_opt-outs
    intent: Add a number to the opt-out list
    question: How do I stop sending WhatsApp messages to someone who asked me to?
  - id: delete_v1_opt-outs__phone_
    intent: Remove a number from the opt-out list
    question: How do I let someone hear from me again after they opted out?
  phrasing_ops: 3
  slug: chatrail-dev-opt-outs-api
- baseURL: https://www.chatrail.dev
  baseurl_source: declared
  description: Recurring sends.
  name: chatrail-dev Schedules API
  phrasing_intents:
  - id: post_v1_schedules
    intent: Create a recurring WhatsApp schedule
    question: How do I send the same WhatsApp message every day?
  - id: get_v1_schedules
    intent: List scheduled recurring messages
    question: Which recurring WhatsApp schedules are set up?
  - id: get_v1_schedules__id_
    intent: Get a recurring schedule
    question: What recurrence and message does a particular schedule use?
  - id: post_v1_schedules__id__pause
    intent: Pause a recurring schedule
    question: How do I stop a recurring schedule without deleting it?
  - id: post_v1_schedules__id__resume
    intent: Resume a paused recurring schedule
    question: Can I restart a schedule that was paused?
  - id: post_v1_schedules__id__cancel
    intent: Cancel a recurring schedule
    question: How do I permanently stop a recurring schedule?
  phrasing_ops: 6
  slug: chatrail-dev-schedules-api
- baseURL: https://www.chatrail.dev
  baseurl_source: declared
  description: Membership and invitations. Dashboard sessions only.
  name: chatrail-dev Team API
  phrasing_intents:
  - id: get_v1_members
    intent: List team members and pending invites
    question: Who are the members of my workspace and which invitations are still open?
  - id: post_v1_members_invitations
    intent: Invite someone to the workspace
    question: How do I invite a new person to my workspace?
  - id: delete_v1_members_invitations__id_
    intent: Revoke a pending invitation
    question: How do I cancel an invitation that hasn't been accepted yet?
  - id: post_v1_members_invitations__id__resend
    intent: Resend a pending invitation
    question: How do I send an invitation link again to someone who never got it?
  - id: post_v1_members_accept
    intent: Accept a workspace invitation
    question: How do I accept an invitation to join a workspace?
  - id: patch_v1_members__id_
    intent: Change a member's role
    question: How do I promote or demote an existing member?
  - id: delete_v1_members__id_
    intent: Remove a member from the workspace
    question: How do I remove someone from my workspace?
  phrasing_ops: 7
  slug: chatrail-dev-team-api
- baseURL: https://www.chatrail.dev
  baseurl_source: declared
  description: Where inbound events and delivery updates are sent.
  name: chatrail-dev Webhooks API
  phrasing_intents:
  - id: post_v1_webhook-endpoints
    intent: Register a webhook endpoint
    question: How do I start receiving WhatsApp delivery and read receipts?
  - id: get_v1_webhook-endpoints
    intent: List webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: delete_v1_webhook-endpoints__id_
    intent: Delete a webhook endpoint
    question: Can I remove a webhook endpoint I no longer use?
  - id: post_v1_webhook-endpoints__id__enable
    intent: Re-enable a disabled webhook endpoint
    question: My webhook failed 50 times in a row, how do I turn it back on?
  phrasing_ops: 4
  slug: chatrail-dev-webhooks-api
- baseURL: https://www.chatrail.dev
  baseurl_source: declared
  description: Identity, credentials, plan and usage.
  name: chatrail-dev Workspace API
  phrasing_intents:
  - id: get_v1_whoami
    intent: Confirm my credential
    question: Which scopes does my current credential have?
  - id: get_v1_workspace
    intent: Get my workspace details
    question: What plan is my workspace on?
  - id: patch_v1_workspace
    intent: Rename my workspace
    question: Can I change the display name of my workspace?
  - id: get_v1_usage
    intent: Get message usage counts
    question: How many messages have I sent this month?
  - id: post_v1_api-keys
    intent: Issue a new API key
    question: How do I create an API key with limited scopes?
  - id: get_v1_api-keys
    intent: List my API keys
    question: Which API keys have I issued?
  - id: post_v1_api-keys__id__revoke
    intent: Revoke an API key
    question: Can I permanently disable an API key I no longer use?
  - id: post_v1_api-keys__id__rotate
    intent: Rotate an API key
    question: How do I rotate an API key to replace it?
  phrasing_ops: 8
  slug: chatrail-dev-workspace-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/chatrail-dev/capabilities/chatrail-dev-capability-edges.yml
  title: chatrail-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/chatrail-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/chatrail-dev/agentic-access/chatrail-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chatrail-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/chatrail-dev/rate-limits/chatrail-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chatrail-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/chatrail-dev/rules/chatrail-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/chatrail-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/chatrail-dev/vocabulary/chatrail-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chatrail-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chatrail-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/chatrail-dev/changelog/chatrail-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chatrail-dev-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.chatrail.dev/security
- group: auth
  href: https://artifacts.apis.io/chatrail-dev/authentication/chatrail-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chatrail-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/chatrail-dev/errors/chatrail-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chatrail-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chatrail-dev/conformance/chatrail-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chatrail-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chatrail-dev/llms/chatrail-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chatrail-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/chatrail-dev/mcp/chatrail-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chatrail-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/chatrail-dev/well-known/chatrail-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chatrail-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/chatrail-dev/well-known/chatrail-dev-chatrail-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chatrail-dev-chatrail-security.txt
- group: agent
  href: https://artifacts.apis.io/chatrail-dev/well-known/chatrail-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chatrail-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/chatrail-dev/hosts/chatrail-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chatrail-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/chatrail-dev/vendors/chatrail-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chatrail-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/chatrail-dev/packages/chatrail-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/chatrail-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/chatrail-dev/packages/chatrail-dev-packages.yml
  title: ''
  type: Packages
  url: packages/chatrail-dev-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.chatrail.dev/webhooks
- group: operate
  title: ''
  type: StatusPage
  url: https://www.chatrail.dev/status
- group: auth
  title: ''
  type: Security
  url: https://www.chatrail.dev/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.chatrail.dev/changelog
- group: auth
  href: https://artifacts.apis.io/chatrail-dev/security/chatrail-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/chatrail-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/chatrail-dev/security/chatrail-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chatrail-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chatrail-dev/security/chatrail-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chatrail-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chatrail.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.chatrail.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://www.chatrail.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.chatrail.dev/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.chatrail.dev/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.chatrail.dev/help
- group: company
  title: ''
  type: Blog
  url: https://www.chatrail.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chatrail
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chatrail.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chatrail.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chatrail.dev/privacy
- group: commercial
  href: https://artifacts.apis.io/chatrail-dev/terms/chatrail-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chatrail-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chatrail-dev/privacy/chatrail-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chatrail-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chatrail-dev/eligibility/chatrail-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chatrail-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chatrail-dev/ai-preferences/chatrail-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chatrail-dev-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chatrail/chatrail_mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://chatrail.dev/.well-known/agent-skills/index.json
created: '2026-10-30'
description: ChatRail provides a context‑aware WhatsApp API for developers, enabling them to send alerts, receive replies, and enrich messages with AI‑generated answers based on attached data. The service uses WhatsApp Linked Devices (the same connection as WhatsApp Web) and does not require Meta Business Platform approval. ChatRail is published by Cortex Software Services Ltd and offers webhooks, a free sandbox, pricing plans, and extensive documentation.
image: https://www.chatrail.dev/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.chatrail.dev.
  name: chatrail-dev MCP Server
  slug: chatrail-dev-mcp-yml
modified: '2026-10-30'
name: chatrail-dev
nav: Providers
network: true
overview: 'chatrail-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including AI API, Auth API, Billing API, and 11 more. Tagged areas include WhatsApp, Messaging, Artificial Intelligence, and Developers.


  The chatrail-dev catalog on APIs.io includes 1 Spectral governance ruleset.


  chatrail-dev''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 37 more developer resources.'
random_paper: 4
rate_limits:
- limit_count: 1
  name: chatrail-dev Rate Limits
  slug: chatrail-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: chatrail-dev API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: chatrail-dev-rules
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.24
  coverage:
    artifact_dirs: 35
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 51.7
    developer_ergonomics: 69.1
    discoverability: 76.7
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chatrail-dev/chatrail-dev-2026-11-03T123916.png
security:
- kind: authentication
  name: chatrail-dev Authentication
  slug: chatrail-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: chatrail-dev Domain Security
  slug: chatrail-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: chatrail-dev Vulnerability Disclosure
  slug: chatrail-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: chatrail-dev Trust Center
  slug: chatrail-dev-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: send-message
  slug: chatrail-dev-send_message
  url: https://artifacts.apis.io/chatrail-dev/skills/chatrail-dev-send_message.md
slug: chatrail-dev
tags:
- WhatsApp
- Messaging
- Artificial Intelligence
- Developers
website: https://chatrail.dev/
---
