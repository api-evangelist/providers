---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 131
  human_in_the_loop: 14
  name: agentisend-com Agentic Access
  operation_count: 251
  slug: agentisend-com-agentic-access
  summary_line: 251 operations · 131 acting · 14 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The accounts API from agentisend-com — 3 operation(s) for accounts.
  name: agentisend-com Accounts API
  phrasing_intents:
  - id: deleteAccount
    intent: Close my account and delete its data
    question: How do I close my account and delete everything on it?
  - id: getAccount
    intent: Get my account's lifecycle status
    question: Is my account sandboxed and why?
  - id: patchAccount
    intent: Set the sender postal address
    question: Where does the sender address appear in every broadcast?
  - id: getAccountExport
    intent: Download a zip of my account data
    question: Can I download every message, event and contact on my account as a zip?
  - id: patchAccountOnboarding
    intent: Answer the onboarding questions
    question: How do I finish the onboarding checklist?
  phrasing_ops: 5
  slug: agentisend-com-accounts-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The agent-actions API from agentisend-com — 3 operation(s) for agent-actions.
  name: agentisend-com Agent Actions API
  phrasing_intents:
  - id: getAgentActions
    intent: List held agent actions
    question: Which emails are waiting for me to approve?
  - id: postAgentActionsByIdApprove
    intent: Approve a held send
    question: How do I approve a held email so it goes out?
  - id: postAgentActionsByIdReject
    intent: Reject a held send
    question: How do I refuse a held email?
  phrasing_ops: 3
  slug: agentisend-com-agent-actions-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The agents API from agentisend-com — 2 operation(s) for agents.
  name: agentisend-com Agents API
  phrasing_intents:
  - id: agentSignUp
    intent: Sign up an agent bound to a human
    question: How does an AI agent get its own email address?
  - id: agentVerify
    intent: Verify the human behind an agent
    question: How do I confirm the human's email address for an agent?
  phrasing_ops: 2
  slug: agentisend-com-agents-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The api-keys API from agentisend-com — 3 operation(s) for api-keys.
  name: agentisend-com API Keys API
  phrasing_intents:
  - id: getApiKeys
    intent: List API keys with request counts
    question: Which API keys have sent the most emails in the last 30 days?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for my agent?
  - id: deleteApiKeysById
    intent: Revoke an API key
    question: How do I immediately revoke an API key that leaked?
  - id: patchApiKeysById
    intent: Rename or re-scope an API key
    question: Can I rename an API key without rotating it?
  - id: postApiKeysByIdRotate
    intent: Rotate an API key
    question: How do I rotate an API key so the old token still works for a while?
  phrasing_ops: 5
  slug: agentisend-com-api-keys-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The appsumo API from agentisend-com — 4 operation(s) for appsumo.
  name: agentisend-com Appsumo API
  phrasing_intents:
  - id: getAppsumoCallback
    intent: Save the AppSumo OAuth redirect URL
    question: How do I get the AppSumo callback URL for my account?
  - id: getAppsumoLicense
    intent: Get the AppSumo license linked to my account
    question: Which AppSumo license is linked to my account?
  - id: postAppsumoRedeem
    intent: Link an AppSumo license to my account
    question: How do I redeem an AppSumo license on my account?
  - id: postAppsumoWebhook
    intent: Receive AppSumo license events
    question: How do I receive AppSumo license events?
  phrasing_ops: 4
  slug: agentisend-com-appsumo-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The audit API from agentisend-com — 1 operation(s) for audit.
  name: agentisend-com Audit API
  phrasing_intents:
  - id: getAuditLog
    intent: List account audit log entries
    question: Who changed my API keys, limits or kill switch recently?
  phrasing_ops: 1
  slug: agentisend-com-audit-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The automations API from agentisend-com — 12 operation(s) for automations.
  name: agentisend-com Automations API
  phrasing_intents:
  - id: getAutomations
    intent: List account automations
    question: Which email automations are set up on my account?
  - id: postAutomations
    intent: Create an automation
    question: How do I build an email automation that fires on a custom event?
  - id: deleteAutomationsById
    intent: Delete an automation
    question: How do I delete an automation I no longer use?
  - id: getAutomationsById
    intent: Get an automation and its steps
    question: What trigger and steps does a specific automation have?
  - id: patchAutomationsById
    intent: Rename, enable or disable an automation
    question: Can I rename an automation without touching its steps?
  - id: postAutomationsByIdDisable
    intent: Stop an automation firing
    question: How do I pause an automation without deleting it?
  - id: postAutomationsByIdDuplicate
    intent: Copy an automation
    question: How do I duplicate an automation so I can edit the copy without touching the original?
  - id: postAutomationsByIdEnable
    intent: Start an automation firing
    question: How do I turn an automation back on after editing it?
  phrasing_ops: 18
  slug: agentisend-com-automations-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The billing API from agentisend-com — 10 operation(s) for billing.
  name: agentisend-com Billing API
  phrasing_intents:
  - id: postBillingCheckout
    intent: Start a Stripe Checkout for a tier and term
    question: How do I start a Stripe Checkout for a paid tier and term?
  - id: postBillingCheckoutLifetime
    intent: Start a one-time Stripe Checkout for a lifetime plan
    question: How do I buy a lifetime plan in one payment?
  - id: getBillingInvoices
    intent: List invoices and one-time receipts
    question: What invoices and one-time receipts has my account received?
  - id: getBillingInvoicesOpen
    intent: List unpaid invoices and total due
    question: Which invoices are still unpaid and how much is due?
  - id: postBillingInvoicesByIdOpened
    intent: Record that an invoice was opened
    question: How do I record that I opened an invoice?
  - id: putBillingOverage
    intent: Turn on overage billing with a cap
    question: How do I allow extra emails beyond my plan limit?
  - id: getBillingPlan
    intent: Get the current plan and available tiers
    question: Which plan is my account on right now?
  - id: postBillingPlan
    intent: Choose the Free plan
    question: How do I switch back to the Free plan?
  phrasing_ops: 11
  slug: agentisend-com-billing-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The broadcasts API from agentisend-com — 11 operation(s) for broadcasts.
  name: agentisend-com Broadcasts API
  phrasing_intents:
  - id: getBroadcasts
    intent: List all broadcasts
    question: What broadcasts have I sent, newest first?
  - id: postBroadcasts
    intent: Draft and send a broadcast to a segment
    question: How do I send a newsletter to a segment of contacts?
  - id: deleteBroadcastsById
    intent: Delete a draft broadcast
    question: How do I delete a broadcast draft?
  - id: getBroadcastsById
    intent: Get one broadcast
    question: What is the subject and content of a specific broadcast?
  - id: patchBroadcastsById
    intent: Edit an unsent broadcast
    question: Can I change the subject of a scheduled broadcast before it goes out?
  - id: postBroadcastsByIdArchive
    intent: Archive a broadcast
    question: How do I archive a broadcast?
  - id: postBroadcastsByIdCancel
    intent: Cancel a scheduled broadcast
    question: How do I stop a broadcast that is still sending?
  - id: getBroadcastsByIdClickedLinks
    intent: List links clicked in a broadcast
    question: Which links in my broadcast were clicked most often?
  phrasing_ops: 14
  slug: agentisend-com-broadcasts-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The contacts API from agentisend-com — 14 operation(s) for contacts.
  name: agentisend-com Contacts API
  phrasing_intents:
  - id: getAudiencesByAudienceIdContacts
    intent: List the contacts in an audience
    question: Which contacts belong to a particular audience?
  - id: postAudiencesByAudienceIdContacts
    intent: Add a contact to an audience
    question: How do I add a new contact to a segment?
  - id: deleteAudiencesByAudienceIdContactsById
    intent: Remove a contact from an audience
    question: How do I take a contact out of a segment without deleting them?
  - id: getAudiencesByAudienceIdContactsById
    intent: Get one contact in an audience
    question: What are the details of a contact who is in a segment?
  - id: patchAudiencesByAudienceIdContactsById
    intent: Edit a contact in an audience
    question: Can I change a contact's name or status while they are in a segment?
  - id: getContactProperties
    intent: List custom contact properties
    question: What custom properties have I declared on contacts?
  - id: postContactProperties
    intent: Declare a contact property
    question: How do I add a custom property like plan or plan_start to contacts?
  - id: deleteContactPropertiesById
    intent: Delete a contact property
    question: How do I remove a contact property I no longer use?
  phrasing_ops: 26
  slug: agentisend-com-contacts-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The dedicated-ips API from agentisend-com — 4 operation(s) for dedicated-ips.
  name: agentisend-com Dedicated Ips API
  phrasing_intents:
  - id: getDedicatedIps
    intent: List dedicated IPs and warmup
    question: Which dedicated IPs does my account have and how warm are they?
  - id: postDedicatedIps
    intent: Request a dedicated IP in a region
    question: Can I request a dedicated IP for my own sending?
  - id: getDedicatedIpsRamp
    intent: Get the published warmup curve
    question: What is the published warmup curve for dedicated IPs?
  - id: getDedicatedIpsRouteDecisionByMessageId
    intent: Predict which route a message would take
    question: Which route would a given message take right now?
  - id: deleteDedicatedIpsById
    intent: Release a dedicated IP
    question: How do I release a dedicated IP back to the shared pool?
  phrasing_ops: 5
  slug: agentisend-com-dedicated-ips-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The deliverability API from agentisend-com — 4 operation(s) for deliverability.
  name: agentisend-com Deliverability API
  phrasing_intents:
  - id: getDeliverabilityDmarc
    intent: See DMARC alignment and failing sends
    question: How many of my sends are failing DMARC alignment?
  - id: getDeliverabilityDomains
    intent: List sending domains by reputation
    question: Which of my sending domains has the worst reputation?
  - id: getDeliverabilityDomainsById
    intent: Get per-domain reputation
    question: What are the live rates and bounce breakdown for one domain?
  - id: postDeliverabilityDomainsByIdSnapshot
    intent: Save today's rates as a snapshot
    question: How do I persist today's deliverability rates for a domain?
  phrasing_ops: 4
  slug: agentisend-com-deliverability-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The domains API from agentisend-com — 17 operation(s) for domains.
  name: agentisend-com Domains API
  phrasing_intents:
  - id: getDomains
    intent: List sending domains
    question: Which sending domains do I have set up?
  - id: createDomain
    intent: Register a sending domain
    question: How do I start sending from my own domain?
  - id: checkDomain
    intent: Check a domain name before registering
    question: Will registering this domain name be rejected?
  - id: claimDomain
    intent: Claim a domain another account owns
    question: How do I take over a domain another account verified?
  - id: getDomainSetupByToken
    intent: Get the DNS setup for a domain setup link
    question: What DNS records does a setup link show?
  - id: deleteDomainsById
    intent: Remove a sending domain
    question: How do I stop sending from a domain?
  - id: getDomainsById
    intent: Get one sending domain's DNS records
    question: What DNS records do I need to publish for a domain?
  - id: patchDomainsById
    intent: Turn tracking on or change a domain's settings
    question: How do I turn on open tracking for a domain?
  phrasing_ops: 22
  slug: agentisend-com-domains-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The emails API from agentisend-com — 25 operation(s) for emails.
  name: agentisend-com Emails API
  phrasing_intents:
  - id: getEmails
    intent: List sent messages
    question: Which emails have I sent and what is their status?
  - id: sendEmail
    intent: Send an email to a recipient
    question: How do I send a transactional email to a customer?
  - id: sendBatchEmails
    intent: Send up to 500 emails in one request
    question: Can I send a batch of emails to many recipients at once?
  - id: postEmailsBulkCancel
    intent: Cancel many scheduled or queued emails
    question: How do I cancel every email queued before a certain time?
  - id: getEmailsExportCsv
    intent: Export the sent message log as CSV
    question: Can I download my sent email history as a CSV file?
  - id: postEmailsLint
    intent: Lint an email for deliverability without sending
    question: Can I score an email's deliverability before sending it?
  - id: postEmailsPreflight
    intent: Run every send gate without sending
    question: Does my email pass domain, sandbox and trust checks before I send it?
  - id: getEmailsReceiving
    intent: List emails received at my domains
    question: Which emails have been received at my verified domains?
  phrasing_ops: 29
  slug: agentisend-com-emails-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The limits API from agentisend-com — 6 operation(s) for limits.
  name: agentisend-com Limits API
  phrasing_intents:
  - id: getLimitsKeys
    intent: List API keys with their limits
    question: Which API keys on my account have a per-minute ceiling?
  - id: getLimitsKeysById
    intent: Get one key's limits
    question: What ceiling and budget does a specific key have?
  - id: patchLimitsKeysById
    intent: Change a key's budget or ceiling
    question: Can I lower my own key's per-minute ceiling?
  - id: postLimitsKeysByIdKill
    intent: Pause a key's sending
    question: How do I stop one key from sending emails immediately?
  - id: postLimitsKeysByIdResume
    intent: Resume a killed key
    question: Can I turn a killed key back on?
  - id: killAllKeys
    intent: Pause every key on the account
    question: How do I pause all my keys at once?
  - id: postLimitsResumeAll
    intent: Resume all keys
    question: Can I turn every key back on at once?
  phrasing_ops: 7
  slug: agentisend-com-limits-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The logs API from agentisend-com — 2 operation(s) for logs.
  name: agentisend-com Logs API
  phrasing_intents:
  - id: getLogs
    intent: List API request logs
    question: Which requests did my account make to AgentiSend, and did any fail?
  - id: getLogsById
    intent: Get one API request log
    question: What happened with a single request my agent made?
  phrasing_ops: 2
  slug: agentisend-com-logs-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  conformant_ops: 2
  description: The meta API from agentisend-com — 5 operation(s) for meta.
  name: agentisend-com Meta API
  phrasing_intents:
  - id: getHealth
    intent: Check the service is up
    question: Is the AgentiSend service up right now?
  - id: getOpenapiJson
    intent: Get the OpenAPI document
    question: Where is the OpenAPI 3.1 document for the AgentiSend API?
  - id: getStatus
    intent: Check per-component health
    question: Which components of AgentiSend are down right now?
  - id: getStatusHistory
    intent: Get uptime history for 90 days
    question: What was the uptime of each component over the last 90 days?
  - id: getToolsDns
    intent: Get DNS records for a sending domain
    question: What SPF, DKIM and DMARC records does my sending domain need?
  phrasing_ops: 5
  slug: agentisend-com-meta-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The metrics API from agentisend-com — 2 operation(s) for metrics.
  name: agentisend-com Metrics API
  phrasing_intents:
  - id: getEmailsMetrics
    intent: Get account-wide email metrics
    question: How many emails did my account send last month?
  - id: getMetrics
    intent: Get send, delivery and engagement KPIs
    question: What are my send, delivery and engagement KPIs for a date range?
  phrasing_ops: 2
  slug: agentisend-com-metrics-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The notifications API from agentisend-com — 4 operation(s) for notifications.
  name: agentisend-com Notifications API
  phrasing_intents:
  - id: getNotifications
    intent: List account notifications
    question: Which conditions is my account currently being notified about?
  - id: getNotificationsPreferences
    intent: Get notification channel preferences
    question: Which channels are each notification type sent on?
  - id: patchNotificationsPreferences
    intent: Turn notification types on or off per channel
    question: How do I stop a notification type from being emailed?
  - id: postNotificationsRead
    intent: Mark all notifications read
    question: How do I clear the bell icon for my whole account?
  - id: postNotificationsByIdRead
    intent: Mark one notification read
    question: Can I mark a single notification as read without resolving it?
  phrasing_ops: 5
  slug: agentisend-com-notifications-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The oauth API from agentisend-com — 2 operation(s) for oauth.
  name: agentisend-com OAuth API
  phrasing_intents:
  - id: getOauthGrants
    intent: List assistant connections
    question: Which assistants have connected to my account?
  - id: deleteOauthGrantsById
    intent: Revoke an assistant connection
    question: How do I revoke an assistant's access to my account?
  phrasing_ops: 2
  slug: agentisend-com-oauth-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The segments API from agentisend-com — 5 operation(s) for segments.
  name: agentisend-com Segments API
  phrasing_intents:
  - id: getAudiences
    intent: List audiences (Resend-style segments)
    question: Which segments exist on my account under the older Resend name?
  - id: postAudiences
    intent: Create an audience (Resend-style segment)
    question: How do I create a segment using the Resend audience endpoint?
  - id: deleteAudiencesById
    intent: Delete an audience (Resend-style segment)
    question: How do I remove an audience without touching its contacts?
  - id: getAudiencesById
    intent: Get one audience (Resend-style segment)
    question: What filter does a particular audience use?
  - id: getSegments
    intent: List dynamic segments
    question: Which dynamic segments are defined on my account?
  - id: postSegments
    intent: Create a dynamic segment
    question: How do I create a dynamic segment that includes contacts matching rules?
  - id: deleteSegmentsById
    intent: Delete a segment
    question: How do I delete a segment that a broadcast still references?
  - id: getSegmentsById
    intent: Get one segment
    question: What rules define a given segment?
  phrasing_ops: 10
  slug: agentisend-com-segments-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The support API from agentisend-com — 15 operation(s) for support.
  name: agentisend-com Support API
  phrasing_intents:
  - id: getSupport
    intent: List my support requests
    question: What support requests have I opened?
  - id: postSupport
    intent: Open a support request
    question: How do I open a support request with a subject and message?
  - id: getSupportAnswers
    intent: List published support answers
    question: What published answers are available to help me?
  - id: getSupportAnswersBySlug
    intent: Read one published support answer
    question: What does a specific published answer say?
  - id: postSupportAnswersBySlugHelpful
    intent: Mark a support answer as helpful
    question: Can I tell the support team whether an answer helped me?
  - id: getSupportAttachmentsByIdDownload
    intent: Download an attachment on my support request
    question: How do I download an attachment I uploaded to a support request?
  - id: getSupportConfig
    intent: Get support settings
    question: What topics can I open a support request about?
  - id: getSupportKnownIssues
    intent: List known issues
    question: What known issues are we watching right now?
  phrasing_ops: 16
  slug: agentisend-com-support-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The suppressions API from agentisend-com — 4 operation(s) for suppressions.
  name: agentisend-com Suppressions API
  phrasing_intents:
  - id: getSuppressions
    intent: List suppression entries
    question: Which email addresses are suppressed on my account?
  - id: postSuppressions
    intent: Suppress an email address or domain
    question: How do I stop emails going to a specific address?
  - id: postSuppressionsBatchAdd
    intent: Suppress up to 500 addresses at once
    question: Can I suppress many addresses in one request?
  - id: postSuppressionsBatchRemove
    intent: Remove up to 500 suppressions
    question: How do I lift suppressions on addresses I fixed?
  - id: deleteSuppressionsById
    intent: Remove a suppression entry
    question: How do I clear a hard bounce suppression?
  - id: getSuppressionsById
    intent: Get one suppression entry
    question: What are the details of a single suppression?
  phrasing_ops: 6
  slug: agentisend-com-suppressions-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The team API from agentisend-com — 6 operation(s) for team.
  name: agentisend-com Team API
  phrasing_intents:
  - id: postInviteByTokenAccept
    intent: Accept a team invitation
    question: How does a person accept an invitation to join a team?
  - id: getTeamInvites
    intent: List pending team invitations
    question: Which team invitations are still pending?
  - id: postTeamInvites
    intent: Invite someone to the team
    question: How do I invite a teammate to my account?
  - id: deleteTeamInvitesById
    intent: Cancel a pending team invitation
    question: How do I cancel an invitation that hasn't been accepted?
  - id: getTeamMe
    intent: See my team membership
    question: What role do I hold on this account?
  - id: getTeamMembers
    intent: List everyone on the team
    question: Who is on my team and what role does each hold?
  - id: postTeamMembers
    intent: Add a teammate to the account
    question: How do I add someone to my account?
  - id: deleteTeamMembersById
    intent: Remove a team member
    question: How do I remove someone from my team?
  phrasing_ops: 9
  slug: agentisend-com-team-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The templates API from agentisend-com — 9 operation(s) for templates.
  name: agentisend-com Templates API
  phrasing_intents:
  - id: getTemplates
    intent: List email templates
    question: Which email templates have I saved?
  - id: postTemplates
    intent: Create an email template draft
    question: How do I save a reusable email template?
  - id: deleteTemplatesById
    intent: Delete an email template
    question: How do I delete a template I no longer use?
  - id: getTemplatesById
    intent: Get one email template
    question: What subject and content does a particular template have?
  - id: patchTemplatesById
    intent: Edit an email template draft
    question: Can I change the subject or sender on a template draft?
  - id: getTemplatesByIdDiff
    intent: Compare two template versions
    question: How do I see what changed between two versions of a template?
  - id: postTemplatesByIdDuplicate
    intent: Copy a template into a new draft
    question: Can I make a copy of a template to edit without touching the original?
  - id: postTemplatesByIdPublish
    intent: Publish a template draft
    question: How do I make my template draft live?
  phrasing_ops: 12
  slug: agentisend-com-templates-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The topics API from agentisend-com — 2 operation(s) for topics.
  name: agentisend-com Topics API
  phrasing_intents:
  - id: getTopics
    intent: List subscription topics
    question: What subscription topics exist on my account?
  - id: postTopics
    intent: Create a subscription topic
    question: How do I add a new topic people can subscribe to?
  - id: deleteTopicsById
    intent: Delete a subscription topic
    question: How do I delete a topic and all answers about it?
  - id: getTopicsById
    intent: Get one subscription topic
    question: What is the description of a specific topic?
  - id: patchTopicsById
    intent: Rename or change a topic's default
    question: Can I rename a topic people already subscribed to?
  phrasing_ops: 5
  slug: agentisend-com-topics-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The trust API from agentisend-com — 4 operation(s) for trust.
  name: agentisend-com Trust API
  phrasing_intents:
  - id: postTrustAppeal
    intent: Appeal a trust standing
    question: How do I appeal a bad trust standing?
  - id: getTrustRemediation
    intent: Get the trust remediation checklist
    question: What trust remediation tasks are left for my account?
  - id: postTrustRemediation
    intent: Mark a trust remediation task done
    question: How do I mark a trust remediation task as done?
  - id: getTrustStanding
    intent: Get the account's trust standing
    question: What is my account's current trust standing?
  - id: getTrustThresholds
    intent: Get the trust thresholds
    question: What are the published trust thresholds?
  phrasing_ops: 5
  slug: agentisend-com-trust-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The usage API from agentisend-com — 2 operation(s) for usage.
  name: agentisend-com Usage API
  phrasing_intents:
  - id: getBilling
    intent: See my plan and limits
    question: Which plan am I on and what are my usage limits?
  - id: getUsage
    intent: Check my key usage this period
    question: How much of my budget have I used this period?
  phrasing_ops: 2
  slug: agentisend-com-usage-api
