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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 150
  human_in_the_loop: 5
  name: sendly-now Agentic Access
  operation_count: 275
  slug: sendly-now-agentic-access
  summary_line: 275 operations · 150 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: 'The signed-in person''s own account: profile, notification channels, data export, deletion, and the project the dashboard opens on. For a session or an agent acting for the person, never an API key. De'
  name: sendly-now Account API
  phrasing_intents:
  - id: deleteAccount
    intent: Delete my account
    question: How do I delete my account and everything it owns?
  - id: getProfile
    intent: Get my own profile
    question: What are my own profile details and notification preferences?
  - id: updateProfile
    intent: Change my display name or avatar
    question: Can I change my display name or avatar?
  - id: setActiveProject
    intent: Choose the dashboard's default project
    question: Which project does the dashboard open on?
  - id: listBrandLogos
    intent: List my projects' verified domains and sender logos
    question: Which domains and sender logos are verified for my projects?
  - id: listExports
    intent: List my data exports
    question: What data exports have I started?
  - id: exportData
    intent: Start a full data export
    question: How do I export all the data my account holds?
  - id: getExportDownloadLink
    intent: Download a finished data export
    question: How do I download a finished data export?
  phrasing_ops: 11
  slug: sendly-now-account-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: Aggregate sending and engagement metrics. Every read is bounded to a window of at most 90 days and cached for 15 minutes.
  name: sendly-now Analytics API
  phrasing_intents:
  - id: listActivity
    intent: List the project's activity feed
    question: How do I see the feed of sends, opens, bounces and workflow steps?
  - id: getActivityCount
    intent: Count recent activity events
    question: How many sends and bounces has our account had in the last 15 minutes?
  - id: getActivityStats
    intent: Summarize activity by type over a period
    question: What's the breakdown of my project's activity by type over a period?
  - id: listUpcomingActivity
    intent: List scheduled sends and workflow steps due soon
    question: What scheduled sends and workflow steps are due soon?
  - id: listTopEvents
    intent: List the most frequent events in a period
    question: Which events happen most often in my project over a period?
  - id: v1GetCampaignAnalytics
    intent: Get campaign totals and engagement rates
    question: How many campaigns were created and sent in a period, and what were their open and click rates?
  - id: v1GetAnalyticsTimeseries
    intent: Get daily email counts over a period
    question: Can I see daily counts of emails created, delivered, opened and clicked?
  - id: v1ListTopCampaigns
    intent: List the best-performing campaigns
    question: Which campaigns had the highest open rates in a period?
  phrasing_ops: 8
  slug: sendly-now-analytics-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: Project-scoped sending/API credentials. All four operations are documented; minting and rotation answer with a one-time reveal link rather than the secret, so a delegated caller never receives a key i
  name: sendly-now API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List a project's API keys
    question: Which API keys exist on my project?
  - id: createApiKey
    intent: Create an API key for a project
    question: How do I mint a new API key for my project?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I disable an API key that leaked?
  - id: getApiKey
    intent: Get an API key's details
    question: What scopes and name does a particular API key have?
  - id: rotateApiKey
    intent: Rotate an API key's secret
    question: What happens to old requests when I rotate a key's secret?
  phrasing_ops: 5
  slug: sendly-now-api-keys-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: The project's plan, its metered Stripe subscription, and the two Stripe-hosted pages (Checkout and the billing portal). An agent gets a single-use `/go/` link to a hosted page rather than its URL.
  name: sendly-now Billing API
  phrasing_intents:
  - id: getProEntitlement
    intent: Check my Pro entitlement
    question: Am I entitled to Pro features?
  - id: getBillingConsumption
    intent: See this billing period's usage and cost
    question: How many emails have I used this billing period and what is the cost?
  - id: listInvoices
    intent: List a project's invoices
    question: Which invoices have been issued for this project?
  - id: getBillingLimits
    intent: See a project's email caps per stream
    question: What are my monthly email caps per stream?
  - id: updateBillingLimits
    intent: Set a project's email caps per stream
    question: Can I change my monthly email caps per stream?
  - id: openBillingPortal
    intent: Open the Stripe billing portal
    question: How do I manage my subscription through the billing portal?
  - id: startCheckout
    intent: Start a pay-as-you-go checkout
    question: How does a user start paying as they use a project's resources?
  - id: getBillingStatus
    intent: Get plan, subscription and usage
    question: What plan is my project on and when does it renew?
  phrasing_ops: 10
  slug: sendly-now-billing-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: Bulk sends to a list, segment, or filtered audience. Served by the `/api/v1` surface (bare payloads, RFC 9457 errors).
  name: sendly-now Campaigns API
  phrasing_intents:
  - id: duplicateCampaign
    intent: Copy a campaign as a draft
    question: How do I make a copy of a campaign with the same sender and audience?
  - id: sendCampaignTest
    intent: Send a test copy of a campaign
    question: How do I send one test email of a campaign to myself?
  - id: v1ListCampaigns
    intent: List campaigns
    question: What campaigns have I created recently?
  - id: v1CreateCampaign
    intent: Create a campaign
    question: How do I create a new campaign in draft?
  - id: v1DeleteCampaign
    intent: Delete a draft campaign
    question: How do I delete a campaign I haven't sent yet?
  - id: v1GetCampaign
    intent: Retrieve a campaign
    question: What are the details of one campaign?
  - id: v1UpdateCampaign
    intent: Edit a campaign
    question: How do I change the subject of a campaign I'm still editing?
  - id: v1CancelCampaign
    intent: Cancel a scheduled or sending campaign
    question: How do I stop a campaign that is still scheduled or in flight?
  phrasing_ops: 14
  slug: sendly-now-campaigns-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: 'Drop-in endpoints for the Resend, SendGrid, Postmark, Mailgun and Plunk send APIs, so an existing integration can switch by changing its base URL and key. They are NOT the native API: each speaks its '
  name: sendly-now Compatibility API
  phrasing_intents:
  - id: compatMailgunSendMessage
    intent: Send an email in the Mailgun v3 format
    question: Can I send a Mailgun v3-style message from my own domain?
  - id: compatPlunkSendEmail
    intent: Send an email through the Plunk API
    question: How do I send an email that Plunk would accept, with a reply-to address?
  - id: compatPostmarkSendEmail
    intent: Send an email through the Postmark API
    question: How do I send an email with Postmark's envelope format?
  - id: compatPostmarkSendBatch
    intent: Send a batch of emails through Postmark
    question: Can I send many Postmark-style emails in one request?
  - id: compatResendSendEmail
    intent: Send an email through the Resend API
    question: How do I send an email that Resend would accept, with a scheduled time?
  - id: compatResendSendBatch
    intent: Send a batch of emails through Resend
    question: Can I send many Resend-style emails in one request?
  - id: compatResendGetEmail
    intent: Retrieve an email via the Resend API
    question: How do I look up a single email by ID through Resend?
  - id: compatSendgridSendMail
    intent: Send an email through the SendGrid API
    question: How do I send an email with SendGrid's v3 mail.send format?
  phrasing_ops: 8
  slug: sendly-now-compatibility-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: 'The services a project or a person is connected to: the project''s Slack workspace, the domains whose DNS DoDomain manages, and the AI apps connected to a person''s account. A connection starts in the p'
  name: sendly-now Connections API
  phrasing_intents:
  - id: reverifyDomainConnection
    intent: Ask DoDomain to re-check a domain's DNS
    question: How do I get DoDomain to re-check my domain's DNS after I changed it?
  - id: disconnectSlack
    intent: Disconnect the project's Slack connection
    question: How do I disconnect my project from Slack?
  - id: getSlackConnection
    intent: Show the project's Slack connection
    question: Which Slack workspace is my project connected to?
  - id: updateSlackNotifications
    intent: Choose which notices post to Slack
    question: Can I stop Slack from getting notifications about certain events?
  - id: listConnectedApps
    intent: List AI apps connected to my account
    question: Which AI apps have I connected to my account?
  - id: revokeConnectedApp
    intent: Disconnect an AI app from my account
    question: How do I revoke an AI app's access to my account?
  - id: narrowConnectedApp
    intent: Reduce an AI app's permissions
    question: Can I take away some permissions from an app I connected?
  - id: listConnections
    intent: List all connected services
    question: Which services are connected to my project?
  phrasing_ops: 9
  slug: sendly-now-connections-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: Manage subscribers and per-contact custom data.
  name: sendly-now Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: Which contacts are subscribed to my project?
  - id: createContact
    intent: Create a contact
    question: How do I add a new subscriber to my project?
  - id: bulkDeleteContacts
    intent: Delete contacts by id or email
    question: Can I delete contacts by their email addresses?
  - id: bulkCreateContacts
    intent: Create many contacts at once
    question: Can I import a batch of new contacts in one call?
  - id: bulkDeleteContacts2
    intent: Delete up to 1000 contacts by id or email
    question: Can I delete contacts by email address in bulk?
  - id: bulkPurgeContacts
    intent: Permanently erase contacts and block their addresses
    question: How do I erase contacts and their history for GDPR?
  - id: bulkSetSubscription
    intent: Subscribe or unsubscribe many contacts at once
    question: How do I opt a batch of contacts into or out of my newsletter?
  - id: bulkSetSubscription2
    intent: Subscribe or unsubscribe many contacts
    question: Can I change the subscription status of many contacts in one call?
  phrasing_ops: 25
  slug: sendly-now-contacts-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: 'Why mail from one of your domains is or is not arriving: DNS identity, recent delivery outcomes, and one recipient''s suppression state, composed into findings.'
  name: sendly-now Deliverability API
  phrasing_intents:
  - id: v1DiagnoseDeliverability
    intent: Diagnose why mail to a domain isn't arriving
    question: Why are emails from my domain not reaching recipients?
  - id: v1ListDmarcReports
    intent: List DMARC aggregate reports
    question: Which domains have been spoofed in DMARC reports?
  - id: v1ListRecipientDomainStats
    intent: Show delivery outcomes per recipient domain
    question: Which recipient domains are bouncing or getting complaints?
  phrasing_ops: 3
  slug: sendly-now-deliverability-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: Register sending domains and manage SES verification.
  name: sendly-now Domains API
  phrasing_intents:
  - id: listDomains
    intent: List sending domains (v2)
    question: Which sending domains are registered in my project?
  - id: addDomain
    intent: Register a sending domain (v2)
    question: How do I add a new sending domain with SES and DKIM tokens?
  - id: deleteDomain
    intent: Remove a sending domain (v2)
    question: How do I remove a sending domain from my project?
  - id: getDomain
    intent: Get a sending domain (v2)
    question: What is the verification status of one sending domain?
  - id: assignDomainStream
    intent: Assign a sending domain to a stream (v2)
    question: How do I make a sending domain carry only transactional mail?
  - id: getDomainConnectStatus
    intent: Check one-click DNS setup for a domain (v2)
    question: Can my DNS provider set up a sending domain in one click?
  - id: startDomainSetup
    intent: Start guided DNS setup for a domain (v2)
    question: How do I get a guided session to publish a domain's DNS records?
  - id: getDomainVerification
    intent: Check a domain's SES verification status (v2)
    question: Is my sending domain verified by SES yet?
  phrasing_ops: 20
  slug: sendly-now-domains-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: Send transactional email and inspect deliveries.
  name: sendly-now Emails API
  phrasing_intents:
  - id: listEmails
    intent: List sent emails
    question: Which emails have I sent from my project?
  - id: sendEmail
    intent: Send one transactional email
    question: How do I send a single transactional email with a template?
  - id: sendEmailBatch
    intent: Send up to 100 emails in one request
    question: Can I send a batch of emails in a single request?
  - id: getEmail
    intent: Get one email and its delivery history
    question: What happened to a specific email I sent?
  - id: rescheduleEmail
    intent: Reschedule a pending email
    question: Can I move a pending email to a later time?
  - id: cancelScheduledEmail
    intent: Cancel a scheduled email
    question: Can I cancel an email that hasn't been sent yet?
  - id: v1SendEmail
    intent: Send a transactional email and get delivery status
    question: How do I send an email and get its delivery status back in one call?
  - id: v1SendTestEmail
    intent: Send a sandbox test email
    question: How do I test that sending works before verifying my domain?
  phrasing_ops: 8
  slug: sendly-now-emails-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: Track custom contact events from your application.
  name: sendly-now Events API
  phrasing_intents:
  - id: listContactEvents
    intent: List a contact's recorded events
    question: What events has a particular contact triggered?
  - id: deleteEventType
    intent: Delete a custom event type
    question: Can I delete an event name and all events recorded under it?
  - id: getEventUsage
    intent: See which workflows use an event
    question: Which workflows and segments are using a given event name?
  - id: trackEvent
    intent: Record a custom event for a contact
    question: How do I record a custom event for a contact by email?
  - id: v1ListEvents
    intent: List recorded events
    question: What events have been recorded in my project?
  - id: v1TrackEvent
    intent: Record a custom event
    question: How do I record an event that triggers workflows and segments?
  - id: v1ListEventNames
    intent: List every event name in the project
    question: What custom event names have been recorded in my project?
  - id: v1GetEventStats
    intent: Get event counts over a time window
    question: How many times has each event been recorded over the last 30 days?
  phrasing_ops: 8
  slug: sendly-now-events-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: Self-serve list membership. These two endpoints accept sending-only keys so they can back a public subscribe/unsubscribe form; list management itself is dashboard-only.
  name: sendly-now Lists API
  phrasing_intents:
  - id: listListMembers
    intent: List the contacts on a subscriber list
    question: Who is on a particular subscriber list?
  - id: subscribeToList
    intent: Subscribe a contact to a list
    question: How do I add someone to a subscriber list?
  - id: unsubscribeFromList
    intent: Unsubscribe a contact from a list
    question: How do I remove someone from a subscriber list?
  - id: v1ListLists
    intent: List subscriber lists
    question: What subscriber lists do I have?
  - id: v1CreateList
    intent: Create a subscriber list
    question: How do I create a new subscriber list?
  - id: v1DeleteList
    intent: Delete a subscriber list
    question: How do I delete a subscriber list?
  - id: v1GetList
    intent: Retrieve a subscriber list
    question: How do I look up one subscriber list by id?
  - id: v1UpdateList
    intent: Update a subscriber list
    question: How do I rename a subscriber list?
  phrasing_ops: 8
  slug: sendly-now-lists-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: Real receiving mailboxes on your verified domains. Creating one changes how that domain's mail is routed; the messages a mailbox receives are not part of this API.
  name: sendly-now Mailboxes API
  phrasing_intents:
  - id: listInboxConversations
    intent: List every inbox conversation
    question: What conversations have arrived in all mailboxes of my project?
  - id: listMailboxes
    intent: List mailboxes on verified domains
    question: Which mailboxes exist on my verified domains?
  - id: createMailbox
    intent: Provision a receiving mailbox
    question: How do I get a real mailbox like support@mydomain.com on a verified domain?
  - id: deleteMailbox
    intent: Delete a mailbox and its mail account
    question: How do I delete a mailbox and erase every message it holds?
  - id: getMailbox
    intent: Get a mailbox's IMAP and SMTP settings
    question: What IMAP and SMTP host, port and username does a mail client need for a mailbox?
  - id: listAppPasswords
    intent: List a mailbox's app passwords
    question: Which app passwords have been issued for a mailbox?
  - id: createAppPassword
    intent: Create an app password for a mailbox
    question: How do I mint an IMAP/SMTP credential for a mail client?
  - id: revokeAppPassword
    intent: Revoke an app password
    question: How do I revoke an app password so a mail client stops authenticating?
  phrasing_ops: 19
  slug: sendly-now-mailboxes-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: 'A project''s members and their roles. A project is the team: a member is added by the email of an existing Sendly account and joins at once, so there are no pending invitations. For a session or an age'
  name: sendly-now Members API
  phrasing_intents:
  - id: listMembers
    intent: List the members of a project
    question: Who are the members of a project?
  - id: inviteMember
    intent: Invite a person to a project
    question: How do I add someone to a project by email?
  - id: removeMember
    intent: Remove a member from a project
    question: How do I take someone's access to a project away?
  - id: updateMemberRole
    intent: Change a member's role in a project
    question: How do I make someone a project admin?
  phrasing_ops: 4
  slug: sendly-now-members-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: 'The organizations a person belongs to, each a group of projects: their overview and the merged inbox across their mailboxes. An organization never widens project access; every figure covers only the p'
  name: sendly-now Organizations API
  phrasing_intents:
  - id: listOrgs
    intent: List the organizations I belong to
    question: Which organizations do I belong to, and what role do I have in each?
  - id: listOrgInboxConversations
    intent: List conversations across an organization's mailboxes
    question: How do I see the newest conversations across every mailbox in an organization?
  - id: getOrgInboxCounts
    intent: Count unread and open conversations per mailbox
    question: How many unread and open conversations are there across each mailbox in my organization?
  - id: listOrgInboxMailboxes
    intent: List mailboxes covered by the org-wide inbox
    question: Which mailboxes does the organization-wide inbox cover?
  - id: listOrgMailboxes
    intent: List all mailboxes and setup needs across the org
    question: Which mailboxes still need setup in my organization?
  - id: getOrgOverview
    intent: Summarize sending volume and delivery across an org
    question: How much has my organization sent lately, and what are its delivery rates?
  - id: refreshOrg
    intent: Recompute an organization's overview figures now
    question: Can I force an organization's overview figures to recalculate right away?
  phrasing_ops: 7
  slug: sendly-now-organizations-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: The project a credential is scoped to, and creating new ones. Configuring an existing project stays a dashboard action.
  name: sendly-now Projects API
  phrasing_intents:
  - id: getAuditLog
    intent: Show who changed what in a project
    question: Who changed what in my project recently?
  - id: getProjectSecurity
    intent: Check a project's sending health and security
    question: Is my project suspended or sending blocked?
  - id: getProjectSetupState
    intent: Show which onboarding steps a project has finished
    question: What onboarding steps has my project completed?
  - id: listMyProjects
    intent: List the projects I belong to
    question: Which projects am I a member of?
  - id: createProject
    intent: Create a new project
    question: How do I create a new project?
  - id: deleteProject
    intent: Delete a project and its data
    question: How do I delete a project and everything in it?
  - id: updateProject
    intent: Rename a project or change its settings
    question: Can I rename a project or change its language?
  - id: resetProject
    intent: Erase a project's data but keep its domains
    question: Can I wipe a project's emails and events but keep its domains?
  phrasing_ops: 9
  slug: sendly-now-projects-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: Saved audiences — a `DYNAMIC` filter re-evaluated on read, or a `STATIC` membership list. Served by the `/api/v1` surface (bare payloads, RFC 9457 errors).
  name: sendly-now Segments API
  phrasing_intents:
  - id: computeSegment
    intent: Recompute a segment's matching contacts
    question: How do I force a segment to re-evaluate which contacts match its rules?
  - id: removeSegmentMembers
    intent: Remove addresses from a static segment
    question: How do I take addresses out of a static segment without deleting the contacts?
  - id: addSegmentMembers
    intent: Add addresses to a static segment
    question: How do I add new email addresses to a static segment?
  - id: refreshSegment
    intent: Recalculate a segment's member count now
    question: How many contacts actually belong to a segment right now?
  - id: v1ListSegments
    intent: List my segments
    question: Which segments do I have set up?
  - id: v1CreateSegment
    intent: Create a segment
    question: How do I create a saved filter that counts contacts automatically?
  - id: v1DeleteSegment
    intent: Delete a segment
    question: How do I delete a segment?
  - id: v1GetSegment
    intent: Get a segment
    question: What condition and member count does a segment have?
  phrasing_ops: 10
  slug: sendly-now-segments-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: Write to Sendly's support team and list what was written, and appeal a project's sending suspension. A ticket reaches the same inbox as the dashboard's support form.
  name: sendly-now Support API
  phrasing_intents:
  - id: listAppeals
    intent: List a project's suspension appeals
    question: What appeals has my suspended project already filed?
  - id: createAppeal
    intent: Appeal a sending suspension
    question: How do I get my project's sending suspended back?
  - id: listSupportTickets
    intent: List support tickets
    question: What support tickets have I opened?
  - id: createSupportTicket
    intent: Contact Sendly support
    question: How do I email Sendly support from the API?
  phrasing_ops: 4
  slug: sendly-now-support-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: Project-scoped suppression list. Hard bounces and complaints land here automatically.
  name: sendly-now Suppression API
  phrasing_intents:
  - id: listSuppressions
    intent: List addresses on the suppression list
    question: Which email addresses are on my suppression list?
  - id: addSuppression
    intent: Suppress an email address
    question: How do I stop sending mail to an address that asked to be unsubscribed?
  - id: removeSuppression
    intent: Remove an address from the suppression list
    question: How do I put an address back into the send pipeline?
  - id: checkSuppression
    intent: Check whether an email is suppressed
    question: Is a particular address on the suppression list?
  - id: v1ListSuppressions
    intent: List suppressed addresses (v1)
    question: Which addresses are suppressed in the v1 suppression list?
  - id: v1CreateSuppression
    intent: Suppress an address (v1)
    question: How do I suppress an address so it never receives mail again?
  - id: v1DeleteSuppression
    intent: Remove an address from the suppression list (v1)
    question: How do I clear a suppression record so mail can go through again?
  - id: v1GetSuppression
    intent: Check suppression status (v1)
    question: Is an address suppressed according to the v1 suppression record?
  phrasing_ops: 8
  slug: sendly-now-suppression-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: Reusable email templates referenced by send operations.
  name: sendly-now Templates API
  phrasing_intents:
  - id: listSnippets
    intent: List reusable template fragments
    question: What reusable snippets are available for my email templates?
  - id: createSnippet
    intent: Create a reusable template fragment
    question: How do I create a reusable snippet that templates can include?
  - id: deleteSnippet
    intent: Delete a reusable template fragment
    question: Can I delete a reusable snippet I no longer use?
  - id: getSnippet
    intent: Get a reusable template fragment
    question: What does a particular reusable snippet contain?
  - id: updateSnippet
    intent: Update a reusable template fragment
    question: How do I change the content of an existing snippet?
  - id: listTemplates
    intent: List email templates
    question: Which email templates do I have?
  - id: createTemplate
    intent: Create an email template
    question: How do I create a new email template?
  - id: deleteTemplate
    intent: Delete an email template
    question: Can I delete an email template that is still in use?
  phrasing_ops: 20
  slug: sendly-now-templates-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: 'The subjects you mail about, and what each contact has said about them. A topic answer is a standing decision rather than an audience filter: it applies whatever audience a campaign selects, so it can'
  name: sendly-now Topics API
  phrasing_intents:
  - id: v1GetContactTopicPreferences
    intent: Read a contact's topic preferences
    question: What does a contact have said they want to receive?
  - id: v1ListTopics
    intent: List topics
    question: Which topics does this project mail about?
  - id: v1CreateTopic
    intent: Create a topic
    question: How do I add a new topic to my project?
  - id: v1GetTopic
    intent: Retrieve a topic
    question: What are the details of a specific topic?
  - id: v1UpdateTopic
    intent: Rename, re-describe or archive a topic
    question: How do I rename a topic or change its description?
  - id: v1SetTopicSubscription
    intent: Subscribe or unsubscribe a contact from a topic
    question: How do I subscribe a contact to a topic?
  phrasing_ops: 6
  slug: sendly-now-topics-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: Current email usage against the monthly and daily limits the platform enforces.
  name: sendly-now Usage API
  phrasing_intents:
  - id: listApiRequests
    intent: List a project's recent API requests
    question: Which API requests did my project make recently, and which failed?
  - id: getApiUsage
    intent: Show a project's API request volume over time
    question: How has my project's API request volume trended over time?
  - id: v1GetUsage
    intent: Check current usage and limits
    question: How many email sends have I used against my monthly cap?
  phrasing_ops: 3
  slug: sendly-now-usage-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: 'Bulk email validation, billed per address: a bounded synchronous batch, and background runs over a whole list. Distinct from `Verify`, which is the one open, unauthenticated, single-address endpoint t'
  name: sendly-now Validation API
  phrasing_intents:
  - id: v1ValidateEmails
    intent: Validate a batch of email addresses
    question: How do I check whether a batch of email addresses can actually receive mail?
  - id: v1StartListValidationRun
    intent: Validate every address on a list
    question: How do I clean a whole contact list of undeliverable addresses?
  - id: v1GetValidationRun
    intent: Check a validation run's progress
    question: Has my list validation run finished yet?
  - id: v1ListValidationRunResults
    intent: List a validation run's verdicts
    question: Which addresses on my list were undeliverable?
  phrasing_ops: 4
  slug: sendly-now-validation-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: Open email-validation endpoint (no auth required). Used by the marketing-site verifier.
  name: sendly-now Verify API
  phrasing_intents:
  - id: verifyEmailAddress
    intent: Check an email address for validity
    question: Is this email address valid syntax and deliverable?
  phrasing_ops: 1
  slug: sendly-now-verify-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: User-managed outbound webhooks for email and contact events.
  name: sendly-now Webhooks API
  phrasing_intents:
  - id: v1ListWebhooks
    intent: List webhook endpoints (v1)
    question: Which webhook endpoints are registered in the v1 API?
  - id: v1CreateWebhook
    intent: Register a webhook endpoint (v1)
    question: How do I register a URL to receive signed webhook events in the v1 API?
  - id: v1DeleteWebhook
    intent: Delete a webhook endpoint (v1)
    question: How do I remove a webhook endpoint from the v1 API?
  - id: v1GetWebhook
    intent: Get a webhook endpoint (v1)
    question: What URL and events does a v1 webhook endpoint subscribe to?
  - id: v1UpdateWebhook
    intent: Update a webhook endpoint (v1)
    question: Can I change the URL or event types of a v1 webhook?
  - id: v1RotateWebhookSecret
    intent: Rotate a webhook signing secret (v1)
    question: How do I rotate the signing secret of a v1 webhook?
  - id: listWebhooks
    intent: List user webhooks (legacy)
    question: Which outbound webhooks do I have in the legacy API?
  - id: createWebhook
    intent: Register a webhook endpoint (legacy)
    question: How do I register a new outbound webhook in the legacy API?
  phrasing_ops: 16
  slug: sendly-now-webhooks-api
