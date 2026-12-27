---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 75.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 212
  human_in_the_loop: 2
  name: Bird Agentic Access
  operation_count: 531
  slug: bird-agentic-access
  summary_line: 531 operations · 212 acting · 2 human-in-the-loop
api_count: 22
apis:
- description: Sync customer data from multiple sources in real time to build a 360-degree customer view. Manage contacts, lists, segmentation, and profile enrichment programmatically.
  name: Bird Customer Data API
  slug: bird-customer-data-api
- description: Search, purchase, and manage phone numbers inventory programmatically. Supports number search by country and capability, number porting, and inventory management at scale.
  name: Bird Phone Numbers API
  slug: bird-phone-numbers-api
- description: Verify the identity of your customers programmatically to enable additional services such as two-factor authentication and fraud prevention across SMS and voice channels.
  name: Bird Identity Verification API
  slug: bird-identity-verification-api
- description: Create and manage dynamic customer interactions across multiple channels. Build customer journeys, flows, and automated sequences that adapt to customer actions.
  name: Bird Touchpoints API
  slug: bird-touchpoints-api
- description: Programmatically manage your Bird organization, workspaces, users, roles, and access keys. Configure SSO and manage multi-workspace enterprise deployments.
  name: Bird Accounts API
  slug: bird-accounts-api
- baseURL: https://faq.messagebird.com
  baseurl_source: contract
  description: FAQ dataset management and answer prediction operations.
  name: Bird FAQ API
  phrasing_intents:
  - id: FAQ_ListDatasets
    intent: List FAQ datasets
    question: Which FAQ datasets have I created?
  - id: FAQ_GetDataset
    intent: Get an FAQ dataset
    question: What questions and answers are in a particular FAQ dataset?
  - id: FAQ_PredictAnswer
    intent: Answer a question with an FAQ dataset
    question: How do I get an FAQ dataset to answer a customer's question?
  - id: FAQ_ListSupportedLanguages
    intent: List FAQ API languages
    question: Which languages does the FAQ API support?
  phrasing_ops: 4
  slug: bird-faq-api
- baseURL: https://intent.messagebird.com
  baseurl_source: contract
  description: Intent recognition and dataset management operations.
  name: Bird Intent API
  phrasing_intents:
  - id: Intent_ListDatasets
    intent: List intent datasets
    question: Which datasets have I created for intent classification?
  - id: Intent_GetDataset
    intent: Get an intent dataset
    question: What intents and phrases are in a particular dataset?
  - id: Intent_PredictIntent
    intent: Predict an intent from a phrase
    question: How do I get the predicted intent for a customer's message?
  - id: Intent_ListSupportedLanguages
    intent: List languages supported by intent prediction
    question: Which languages can I use for intent classification?
  phrasing_ops: 4
  slug: bird-intent-api
- baseURL: https://rest.messagebird.com/messages
  baseurl_source: contract
  description: MessageBird’s SMS API allows you to send and receive SMS messages to and from any country in the world through a REST API. Each message is identified by a unique random ID so that users can always che
  name: Bird SMS Messaging API
  phrasing_intents:
  - id: postMessages
    intent: Send an SMS message
    question: How do I send an SMS from my application?
  - id: getMessages
    intent: List sent and received SMS messages
    question: Which SMS messages have I sent or received?
  - id: getMessagesByMessageId
    intent: Get an SMS message
    question: What is the status of a specific SMS message?
  - id: deleteMessagesByMessageId
    intent: Delete an SMS message
    question: Can I delete an SMS message I sent by its ID?
  phrasing_ops: 4
  slug: bird-sms-messaging-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Manage workspace channels and channel media.
  name: Bird Channels API
  phrasing_intents:
  - id: createPresignedUpload
    intent: Upload media to a channel
    question: How do I upload an image or file to a channel?
  - id: listChannels
    intent: List channels in a workspace
    question: Which messaging channels are connected to my workspace?
  - id: getChannel
    intent: Get a channel in a workspace
    question: What are the details of one channel in my workspace?
  phrasing_ops: 3
  slug: bird-channels-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Manage workspace contacts and lists.
  name: Bird Contacts API
  phrasing_intents:
  - id: createContact
    intent: Add a contact to a workspace
    question: How do I add a new contact to a workspace by phone number?
  - id: listContacts
    intent: List contacts in a workspace
    question: How do I list the contacts in a Bird workspace?
  - id: getContact
    intent: Get a contact in a workspace
    question: How do I look up one contact in a workspace by ID?
  - id: updateContact
    intent: Update a contact in a workspace
    question: How do I change the phone number on a contact in a workspace?
  - id: deleteContact
    intent: Delete a contact from a workspace
    question: How do I remove a contact from a workspace?
  - id: getContacts
    intent: List all address book contacts
    question: How do I list every contact in my address book?
  - id: postContacts
    intent: Create an address book contact by phone number
    question: How do I add a contact to my address book using their phone number?
  - id: viewContact
    intent: View an address book contact
    question: How do I look up one contact in my address book by ID?
  phrasing_ops: 11
  slug: bird-contacts-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Manage threaded omnichannel conversations.
  name: Bird Conversations API
  phrasing_intents:
  - id: createConversation
    intent: Create a conversation in a workspace
    question: How do I open a new conversation in a workspace for a contact?
  - id: createConversationMessage
    intent: Send a message to a conversation
    question: How do I reply to a conversation with a message?
  - id: getConversationMessage
    intent: Get a message in a conversation
    question: What did a contact send in a conversation?
  - id: listConversations
    intent: List conversations in a workspace
    question: Which conversations are open in my workspace?
  - id: startConversation
    intent: Start a conversation with a contact
    question: How do I start a conversation with a customer by phone number?
  - id: viewConversation
    intent: View a conversation
    question: What are the details of a conversation?
  - id: updateConversation
    intent: Archive or reactivate a conversation
    question: How do I archive a conversation?
  phrasing_ops: 7
  slug: bird-conversations-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Predecessor MessageBird REST API (rest.messagebird.com).
  name: Bird Legacy MessageBird API
  phrasing_intents:
  - id: legacyCreateMessage
    intent: Send an SMS message
    question: How do I send an SMS to a customer with the legacy API?
  - id: legacyListMessages
    intent: List legacy SMS messages
    question: What SMS messages have been sent through the legacy MessageBird API?
  - id: legacyGetMessage
    intent: Get an SMS message
    question: What is the status of a specific SMS?
  - id: legacyLookup
    intent: Look up a phone number
    question: Can I find out which carrier a number belongs to?
  - id: legacyCreateVerify
    intent: Send a verification code
    question: How do I send a one-time code to a phone number?
  - id: legacyListVoiceMessages
    intent: List voice messages
    question: Which voice messages have been sent?
  phrasing_ops: 6
  slug: bird-legacy-messagebird-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Send and receive messages across channels.
  name: Bird Messaging API
  phrasing_intents:
  - id: sendChannelMessage
    intent: Send a message over a channel
    question: How do I text a customer on a WhatsApp or SMS channel?
  - id: listChannelMessages
    intent: List messages on a channel
    question: What messages have been sent or received on a channel?
  phrasing_ops: 2
  slug: bird-messaging-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Discover, purchase, and manage phone numbers.
  name: Bird Numbers API
  phrasing_intents:
  - id: listWorkspaceNumbers
    intent: List my allocated phone numbers
    question: Which phone numbers have I already bought or been given for my workspace?
  - id: listAvailableNumbers
    intent: List phone numbers available for purchase
    question: What phone numbers can I buy in a given country?
  - id: getAvailableNumber
    intent: Check if a number is available for purchase
    question: Is a specific phone number still available to buy?
  - id: createNumbersOrder
    intent: Order a phone number for my workspace
    question: How do I order a phone number for my workspace?
  - id: listNumbersOrders
    intent: List my number purchase orders
    question: What phone number orders have I placed?
  - id: getNumbersOrder
    intent: Get a number order
    question: Has my number order completed yet?
  - id: getWorkspaceNumber
    intent: Get an allocated phone number
    question: What are the details of a phone number my workspace owns?
  - id: updateWorkspaceNumber
    intent: Rename or re-reference an allocated number
    question: Can I rename a phone number in my workspace?
  phrasing_ops: 12
  slug: bird-numbers-api
- baseURL: https://numbers.messagebird.com/v1
  baseurl_source: contract
  description: Operations for searching available phone numbers for purchase.
  name: Bird Available Numbers API
  phrasing_intents:
  - id: listAvailableNumbers
    intent: Search available phone numbers for purchase
    question: Which local, toll-free or mobile numbers are still available to buy in a country?
  phrasing_ops: 1
  slug: bird-available-numbers-api
- baseURL: https://rest.messagebird.com
  baseurl_source: contract
  description: Operations for retrieving account balance information.
  name: Bird Balance API
  phrasing_intents:
  - id: getBalance
    intent: Get my account balance
    question: How much credit is left on my MessageBird account?
  phrasing_ops: 1
  slug: bird-balance-api
- baseURL: https://voice.messagebird.com
  baseurl_source: contract
  description: Operations for managing call flows that define interactive voice response sequences.
  name: Bird Call Flows API
  phrasing_intents:
  - id: listCallFlows
    intent: List call flows
    question: Which IVR call flows are configured on my account?
  - id: createCallFlow
    intent: Create a call flow
    question: How do I build an IVR that answers inbound calls?
  - id: viewCallFlow
    intent: View a call flow
    question: What steps make up a specific call flow?
  - id: updateCallFlow
    intent: Update a call flow
    question: How do I change the steps in an existing IVR flow?
  - id: deleteCallFlow
    intent: Delete a call flow
    question: How do I remove an IVR flow I no longer use?
  phrasing_ops: 5
  slug: bird-call-flows-api