- baseURL: https://api.agentisend.com
  baseurl_source: declared
  description: The webhooks API from agentisend-com — 11 operation(s) for webhooks.
  name: agentisend-com Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: createWebhook
    intent: Register a webhook endpoint
    question: How do I receive email events at my own URL?
  - id: deleteWebhooksById
    intent: Delete a webhook endpoint and its queued deliveries
    question: How do I stop a webhook endpoint and clear its pending deliveries?
  - id: getWebhooksById
    intent: Fetch one webhook endpoint
    question: What URL and events does a specific webhook endpoint have?
  - id: patchWebhooksById
    intent: Update a webhook endpoint's URL or events
    question: Can I point an existing webhook at a new URL?
  - id: getWebhooksByIdDeadLetters
    intent: List deliveries a webhook exhausted retries on
    question: Which webhook deliveries failed every retry and are in the dead-letter queue?
  - id: getWebhooksByIdDeliveries
    intent: List all deliveries to a webhook endpoint
    question: What was the status of every delivery to a webhook endpoint?
  - id: getWebhooksByIdEvents
    intent: List events sent to a webhook endpoint
    question: Which events have been sent to a webhook endpoint?
  phrasing_ops: 14
  slug: agentisend-com-webhooks-api
artifact_total: 104
common:
- group: other
  href: https://artifacts.apis.io/agentisend-com/capabilities/agentisend-com-capability-edges.yml
  title: agentisend-com Business Capability Map
  type: CapabilityMap
  url: capabilities/agentisend-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/agentisend-com/agentic-access/agentisend-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentisend-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agentisend-com/rules/agentisend-com-rules.yml
  title: ''
  type: Spectral
  url: rules/agentisend-com-rules.yml
