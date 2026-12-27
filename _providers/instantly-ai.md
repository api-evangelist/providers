---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 97
  human_in_the_loop: 2
  name: Instantly Agentic Access
  operation_count: 181
  slug: instantly-ai-agentic-access
  summary_line: 181 operations · 97 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: An email account that can be used to send campaigns
  name: Instantly Account API
  phrasing_intents:
  - id: createAccount
    intent: Create an email sending account
    question: How do I add a new email sending account with its own SMTP and IMAP settings?
  - id: listAccount
    intent: List email sending accounts
    question: Which email sending accounts exist in my workspace?
  - id: getAccount
    intent: Get an email sending account
    question: What are the settings of one email sending account?
  - id: patchAccount
    intent: Update an email sending account
    question: Can I change the daily sending limit of an existing account?
  - id: deleteAccount
    intent: Delete an email sending account
    question: How do I permanently remove an email sending account?
  - id: enableWarmupForAccounts
    intent: Enable warmup for accounts
    question: How do I turn on warmup for several email sending accounts at once?
  - id: disableWarmupForAccounts
    intent: Disable warmup for accounts
    question: How do I turn off warmup for a batch of accounts?
  - id: getWarmupAnalytics
    intent: Get warmup analytics for accounts
    question: How far along are the warmup campaigns for my accounts?
  phrasing_ops: 16
  slug: instantly-ai-account-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: Account Campaign Mapping
  name: Instantly Account Campaign Mapping API
  phrasing_intents:
  - id: getAccountCampaignMapping
    intent: Get the campaigns linked to an email
    question: Which Instantly campaigns are linked to a given email address?
  phrasing_ops: 1
  slug: instantly-ai-accountcampaignmapping-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: Endpoints related to analytics
  name: Instantly Analytics API
  phrasing_intents:
  - id: getWarmupAnalytics
    intent: Get warmup analytics for emails
    question: How do I see warmup analytics for a list of emails?
  - id: getDailyAccountAnalytics
    intent: Get daily sending analytics per email account
    question: How many emails did each of my email accounts send per day?
  - id: testAccountVitals
    intent: Test the vitals of email accounts
    question: How do I check the vitals of my email accounts?
  - id: getCampaignAnalytics
    intent: Get campaign analytics
    question: How do I get open, click and lead analytics for a campaign?
  - id: getCampaignAnalyticsOverview
    intent: Get campaign analytics overview
    question: What are the overall results of my campaigns, like interested and booked meetings?
  - id: getDailyCampaignAnalytics
    intent: Get daily campaign analytics
    question: How do I see how my campaigns performed each day?
  - id: getCampaignStepsAnalytics
    intent: Get campaign step analytics
    question: How do I see engagement at each step of a campaign?
  - id: getSubsequenceStepsAnalytics
    intent: Get analytics for a subsequence's steps
    question: How do I see engagement metrics for one subsequence's steps?
  phrasing_ops: 8
  slug: instantly-ai-analytics-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: A blocked email or domain
  name: Instantly Block List Entry API
  phrasing_intents:
  - id: createBlockListEntry
    intent: Block an email address or domain
    question: How do I block a single email address from my service?
  - id: listBlockListEntry
    intent: List blocked email domains
    question: Which email addresses and domains are on my block list?
  - id: deleteallBlockListEntry
    intent: Clear the entire block list
    question: Can I clear every blocked email and domain at once?
  - id: getBlockListEntry
    intent: Get one block list entry
    question: What are the details of a single blocked entry?
  - id: patchBlockListEntry
    intent: Update a block list entry
    question: Can I change the value of an existing block list entry?
  - id: deleteBlockListEntry
    intent: Remove one block list entry
    question: How do I unblock a single email address?
  - id: createblukBlockListEntry
    intent: Bulk add block list entries
    question: Can I block many email addresses or domains in one request?
  - id: deletebulkBlockListEntry
    intent: Bulk remove block list entries
    question: Can I remove several block list entries by ID at once?
  phrasing_ops: 9
  slug: instantly-ai-blocklistentry-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: A campaign that can be sent to a list of recipients
  name: Instantly Campaign API
  phrasing_intents:
  - id: createCampaign
    intent: Create an email campaign
    question: How do I create a new email campaign for my leads?
  - id: listCampaign
    intent: List email campaigns
    question: Which email campaigns are running in my workspace?
  - id: activateCampaign
    intent: Activate or resume a campaign
    question: How do I start a paused email campaign?
  - id: pauseCampaign
    intent: Pause a campaign
    question: How do I stop an email campaign without deleting it?
  - id: getCampaign
    intent: Get an email campaign
    question: What are the settings of a specific email campaign?
  - id: patchCampaign
    intent: Update an email campaign
    question: How do I change the daily email limit on an existing campaign?
  - id: deleteCampaign
    intent: Delete an email campaign
    question: How do I permanently delete an email campaign?
  - id: searchByContact
    intent: Find campaigns a lead is in
    question: Which campaigns is a particular lead receiving emails from?
  phrasing_ops: 19
  slug: instantly-ai-campaign-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: A subsequence entity representing a follow-up sequence
  name: Instantly Campaign Subsequence API
  phrasing_intents:
  - id: createCampaignSubsequence
    intent: Create a subsequence under a campaign
    question: How do I set up a new subsequence that fires on certain conditions?
  - id: listCampaignSubsequence
    intent: List a campaign's subsequences
    question: Which subsequences are set up under a particular campaign?
  - id: duplicateSubsequence
    intent: Duplicate a subsequence
    question: Can I copy an existing subsequence to another campaign?
  - id: pauseSubsequence
    intent: Pause a subsequence
    question: How do I stop a subsequence from sending emails?
  - id: resumeSubsequence
    intent: Resume a paused subsequence
    question: Can I turn a paused subsequence back on?
  - id: getSubsequenceAnalytics
    intent: Summarize a campaign's subsequence engagement
    question: How many emails have been sent and opened across all of a campaign's subsequences?
  - id: getCampaignSubsequence
    intent: Get a subsequence
    question: What conditions and sequences does a specific subsequence use?
  - id: patchCampaignSubsequence
    intent: Update a subsequence
    question: Can I change the conditions of an existing subsequence?
  phrasing_ops: 11
  slug: instantly-ai-campaignsubsequence-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: CRM related actions
  name: Instantly CRM Actions API
  phrasing_intents:
  - id: listPhoneNumbers
    intent: List phone numbers
    question: Which phone numbers are linked to my organization?
  - id: deletePhoneNumber
    intent: Delete a phone number
    question: How do I remove a phone number from my organization?
  phrasing_ops: 2
  slug: instantly-ai-crmactions-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: A custom tag for organizing and categorizing accounts and campaigns. You can use them as filters in apis that list accounts and campaigns.
  name: Instantly Custom Tag API
  phrasing_intents:
  - id: createCustomTag
    intent: Create a custom tag
    question: How do I create a custom tag for accounts?
  - id: listCustomTag
    intent: List custom tags
    question: What custom tags are set on my accounts or campaigns?
  - id: getCustomTag
    intent: Get a custom tag
    question: What label and description does a particular custom tag have?
  - id: patchCustomTag
    intent: Update a custom tag
    question: Can I rename an existing custom tag?
  - id: deleteCustomTag
    intent: Delete a custom tag
    question: How do I delete a custom tag?
  - id: toggleTagResource
    intent: Assign or unassign tags to accounts or campaigns
    question: How do I tag several accounts with the same custom tag?
  phrasing_ops: 6
  slug: instantly-ai-customtag-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: This entity represents a tag being assigned to a specific campaign or email account. When an email account is assigned a tag, a new custom tag mapping entry is created, which connects the tag (`tag_id
  name: Instantly Custom Tag Mapping API
  phrasing_intents:
  - id: listCustomTagMapping
    intent: List custom tag mappings
    question: Which custom tag mappings exist for my accounts and campaigns?
  phrasing_ops: 1
  slug: instantly-ai-customtagmapping-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: A Done-For-You email account order
  name: Instantly DFY Email Account Order API
  phrasing_intents:
  - id: createDFYEmailAccountOrder
    intent: Place a DFY email account order
    question: How do I buy new DFY email accounts on my own custom domain?
  - id: listDFYEmailAccountOrder
    intent: List DFY email account orders
    question: Which DFY email account orders have I placed?
  - id: generateSimilarDomains
    intent: Suggest similar available domains
    question: What similar domains are available for a domain I already own?
  - id: checkDomainsAvailability
    intent: Check if domains are available
    question: Is a custom domain still available to buy for email accounts?
  - id: preWarmedUpDomainsList
    intent: List pre-warmed up domains
    question: Which pre-warmed up domains are available to buy right now?
  - id: listDFYEmailAccountOrdersAccounts
    intent: List my DFY ordered email accounts
    question: What email accounts have I ordered through DFY?
  - id: cancelDFYEmailAccounts
    intent: Cancel DFY email accounts
    question: How do I permanently delete the emails and conversations from DFY accounts?
  phrasing_ops: 7
  slug: instantly-ai-dfyemailaccountorder-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: A campaign email, a reply, a manually sent email, or any other email that's visible in the Unibox
  name: Instantly Email API
  phrasing_intents:
  - id: sendTestEmail
    intent: Send a test email without saving it
    question: How do I send a test email to check how it renders?
  - id: replyToEmail
    intent: Reply to an email
    question: How do I reply to a customer email with Instantly?
  - id: forwardEmail
    intent: Forward an email to others
    question: How do I forward a lead's email to a colleague?
  - id: listEmail
    intent: List emails
    question: Which emails have I sent to a particular lead?
  - id: getEmail
    intent: Get an email
    question: What are the details of a specific email?
  - id: patchEmail
    intent: Mark an email read or set a reminder
    question: How do I mark an email as read?
  - id: deleteEmail
    intent: Delete an email
    question: How do I delete an email I sent by mistake?
  - id: countUnreadEmails
    intent: Count unread emails
    question: How many unread emails do I have?
  phrasing_ops: 9
  slug: instantly-ai-email-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: Analytics data for individual emails in inbox placement tests
  name: Instantly Inbox Placement Analytics API
  phrasing_intents:
  - id: listInboxPlacementAnalytics
    intent: List inbox placement test results
    question: How did my inbox placement tests perform across ESPs and geos?
  - id: getInboxPlacementAnalytics
    intent: Get one inbox placement test result
    question: What inbox, spam and category results did a single inbox placement test return?
  - id: getInboxPlacementAnalyticsStatsByTestId
    intent: Get inbox placement stats across several tests
    question: What are the combined inbox, spam and category totals across several inbox placement tests?
  - id: getInboxPlacementAnalyticsDeliverabilityInsights
    intent: Get deliverability insights for a test
    question: What deliverability insights does a specific inbox placement test offer?
  - id: getInboxPlacementAnalyticsStatsByDate
    intent: Get inbox placement stats over time
    question: How has inbox placement for a scheduled test changed day by day?
  phrasing_ops: 5
  slug: instantly-ai-inboxplacementanalytics-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: Report data for an inbox placement test
  name: Instantly Inbox Placement Blacklist And Spam Assassin Report API
  phrasing_intents:
  - id: listInboxPlacementBlacklistAndSpamAssassinReport
    intent: List inbox placement and spam reports
    question: Which of my inbox placement reports show a domain on the blacklist?
  - id: getInboxPlacementBlacklistAndSpamAssassinReport
    intent: Get one inbox placement report
    question: What did the blacklist and spamassassin reports say for one test?
  phrasing_ops: 2
  slug: instantly-ai-inboxplacementblacklistandspamassassinreport-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: An inbox placement test
  name: Instantly Inbox Placement Test API
  phrasing_intents:
  - id: createInboxPlacementTest
    intent: Run an inbox placement test
    question: How do I test how my emails land in inboxes?
  - id: listInboxPlacementTest
    intent: List inbox placement tests
    question: Which inbox placement tests have I run?
  - id: getInboxPlacementTest
    intent: Get an inbox placement test
    question: What are the details of one inbox placement test?
  - id: deleteInboxPlacementTest
    intent: Delete an inbox placement test
    question: How do I delete an inbox placement test?
  - id: patchInboxPlacementTest
    intent: Update an inbox placement test
    question: Can I change the schedule of an existing inbox placement test?
  - id: getInboxPlacementTestESPOptions
    intent: List email service providers for placement tests
    question: Which email service providers can I send inbox placement tests to?
  phrasing_ops: 6
  slug: instantly-ai-inboxplacementtest-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: A lead entity representing an individual lead
  name: Instantly Lead API
  phrasing_intents:
  - id: createLead
    intent: Create a lead
    question: How do I add a new lead to a campaign?
  - id: bulkDeleteLeads
    intent: Delete leads in bulk
    question: How do I remove several leads from a campaign at once?
  - id: listLeads
    intent: List leads
    question: Which leads are in a particular campaign?
  - id: getLead
    intent: Get a lead
    question: What are the details of one lead?
  - id: patchLead
    intent: Update a lead
    question: How do I change a lead's phone number?
  - id: deleteLead
    intent: Delete a lead
    question: How do I delete a single lead?
  - id: mergeLeads
    intent: Merge two leads
    question: How do I merge two duplicate leads?
  - id: updateLeadInterestStatus
    intent: Update a lead's interest status
    question: How do I move a lead to a different interest status?
  phrasing_ops: 13
  slug: instantly-ai-lead-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: A custom label for categorizing and managing leads
  name: Instantly Lead Label API
  phrasing_intents:
  - id: createLeadLabel
    intent: Create a custom lead label
    question: How do I create a custom label for leads?
  - id: listLeadLabel
    intent: List custom lead labels
    question: What custom lead labels have I created?
  - id: getLeadLabel
    intent: Get a custom lead label
    question: What interest status does a particular custom label have?
  - id: patchLeadLabel
    intent: Update a custom lead label
    question: Can I rename an existing custom lead label?
  - id: deleteLeadLabel
    intent: Delete a custom lead label
    question: How do I remove a custom lead label?
  - id: testAiReplyLabelLeadLabels
    intent: Test AI reply labeling
    question: Which custom label would AI assign to a given reply?
  phrasing_ops: 6
  slug: instantly-ai-leadlabel-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: A list used to store leads
  name: Instantly Lead List API
  phrasing_intents:
  - id: createLeadList
    intent: Create a lead list
    question: How do I create a new lead list?
  - id: listLeadList
    intent: List lead lists
    question: Which lead lists have I created?
  - id: getLeadList
    intent: Get a lead list
    question: What are the details of one lead list?
  - id: patchLeadList
    intent: Update a lead list
    question: How do I rename a lead list?
  - id: deleteLeadList
    intent: Delete a lead list
    question: How do I delete a lead list?
  - id: getVerificationStats
    intent: Get verification stats for a lead list
    question: What do the verification statistics say about a lead list?
  phrasing_ops: 6
  slug: instantly-ai-leadlist-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: An enrichment can take different forms, such as email enrichment or LinkedIn enrichment. Leads may be imported from SuperSearch using the dedicated endpoint, or enriched directly within a list or camp
  name: Instantly Super Search Enrichment API
  phrasing_intents:
  - id: signalKeywordsFacet
    intent: Suggest keywords for a signal category
    question: What keywords match a given signal category in the last 90 days?
  - id: createAIEnrichment
    intent: Enrich a list or campaign with AI
    question: How do I use an AI model to enrich a list of leads?
  - id: getAiEnrichmentForResource
    intent: Check an AI enrichment job in progress
    question: Is my AI enrichment still running?
  - id: getEnrichmentForResource
    intent: Get a resource's enrichment settings
    question: What enrichments are set up on a list or campaign?
  - id: createSuperSearchEnrichment
    intent: Add enrichments to a list or campaign
    question: How do I add enrichments to a list automatically?
  - id: updateEnrichmentSettingsForResource
    intent: Update auto-update settings for enrichments
    question: How do I make enrichments auto-update when new leads come in?
  - id: enrichLeadsFromSupersearch
    intent: Import and enrich leads from SuperSearch
    question: How do I import leads from a SuperSearch query and enrich them?
  - id: runEnrichment
    intent: Run enrichments on a list of leads
    question: How do I run enrichments on a specific set of lead IDs?
  phrasing_ops: 11
  slug: instantly-ai-supersearchenrichment-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: A webhook subscription for receiving event notifications
  name: Instantly Webhook API
  phrasing_intents:
  - id: listWebhook
    intent: List webhooks
    question: Which webhooks are set up in my workspace?
  - id: createWebhook
    intent: Create a webhook
    question: How do I send Instantly events to my own URL?
  - id: getWebhook
    intent: Get a webhook
    question: What URL and event type does a particular webhook use?
  - id: patchWebhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  - id: listWebhookEventTypes
    intent: List webhook event types
    question: Which event types can I subscribe a webhook to?
  - id: testWebhook
    intent: Test a webhook
    question: How do I check that my webhook URL is receiving events?
  - id: resumeWebhook
    intent: Resume a failed webhook
    question: What do I do when a webhook is disabled for failed deliveries?
  phrasing_ops: 8
  slug: instantly-ai-webhook-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: A workspace entity representing a workspace
  name: Instantly Workspace API
  phrasing_intents:
  - id: getWorkspace
    intent: Get my current workspace
    question: Which workspace does my API key belong to?
  - id: patchWorkspace
    intent: Rename or update my workspace
    question: How do I change the name of my workspace?
  - id: scheduleCurrentWorkspaceRemoval
    intent: Schedule my workspace for removal
    question: How do I delete my workspace?
  - id: cancelCurrentWorkspaceRemoval
    intent: Cancel scheduled workspace removal
    question: How do I undo the scheduled removal of my workspace?
  - id: addWorkspaceAgencyDomain
    intent: Set a whitelabel agency domain
    question: How do I add a custom domain to my workspace?
  - id: getWorkspaceDomainInfo
    intent: Get my workspace's whitelabel domain
    question: What agency domain is set on my workspace?
  - id: deleteWorkspaceDomain
    intent: Remove the whitelabel agency domain
    question: How do I remove the custom domain from my workspace?
  - id: changeWorkspaceOwner
    intent: Transfer workspace ownership
    question: How do I hand over my workspace to someone else?
  phrasing_ops: 8
  slug: instantly-ai-workspace-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: Workspace Billing
  name: Instantly Workspace Billing API
  phrasing_intents:
  - id: getWorkspacePlanDetails
    intent: Get the workspace's plan details
    question: Which plan is my workspace on?
  - id: getWorkspaceSubscriptionDetails
    intent: Get the workspace's subscription details
    question: When does my workspace subscription renew?
  phrasing_ops: 2
  slug: instantly-ai-workspacebilling-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: A member of a workspace group. You can use the endpoints within this entity to manage the members of a workspace group.
  name: Instantly Workspace Group Member API
  phrasing_intents:
  - id: createWorkspaceGroupMember
    intent: Invite a sub workspace to a workspace group
    question: How do I add a sub workspace to my workspace group?
  - id: listWorkspaceGroupMember
    intent: List workspace group members
    question: Which sub workspaces are in my workspace group?
  - id: getWorkspaceGroupMember
    intent: Get a workspace group member
    question: What is the status of a specific workspace group member?
  - id: deleteWorkspaceGroupMember
    intent: Remove a workspace group member
    question: How do I remove a sub workspace from my workspace group?
  - id: getAdminWorkspaceGroupMember
    intent: Get my workspace's admin workspace
    question: Which workspace is my admin workspace?
  phrasing_ops: 5
  slug: instantly-ai-workspacegroupmember-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: A member of a workspace with associated user details
  name: Instantly Workspace Member API
  phrasing_intents:
  - id: createWorkspaceMember
    intent: Invite a member to the workspace
    question: How do I add a teammate to my Instantly workspace?
  - id: listWorkspaceMember
    intent: List workspace members
    question: Who are the members of my Instantly workspace?
  - id: getWorkspaceMember
    intent: Get a workspace member
    question: What role does a specific workspace member have?
  - id: patchWorkspaceMember
    intent: Change a workspace member's role or nickname
    question: Can I change an existing workspace member's role?
  - id: deleteWorkspaceMember
    intent: Remove a workspace member
    question: How do I remove someone from my workspace?
  phrasing_ops: 5
  slug: instantly-ai-workspacemember-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: OAuth authentication endpoints for connecting Google and Microsoft email accounts
  name: Instantly O Auth API
  phrasing_intents:
  - id: initGoogleOAuth
    intent: Start a Google OAuth session
    question: How do I connect a user's Google account to Instantly?
  - id: initMicrosoftOAuth
    intent: Start a Microsoft OAuth session
    question: How do I connect a user's Microsoft account to Instantly?
  - id: getOAuthSessionStatus
    intent: Check an OAuth session result
    question: Did the user finish connecting their Google or Microsoft account?
  phrasing_ops: 3
  slug: instantly-ai-oauth-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: API Key
  name: Instantly API Key API
  phrasing_intents:
  - id: createAPIKey
    intent: Create an API key
    question: How do I generate a new API key with specific scopes?
  - id: listAPIKey
    intent: List API keys
    question: Which API keys have I created?
  - id: deleteAPIKey
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 3
  slug: instantly-ai-api-key-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: Audit log records for tracking system activities
  name: Instantly Audit Log API
  phrasing_intents:
  - id: listAuditLog
    intent: List audit log entries
    question: Who changed what in my Instantly account recently?
  phrasing_ops: 1
  slug: instantly-ai-audit-log-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: A background job that can be used to perform long-running tasks
  name: Instantly Background Job API
  phrasing_intents:
  - id: listBackgroundJob
    intent: List background jobs
    question: Which background jobs are still in progress or failed?
  - id: getBackgroundJob
    intent: Get a background job
    question: How do I check the status of one background job?
  phrasing_ops: 2
  slug: instantly-ai-background-job-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: A single email verification
  name: Instantly Email Verification API
  phrasing_intents:
  - id: createEmailVerification
    intent: Verify an email address
    question: How do I check whether an email address is valid?
  - id: checkVerificationStatus
    intent: Check an email verification job
    question: Has the verification of an email address finished?
  phrasing_ops: 2
  slug: instantly-ai-email-verification-api
- baseURL: https://api.instantly.ai/api/v2
  baseurl_source: declared
  description: A webhook event that was sent or attempted to be sent
  name: Instantly Webhook Event API
  phrasing_intents:
  - id: listWebhookEvent
    intent: List webhook events
    question: Which webhook events did my Instantly account receive?
  - id: getWebhookEvent
    intent: Get a webhook event
    question: What happened in one webhook event?
  - id: getWebhookEventsSummary
    intent: Summarize webhook events
    question: What are my webhook success and failure rates?
  - id: getWebhookEventsSummaryByDate
    intent: Chart webhook events by day
    question: How many webhook events went through each day?
  phrasing_ops: 4
  slug: instantly-ai-webhook-event-api
artifact_total: 44
asyncapis:
- description: ''
  name: Instantly Ai Webhooks
  slug: instantly-ai-webhooks
collections:
- collection_type: open
  name: Instantly.ai API v2 Campaigns API
  slug: open-instantly-ai-campaigns-api
- collection_type: open
  name: Instantly.ai API v2
  slug: open-instantly-ai
common:
- group: other
  href: https://artifacts.apis.io/instantly-ai/capabilities/instantly-ai-capability-edges.yml
  title: Instantly Business Capability Map
  type: CapabilityMap
  url: capabilities/instantly-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/instantly-ai/agentic-access/instantly-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/instantly-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/instantly-ai/security/instantly-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instantly-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/instantly-ai/authentication/instantly-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instantly-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://instantly.ai
- group: other
  title: ''
  type: App
  url: https://app.instantly.ai
- group: docs
  title: ''
  type: Documentation
  url: https://developer.instantly.ai
- group: docs
  title: ''
  type: APIReference
  url: https://developer.instantly.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.instantly.ai/getting-started/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developer.instantly.ai/getting-started/authorization
- group: docs
  title: ''
  type: OpenAPI
  url: https://api.instantly.ai/openapi/api_v2.json
- group: commercial
  title: ''
  type: Pricing
  url: https://instantly.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://instantly.ai/blog
- group: operate
  title: ''
  type: Help
  url: https://help.instantly.ai
- group: start
  title: ''
  type: Signup
  url: https://app.instantly.ai/auth/signup
- group: start
  title: ''
  type: Login
  url: https://app.instantly.ai/auth/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instantly.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instantly.ai/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/instantlyai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Instantlydotai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@instantly-ai
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.instantly.ai/llms.txt
- group: agent
  href: https://artifacts.apis.io/instantly-ai/llms/instantly-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instantly-ai-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.instantly.ai
- group: start
  title: ''
  type: Quickstart
  url: https://developer.instantly.ai/quickstart
- group: operate
  title: ''
  type: Support
  url: https://help.instantly.ai
- group: operate
  title: ''
  type: Community
  url: https://developer.instantly.ai/getting-started/slack-channel
- group: start
  title: ''
  type: SignUp
  url: https://app.instantly.ai/auth/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Instantly-ai
- group: build
  href: https://artifacts.apis.io/instantly-ai/packages/instantly-ai-packages.yml
  title: ''
  type: Packages
  url: packages/instantly-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/instantly-ai/packages/instantly-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/instantly-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/instantly-ai/cli/instantly-ai-cli.yml
  title: ''
  type: CLI
  url: cli/instantly-ai-cli.yml
- group: agent
  href: https://artifacts.apis.io/instantly-ai/well-known/instantly-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instantly-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/instantly-ai/mcp/instantly-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/instantly-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/instantly-ai/mcp/instantly-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/instantly-ai-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/instantly-ai/a2a/instantly-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/instantly-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/instantly-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/instantly-ai/scopes/instantly-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/instantly-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/instantly-ai/conventions/instantly-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/instantly-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/instantly-ai/errors/instantly-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/instantly-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/instantly-ai/conformance/instantly-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/instantly-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/instantly-ai/lifecycle/instantly-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/instantly-ai-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.instantly.ai/guides/api-v1-migration
- group: design
  href: https://artifacts.apis.io/instantly-ai/asyncapi/instantly-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/instantly-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/instantly-ai/data-model/instantly-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/instantly-ai-data-model.yml
- group: other
  href: https://artifacts.apis.io/instantly-ai/overlays/instantly-ai-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/instantly-ai-api-v2-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/instantly-ai/plans/instantly-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/instantly-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/instantly-ai/rate-limits/instantly-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/instantly-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/instantly-ai/finops/instantly-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/instantly-ai-finops.yml
- group: operate
  href: https://artifacts.apis.io/instantly-ai/deprecation/instantly-ai-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/instantly-ai-deprecation-policy.yml
- group: commercial
  href: https://artifacts.apis.io/instantly-ai/terms/instantly-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/instantly-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/instantly-ai/privacy/instantly-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/instantly-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/instantly-ai/eligibility/instantly-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/instantly-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/instantly-ai/ai-preferences/instantly-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/instantly-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/instantly-ai/data-license/instantly-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/instantly-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/instantly-ai/instantly-skills
created: '2026-05-23'
description: Instantly is a cold email outbound platform that combines mailbox sending infrastructure, email warmup, a B2B lead database, deliverability tools, and a unified inbox for replies. The Instantly v2 REST API at api.instantly.ai/api/v2 publishes a 173-operation OpenAPI 3.1 covering campaigns and subsequences, leads and lead lists, sending accounts and warmup, email verification, inbox placement tests, SuperSearch enrichment, blocklists, custom tags, audit logs, background jobs, webhooks, analytics, API keys, workspaces and workspace groups. Authentication is a scoped Bearer API key backed by a full OAuth 2.0 authorization server with 178 published scopes, PKCE and dynamic client registration. Instantly also runs a hosted remote MCP server, publishes an A2A agent card, an llms.txt and first-party Agent Skills.
finops:
- has_sources: true
  method: derived
  name: Instantly Finops
  primary_unit: subscription
  service_category: ''
  slug: instantly-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/instantly-ai.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.instantly.ai requiring OAuth.
  name: Instantly MCP Server
  slug: instantly-ai-mcp-yml
modified: '2026-08-13'
name: Instantly
nav: Providers
network: true
overview: 'Instantly publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Account API, Account Campaign Mapping API, Analytics API, and 26 more. Tagged areas include Cold Email, Outbound, Sales, Deliverability, and Lead Database.


  The Instantly catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Instantly''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, signup flow, and 49 more developer resources.'
plans:
- name: Instantly Plans Pricing
  plan_count: 20
  slug: instantly-ai-plans-pricing
- name: Instantly Price Estimates
  plan_count: 0
  slug: instantly-ai-price-estimates
random_paper: 5
rate_limits:
- limit_count: 7
  name: Instantly Rate Limits
  slug: instantly-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Instantly API Rules
  rule_count: 65
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 16
  slug: instantly-ai-rules
scopes:
- name: Instantly Scopes
  scope_count: 178
  slug: instantly-ai-scopes
  summary_line: 178 scopes · authorizationCode
score:
  band: exemplar
  composite: 68.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 66.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.55
  coverage:
    artifact_dirs: 43
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 68.5
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 52.4
  previous_composite: 68.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 29
    mcp: first-party
    skills: first-party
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
    score: 11.1
screenshot: https://apis.io/screenshots/instantly-ai/instantly-ai-2026-06-20T183518.png
security:
- kind: authentication
  name: Instantly Authentication
  slug: instantly-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Instantly Domain Security
  slug: instantly-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Instantly
  slug: instantly-ai-instantly-api-v2-skill
  url: https://artifacts.apis.io/instantly-ai/skills/instantly-ai-instantly-api-v2-skill.md
- name: instantly-gtm
  slug: instantly-ai-instantly-gtm-SKILL
  url: https://artifacts.apis.io/instantly-ai/skills/instantly-ai-instantly-gtm-SKILL.md
slug: instantly-ai
tags:
- Cold Email
- Outbound
- Sales
- Deliverability
- Lead Database
- Email Verification
- Webhook
- A2A
website: https://instantly.ai
---
