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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 74.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 2
  name: sendmux-ai Agentic Access
  operation_count: 119
  slug: sendmux-ai-agentic-access
  summary_line: 119 operations · 50 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.sendmux.ai/api/v1
  baseurl_source: declared
  description: The Billing API from sendmux-ai — 3 operation(s) for billing.
  name: sendmux-ai Billing API
  phrasing_intents:
  - id: managementListBalance
    intent: Check my current spendable balance
    question: How much credit do I have left on my Sendmux account?
  - id: managementGetSpendSummary
    intent: Summarize spend over a period
    question: How much have I spent on email credits over the last 30 days?
  - id: managementListTransactions
    intent: List billing transactions
    question: Where can I see my credit transaction history?
  phrasing_ops: 3
  slug: sendmux-ai-billing-api
- baseURL: https://app.sendmux.ai/api/v1
  baseurl_source: declared
  description: The Connection API from sendmux-ai — 1 operation(s) for connection.
  name: sendmux-ai Connection API
  phrasing_intents:
  - id: managementGetConnection
    intent: Validate my Sendmux credential
    question: Can I check that my API key still works?
  phrasing_ops: 1
  slug: sendmux-ai-connection-api
- baseURL: https://app.sendmux.ai/api/v1
  baseurl_source: declared
  description: The Domain Filters API from sendmux-ai — 1 operation(s) for domain filters.
  name: sendmux-ai Domain Filters API
  phrasing_intents:
  - id: managementGetDomainFilters
    intent: Get a domain's sender filters
    question: What sender filter mode and rules apply to every mailbox in my domain?
  - id: managementSetDomainFilters
    intent: Replace a domain's sender filters
    question: How do I change the sender filter mode and rules for every mailbox in a domain?
  phrasing_ops: 2
  slug: sendmux-ai-domain-filters-api
- baseURL: https://app.sendmux.ai/api/v1
  baseurl_source: declared
  description: The Domains API from sendmux-ai — 4 operation(s) for domains.
  name: sendmux-ai Domains API
  phrasing_intents:
  - id: managementListDomains
    intent: List sending domains
    question: Which domains am I sending mail from?
  - id: managementCreateDomain
    intent: Add a sending domain
    question: How do I start sending mail from my own domain?
  - id: managementDeleteDomain
    intent: Delete a sending domain
    question: How do I remove a domain I no longer send from?
  - id: managementGetDomain
    intent: Get a sending domain
    question: What DNS records does a domain need?
  - id: managementUpdateDomain
    intent: Upgrade a send-only domain
    question: Can I turn a send-only domain into a send-and-receive domain?
  - id: managementVerifyDomain
    intent: Verify a sending domain
    question: How do I check that my DNS records are correct?
  - id: managementGetDomainZoneFile
    intent: Download a domain's zone file
    question: Can I download my domain's DNS records as a BIND zone file?
  phrasing_ops: 7
  slug: sendmux-ai-domains-api
- baseURL: https://app.sendmux.ai/api/v1
  baseurl_source: declared
  description: The Emails API from sendmux-ai — 3 operation(s) for emails.
  name: sendmux-ai Emails API
  phrasing_intents:
  - id: managementListEmailLogs
    intent: List email delivery logs
    question: How do I see which emails failed to deliver?
  - id: managementGetEmailLog
    intent: Get an email delivery log
    question: What happened to a specific email I sent?
  - id: managementGetEmailMetrics
    intent: Get email delivery metrics
    question: How many emails did I send and deliver last week?
  phrasing_ops: 3
  slug: sendmux-ai-emails-api
- baseURL: https://app.sendmux.ai/api/v1
  baseurl_source: declared
  description: The Inboxes API from sendmux-ai — 2 operation(s) for inboxes.
  name: sendmux-ai Inboxes API
  phrasing_intents:
  - id: managementListInboxLogs
    intent: List incoming message logs
    question: How do I see incoming message logs for a mailbox?
  - id: managementGetInboxLog
    intent: Get an incoming message log
    question: How do I look up one incoming message log by public ID?
  phrasing_ops: 2
  slug: sendmux-ai-inboxes-api
