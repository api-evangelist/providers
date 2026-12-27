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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: partial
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
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 3
  name: Route Mobile Agentic Access
  operation_count: 108
  slug: route-mobile-agentic-access
  summary_line: 108 operations · 61 acting · 3 human-in-the-loop
api_count: 5
apis:
- description: 'Route Mobile''s enterprise voice and cloud telephony surface, documented as narrative guides on the developer portal (send message and template management calls) and published as a first-party Postman '
  name: Route Mobile Enterprise Voice 2.0 API
  slug: route-mobile-enterprise-voice-api
- baseURL: https://api.rmlconnect.net
  baseurl_source: declared
  description: APIs for account management, credit queries, and authentication tokens.
  name: Route Mobile Account API
  phrasing_intents:
  - id: checkCredits
    intent: Check my SMS credit balance
    question: How many Route Mobile credits do I have left?
  - id: generateToken
    intent: Generate an authentication token
    question: Can I get an auth token so I don't send my password on every request?
  - id: downloadCoverageMap
    intent: Download the coverage map
    question: Where can I download the Excel coverage map for my account?
  phrasing_ops: 3
  slug: route-mobile-account-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Manage your WhatsApp Business profile settings, account details, and profile photo.
  name: Route Mobile Account Management API
  phrasing_intents:
  - id: getAccountDetails
    intent: Get WhatsApp business profile details
    question: What are the details of my WhatsApp business profile?
  - id: uploadProfilePhoto
    intent: Upload a WhatsApp business profile photo
    question: How do I change the profile photo on my WhatsApp business account?
  phrasing_ops: 2
  slug: route-mobile-account-management-api
- baseURL: https://api.sendclean.net/v1.0
  baseurl_source: contract
  description: Retrieve account/user details
  name: Route Mobile Accounts API
  phrasing_intents:
  - id: getUserDetails
    intent: Get my account and user details
    question: What profile and account information is available for the user I'm authenticated as?
  phrasing_ops: 1
  slug: route-mobile-accounts-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Authenticate with the Route Mobile WhatsApp Business API to obtain a JWT token for subsequent API calls.
  name: Route Mobile Authentication API
  phrasing_intents:
  - id: loginApi
    intent: Log in to the WhatsApp Business API
    question: How do I authenticate my application to send WhatsApp messages?
  phrasing_ops: 1
  slug: route-mobile-authentication-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Upload files, create, start, pause, and resume bulk messaging campaigns to reach large audiences.
  name: Route Mobile Bulk Campaigns API
  phrasing_intents:
  - id: fileUpload
    intent: Upload a file for a bulk WhatsApp campaign
    question: How do I send a WhatsApp message to many users in one upload?
  - id: sendBulkCampaign
    intent: Send a bulk WhatsApp campaign
    question: How do I send a large WhatsApp campaign to many users at once?
  phrasing_ops: 2
  slug: route-mobile-bulk-campaigns-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Upload campaign files and manage bulk RCS messaging campaigns at scale.
  name: Route Mobile Bulk Upload Campaign API
  phrasing_intents:
  - id: bulkCampaignUploadRCS
    intent: Send an RCS message to many recipients in one upload
    question: How do I send a personalized RCS message to many customers at once?
  phrasing_ops: 1
  slug: route-mobile-bulk-upload-campaign-api-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Webhook receiver endpoints for real-time RCS message delivery and event notifications.
  name: Route Mobile Callback API
  phrasing_intents:
  - id: post-callback
    intent: Receive real-time RCS message notifications
    question: How do I get real-time RCS notifications when a user sends a message?
  phrasing_ops: 1
  slug: route-mobile-callback-api-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Check and retrieve RCS capability details for phone numbers in bulk.
  name: Route Mobile Capability Check API
  phrasing_intents:
  - id: getCapabilityDetails
    intent: Check RCS capability for a date range
    question: Which of my submitted RCS capability checks succeeded or failed?
  - id: checkBulkCapability
    intent: Check RCS capability for a list of numbers
    question: How do I check whether a batch of phone numbers can receive RCS messages?
  phrasing_ops: 2
  slug: route-mobile-capability-check-api-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Create, update, delete, and fetch product feeds and catalog details for WhatsApp Commerce.
  name: Route Mobile Catalog Management API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a product feed file
    question: How do I upload a product catalog file for my WhatsApp catalog?
  - id: createProductFeed
    intent: Create a scheduled product feed
    question: How do I set up a recurring product feed from a hosted file?
  - id: updateProductFeed
    intent: Update an existing product feed
    question: How do I change the file URL of a product feed I already created?
  - id: deleteProductFeed
    intent: Delete a product feed
    question: How do I remove a product feed from my WhatsApp catalog?
  - id: fetchProductFeedDetails
    intent: Get the products in a feed
    question: What products are in a particular product feed?
  - id: fetchAllProductFeed
    intent: List all product feeds
    question: Which product feeds are set up for my WhatsApp catalog?
  - id: fetchCatalogDetails
    intent: Get a product catalog's details
    question: How many products are in a WhatsApp catalog?
  - id: fetchScheduleProductFeedDetails
    intent: Get a scheduled product feed
    question: What is the schedule of a product feed I already set up?
  phrasing_ops: 9
  slug: route-mobile-catalog-management-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Upload media files (images, videos, PDFs) to the RCS file server for use in messages.
  name: Route Mobile File Server API
  phrasing_intents:
  - id: fileUploadRCS
    intent: Upload a file to an RCS bot's file server
    question: How do I upload an image or video so an RCS bot can send it?
  phrasing_ops: 1
  slug: route-mobile-file-server-api-api