- baseURL: https://api.sendly.now
  baseurl_source: declared
  description: Event-triggered automations and the contact runs through them. Served by the `/api/v1` surface (bare payloads, RFC 9457 errors).
  name: sendly-now Workflows API
  phrasing_intents:
  - id: v1ListWorkflows
    intent: List automation workflows
    question: Which automation workflows do I have set up?
  - id: v1CreateWorkflow
    intent: Create an automation workflow
    question: How do I create a workflow that runs on a schedule?
  - id: v1CancelWorkflowExecution
    intent: Cancel one workflow run
    question: How do I stop a single workflow run that is still running?
  - id: v1DeleteWorkflow
    intent: Delete an automation workflow
    question: Can I delete a workflow while it still has running executions?
  - id: v1GetWorkflow
    intent: Get an automation workflow
    question: What trigger and rate cap does a workflow have?
  - id: v1UpdateWorkflow
    intent: Update an automation workflow
    question: How do I change a workflow's trigger type?
  - id: v1CloneWorkflow
    intent: Clone an automation workflow
    question: How do I copy a workflow to review it before changing the original?
  - id: v1ListWorkflowExecutions
    intent: List a workflow's runs
    question: Which contacts did a workflow run for?
  phrasing_ops: 27
  slug: sendly-now-workflows-api