- baseURL: https://app.sendmux.ai/api/v1
  baseurl_source: declared
  description: The Mailbox API API from sendmux-ai — 48 operation(s) for mailbox api.
  name: sendmux-ai Mailbox API
  phrasing_intents:
  - id: mailboxCreateAttachmentUpload
    intent: Get a presigned URL to upload an attachment
    question: How do I upload an attachment to a mailbox before sending a message?
  - id: mailboxUploadAttachment
    intent: Upload an attachment directly
    question: Can I upload an attachment to a mailbox in one call?
  - id: mailboxListCalendarEvents
    intent: List calendar events
    question: What events are in my mailbox calendar?
  - id: mailboxCreateCalendarEvent
    intent: Create a non-sending calendar event
    question: How do I add an event to my calendar without sending invitations?
  - id: mailboxDeleteCalendarEvent
    intent: Delete a calendar event
    question: How do I remove an event from my calendar?
  - id: mailboxGetCalendarEvent
    intent: Get a calendar event
    question: What are the details of one calendar event?
  - id: mailboxUpdateCalendarEvent
    intent: Update a non-sending calendar event
    question: How do I reschedule or extend a calendar event that doesn't send mail?
  - id: mailboxGetCalendarEventChanges
    intent: Get calendar event changes since a state
    question: What calendar events changed since my last sync?
  phrasing_ops: 62
  slug: sendmux-ai-mailbox-api-api
- baseURL: https://app.sendmux.ai/api/v1
  baseurl_source: declared
  description: The Mailbox Filters API from sendmux-ai — 1 operation(s) for mailbox filters.
  name: sendmux-ai Mailbox Filters API
  phrasing_intents:
  - id: managementGetMailboxFilters
    intent: Get a mailbox's sender filters
    question: What sender filter mode and rules apply to my mailbox?
  - id: managementSetMailboxFilters
    intent: Replace a mailbox's sender filters
    question: How do I set a new sender filter mode and rule set on a mailbox?
  phrasing_ops: 2
  slug: sendmux-ai-mailbox-filters-api
- baseURL: https://app.sendmux.ai/api/v1
  baseurl_source: declared
  description: The Mailboxes API from sendmux-ai — 9 operation(s) for mailboxes.
  name: sendmux-ai Mailboxes API
  phrasing_intents:
  - id: managementGetMailboxSendPolicy
    intent: Get a mailbox sending policy
    question: What sender, Reply-To and recipient restrictions apply to my mailboxes?
  - id: managementReplaceMailboxSendPolicy
    intent: Replace a mailbox sending policy
    question: How do I change the sender and recipient restrictions on a mailbox?
  - id: managementListMailboxes
    intent: List mailboxes
    question: Which mailboxes exist on my team?
  - id: managementCreateMailbox
    intent: Create a mailbox
    question: How do I provision a new mailbox with an IMAP/SMTP password?
  - id: managementDeleteMailbox
    intent: Delete a mailbox
    question: How do I permanently remove a mailbox?
  - id: managementGetMailbox
    intent: Get a mailbox
    question: What are the settings of one mailbox?
  - id: managementUpdateMailbox
    intent: Update a mailbox
    question: How do I change a mailbox's display name or send scope?
  - id: managementCreateMailboxKey
    intent: Create a mailbox API key
    question: How do I mint a new bearer token and IMAP/SMTP password for a mailbox?
  phrasing_ops: 13
  slug: sendmux-ai-mailboxes-api