- baseURL: https://api.rmlconnect.net
  baseurl_source: declared
  description: APIs for third-party platform integrations.
  name: Route Mobile Integrations API
  phrasing_intents:
  - id: submitMoengageSms
    intent: Send an SMS to Moengage
    question: How do I send an SMS through the SGN platform to Moengage?
  - id: submitWebengageSms
    intent: Send an SMS to Webengage
    question: How do I send an SMS through the SGN platform to Webengage?
  phrasing_ops: 2
  slug: route-mobile-integrations-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Authenticate users and obtain JWT tokens for RCS API access.
  name: Route Mobile Login API
  phrasing_intents:
  - id: loginApi2
    intent: Log in to the RCS application
    question: How do I authenticate a user into the RCS app with a username and password?
  phrasing_ops: 1
  slug: route-mobile-login-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: APIs for managing RCS bot testers, templates, and account configuration.
  name: Route Mobile Management API
  phrasing_intents:
  - id: ManagementRCS
    intent: Add a bot tester for RCS
    question: How do I add a bot tester for RCS testing?
  - id: managementRCS
    intent: List RCS bot testers
    question: Which bots are set up for RCS testing?
  - id: bulkDndSet
    intent: Whitelist or blacklist RCS numbers in bulk
    question: How do I block a batch of phone numbers from an RCS bot?
  phrasing_ops: 3
  slug: route-mobile-management-api-api
- baseURL: https://api.rmlconnect.net
  baseurl_source: declared
  description: APIs for submitting SMS messages.
  name: Route Mobile Message Sending API
  phrasing_intents:
  - id: sendSmsSecured
    intent: Send a secured SMS over HTTPS
    question: How do I send a single SMS or a batch of SMS messages over HTTPS?
  - id: scheduleSms
    intent: Schedule an SMS for later delivery
    question: Can I schedule an SMS to go out at a specific date and time?
  - id: sendPersonalisedSms
    intent: Send different messages to many numbers at once
    question: Can I send a different message to each of several recipients in one call?
  - id: sendUnicodeAcculyncSms
    intent: Send Unicode SMS with Acculync tracking
    question: Can I send Unicode messages and have the links shortened and tracked?
  - id: sendAcculyncSms
    intent: Send personalised SMS with Acculync tracking
    question: Can I personalise a message and shorten the link for each recipient?
  - id: submitSmsWithToken
    intent: Send an SMS using a pre-generated token
    question: Can I avoid sending my username and password with every SMS request?
  - id: sendJsonBulkSms
    intent: Send many SMS messages in a JSON body
    question: Can I submit a batch of SMS messages in a single JSON request?
  phrasing_ops: 7
  slug: route-mobile-message-sending-api