artifact_total: 108
asyncapis:
- description: ''
  name: Sendly Now Webhooks
  slug: sendly-now-webhooks
common:
- group: other
  href: https://artifacts.apis.io/sendly-now/capabilities/sendly-now-capability-edges.yml
  title: sendly-now Business Capability Map
  type: CapabilityMap
  url: capabilities/sendly-now-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sendly-now/agentic-access/sendly-now-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sendly-now-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sendly-now/plans/sendly-now-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendly-now-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sendly-now/rules/sendly-now-rules.yml
  title: ''
  type: Spectral
  url: rules/sendly-now-rules.yml
- group: design
  href: https://artifacts.apis.io/sendly-now/json-ld/sendly-now-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sendly-now-context.jsonld
- group: design
  href: https://artifacts.apis.io/sendly-now/vocabulary/sendly-now-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sendly-now-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sendly-now/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sendly-now/asyncapi/sendly-now-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sendly-now-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sendly-now/data-model/sendly-now-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendly-now-data-model.yml
- group: design
  href: https://artifacts.apis.io/sendly-now/conventions/sendly-now-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sendly-now-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendly-now/conventions/sendly-now-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendly-now-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sendly-now/security/sendly-now-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sendly-now-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sendly-now/authentication/sendly-now-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendly-now-authentication.yml
