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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 3
  name: mails-ai Agentic Access
  operation_count: 74
  slug: mails-ai-agentic-access
  summary_line: 74 operations · 38 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.mails.ai
  baseurl_source: declared
  description: Identify the current API key.
  name: mails-ai Account API
  phrasing_intents:
  - id: getMe
    intent: Identify the current API key
    question: Which workspace and agent is my current API key bound to?
  phrasing_ops: 1
  slug: mails-ai-account-api
- baseURL: https://api.mails.ai
  baseurl_source: declared
  description: Per-agent email identities and their sending policy.
  name: mails-ai Agents API
  phrasing_intents:
  - id: createAgent
    intent: Create a send-and-receive agent
    question: How do I create an agent with its own email address?
  - id: listAgents
    intent: List my workspace's agents
    question: Which send-and-receive agents does my workspace have?
  - id: getAgent
    intent: Retrieve an agent
    question: What are the details of a specific agent?
  - id: updateAgent
    intent: Update an agent
    question: How do I pause an agent so it stops sending mail?
  - id: archiveAgent
    intent: Archive an agent
    question: How do I stop an agent from sending mail permanently?
  - id: verifyAgentForwarding
    intent: Test an agent's forwarding
    question: How do I confirm that my mail service forwards an agent's mail correctly?
  - id: getAgentInbox
    intent: Get an agent's inbox summary
    question: How many unread messages does an agent have?
  phrasing_ops: 7
  slug: mails-ai-agents-api
- baseURL: https://api.mails.ai
  baseurl_source: declared
  description: Create, list, and revoke API keys.
  name: mails-ai API Keys API
  phrasing_intents:
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key?
  - id: listApiKeys
    intent: List API keys in the workspace
    question: Which API keys exist in my workspace?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I immediately disable an API key?
  phrasing_ops: 3
  slug: mails-ai-api-keys-api
- baseURL: https://api.mails.ai
  baseurl_source: declared
  description: Usage metering and the Stripe billing portal.
  name: mails-ai Billing API
  phrasing_intents:
  - id: getBillingUsage
    intent: Get current billing usage
    question: How much of my plan's usage have I used so far?
  - id: openBillingPortal
    intent: Open the billing portal or checkout
    question: How do I upgrade my plan through the billing portal?
  phrasing_ops: 2
  slug: mails-ai-billing-api
- baseURL: https://api.mails.ai
  baseurl_source: declared
  description: 'The apps connected by signing in (the mails CLI, Claude, ChatGPT …): list and revoke them.'
  name: mails-ai Connected Apps API
  phrasing_intents:
  - id: listConnectedApps
    intent: List apps connected to the workspace
    question: Which apps have signed in to my workspace?
  - id: revokeConnectedApp
    intent: Revoke a connected app
    question: How do I revoke an app that signed in to my workspace?
  phrasing_ops: 2
  slug: mails-ai-connected-apps-api
- baseURL: https://api.mails.ai
  baseurl_source: declared
  description: Bring-your-own custom sending domains (records-only DNS verification).
  name: mails-ai Domains API
  phrasing_intents:
  - id: createDomain
    intent: Add a custom send domain
    question: How do I send from my own domain instead of the shared subdomain?
  - id: listDomains
    intent: List custom send domains
    question: Which custom domains have I added for sending?
  - id: getDomain
    intent: Get a custom domain
    question: Is a particular custom domain verified yet?
  - id: deleteDomain
    intent: Remove a custom send domain
    question: What happens to agents that send from a domain I remove?
  - id: verifyDomain
    intent: Verify a custom domain now
    question: Can I force a domain to re-check its DNS records right away?
  phrasing_ops: 5
  slug: mails-ai-domains-api
- baseURL: https://api.mails.ai
  baseurl_source: declared
  description: Compose, edit, schedule, and send drafts.
  name: mails-ai Drafts API
  phrasing_intents:
  - id: createDraft
    intent: Create a draft email
    question: How do I draft a new email to send later?
  - id: listDrafts
    intent: List my email drafts
    question: Which emails have I drafted but not sent yet?
  - id: getDraft
    intent: Retrieve a draft
    question: What recipients and subject does a particular draft have?
  - id: updateDraft
    intent: Edit or reschedule a draft
    question: Can I change the recipients or body of a draft I already saved?
  - id: deleteDraft
    intent: Delete a draft
    question: How do I throw away a draft I no longer need?
  - id: sendDraft
    intent: Send a draft immediately or reschedule it
    question: How do I send a draft right away?
  phrasing_ops: 6
  slug: mails-ai-drafts-api