- baseURL: https://api.sendclean.net/v1.0
  baseurl_source: contract
  description: Send transactional emails and retrieve message info
  name: Route Mobile Messages API
  phrasing_intents:
  - id: sendMail
    intent: Send a transactional email via SMTP user
    question: How do I send a transactional email through an SMTP sub-user?
  - id: sendTemplate
    intent: Send an email using a saved template
    question: Can I send a saved template to a recipient with dynamic values?
  - id: sendTemplateHTTPGet
    intent: Send a template email by GET
    question: Is there a GET endpoint for sending template emails?
  - id: getMessageInfo
    intent: Get delivery and engagement data for an email
    question: Did a message I sent get opened or clicked?
  phrasing_ops: 4
  slug: route-mobile-messages-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Send template messages (marketing, utility, authentication) and session messages (text, media, interactive, payments, flows) to individual recipients.
  name: Route Mobile Messaging API
  phrasing_intents:
  - id: viewTemplateMessage
    intent: List WhatsApp Business templates
    question: Which WhatsApp templates are available on my business account?
  - id: createTemplate
    intent: Create a WhatsApp Business template
    question: How do I create a WhatsApp template for my business?
  - id: sendSessionMessageApi
    intent: Send a WhatsApp session or template message
    question: Can I send a WhatsApp message to a customer using a template or session message?
  - id: media-idapis
    intent: Generate a media ID for a WhatsApp file
    question: How do I get a media ID for a WhatsApp file?
  - id: media-idapi
    intent: Generate an ID for a WhatsApp media file
    question: How do I get a media ID to send an image on WhatsApp?
  - id: editTemplate
    intent: Edit a WhatsApp Business template
    question: How do I edit an existing WhatsApp template?
  - id: deleteTemplate
    intent: Delete a WhatsApp Business template
    question: How do I delete a WhatsApp template by name?
  phrasing_ops: 7
  slug: route-mobile-messaging-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Store and verify user opt-in and opt-out consent for WhatsApp messaging compliance.
  name: Route Mobile Opt-in Management API
  phrasing_intents:
  - id: createOptin
    intent: Record a WhatsApp opt-in
    question: How do I record a new WhatsApp opt-in for a customer?
  - id: createOptinOut
    intent: Record a WhatsApp opt-in or opt-out
    question: How do I record a customer opting out of WhatsApp messages?
  - id: checkOptin
    intent: Check if a number opted in to WhatsApp
    question: Has a particular phone number opted in to receive WhatsApp messages?
  phrasing_ops: 3
  slug: route-mobile-opt-in-management-api