- baseURL: https://voice.messagebird.com
  baseurl_source: contract
  description: Operations for creating, listing, and managing voice calls.
  name: Bird Calls API
  phrasing_intents:
  - id: listCalls
    intent: List calls made or received
    question: Which calls has my account made or received?
  - id: createCall
    intent: Place an outbound call
    question: How do I call a number from my account?
  - id: viewCall
    intent: Get a call's details
    question: What happened during a specific call?
  - id: deleteCall
    intent: Hang up a call
    question: How do I hang up an active call?
  phrasing_ops: 4
  slug: bird-calls-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Search our developer documentation.
  name: Bird Docs API
  phrasing_intents:
  - id: getDocsSearch
    intent: Search the documentation
    question: How do I find a section in the Bird documentation by keyword?
  - id: getDocsPage
    intent: Read a full documentation page
    question: How do I read the complete Markdown of a documentation page?
  phrasing_ops: 2
  slug: bird-docs-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Sending domain management and DNS verification.
  name: Bird Domains API
  phrasing_intents:
  - id: createDomain
    intent: Register a sending domain
    question: How do I register a new sending domain for email?
  - id: listDomains
    intent: List sending domains
    question: Which sending domains are set up in my workspace?
  - id: updateDomain
    intent: Update a sending domain
    question: Can I change the return path or tracking on a sending domain?
  - id: getDomain
    intent: Get a sending domain's verification status
    question: Is my sending domain verified yet?
  - id: deleteDomain
    intent: Delete a sending domain
    question: How do I remove a sending domain?
  - id: listDomainEvents
    intent: List a sending domain's activity history
    question: What changed on my sending domain recently?
  - id: verifyDomain
    intent: Verify a sending domain's DNS records
    question: How do I check that my sending domain's DNS records are published?
  - id: releaseTrackingDomain
    intent: Release a sending domain's tracking subdomain
    question: How do I free up a tracking subdomain so another organization can use it?
  phrasing_ops: 9
  slug: bird-domains-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Audiences are the recipient lists broadcasts are sent to. An audience holds a set of contacts that you manage through the API. The contacts in the audience at send time become the broadcast's recipien
  name: Bird Email Audiences API
  phrasing_intents:
  - id: createAudience
    intent: Create an email audience
    question: How do I create a new audience to send emails to?
  - id: listAudiences
    intent: List email audiences
    question: Which contact audiences exist in my workspace?
  - id: getAudience
    intent: Get an email audience
    question: What type is a particular audience?
  - id: updateAudience
    intent: Rename or redescribe an audience
    question: Can I rename an existing audience?
  - id: deleteAudience
    intent: Delete an audience
    question: Can I delete an audience and all its memberships?
  - id: getAudienceMembership
    intent: Count an audience's members
    question: How many contacts are in an audience right now?
  - id: getAudienceMembershipStatistics
    intent: Get an audience's membership history
    question: How has an audience's membership changed day by day?
  - id: listAudienceContacts
    intent: List contacts in an audience
    question: Who is in a static audience?
  phrasing_ops: 11
  slug: bird-email-audiences-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: 'Send one email to a stored audience. Create a broadcast as a draft, then send it immediately or schedule it for later; scheduled and in-progress broadcasts can be canceled. The audience''s contacts at '
  name: Bird Email Broadcasts API
  phrasing_intents:
  - id: createEmailBroadcast
    intent: Create an email broadcast
    question: How do I send a newsletter to a stored audience?
  - id: listEmailBroadcasts
    intent: List email broadcasts
    question: Which email broadcasts have I sent in a given month?
  - id: getEmailBroadcastsExport
    intent: Export all email broadcasts as CSV
    question: Can I download every email broadcast as a CSV file?
  - id: getEmailBroadcast
    intent: Get an email broadcast
    question: What audience and template does a particular email broadcast use?
  - id: updateEmailBroadcast
    intent: Edit an email broadcast
    question: Can I change the sender or reply-to address of an email broadcast?
  - id: deleteEmailBroadcast
    intent: Delete a draft email broadcast
    question: Can I delete an email broadcast I haven't sent yet?
  - id: getEmailBroadcastCounts
    intent: Estimate how many contacts a broadcast can reach
    question: How many contacts in my audience can actually receive this email broadcast?
  - id: getEmailBroadcastSendQuota
    intent: Check the email send allowance for a broadcast
    question: Will my email broadcast hit the daily or monthly send limit?
  phrasing_ops: 17
  slug: bird-email-broadcasts-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Watch competitor brands and see how their email compares with yours. Figures about a competitor are estimates from an email panel, which observes a sample of real inboxes; figures about your own sendi
  name: Bird Email Competitive API
  phrasing_intents:
  - id: getEmailCompetitiveWatchlist
    intent: Get the competitor watchlist
    question: How is my own sending volume and inbox placement compared with my competitors?
  - id: getEmailCompetitiveNotableCampaigns
    intent: List notable campaigns across competitors
    question: Which competitor campaigns stood out in a period, and why?
  - id: createEmailCompetitiveWatchlistBrand
    intent: Add a competitor brand to the watchlist
    question: How do I start tracking a competitor's email volume and placement?
  - id: getEmailCompetitiveBrand
    intent: Get one watched brand's figures
    question: How did a specific competitor perform in a period compared with my own sending?
  - id: deleteEmailCompetitiveWatchlistBrand
    intent: Remove a competitor brand from the watchlist
    question: How do I stop tracking a competitor brand?
  - id: getEmailCompetitiveBrandCampaigns
    intent: List a watched brand's campaigns
    question: What campaigns has a competitor brand sent over a period?
  - id: getEmailCompetitiveBrandCampaign
    intent: Get one campaign a watched brand sent
    question: What did a specific competitor campaign look like, subject and timing?
  - id: getEmailCompetitiveBrandSendTime
    intent: Get a watched brand's send time pattern
    question: When does a competitor brand send most of its mail each day?
  phrasing_ops: 10
  slug: bird-email-competitive-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Contacts are the people you send broadcasts to. Each contact is unique by email address within a workspace and carries optional name fields and custom properties for personalization. Custom properties
  name: Bird Email Contacts API
  phrasing_intents:
  - id: createContact
    intent: Create a contact
    question: How do I add a new contact to the workspace?
  - id: listContacts
    intent: List contacts in the workspace
    question: How do I find a contact by email or phone number?
  - id: createContactBatch
    intent: Create or update many contacts in bulk
    question: How do I import a batch of contacts and update existing ones?
  - id: getContact
    intent: Get a contact
    question: How do I look up a contact's ID by email?
  - id: updateContact
    intent: Update a contact
    question: How do I change a contact's email or phone number?
  - id: deleteContact
    intent: Delete a contact
    question: How do I permanently remove a contact?
  - id: createContactProperty
    intent: Create a custom contact property
    question: How do I add a custom property to contacts?
  - id: listContactProperties
    intent: List contact properties
    question: How do I see the custom fields set up for contacts in a workspace?
  phrasing_ops: 12
  slug: bird-email-contacts-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Addresses generated for receiving mail. Forward a mailbox to an inbound address to parse each message into a received email.
  name: Bird Email Inbound Addresses API
  phrasing_intents:
  - id: listInboundAddresses
    intent: List inbound email addresses
    question: Which inbound email addresses have I set up to receive mail?
  - id: createInboundAddress
    intent: Create an inbound email address
    question: How do I forward a real mailbox to an inbound address?
  - id: getInboundAddress
    intent: Get an inbound email address
    question: What address and label does a given inbound address have?
  - id: updateInboundAddress
    intent: Rename an inbound email address
    question: Can I change the label on an inbound address?
  - id: deleteInboundAddress
    intent: Delete an inbound email address
    question: What happens to mail sent to an inbound address after I delete it?
  phrasing_ops: 5
  slug: bird-email-inbound-addresses-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Emails received on your behalf, including each parsed message, its body, raw MIME content, and attachments.
  name: Bird Email Inbound Messages API
  phrasing_intents:
  - id: listInboundMessages
    intent: List received inbound emails
    question: Which inbound emails came into my workspace this week?
  - id: getInboundMessage
    intent: Get a received inbound email
    question: What addresses and subject did an inbound email have?
  - id: getInboundMessageBody
    intent: Get the parsed body of an inbound email
    question: What is the plain text and HTML body of an inbound email?
  - id: getInboundMessageRaw
    intent: Get the raw MIME of an inbound email
    question: Can I download the original MIME bytes of an inbound email?
  - id: listInboundMessageAttachments
    intent: List attachments on an inbound email
    question: Which attachments came with an inbound email?
  - id: getInboundMessageAttachment
    intent: Download an attachment from an inbound email
    question: How do I download one attachment from an inbound email?
  phrasing_ops: 6
  slug: bird-email-inbound-messages-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Routing rules that direct inbound mail on your domains into mailboxes, or drop it, in priority order.
  name: Bird Email Inbound Routes API
  phrasing_intents:
  - id: listInboundRoutes
    intent: List inbound email routes
    question: Which inbound email routes are set up on my domain?
  - id: createInboundRoute
    intent: Create an inbound email route
    question: How do I deliver mail to a mailbox when it arrives on my domain?
  - id: getInboundRoute
    intent: Get an inbound email route
    question: What match rule and action does a specific inbound route use?
  - id: updateInboundRoute
    intent: Update an inbound email route
    question: Can I change the priority of an existing inbound route?
  - id: deleteInboundRoute
    intent: Delete an inbound email route
    question: What happens to mail that matched the route I delete?
  phrasing_ops: 5
  slug: bird-email-inbound-routes-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: 'Inbox placement, seed tests, and sending reputation for the workspace''s own sending domains, measured from a panel of real mailboxes. Rates here are percentages carrying a `_percent` suffix (`87.4`). '
  name: Bird Email Inbox Insights API
  phrasing_intents:
  - id: getEmailInboxInsightsPlacement
    intent: Get inbox placement for a sending domain
    question: What percentage of my sending domain's mail lands in the inbox versus spam?
  - id: getEmailInboxInsightsAuthentication
    intent: Check email authentication standing for a sending domain
    question: Is my sending domain passing SPF, DKIM and DMARC?
  - id: getEmailInboxInsightsComplaints
    intent: Get the Gmail spam complaint rate for a sending domain
    question: How often is my sending domain's mail reported as spam by Gmail recipients?
  - id: getEmailInboxInsightsSpamTraps
    intent: Count spam-trap hits for a sending domain
    question: Has my sending domain hit any spam traps?
  - id: getEmailInboxInsightsBlocklists
    intent: Check whether a sending domain's IPs are blocklisted
    question: Are the sending IPs behind my domain on any blocklists?
  - id: getEmailInboxInsightsIndustryBenchmark
    intent: Get the industry inbox placement benchmark
    question: How do senders in my industry place their mail?
  - id: getEmailInboxInsightsSeedTests
    intent: List seed tests for a sending domain
    question: What seed tests has my sending domain run?
  - id: createEmailInboxInsightsSeedTest
    intent: Register a seed test for a sending domain
    question: How do I send seed mail to real inboxes across providers to test inbox placement?
  phrasing_ops: 12
  slug: bird-email-inbox-insights-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Durable mailbox identities for agents. A mailbox owns an address, applies receive policy through allow/block rules, and remembers conversations for its retention tier.
  name: Bird Email Mailboxes API
  phrasing_intents:
  - id: listMailboxes
    intent: List email mailboxes
    question: Which mailboxes does my workspace have?
  - id: createMailbox
    intent: Create an email mailbox
    question: How do I create a mailbox for my AI agent to send mail from?
  - id: getMailbox
    intent: Get an email mailbox
    question: What are the settings of a specific mailbox?
  - id: updateMailbox
    intent: Update an email mailbox
    question: Can I change the default reply-to address on a mailbox?
  - id: deleteMailbox
    intent: Delete an email mailbox
    question: How do I stop a mailbox from receiving mail?
  - id: restoreMailbox
    intent: Restore a deleted mailbox
    question: Can I bring back a mailbox I deleted by accident?
  - id: getMailboxStats
    intent: Get email statistics for a mailbox
    question: How many emails has a mailbox sent and received?
  - id: resumeMailbox
    intent: Resume a suspended mailbox
    question: My mailbox was suspended because I dropped below the plan level, how do I bring it back?
  phrasing_ops: 11
  slug: bird-email-mailboxes-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Send emails to recipients you address explicitly in `to`, `cc`, and `bcc`. Use this for transactional sends (receipts, password resets, alerts) and for marketing sends where you already have the recip
  name: Bird Email Messages API
  phrasing_intents:
  - id: createEmailMessage
    intent: Send an email to specific recipients
    question: How do I send a password reset email to a user?
  - id: listEmailMessages
    intent: List sent and scheduled email messages
    question: Which of my sent emails bounced or failed?
  - id: createEmailMessageBatch
    intent: Queue a batch of independent email messages
    question: Can I send up to 100 separate emails in one request?
  - id: getEmailMessage
    intent: Get an email message's delivery status
    question: Has a particular email been delivered yet?
  - id: cancelEmailMessage
    intent: Cancel a scheduled email
    question: Can I stop an email that is still scheduled to send?
  - id: listEmailMessageRecipients
    intent: List per-recipient delivery status
    question: Which specific addresses failed to receive an email?
  - id: listEmailMessageEvents
    intent: List the event timeline for a message
    question: What happened to an email over time, in order?
  - id: getEmailMessageContent
    intent: Get the stored HTML and text bodies of a message
    question: Where can I read the full text of an email I sent?
  phrasing_ops: 9
  slug: bird-email-messages-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Default IP pool, category, tags, and open and click tracking settings for messages submitted over SMTP with a given API key.
  name: Bird Email Smtp Configs API
  phrasing_intents:
  - id: listEmailSmtpConfigs
    intent: List SMTP configs for API keys
    question: Which API keys in my workspace have their own SMTP send options set?
  - id: getEmailSmtpConfig
    intent: Get an API key's SMTP config
    question: What IP pool and category does a particular API key's SMTP config use?
  - id: updateEmailSmtpConfig
    intent: Set SMTP send options for an API key
    question: How do I change the IP pool an API key sends from over SMTP?
  phrasing_ops: 3
  slug: bird-email-smtp-configs-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Email analytics, including daily and hourly delivery statistics, tag breakdowns, and a KPI summary.
  name: Bird Email Stats API
  phrasing_intents:
  - id: getEmailStatsDaily
    intent: Get daily email sending stats
    question: How many emails did I send each day last month?
  - id: getEmailStatsHourly
    intent: Get hourly email sending stats
    question: What was my hourly email send rate yesterday?
  - id: getEmailStatsByTag
    intent: Compare email stats by tag
    question: Which of my email campaigns performed best by tag?
  - id: getEmailStatsQuery
    intent: Query custom email delivery and engagement metrics
    question: How many emails did I deliver to each recipient domain?
  - id: getEmailStatsSummary
    intent: Get aggregate email stats for a period
    question: What are my overall email delivery and open rates for last month?
  - id: getEmailStatsBySendingIp
    intent: Compare email stats by sending IP
    question: Which sending IP has the worst bounce rate?
  - id: getEmailStatsBySendingDomain
    intent: Compare email stats by sending domain
    question: How do my transactional and marketing domains compare?
  - id: getEmailStatsByCategory
    intent: Compare email stats by category
    question: How do my transactional and marketing emails compare?
  phrasing_ops: 18
  slug: bird-email-stats-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Email suppression list management.
  name: Bird Email Suppressions API
  phrasing_intents:
  - id: listSuppressions
    intent: List email addresses on the suppression list
    question: Which email addresses are currently suppressed from being emailed?
  - id: createSuppression
    intent: Suppress an email address from receiving mail
    question: How do I stop all email going to a specific address?
  - id: getSuppression
    intent: Get one email suppression record
    question: What reason and scope does a specific suppression record have?
  - id: deleteSuppression
    intent: Delete an email suppression record
    question: How do I remove one suppression record but keep the address suppressed for other reasons?
  phrasing_ops: 4
  slug: bird-email-suppressions-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Reusable email templates and their versions, with stored subject, HTML, and plain-text content you manage and reference when sending.
  name: Bird Email Templates API
  phrasing_intents:
  - id: createEmailTemplate
    intent: Create an email template
    question: How do I create a new email template?
  - id: listEmailTemplates
    intent: List email templates
    question: Which email templates exist in my workspace?
  - id: getEmailTemplate
    intent: Get an email template
    question: What are the metadata and language states of an email template?
  - id: updateEmailTemplate
    intent: Update an email template's metadata
    question: How do I rename an email template or change its default language?
  - id: deleteEmailTemplate
    intent: Delete an email template
    question: How do I delete an email template?
  - id: duplicateEmailTemplate
    intent: Duplicate an email template
    question: How do I copy a built-in template into my workspace?
  - id: getEmailTemplateParameters
    intent: Get a template's parameters
    question: What parameters and variables does a template's published content use?
  - id: getEmailTemplatePreview
    intent: Preview an email template
    question: How do I preview an email template before saving it?
  phrasing_ops: 19
  slug: bird-email-templates-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Conversations in a mailbox. Threads group related inbound and outbound messages and carry read state, labels, and participants.
  name: Bird Email Threads API
  phrasing_intents:
  - id: listEmailThreads
    intent: List conversations across mailboxes
    question: How do I see all the email conversations in my workspace?
  - id: getEmailThread
    intent: Get a conversation
    question: How do I read the messages in one conversation?
  - id: updateEmailThread
    intent: Label or link a conversation
    question: How do I file a conversation as spam or archive it?
  - id: deleteEmailThread
    intent: Trash or permanently delete a conversation
    question: How do I move a conversation to the trash?
  - id: listEmailThreadMessages
    intent: List the messages in a conversation
    question: How do I read every message in a conversation, newest first?
  - id: getEmailThreadMessage
    intent: Get one message in a conversation
    question: How do I read a single message inside a conversation?
  - id: updateEmailThreadMessage
    intent: Label or link a message
    question: How do I mark a single message as spam?
  - id: deleteEmailThreadMessage
    intent: Trash or permanently delete a message
    question: How do I move a single message to the trash?
  phrasing_ops: 16
  slug: bird-email-threads-api