- baseURL: https://api.mails.ai
  baseurl_source: declared
  description: Typed events (incl. classifier output) and the SSE live stream.
  name: mails-ai Events API
  phrasing_intents:
  - id: listEvents
    intent: List email events
    question: Which email events has my agent received?
  - id: getEvent
    intent: Retrieve an email event
    question: What happened in a specific email event?
  - id: redeliverEvent
    intent: Redeliver a stored email event
    question: Can I resend an email event to its webhooks?
  - id: streamEvents
    intent: Stream email events live
    question: How do I get email events as they arrive?
  phrasing_ops: 4
  slug: mails-ai-events-api
- baseURL: https://api.mails.ai
  baseurl_source: declared
  description: Received messages and the test-key inbound simulator.
  name: mails-ai Inbound API
  phrasing_intents:
  - id: listReceivedMessages
    intent: List inbound messages received by an agent
    question: Which inbound emails has my agent received?
  - id: waitForReceivedMessage
    intent: Wait for a new inbound message
    question: How do I wait for a sign-up code or magic link to arrive?
  - id: getReceivedMessage
    intent: Retrieve one received message
    question: What did my agent receive in a specific message?
  - id: listReceivedAttachments
    intent: List attachments of a received message
    question: Which files came in a received email?
  - id: downloadReceivedAttachment
    intent: Download an attachment from a received message
    question: How do I download the file attached to a received email?
  - id: simulateInbound
    intent: Simulate an inbound email for testing
    question: How do I test how my agent handles an inbound email?
  phrasing_ops: 6
  slug: mails-ai-inbound-api
- baseURL: https://api.mails.ai
  baseurl_source: declared
  description: 'Label objects: a name and a colour, applied to threads.'
  name: mails-ai Labels API
  phrasing_intents:
  - id: listLabels
    intent: List email labels
    question: What labels exist in my workspace?
  - id: createLabel
    intent: Create an email label
    question: How do I create a label for organizing emails?
  - id: getLabel
    intent: Get an email label
    question: What colour is a particular label?
  - id: updateLabel
    intent: Rename or recolour an email label
    question: Can I rename a label so it shows up on old threads too?
  - id: deleteLabel
    intent: Delete an email label
    question: How do I delete a label I no longer use?
  phrasing_ops: 5
  slug: mails-ai-labels-api
- baseURL: https://api.mails.ai
  baseurl_source: declared
  description: Audit trail of state-changing operations.
  name: mails-ai Logs API
  phrasing_intents:
  - id: listLogs
    intent: List audit logs
    question: Who changed what in my workspace, and when?
  phrasing_ops: 1
  slug: mails-ai-logs-api
- baseURL: https://api.mails.ai
  baseurl_source: declared
  description: Send, list, retrieve, reply, forward, schedule, and cancel email.
  name: mails-ai Messages API
  phrasing_intents:
  - id: sendMessage
    intent: Send a message
    question: How do I send an email from one of my agents?
  - id: listMessages
    intent: List sent messages
    question: Which messages have I sent from my agents?
  - id: batchSendMessages
    intent: Send a batch of messages
    question: Can I send up to 100 messages in one request?
  - id: appealMessage
    intent: Appeal a cold-email firewall refusal
    question: How do I get a second review of an email blocked by the cold-email firewall?
  - id: getMessage
    intent: Retrieve a sent message
    question: What did a particular sent message contain?
  - id: rescheduleMessage
    intent: Reschedule a scheduled message
    question: How do I move a scheduled send to a later time?
  - id: replyMessage
    intent: Reply to a message
    question: How do I reply to an email my agent received?
  - id: forwardMessage
    intent: Forward a message
    question: How do I forward an email to someone else?
  phrasing_ops: 10
  slug: mails-ai-messages-api
- baseURL: https://api.mails.ai
  baseurl_source: declared
  description: Sent, delivered, bounced, complained, received and reply counts over time.
  name: mails-ai Metrics API
  phrasing_intents:
  - id: getMetrics
    intent: Get daily or hourly mail metrics
    question: How many emails did my agents send, deliver and bounce each day last month?
  phrasing_ops: 1
  slug: mails-ai-metrics-api