- group: design
  href: https://artifacts.apis.io/sendly-now/errors/sendly-now-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendly-now-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendly-now/conformance/sendly-now-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendly-now-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sendly-now/llms/sendly-now-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendly-now-llms.txt
- group: auth
  href: https://artifacts.apis.io/sendly-now/well-known/sendly-now-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sendly-now-security.txt
- group: auth
  href: https://artifacts.apis.io/sendly-now/well-known/sendly-now-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sendly-now-app-security.txt
- group: auth
  href: https://artifacts.apis.io/sendly-now/well-known/sendly-now-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sendly-now-api-security.txt
- group: agent
  href: https://artifacts.apis.io/sendly-now/well-known/sendly-now-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendly-now-well-known.yml
- group: other
  href: https://artifacts.apis.io/sendly-now/hosts/sendly-now-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendly-now-hosts.yml
- group: other
  href: https://artifacts.apis.io/sendly-now/vendors/sendly-now-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sendly-now-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://sendly.now/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sendly.now/
- group: start
  title: ''
  type: Login
  url: https://app.sendly.now/auth/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DevinoSolutions
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sendly.now\\\
- group: docs
  title: ''
  type: APIReference
  url: https://sendly.now/changelog
- group: auth
  href: https://artifacts.apis.io/sendly-now/scopes/sendly-now-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sendly-now-scopes.yml