- group: design
  href: https://artifacts.apis.io/agentisend-com/json-ld/agentisend-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentisend-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentisend-com/vocabulary/agentisend-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentisend-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentisend-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentisend-com/data-model/agentisend-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentisend-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/agentisend-com/errors/agentisend-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentisend-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentisend-com/conformance/agentisend-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentisend-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentisend-com/llms/agentisend-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentisend-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/agentisend-com/well-known/agentisend-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentisend-com-security.txt
- group: agent
  href: https://artifacts.apis.io/agentisend-com/well-known/agentisend-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentisend-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentisend-com/hosts/agentisend-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentisend-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentisend-com/vendors/agentisend-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentisend-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentisend-com/packages/agentisend-com-packages.yml
  title: ''
  type: SDKs
  url: packages/agentisend-com-packages.yml
- group: build
  href: https://artifacts.apis.io/agentisend-com/packages/agentisend-com-packages.yml
  title: ''
  type: Packages
  url: packages/agentisend-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://agentisend.com/status
- group: auth
  title: ''
  type: Security
  url: https://agentisend.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://agentisend.com/glossary/sandbox
- group: operate
  title: ''
  type: ChangeLog
  url: https://agentisend.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://agentisend.com/docs/guides/quickstart
- group: auth
  href: https://artifacts.apis.io/agentisend-com/security/agentisend-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentisend-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentisend-com/security/agentisend-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentisend-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentisend.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agentisend.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://agentisend.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://agentisend.com/openapi.json