- baseURL: https://rest.messagebird.com
  baseurl_source: contract
  description: Operations for managing contact groups.
  name: Bird Groups API
  phrasing_intents:
  - id: listContactGroups
    intent: List the groups a contact belongs to
    question: Which contact groups is a particular contact in?
  - id: listGroups
    intent: List all contact groups
    question: What contact groups exist in my account?
  - id: createGroup
    intent: Create a contact group
    question: How do I create a new group for segmenting contacts?
  - id: viewGroup
    intent: View a contact group
    question: What are the details of a specific contact group?
  - id: updateGroup
    intent: Rename a contact group
    question: Can I rename an existing contact group?
  - id: deleteGroup
    intent: Delete a contact group
    question: How do I delete a contact group I no longer need?
  - id: listGroupContacts
    intent: List the contacts in a group
    question: Which contacts are in a particular group?
  - id: addContactsToGroup
    intent: Add contacts to a group
    question: How do I add several contacts to a group at once?
  phrasing_ops: 9
  slug: bird-groups-api
- baseURL: https://rest.messagebird.com
  baseurl_source: contract
  description: Operations for creating and viewing HLR network queries.
  name: Bird HLR API
  phrasing_intents:
  - id: createHlr
    intent: Check a phone number's HLR
    question: How do I check whether a phone number is active on the network?
  - id: viewHlr
    intent: Get an HLR result by ID
    question: What did the network return for an HLR I already submitted?
  - id: createHlrLookup
    intent: Start an HLR lookup for a number
    question: How do I start an HLR lookup for a phone number asynchronously?
  - id: viewHlrLookup
    intent: Look up a phone number's HLR record
    question: Is a given phone number still active?
  phrasing_ops: 4
  slug: bird-hlr-api
- baseURL: https://voice.messagebird.com
  baseurl_source: contract
  description: Operations for viewing and managing call legs. A leg represents a single voice connection within a call.
  name: Bird Legs API
  phrasing_intents:
  - id: listLegs
    intent: List legs of a call
    question: Which legs are connected in a call?
  phrasing_ops: 1
  slug: bird-legs-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Inspect a recipient before sending. Phone-number lookups return carrier, portability, number type, reachability, roaming, SIM-change, and fraud-risk data when requested. Email lookups return deliverab
  name: Bird Lookup API
  phrasing_intents:
  - id: createPhoneNumberLookup
    intent: Look up a phone number's networks and porting state
    question: Which network serves a phone number and is it ported?
  - id: getPhoneNumberLookup
    intent: Look up a phone number from the URL
    question: Can I look up a phone number by putting it in the URL?
  - id: createEmailLookup
    intent: Check an email address's deliverability
    question: Is an email address likely to bounce, and what confidence do I get?
  - id: createEmailLookupBatch
    intent: Check deliverability for many email addresses at once
    question: Can I check deliverability for up to 1,000 emails in one request?
  - id: getEmailLookup
    intent: Look up an email address via the URL
    question: Can I check whether an email address is deliverable by putting it in the URL path?
  phrasing_ops: 5
  slug: bird-lookup-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Stated messaging preferences (consent grants and opt-outs) recorded per handle across email, SMS, and WhatsApp, with causally ordered writes.
  name: Bird Preferences API
  phrasing_intents:
  - id: listContactPreferences
    intent: List a contact's communication preferences
    question: What does a contact currently consent to on each of their email and phone handles?
  - id: listPreferences
    intent: List the workspace's communication preferences
    question: Which channels and handles have preferences recorded in the workspace?
  - id: createPreference
    intent: Record a consent or opt-out for a handle
    question: How do I record that a person consented to SMS messages?
  - id: getPreference
    intent: Get one preference record
    question: What does a specific preference record say about a handle?
  - id: deletePreference
    intent: Delete a preference record
    question: How do I remove a preference record so the handle has no preference on record?
  phrasing_ops: 5
  slug: bird-preferences-api
- baseURL: https://numbers.messagebird.com/v1
  baseurl_source: contract
  description: Operations for managing purchased phone numbers.
  name: Bird Purchased Numbers API
  phrasing_intents:
  - id: listPurchasedNumbers
    intent: List my purchased phone numbers
    question: Which phone numbers have I already bought?
  - id: purchaseNumber
    intent: Buy a phone number
    question: How do I buy a new phone number for my account?
  - id: viewPurchasedNumber
    intent: View a purchased phone number
    question: What are the details of one of my purchased numbers?
  - id: updatePurchasedNumber
    intent: Update a purchased phone number
    question: Can I change the tags on a number I already bought?
  - id: cancelPurchasedNumber
    intent: Cancel a purchased phone number
    question: How do I cancel a phone number I no longer need?
  phrasing_ops: 5
  slug: bird-purchased-numbers-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Realtime app management.
  name: Bird Realtime Apps API
  phrasing_intents:
  - id: listRealtimeRegions
    intent: List regions a Realtime app can be created in
    question: Which regions can I create a Realtime app in?
  - id: createRealtimeApp
    intent: Create a Realtime app
    question: How do I create a Realtime app for my workspace?
  - id: listRealtimeApps
    intent: List Realtime apps in the workspace
    question: What Realtime apps exist in my workspace?
  - id: getRealtimeApp
    intent: Get a Realtime app
    question: What region and configuration does one Realtime app have?
  - id: updateRealtimeApp
    intent: Update a Realtime app's configuration
    question: Can I turn on client events for an existing Realtime app?
  - id: deleteRealtimeApp
    intent: Delete a Realtime app
    question: How do I permanently delete a Realtime app?
  - id: listRealtimeAppKeys
    intent: List a Realtime app's keys
    question: Which keys belong to a Realtime app?
  - id: createRealtimeAppKey
    intent: Create a key for a Realtime app
    question: How do I add a new key to a Realtime app?
  phrasing_ops: 9
  slug: bird-realtime-apps-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Publish events to a Realtime app's channels from your server (the data plane). Sending to several channels at once broadcasts to all of them.
  name: Bird Realtime Events API
  phrasing_intents:
  - id: publishRealtimeAppEvent
    intent: Publish an event to Realtime channels
    question: How do I broadcast a message to several Realtime channels at once?
  - id: publishRealtimeAppBatch
    intent: Publish up to ten Realtime events in one request
    question: Can I publish several Realtime events to different channels in a single request?
  - id: listRealtimeAppChannels
    intent: List occupied Realtime channels
    question: Which channels on my Realtime app currently have connections?
  - id: getRealtimeAppChannel
    intent: Get occupancy of one Realtime channel
    question: Is a particular Realtime channel currently occupied?
  - id: listRealtimeAppChannelMembers
    intent: List members of a presence channel
    question: Who is currently subscribed to a presence channel?
  - id: disconnectRealtimeAppMember
    intent: Disconnect all connections of a member
    question: How do I sign a user out of all their tabs and devices at once?
  - id: sendRealtimeAppMemberEvent
    intent: Send an event to a single member
    question: How do I send a message to one user across all their devices?
  phrasing_ops: 7
  slug: bird-realtime-events-api
- baseURL: https://voice.messagebird.com
  baseurl_source: contract
  description: Operations for managing call recordings.
  name: Bird Recordings API
  phrasing_intents:
  - id: listRecordings
    intent: List recordings of a call leg
    question: Which recordings exist for one leg of a call?
  - id: viewRecording
    intent: Get a recording's details
    question: How do I see the details of a call recording?
  - id: deleteRecording
    intent: Delete a recording
    question: Can I permanently delete a call recording?
  phrasing_ops: 3
  slug: bird-recordings-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Manage the response when someone sends a keyword to one of your numbers. Each supported country starts with opt-out, opt-in, and help keywords. Create a rule to replace a default response or add campa
  name: Bird Sms Keyword Rules API
  phrasing_intents:
  - id: listSMSKeywordRules
    intent: List SMS keyword rules
    question: Which opt-in, opt-out and help keywords apply to my SMS number?
  - id: createSMSKeywordRule
    intent: Create an SMS keyword rule
    question: How do I change the opt-out reply for a country?
  - id: getSMSKeywordRule
    intent: Get an SMS keyword rule
    question: What keywords and reply does a keyword rule use?
  - id: updateSMSKeywordRule
    intent: Update an SMS keyword rule
    question: Can I change the reply a keyword rule sends?
  - id: deleteSMSKeywordRule
    intent: Delete an SMS keyword rule
    question: How do I remove a custom keyword rule?
  phrasing_ops: 5
  slug: bird-sms-keyword-rules-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Send SMS messages to recipients you address by phone number, and read their delivery status and lifecycle events. Each message is one recipient and one body; set `category` to control opt-out policy a
  name: Bird Sms Messages API
  phrasing_intents:
  - id: createSMSMessage
    intent: Send an SMS message
    question: How do I send a text message to a phone number?
  - id: listSMSMessages
    intent: List SMS messages
    question: Which SMS messages did my users send or receive in a date range?
  - id: createSMSMessageBatch
    intent: Send a batch of SMS messages
    question: Can I send up to 100 SMS messages in one request?
  - id: getSMSMessage
    intent: Check an SMS message's status
    question: Has my SMS been delivered yet?
  - id: listSMSMessageEvents
    intent: List an SMS message's lifecycle events
    question: What happened to an SMS message over time?
  phrasing_ops: 5
  slug: bird-sms-messages-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: SMS analytics, including daily and hourly lifecycle counts, dimension breakdowns, and a KPI summary.
  name: Bird Sms Stats API
  phrasing_intents:
  - id: getSMSStatsSummary
    intent: Get aggregate outbound SMS stats for a period
    question: How many SMS messages did I send last month, and what were the delivery and failure rates?
  - id: getSMSStatsDaily
    intent: Get daily outbound SMS stats
    question: How many SMS messages did I send each day over the last month?
  - id: getSMSStatsHourly
    intent: Get hourly outbound SMS counts
    question: How many of my text messages went out each hour over a given period?
  - id: getSMSStatsByOriginator
    intent: Compare SMS performance by sender originator
    question: Which of my sender originators has the highest SMS delivery rate?
  - id: getSMSStatsByCountry
    intent: Compare SMS performance by destination country
    question: Which countries have the highest SMS delivery rates for my messages?
  - id: getSMSStatsByCategory
    intent: Compare SMS performance by message category
    question: How do different message categories like verification or marketing perform in delivery?
  - id: getSMSStatsByErrorCode
    intent: See SMS failures grouped by error code
    question: What are the most common reasons my SMS messages failed to deliver?
  - id: getSMSStatsByCarrier
    intent: Compare SMS performance by delivery carrier
    question: Which carrier delivers my SMS messages fastest on average?
  phrasing_ops: 16
  slug: bird-sms-stats-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Sender and subscriber pairs that block SMS delivery.
  name: Bird Sms Suppressions API
  phrasing_intents:
  - id: listSMSSuppressions
    intent: List SMS suppressions
    question: Which of my senders are currently blocked from messaging a given number?
  - id: createSMSSuppression
    intent: Stop a sender from messaging a number
    question: How do I stop a sender from messaging a subscriber?
  - id: getSMSSuppression
    intent: Get an SMS suppression
    question: Why is a particular SMS suppression in place, and is it still blocking?
  - id: deleteSMSSuppression
    intent: End an SMS suppression
    question: How do I stop suppressing an SMS to someone who opted out?
  phrasing_ops: 4
  slug: bird-sms-suppressions-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Create and publish multilingual workspace SMS templates and browse built-in templates. Published workspace versions preserve their language content; built-in versions reflect the current catalogue.
  name: Bird Sms Templates API
  phrasing_intents:
  - id: listSMSTemplates
    intent: List SMS templates
    question: Which SMS templates are available in my workspace?
  - id: getSMSTemplate
    intent: Get an SMS template
    question: What policies and draft version does a specific SMS template have?
  - id: listSMSTemplateVersions
    intent: List an SMS template's versions
    question: What is the version history of an SMS template?
  - id: getSMSTemplateVersion
    intent: Get an SMS template version
    question: What text do I see in a particular version of an SMS template?
  - id: listSMSTemplateVersionLanguages
    intent: List the languages in an SMS template version
    question: Which languages does a given version of an SMS template support?
  - id: getSMSTemplateVersionLanguage
    intent: Get one language of an SMS template version
    question: What does a specific language of an SMS template version say?
  phrasing_ops: 6
  slug: bird-sms-templates-api
- baseURL: https://integrations.messagebird.com
  baseurl_source: contract
  description: Operations for managing message templates on supported platforms.
  name: Bird Templates API
  phrasing_intents:
  - id: listWhatsAppTemplates
    intent: List WhatsApp message templates
    question: Which WhatsApp templates have I submitted for approval?
  - id: createWhatsAppTemplate
    intent: Submit a WhatsApp template for approval
    question: How do I submit a WhatsApp template so I can send WhatsApp messages?
  - id: viewWhatsAppTemplate
    intent: View a WhatsApp template
    question: What are the details of a WhatsApp template?
  - id: deleteWhatsAppTemplate
    intent: Delete a WhatsApp template
    question: How do I remove a WhatsApp template I no longer use?
  phrasing_ops: 4
  slug: bird-templates-api
