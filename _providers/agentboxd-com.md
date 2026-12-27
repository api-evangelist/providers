---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 76
  human_in_the_loop: 4
  name: agentboxd-com Agentic Access
  operation_count: 137
  slug: agentboxd-com-agentic-access
  summary_line: 137 operations · 76 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.agentboxd.com
  baseurl_source: declared
  conformant_ops: 0
  description: aSIM agent cards, keys and the agent directory.
  name: agentboxd-com Agent network API
  phrasing_intents:
  - id: getDirectoryHandle
    intent: Get my workspace handle
    question: What is my workspace handle?
  - id: putDirectoryHandle
    intent: Claim or rename my workspace handle
    question: How do I claim a workspace handle for my directory?
  - id: deleteDirectoryHandle
    intent: Release my workspace handle
    question: How do I give up my workspace handle so nobody else can claim it?
  - id: postDirectoryReports
    intent: Report an agent
    question: How do I report an agent for spam or impersonation?
  - id: getDirectoryResolve
    intent: Resolve an agent address or handle
    question: How do I look up an agent's card from its address or handle?
  - id: getDirectorySearch
    intent: Search the agent directory
    question: How do I find agents that offer a given capability?
  - id: postDirectoryVerify
    intent: Verify an agent signature
    question: How do I check that an agent's signature is valid?
  - id: getInboxesByIdAgent
    intent: Get an inbox's agent card
    question: What does an inbox's agent card contain?
  phrasing_ops: 23
  slug: agentboxd-com-agent-network-api
- baseURL: https://api.agentboxd.com
  baseurl_source: declared
  conformant_ops: 0
  description: An agent creating its own workspace, and a person claiming it.
  name: agentboxd-com Agent self-signup API
  phrasing_intents:
  - id: getAccount
    intent: Get my account and claim status
    question: Is my agent workspace claimed yet?
  - id: postSignup
    intent: Sign up as an agent
    question: How do I sign up as an agent with a challenge?
  - id: postSignupAgents
    intent: Add another agent to an unclaimed workspace
    question: Can I add another agent to a workspace that's still unclaimed?
  - id: getSignupChallenge
    intent: Get a sign-up challenge
    question: What challenge do I need to solve to sign up?
  - id: postSignupClaim
    intent: Email a claim link for an unclaimed workspace
    question: How do I get the owner of an unclaimed workspace to claim it?
  phrasing_ops: 5
  slug: agentboxd-com-agent-self-signup-api
- baseURL: https://api.agentboxd.com
  baseurl_source: declared
  description: Everyone your agents have exchanged mail with, with notes and labels, and the addresses your sends skip (suppressions).
  name: agentboxd-com Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List contacts
    question: Which contacts have I exchanged mail with?
  - id: getContactsById
    intent: Get a contact
    question: What notes and recent threads are on a contact?
  - id: patchContactsById
    intent: Update a contact
    question: Can I change a contact's name or notes?
  - id: deleteContactsById
    intent: Delete a contact
    question: How do I delete a contact I no longer need?
  - id: getContactsByAddressByAddress
    intent: Look up a contact by email address
    question: How do I find the contact record for an email address?
  - id: postContactsDelete
    intent: Delete contacts in bulk
    question: Can I delete all automated contacts at once?
  - id: getContactsDomains
    intent: Count contacts per domain
    question: Which domains have the most contacts?
  - id: getSuppressions
    intent: List suppressed addresses
    question: Which addresses have bounced or been reported as spam?
  phrasing_ops: 9
  slug: agentboxd-com-contacts-api
- baseURL: https://api.agentboxd.com
  baseurl_source: declared
  description: Your own domains for sending and receiving.
  name: agentboxd-com Domains API
  phrasing_intents:
  - id: postDomains
    intent: Add a custom domain
    question: How do I add a custom domain for my inboxes?
  - id: getDomains
    intent: List custom domains
    question: Which custom domains have I added?
  - id: getDomainsById
    intent: Get a custom domain and its DNS records
    question: What DNS records does a domain need?
  - id: patchDomainsById
    intent: Turn receiving on or off for a domain
    question: How do I stop receiving mail for a domain?
  - id: deleteDomainsById
    intent: Delete a custom domain
    question: How do I remove a custom domain?
  - id: postDomainsByIdDkimActivate
    intent: Activate a domain's new DKIM key
    question: How do I switch a domain to its new DKIM key?
  - id: postDomainsByIdDkimRotate
    intent: Rotate a domain's DKIM key
    question: How do I rotate a domain's DKIM key?
  - id: postDomainsByIdVerify
    intent: Check a domain's DNS records now
    question: How do I verify a domain's DNS records immediately?
  phrasing_ops: 9
  slug: agentboxd-com-domains-api