- baseURL: https://app.sendmux.ai/api/v1
  baseurl_source: declared
  description: The Sending accounts API from sendmux-ai — 11 operation(s) for sending accounts.
  name: sendmux-ai Sending accounts API
  phrasing_intents:
  - id: managementListProviders
    intent: List sending accounts
    question: Which SMTP sending accounts are configured for my team?
  - id: managementCreateProvider
    intent: Create an SMTP sending account
    question: How do I add a new SMTP sending account with its own credentials?
  - id: managementDeleteProvider
    intent: Delete a sending account
    question: How do I remove a custom SMTP sending account I no longer use?
  - id: managementGetProvider
    intent: Get a sending account
    question: What are the connection settings of one sending account?
  - id: managementUpdateProvider
    intent: Update a sending account
    question: Can I change the default From name on an existing SMTP account?
  - id: managementActivateProvider
    intent: Activate a sending account
    question: How do I turn on a sending account that was deactivated?
  - id: managementDeactivateProvider
    intent: Deactivate a sending account
    question: Can I temporarily disable a sending account without deleting it?
  - id: managementTestProvider
    intent: Test an SMTP sending account
    question: How do I check that my custom SMTP account can still connect?
  phrasing_ops: 15
  slug: sendmux-ai-sending-accounts-api
- baseURL: https://app.sendmux.ai/api/v1
  baseurl_source: declared
  description: The Webhooks API from sendmux-ai — 6 operation(s) for webhooks.
  name: sendmux-ai Webhooks API
  phrasing_intents:
  - id: managementListWebhooks
    intent: List webhook subscriptions
    question: Which webhooks are configured for my team?
  - id: managementCreateWebhook
    intent: Create a webhook subscription
    question: How do I receive email events at my HTTPS endpoint?
  - id: managementDeleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop email events from being sent to an endpoint?
  - id: managementGetWebhook
    intent: Get a webhook subscription
    question: What URL and event types does a webhook use?
  - id: managementUpdateWebhook
    intent: Update a webhook subscription
    question: Can I change the URL or event types of an existing webhook?
  - id: managementListDelivery
    intent: List webhook delivery attempts
    question: Did my webhook receive a particular event?
  - id: managementGetDeliveryPayload
    intent: Get a webhook delivery payload
    question: What exactly did my endpoint receive for a webhook delivery?
  - id: managementRotateWebhookSecret
    intent: Rotate a webhook's signing secret
    question: How do I rotate the signing secret on a webhook?
  phrasing_ops: 9
  slug: sendmux-ai-webhooks-api
artifact_total: 58
asyncapis:
- description: ''
  name: Sendmux Ai Webhooks
  slug: sendmux-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/sendmux-ai/capabilities/sendmux-ai-capability-edges.yml
  title: sendmux-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/sendmux-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sendmux-ai/agentic-access/sendmux-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sendmux-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sendmux-ai/plans/sendmux-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendmux-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sendmux-ai/rules/sendmux-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sendmux-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/sendmux-ai/json-ld/sendmux-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sendmux-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/sendmux-ai/vocabulary/sendmux-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sendmux-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sendmux-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sendmux-ai/asyncapi/sendmux-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sendmux-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sendmux-ai/data-model/sendmux-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendmux-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/sendmux-ai/cli/sendmux-ai-cli.yml
  title: ''
  type: CLI
  url: cli/sendmux-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/sendmux-ai/conventions/sendmux-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sendmux-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendmux-ai/conventions/sendmux-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendmux-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sendmux-ai/authentication/sendmux-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendmux-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/sendmux-ai/errors/sendmux-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendmux-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendmux-ai/conformance/sendmux-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendmux-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sendmux-ai/llms/sendmux-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendmux-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/sendmux-ai/a2a/sendmux-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sendmux-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sendmux-ai/well-known/sendmux-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendmux-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sendmux-ai/hosts/sendmux-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendmux-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sendmux-ai/vendors/sendmux-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sendmux-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/sendmux-ai/packages/sendmux-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/sendmux-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/sendmux-ai/packages/sendmux-ai-packages.yml
  title: ''
  type: Packages
  url: packages/sendmux-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sendmux.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://sendmux.ai/docs/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.youragent.app/sendmux&quot;</span