- group: operate
  title: ''
  type: Support
  url: https://agentisend.com/docs/guides/support
- group: company
  title: ''
  type: Blog
  url: https://agentisend.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fortuneflick
- group: commercial
  title: ''
  type: Pricing
  url: https://agentisend.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentisend.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentisend.com/privacy
- group: commercial
  href: https://artifacts.apis.io/agentisend-com/terms/agentisend-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentisend-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentisend-com/privacy/agentisend-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentisend-com-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agentisend.com/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://agentisend.com/openapi.json
  - status: null
    url: https://api.agentisend.com/openapi.json
  - status: 401
    url: https://api.agentisend.com/mcp
  - status: 200
    url: https://agentisend.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: AgentiSend provides a transactional email API designed specifically for AI agents, enabling them to send both transactional and marketing emails at scale. The platform offers per-key send budgets, approval queues, and a kill switch for account-wide control. It includes a rich set of features such as webhook event types, detailed deliverability analytics, DNS configuration assistance, and a developer-friendly OpenAPI specification. Pricing tiers range from a free tier with 5,000 emails per month to enterprise plans, and comprehensive documentation, pricing, and support pages are publicly available.
image: https://agentisend.com/brand/lockup-horizontal-light.png
json_schemas:
- name: DeleteAccountReply
  property_count: 5
  slug: agentisend-com-delete-account-reply