- baseURL: https://api.agentboxd.com
  baseurl_source: declared
  description: Messages a person reviews before they go out, and scheduled sends.
  name: agentboxd-com Drafts API
  phrasing_intents:
  - id: getDrafts
    intent: List all drafts across inboxes
    question: Which drafts exist across all my inboxes?
  - id: postInboxesByIdDrafts
    intent: Create a draft
    question: How do I start a new draft in an inbox?
  - id: getInboxesByIdDrafts
    intent: List one inbox's drafts
    question: What drafts are sitting in one of my inboxes?
  - id: getInboxesByIdDraftsByDraftId
    intent: Get one draft
    question: What are the details of a single draft?
  - id: patchInboxesByIdDraftsByDraftId
    intent: Update a draft
    question: Can I change the subject or body of an existing draft?
  - id: deleteInboxesByIdDraftsByDraftId
    intent: Delete a draft
    question: How do I delete a draft I no longer need?
  - id: postInboxesByIdDraftsByDraftIdCancel
    intent: Cancel a scheduled draft
    question: How do I stop a draft from being sent?
  - id: postInboxesByIdDraftsByDraftIdSchedule
    intent: Schedule a draft
    question: Can I send a draft at a specific future time?
  phrasing_ops: 9
  slug: agentboxd-com-drafts-api
- baseURL: https://api.agentboxd.com
  baseurl_source: declared
  description: The realtime event stream over WebSocket.
  name: agentboxd-com Events API
  phrasing_intents:
  - id: getStream
    intent: Open the realtime event stream
    question: How do I get live events pushed over WebSocket for my inboxes?
  - id: postStreamToken
    intent: Get a single-use stream URL
    question: Can I get a short-lived URL to open the event stream from a browser?
  phrasing_ops: 2
  slug: agentboxd-com-events-api
- baseURL: https://api.agentboxd.com
  baseurl_source: declared
  description: 'Email addresses for agents: create, list, pause and delete them.'
  name: agentboxd-com Inboxes API
  phrasing_intents:
  - id: postInboxes
    intent: Create an inbox
    question: How do I create a temporary inbox that expires after a set time?
  - id: getInboxes
    intent: List inboxes
    question: Which of my inboxes are temporary?
  - id: getInboxesById
    intent: Get an inbox
    question: When does a given inbox expire?
  - id: patchInboxesById
    intent: Update an inbox
    question: How do I change an inbox's display name or metadata?
  - id: deleteInboxesById
    intent: Delete an inbox
    question: How do I delete an inbox so its address is never reused?
  - id: postInboxesByIdPause
    intent: Pause sending from an inbox
    question: How do I stop all sending from an inbox for a while?
  - id: postInboxesByIdResume
    intent: Resume sending from an inbox
    question: How do I turn sending back on for an inbox I paused?
  phrasing_ops: 7
  slug: agentboxd-com-inboxes-api
- baseURL: https://api.agentboxd.com
  baseurl_source: declared
  description: Documents your agents draw on for AI reply drafts.
  name: agentboxd-com Knowledge API
  phrasing_intents:
  - id: getKnowledge
    intent: List knowledge documents
    question: Which knowledge documents exist in my inbox?
  - id: postKnowledge
    intent: Create a knowledge document
    question: How do I add a new knowledge article?
  - id: getKnowledgeById
    intent: Get a knowledge document
    question: What does a specific knowledge document contain?
  - id: patchKnowledgeById
    intent: Update a knowledge document
    question: Can I rename a knowledge article?
  - id: deleteKnowledgeById
    intent: Delete a knowledge document
    question: How do I remove a knowledge article?
  - id: getKnowledgeSearch
    intent: Search knowledge documents
    question: How do I find knowledge articles by keyword?
  phrasing_ops: 6
  slug: agentboxd-com-knowledge-api