- group: auth
  href: https://artifacts.apis.io/sendly-now/security/sendly-now-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sendly-now-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sendly-now/security/sendly-now-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendly-now-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendly.now/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sendly.now/
- group: commercial
  title: ''
  type: Pricing
  url: https://sendly.now/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendly.now/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendly.now/privacy
- group: operate
  title: ''
  type: Support
  url: https://app.sendly.now/support
- group: commercial
  href: https://artifacts.apis.io/sendly-now/terms/sendly-now-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sendly-now-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sendly-now/privacy/sendly-now-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sendly-now-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sendly-now/eligibility/sendly-now-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sendly-now-eligibility.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://sendly.now/openapi.json
  - status: null
    url: https://docs.sendly.now/openapi.json
  - status: 401
    url: https://api.sendly.now/api/mcp
  - status: 401
    url: https://app.sendly.now/api/mcp
  - status: 200
    url: https://sendly.now/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: Sendly provides an Email API enhanced with AI capabilities for both transactional and marketing communications. It offers features such as scoped API keys, phishing screening, visual workflow builders, and integrations with Claude AI. Developers can send emails, manage campaigns, and verify domains through a unified API platform.
finops:
- has_sources: true
  method: derived
  name: sendly-now Finops
  primary_unit: subscription
  service_category: ''
  slug: sendly-now-finops
  template: false