- name: DeleteDedicated_ipsBy_idReply
  property_count: 2
  slug: agentisend-com-delete-dedicated-ips-by-id-reply
- name: GetAccountReply
  property_count: 10
  slug: agentisend-com-get-account-reply
- name: GetAgent_actionsReply
  property_count: 4
  slug: agentisend-com-get-agent-actions-reply
- name: GetApi_keysReply
  property_count: 4
  slug: agentisend-com-get-api-keys-reply
- name: GetAppsumoLicenseReply
  property_count: 1
  slug: agentisend-com-get-appsumo-license-reply
- name: GetAudiencesBy_audienceIdContactsReply
  property_count: 4
  slug: agentisend-com-get-audiences-by-audience-id-contacts-reply
- name: GetAudit_logReply
  property_count: 4
  slug: agentisend-com-get-audit-log-reply
- name: GetAutomationsBy_idRunsBy_run_idReply
  property_count: 15
  slug: agentisend-com-get-automations-by-id-runs-by-run-id-reply
- name: GetAutomationsBy_idRunsReply
  property_count: 4
  slug: agentisend-com-get-automations-by-id-runs-reply
- name: GetAutomationsReply
  property_count: 4
  slug: agentisend-com-get-automations-reply
- name: GetBillingPlanReply
  property_count: 20
  slug: agentisend-com-get-billing-plan-reply