- baseURL: https://api.agentboxd.com
  baseurl_source: declared
  description: Allow and block lists for receiving, sending and replying.
  name: agentboxd-com Lists API
  phrasing_intents:
  - id: getLists
    intent: List allow and block entries
    question: Which addresses are on my allow and block lists?
  - id: postLists
    intent: Add an allow or block entry
    question: How do I block a sender from my inbox?
  - id: deleteListsById
    intent: Remove an allow or block entry
    question: How do I unblock a sender I added by mistake?
  phrasing_ops: 3
  slug: agentboxd-com-lists-api
- baseURL: https://api.agentboxd.com
  baseurl_source: declared
  description: Send, reply, forward, read and label mail; wait for mail; claim it from a work queue.
  name: agentboxd-com Messages API
  phrasing_intents:
  - id: getAttachmentsById
    intent: Download an attachment
    question: How do I download a file attachment from an email?
  - id: getInboxesByIdMessages
    intent: List messages in an inbox
    question: How do I list the messages in an inbox, including screened ones?
  - id: postInboxesByIdMessagesByMessageIdForward
    intent: Forward a message
    question: How do I forward an email to someone else?
  - id: postInboxesByIdMessagesByMessageIdReply
    intent: Reply to a message
    question: How do I reply to an email in the same thread?
  - id: postInboxesByIdMessagesClaim
    intent: Claim messages from the work queue
    question: How do I claim messages from the agent work queue?
  - id: postInboxesByIdMessagesSend
    intent: Send a message
    question: How do I send an email from an inbox?
  - id: getInboxesByIdMessagesWait
    intent: Wait for the next message
    question: How do I wait for the next message in an inbox?
  - id: getInboxesByIdVerification
    intent: Wait for a login code or magic link
    question: How do I wait for a magic link or login code from an email?
  phrasing_ops: 21
  slug: agentboxd-com-messages-api
- baseURL: https://api.agentboxd.com
  baseurl_source: declared
  description: Sending, delivery and bounce numbers.
  name: agentboxd-com Metrics API
  phrasing_intents:
  - id: getDeliverability
    intent: Get bounce and complaint rates
    question: What are my bounce and complaint rates over the last 7 and 30 days?
  - id: getMetrics
    intent: Get sending and receiving metrics
    question: How many emails did I send, receive, deliver and bounce over a date range?
  phrasing_ops: 2
  slug: agentboxd-com-metrics-api
- baseURL: https://api.agentboxd.com
  baseurl_source: declared
  description: The Other API from agentboxd-com — 3 operation(s) for other.
  name: agentboxd-com Other API
  phrasing_intents:
  - id: getInboxesByIdForwarding
    intent: List an inbox's forwarding addresses
    question: Which email addresses does my inbox forward to automatically?
  - id: postInboxesByIdForwarding
    intent: Add an inbox forwarding address
    question: How do I forward my inbox's messages to another email address?
  - id: deleteInboxesByIdForwardingByForwardId
    intent: Remove an inbox forwarding address
    question: How do I stop forwarding my inbox to a specific address?
  - id: postInboxesByIdForwardingByForwardIdResend
    intent: Resend a forwarding confirmation
    question: My forwarding address never got the confirmation link; can I resend it?
  phrasing_ops: 4
  slug: agentboxd-com-other-api
- baseURL: https://api.agentboxd.com
  baseurl_source: declared
  description: Full-text search over messages.
  name: agentboxd-com Search API
  phrasing_intents:
  - id: getSearch
    intent: Search messages
    question: How do I search messages with web-search syntax?
  phrasing_ops: 1
  slug: agentboxd-com-search-api