- baseURL: https://api.rmlconnect.net
  baseurl_source: declared
  description: APIs for OTP generation and verification.
  name: Route Mobile OTP API
  phrasing_intents:
  - id: generateOtp
    intent: Send a one-time password by SMS
    question: How do I send a one-time password to a user's phone number?
  - id: verifyOtp
    intent: Verify a one-time password
    question: How do I check that the code a user typed matches the one I sent?
  phrasing_ops: 2
  slug: route-mobile-otp-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Send RCS payment request messages to customers.
  name: Route Mobile Payment API
  phrasing_intents:
  - id: sendBillToUserRcs
    intent: Send a payment template in an RCS message
    question: How do I send a payment template to a user's RCS inbox?
  phrasing_ops: 1
  slug: route-mobile-payment-api-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Send RCS notification, session, and India template messages including text, media, rich cards, carousels, and interactive suggestions.
  name: Route Mobile RCS Messages API
  phrasing_intents:
  - id: textTemplate
    intent: Send an RCS message
    question: How do I send a rich communication services message to a customer?
  phrasing_ops: 1
  slug: route-mobile-rcs-messages-api-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: APIs for managing RCS message requests and retrieving request status.
  name: Route Mobile RCS Messages Request API
  phrasing_intents:
  - id: typingIndicator
    intent: Send a typing indicator to an RCS recipient
    question: How do I tell an RCS recipient my bot is typing a reply?
  - id: markingMessagesAsRead
    intent: Mark RCS messages as read
    question: How do I mark RCS messages as read for a recipient?
  - id: revokeWithSmsFallback
    intent: Revoke an RCS message with SMS fallback
    question: Can I revoke an RCS message sent to a recipient?
  phrasing_ops: 3
  slug: route-mobile-rcs-messages-request-api-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: The RCS Optin API API from Route Mobile — 1 operation(s) for rcs optin api.
  name: Route Mobile RCS Optin API
  phrasing_intents:
  - id: optinRCS
    intent: Create an RCS opt-in for a bot
    question: How do I opt a user into RCS messaging with my bot?
  phrasing_ops: 1
  slug: route-mobile-rcs-optin-api-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: The RCS Template API API from Route Mobile — 3 operation(s) for rcs template api.
  name: Route Mobile RCS Template API
  phrasing_intents:
  - id: createTemplateRCS
    intent: Create an RCS template
    question: How do I create a new RCS template for my bot?
  - id: updateTemplateRCS
    intent: Update an RCS template
    question: How do I edit an RCS template I already created?
  - id: getTemplateRCS
    intent: List RCS templates
    question: Which RCS templates have I created for my bot?
  - id: deleteTemplateRCS
    intent: Delete an RCS template
    question: How do I delete an RCS template?
  - id: getTemplateStatusRCS
    intent: Check RCS template status
    question: Is my RCS template approved and ready to send?
  - id: getSingleTemplateRCS
    intent: Get one RCS template
    question: Can I fetch a single RCS template by name?
  phrasing_ops: 6
  slug: route-mobile-rcs-template-api-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Generate, download, and query messaging reports including delivery stats, campaign metrics, opt-in data, and template usage counts.
  name: Route Mobile Reports API
  phrasing_intents:
  - id: createReport
    intent: Create a WhatsApp message report
    question: How do I generate a report of WhatsApp messages sent to my customers?
  - id: createCampaignSpecificReport
    intent: Create a campaign-specific WhatsApp report
    question: Can I get a report focused on one WhatsApp campaign?
  - id: fetchReportUrl
    intent: Get the download URL for a campaign report
    question: Where do I download a WhatsApp campaign report after it's ready?
  - id: viewCampaignSummary
    intent: View WhatsApp campaign summary
    question: What are the overall results of my WhatsApp campaign?
  - id: viewReportSummary
    intent: View WhatsApp message report summary
    question: What message reports exist for my WhatsApp account?
  - id: optindownload
    intent: Report WhatsApp opt-ins
    question: How do I report the WhatsApp opt-ins my customers gave?
  - id: downloadOptin
    intent: Download the WhatsApp opt-in report
    question: Where do I download the WhatsApp opt-in report?
  - id: getTemplateWiseCount
    intent: Count approved WhatsApp templates
    question: How many approved WhatsApp templates does my account have?
  phrasing_ops: 8
  slug: route-mobile-reports-api
- baseURL: https://api.sendclean.net/v1.0
  baseurl_source: contract
  description: Add, verify, list, and delete sending domains
  name: Route Mobile Sending Domains API
  phrasing_intents:
  - id: addSendingDomain
    intent: Register a sending domain
    question: How do I register a new domain so I can send email from it?
  - id: checkSendingDomain
    intent: Check DKIM and SPF records
    question: Are the DKIM and SPF records correctly set up for my sending domain?
  - id: verifySendingDomain
    intent: Verify a sending domain by email
    question: How do I verify a sending domain by email?
  - id: listSendingDomains
    intent: List sending domains
    question: Which sending domains are registered to my account?
  - id: deleteSendingDomain
    intent: Remove a sending domain
    question: How do I remove a sending domain from my account?
  phrasing_ops: 5
  slug: route-mobile-sending-domains-api