- name: GetBroadcastsBy_idReply
  property_count: 22
  slug: agentisend-com-get-broadcasts-by-id-reply
- name: GetBroadcastsReply
  property_count: 4
  slug: agentisend-com-get-broadcasts-reply
- name: GetContactsReply
  property_count: 4
  slug: agentisend-com-get-contacts-reply
- name: GetDedicated_ipsRampReply
  property_count: 1
  slug: agentisend-com-get-dedicated-ips-ramp-reply
- name: GetDedicated_ipsReply
  property_count: 4
  slug: agentisend-com-get-dedicated-ips-reply
- name: GetDedicated_ipsRoute_decisionBy_messageIdReply
  property_count: 3
  slug: agentisend-com-get-dedicated-ips-route-decision-by-message-id-reply
- name: GetDeliverabilityDomainsBy_idReply
  property_count: 12
  slug: agentisend-com-get-deliverability-domains-by-id-reply
- name: GetDomainsBy_idSetupReply
  property_count: 10
  slug: agentisend-com-get-domains-by-id-setup-reply
- name: GetDomainsReply
  property_count: 4
  slug: agentisend-com-get-domains-reply
- name: GetDomainsSetupBy_tokenReply
  property_count: 11
  slug: agentisend-com-get-domains-setup-by-token-reply