- baseURL: https://voice.messagebird.com
  baseurl_source: contract
  description: Operations for creating and viewing transcriptions of call recordings.
  name: Bird Transcriptions API
  phrasing_intents:
  - id: listTranscriptions
    intent: List transcriptions of a recording
    question: Which transcriptions exist for a call recording?
  - id: createTranscription
    intent: Request a transcription of a recording
    question: Can I get a transcript of a call recording?
  phrasing_ops: 2
  slug: bird-transcriptions-api
- baseURL: https://rest.messagebird.com
  baseurl_source: contract
  description: Operations for creating, verifying, and managing verification tokens.
  name: Bird Verify API
  phrasing_intents:
  - id: createVerify
    intent: Send a one-time verification code
    question: How do I send a one-time code to a user's phone for sign-up or login?
  - id: viewVerify
    intent: Check a verification's status
    question: Has the user's verification code been sent yet?
  - id: deleteVerify
    intent: Cancel a pending verification
    question: Can I invalidate a verification code that hasn't been used?
  - id: verifyToken
    intent: Check a verification code
    question: How do I confirm a user typed in the right verification code?
  phrasing_ops: 4
  slug: bird-verify-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Send a one-time passcode to a recipient and check the code they enter. Create a verification to send a passcode over email or SMS, then submit the recipient's code to verify it.
  name: Bird Verify Verifications API
  phrasing_intents:
  - id: createVerification
    intent: Send a one-time passcode to a user
    question: How do I send a one-time passcode to a user's email or phone?
  - id: createVerificationCheck
    intent: Check a passcode against a verification
    question: How do I confirm the passcode a user typed in?
  - id: createVerificationNextChannel
    intent: Send the next passcode on a verification's channel plan
    question: How do I move a user's verification to the next channel without a resend cooldown?
  phrasing_ops: 3
  slug: bird-verify-verifications-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Call records (CDR) for the workspace, in flight and completed.
  name: Bird Voice Calls API
  phrasing_intents:
  - id: createVoiceCall
    intent: Start an outbound voice call
    question: How do I make an outbound phone call that plays a voice sequence?
  phrasing_ops: 1
  slug: bird-voice-calls-api
- baseURL: https://rest.messagebird.com
  baseurl_source: contract
  description: Operations for sending and managing text-to-speech voice messages.
  name: Bird Voice Messages API
  phrasing_intents:
  - id: listVoiceMessages
    intent: List sent voice messages
    question: Which voice messages have I sent recently?
  - id: createVoiceMessage
    intent: Send a text-to-speech voice message
    question: How do I send a text message as a phone call?
  - id: viewVoiceMessage
    intent: View a voice message
    question: What text and language was in a voice message I sent?
  - id: deleteVoiceMessage
    intent: Delete a voice message
    question: Can I delete a voice message I sent by mistake?
  phrasing_ops: 4
  slug: bird-voice-messages-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Webhook endpoint management.
  name: Bird Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register a webhook endpoint
    question: How do I start receiving Bird events at my own HTTPS URL?
  - id: listWebhooks
    intent: List webhook endpoints
    question: Which webhook endpoints are registered in my workspace?
  - id: getWebhook
    intent: Get a webhook endpoint's status
    question: Is my webhook endpoint active or paused?
  - id: updateWebhook
    intent: Update a webhook endpoint
    question: Can I pause a webhook endpoint without deleting it?
  - id: deleteWebhook
    intent: Delete a webhook endpoint
    question: How do I permanently stop a webhook endpoint from receiving events?
  - id: rotateWebhookSecret
    intent: Rotate a webhook's signing secret
    question: How do I rotate the signing secret on a webhook endpoint?
  - id: testWebhook
    intent: Test a webhook endpoint
    question: Can I send a sample event to my webhook endpoint to check it's working?
  - id: createWebhookReplay
    intent: Replay failed webhook deliveries
    question: How do I resend events that failed to deliver to my webhook endpoint?
  phrasing_ops: 9
  slug: bird-webhooks-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Read the WhatsApp Business Accounts your workspace has connected, so a template can be created on the account you choose.
  name: Bird Whatsapp Business Accounts API
  phrasing_intents:
  - id: listWhatsAppBusinessAccounts
    intent: List connected WhatsApp Business Accounts
    question: Which WhatsApp Business Accounts are connected to my workspace?
  - id: getWhatsAppBusinessAccount
    intent: Get a WhatsApp Business Account
    question: How do I look up one WhatsApp Business Account by its ID?
  phrasing_ops: 2
  slug: bird-whatsapp-business-accounts-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: 'What happens when someone replies STOP or START to a WhatsApp message: the keywords Bird ships, the keywords you add, and the replies you send back.'
  name: Bird Whatsapp Keyword Rules API
  phrasing_intents:
  - id: listWhatsAppKeywordRules
    intent: List WhatsApp opt-in and opt-out keyword rules
    question: Which keywords trigger opt-in and opt-out replies on my WhatsApp number?
  - id: createWhatsAppKeywordRule
    intent: Create a WhatsApp keyword rule
    question: How do I make a customer's 'stop' message opt them out of my WhatsApp messages?
  - id: getWhatsAppKeywordRule
    intent: Get a WhatsApp keyword rule
    question: What keywords and reply does a specific keyword rule use?
  - id: updateWhatsAppKeywordRule
    intent: Update a WhatsApp keyword rule
    question: Can I change the reply a keyword rule sends?
  - id: deleteWhatsAppKeywordRule
    intent: Delete a WhatsApp keyword rule
    question: How do I remove a keyword rule I created?
  phrasing_ops: 5
  slug: bird-whatsapp-keyword-rules-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Send WhatsApp messages, whether a template, free-form content, or interactive content the recipient can tap, and read the messages your workspace sent and received, including their current delivery st
  name: Bird Whatsapp Messages API
  phrasing_intents:
  - id: listWhatsAppMessages
    intent: List WhatsApp messages
    question: How do I see all WhatsApp messages sent or received in my workspace?
  - id: createWhatsAppMessage
    intent: Send a WhatsApp message
    question: How do I send a WhatsApp text message to a customer?
  - id: getWhatsAppMessage
    intent: Get a WhatsApp message
    question: Has a particular WhatsApp message been delivered or read?
  - id: sendWhatsAppReadReceipt
    intent: Mark a WhatsApp message as read
    question: How do I mark an inbound WhatsApp message as read?
  - id: listWhatsAppMessageEvents
    intent: List delivery events for a WhatsApp message
    question: Has a WhatsApp message been delivered or failed?
  - id: getWhatsAppMessageMedia
    intent: Get media from a WhatsApp message
    question: How do I download the image or video a contact sent me on WhatsApp?
  - id: upsertWhatsAppMessageReaction
    intent: React to a WhatsApp message
    question: How do I react to an inbound WhatsApp message with an emoji?
  - id: deleteWhatsAppMessageReaction
    intent: Remove my reaction from a WhatsApp message
    question: How do I take back the emoji reaction I placed on a WhatsApp message?
  phrasing_ops: 9
  slug: bird-whatsapp-messages-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Connect phone numbers from Meta's embedded signup flow and check their WhatsApp setup status.
  name: Bird Whatsapp Numbers API
  phrasing_intents:
  - id: listWhatsAppNumbers
    intent: List WhatsApp numbers available to send from
    question: Which WhatsApp numbers can my workspace send messages from?
  - id: getWhatsAppNumber
    intent: Get a WhatsApp number's status
    question: Is my WhatsApp number connected and ready to send?
  - id: listWhatsAppNumberEvents
    intent: List a WhatsApp number's activity history
    question: When did my WhatsApp number's status or messaging limit change?
  - id: getWhatsAppNumberProfile
    intent: Get a WhatsApp number's business profile
    question: What display name does WhatsApp show for my WhatsApp number?
  phrasing_ops: 4
  slug: bird-whatsapp-numbers-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: WhatsApp analytics, including daily and hourly delivery statistics and a KPI summary.
  name: Bird Whatsapp Stats API
  phrasing_intents:
  - id: getWhatsAppStatsSummary
    intent: Get aggregate WhatsApp send statistics for a period
    question: How many WhatsApp messages did I send last month, and what were the delivery and failure rates?
  - id: getWhatsAppStatsDaily
    intent: Get daily WhatsApp send statistics
    question: How did my WhatsApp message volume trend day by day last month?
  - id: getWhatsAppStatsHourly
    intent: Get hourly WhatsApp send statistics
    question: What was my WhatsApp message volume hour by hour over the last week?
  - id: getWhatsAppStatsByErrorCode
    intent: Get WhatsApp send failures grouped by error code
    question: Which WhatsApp error codes are failing most of my messages?
  - id: getWhatsAppStatsByTemplate
    intent: Get WhatsApp send statistics by template
    question: How well are each of my WhatsApp templates performing in a period?
  - id: getWhatsAppStatsByTemplateCategory
    intent: Report WhatsApp message volume by template category
    question: Which WhatsApp template categories generated the most outbound messages last month?
  - id: getWhatsAppStatsByTag
    intent: Get WhatsApp send statistics by tag
    question: How are my WhatsApp messages tagged with a campaign performing?
  - id: getWhatsAppStatsByPhoneNumber
    intent: Get WhatsApp send statistics by phone number
    question: Which of my WhatsApp business numbers sent the most messages?
  phrasing_ops: 13
  slug: bird-whatsapp-stats-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Browse the WhatsApp message templates available to your workspace, approved by Meta and ready to send.
  name: Bird Whatsapp Templates API
  phrasing_intents:
  - id: listWhatsAppTemplates
    intent: List WhatsApp message templates
    question: Which WhatsApp message templates are available in my workspace?
  - id: getWhatsAppTemplate
    intent: Get a WhatsApp template
    question: What is the status of a WhatsApp template?
  - id: listWhatsAppTemplateVersions
    intent: List versions of a WhatsApp template
    question: What versions exist for a WhatsApp template?
  - id: getWhatsAppTemplateVersion
    intent: Get a WhatsApp template version
    question: What content does a particular WhatsApp template version hold?
  - id: listWhatsAppTemplateVersionLanguages
    intent: Compare languages across a template version
    question: Which languages differ between two versions of a WhatsApp template?
  - id: getWhatsAppTemplateVersionLanguage
    intent: Get one language of a WhatsApp template version
    question: What does a specific language look like in a WhatsApp template version?
  phrasing_ops: 6
  slug: bird-whatsapp-templates-api