- baseURL: https://api.sendclean.net/v1.0
  baseurl_source: contract
  description: Manage SMTP sub-users (create, edit, reset password, list)
  name: Route Mobile SMTP Users API
  phrasing_intents:
  - id: addSmtpUser
    intent: Create a new SMTP sub-user
    question: How do I create a sub-user for a customer to send email over SMTP?
  - id: editSmtpUser
    intent: Change an SMTP user's limits or status
    question: Can I raise the sending limit of an existing SMTP user?
  - id: resetSmtpPassword
    intent: Generate a new password for an SMTP user
    question: How do I rotate the password for an SMTP sub-user?
  - id: listSmtpUsers
    intent: List all SMTP sub-users
    question: Which SMTP sub-users exist on my account?
  phrasing_ops: 4
  slug: route-mobile-smtp-users-api
- baseURL: https://api.sendclean.net/v1.0
  baseurl_source: contract
  description: Add, check, list, and delete tracking domains
  name: Route Mobile Tracking Domains API
  phrasing_intents:
  - id: addTrackingDomain
    intent: Register a tracking domain
    question: How do I start tracking opens and clicks with my own domain?
  - id: checkTrackingDomain
    intent: Check a tracking domain's CNAME
    question: Is my tracking domain's CNAME record set up correctly?
  - id: listTrackingDomains
    intent: List tracking domains
    question: Which tracking domains are registered to my account?
  - id: deleteTrackingDomain
    intent: Remove a tracking domain
    question: How do I stop using a tracking domain?
  phrasing_ops: 4
  slug: route-mobile-tracking-domains-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Send bulk campaign messages to multiple Viber recipients at once using a file_code from the Campaign File Upload API. Supports all message types including fallback delivery to SMS or WhatsApp, and sch
  name: Route Mobile Viber Bulk Messaging API
  phrasing_intents:
  - id: sendBulkMessages
    intent: Send a campaign message to many Viber users
    question: Can I send the same Viber campaign message to a large group of users?
  phrasing_ops: 1
  slug: route-mobile-viber-bulk-messaging-api-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Send single messages to individual Viber users including text, images, videos, files, OTP verification, and interactive buttons. Also manage campaign file uploads and legacy campaign send operations.
  name: Route Mobile Viber Business Messaging API
  phrasing_intents:
  - id: singleVideoText
    intent: Send a single Viber message
    question: How do I send one text message to a Viber user?
  - id: campaignVideoText
    intent: Send a bulk Viber campaign
    question: How do I send the same Viber message to many users at once?
  - id: campaignFileUpload
    intent: Upload a file for a Viber campaign
    question: How do I upload a contact list before sending a Viber campaign?
  phrasing_ops: 3
  slug: route-mobile-viber-business-messaging-api-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Receive real-time webhook notifications for incoming messages and delivery reports from the Viber platform. Configure your callback URL in the webhook settings.
  name: Route Mobile Viber Client Callback API
  phrasing_intents:
  - id: viberClientCallback
    intent: Receive Viber event notifications
    question: How do I get real-time notifications about Viber events?
  phrasing_ops: 1
  slug: route-mobile-viber-client-callback-api-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Authenticate and obtain a JWT token to access the Viber Business Messaging APIs. Tokens are valid for one hour by default.
  name: Route Mobile Viber Login API
  phrasing_intents:
  - id: loginApi2
    intent: Log in to the application
    question: How do I authenticate a user into my app with a username and password?
  phrasing_ops: 1
  slug: route-mobile-viber-login-api