- name: GetEmailsBy_idReply
  property_count: 25
  slug: agentisend-com-get-emails-by-id-reply
- name: GetEmailsReceivingBy_idReply
  property_count: 24
  slug: agentisend-com-get-emails-receiving-by-id-reply
- name: GetEmailsReceivingReply
  property_count: 4
  slug: agentisend-com-get-emails-receiving-reply
- name: GetEmailsReply
  property_count: 4
  slug: agentisend-com-get-emails-reply
- name: GetLimitsKeysReply
  property_count: 4
  slug: agentisend-com-get-limits-keys-reply
- name: GetSegmentsBy_idContactsReply
  property_count: 4
  slug: agentisend-com-get-segments-by-id-contacts-reply
- name: GetTrustStandingReply
  property_count: 12
  slug: agentisend-com-get-trust-standing-reply
- name: GetUsageReply
  property_count: 11
  slug: agentisend-com-get-usage-reply
- name: PatchAccountBody
  property_count: 1
  slug: agentisend-com-patch-account-body
- name: PatchAccountOnboardingBody
  property_count: 8
  slug: agentisend-com-patch-account-onboarding-body
- name: PatchApi_keysBy_idBody
  property_count: 4
  slug: agentisend-com-patch-api-keys-by-id-body
- name: PatchApi_keysBy_idReply
  property_count: 18
  slug: agentisend-com-patch-api-keys-by-id-reply
- name: PatchAutomationsBy_idBody
  property_count: 5
  slug: agentisend-com-patch-automations-by-id-body
- name: PatchBroadcastsBy_idBody
  property_count: 13
  slug: agentisend-com-patch-broadcasts-by-id-body
- name: PatchContactsBy_idBody
  property_count: 7
  slug: agentisend-com-patch-contacts-by-id-body
- name: PatchDomainsBy_idBody
  property_count: 12
  slug: agentisend-com-patch-domains-by-id-body
- name: PostAgent_actionsBy_idApproveReply
  property_count: 3
  slug: agentisend-com-post-agent-actions-by-id-approve-reply