- baseURL: https://api.bird.com
  baseurl_source: declared
  description: Workspace management.
  name: Bird Workspaces API
  phrasing_intents:
  - id: getCurrentWorkspace
    intent: Get the current workspace
    question: Which workspace do my current credentials belong to?
  - id: createWorkspace
    intent: Create a workspace
    question: How do I create a new workspace in my organization?
  phrasing_ops: 2
  slug: bird-workspaces-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: The Apple Messages for Business brand record your workspace sends as, its approval state, and the channel settings and landing page Apple requires.
  name: Bird Amb Business Accounts API
  phrasing_intents:
  - id: restoreAMBBusinessAccount
    intent: Reconnect an Apple Messages for Business account
    question: How do I reconnect an Apple Messages for Business account that was disconnected?
  - id: listAMBBusinessAccountEvents
    intent: List Apple Messages for Business account activity
    question: What activity has happened on my Apple Messages for Business account?
  - id: listAMBBusinessAccounts
    intent: List Apple Messages for Business accounts
    question: Which Apple Messages for Business accounts are registered in my workspace?
  - id: createAMBBusinessAccount
    intent: Register an Apple Messages for Business account
    question: How do I register a new Apple Messages for Business account?
  - id: getAMBBusinessAccount
    intent: Get an Apple Messages for Business account
    question: What is the current status of my Apple Messages for Business account?
  - id: updateAMBBusinessAccount
    intent: Update an Apple Messages for Business account
    question: Can I change the name of an existing Apple Messages for Business account?
  - id: deleteAMBBusinessAccount
    intent: Disconnect an Apple Messages for Business account
    question: How do I stop new and queued messages to an Apple Messages for Business account?
  - id: listAMBBusinessAccountSubmissions
    intent: List Apple Messages for Business review submissions
    question: What review submissions have been made for my Apple Messages for Business account?
  phrasing_ops: 12
  slug: bird-amb-business-accounts-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: 'The conversations customers opened with your business: their messages, who is working each one, and the labels and read state an operator sets.'
  name: Bird Amb Conversations API
  phrasing_intents:
  - id: listAMBConversations
    intent: List Apple Messages for Business conversations
    question: Which Apple Messages for Business conversations are open or closed?
  - id: getAMBConversation
    intent: Get an Apple Messages for Business conversation
    question: What is the status of a specific Apple Messages for Business conversation?
  - id: updateAMBConversation
    intent: Update an Apple Messages for Business conversation
    question: How do I assign a customer conversation to a team member?
  - id: listAMBConversationMessages
    intent: List messages in an Apple Messages for Business conversation
    question: What messages have been sent and received in a customer conversation?
  - id: createAMBConversationTyping
    intent: Send a typing indicator in a conversation
    question: How do I show a customer that I'm typing a reply in Apple Messages for Business?
  phrasing_ops: 5
  slug: bird-amb-conversations-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Send Apple Messages for Business messages into a conversation a customer opened, and read the messages your workspace sent and received, including their status and lifecycle events.
  name: Bird Amb Messages API
  phrasing_intents:
  - id: getAMBMessageAttachment
    intent: Download an attachment from a Messages for Business message
    question: How do I download a photo or file a customer sent in an Apple Messages for Business conversation?
  - id: listAMBMessages
    intent: List Apple Messages for Business conversations
    question: What Apple Messages for Business conversations has my business received?
  - id: createAMBMessage
    intent: Send a message in a Messages for Business conversation
    question: How do I reply to a customer in an Apple Messages for Business conversation?
  - id: getAMBMessage
    intent: Get one Messages for Business message
    question: Has a particular Messages for Business message been delivered yet?
  - id: listAMBMessageEvents
    intent: List lifecycle events for a message
    question: What happened to a Messages for Business message over time?
  phrasing_ops: 5
  slug: bird-amb-messages-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Rules that put a new conversation in a queue, matched on the entry point's group and intent.
  name: Bird Amb Routing Rules API
  phrasing_intents:
  - id: listAMBRoutingRules
    intent: List Apple Messages for Business routing rules
    question: Which Apple Messages for Business routing rules exist in my workspace?
  - id: createAMBRoutingRule
    intent: Create an Apple Messages for Business routing rule
    question: How do I route Apple Messages for Business conversations to a queue?
  - id: getAMBRoutingRule
    intent: Get an Apple Messages for Business routing rule
    question: What does a specific Apple Messages for Business routing rule match and where does it send conversations?
  - id: updateAMBRoutingRule
    intent: Update an Apple Messages for Business routing rule
    question: How do I change which queue an existing Apple Messages for Business routing rule sends to?
  - id: deleteAMBRoutingRule
    intent: Delete an Apple Messages for Business routing rule
    question: What happens to conversations already routed by a routing rule I delete?
  phrasing_ops: 5
  slug: bird-amb-routing-rules-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: 'Apple Messages for Business analytics: outbound and inbound volume, conversation activity, processing latency, and first response time.'
  name: Bird Amb Stats API
  phrasing_intents:
  - id: getAMBStatsSummary
    intent: Get aggregate Apple Messages for Business stats
    question: How many Apple Messages for Business did I send in total last month?
  - id: getAMBStatsDaily
    intent: Get daily Apple Messages for Business stats
    question: How many Apple Messages for Business did I send each day last month?
  - id: getAMBStatsHourly
    intent: Get hourly Apple Messages for Business stats
    question: How did my Apple Messages for Business volume look hour by hour over a weekend?
  - id: getAMBStatsByBusiness
    intent: Get Apple Messages for Business stats by business
    question: Which of my Apple Messages for Business businesses sent the most messages?
  - id: getAMBStatsByMessageKind
    intent: Get Apple Messages for Business stats by message kind
    question: Which Apple Messages for Business message kind had the most sends?
  - id: getAMBStatsByIntent
    intent: Get Apple Messages for Business stats by intent
    question: How many messages did each entry-point intent send on my Apple Messages for Business workspace?
  - id: getAMBStatsByGroup
    intent: Rank outbound AM for Business stats by entry-point group
    question: Which entry-point group sends the most Apple Messages for Business messages?
  - id: getAMBStatsByCategory
    intent: Get Apple Messages for Business stats by category
    question: How are Apple Messages for Business messages distributed by category?
  phrasing_ops: 18
  slug: bird-amb-stats-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Customers who have opted out of messages from one of your Apple Messages for Business brands.
  name: Bird Amb Suppressions API
  phrasing_intents:
  - id: listAMBSuppressions
    intent: List Apple Messages for Business suppressions
    question: Which customers have opted out of Apple Messages for Business?
  - id: createAMBSuppression
    intent: Suppress a customer from Apple Messages for Business
    question: How do I stop all Apple Messages for Business to a customer?
  - id: getAMBSuppression
    intent: Get an Apple Messages for Business suppression
    question: When did a particular Apple Messages for Business suppression end?
  - id: deleteAMBSuppression
    intent: End a manual Apple Messages for Business suppression
    question: How do I lift a manual Apple Messages for Business block?
  phrasing_ops: 4
  slug: bird-amb-suppressions-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Create and publish multilingual workspace Apple Messages templates and browse built-in templates. Published workspace versions preserve their language content; built-in versions reflect the current ca
  name: Bird Amb Templates API
  phrasing_intents:
  - id: listAMBTemplates
    intent: List Apple Messages templates
    question: Which Apple Messages templates exist in my workspace?
  - id: getAMBTemplate
    intent: Get an Apple Messages template
    question: What are the policies and draft of a specific Apple Messages template?
  - id: listAMBTemplateVersions
    intent: List an Apple Messages template's versions
    question: What versions exist for an Apple Messages template?
  - id: getAMBTemplateVersion
    intent: Get an Apple Messages template version
    question: What text does a particular Apple Messages template version contain?
  - id: listAMBTemplateVersionLanguages
    intent: List the languages in a template version
    question: Which languages does a Messages template version support?
  - id: getAMBTemplateVersionLanguage
    intent: Get a template version's text in one language
    question: What does a Messages template version say in a specific language?
  phrasing_ops: 6
  slug: bird-amb-templates-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Organize the media library into folders. Folders are never part of an asset's URL, so rearranging them never breaks a message that already embeds one.
  name: Bird Asset Folders API
  phrasing_intents:
  - id: createAssetFolder
    intent: Create a media-library folder
    question: How do I create a folder in the media library?
  - id: listAssetFolders
    intent: List media-library folders
    question: What folders exist in my media library?
  - id: getAssetFolder
    intent: Get a media-library folder
    question: What is the path of a specific media-library folder?
  - id: updateAssetFolder
    intent: Rename or move a media-library folder
    question: Can I rename a folder in the media library?
  - id: deleteAssetFolder
    intent: Delete a media-library folder
    question: How do I delete a folder and move its contents up?
  phrasing_ops: 5
  slug: bird-asset-folders-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Upload an image once and get a permanent public URL for it, ready to embed in email.
  name: Bird Assets API
  phrasing_intents:
  - id: createAsset
    intent: Upload a file to the media library
    question: How do I upload an image so I can reference it in emails?
  - id: listAssets
    intent: List media-library assets
    question: What images, videos and documents are in my workspace's media library?
  - id: getAsset
    intent: Get a media-library asset
    question: What is the URL of a media-library asset?
  - id: updateAsset
    intent: Rename, relabel or move a media library asset
    question: Can I change an asset's name or alternative text?
  - id: deleteAsset
    intent: Remove an asset from the media library
    question: How do I remove an image from the media library?
  - id: listAssetReferences
    intent: Find resources that use an asset
    question: Which emails or messages still reference a particular image?
  phrasing_ops: 6
  slug: bird-assets-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Prepaid travel eSIM offers. Commercial terms (allowance, validity, pricing) over a coverage zone.
  name: Bird Esim Offers API
  phrasing_intents:
  - id: listEsimOffers
    intent: List eSIM offers
    question: Which eSIM offers can I order for a destination?
  - id: getEsimOffer
    intent: Get an eSIM offer
    question: What pricing and coverage does a specific eSIM offer include?
  - id: getEsimOfferRequirements
    intent: Get ID requirements for an eSIM offer
    question: What identification do I need to collect before selling an eSIM offer?
  phrasing_ops: 3
  slug: bird-esim-offers-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: eSIM coverage zones. The country footprints offers sell, each maintained in one place.
  name: Bird Esim Zones API
  phrasing_intents:
  - id: listEsimZones
    intent: List eSIM coverage zones
    question: Which countries are covered by each eSIM zone?
  - id: getEsimZone
    intent: Get one eSIM coverage zone
    question: Which countries does a particular eSIM zone cover?
  phrasing_ops: 2
  slug: bird-esim-zones-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Prepaid travel eSIMs. Order, install, top up, and manage data connectivity for travelers.
  name: Bird Esims API
  phrasing_intents:
  - id: createEsimOrder
    intent: Buy a data package for an eSIM
    question: How do I buy a data package for an existing eSIM?
  - id: listEsimOrders
    intent: List eSIM purchase orders
    question: Which eSIM orders have failed to complete?
  - id: getEsimOrder
    intent: Get an eSIM order
    question: Has my eSIM order completed yet?
  - id: cancelEsimOrder
    intent: Cancel an unfunded eSIM order
    question: Can I cancel an eSIM order before it is charged?
  - id: getEsimOfferCheckoutOptions
    intent: See checkout terms for an eSIM offer
    question: What are the one-time and renewal prices for an eSIM offer?
  - id: getEsimOfferRecurrence
    intent: Get recurring terms for an eSIM offer
    question: How much does an eSIM offer cost each month if I renew it?
  - id: createEsimRecurringSubscription
    intent: Start a recurring eSIM subscription
    question: How do I start a recurring package on an eSIM and buy the first period?
  - id: listEsimRecurringSubscriptions
    intent: List recurring eSIM subscriptions
    question: Which eSIMs have recurring packages in my workspace?
  phrasing_ops: 33
  slug: bird-esims-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Manage the allowlist of destination countries your workspace may place Voice calls to. List every supported country with its enabled setting, and enable or disable countries.
  name: Bird Voice Destinations API
  phrasing_intents:
  - id: listVoiceDestinations
    intent: List countries I can call
    question: Which countries can I call from my workspace?
  - id: updateVoiceDestinations
    intent: Enable or cap calling to countries
    question: How do I stop calling a country I no longer need?
  phrasing_ops: 2
  slug: bird-voice-destinations-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Call records (CDR) for the workspace, in flight and completed.
  name: Bird Voice Legs API
  phrasing_intents:
  - id: listVoiceLegs
    intent: List voice call legs
    question: Which legs of a call are still ringing or in progress?
  - id: getVoiceLeg
    intent: Get a voice call leg
    question: How do I see the status and cost of one leg?
  phrasing_ops: 2
  slug: bird-voice-legs-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: 'Every phone number your workspace can use for voice, in one list: the voice-capable numbers you hold, and the caller IDs you registered.'
  name: Bird Voice Numbers API
  phrasing_intents:
  - id: listVoiceNumbers
    intent: List the numbers available for voice calls
    question: Which phone numbers can my workspace use for voice calls?
  - id: getVoiceNumber
    intent: Get a voice number
    question: What inbound route is set on a specific voice number?
  - id: updateVoiceNumber
    intent: Change a voice number's label or inbound route
    question: How do I change what happens when a call arrives for one of my voice numbers?
  - id: getVoiceSettings
    intent: Get the workspace voice settings
    question: What happens to calls on my numbers that have no inbound route set?
  - id: updateVoiceSettings
    intent: Change the workspace voice settings
    question: How do I change the default answer for calls on my numbers that have no inbound route?
  phrasing_ops: 5
  slug: bird-voice-numbers-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: SIP trunk management for trunks, IP allowlist entries, digest credentials, inbound gateways, and the numbers a trunk answers.
  name: Bird Voice Trunks API
  phrasing_intents:
  - id: listVoiceTrunks
    intent: List SIP trunks
    question: Which SIP trunks does my workspace have provisioned?
  - id: createVoiceTrunk
    intent: Provision a SIP trunk for a PBX
    question: How do I create a SIP trunk so my PBX can send calls to Bird?
  - id: getVoiceTrunk
    intent: Get a SIP trunk
    question: What domain and access control does a specific SIP trunk have?
  - id: updateVoiceTrunk
    intent: Update a SIP trunk
    question: Can I change which API keys are allowed on a SIP trunk?
  - id: deleteVoiceTrunk
    intent: Delete a SIP trunk
    question: How do I remove a SIP trunk I no longer use?
  - id: createVoiceSessionCredential
    intent: Issue a short-lived SIP credential
    question: How do I get a temporary SIP digest credential for a PBX?
  - id: listVoiceTrunkGateways
    intent: List a SIP trunk's gateways
    question: Which gateway addresses forward calls to a SIP trunk?
  - id: createVoiceTrunkGateway
    intent: Add a gateway to a SIP trunk
    question: How do I forward inbound calls to a PBX over SIP?
  phrasing_ops: 11
  slug: bird-voice-trunks-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Register phone numbers and verify ownership before presenting them as the outbound caller ID.
  name: Bird Voice Verified Numbers API
  phrasing_intents:
  - id: listVoiceVerifiedNumbers
    intent: List verified caller IDs
    question: Which phone numbers have I registered as verified caller IDs?
  - id: createVoiceVerifiedNumber
    intent: Register a verified caller ID
    question: How do I register a phone number as an outbound caller ID?
  - id: getVoiceVerifiedNumber
    intent: Get a verified number's status
    question: Has my registered number been verified yet?
  - id: updateVoiceVerifiedNumber
    intent: Rename a verified number
    question: Can I change the label on a verified number?
  - id: deleteVoiceVerifiedNumber
    intent: Delete a verified caller ID
    question: Can I remove a verified number so I can register it again?
  - id: verifyVoiceVerifiedNumber
    intent: Submit a verified number's code
    question: How do I prove I own a number I registered as a verified caller ID?
  phrasing_ops: 6
  slug: bird-voice-verified-numbers-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: 'The notifications you send a WhatsApp agent about one contact: something that happened in your systems that the agent may write to them about, and what came of each.'
  name: Bird Whatsapp Agent Notifications API
  phrasing_intents:
  - id: listWhatsAppAgentNotifications
    intent: List notifications sent to WhatsApp agents
    question: Which notifications have I sent to my WhatsApp agents?
  - id: createWhatsAppAgentNotification
    intent: Send a WhatsApp agent a notification
    question: How does an agent know a payment landed or an order shipped?
  - id: getWhatsAppAgentNotification
    intent: Get a WhatsApp agent notification
    question: Has WhatsApp delivered the notification I sent to an agent?
  phrasing_ops: 3
  slug: bird-whatsapp-agent-notifications-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: 'WhatsApp groups your business creates and administers: their invite links, who is in them, and the requests to join them.'
  name: Bird Whatsapp Groups API
  phrasing_intents:
  - id: listWhatsAppGroups
    intent: List WhatsApp groups
    question: Which WhatsApp groups have I created?
  - id: createWhatsAppGroup
    intent: Create a WhatsApp group
    question: How do I create a WhatsApp group for my customers?
  - id: getWhatsAppGroup
    intent: Get a WhatsApp group
    question: Who is in a particular WhatsApp group?
  - id: updateWhatsAppGroup
    intent: Update a WhatsApp group
    question: How do I change the name or description of a WhatsApp group?
  - id: deleteWhatsAppGroup
    intent: Delete a WhatsApp group
    question: How do I delete a WhatsApp group so nobody can join it?
  - id: rotateWhatsAppGroupInviteLink
    intent: Rotate a WhatsApp group's invite link
    question: How do I rotate a WhatsApp group's invite link so old links stop working?
  - id: deleteWhatsAppGroupParticipant
    intent: Remove a participant from a WhatsApp group
    question: How do I remove someone from a WhatsApp group?
  - id: createWhatsAppGroupPinnedMessage
    intent: Pin a message in a WhatsApp group
    question: How do I pin a message at the top of a WhatsApp group chat?
  phrasing_ops: 12
  slug: bird-whatsapp-groups-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: WhatsApp suppression list management.
  name: Bird Whatsapp Suppressions API
  phrasing_intents:
  - id: listWhatsAppSuppressions
    intent: List WhatsApp addresses on the suppression list
    question: Which WhatsApp numbers are currently suppressed in my workspace?
  - id: createWhatsAppSuppression
    intent: Suppress a WhatsApp number
    question: How do I stop WhatsApp messages going to a number I'm texting?
  - id: getWhatsAppSuppression
    intent: Get a WhatsApp suppression record
    question: When did a particular WhatsApp suppression start and end?
  - id: deleteWhatsAppSuppression
    intent: End a WhatsApp suppression
    question: How do I lift a WhatsApp suppression so I can message the number again?
  phrasing_ops: 4
  slug: bird-whatsapp-suppressions-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Rules that restrict customer access by IP address or CIDR range.
  name: Bird Access Restrictions API
  slug: bird-access-restrictions-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Upload media through temporary file-transfer instructions, then publish it in the media library.
  name: Bird Asset Uploads API
  slug: bird-asset-uploads-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: 'Upload the supporting documents submitted with an SMS registration: 10DLC campaign evidence or toll-free verification opt-in screenshots.'
  name: Bird Attachments API
  slug: bird-attachments-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Billing plans, prices, and subscriptions.
  name: Bird Billing API
  slug: bird-billing-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Registration requirements for regulated sending programs, the submissions you make against them, and the supporting documents you upload as evidence.
  name: Bird Compliance API
  slug: bird-compliance-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Author reusable email sections, manage their exact-language drafts, and read retained published revisions.
  name: Bird Email Blocks API
  slug: bird-email-blocks-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Manage automatic seeding settings and the workspace trigger address, read run and source activity, and cancel future seed admissions.
  name: Bird Email Seeding API
  slug: bird-email-seeding-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: The workspace's label catalogue. Each label carries a name, a colour and a description of when to apply it.
  name: Bird Labels API
  slug: bird-labels-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Organization and workspace resource quotas.
  name: Bird Quotas API
  slug: bird-quotas-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Organization rate limits.
  name: Bird Rate Limits API
  slug: bird-rate-limits-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Group the senders, reply numbers, and sending defaults for one SMS program into a messaging profile.
  name: Bird Sms Messaging Profiles API
  slug: bird-sms-messaging-profiles-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Manage your workspace's dedicated numbers and alphanumeric senders, including their registration status in each country.
  name: Bird Sms Senders API
  slug: bird-sms-senders-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: Ring groups, the sets of workspace users an inbound call rings in the browser phone.
  name: Bird Voice Ring Groups API
  slug: bird-voice-ring-groups-api