- baseURL: https://apis.rmlconnect.net
  baseurl_source: contract
  description: Access delivery reports, campaign performance metrics, summary dashboards, and message-level tabular data. Create and download detailed CSV reports. Manage approved Viber message templates.
  name: Route Mobile Viber Reports API
  phrasing_intents:
  - id: getSummaryCards
    intent: Get Viber message summary cards
    question: How many Viber messages did I send, deliver and see in a date range?
  - id: getGraphReport
    intent: Get Viber delivery trend graphs
    question: How has my Viber message delivery trended day by day?
  - id: getMediaCards
    intent: Get Viber media-type delivery breakdown
    question: Which Viber media types delivered best in a period?
  - id: getCampaignReport
    intent: List Viber campaigns and their delivery
    question: Which Viber campaigns performed best in a date range?
  - id: getDailyTabularReport
    intent: Get daily Viber message records
    question: Can I see every Viber message sent to a phone number each day?
  - id: listViberTemplates
    intent: List approved Viber message templates
    question: Which Viber templates have been approved for my account?
  - id: addViberTemplate
    intent: Submit a new Viber template
    question: How do I register a new Viber template for my account?
  - id: fetchReports
    intent: List generated Viber reports
    question: Which Viber reports have been generated for a date range?
  phrasing_ops: 10
  slug: route-mobile-viber-reports-api-api
- baseURL: https://api.sendclean.net/v1.0
  baseurl_source: contract
  description: Configure event webhooks for email delivery events
  name: Route Mobile Webhooks API
  phrasing_intents:
  - id: addWebhook
    intent: Register a webhook for email events
    question: How do I get email open and click events pushed to my server?
  - id: editWebhook
    intent: Update an existing webhook
    question: Can I change the URL of a webhook I already registered?
  - id: keyResetWebhook
    intent: Rotate a webhook's signing key
    question: How do I rotate the HMAC key a webhook uses to sign its requests?
  - id: listWebhooks
    intent: List all webhooks on an account
    question: Which webhooks are registered to my account?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I permanently remove a webhook?
  - id: getWebhookInfo
    intent: Get details and delivery stats for a webhook
    question: How many deliveries has a webhook received?
  - id: whatsappClientCallback
    intent: Receive WhatsApp business account callbacks
    question: How do I get real-time WhatsApp business account events?
  phrasing_ops: 7
  slug: route-mobile-webhooks-api
artifact_total: 50
asyncapis:
- description: ''
  name: Route Mobile Webhooks
  slug: route-mobile-webhooks
collections:
- collection_type: open
  name: Route Mobile Rich Communication Services (RCS) API Documentation
  slug: open-route-mobile-rcs
- collection_type: open
  name: SendClean Email API
  slug: open-route-mobile-sendclean-email
- collection_type: open
  name: Route Mobile SMS APIs
  slug: open-route-mobile-sms
- collection_type: open
  name: Route Mobile Viber OpenAPI Specification
  slug: open-route-mobile-viber
- collection_type: open
  name: Route Mobile WhatsApp Business API
  slug: open-route-mobile-whatsapp-business
common:
- group: company
  title: ''
  type: Blog
  url: https://routemobile.com/blogs/
- group: company
  title: ''
  type: BlogRSS
  url: https://routemobile.com/feed/
- group: other
  href: https://artifacts.apis.io/route-mobile/capabilities/route-mobile-capability-edges.yml
  title: Route Mobile Business Capability Map
  type: CapabilityMap
  url: capabilities/route-mobile-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/routemobile/WhatsApp-Business-API/issues
- group: agent
  href: https://artifacts.apis.io/route-mobile/agentic-access/route-mobile-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/route-mobile-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/route-mobile/security/route-mobile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/route-mobile-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/route-mobile/authentication/route-mobile-authentication.yml
  title: ''
  type: Authentication
  url: authentication/route-mobile-authentication.yml
- group: design
  href: https://artifacts.apis.io/route-mobile/conventions/route-mobile-conventions.yml
  title: ''
  type: Conventions
  url: conventions/route-mobile-conventions.yml
- group: operate
  href: https://artifacts.apis.io/route-mobile/rate-limits/route-mobile-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/route-mobile-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/route-mobile/errors/route-mobile-error-codes.yml
  title: Route Mobile platform error code registry
  type: ErrorCatalog
  url: errors/route-mobile-error-codes.yml
- group: design
  href: https://artifacts.apis.io/route-mobile/errors/route-mobile-problem-types.yml
  title: Derived OpenAPI error responses
  type: ErrorCatalog
  url: errors/route-mobile-problem-types.yml