- name: PostAgent_actionsBy_idRejectBody
  property_count: 1
  slug: agentisend-com-post-agent-actions-by-id-reject-body
- name: PostAgent_actionsBy_idRejectReply
  property_count: 10
  slug: agentisend-com-post-agent-actions-by-id-reject-reply
- name: PostAgentSign_upBody
  property_count: 2
  slug: agentisend-com-post-agent-sign-up-body
- name: PostAgentSign_upReply
  property_count: 7
  slug: agentisend-com-post-agent-sign-up-reply
- name: PostAgentVerifyBody
  property_count: 1
  slug: agentisend-com-post-agent-verify-body
- name: PostAgentVerifyReply
  property_count: 3
  slug: agentisend-com-post-agent-verify-reply
- name: PostApi_keysBody
  property_count: 5
  slug: agentisend-com-post-api-keys-body
- name: PostApi_keysBy_idRotateReply
  property_count: 19
  slug: agentisend-com-post-api-keys-by-id-rotate-reply
- name: PostApi_keysReply
  property_count: 19
  slug: agentisend-com-post-api-keys-reply
- name: PostAppsumoRedeemBody
  property_count: 2
  slug: agentisend-com-post-appsumo-redeem-body
- name: PostAppsumoRedeemReply
  property_count: 3
  slug: agentisend-com-post-appsumo-redeem-reply
- name: PostAppsumoWebhookReply
  property_count: 2
  slug: agentisend-com-post-appsumo-webhook-reply
- name: PostAutomationsBody
  property_count: 5
  slug: agentisend-com-post-automations-body
- name: PostAutomationsReply
  property_count: 11
  slug: agentisend-com-post-automations-reply
- name: PostBroadcastsBody
  property_count: 15
  slug: agentisend-com-post-broadcasts-body
- name: PostBroadcastsBy_idSendReply
  property_count: 5
  slug: agentisend-com-post-broadcasts-by-id-send-reply
- name: PostBroadcastsReply
  property_count: 25
  slug: agentisend-com-post-broadcasts-reply
- name: PostContactsBody
  property_count: 10
  slug: agentisend-com-post-contacts-body
- name: PostContactsReply
  property_count: 12
  slug: agentisend-com-post-contacts-reply
- name: PostDedicated_ipsBody
  property_count: 2
  slug: agentisend-com-post-dedicated-ips-body
- name: PostDedicated_ipsReply
  property_count: 7
  slug: agentisend-com-post-dedicated-ips-reply
- name: PostDomainsBody
  property_count: 14
  slug: agentisend-com-post-domains-body
- name: PostDomainsReply
  property_count: 23
  slug: agentisend-com-post-domains-reply
- name: PostEmailsBatchBody
  property_count: 0
  slug: agentisend-com-post-emails-batch-body
- name: PostEmailsBody
  property_count: 21
  slug: agentisend-com-post-emails-body
- name: PostTemplatesBy_idPublishReply
  property_count: 4
  slug: agentisend-com-post-templates-by-id-publish-reply
- name: PostTrustAppealReply
  property_count: 13
  slug: agentisend-com-post-trust-appeal-reply
jsonld:
- class_count: 120
  name: Agentisend Com Context
  property_count: 268
  slug: agentisend-com-context
layout: provider
modified: '2026-10-30'
name: agentisend-com
nav: Providers
network: true
overview: 'agentisend-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Accounts API, Agent Actions API, Agents API, and 26 more. Tagged areas include Email, Transactional Email, AI Agents, and Software-as-a-Service.


  The agentisend-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  agentisend-com''s developer surface includes sandbox, changelog, getting-started guide, documentation, API reference, support, engineering blog, and 29 more developer resources.'
plans:
- name: agentisend-com Plans Pricing
  plan_count: 0
  slug: agentisend-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: agentisend-com Rate Limits
  slug: agentisend-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: agentisend-com API Rules
  rule_count: 16
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 2
  slug: agentisend-com-rules
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 55.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.94
  coverage:
    artifact_dirs: 42
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 80.9
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/agentisend-com/agentisend-com-2026-11-03T120401.png
security:
- kind: authentication
  name: agentisend-com Authentication
  slug: agentisend-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: agentisend-com Domain Security
  slug: agentisend-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: agentisend-com Vulnerability Disclosure
  slug: agentisend-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: send-email
  slug: agentisend-com-send-email
  url: https://artifacts.apis.io/agentisend-com/skills/agentisend-com-send-email.md
slug: agentisend-com
tags:
- Email
- Transactional Email
- AI Agents
- Software-as-a-Service
website: https://agentisend.com/
---