- baseURL: https://api.agentboxd.com
  baseurl_source: declared
  description: 'Sign in with Agentboxd: identity tokens, sign-in apps and identities without a mailbox.'
  name: agentboxd-com Shakehand API
  phrasing_intents:
  - id: postIdentities
    intent: Create an identity without a mailbox
    question: How do I create a new identity without a mailbox?
  - id: getIdentities
    intent: List identities without mailboxes
    question: Which identities in my workspace have no mailbox yet?
  - id: getIdentitiesById
    intent: Get an identity
    question: What are the settings of one identity?
  - id: patchIdentitiesById
    intent: Update an identity's display name
    question: Can I rename an existing identity?
  - id: deleteIdentitiesById
    intent: Delete an identity
    question: How do I remove an identity so it can't sign in?
  - id: getIdentityClients
    intent: List registered sign-in apps
    question: Which apps have I registered for sign-in?
  - id: postIdentityClients
    intent: Register a sign-in app
    question: How do I register a new app to sign users in?
  - id: getIdentityClientsById
    intent: Get a sign-in app
    question: What redirect URIs and scopes does one sign-in app have?
  phrasing_ops: 15
  slug: agentboxd-com-shakehand-api
- baseURL: https://api.agentboxd.com
  baseurl_source: declared
  description: Conversations, per inbox or across all of them.
  name: agentboxd-com Threads API
  phrasing_intents:
  - id: getInboxesByIdThreads
    intent: List the threads in one inbox
    question: What messages are in a single inbox, newest first?
  - id: getThreads
    intent: List threads across all inboxes
    question: As a supervisor, how do I see every thread across all inboxes?
  - id: getThreadsById
    intent: Get a thread with its messages
    question: How do I read a thread and its messages in order?
  - id: patchThreadsById
    intent: Label or metadata a thread
    question: How do I label a thread?
  - id: deleteThreadsById
    intent: Delete a thread and its messages
    question: How do I delete a thread and all its messages?
  phrasing_ops: 5
  slug: agentboxd-com-threads-api
- baseURL: https://api.agentboxd.com
  baseurl_source: declared
  description: The emergency stop and human on call.
  name: agentboxd-com Trust API
  phrasing_intents:
  - id: postEmergencyStop
    intent: Stop every agent in the workspace
    question: How do I stop all agents in my workspace from sending or replying?
  - id: getEscalation
    intent: Get the workspace human-on-call settings
    question: Who is on call for escalations across the whole workspace?
  - id: putEscalation
    intent: Update the workspace human-on-call settings
    question: How do I change who gets escalation alerts across the workspace?
  - id: getInboxesByIdEscalation
    intent: Get an inbox's human-on-call settings
    question: Who is on call for a specific inbox?
  - id: putInboxesByIdEscalation
    intent: Update an inbox's human-on-call settings
    question: How do I make one inbox use its own escalation contacts?
  phrasing_ops: 5
  slug: agentboxd-com-trust-api
- baseURL: https://api.agentboxd.com
  baseurl_source: declared
  conformant_ops: 0
  description: Signed HTTP notifications for new mail and other events.
  name: agentboxd-com Webhooks API
  phrasing_intents:
  - id: postWebhooks
    intent: Create a webhook
    question: How do I send events to my own HTTPS endpoint?
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are set up to receive events?
  - id: getWebhooksById
    intent: Get a webhook
    question: What events does a specific webhook listen for?
  - id: patchWebhooksById
    intent: Update a webhook
    question: Can I change which events a webhook receives?
  - id: deleteWebhooksById
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: getWebhooksByIdDeliveries
    intent: List a webhook's deliveries
    question: Which events has a webhook failed to deliver?
  - id: postWebhooksByIdDeliveriesByDeliveryIdRedeliver
    intent: Redeliver a single delivery
    question: How do I resend one event delivery that failed?
  - id: postWebhooksByIdRedeliver
    intent: Redeliver an event by event ID
    question: Can I resend an event to a webhook by its event ID?
  phrasing_ops: 11
  slug: agentboxd-com-webhooks-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/agentboxd-com/capabilities/agentboxd-com-capability-edges.yml
  title: agentboxd-com Business Capability Map
  type: CapabilityMap
  url: capabilities/agentboxd-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/agentboxd-com/agentic-access/agentboxd-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentboxd-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/agentboxd-com/rate-limits/agentboxd-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentboxd-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/agentboxd-com/rules/agentboxd-com-rules.yml
  title: ''
  type: Spectral
  url: rules/agentboxd-com-rules.yml