- baseURL: https://platform.bird.com
  baseurl_source: declared
  description: 'Your WhatsApp conversations: who answers each one, what is unread, when its service window closes, and the messages in it.'
  name: Bird Whatsapp Conversations API
  slug: bird-whatsapp-conversations-api
- baseURL: https://language-detection.messagebird.com
  baseurl_source: declared
  description: Language detection operations.
  name: Bird Language Detection API
  phrasing_intents:
  - id: LanguageDetection_PredictLanguage
    intent: Detect the language of a phrase
    question: How do I tell which language a customer's text is written in?
  - id: LanguageDetection_ListSupportedLanguages
    intent: List languages the detector supports
    question: Which languages can the language detector recognize?
  phrasing_ops: 2
  slug: bird-language-detection-api
- baseURL: https://ner.messagebird.com
  baseurl_source: declared
  description: Named entity recognition operations.
  name: Bird Named Entity Recognition API
  phrasing_intents:
  - id: NamedEntityRecognition_PredictEntities
    intent: Extract named entities from a phrase
    question: How do I pull out names, dates and locations from a customer's message?
  - id: NamedEntityRecognition_ListSupportedLanguages
    intent: List supported languages and entity types
    question: Which languages and entity types does entity extraction support?
  phrasing_ops: 2
  slug: bird-named-entity-recognition-api
artifact_total: 431
asyncapis:
- description: ''
  name: Bird Webhooks
  slug: bird-webhooks
- description: ''
  name: Messagebird Bird Webhooks
  slug: messagebird-bird-webhooks
- description: The MessageBird Conversations webhook system delivers real-time notifications for conversation events across all messaging channels including SMS, WhatsApp, Facebook Messenger, Telegram, and more. Web
  name: MessageBird Conversations Events
  slug: messagebird-conversations-asyncapi
collections:
- collection_type: open
  name: Bird Channels API
  slug: open-bird-channels-api
- collection_type: open
  name: Bird API
  slug: open-bird-com
- collection_type: open
  name: Bird Channels Contacts API
  slug: open-bird-contacts-api
- collection_type: open
  name: Bird Channels Conversations API
  slug: open-bird-conversations-api
- collection_type: open
  name: Bird FAQ API
  slug: open-bird-faq-api
- collection_type: open
  name: Bird FAQ Intent API
  slug: open-bird-intent-api
- collection_type: open
  name: Bird FAQ LanguageDetection API
  slug: open-bird-languagedetection-api
- collection_type: open
  name: Bird Channels Legacy MessageBird API
  slug: open-bird-legacy-messagebird-api
- collection_type: open
  name: Bird Channels Messaging API
  slug: open-bird-messaging-api
- collection_type: open
  name: Bird FAQ NamedEntityRecognition API
  slug: open-bird-namedentityrecognition-api
- collection_type: open
  name: Bird Channels Numbers API
  slug: open-bird-numbers-api
- collection_type: open
  name: Bird FAQ SMS Messaging API
  slug: open-bird-sms-messaging-api
common:
- group: operate
  href: https://artifacts.apis.io/bird/changelog/bird-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bird-changelog.yml
- group: design
  href: https://artifacts.apis.io/bird/rules/bird-rules.yml
  title: ''
  type: Spectral
  url: rules/bird-rules.yml
- group: design
  href: https://artifacts.apis.io/bird/rules/bird-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bird-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bird/json-ld/bird-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bird-context.jsonld
- group: design
  href: https://artifacts.apis.io/bird/vocabulary/bird-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bird-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bird/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bird/asyncapi/bird-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bird-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bird/data-model/bird-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bird-data-model.yml
- group: build
  href: https://artifacts.apis.io/bird/cli/bird-cli.yml
  title: ''
  type: CLI
  url: cli/bird-cli.yml
- group: design
  href: https://artifacts.apis.io/bird/conventions/bird-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bird-conventions.yml
- group: design
  href: https://artifacts.apis.io/bird/conventions/bird-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bird-conventions.yml
- group: start
  href: https://artifacts.apis.io/bird/sandbox/bird-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bird-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://bird.com/trust
- group: design
  href: https://artifacts.apis.io/bird/errors/bird-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bird-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bird/conformance/bird-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bird-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bird/llms/bird-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bird-llms.txt
- group: agent
  href: https://artifacts.apis.io/bird/well-known/bird-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bird-well-known.yml
- group: other
  href: https://artifacts.apis.io/bird/hosts/bird-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bird-hosts.yml
- group: build
  href: https://artifacts.apis.io/bird/integrations/bird-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bird-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bird/vendors/bird-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bird-vendors.yml
- group: build
  href: https://artifacts.apis.io/bird/packages/bird-packages.yml
  title: ''
  type: Packages
  url: packages/bird-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://bird.com/realtime-api/features/webhooks
- group: operate
  title: ''
  type: Support
  url: https://bird.com/help
- group: auth
  title: ''
  type: Security
  url: https://bird.com/enterprise/security
- group: build
  title: ''
  type: SDKs
  url: https://bird.com/blog/client-libraries
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bird.com/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://bird.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://bird.com/dashboard/login
- group: other
  title: ''
  type: Leadership
  url: https://bird.com/company/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://bird.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://bird.com/docs/get-started/send-your-first-email
- group: other
  href: https://artifacts.apis.io/bird/overlays/messagebird-bird-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/messagebird-bird-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bird/mcp/messagebird-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/messagebird-mcp.yml
- group: other
  href: https://artifacts.apis.io/bird/capabilities/bird-capability-edges.yml
  title: Bird Business Capability Map
  type: CapabilityMap
  url: capabilities/bird-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bird/agentic-access/bird-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bird-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bird/security/bird-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bird-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bird/security/bird-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bird-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bird/security/bird-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bird-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bird/authentication/bird-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bird-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://bird.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bird.com/api
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/messagebird
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/birdhq/
- group: company
  title: ''
  type: Blog
  url: https://bird.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://bird.com/en-us/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bird.com
- group: other
  title: ''
  type: X
  url: https://x.com/messagebird
- group: commercial
  href: https://artifacts.apis.io/bird/plans/bird-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bird-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bird/rate-limits/bird-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bird-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bird/finops/bird-finops.yml
  title: ''
  type: FinOps
  url: finops/bird-finops.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/messagebird
- group: start
  title: ''
  type: DeveloperPortal
  url: https://bird.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://bird.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://bird.com/docs/api
- group: other
  href: https://artifacts.apis.io/bird/compliance/bird-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bird-compliance.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://bird.com/.well-known/agent-skills/index.json
created: '2026-06-13'
description: Bird (formerly MessageBird) is an omnichannel customer communications platform offering REST APIs for email, SMS, WhatsApp, RCS, push notifications, voice, and data management. Trusted by more than 450,000 developers, Bird provides enterprise-grade connectivity through a global carrier network alongside a full customer engagement and marketing automation suite.
examples:
- key_count: 4
  name: Bird Detect Language Example
  slug: bird-detect-language-example
- key_count: 4
  name: Bird Predict Intent Example
  slug: bird-predict-intent-example
- key_count: 4
  name: Bird Send Sms Example
  slug: bird-send-sms-example
finops:
- has_sources: true
  method: derived
  name: Bird Finops
  primary_unit: ''
  service_category: ''
  slug: bird-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bird.png
json_schemas:
- name: AMBBusinessAccount
  property_count: 11
  slug: bird-ambbusiness-account
- name: AMBBusinessAccountSubmissionCreate
  property_count: 3
  slug: bird-ambbusiness-account-submission-create
- name: AMBBusinessAccountSubmission
  property_count: 12
  slug: bird-ambbusiness-account-submission
- name: AMBChannelSettings
  property_count: 4
  slug: bird-ambchannel-settings
- name: AMBChannelSettingsUpdate
  property_count: 4
  slug: bird-ambchannel-settings-update
- name: AMBConversationList
  property_count: 4
  slug: bird-ambconversation-list
- name: AMBConversation
  property_count: 19
  slug: bird-ambconversation
- name: AMBConversationTypingRequest
  property_count: 1
  slug: bird-ambconversation-typing-request
- name: AMBConversationUpdate
  property_count: 6
  slug: bird-ambconversation-update
- name: AMBInboundStatsByBusinessResponse
  property_count: 4
  slug: bird-ambinbound-stats-by-business-response
- name: AMBInboundStatsByIntentResponse
  property_count: 4
  slug: bird-ambinbound-stats-by-intent-response
- name: AMBInboundStatsSummary
  property_count: 4
  slug: bird-ambinbound-stats-summary
- name: AMBMessageEventList
  property_count: 1
  slug: bird-ambmessage-event-list
- name: AMBMessageList
  property_count: 4
  slug: bird-ambmessage-list
- name: AMBMessage
  property_count: 29
  slug: bird-ambmessage
- name: AMBMessageSendRequest
  property_count: 11
  slug: bird-ambmessage-send-request
- name: AMBRoutingRuleCreate
  property_count: 7
  slug: bird-ambrouting-rule-create
- name: AMBRoutingRuleList
  property_count: 1
  slug: bird-ambrouting-rule-list
- name: AMBRoutingRule
  property_count: 10
  slug: bird-ambrouting-rule
- name: AMBRoutingRuleUpdate
  property_count: 7
  slug: bird-ambrouting-rule-update
- name: AMBStatsByErrorCodeResponse
  property_count: 4
  slug: bird-ambstats-by-error-code-response
- name: AMBStatsByMessageKindResponse
  property_count: 4
  slug: bird-ambstats-by-message-kind-response