- baseURL: https://api.mails.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Unauthenticated endpoints (health, unsubscribe link targets).
  name: mails-ai Public API
  phrasing_intents:
  - id: unsubscribe
    intent: Open the unsubscribe landing page
    question: How do I unsubscribe from a mailing list by clicking a link?
  - id: unsubscribeOneClick
    intent: Unsubscribe with a one-click POST
    question: Can a mail client unsubscribe me with a single POST request?
  - id: getHealth
    intent: Check the service health
    question: Is the service up and accepting writes?
  phrasing_ops: 3
  slug: mails-ai-public-api
- baseURL: https://api.mails.ai
  baseurl_source: declared
  description: Workspace- and agent-level deliverability reputation.
  name: mails-ai Reputation API
  phrasing_intents:
  - id: getReputation
    intent: Get email reputation
    question: Is my email sending reputation good?
  phrasing_ops: 1
  slug: mails-ai-reputation-api
- baseURL: https://api.mails.ai
  baseurl_source: declared
  description: Full-text search over received and sent mail.
  name: mails-ai Search API
  phrasing_intents:
  - id: searchMail
    intent: Search received and sent mail
    question: How do I find an email I sent or received?
  phrasing_ops: 1
  slug: mails-ai-search-api
- baseURL: https://api.mails.ai
  baseurl_source: declared
  description: Suppression lookups and the consent allowlist.
  name: mails-ai Suppression API
  phrasing_intents:
  - id: listSuppression
    intent: Look up suppression status for an address
    question: Is a particular email address suppressed for me?
  - id: allowSuppression
    intent: Add an address to the suppression allowlist
    question: How do I send to someone again after they unsubscribed?
  - id: revokeSuppressionAllow
    intent: Revoke an allowlist entry
    question: How do I remove an address from the suppression allowlist?
  phrasing_ops: 3
  slug: mails-ai-suppression-api
- baseURL: https://api.mails.ai
  baseurl_source: declared
  description: Conversation threads grouping inbound + outbound messages, with read state, folders and labels.
  name: mails-ai Threads API
  phrasing_intents:
  - id: listThreads
    intent: List email threads
    question: How do I see all the email threads my agent is handling?
  - id: getThread
    intent: Get a thread with its messages
    question: How do I read the full messages in one email thread?
  - id: updateThread
    intent: Archive, move or relabel a thread
    question: How do I archive a thread?
  - id: deleteThread
    intent: Trash or permanently delete a thread
    question: How do I move a thread to trash?
  phrasing_ops: 4
  slug: mails-ai-threads-api
- baseURL: https://api.mails.ai
  baseurl_source: declared
  description: Endpoint registration, delivery history, test, and replay.
  name: mails-ai Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register a webhook endpoint
    question: How do I register an HTTPS URL to receive events when a user replies to an email?
  - id: listWebhooks
    intent: List webhook endpoints
    question: Which webhook endpoints have I registered to receive events?
  - id: getWebhook
    intent: Retrieve a webhook endpoint
    question: What URL and event types does a specific webhook endpoint have?
  - id: updateWebhook
    intent: Update a webhook endpoint
    question: Can I change the URL or event types of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook endpoint
    question: How do I remove a webhook endpoint I no longer need?
  - id: rotateWebhookSecret
    intent: Rotate a webhook's signing secret
    question: How do I rotate the signing secret on a webhook endpoint?
  - id: listWebhookDeliveries
    intent: List delivery attempts for a webhook
    question: Which events did a webhook endpoint fail to receive?
  - id: testWebhook
    intent: Send a test event to a webhook
    question: How do I check that a webhook endpoint is receiving events?
  phrasing_ops: 9
  slug: mails-ai-webhooks-api
artifact_total: 34
asyncapis:
- description: ''
  name: Mails Ai Webhooks
  slug: mails-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mails-ai/capabilities/mails-ai-capability-edges.yml
  title: mails-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/mails-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/mails-ai/vendors/mails-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mails-ai-vendors.yml
- group: agent
  href: https://artifacts.apis.io/mails-ai/agentic-access/mails-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mails-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mails-ai/plans/mails-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mails-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mails-ai/rules/mails-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mails-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mails-ai/json-ld/mails-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mails-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/mails-ai/vocabulary/mails-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mails-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mails-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mails-ai/asyncapi/mails-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mails-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mails-ai/data-model/mails-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mails-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/mails-ai/conventions/mails-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mails-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/mails-ai/conventions/mails-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mails-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/mails-ai/sandbox/mails-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mails-ai-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://mails.ai/trust