- group: design
  href: https://artifacts.apis.io/route-mobile/lifecycle/route-mobile-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/route-mobile-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/route-mobile/conformance/route-mobile-conformance.yml
  title: ''
  type: Conformance
  url: conformance/route-mobile-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://routemobile.com/company-profile/
- group: design
  href: https://artifacts.apis.io/route-mobile/asyncapi/route-mobile-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/route-mobile-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/route-mobile/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/route-mobile/mcp/route-mobile-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/route-mobile-mcp.yml
- group: start
  href: https://artifacts.apis.io/route-mobile/sandbox/route-mobile-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/route-mobile-sandbox.yml
- group: design
  href: https://artifacts.apis.io/route-mobile/data-model/route-mobile-data-model.yml
  title: ''
  type: DataModel
  url: data-model/route-mobile-data-model.yml
- group: build
  href: https://artifacts.apis.io/route-mobile/packages/route-mobile-packages.yml
  title: ''
  type: Packages
  url: packages/route-mobile-packages.yml
- group: agent
  href: https://artifacts.apis.io/route-mobile/llms/route-mobile-llms.txt
  title: Harvested llms.txt
  type: LLMsTxt
  url: llms/route-mobile-llms.txt
- group: other
  href: https://artifacts.apis.io/route-mobile/overlays/route-mobile-sms-overlay.yaml
  title: SMS API enhancements
  type: Overlay
  url: overlays/route-mobile-sms-overlay.yaml
- group: other
  href: https://artifacts.apis.io/route-mobile/overlays/route-mobile-whatsapp-business-overlay.yaml
  title: WhatsApp Business API enhancements
  type: Overlay
  url: overlays/route-mobile-whatsapp-business-overlay.yaml
- group: other
  href: https://artifacts.apis.io/route-mobile/overlays/route-mobile-rcs-overlay.yaml
  title: RCS Business Messaging API enhancements
  type: Overlay
  url: overlays/route-mobile-rcs-overlay.yaml
- group: other
  href: https://artifacts.apis.io/route-mobile/overlays/route-mobile-viber-overlay.yaml
  title: Viber Business Messages API enhancements
  type: Overlay
  url: overlays/route-mobile-viber-overlay.yaml
- group: other
  href: https://artifacts.apis.io/route-mobile/overlays/route-mobile-sendclean-email-overlay.yaml
  title: SendClean Email API enhancements
  type: Overlay
  url: overlays/route-mobile-sendclean-email-overlay.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.rmlconnect.net/route-mobile-project/docs/getting-started-on-route-mobile-panel
- group: operate
  title: ''
  type: Support
  url: https://routemobile.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://routemobile.com/terms-condition/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://routemobile.com/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://routemobile.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.rmlconnect.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.rmlconnect.net/
- group: other
  title: ''
  type: APIDocuments
  url: https://routemobile.com/api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/routemobile
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/routemobile/route-mobile-s-public-workspace
- group: agent
  title: ''
  type: LLMsTxt
  url: https://developer.rmlconnect.net/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://routemobile.com/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/routemobilelimited/
- group: start
  title: ''
  type: SignUp
  url: https://routemobile.com/contact-us/
- group: commercial
  href: https://artifacts.apis.io/route-mobile/terms/route-mobile-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/route-mobile-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/route-mobile/privacy/route-mobile-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/route-mobile-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/route-mobile/compliance/route-mobile-compliance.yml
  title: ''
  type: Attestations
  url: compliance/route-mobile-compliance.yml
- group: other
  href: https://artifacts.apis.io/route-mobile/eligibility/route-mobile-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/route-mobile-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/route-mobile/ai-preferences/route-mobile-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/route-mobile-ai-preferences.yml