- group: auth
  href: https://artifacts.apis.io/sendmux-ai/scopes/sendmux-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sendmux-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/sendmux-ai/security/sendmux-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendmux-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendmux.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://sendmux.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sendmux.ai/docs/api/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://sendmux.ai/docs/getting-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://sendmux.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://sendmux.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sendmux
- group: commercial
  title: ''
  type: Pricing
  url: https://sendmux.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.sendmux.ai/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendmux.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendmux.ai/privacy/
- group: build
  title: ''
  type: Postman
  url: https://sendmux.ai/docs/developer-tools/postman
- group: commercial
  href: https://artifacts.apis.io/sendmux-ai/terms/sendmux-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sendmux-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sendmux-ai/privacy/sendmux-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sendmux-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sendmux-ai/eligibility/sendmux-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sendmux-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sendmux-ai/ai-preferences/sendmux-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sendmux-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sendmux-ai/data-license/sendmux-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sendmux-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://sendmux.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.sendmux.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.sendmux.ai/.well-known/skills/index.json
created: '2026-10-31'
description: Sendmux AI provides an Email API designed for AI agents, offering unified endpoints to send and receive emails, manage calendars, and store files. The platform includes inboxes for agents, developer tools, SDKs, and a CLI, enabling seamless integration of email capabilities into AI-driven applications across various use cases such as customer support, sales outreach, and scheduling.
finops:
- has_sources: true
  method: derived
  name: sendmux-ai Finops
  primary_unit: subscription
  service_category: ''
  slug: sendmux-ai-finops
  template: false
image: https://sendmux.ai/og-image.jpg
json_schemas:
- name: BalanceResponse
  property_count: 3
  slug: sendmux-ai-balance-response
- name: ConnectionResponse
  property_count: 3
  slug: sendmux-ai-connection-response
- name: CreateCalendarEventBody
  property_count: 7
  slug: sendmux-ai-create-calendar-event-body
- name: CreateMailboxDraft
  property_count: 12
  slug: sendmux-ai-create-mailbox-draft
- name: DeliveryLogItemCursorListResponse
  property_count: 4
  slug: sendmux-ai-delivery-log-item-cursor-list-response
- name: DeliveryLogItemResponse
  property_count: 3
  slug: sendmux-ai-delivery-log-item-response
- name: DomainDeletedResponse
  property_count: 3
  slug: sendmux-ai-domain-deleted-response
- name: DomainItemCursorListResponse
  property_count: 4
  slug: sendmux-ai-domain-item-cursor-list-response
- name: DomainItemResponse
  property_count: 3
  slug: sendmux-ai-domain-item-response
- name: DomainVerifyResponse
  property_count: 3
  slug: sendmux-ai-domain-verify-response
- name: EmailMetricsResponse
  property_count: 3
  slug: sendmux-ai-email-metrics-response
- name: FilterStateResponse
  property_count: 3
  slug: sendmux-ai-filter-state-response
- name: IncomingLogItemCursorListResponse
  property_count: 4
  slug: sendmux-ai-incoming-log-item-cursor-list-response
- name: IncomingLogItemResponse
  property_count: 3
  slug: sendmux-ai-incoming-log-item-response
- name: MailboxAvailabilityResponse
  property_count: 3
  slug: sendmux-ai-mailbox-availability-response
- name: MailboxDeletedResponse
  property_count: 3
  slug: sendmux-ai-mailbox-deleted-response
- name: MailboxItemCursorListResponse
  property_count: 4
  slug: sendmux-ai-mailbox-item-cursor-list-response
- name: MailboxKeyDeletedResponse
  property_count: 3
  slug: sendmux-ai-mailbox-key-deleted-response
- name: MailboxSendPolicyResponse
  property_count: 3
  slug: sendmux-ai-mailbox-send-policy-response
- name: ProviderCreateBody
  property_count: 14
  slug: sendmux-ai-provider-create-body
- name: ProviderUpdateBody
  property_count: 14
  slug: sendmux-ai-provider-update-body