- group: auth
  href: https://artifacts.apis.io/mails-ai/authentication/mails-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mails-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/mails-ai/errors/mails-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mails-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mails-ai/conformance/mails-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mails-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mails-ai/llms/mails-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mails-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/mails-ai/mcp/mails-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mails-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mails-ai/well-known/mails-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mails-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/mails-ai/well-known/mails-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mails-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mails-ai/hosts/mails-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mails-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/mails-ai/packages/mails-ai-packages.yml
  title: ''
  type: Packages
  url: packages/mails-ai-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://mails.ai/features/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mails.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://mails.ai/security
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@mailsai/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mails.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mails.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.mails.ai/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://mails.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://mails.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://mails.ai/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://mails.ai/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://help.mails.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.mails.ai</code
- group: auth
  href: https://artifacts.apis.io/mails-ai/security/mails-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mails-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mails-ai/security/mails-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mails-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mails-ai/security/mails-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mails-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mails.ai/
- group: commercial
  href: https://artifacts.apis.io/mails-ai/terms/mails-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mails-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mails-ai/privacy/mails-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mails-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mails-ai/eligibility/mails-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mails-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mails-ai/ai-preferences/mails-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mails-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mails-ai/data-license/mails-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mails-ai-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: Provider docs are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://mails.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-30'
description: Mails.ai provides a self‑serve AI email API designed for artificial‑intelligence agents. It offers programmatic email addresses with built‑in parsing, identity verification, and reputation scoring, enabling agents to send, receive, and process emails as a core primitive. The platform includes free tier access, scalable pricing, and features like structured reply events and prompt‑injection scanning, targeting developers building AI‑driven communication workflows.
finops:
- has_sources: true
  method: derived
  name: mails-ai Finops
  primary_unit: subscription
  service_category: ''
  slug: mails-ai-finops
  template: false
image: https://mails.ai/opengraph-image?0a8355ca24bf13de
jsonld:
- class_count: 58
  name: Mails Ai Context
  property_count: 202
  slug: mails-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at help.mails.ai.
  name: mails-ai MCP Server
  slug: mails-ai-mcp-yml
modified: '2026-10-30'
name: mails-ai
nav: Providers
network: true
overview: 'mails-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account API, Agents API, API Keys API, and 16 more. Tagged areas include Company, Artificial Intelligence, Email, Infrastructure, and Agents.


  The mails-ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  mails-ai''s developer surface includes sandbox, authentication, pricing, changelog, engineering blog, API reference, getting-started guide, and 38 more developer resources.'
plans:
- name: mails-ai Plans Pricing
  plan_count: 3
  slug: mails-ai-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: mails-ai API Rules
  rule_count: 16
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 3
  slug: mails-ai-rules
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.21
  coverage:
    artifact_dirs: 39
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 72.6
    developer_ergonomics: 62.2
    discoverability: 76.7
    operational_transparency: 31.0
  previous_composite: 66.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mails-ai/mails-ai-2026-11-03T135251.png
security:
- kind: authentication
  name: mails-ai Authentication
  slug: mails-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: mails-ai Domain Security
  slug: mails-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: mails-ai Vulnerability Disclosure
  slug: mails-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: mails-ai Trust Center
  slug: mails-ai-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 4
skills:
- name: mails-ai-create-and-retrieve-label
  slug: mails-ai-create-and-retrieve-label
  url: https://artifacts.apis.io/mails-ai/skills/mails-ai-create-and-retrieve-label.md
- name: mails-ai-create-and-send-draft
  slug: mails-ai-create-and-send-draft
  url: https://artifacts.apis.io/mails-ai/skills/mails-ai-create-and-send-draft.md
- name: mails-ai-manage-webhook
  slug: mails-ai-manage-webhook
  url: https://artifacts.apis.io/mails-ai/skills/mails-ai-manage-webhook.md
- name: mails-ai-simulate-and-retrieve
  slug: mails-ai-simulate-and-retrieve
  url: https://artifacts.apis.io/mails-ai/skills/mails-ai-simulate-and-retrieve.md
slug: mails-ai
tags:
- Company
- Artificial Intelligence
- Email
- Infrastructure
- Agents
website: https://mails.ai/
---