image: https://sendly.now/og-image.png
json_schemas:
- name: AccountDeletionScheduled
  property_count: 4
  slug: sendly-now-account-deletion-scheduled
- name: AnalyticsCampaignStatsV1
  property_count: 6
  slug: sendly-now-analytics-campaign-stats-v1
- name: AnalyticsTimeseriesV1
  property_count: 2
  slug: sendly-now-analytics-timeseries-v1
- name: AnalyticsTopCampaignsV1
  property_count: 2
  slug: sendly-now-analytics-top-campaigns-v1
- name: ApiKeyListResponse
  property_count: 2
  slug: sendly-now-api-key-list-response
- name: ApiKey
  property_count: 11
  slug: sendly-now-api-key
- name: BillingLimits
  property_count: 5
  slug: sendly-now-billing-limits
- name: BillingStatus
  property_count: 5
  slug: sendly-now-billing-status
- name: BrandLogos
  property_count: 2
  slug: sendly-now-brand-logos
- name: CampaignV1Create
  property_count: 13
  slug: sendly-now-campaign-v1-create
- name: CampaignV1FailureList
  property_count: 4
  slug: sendly-now-campaign-v1-failure-list
- name: CampaignV1List
  property_count: 3
  slug: sendly-now-campaign-v1-list
- name: CampaignV1
  property_count: 11
  slug: sendly-now-campaign-v1