- name: AMBStatsSummary
  property_count: 7
  slug: bird-ambstats-summary
- name: AMBSuppressionCreate
  property_count: 3
  slug: bird-ambsuppression-create
- name: AMBSuppressionList
  property_count: 4
  slug: bird-ambsuppression-list
- name: AMBSuppression
  property_count: 15
  slug: bird-ambsuppression
- name: AMBTemplateLanguageList
  property_count: 1
  slug: bird-ambtemplate-language-list
- name: AMBTemplateLanguage
  property_count: 5
  slug: bird-ambtemplate-language
- name: AMBTemplateList
  property_count: 4
  slug: bird-ambtemplate-list
- name: AMBTemplate
  property_count: 21
  slug: bird-ambtemplate
- name: AMBTemplateVersionList
  property_count: 4
  slug: bird-ambtemplate-version-list
- name: AMBTemplateVersion
  property_count: 10
  slug: bird-ambtemplate-version
- name: AssetFolderCreate
  property_count: 2
  slug: bird-asset-folder-create
- name: AssetFolderList
  property_count: 5
  slug: bird-asset-folder-list
- name: AssetFolder
  property_count: 6
  slug: bird-asset-folder
- name: AssetFolderUpdate
  property_count: 2
  slug: bird-asset-folder-update
- name: AssetList
  property_count: 5
  slug: bird-asset-list
- name: AssetReferenceList
  property_count: 2
  slug: bird-asset-reference-list
- name: Asset
  property_count: 14
  slug: bird-asset
- name: AssetUpdate
  property_count: 3
  slug: bird-asset-update
- name: AssetUpload
  property_count: 4
  slug: bird-asset-upload
- name: Attachment
  property_count: 12
  slug: bird-attachment
- name: AudienceContactsAddRequest
  property_count: 1
  slug: bird-audience-contacts-add-request
- name: AudienceContactsRemoveRequest
  property_count: 1
  slug: bird-audience-contacts-remove-request
- name: AudienceCreateRequest
  property_count: 3
  slug: bird-audience-create-request
- name: AudienceMembershipStatisticsResponse
  property_count: 2
  slug: bird-audience-membership-statistics-response
- name: Audience
  property_count: 6
  slug: bird-audience
- name: AudienceUpdateRequest
  property_count: 2
  slug: bird-audience-update-request
- name: AvailableNumberList
  property_count: 4
  slug: bird-available-number-list
- name: AvailableNumber
  property_count: 7
  slug: bird-available-number
- name: Balance
  property_count: 3
  slug: bird-balance
- name: CallCreate
  property_count: 4
  slug: bird-call-create
- name: CallFlowCreate
  property_count: 3
  slug: bird-call-flow-create
- name: CallFlowList
  property_count: 2
  slug: bird-call-flow-list
- name: CallFlowResponse
  property_count: 1
  slug: bird-call-flow-response
- name: CallList
  property_count: 2
  slug: bird-call-list
- name: CallResponse
  property_count: 1
  slug: bird-call-response
- name: ChannelList
  property_count: 2
  slug: bird-channel-list
- name: Channel
  property_count: 5
  slug: bird-channel
- name: Contact_2
  property_count: 13
  slug: bird-contact-2
- name: ContactCreateRequest
  property_count: 6
  slug: bird-contact-create-request
- name: ContactCreate
  property_count: 7
  slug: bird-contact-create
- name: ContactList_2
  property_count: 5
  slug: bird-contact-list-2
- name: ContactList
  property_count: 5
  slug: bird-contact-list
- name: ContactPropertyCreateRequest
  property_count: 3
  slug: bird-contact-property-create-request
- name: ContactProperty
  property_count: 7
  slug: bird-contact-property
- name: BirdContact
  property_count: 6
  slug: bird-contact
- name: ContactUpdateRequest
  property_count: 6
  slug: bird-contact-update-request
- name: ContactUpdate
  property_count: 7
  slug: bird-contact-update
- name: ContactUpsertRequest
  property_count: 4
  slug: bird-contact-upsert-request
- name: ConversationList
  property_count: 5
  slug: bird-conversation-list
- name: Conversation
  property_count: 4
  slug: bird-conversation
- name: ConversationStart
  property_count: 5
  slug: bird-conversation-start
- name: ConversationUpdate
  property_count: 1
  slug: bird-conversation-update
- name: CreateContact
  property_count: 3
  slug: bird-create-contact
- name: CreateMessage
  property_count: 4
  slug: bird-create-message
- name: CreatePresignedUpload
  property_count: 1
  slug: bird-create-presigned-upload
- name: CreateVoiceCallRequest
  property_count: 4
  slug: bird-create-voice-call-request
- name: Dataset
  property_count: 7
  slug: bird-dataset
- name: DocsPage
  property_count: 4
  slug: bird-docs-page
- name: DocsSearchResponse
  property_count: 3
  slug: bird-docs-search-response
- name: DomainCreate
  property_count: 5
  slug: bird-domain-create
- name: DomainEventList
  property_count: 4
  slug: bird-domain-event-list
- name: DomainList
  property_count: 5
  slug: bird-domain-list
- name: Domain
  property_count: 15
  slug: bird-domain
- name: DomainUpdate
  property_count: 5
  slug: bird-domain-update
- name: EmailBroadcastCounts
  property_count: 6
  slug: bird-email-broadcast-counts
- name: EmailBroadcastCreateRequest
  property_count: 13
  slug: bird-email-broadcast-create-request
- name: EmailBroadcastPreviewResult
  property_count: 9
  slug: bird-email-broadcast-preview-result
- name: EmailBroadcast
  property_count: 37
  slug: bird-email-broadcast
- name: EmailBroadcastSendQuota
  property_count: 8
  slug: bird-email-broadcast-send-quota
- name: EmailBroadcastUpdateRequest
  property_count: 11
  slug: bird-email-broadcast-update-request
- name: EmailCompetitiveSendTimeGrid
  property_count: 5
  slug: bird-email-competitive-send-time-grid
- name: EmailEventList
  property_count: 5
  slug: bird-email-event-list
- name: EmailHealth
  property_count: 3
  slug: bird-email-health
- name: EmailInboxInsightsBlocklists
  property_count: 8
  slug: bird-email-inbox-insights-blocklists
- name: EmailInboxInsightsIndustryBenchmark
  property_count: 11
  slug: bird-email-inbox-insights-industry-benchmark
- name: EmailInboxInsightsSeedTestConfiguration
  property_count: 5
  slug: bird-email-inbox-insights-seed-test-configuration
- name: EmailInboxInsightsSeedTestCreate
  property_count: 5
  slug: bird-email-inbox-insights-seed-test-create
- name: EmailInboxInsightsSeedTestRegistration
  property_count: 4
  slug: bird-email-inbox-insights-seed-test-registration
- name: EmailInboxInsightsSpamTraps
  property_count: 13
  slug: bird-email-inbox-insights-spam-traps
- name: EmailLookupBatchRequest
  property_count: 1
  slug: bird-email-lookup-batch-request
- name: EmailLookupBatchResponse
  property_count: 1
  slug: bird-email-lookup-batch-response
- name: EmailLookupRequest
  property_count: 1
  slug: bird-email-lookup-request
- name: EmailLookup
  property_count: 7
  slug: bird-email-lookup
- name: EmailMailboxComposeRequest
  property_count: 11
  slug: bird-email-mailbox-compose-request
- name: EmailMessageBatchRequest
  property_count: 1
  slug: bird-email-message-batch-request
- name: EmailMessageContent
  property_count: 2
  slug: bird-email-message-content
- name: EmailMessage
  property_count: 37
  slug: bird-email-message
- name: EmailMessageSendRequest
  property_count: 19
  slug: bird-email-message-send-request
- name: EmailRecipientList
  property_count: 5
  slug: bird-email-recipient-list
- name: EmailSmtpConfigList
  property_count: 5
  slug: bird-email-smtp-config-list
- name: EmailSmtpConfig
  property_count: 8
  slug: bird-email-smtp-config
- name: EmailSmtpConfigUpdate
  property_count: 5
  slug: bird-email-smtp-config-update
- name: EmailStatsByClientResponse
  property_count: 6
  slug: bird-email-stats-by-client-response
- name: EmailStatsByLocationResponse
  property_count: 6
  slug: bird-email-stats-by-location-response
- name: EmailStatsByMailboxProviderRegionResponse
  property_count: 6
  slug: bird-email-stats-by-mailbox-provider-region-response
- name: EmailStatsBySendingIpResponse
  property_count: 6
  slug: bird-email-stats-by-sending-ip-response
- name: EmailStatsQueryRequest
  property_count: 12
  slug: bird-email-stats-query-request
- name: EmailTemplateCreate
  property_count: 9
  slug: bird-email-template-create
- name: EmailTemplateLanguageSaved
  property_count: 10
  slug: bird-email-template-language-saved
- name: EmailTemplatePreviewRequest
  property_count: 5
  slug: bird-email-template-preview-request
- name: EmailTemplatePreview
  property_count: 8
  slug: bird-email-template-preview
- name: EmailTemplate
  property_count: 23
  slug: bird-email-template
- name: EmailTemplateVersion
  property_count: 11
  slug: bird-email-template-version
- name: EmailThreadMessageBody
  property_count: 2
  slug: bird-email-thread-message-body
- name: EmailThreadMessageReplyRequest
  property_count: 7
  slug: bird-email-thread-message-reply-request
- name: EmailThreadMessage
  property_count: 25
  slug: bird-email-thread-message
- name: EmailThreadMessageUpdateRequest
  property_count: 2
  slug: bird-email-thread-message-update-request
- name: EmailThread
  property_count: 14
  slug: bird-email-thread
- name: EsimCredentials
  property_count: 11
  slug: bird-esim-credentials
- name: EsimOfferList
  property_count: 5
  slug: bird-esim-offer-list
- name: EsimOfferRequirements
  property_count: 1
  slug: bird-esim-offer-requirements
- name: EsimOffer
  property_count: 12
  slug: bird-esim-offer
- name: EsimOrderCreate
  property_count: 10
  slug: bird-esim-order-create
- name: EsimOrder
  property_count: 21
  slug: bird-esim-order
- name: EsimPackage
  property_count: 13
  slug: bird-esim-package
- name: EsimRecurringSubscription
  property_count: 19
  slug: bird-esim-recurring-subscription
- name: Esim
  property_count: 24
  slug: bird-esim
- name: EsimZoneList
  property_count: 5
  slug: bird-esim-zone-list
- name: EsimZone
  property_count: 6
  slug: bird-esim-zone
- name: GroupCreate
  property_count: 1
  slug: bird-group-create
- name: GroupList
  property_count: 5
  slug: bird-group-list
- name: Group
  property_count: 6
  slug: bird-group
- name: HlrCreate
  property_count: 2
  slug: bird-hlr-create
- name: HlrLookup
  property_count: 6
  slug: bird-hlr-lookup
- name: Hlr
  property_count: 8
  slug: bird-hlr
- name: InboundAddressCreate
  property_count: 1
  slug: bird-inbound-address-create
- name: InboundAddressList
  property_count: 4
  slug: bird-inbound-address-list
- name: InboundAddress
  property_count: 5
  slug: bird-inbound-address
- name: InboundAddressUpdate
  property_count: 1
  slug: bird-inbound-address-update
- name: InboundAttachmentList
  property_count: 1
  slug: bird-inbound-attachment-list
- name: InboundEmailMessageBody
  property_count: 2
  slug: bird-inbound-email-message-body
- name: InboundEmailMessageList
  property_count: 4
  slug: bird-inbound-email-message-list
- name: InboundEmailMessage
  property_count: 17
  slug: bird-inbound-email-message
- name: InboundRouteCreate
  property_count: 7
  slug: bird-inbound-route-create
- name: InboundRouteList
  property_count: 4
  slug: bird-inbound-route-list
- name: InboundRoute
  property_count: 10
  slug: bird-inbound-route
- name: InboundRouteUpdate
  property_count: 6
  slug: bird-inbound-route-update
- name: LanguageList
  property_count: 1
  slug: bird-language-list
- name: LegList
  property_count: 2
  slug: bird-leg-list
- name: LegacyCreateMessage
  property_count: 3
  slug: bird-legacy-create-message
- name: LegacyMessage
  property_count: 6
  slug: bird-legacy-message
- name: ListDatasetsResponse
  property_count: 3
  slug: bird-list-datasets-response
- name: MailboxCreate
  property_count: 7
  slug: bird-mailbox-create
- name: Mailbox
  property_count: 21
  slug: bird-mailbox
- name: MailboxStatsResponse
  property_count: 3
  slug: bird-mailbox-stats-response
- name: MailboxUpdate
  property_count: 5
  slug: bird-mailbox-update
- name: MessageList
  property_count: 2
  slug: bird-message-list
- name: BirdMessage
  property_count: 15
  slug: bird-message
- name: NumberPurchase
  property_count: 3
  slug: bird-number-purchase
- name: Number
  property_count: 14
  slug: bird-number
- name: NumberUpdate
  property_count: 2
  slug: bird-number-update
- name: NumbersOrderCreate
  property_count: 2
  slug: bird-numbers-order-create
- name: NumbersOrder
  property_count: 10
  slug: bird-numbers-order
- name: PhoneNumberLookupRequest
  property_count: 2
  slug: bird-phone-number-lookup-request
- name: PhoneNumberLookup
  property_count: 12
  slug: bird-phone-number-lookup
- name: PredictAnswerRequest
  property_count: 1
  slug: bird-predict-answer-request
- name: PredictAnswerResponse
  property_count: 2
  slug: bird-predict-answer-response