- name: SendMailboxMessageBody
  property_count: 10
  slug: sendmux-ai-send-mailbox-message-body
- name: SetFilterStateBody
  property_count: 2
  slug: sendmux-ai-set-filter-state-body
- name: SpendSummaryResponse
  property_count: 3
  slug: sendmux-ai-spend-summary-response
- name: TransactionCursorListResponse
  property_count: 4
  slug: sendmux-ai-transaction-cursor-list-response
- name: UpdateMailboxBody
  property_count: 3
  slug: sendmux-ai-update-mailbox-body
- name: UpdateMailboxDraft
  property_count: 11
  slug: sendmux-ai-update-mailbox-draft
- name: WebhookCreateBody
  property_count: 5
  slug: sendmux-ai-webhook-create-body
- name: WebhookDeletedResponse
  property_count: 3
  slug: sendmux-ai-webhook-deleted-response
- name: WebhookDeliveryAttemptCursorListResponse
  property_count: 4
  slug: sendmux-ai-webhook-delivery-attempt-cursor-list-response
- name: WebhookSubscriptionCursorListResponse
  property_count: 4
  slug: sendmux-ai-webhook-subscription-cursor-list-response
- name: WebhookSubscriptionWithSecretResponse
  property_count: 3
  slug: sendmux-ai-webhook-subscription-with-secret-response
- name: WebhookUpdateBody
  property_count: 5
  slug: sendmux-ai-webhook-update-body
jsonld:
- class_count: 120
  name: Sendmux Ai Context
  property_count: 319
  slug: sendmux-ai-context
layout: provider
modified: '2026-10-31'
name: sendmux-ai
nav: Providers
network: true
overview: 'sendmux-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Billing API, Connection API, Domain Filters API, and 8 more. Tagged areas include Company, Email, Artificial Intelligence, Agents, and Integration.


  The sendmux-ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  sendmux-ai''s developer surface includes CLI, authentication, changelog, documentation, API reference, getting-started guide, support, and 40 more developer resources.'
plans:
- name: sendmux-ai Plans Pricing
  plan_count: 3
  slug: sendmux-ai-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: sendmux-ai API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: sendmux-ai-rules
scopes:
- name: sendmux-ai Scopes
  scope_count: 52
  slug: sendmux-ai-scopes
  summary_line: 52 scopes · authorizationCode
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.59
  coverage:
    artifact_dirs: 41
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 81.9
    developer_ergonomics: 73.8
    discoverability: 83.9
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sendmux-ai/sendmux-ai-2026-11-03T143037.png
security:
- kind: authentication
  name: sendmux-ai Authentication
  slug: sendmux-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: sendmux-ai Domain Security
  slug: sendmux-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: sendmux-ai-create-and-activate-sending-account
  slug: sendmux-ai-create-and-activate-sending-account
  url: https://artifacts.apis.io/sendmux-ai/skills/sendmux-ai-create-and-activate-sending-account.md
- name: sendmux-ai-create-and-send-draft-with-attachment
  slug: sendmux-ai-create-and-send-draft-with-attachment
  url: https://artifacts.apis.io/sendmux-ai/skills/sendmux-ai-create-and-send-draft-with-attachment.md
- name: sendmux-ai-create-mailbox
  slug: sendmux-ai-create-mailbox
  url: https://artifacts.apis.io/sendmux-ai/skills/sendmux-ai-create-mailbox.md
- name: sendmux-ai-manage-domain
  slug: sendmux-ai-manage-domain
  url: https://artifacts.apis.io/sendmux-ai/skills/sendmux-ai-manage-domain.md
- name: sendmux-ai-manage-webhooks
  slug: sendmux-ai-manage-webhooks
  url: https://artifacts.apis.io/sendmux-ai/skills/sendmux-ai-manage-webhooks.md
slug: sendmux-ai
tags:
- Company
- Email
- Artificial Intelligence
- Agents
- Integration
website: https://sendmux.ai/
---