- name: CampaignV1Stats
  property_count: 10
  slug: sendly-now-campaign-v1-stats
- name: CampaignV1Update
  property_count: 13
  slug: sendly-now-campaign-v1-update
- name: ComposeMailboxMessage
  property_count: 6
  slug: sendly-now-compose-mailbox-message
- name: ConnectLinks
  property_count: 1
  slug: sendly-now-connect-links
- name: ConnectedAppList
  property_count: 2
  slug: sendly-now-connected-app-list
- name: ConnectedAppRevoked
  property_count: 2
  slug: sendly-now-connected-app-revoked
- name: Connections
  property_count: 3
  slug: sendly-now-connections
- name: ContactListResponse
  property_count: 2
  slug: sendly-now-contact-list-response
- name: Contact
  property_count: 7
  slug: sendly-now-contact
- name: ContactV1Create
  property_count: 3
  slug: sendly-now-contact-v1-create
- name: ContactV1
  property_count: 6
  slug: sendly-now-contact-v1
- name: ContactV1Update
  property_count: 2
  slug: sendly-now-contact-v1-update
- name: CreateApiKeyBody
  property_count: 6
  slug: sendly-now-create-api-key-body
- name: CreateContact
  property_count: 3
  slug: sendly-now-create-contact
- name: DataExportList
  property_count: 2
  slug: sendly-now-data-export-list
- name: DataExportStarted
  property_count: 2
  slug: sendly-now-data-export-started
- name: DeliverabilityDiagnosisV1
  property_count: 7
  slug: sendly-now-deliverability-diagnosis-v1
- name: DmarcReportV1List
  property_count: 4
  slug: sendly-now-dmarc-report-v1-list
- name: DomainLogoReadinessV1
  property_count: 5
  slug: sendly-now-domain-logo-readiness-v1
- name: Domain
  property_count: 19
  slug: sendly-now-domain
- name: EventStatsV1
  property_count: 2
  slug: sendly-now-event-stats-v1
- name: EventTrackV1
  property_count: 3
  slug: sendly-now-event-track-v1
- name: EventV1List
  property_count: 3
  slug: sendly-now-event-v1-list