- name: PredictIntentRequest
  property_count: 1
  slug: bird-predict-intent-request
- name: PredictIntentResponse
  property_count: 2
  slug: bird-predict-intent-response
- name: PreferenceCreate
  property_count: 7
  slug: bird-preference-create
- name: PreferenceList
  property_count: 4
  slug: bird-preference-list
- name: Preference
  property_count: 14
  slug: bird-preference
- name: PreferenceWriteResult
  property_count: 3
  slug: bird-preference-write-result
- name: PresignedUpload
  property_count: 4
  slug: bird-presigned-upload
- name: PurchasedNumberList
  property_count: 5
  slug: bird-purchased-number-list
- name: PurchasedNumber
  property_count: 10
  slug: bird-purchased-number
- name: RealtimeAppCreate
  property_count: 7
  slug: bird-realtime-app-create
- name: RealtimeAppCreated
  property_count: 13
  slug: bird-realtime-app-created
- name: RealtimeAppKeyList
  property_count: 1
  slug: bird-realtime-app-key-list
- name: RealtimeAppKey
  property_count: 5
  slug: bird-realtime-app-key
- name: RealtimeApp
  property_count: 12
  slug: bird-realtime-app
- name: RealtimeAppUpdate
  property_count: 6
  slug: bird-realtime-app-update
- name: RealtimeBatchPublishResult
  property_count: 1
  slug: bird-realtime-batch-publish-result
- name: RealtimeChannelInfo
  property_count: 3
  slug: bird-realtime-channel-info
- name: RealtimeChannelsList
  property_count: 1
  slug: bird-realtime-channels-list
- name: RealtimeMemberPublish
  property_count: 2
  slug: bird-realtime-member-publish
- name: RealtimePublishResult
  property_count: 1
  slug: bird-realtime-publish-result
- name: RealtimePublish
  property_count: 5
  slug: bird-realtime-publish
- name: ReceiveRuleCreate
  property_count: 3
  slug: bird-receive-rule-create
- name: ReceiveRule
  property_count: 7
  slug: bird-receive-rule
- name: RecordingList
  property_count: 2
  slug: bird-recording-list
- name: RecordingResponse
  property_count: 1
  slug: bird-recording-response
- name: ShareDomainDnsRequest
  property_count: 1
  slug: bird-share-domain-dns-request
- name: SMSEventList
  property_count: 1
  slug: bird-smsevent-list
- name: SMSKeywordRuleCreate
  property_count: 7
  slug: bird-smskeyword-rule-create
- name: SMSKeywordRuleList
  property_count: 1
  slug: bird-smskeyword-rule-list
- name: SMSKeywordRule
  property_count: 14
  slug: bird-smskeyword-rule
- name: SMSKeywordRuleUpdate
  property_count: 3
  slug: bird-smskeyword-rule-update
- name: SMSMessageBatchRequest
  property_count: 1
  slug: bird-smsmessage-batch-request
- name: SMSMessageBatchResponse
  property_count: 2
  slug: bird-smsmessage-batch-response
- name: SMSMessageList
  property_count: 4
  slug: bird-smsmessage-list
- name: SMSMessage
  property_count: 24
  slug: bird-smsmessage
- name: SMSMessageSendRequest
  property_count: 18
  slug: bird-smsmessage-send-request
- name: SMSStatsByCarrierResponse
  property_count: 3
  slug: bird-smsstats-by-carrier-response
- name: SMSStatsByCategoryResponse
  property_count: 3
  slug: bird-smsstats-by-category-response
- name: SMSStatsByCountryResponse
  property_count: 3
  slug: bird-smsstats-by-country-response
- name: SMSStatsByErrorCodeResponse
  property_count: 3
  slug: bird-smsstats-by-error-code-response
- name: SMSStatsByOriginatorResponse
  property_count: 3
  slug: bird-smsstats-by-originator-response
- name: SMSStatsSummary
  property_count: 4
  slug: bird-smsstats-summary
- name: SMSSuppressionCreate
  property_count: 2
  slug: bird-smssuppression-create
- name: SMSSuppressionList
  property_count: 4
  slug: bird-smssuppression-list
- name: SMSSuppression
  property_count: 15
  slug: bird-smssuppression
- name: SMSTemplateLanguageList
  property_count: 1
  slug: bird-smstemplate-language-list
- name: SMSTemplateLanguage
  property_count: 5
  slug: bird-smstemplate-language
- name: SMSTemplate
  property_count: 20
  slug: bird-smstemplate
- name: SMSTemplateVersionList
  property_count: 4
  slug: bird-smstemplate-version-list
- name: SMSTemplateVersion
  property_count: 10
  slug: bird-smstemplate-version
- name: SuppressionCreate
  property_count: 1
  slug: bird-suppression-create
- name: SuppressionList
  property_count: 4
  slug: bird-suppression-list
- name: Suppression
  property_count: 9
  slug: bird-suppression
- name: TemplateCreate
  property_count: 4
  slug: bird-template-create
- name: TemplateList
  property_count: 5
  slug: bird-template-list
- name: Template
  property_count: 8
  slug: bird-template
- name: TranscriptionCreate
  property_count: 1
  slug: bird-transcription-create
- name: TranscriptionList
  property_count: 2
  slug: bird-transcription-list
- name: TranscriptionResponse
  property_count: 1
  slug: bird-transcription-response
- name: VerificationCheckRequest
  property_count: 2
  slug: bird-verification-check-request
- name: VerificationCheckResult
  property_count: 4
  slug: bird-verification-check-result
- name: VerificationCreateRequest
  property_count: 3
  slug: bird-verification-create-request
- name: VerificationNextChannelRequest
  property_count: 1
  slug: bird-verification-next-channel-request
- name: Verification
  property_count: 11
  slug: bird-verification
- name: VerifyCreate
  property_count: 10
  slug: bird-verify-create
- name: Verify
  property_count: 8
  slug: bird-verify
- name: VoiceCall
  property_count: 11
  slug: bird-voice-call
- name: VoiceDestinationList
  property_count: 2
  slug: bird-voice-destination-list
- name: VoiceDestinationsUpdate
  property_count: 1
  slug: bird-voice-destinations-update
- name: VoiceLegList
  property_count: 4
  slug: bird-voice-leg-list
- name: VoiceLeg
  property_count: 22
  slug: bird-voice-leg
- name: VoiceMessageCreate
  property_count: 11
  slug: bird-voice-message-create
- name: VoiceMessageList
  property_count: 6
  slug: bird-voice-message-list
- name: VoiceMessage
  property_count: 12
  slug: bird-voice-message
- name: VoiceNumberList
  property_count: 4
  slug: bird-voice-number-list
- name: VoiceNumber
  property_count: 8
  slug: bird-voice-number
- name: VoiceNumberUpdate
  property_count: 2
  slug: bird-voice-number-update
- name: VoiceSettings
  property_count: 2
  slug: bird-voice-settings
- name: VoiceSettingsUpdate
  property_count: 2
  slug: bird-voice-settings-update
- name: VoiceTrunkCreate
  property_count: 6
  slug: bird-voice-trunk-create
- name: VoiceTrunkGateway
  property_count: 8
  slug: bird-voice-trunk-gateway
- name: VoiceTrunkGatewayUpdate
  property_count: 4
  slug: bird-voice-trunk-gateway-update
- name: VoiceTrunkUpdate
  property_count: 8
  slug: bird-voice-trunk-update
- name: WebhookEndpointCreate
  property_count: 5
  slug: bird-webhook-endpoint-create
- name: WebhookEndpointCreated
  property_count: 11
  slug: bird-webhook-endpoint-created
- name: WebhookEndpoint
  property_count: 9
  slug: bird-webhook-endpoint
- name: WebhookEndpointUpdate
  property_count: 6
  slug: bird-webhook-endpoint-update
- name: WebhookReplayRequest
  property_count: 2
  slug: bird-webhook-replay-request
- name: WebhookTestResponse
  property_count: 6
  slug: bird-webhook-test-response
- name: WhatsAppBusinessAccountList
  property_count: 4
  slug: bird-whats-app-business-account-list
- name: WhatsAppBusinessAccount
  property_count: 13
  slug: bird-whats-app-business-account
- name: WhatsAppInboundStatsByPhoneNumberResponse
  property_count: 3
  slug: bird-whats-app-inbound-stats-by-phone-number-response
- name: WhatsAppInboundStatsSummaryResponse
  property_count: 3
  slug: bird-whats-app-inbound-stats-summary-response
- name: WhatsAppKeywordRuleCreate
  property_count: 5
  slug: bird-whats-app-keyword-rule-create
- name: WhatsAppKeywordRuleList
  property_count: 1
  slug: bird-whats-app-keyword-rule-list
- name: WhatsAppKeywordRule
  property_count: 10
  slug: bird-whats-app-keyword-rule
- name: WhatsAppKeywordRuleUpdate
  property_count: 2
  slug: bird-whats-app-keyword-rule-update
- name: WhatsAppMessage
  property_count: 31
  slug: bird-whats-app-message
- name: WhatsAppMessageSendRequest
  property_count: 15
  slug: bird-whats-app-message-send-request
- name: WhatsAppNumberEventList
  property_count: 4
  slug: bird-whats-app-number-event-list
- name: WhatsAppNumberList
  property_count: 4
  slug: bird-whats-app-number-list
- name: WhatsAppNumberProfile
  property_count: 13
  slug: bird-whats-app-number-profile
- name: WhatsAppNumber
  property_count: 20
  slug: bird-whats-app-number
- name: WhatsAppReactionAccepted
  property_count: 2
  slug: bird-whats-app-reaction-accepted
- name: WhatsAppReactionUpsert
  property_count: 1
  slug: bird-whats-app-reaction-upsert
- name: WhatsAppReadReceiptRequest
  property_count: 1
  slug: bird-whats-app-read-receipt-request
- name: WhatsAppReadReceipt
  property_count: 1
  slug: bird-whats-app-read-receipt
- name: WhatsAppStatsByCountryResponse
  property_count: 3
  slug: bird-whats-app-stats-by-country-response
- name: WhatsAppStatsByErrorCodeResponse
  property_count: 3
  slug: bird-whats-app-stats-by-error-code-response
- name: WhatsAppStatsByTemplateCategoryResponse
  property_count: 3
  slug: bird-whats-app-stats-by-template-category-response
- name: WhatsAppStatsSummary
  property_count: 5
  slug: bird-whats-app-stats-summary
- name: WhatsAppTemplateLanguageList
  property_count: 1
  slug: bird-whats-app-template-language-list
- name: WhatsAppTemplateLanguage
  property_count: 14
  slug: bird-whats-app-template-language
- name: WhatsAppTemplateList
  property_count: 4
  slug: bird-whats-app-template-list
- name: WhatsAppTemplate
  property_count: 21
  slug: bird-whats-app-template
- name: WhatsAppTemplateVersionList
  property_count: 4
  slug: bird-whats-app-template-version-list
- name: WhatsAppTemplateVersion
  property_count: 6
  slug: bird-whats-app-template-version
- name: WorkspaceCreate
  property_count: 1
  slug: bird-workspace-create
- name: Workspace
  property_count: 7
  slug: bird-workspace
jsonld:
- class_count: 53
  name: Bird Context
  property_count: 7
  slug: bird-context
layout: provider
mcp_servers:
- description: Send and receive across email, SMS, WhatsApp, and voice. One API, one contract.
  name: Bird MCP Server
  slug: bird-com-bird
modified: '2026-08-08'
name: Bird
nav: Providers
network: true
overview: 'Bird publishes 22 API contracts, indexed on the [APIs.io](https://apis.io/) network as 99 APIs, including FAQ API, Intent API, SMS Messaging API, and 96 more. Tagged areas include Communications, SMS, Email, WhatsApp, and Voice.


  The Bird catalog on APIs.io includes 3 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Bird''s developer surface includes changelog, CLI, sandbox, support, getting-started guide, authentication, documentation, and 49 more developer resources.'
plans:
- name: Bird Plans Pricing
  plan_count: 0
  slug: bird-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Bird Rate Limits
  slug: bird-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Bird — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: bird-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Bird API Rules
  rule_count: 68
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 30
  slug: bird-rules
score:
  band: exemplar
  composite: 73.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 20.4
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 66.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.05
  coverage:
    artifact_dirs: 45
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 45.5
    contract_quality: 80.7
    developer_ergonomics: 85.3
    discoverability: 83.3
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 73.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 41.5
      total: 94
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/bird/bird-2026-06-20T173301.png
security:
- kind: authentication
  name: Bird Authentication
  slug: bird-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Bird Domain Security
  slug: bird-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bird Vulnerability Disclosure
  slug: bird-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Bird Trust Center
  slug: bird-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: bird-create-and-test-webhook
  slug: bird-create-and-test-webhook
  url: https://artifacts.apis.io/bird/skills/bird-create-and-test-webhook.md
- name: bird-send-and-list-channel-messages
  slug: bird-send-and-list-channel-messages
  url: https://artifacts.apis.io/bird/skills/bird-send-and-list-channel-messages.md
- name: bird-verify-token-flow
  slug: bird-verify-token-flow
  url: https://artifacts.apis.io/bird/skills/bird-verify-token-flow.md
- name: bird-voice-message-send-and-view
  slug: bird-voice-message-send-and-view
  url: https://artifacts.apis.io/bird/skills/bird-voice-message-send-and-view.md
slug: bird
tags:
- Communications
- SMS
- Email
- WhatsApp
- Voice
- Messaging
- Omnichannel
- Customer Engagement
- Verification
- CPaaS
- Webhook
- Agents
- Telecommunications
website: https://bird.com
---