created: '2026-07-25'
description: 'Route Mobile Limited is a Mumbai-headquartered cloud communications platform (CPaaS) provider and one of India''s largest A2P messaging aggregators, listed on the BSE and NSE and now majority-owned by Belgium''s Proximus Group, where it sits alongside BICS and Telesign inside Proximus Global. It sells enterprise messaging (SMS, WhatsApp Business Platform, RCS, Viber, Google Business Messages, Telegram, Instagram), OTP and identity verification, voice and cloud telephony, transactional email through SendClean, URL shortening through Acculync, and a telecom-operator product line (SMSC-as-a-service, the Route Shield SMS firewall, Route Hub, and Instant Virtual Numbers) that puts it on both sides of the carrier relationship — reselling operator connectivity to enterprises while also selling infrastructure back to operators. Its API posture is genuinely self-serve and public: a ReadMe-hosted developer portal at developer.rmlconnect.net documents roughly 108 REST operations across
  SMS, WhatsApp, RCS, Viber and email, backed by five downloadable OpenAPI 3.0 definitions that are also mirrored in first-party GitHub repositories with Postman collections and Redoc pages. That places Route Mobile firmly in the CPaaS-aggregator half of telecom rather than the partner-gated operator half. On the sector''s defining standards question it is thinner than its marketing suggests: nothing in its public documentation references CAMARA, GSMA Open Gateway, Number Verification, SIM Swap, Device Location or CIBA, and its network-API story lives entirely at the parent level, in Proximus Global''s Konera aggregation platform announced as "aligned with GSMA''s CAMARA standardization initiative" — a press release, not a callable Route Mobile endpoint. Authentication across its live APIs is legacy-CPaaS rather than telco-standard: username and password query parameters for SMS, JWT bearer tokens minted by product-level login endpoints for WhatsApp, RCS and Viber, and owner_id plus token
  in the request body for email.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Route Mobile
nav: Providers
network: true
overview: 'Route Mobile publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Enterprise Voice 2.0 API, Account API, Account Management API, and 31 more. Tagged areas include Telecommunications, India, CPaaS, Messaging, and SMS.


  The Route Mobile catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Route Mobile''s developer surface includes engineering blog, authentication, sandbox, getting-started guide, support, documentation, signup flow, and 38 more developer resources.'
random_paper: 36
rate_limits:
- limit_count: 6
  name: Route Mobile Rate Limits
  slug: route-mobile-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Route Mobile API Rules
  rule_count: 69
  severity_counts:
    error: 42
    hint: 0
    info: 5
    warn: 22
  slug: route-mobile-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 20.4
      score: 22.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.6
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 59.8
    developer_ergonomics: 54.1
    discoverability: 78.6
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/route-mobile/route-mobile-2026-08-17T081637.png
security:
- kind: authentication
  name: Route Mobile Authentication
  slug: route-mobile-authentication
  summary_line: apiKey/http/query-credentials/body-credentials · 5 schemes
- kind: domain-security
  name: Route Mobile Domain Security
  slug: route-mobile-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 5
skills:
- name: Launch an RCS rich message campaign with Route Mobile
  slug: route-mobile-rcs-rich-messaging
  url: https://artifacts.apis.io/route-mobile/skills/route-mobile-rcs-rich-messaging.md
- name: Send SMS and run an OTP verification with Route Mobile
  slug: route-mobile-send-sms-and-verify-otp
  url: https://artifacts.apis.io/route-mobile/skills/route-mobile-send-sms-and-verify-otp.md
- name: Send transactional email and wire event webhooks with SendClean
  slug: route-mobile-sendclean-transactional-email
  url: https://artifacts.apis.io/route-mobile/skills/route-mobile-sendclean-transactional-email.md
- name: Run a Viber Business Messages campaign and pull reports with Route Mobile
  slug: route-mobile-viber-campaign-and-reporting
  url: https://artifacts.apis.io/route-mobile/skills/route-mobile-viber-campaign-and-reporting.md
- name: Send a WhatsApp template or session message with Route Mobile
  slug: route-mobile-whatsapp-template-messaging
  url: https://artifacts.apis.io/route-mobile/skills/route-mobile-whatsapp-template-messaging.md
slug: route-mobile
tags:
- Telecommunications
- India
- CPaaS
- Messaging
- SMS
- A2P Messaging
- WhatsApp Business
- RCS
- Voice
- Email
- Identity Verification
- OTP
- Aggregator
website: https://routemobile.com/
---