- name: EventV1
  property_count: 6
  slug: sendly-now-event-v1
- name: HostedPageLink
  property_count: 5
  slug: sendly-now-hosted-page-link
- name: ListSubscribeResponse
  property_count: 2
  slug: sendly-now-list-subscribe-response
- name: ListSubscribe
  property_count: 3
  slug: sendly-now-list-subscribe
- name: ListV1Create
  property_count: 5
  slug: sendly-now-list-v1-create
- name: ListV1List
  property_count: 3
  slug: sendly-now-list-v1-list
- name: ListV1
  property_count: 9
  slug: sendly-now-list-v1
- name: ListV1Update
  property_count: 5
  slug: sendly-now-list-v1-update
- name: MailboxConversationReplyBody
  property_count: 2
  slug: sendly-now-mailbox-conversation-reply-body
- name: NotificationPreferences
  property_count: 2
  slug: sendly-now-notification-preferences
- name: PlanList
  property_count: 1
  slug: sendly-now-plan-list
- name: Profile
  property_count: 8
  slug: sendly-now-profile
- name: ProjectListEntry
  property_count: 19
  slug: sendly-now-project-list-entry
- name: ProjectMemberList
  property_count: 2
  slug: sendly-now-project-member-list
- name: ProjectMemberRemoved
  property_count: 2
  slug: sendly-now-project-member-removed
- name: ProjectMember
  property_count: 2
  slug: sendly-now-project-member
- name: ProjectPickerEntry
  property_count: 8
  slug: sendly-now-project-picker-entry
- name: ProjectRecord
  property_count: 17
  slug: sendly-now-project-record
- name: ProjectV1
  property_count: 8
  slug: sendly-now-project-v1
- name: RecipientDomainStatsV1List
  property_count: 3
  slug: sendly-now-recipient-domain-stats-v1-list
- name: SegmentV1Create
  property_count: 5
  slug: sendly-now-segment-v1-create
- name: SegmentV1
  property_count: 9
  slug: sendly-now-segment-v1
- name: SendEmail
  property_count: 15
  slug: sendly-now-send-email
- name: SendEmailV1
  property_count: 15
  slug: sendly-now-send-email-v1
- name: SlackConnection
  property_count: 2
  slug: sendly-now-slack-connection
- name: SlackInstallationUpdated
  property_count: 2
  slug: sendly-now-slack-installation-updated
- name: SubscriptionChange
  property_count: 7
  slug: sendly-now-subscription-change
- name: SuccessEmpty
  property_count: 1
  slug: sendly-now-success-empty
- name: TrackEventResponse
  property_count: 2
  slug: sendly-now-track-event-response
- name: TrackEvent
  property_count: 4
  slug: sendly-now-track-event
jsonld:
- class_count: 120
  name: Sendly Now Context
  property_count: 246
  slug: sendly-now-context
layout: provider
modified: '2026-10-31'
name: sendly-now
nav: Providers
network: true
overview: 'sendly-now publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Account API, Analytics API, API Keys API, and 24 more. Tagged areas include Email, Transactional Email, Marketing Campaigns, Workflow Automation, and AI Integration.


  The sendly-now catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  sendly-now''s developer surface includes authentication, API reference, documentation, pricing, support, and 35 more developer resources.'
plans:
- name: sendly-now Plans Pricing
  plan_count: 2
  slug: sendly-now-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: sendly-now API Rules
  rule_count: 18
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 4
  slug: sendly-now-rules
scopes:
- name: sendly-now Scopes
  scope_count: 50
  slug: sendly-now-scopes
  summary_line: 50 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 59.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.32
  coverage:
    artifact_dirs: 37
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 81.6
    developer_ergonomics: 39.0
    discoverability: 83.9
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/sendly-now/sendly-now-2026-11-03T143027.png
security:
- kind: authentication
  name: sendly-now Authentication
  slug: sendly-now-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: sendly-now Domain Security
  slug: sendly-now-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: sendly-now Vulnerability Disclosure
  slug: sendly-now-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: sendly-now-billing-summary
  slug: sendly-now-billing-summary
  url: https://artifacts.apis.io/sendly-now/skills/sendly-now-billing-summary.md
- name: sendly-now-create-and-retrieve-contact
  slug: sendly-now-create-and-retrieve-contact
  url: https://artifacts.apis.io/sendly-now/skills/sendly-now-create-and-retrieve-contact.md
- name: sendly-now-create-configure-webhook
  slug: sendly-now-create-configure-webhook
  url: https://artifacts.apis.io/sendly-now/skills/sendly-now-create-configure-webhook.md
- name: sendly-now-export-account-data
  slug: sendly-now-export-account-data
  url: https://artifacts.apis.io/sendly-now/skills/sendly-now-export-account-data.md
- name: sendly-now-org-overview
  slug: sendly-now-org-overview
  url: https://artifacts.apis.io/sendly-now/skills/sendly-now-org-overview.md
slug: sendly-now
tags:
- Email
- Transactional Email
- Marketing Campaigns
- Workflow Automation
- AI Integration
- Developer Platform
website: https://sendly.now/
---