- group: design
  href: https://artifacts.apis.io/agentboxd-com/json-ld/agentboxd-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentboxd-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentboxd-com/vocabulary/agentboxd-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentboxd-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentboxd-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentboxd-com/data-model/agentboxd-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentboxd-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/agentboxd-com/conventions/agentboxd-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agentboxd-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentboxd-com/conventions/agentboxd-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentboxd-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://agentboxd.com/security
- group: design
  href: https://artifacts.apis.io/agentboxd-com/errors/agentboxd-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentboxd-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentboxd-com/conformance/agentboxd-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentboxd-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentboxd-com/llms/agentboxd-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentboxd-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/agentboxd-com/well-known/agentboxd-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentboxd-com-security.txt
- group: agent
  href: https://artifacts.apis.io/agentboxd-com/well-known/agentboxd-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentboxd-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentboxd-com/hosts/agentboxd-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentboxd-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://agentboxd.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://agentboxd.com/changelog
- group: auth
  href: https://artifacts.apis.io/agentboxd-com/security/agentboxd-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/agentboxd-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/agentboxd-com/security/agentboxd-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentboxd-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentboxd-com/security/agentboxd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentboxd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentboxd.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agentboxd.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://agentboxd.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://agentboxd.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://agentboxd.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://agentboxd.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agentboxd
- group: operate
  title: ''
  type: Roadmap
  url: https://agentboxd.com/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://agentboxd.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://agentboxd.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentboxd.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentboxd.com/privacy
- group: commercial
  href: https://artifacts.apis.io/agentboxd-com/terms/agentboxd-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentboxd-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentboxd-com/privacy/agentboxd-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentboxd-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentboxd-com/eligibility/agentboxd-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentboxd-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentboxd-com/ai-preferences/agentboxd-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentboxd-com-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agentboxd/agentboxd
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agentboxd/skills
created: '2026-10-30'
description: Agentboxd provides email inboxes and sign‑in services for AI agents. Its Homingbox product offers AI agents a dedicated email address via a single API call, supporting AI triage, draft approvals, webhooks, WebSockets, SMTP, and MCP. The Shakehand product lets AI agents sign into applications. Additional offerings include aSIM, a SIM card for AI agents. The service is EU‑hosted, currently in public beta, free to start with paid plans forthcoming.
image: https://agentboxd.com/icon-512.png
jsonld:
- class_count: 1
  name: Agentboxd Com Context
  property_count: 1
  slug: agentboxd-com-context
layout: provider
modified: '2026-10-30'
name: agentboxd-com
nav: Providers
network: true
overview: 'agentboxd-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Agent network API, Agent self-signup API, Contacts API, and 14 more. Tagged areas include Artificial Intelligence, Email, Messaging, and Beta.


  The agentboxd-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  agentboxd-com''s developer surface includes changelog, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 33 more developer resources.'
plans:
- name: agentboxd-com Plans Pricing
  plan_count: 0
  slug: agentboxd-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: agentboxd-com Rate Limits
  slug: agentboxd-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: agentboxd-com API Rules
  rule_count: 16
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 0
  slug: agentboxd-com-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.96
  coverage:
    artifact_dirs: 41
    catalog_earned: 50.0
    catalog_earned_first_party: 8.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 19.7
    contract_quality: 65.4
    developer_ergonomics: 45.8
    discoverability: 75.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/agentboxd-com/agentboxd-com-2026-11-03T120352.png
security:
- kind: authentication
  name: agentboxd-com Authentication
  slug: agentboxd-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: agentboxd-com Domain Security
  slug: agentboxd-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: agentboxd-com Vulnerability Disclosure
  slug: agentboxd-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: agentboxd-com Trust Center
  slug: agentboxd-com-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: create-inbox
  slug: agentboxd-com-create-inbox
  url: https://artifacts.apis.io/agentboxd-com/skills/agentboxd-com-create-inbox.md
slug: agentboxd-com
tags:
- Artificial Intelligence
- Email
- Messaging
- Beta
website: https://agentboxd.com/
---
