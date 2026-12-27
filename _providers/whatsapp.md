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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 102
  human_in_the_loop: 0
  name: WhatsApp Agentic Access
  operation_count: 171
  slug: whatsapp-agentic-access
  summary_line: 171 operations · 102 acting
api_count: 3
apis:
- baseURL: https://graph.facebook.com
  baseurl_source: contract
  description: 'API for creating structured, interactive forms and multi-step flows within WhatsApp conversations, enabling appointment booking, surveys, lead capture, and other guided experiences using a JSON-based '
  name: WhatsApp Flows API
  phrasing_intents:
  - id: getBusinessEncryptionPublicKey
    intent: Get the business WhatsApp encryption public key
    question: What public key is currently set up to encrypt message payloads for my business?
  - id: listFlows
    intent: List flows in a WhatsApp Business Account
    question: Which flows exist in my WhatsApp Business Account?
  - id: createFlow
    intent: Create a flow
    question: How do I create a new WhatsApp flow?
  - id: migrateFlows
    intent: Copy flows from one WhatsApp Business Account to another
    question: How do I copy my flows to a different WhatsApp Business Account?
  - id: getFlow
    intent: Get a flow's details
    question: What are the details of a specific flow?
  - id: updateFlowMetadata
    intent: Update a flow's name and categories
    question: Can I rename a flow or change its categories?
  - id: deleteFlow
    intent: Delete a draft flow
    question: Can I delete a flow I no longer need?
  - id: listAssetsGetFlowJsonUrl
    intent: Get the JSON asset URL for a flow
    question: Where can I find the flow JSON file attached to my flow?
  phrasing_ops: 17
  slug: flows-api
- description: 'The self-hosted version of the WhatsApp Business API that allowed businesses to run the API on their own infrastructure. This API was deprecated on October 23, 2025, and all users must migrate to the '
  name: WhatsApp On-Premises API
  slug: on-premises-api
- baseURL: https://graph.facebook.com/v21.0
  baseurl_source: declared
  description: Retrieve conversation and template analytics
  name: WhatsApp Analytics API
  phrasing_intents:
  - id: getConversationAnalytics
    intent: Get conversation analytics for a WhatsApp Business Account
    question: How many conversations did my WhatsApp Business Account have last month?
  - id: getTemplateAnalytics
    intent: Get analytics for WhatsApp message templates
    question: How are my WhatsApp message templates performing over time?
  phrasing_ops: 2
  slug: whatsapp-analytics-api
- baseURL: https://graph.facebook.com/v21.0
  baseurl_source: declared
  description: Upload and retrieve flow JSON assets
  name: WhatsApp Assets API
  phrasing_intents:
  - id: getFlowAssets
    intent: Get a WhatsApp flow's JSON file
    question: Can I download the JSON definition of a WhatsApp flow?
  - id: uploadFlowJson
    intent: Upload a flow JSON file
    question: How do I replace the JSON definition of a WhatsApp flow?
  phrasing_ops: 2
  slug: whatsapp-assets-api
- baseURL: https://graph.facebook.com/v21.0
  baseurl_source: declared
  description: Manage user access to a WABA
  name: WhatsApp Assigned Users API
  phrasing_intents:
  - id: listAssignedUsers
    intent: List users assigned to a WABA
    question: Which users have been assigned to my WhatsApp Business Account?
  - id: assignUser
    intent: Assign a user to a WABA with tasks
    question: How do I give a user access to a WhatsApp Business Account?
  - id: removeAssignedUser
    intent: Remove a user from a WABA
    question: How do I revoke a user's access to a WhatsApp Business Account?
  phrasing_ops: 3
  slug: whatsapp-assigned-users-api
- baseURL: https://graph.facebook.com/v21.0
  baseurl_source: declared
  description: Manage WhatsApp Business Account information
  name: WhatsApp Business Accounts API
  phrasing_intents:
  - id: getWhatsAppBusinessAccount
    intent: Get a WhatsApp Business Account
    question: How do I look up a WhatsApp Business Account's details?
  phrasing_ops: 1
  slug: whatsapp-business-accounts-api
- baseURL: https://graph.facebook.com/v21.0
  baseurl_source: declared
  description: Get and update WhatsApp Business profile information
  name: WhatsApp Business Profile API
  phrasing_intents:
  - id: getBusinessProfile
    intent: Get a WhatsApp Business profile
    question: What about me, address and email is in my WhatsApp Business profile?
  - id: updateBusinessProfile
    intent: Update a WhatsApp Business profile
    question: How do I change the about text or email on my WhatsApp Business profile?
  phrasing_ops: 2
  slug: whatsapp-business-profile-api
- baseURL: https://graph.facebook.com/v21.0
  baseurl_source: declared
  description: Publish and deprecate flows
  name: WhatsApp Lifecycle API
  phrasing_intents:
  - id: publishFlow
    intent: Publish a draft flow
    question: How do I make a draft flow available for sending?
  - id: deprecateFlow
    intent: Deprecate a published flow
    question: How do I retire a flow I no longer send?
  phrasing_ops: 2
  slug: whatsapp-lifecycle-api
- baseURL: https://graph.facebook.com
  baseurl_source: contract
  description: Upload, retrieve, and delete media files
  name: WhatsApp Media API
  phrasing_intents:
  - id: uploadImage
    intent: Upload an image to WhatsApp for business messages
    question: How do I upload a photo so I can send it in a WhatsApp business message?
  - id: retrieveMediaUrl
    intent: Get the download URL for a WhatsApp media file
    question: Where do I find the URL to download an image I uploaded to WhatsApp?
  - id: deleteMedia
    intent: Delete an uploaded media file from WhatsApp
    question: Can I remove a picture from WhatsApp servers after I no longer need it?
  - id: downloadMedia
    intent: Download a WhatsApp media file using its download URL
    question: How do I download an image I uploaded to WhatsApp?
  - id: uploadMedia
    intent: Upload any media file to WhatsApp
    question: How do I upload a video or audio file to WhatsApp Business?
  - id: getMediaUrl
    intent: Get a temporary download URL for WhatsApp media
    question: Can I get a short-lived URL to download an image I uploaded to WhatsApp?
  - id: deleteByMediaId
    intent: Delete WhatsApp media by its media ID
    question: How do I remove an uploaded image from WhatsApp servers by its media ID?
  phrasing_ops: 7
  slug: whatsapp-media-api
- baseURL: https://graph.facebook.com/v21.0
  baseurl_source: declared
  description: Create, update, and delete message templates
  name: WhatsApp Message Templates API
  phrasing_intents:
  - id: listMessageTemplates
    intent: List message templates
    question: Which message templates have I created for my WhatsApp Business Account?
  - id: createMessageTemplate
    intent: Create a message template
    question: How do I create a new WhatsApp message template for a campaign?
  - id: deleteMessageTemplate
    intent: Delete a WhatsApp message template
    question: How do I remove an outdated WhatsApp message template?
  - id: updateMessageTemplate
    intent: Edit an existing message template
    question: Can I edit a message template after it has been approved?
  phrasing_ops: 4
  slug: whatsapp-message-templates-api
- baseURL: https://graph.facebook.com
  baseurl_source: contract
  description: Send messages of all types to WhatsApp users
  name: WhatsApp Messages API
  phrasing_intents:
  - id: sendMessage
    intent: Send a WhatsApp message to a customer
    question: How do I send a WhatsApp message to a customer from my business number?
  - id: postByPhoneNumberIdMessages
    intent: Send a WhatsApp message to a user
    question: How do I send a WhatsApp text message to a user?
  phrasing_ops: 2
  slug: whatsapp-messages-api
- baseURL: https://graph.facebook.com/v21.0
  baseurl_source: declared
  description: List and manage phone numbers on a WABA
  name: WhatsApp Phone Numbers API
  phrasing_intents:
  - id: listPhoneNumbers
    intent: List phone numbers on a WhatsApp Business Account
    question: Which phone numbers are connected to my WhatsApp Business Account?
  - id: getPhoneNumberById
    intent: Get a WhatsApp Business phone number's status and quality
    question: Is my WhatsApp Business number verified, and what quality rating does it have?
  - id: updatePhoneNumberStatus
    intent: Update a WhatsApp phone number's status and configuration
    question: How do I turn on name verification for a WhatsApp number?
  - id: getPhoneNumber
    intent: Get a registered WhatsApp phone number's info
    question: What information is stored for a phone number I registered with WhatsApp?
  phrasing_ops: 4
  slug: whatsapp-phone-numbers-api
- baseURL: https://graph.facebook.com/v21.0
  baseurl_source: declared
  description: Connect and manage product catalogs
  name: WhatsApp Product Catalogs API
  phrasing_intents:
  - id: listProductCatalogs
    intent: List product catalogs on a WhatsApp Business Account
    question: Which product catalogs are connected to my WhatsApp Business Account?
  - id: connectProductCatalog
    intent: Connect a product catalog to a WhatsApp Business Account
    question: How do I make a product catalog available in my WhatsApp Business Account?
  - id: disconnectProductCatalog
    intent: Remove a product catalog from a WhatsApp Business Account
    question: How do I disconnect a product catalog from my WhatsApp Business account?
  phrasing_ops: 3
  slug: whatsapp-product-catalogs-api
- baseURL: https://graph.facebook.com/v21.0
  baseurl_source: declared
  description: Create and manage QR codes for customer conversations
  name: WhatsApp QR Codes API
  phrasing_intents:
  - id: createQrCode
    intent: Create a conversation-starting QR code
    question: How do I generate a QR code customers scan to start a chat?
  - id: listQrCodes
    intent: List QR codes for a phone number
    question: Which QR codes have I generated for my WhatsApp number?
  - id: getQrCode
    intent: Get a QR code
    question: What message does a specific QR code pre-fill?
  - id: updateQrCode
    intent: Change the pre-filled message on a QR code
    question: Can I change the message a QR code pre-fills?
  - id: deleteQrCode
    intent: Delete a QR code
    question: How do I remove a QR code I no longer need?
  phrasing_ops: 5
  slug: whatsapp-qr-codes-api
- baseURL: https://graph.facebook.com/v21.0
  baseurl_source: declared
  description: Register and deregister phone numbers
  name: WhatsApp Registration API
  phrasing_intents:
  - id: requestVerificationCode
    intent: Request a phone number verification code
    question: How do I get a verification code to register a WhatsApp phone number?
  - id: verifyCode
    intent: Verify a phone number registration code
    question: How do I confirm the code I received for WhatsApp registration?
  - id: registerPhoneNumber
    intent: Register a phone number for WhatsApp Cloud API
    question: How do I register a phone number for sending WhatsApp messages?
  - id: deregisterPhoneNumber
    intent: Deregister a phone number from WhatsApp Cloud API
    question: How do I stop using a phone number with WhatsApp Cloud API?
  phrasing_ops: 4
  slug: whatsapp-registration-api
- baseURL: https://graph.facebook.com/v21.0
  baseurl_source: declared
  description: Manage webhook subscriptions for a WABA
  name: WhatsApp Subscribed Apps API
  phrasing_intents:
  - id: listSubscribedApps
    intent: List apps subscribed to a WABA's webhooks
    question: Which apps are currently subscribed to receive webhook events for my WhatsApp Business Account?
  - id: subscribeApp
    intent: Subscribe the current app to a WABA's webhooks
    question: How do I make my app start receiving webhook events for a WhatsApp Business Account?
  - id: unsubscribeApp
    intent: Unsubscribe the current app from a WABA's webhooks
    question: How do I stop my app from receiving webhook events for a WABA?
  phrasing_ops: 3
  slug: whatsapp-subscribed-apps-api
- baseURL: https://graph.facebook.com/v21.0
  baseurl_source: declared
  description: Manage two-step verification PIN
  name: WhatsApp Two-Step Verification API
  phrasing_intents:
  - id: setTwoStepVerification
    intent: Set a two-step verification PIN for a phone number
    question: How do I enable two-step verification with a PIN for a WhatsApp phone number?
  phrasing_ops: 1
  slug: whatsapp-two-step-verification-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing application connected client business relationships
  name: WhatsApp Application Business Connections API
  phrasing_intents:
  - id: getConnectedClientBusinesses
    intent: List businesses connected to my app
    question: Which client businesses are connected to my WhatsApp application?
  phrasing_ops: 1
  slug: whatsapp-application-business-connections-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing assigned WhatsApp Business Accounts for users
  name: WhatsApp Assigned WhatsApp Business Accounts API
  phrasing_intents:
  - id: getAssignedWhatsAppBusinessAccounts
    intent: List WhatsApp Business Accounts assigned to a user
    question: Which WhatsApp Business Accounts have been assigned to a particular user?
  phrasing_ops: 1
  slug: whatsapp-assigned-whatsapp-business-accounts-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Billing API from WhatsApp — 1 operation(s) for billing.
  name: WhatsApp Billing API
  phrasing_intents:
  - id: getCreditLines
    intent: Get credit lines for a client business
    question: How much credit does a connected client business have?
  phrasing_ops: 1
  slug: whatsapp-billing-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Block Users API from WhatsApp — 1 operation(s) for block users.
  name: WhatsApp Block Users API
  phrasing_intents:
  - id: getBlockedUsers
    intent: List blocked users on a WhatsApp number
    question: Who is currently blocked from messaging my WhatsApp Business number?
  - id: blockUserS
    intent: Block users on a WhatsApp number
    question: How do I block a spambot from messaging my WhatsApp Business number?
  - id: unblockUserS
    intent: Unblock users on a WhatsApp number
    question: How do I unblock someone I previously blocked on WhatsApp?
  phrasing_ops: 3
  slug: whatsapp-block-users-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for retrieving WhatsApp Business Account compliance information
  name: WhatsApp Business Compliance API
  phrasing_intents:
  - id: getBusinessComplianceInfo
    intent: Get WhatsApp business compliance info
    question: Has the business entity registered with WhatsApp for compliance?
  - id: updateBusinessComplianceInfo
    intent: Set WhatsApp business compliance info
    question: How do I register a business entity for WhatsApp compliance?
  phrasing_ops: 2
  slug: whatsapp-business-compliance-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing WhatsApp Business Account encryption configuration
  name: WhatsApp Business Encryption API
  phrasing_intents:
  - id: getBusinessEncryptionPublicKey
    intent: Get the WhatsApp Business public key
    question: What public key is my WhatsApp Business phone number currently using?
  - id: setBusinessEncryptionPublicKey
    intent: Set the WhatsApp Business encryption public key
    question: How do I upload a public key for WhatsApp Business message encryption?
  phrasing_ops: 2
  slug: whatsapp-business-encryption-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing phone numbers in WhatsApp Business Accounts
  name: WhatsApp Business Phone Numbers API
  phrasing_intents:
  - id: addPhoneNumbers
    intent: Add a preverified phone number to a business account
    question: How do I add a preverified phone number to a WhatsApp Business Account?
  phrasing_ops: 1
  slug: whatsapp-business-phone-numbers-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Business Portfolio API from WhatsApp — 1 operation(s) for business portfolio.
  name: WhatsApp Business Portfolio API
  phrasing_intents:
  - id: getBusinessPortfolioSpecificFields
    intent: Get chosen fields of a business portfolio
    question: How do I look up selected fields of a business portfolio by its ID?
  phrasing_ops: 1
  slug: whatsapp-business-portfolio-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: 'Use the **`/{Phone-Number-ID}/call_permissions`** endpoint to check whether you have permission to call a specific WhatsApp user and understand what calling-related actions are available. ## Prerequis'
  name: WhatsApp Call Permissions API
  phrasing_intents:
  - id: checkCallPermissions
    intent: Check call permission for a WhatsApp user
    question: Do I have permission to call a specific WhatsApp user?
  phrasing_ops: 1
  slug: whatsapp-call-permissions-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: Use the **`/{Phone-Number-ID}/calls`** endpoint to initiate, manage, and terminate WhatsApp calls. This API allows businesses to handle voice calling functionality through the WhatsApp Business Platfo
  name: WhatsApp Calls API
  phrasing_intents:
  - id: manageCalls
    intent: Start or manage WhatsApp calls
    question: How do I start a WhatsApp Voice or Video call from my business number?
  phrasing_ops: 1
  slug: whatsapp-calls-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing client WhatsApp Business Account relationships
  name: WhatsApp Client WhatsApp Business Accounts API
  phrasing_intents:
  - id: getClientWhatsAppBusinessAccounts
    intent: List client WhatsApp Business Accounts
    question: Which WhatsApp Business Accounts has my app shared access to?
  phrasing_ops: 1
  slug: whatsapp-client-whatsapp-business-accounts-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Commerce Settings API from WhatsApp — 1 operation(s) for commerce settings.
  name: WhatsApp Commerce Settings API
  phrasing_intents:
  - id: getCommerceSettings
    intent: Get a WhatsApp number's commerce settings
    question: What commerce settings are configured on my WhatsApp business phone number?
  - id: setOrUpdateCommerceSettings
    intent: Set or update a WhatsApp number's commerce settings
    question: How do I turn on the shopping cart for my WhatsApp business number?
  phrasing_ops: 2
  slug: whatsapp-commerce-settings-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing conversational automation settings and bot configurations
  name: WhatsApp Conversational Automation API
  phrasing_intents:
  - id: configureConversationalAutomation
    intent: Configure welcome messages and bot commands
    question: Can I auto-respond to new WhatsApp customers with a welcome message?
  phrasing_ops: 1
  slug: whatsapp-conversational-automation-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Create Flow API from WhatsApp — 2 operation(s) for create flow.
  name: WhatsApp Create Flow API
  phrasing_intents:
  - id: listFlows
    intent: List WhatsApp message flows
    question: Which WhatsApp flows are set up for my WhatsApp Business Account?
  - id: createFlow
    intent: Create a WhatsApp message flow
    question: How do I create a new WhatsApp message flow?
  - id: migrateFlows
    intent: Copy flows from one WABA to another
    question: How do I move WhatsApp flows from one WhatsApp Business Account to another?
  phrasing_ops: 3
  slug: whatsapp-create-flow-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: Payload encryption provides an additional layer of security on top of existing standard TLS/SSL that secures communication between Cloud API and businesses. When enabled, all message requests and mess
  name: WhatsApp Encrypted Messages API
  phrasing_intents:
  - id: sendEncryptedMessage
    intent: Send an encrypted WhatsApp message
    question: How do I send a message to a WhatsApp number that uses JWE encryption?
  phrasing_ops: 1
  slug: whatsapp-encrypted-messages-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Get Endpoint Metrics API from WhatsApp — 1 operation(s) for get endpoint metrics.
  name: WhatsApp Get Endpoint Metrics API
  phrasing_intents:
  - id: getFlow
    intent: Get a WhatsApp Flow
    question: How do I fetch the details of a WhatsApp Flow?
  phrasing_ops: 1
  slug: whatsapp-get-endpoint-metrics-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Groups API from WhatsApp — 1 operation(s) for groups.
  name: WhatsApp Groups API
  phrasing_intents:
  - id: createGroup
    intent: Create a WhatsApp group and get an invite link
    question: How do I create a WhatsApp group from my business number?
  - id: getActiveGroups
    intent: List active WhatsApp groups
    question: Which WhatsApp groups are active on my business number?
  phrasing_ops: 2
  slug: whatsapp-groups-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for retrieving and deleting individual WhatsApp Business message QR codes
  name: WhatsApp Individual QR Code API
  phrasing_intents:
  - id: getIndividualQrCode
    intent: Get a phone number's message QR code
    question: How do I look up the details of a WhatsApp message QR code?
  - id: deleteIndividualQrCode
    intent: Delete a phone number's message QR code
    question: How do I remove a WhatsApp message QR code so its link stops working?
  phrasing_ops: 2
  slug: whatsapp-individual-qr-code-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Invite Link API from WhatsApp — 1 operation(s) for invite link.
  name: WhatsApp Invite Link API
  phrasing_intents:
  - id: createGroupInviteLink
    intent: Create an invite link for a WhatsApp group
    question: How do I generate an invite link to share with people who want to join a WhatsApp group?
  - id: deleteGroupInviteLink
    intent: Delete a WhatsApp group invite link
    question: How do I revoke a WhatsApp group invite link so no one else can join?
  phrasing_ops: 2
  slug: whatsapp-invite-link-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Join Requests API from WhatsApp — 1 operation(s) for join requests.
  name: WhatsApp Join Requests API
  phrasing_intents:
  - id: getJoinRequests
    intent: List open join requests for a group
    question: Who has asked to join my WhatsApp group?
  - id: approveJoinRequests
    intent: Approve pending group join requests
    question: How do I accept people who asked to join my WhatsApp group?
  - id: rejectJoinRequests
    intent: Reject pending group join requests
    question: How do I turn down a request to join my WhatsApp group?
  phrasing_ops: 3
  slug: whatsapp-join-requests-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: Send marketing template messages to WhatsApp users using pre-approved templates.
  name: WhatsApp Marketing Messages API
  phrasing_intents:
  - id: sendMarketingMessage
    intent: Send a pre-approved marketing template message
    question: How do I send a pre-approved WhatsApp template message to a customer as marketing?
  phrasing_ops: 1
  slug: whatsapp-marketing-messages-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for retrieving WhatsApp Business Account message history and delivery status information
  name: WhatsApp Message History API
  phrasing_intents:
  - id: getMessageHistory
    intent: Get message delivery history for a WhatsApp number
    question: Did a WhatsApp message get delivered, and when?
  phrasing_ops: 1
  slug: whatsapp-message-history-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for retrieving WhatsApp Business Message History Events and delivery status occurrences
  name: WhatsApp Message History Events API
  phrasing_intents:
  - id: getMessageHistoryEvents
    intent: Get delivery status events for a message history entry
    question: How do I see when a message was delivered to each recipient?
  phrasing_ops: 1
  slug: whatsapp-message-history-events-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Meta Graph API Application Connected Client Businesses API from WhatsApp — 1 operation(s) for meta graph api application connected client businesses.
  name: WhatsApp Meta Graph API Application Connected Client Businesses API
  phrasing_intents:
  - id: getGroupInfo
    intent: Get a WhatsApp group's info
    question: How do I see the subject, description and members of one WhatsApp group?
  - id: deleteGroup
    intent: Delete a WhatsApp group and remove everyone
    question: How do I remove a WhatsApp group and all its participants?
  - id: updateGroupSettings
    intent: Rename, redescribe or change a WhatsApp group's photo
    question: How do I rename a WhatsApp group chat?
  phrasing_ops: 3
  slug: whatsapp-meta-graph-api-application-connected-client-businesses-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for retrieving WhatsApp Business Account migration intent details
  name: WhatsApp Migration Intent API
  phrasing_intents:
  - id: getMigrationIntentDetails
    intent: Check a WhatsApp migration intent
    question: Has my WhatsApp Business Account migration intent finished?
  phrasing_ops: 1
  slug: whatsapp-migration-intent-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing Multi-Partner MM Lite onboarding requests and business agreements
  name: WhatsApp MM Lite Onboarding API
  phrasing_intents:
  - id: onboardPartnersToMMLite
    intent: Request MM Lite onboarding for a business
    question: How does a partner ask to onboard an end business to WhatsApp Business Manager Lite?
  phrasing_ops: 1
  slug: whatsapp-mm-lite-onboarding-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing Multi-Partner Solutions that enable collaborative WhatsApp Business messaging between solution owners and partner applications.
  name: WhatsApp Multi-Partner Solutions API
  phrasing_intents:
  - id: createWhatsAppBusinessSolution
    intent: Create a Multi-Partner WhatsApp solution
    question: How do I set up a Multi-Partner Solution between an owner app and a partner app for WhatsApp?
  - id: getApplicationWhatsAppBusinessSolutions
    intent: List Multi-Partner WhatsApp solutions for an app
    question: Which Multi-Partner Solutions does my application own or partner in?
  - id: getSolutionAccessToken
    intent: Get a partner access token for a customer WABA
    question: How do I get a secure access token to a customer's WhatsApp Business Account through my solution?
  - id: acceptWhatsAppBusinessSolution
    intent: Accept a WhatsApp solution invitation as a partner
    question: How do I accept a Multi-Partner Solution invitation as the partner app?
  - id: getSolutionDetails
    intent: Get full details of a WhatsApp solution
    question: What is the current status of my Multi-Partner WhatsApp solution?
  - id: rejectSolutionDeactivationRequest
    intent: Reject a pending solution deactivation request
    question: How do I stop a solution owner from deactivating my Multi-Partner Solution?
  - id: rejectSolutionRequest
    intent: Reject a partnership or deactivation request for a solution
    question: How do I decline a partnership request for a WhatsApp solution?
  - id: sendSolutionDeactivationRequest
    intent: Request deactivation of a WhatsApp solution
    question: How do I ask to deactivate a Multi-Partner Solution that is no longer used?
  phrasing_ops: 9
  slug: whatsapp-multi-partner-solutions-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing On-Behalf-Of mobility intent operations for WhatsApp Business Accounts
  name: WhatsApp OBO Mobility Intent API
  phrasing_intents:
  - id: getOBOMobilityIntent
    intent: Get a mobility intent node
    question: What is the status of a mobility intent a business account is running?
  - id: createOBOMobilityIntent
    intent: Create a mobility intent between solution providers
    question: Can one solution provider hand over management of a business account to another?
  - id: setOBOMobilityIntent
    intent: Set an OBO mobility intent for a WABA
    question: How does a solution provider become authorized to manage a business account through OBO?
  phrasing_ops: 3
  slug: whatsapp-obo-mobility-intent-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing Official Business Account status and verification
  name: WhatsApp Official Business Account API
  phrasing_intents:
  - id: getOfficialBusinessAccountStatus
    intent: Check an Official Business Account status
    question: Has my WhatsApp Business Account been verified as an official business account?
  - id: GraphWhatsAppBusinessAccountToNumberCurrentStatusOfficialBusinessAccountPost
    intent: Apply for an Official Business Account
    question: How do I apply for WhatsApp official business account verification for my phone number?
  phrasing_ops: 2
  slug: whatsapp-official-business-account-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for retrieving WhatsApp Business Accounts owned by a business
  name: WhatsApp Owned WhatsApp Business Accounts API
  phrasing_intents:
  - id: getOwnedWhatsAppBusinessAccounts
    intent: List WhatsApp Business Accounts a business owns
    question: Which WhatsApp Business Accounts does my business own?
  phrasing_ops: 1
  slug: whatsapp-owned-whatsapp-business-accounts-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Participants API from WhatsApp — 1 operation(s) for participants.
  name: WhatsApp Participants API
  phrasing_intents:
  - id: addGroupParticipants
    intent: Add members to a WhatsApp group
    question: How do I add WhatsApp users to a group chat?
  - id: removeGroupParticipants
    intent: Remove members from a WhatsApp group
    question: How do I remove users from a WhatsApp group?
  phrasing_ops: 2
  slug: whatsapp-participants-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing WhatsApp Business phone number registration and deregistration
  name: WhatsApp Phone Number Management API
  phrasing_intents:
  - id: deregisterPhoneNumber
    intent: Deregister a WhatsApp Business phone number
    question: How do I remove a WhatsApp Business phone number from the Facebook Hosted System?
  - id: getWhatsAppBusinessAccountPhoneNumbers
    intent: List phone numbers on a WhatsApp Business Account
    question: Which phone numbers are registered to my WhatsApp Business Account?
  - id: createWhatsAppBusinessAccountPhoneNumber
    intent: Register a new phone number with a WhatsApp Business Account
    question: How do I add a new phone number to my WhatsApp Business Account?
  phrasing_ops: 3
  slug: whatsapp-phone-number-management-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for registering and managing WhatsApp Business phone numbers
  name: WhatsApp Phone Number Registration API
  phrasing_intents:
  - id: registerWhatsAppBusinessPhoneNumber
    intent: Register a WhatsApp Business phone number
    question: How do I activate messaging for a new WhatsApp Business phone number?
  phrasing_ops: 1
  slug: whatsapp-phone-number-registration-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for WhatsApp Business phone number verification process
  name: WhatsApp Phone Number Verification API
  phrasing_intents:
  - id: requestVerificationCode
    intent: Request a verification code for a number
    question: How do I get a verification code for my WhatsApp Business phone number?
  - id: verifyPhoneNumberCode
    intent: Submit a verification code for a number
    question: How do I verify the code I got for a WhatsApp number?
  phrasing_ops: 2
  slug: whatsapp-phone-number-verification-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing partner businesses associated with pre-verified phone numbers
  name: WhatsApp Pre-Verified Phone Number Partners API
  phrasing_intents:
  - id: getPreVerifiedPhoneNumberPartners
    intent: List businesses with access to a pre-verified number
    question: Which partner businesses have been granted access to one of our pre-verified WhatsApp numbers?
  phrasing_ops: 1
  slug: whatsapp-pre-verified-phone-number-partners-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for sharing pre-verified phone numbers between business entities
  name: WhatsApp Pre-Verified Phone Number Sharing API
  phrasing_intents:
  - id: sharePreVerifiedPhoneNumber
    intent: Share a pre-verified phone number with a partner
    question: How do I let another business send WhatsApp messages from my pre-verified number?
  phrasing_ops: 1
  slug: whatsapp-pre-verified-phone-number-sharing-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing pre-verified phone numbers for WhatsApp Business messaging
  name: WhatsApp Pre-Verified Phone Numbers API
  phrasing_intents:
  - id: getPreVerifiedPhoneNumbers
    intent: List pre-verified phone numbers
    question: Which pre-verified phone numbers are available for WhatsApp Business messaging?
  - id: getPreVerifiedPhoneNumberDetails
    intent: Get a pre-verified number's details
    question: Is a particular pre-verified number valid, and what is its formatted display number?
  - id: deletePreVerifiedPhoneNumber
    intent: Delete a pre-verified phone number
    question: How do I remove a pre-verified number I no longer need?
  - id: requestPreVerifiedPhoneNumberCode
    intent: Request a verification code for a number
    question: How do I get a verification code sent by SMS or voice call to a pre-verified number?
  - id: verifyPreVerifiedPhoneNumberCode
    intent: Verify a phone number's code
    question: How do I finish verifying a pre-verified number with the code I received?
  phrasing_ops: 5
  slug: whatsapp-pre-verified-phone-numbers-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for listing and creating WhatsApp Business message QR codes
  name: WhatsApp QR Code Collection API
  phrasing_intents:
  - id: listAllQrCodes
    intent: List QR codes for a phone number
    question: Which message QR codes have been generated for my WhatsApp Business Account number?
  - id: createOrUpdateQrCode
    intent: Create or update a message QR code
    question: How do I generate a new message QR code for my WhatsApp number?
  phrasing_ops: 2
  slug: whatsapp-qr-code-collection-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing WhatsApp Business Account schedules and scheduling configurations
  name: WhatsApp Schedule Management API
  phrasing_intents:
  - id: getWhatsAppBusinessAccountSchedules
    intent: List schedules on a WhatsApp Business Account
    question: What business hours and automatic response schedules exist on my WhatsApp Business Account?
  - id: createWhatsAppBusinessAccountSchedule
    intent: Create a schedule on a WhatsApp Business Account
    question: How do I set business hours so automated responses only run during opening times on WhatsApp?
  phrasing_ops: 2
  slug: whatsapp-schedule-management-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Send Flow API from WhatsApp — 1 operation(s) for send flow.
  name: WhatsApp Send Flow API
  phrasing_intents:
  - id: createAuthenticationTemplateWOtpCopyCodeButton
    intent: Create an OTP copy code authentication template
    question: How do I create a WhatsApp authentication template with an OTP copy code button?
  phrasing_ops: 1
  slug: whatsapp-send-flow-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Settings API from WhatsApp — 1 operation(s) for settings.
  name: WhatsApp Settings API
  phrasing_intents:
  - id: getPhoneNumberSettings
    intent: Get a phone number's settings
    question: What calling settings are on my WhatsApp Business number?
  - id: updatePhoneNumberSettings
    intent: Update a phone number's settings
    question: How do I change the calling settings on my WhatsApp Business number?
  phrasing_ops: 2
  slug: whatsapp-settings-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Setup Endpoint Encryption API from WhatsApp — 1 operation(s) for setup endpoint encryption.
  name: WhatsApp Setup Endpoint Encryption API
  phrasing_intents:
  - id: getBusinessEncryptionPublicKey
    intent: Get a phone number's business encryption public key
    question: What business encryption public key is configured for my WhatsApp phone number?
  phrasing_ops: 1
  slug: whatsapp-setup-endpoint-encryption-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing Multi-Partner Solution migration processes
  name: WhatsApp Solution Migration API
  phrasing_intents:
  - id: setSolutionMigrationIntent
    intent: Set a migration intent for a WhatsApp solution
    question: How do I start the migration of a WhatsApp Business Account to a new solution?
  phrasing_ops: 1
  slug: whatsapp-solution-migration-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Templates API from WhatsApp — 2 operation(s) for templates.
  name: WhatsApp Templates API
  phrasing_intents:
  - id: getTemplateByIdDefaultFields
    intent: Get a WhatsApp message template
    question: How do I look up a WhatsApp message template by its ID?
  - id: editTemplate
    intent: Edit a WhatsApp message template
    question: Can I change the text of a WhatsApp message template after it's created?
  - id: getTemplateByNameDefaultFields
    intent: Find a WhatsApp message template by name
    question: How do I find a WhatsApp template by its name?
  - id: deleteTemplateByName
    intent: Delete a WhatsApp message template by name
    question: How do I delete a WhatsApp message template by its name?
  phrasing_ops: 4
  slug: whatsapp-templates-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Update Flow API from WhatsApp — 4 operation(s) for update flow.
  name: WhatsApp Update Flow API
  phrasing_intents:
  - id: updateFlowMetadata
    intent: Update a WhatsApp Flow's metadata
    question: Can I rename a WhatsApp Flow or change its categories?
  - id: deleteFlow
    intent: Delete a draft WhatsApp Flow
    question: Can I delete a WhatsApp Flow that is still in draft?
  - id: listAssetsGetFlowJsonUrl
    intent: Get the JSON file URL of a WhatsApp Flow
    question: Where do I download the JSON file for a WhatsApp Flow?
  - id: updateFlowJson
    intent: Upload a flow JSON file to a WhatsApp Flow
    question: How do I upload the flow content JSON to a WhatsApp Flow?
  - id: publishFlow
    intent: Publish a WhatsApp Flow
    question: How do I publish a WhatsApp Flow so it can be used?
  - id: deprecateFlow
    intent: Deprecate a published WhatsApp Flow
    question: How do I stop people from sending a WhatsApp Flow?
  phrasing_ops: 6
  slug: whatsapp-update-flow-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing WhatsApp Business Account webhook subscriptions
  name: WhatsApp Webhook Subscriptions API
  phrasing_intents:
  - id: getAllSubscriptionsForAWaba
    intent: List apps subscribed to a WABA's webhooks
    question: Which apps are currently subscribed to receive webhooks for my WhatsApp Business Account?
  - id: subscribeToWabaWebhooks
    intent: Subscribe an app to a WABA's webhooks
    question: How do I start getting webhook notifications for a WhatsApp Business Account?
  - id: unsubscribeFromWabaWebhooks
    intent: Unsubscribe an app from a WABA's webhooks
    question: How do I stop my app from getting webhook notifications for a WhatsApp Business Account?
  phrasing_ops: 3
  slug: whatsapp-webhook-subscriptions-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing WhatsApp Account Number details and configuration
  name: WhatsApp WhatsApp Account Numbers API
  phrasing_intents:
  - id: getWhatsAppAccountNumberDetails
    intent: Get a WhatsApp account number's details
    question: What is the current status and quality rating of my WhatsApp account number?
  phrasing_ops: 1
  slug: whatsapp-whatsapp-account-numbers-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for retrieving WhatsApp Business Account activity logs and audit trails
  name: WhatsApp WhatsApp Business Account Activities API
  phrasing_intents:
  - id: getWhatsAppBusinessAccountActivities
    intent: List WhatsApp business account activity log
    question: Who changed my WhatsApp Business Account settings and when?
  phrasing_ops: 1
  slug: whatsapp-whatsapp-business-account-activities-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing WhatsApp Business Account details and configuration
  name: WhatsApp WhatsApp Business Account API
  phrasing_intents:
  - id: getWhatsAppBusinessAccountDetails
    intent: Get a WhatsApp Business Account's details
    question: What is the name, timezone and status of my WhatsApp Business Account?
  - id: updateWhatsAppBusinessAccount
    intent: Update a WhatsApp Business Account
    question: How do I rename my WhatsApp Business Account?
  phrasing_ops: 2
  slug: whatsapp-whatsapp-business-account-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing WhatsApp Business Account on-behalf requests and business relationships
  name: WhatsApp WhatsApp Business Account On-Behalf Requests API
  phrasing_intents:
  - id: getInProgressOnBehalfRequests
    intent: List pending on-behalf requests I sent
    question: Which businesses have I asked to manage my WhatsApp account and haven't answered yet?
  phrasing_ops: 1
  slug: whatsapp-whatsapp-business-account-on-behalf-requests-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing user assignments and permissions for WhatsApp Business Accounts
  name: WhatsApp WhatsApp Business Account Users API
  phrasing_intents:
  - id: getAssignedUsers
    intent: List users assigned to a WhatsApp Business Account
    question: Which users have access to my WhatsApp Business Account and what permissions do they hold?
  - id: addAssignedUser
    intent: Add a user to a WhatsApp Business Account
    question: How do I give a new team member access to our WhatsApp Business Account?
  - id: removeAssignedUser
    intent: Remove a user from a WhatsApp Business Account
    question: How do I remove someone's access to a WhatsApp Business Account?
  phrasing_ops: 3
  slug: whatsapp-whatsapp-business-account-users-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: WhatsApp Business Platform APIs for messaging, account management, and partner integrations.
  name: WhatsApp WhatsApp Business API
  phrasing_intents:
  - id: createWhatsAppBusinessSolution
    intent: Create a WhatsApp partner solution
    question: How do I create a Multi-Partner Solution for WhatsApp Business messaging collaboration?
  - id: acceptWhatsAppBusinessSolution
    intent: Accept a WhatsApp partner solution invitation
    question: How does a partner app accept an invitation to a WhatsApp Multi-Partner Solution?
  phrasing_ops: 2
  slug: whatsapp-whatsapp-business-api-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing WhatsApp Business Bot configuration and details
  name: WhatsApp WhatsApp Business Bot API
  phrasing_intents:
  - id: getWhatsAppBusinessBotDetails
    intent: Get a WhatsApp Business Bot's configuration
    question: What prompts and commands does my WhatsApp Business Bot have?
  phrasing_ops: 1
  slug: whatsapp-whatsapp-business-bot-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing WhatsApp Business Profile information and settings
  name: WhatsApp WhatsApp Business Profile API
  phrasing_intents:
  - id: getWhatsAppBusinessProfile
    intent: Get a WhatsApp business profile
    question: What about section and contact details are saved on my WhatsApp Business profile?
  - id: updateWhatsAppBusinessProfileInformation
    intent: Update a WhatsApp business profile
    question: Can I change the WhatsApp profile description or contact email?
  phrasing_ops: 2
  slug: whatsapp-whatsapp-business-profile-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: APIs for managing WhatsApp Business Profile details and configuration
  name: WhatsApp WhatsApp Business Profiles API
  phrasing_intents:
  - id: getWhatsAppBusinessProfileDetails
    intent: Get WhatsApp business profile details
    question: What contact details and business information are in my WhatsApp business profile?
  - id: updateWhatsAppBusinessProfile
    intent: Update a WhatsApp business profile
    question: Can I change the business description or email on my WhatsApp business profile?
  phrasing_ops: 2
  slug: whatsapp-whatsapp-business-profiles-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: Operations for managing WhatsApp Business Multi-Partner Solutions including lifecycle management, status transitions, and partnership workflows.
  name: WhatsApp WhatsApp Business Solution Management API
  phrasing_intents:
  - id: acceptWhatsAppBusinessSolutionDeactivationRequest
    intent: Accept a partner's solution deactivation request
    question: Can I accept a deactivation request from another partner on my solution?
  phrasing_ops: 1
  slug: whatsapp-whatsapp-business-solution-management-api
- baseURL: https://graph.facebook.com
  baseurl_source: declared
  description: The Whats App API from WhatsApp — 1 operation(s) for whats app.
  name: WhatsApp Whats App API
  phrasing_intents:
  - id: postWhatsappWebhooks
    intent: Receive incoming WhatsApp messages
    question: How does my app get incoming WhatsApp messages?
  phrasing_ops: 1
  slug: whatsapp-whats-app-api
arazzos:
- description: Create a click-to-chat QR code and read back its deep link and image URLs.
  name: WhatsApp Create and Retrieve QR Code
  slug: whatsapp-create-qr-code-workflow
- description: Create a new message template and send it once it is available.
  name: WhatsApp Create Template then Send
  slug: whatsapp-create-template-then-send-workflow
- description: Create a flow, upload its JSON, publish it, and send it as an interactive flow message.
  name: WhatsApp Build, Publish, and Send a Flow
  slug: whatsapp-publish-flow-and-send-workflow
- description: Request a verification code, verify it, then register the phone number.
  name: WhatsApp Verify and Register Phone Number
  slug: whatsapp-register-phone-number-workflow
- description: Send a text message and then apply an emoji reaction to that same message.
  name: WhatsApp Send Message then React to It
  slug: whatsapp-send-and-react-workflow
- description: Confirm the sending number is verified, then send an interactive reply-button message.
  name: WhatsApp Check Number then Send Interactive Buttons
  slug: whatsapp-send-interactive-buttons-workflow
- description: Read the business profile to confirm the sender, then send a location pin.
  name: WhatsApp Confirm Profile then Send Location
  slug: whatsapp-send-location-message-workflow
- description: Look up an approved message template by name and send it to a recipient.
  name: WhatsApp Find Approved Template and Send
  slug: whatsapp-send-template-message-workflow
- description: Send a text reply and mark the customer's inbound message as read.
  name: WhatsApp Send Text and Mark Inbound Read
  slug: whatsapp-send-text-and-mark-read-workflow
- description: Confirm the WABA is active, subscribe the app to webhooks, then list subscriptions.
  name: WhatsApp Subscribe App to WABA Webhooks
  slug: whatsapp-subscribe-webhooks-workflow
- description: Read the current business profile, then apply updates to it.
  name: WhatsApp Read and Update Business Profile
  slug: whatsapp-update-business-profile-workflow
- description: Locate a template by name and edit its body, when it is in an editable state.
  name: WhatsApp Find and Update Message Template
  slug: whatsapp-update-template-workflow
- description: Upload a document file and send it to a recipient with a display filename.
  name: WhatsApp Upload and Send Document
  slug: whatsapp-upload-media-send-document-workflow
- description: Upload an image to WhatsApp servers and send it to a recipient by media ID.
  name: WhatsApp Upload Media and Send Image Message
  slug: whatsapp-upload-media-send-image-workflow
artifact_total: 305
asyncapis:
- description: 'WhatsApp Business Platform webhooks deliver real-time notifications for incoming messages, message status updates, template status changes, account updates, phone number quality changes, and security '
  name: WhatsApp Webhooks
  slug: whatsapp-webhooks-asyncapi
collections:
- collection_type: postman
  name: WhatsApp Business Management API
  slug: postman-whatsapp-business-management-api
- collection_type: postman
  name: WhatsApp Cloud API
  slug: postman-whatsapp-cloud-api
- collection_type: postman
  name: WhatsApp Flows API
  slug: postman-whatsapp-flows-api
- collection_type: open
  name: WhatsApp Business Management Analytics API
  slug: open-whatsapp-analytics-api
- collection_type: open
  name: WhatsApp Business Management Analytics Assets API
  slug: open-whatsapp-assets-api
- collection_type: open
  name: WhatsApp Business Management Analytics Assigned Users API
  slug: open-whatsapp-assigned-users-api
- collection_type: open
  name: WhatsApp Business Management Analytics Business Accounts API
  slug: open-whatsapp-business-accounts-api
- collection_type: open
  name: WhatsApp Business Management API
  slug: open-whatsapp-business-management-api
- collection_type: open
  name: WhatsApp Business Management Analytics Business Profile API
  slug: open-whatsapp-business-profile-api
- collection_type: open
  name: WhatsApp Cloud API
  slug: open-whatsapp-cloud-api
- collection_type: open
  name: WhatsApp Business Management Analytics Flows API
  slug: open-whatsapp-flows-api
- collection_type: open
  name: WhatsApp Business Management Analytics Lifecycle API
  slug: open-whatsapp-lifecycle-api
- collection_type: open
  name: WhatsApp Business Management Analytics Media API
  slug: open-whatsapp-media-api
- collection_type: open
  name: WhatsApp Business Management Analytics Message Templates API
  slug: open-whatsapp-message-templates-api
- collection_type: open
  name: WhatsApp Business Management Analytics Messages API
  slug: open-whatsapp-messages-api
- collection_type: open
  name: WhatsApp Business Management Analytics Phone Numbers API
  slug: open-whatsapp-phone-numbers-api
- collection_type: open
  name: WhatsApp Business Management Analytics Product Catalogs API
  slug: open-whatsapp-product-catalogs-api
- collection_type: open
  name: WhatsApp Business Management Analytics QR Codes API
  slug: open-whatsapp-qr-codes-api
- collection_type: open
  name: WhatsApp Business Management Analytics Registration API
  slug: open-whatsapp-registration-api
- collection_type: open
  name: WhatsApp Business Management Analytics Subscribed Apps API
  slug: open-whatsapp-subscribed-apps-api
- collection_type: open
  name: WhatsApp Business Management Analytics Two-Step Verification API
  slug: open-whatsapp-two-step-verification-api
common:
- group: operate
  href: https://artifacts.apis.io/whatsapp/rate-limits/whatsapp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whatsapp-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/rules/whatsapp-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/whatsapp-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/rules/whatsapp-rules.yml
  title: ''
  type: Spectral
  url: rules/whatsapp-rules.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/rules/whatsapp-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/whatsapp-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/rules/whatsapp-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/whatsapp-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/vocabulary/whatsapp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whatsapp-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/whatsapp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/asyncapi/whatsapp-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/whatsapp-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/data-model/whatsapp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whatsapp-data-model.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/components/whatsapp-components.yml
  title: ''
  type: Components
  url: components/whatsapp-components.yml
- group: operate
  href: https://artifacts.apis.io/whatsapp/changelog/whatsapp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/whatsapp-changelog.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/conventions/whatsapp-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/whatsapp-conventions.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/conventions/whatsapp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/whatsapp-conventions.yml
- group: auth
  href: https://artifacts.apis.io/whatsapp/scopes/whatsapp-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/whatsapp-scopes.yml
- group: operate
  href: https://artifacts.apis.io/whatsapp/lifecycle/whatsapp-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/whatsapp-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/lifecycle/whatsapp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/whatsapp-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/errors/whatsapp-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/whatsapp-error-codes.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/errors/whatsapp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whatsapp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/conformance/whatsapp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whatsapp-conformance.yml
- group: other
  href: https://artifacts.apis.io/whatsapp/overlays/whatsapp-analytics-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/whatsapp-analytics-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/whatsapp/llms/whatsapp-reference-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whatsapp-reference-llms.txt
- group: build
  href: https://artifacts.apis.io/whatsapp/mcp/whatsapp-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/whatsapp-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/whatsapp/mcp/whatsapp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/whatsapp-mcp.yml
- group: auth
  href: https://artifacts.apis.io/whatsapp/well-known/whatsapp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/whatsapp-security.txt
- group: agent
  href: https://artifacts.apis.io/whatsapp/well-known/whatsapp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whatsapp-well-known.yml
- group: other
  href: https://artifacts.apis.io/whatsapp/hosts/whatsapp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whatsapp-hosts.yml
- group: build
  href: https://artifacts.apis.io/whatsapp/integrations/whatsapp-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/whatsapp-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/whatsapp/packages/whatsapp-packages.yml
  title: ''
  type: SDKs
  url: packages/whatsapp-packages.yml
- group: build
  href: https://artifacts.apis.io/whatsapp/packages/whatsapp-packages.yml
  title: ''
  type: Packages
  url: packages/whatsapp-packages.yml
- group: auth
  href: https://artifacts.apis.io/whatsapp/security/whatsapp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/whatsapp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/whatsapp/security/whatsapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whatsapp-domain-security.yml
- group: other
  href: https://artifacts.apis.io/whatsapp/capabilities/whatsapp-capability-edges.yml
  title: WhatsApp Business Capability Map
  type: CapabilityMap
  url: capabilities/whatsapp-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/whatsapp/plans/whatsapp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whatsapp-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/whatsapp/finops/whatsapp-finops.yml
  title: ''
  type: FinOps
  url: finops/whatsapp-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.whatsapp.com/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/WhatsApp/WhatsApp-Flows-Tools/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/WhatsApp/WhatsApp-Flows-Tools/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/WhatsApp/WhatsApp-Flows-Tools/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/WhatsApp/WhatsApp-Flows-Tools/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/whatsapp/agentic-access/whatsapp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whatsapp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/whatsapp/authentication/whatsapp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whatsapp-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/whatsapp/overview
- group: design
  href: https://artifacts.apis.io/whatsapp/arazzo/whatsapp-create-qr-code-workflow.yml
  title: WhatsApp Create and Retrieve QR Code
  type: Arazzo
  url: arazzo/whatsapp-create-qr-code-workflow.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/arazzo/whatsapp-create-template-then-send-workflow.yml
  title: WhatsApp Create Template then Send
  type: Arazzo
  url: arazzo/whatsapp-create-template-then-send-workflow.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/arazzo/whatsapp-publish-flow-and-send-workflow.yml
  title: WhatsApp Build, Publish, and Send a Flow
  type: Arazzo
  url: arazzo/whatsapp-publish-flow-and-send-workflow.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/arazzo/whatsapp-register-phone-number-workflow.yml
  title: WhatsApp Verify and Register Phone Number
  type: Arazzo
  url: arazzo/whatsapp-register-phone-number-workflow.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/arazzo/whatsapp-send-and-react-workflow.yml
  title: WhatsApp Send Message then React to It
  type: Arazzo
  url: arazzo/whatsapp-send-and-react-workflow.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/arazzo/whatsapp-send-interactive-buttons-workflow.yml
  title: WhatsApp Check Number then Send Interactive Buttons
  type: Arazzo
  url: arazzo/whatsapp-send-interactive-buttons-workflow.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/arazzo/whatsapp-send-location-message-workflow.yml
  title: WhatsApp Confirm Profile then Send Location
  type: Arazzo
  url: arazzo/whatsapp-send-location-message-workflow.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/arazzo/whatsapp-send-template-message-workflow.yml
  title: WhatsApp Find Approved Template and Send
  type: Arazzo
  url: arazzo/whatsapp-send-template-message-workflow.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/arazzo/whatsapp-send-text-and-mark-read-workflow.yml
  title: WhatsApp Send Text and Mark Inbound Read
  type: Arazzo
  url: arazzo/whatsapp-send-text-and-mark-read-workflow.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/arazzo/whatsapp-subscribe-webhooks-workflow.yml
  title: WhatsApp Subscribe App to WABA Webhooks
  type: Arazzo
  url: arazzo/whatsapp-subscribe-webhooks-workflow.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/arazzo/whatsapp-update-business-profile-workflow.yml
  title: WhatsApp Read and Update Business Profile
  type: Arazzo
  url: arazzo/whatsapp-update-business-profile-workflow.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/arazzo/whatsapp-update-template-workflow.yml
  title: WhatsApp Find and Update Message Template
  type: Arazzo
  url: arazzo/whatsapp-update-template-workflow.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/arazzo/whatsapp-upload-media-send-document-workflow.yml
  title: WhatsApp Upload and Send Document
  type: Arazzo
  url: arazzo/whatsapp-upload-media-send-document-workflow.yml
- group: design
  href: https://artifacts.apis.io/whatsapp/arazzo/whatsapp-upload-media-send-image-workflow.yml
  title: WhatsApp Upload Media and Send Image Message
  type: Arazzo
  url: arazzo/whatsapp-upload-media-send-image-workflow.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.whatsapp.com/legal/business-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.whatsapp.com/legal/privacy-policy-eea
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.facebook.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started
- group: auth
  title: ''
  type: Authentication
  url: https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started
- group: other
  title: ''
  type: UseCases
  url: https://whatsappbusiness.com/products/business-platform/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.facebook.com/documentation/business-messaging/whatsapp/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://metastatus.com/
- group: company
  title: ''
  type: Blog
  url: https://whatsappbusiness.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://developers.facebook.com/support/
- group: start
  title: ''
  type: Console
  url: https://developers.facebook.com/apps/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WhatsApp
- group: operate
  title: ''
  type: Community
  url: https://whatsappbusiness.com/developers/developer-hub/
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/whatsapp-cloud-api
- group: auth
  title: ''
  type: Security
  url: https://www.whatsapp.com/security/WhatsApp-Security-Whitepaper.pdf
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/meta/whatsapp-business-platform/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://whatsappbusiness.com/products/platform-pricing/
- group: design
  href: https://artifacts.apis.io/whatsapp/json-ld/whatsapp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/whatsapp-context.jsonld
- group: docs
  href: https://artifacts.apis.io/whatsapp/json-schema/whatsapp-webhook-payload-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/whatsapp-webhook-payload-schema.json
- group: build
  title: ''
  type: Node.js SDK
  url: https://github.com/WhatsApp/WhatsApp-Nodejs-SDK
- group: build
  title: ''
  type: ApiExamples
  url: https://github.com/fbsamples/whatsapp-api-examples
- group: other
  title: ''
  type: Business Messaging Policy
  url: https://whatsappbusiness.com/policy/
- group: commercial
  title: ''
  type: Meta Terms
  url: https://www.facebook.com/legal/Meta-Terms-for-WhatsApp-Business-Platform
- group: operate
  title: ''
  type: FAQ
  url: https://whatsappbusiness.com/resources/faq/
- group: start
  title: ''
  type: Sandbox
  url: https://whatsappbusiness.com/developers/developer-hub/
- group: design
  title: ''
  type: Versioning
  url: https://developers.facebook.com/docs/graph-api/guides/versioning
- group: operate
  title: ''
  type: RateLimits
  url: https://developers.facebook.com/documentation/business-messaging/whatsapp/about-the-platform#throughput
- group: design
  title: ''
  type: ErrorCodes
  url: https://developers.facebook.com/documentation/business-messaging/whatsapp/support/error-codes
- group: docs
  title: ''
  type: Documentation
  url: https://developers.facebook.com/documentation/business-messaging/whatsapp/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developers.facebook.com/documentation/business-messaging/whatsapp/reference/whatsapp-business-phone-number/message-api
- group: start
  title: ''
  type: SignUp
  url: https://developers.facebook.com/products/whatsapp/onboard/direct
- group: operate
  title: ''
  type: HelpCenter
  url: https://faq.whatsapp.com/
- group: operate
  title: ''
  type: Forum
  url: https://developers.facebook.com/community
- group: operate
  title: ''
  type: RateLimits
  url: https://developers.facebook.com/documentation/business-messaging/whatsapp/messaging-limits
- group: operate
  title: ''
  type: StatusPage
  url: https://developers.facebook.com/documentation/business-messaging/whatsapp/support/api-status-page
- group: auth
  title: ''
  type: SecurityAdvisories
  url: https://www.whatsapp.com/security/advisories
- group: auth
  title: ''
  type: TrustAndSafety
  url: https://whatsappbusiness.com/trust-and-safety/
- group: company
  title: ''
  type: Blog
  url: https://blog.whatsapp.com/
- group: commercial
  title: ''
  type: Legal
  url: https://www.whatsapp.com/legal/
- group: company
  title: ''
  type: Website
  url: https://whatsappbusiness.com/
- group: operate
  title: ''
  type: Support
  url: https://developers.facebook.com/documentation/business-messaging/whatsapp/support
- group: other
  href: https://artifacts.apis.io/whatsapp/privacy/whatsapp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/whatsapp-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/whatsapp/deprecation/whatsapp-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/whatsapp-deprecation-policy.yml
- group: commercial
  href: https://artifacts.apis.io/whatsapp/data-license/whatsapp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/whatsapp-data-license.yml
created: '2024-01-15'
description: 'WhatsApp, owned by Meta Platforms, is a free, end-to-end encrypted messaging and calling app used by more than two billion people. For developers it offers the WhatsApp Business Platform: the Cloud API (hosted on Meta''s Graph API at graph.facebook.com) for sending and receiving messages, media, interactive and template messages, plus the Business Management API, WhatsApp Flows, webhooks, and per-conversation pricing. The self-hosted On-Premises API was sunset on October 23, 2025.'
examples:
- key_count: 1
  name: WhatsApp Business Management Api Conversation Analytics Example
  slug: whatsapp-business-management-api-conversation-analytics-example
- key_count: 5
  name: WhatsApp Business Management Api Create Template Request Example
  slug: whatsapp-business-management-api-create-template-request-example
- key_count: 3
  name: WhatsApp Business Management Api Cursor Paging Example
  slug: whatsapp-business-management-api-cursor-paging-example
- key_count: 8
  name: WhatsApp Business Management Api Message Template Example
  slug: whatsapp-business-management-api-message-template-example
- key_count: 10
  name: WhatsApp Business Management Api Phone Number Example
  slug: whatsapp-business-management-api-phone-number-example
- key_count: 1
  name: WhatsApp Business Management Api Success Response Example
  slug: whatsapp-business-management-api-success-response-example
- key_count: 1
  name: WhatsApp Business Management Api Template Analytics Example
  slug: whatsapp-business-management-api-template-analytics-example
- key_count: 8
  name: WhatsApp Business Management Api Template Button Example
  slug: whatsapp-business-management-api-template-button-example
- key_count: 7
  name: WhatsApp Business Management Api Template Component Definition Example
  slug: whatsapp-business-management-api-template-component-definition-example
- key_count: 10
  name: WhatsApp Business Management Api Whats App Business Account Example
  slug: whatsapp-business-management-api-whats-app-business-account-example
- key_count: 2
  name: WhatsApp Cloud Api Audio Object Example
  slug: whatsapp-cloud-api-audio-object-example
- key_count: 7
  name: WhatsApp Cloud Api Contact Object Example
  slug: whatsapp-cloud-api-contact-object-example
- key_count: 4
  name: WhatsApp Cloud Api Document Object Example
  slug: whatsapp-cloud-api-document-object-example
- key_count: 5
  name: WhatsApp Cloud Api Interactive Message Example
  slug: whatsapp-cloud-api-interactive-message-example
- key_count: 2
  name: WhatsApp Cloud Api List Section Example
  slug: whatsapp-cloud-api-list-section-example
- key_count: 4
  name: WhatsApp Cloud Api Location Message Example
  slug: whatsapp-cloud-api-location-message-example
- key_count: 3
  name: WhatsApp Cloud Api Media Object Example
  slug: whatsapp-cloud-api-media-object-example
- key_count: 2
  name: WhatsApp Cloud Api Reaction Message Example
  slug: whatsapp-cloud-api-reaction-message-example
- key_count: 10
  name: WhatsApp Cloud Api Send Message Request Example
  slug: whatsapp-cloud-api-send-message-request-example
- key_count: 3
  name: WhatsApp Cloud Api Send Message Response Example
  slug: whatsapp-cloud-api-send-message-response-example
- key_count: 2
  name: WhatsApp Cloud Api Sticker Object Example
  slug: whatsapp-cloud-api-sticker-object-example
- key_count: 4
  name: WhatsApp Cloud Api Template Component Example
  slug: whatsapp-cloud-api-template-component-example
- key_count: 3
  name: WhatsApp Cloud Api Template Message Example
  slug: whatsapp-cloud-api-template-message-example
- key_count: 10
  name: WhatsApp Cloud Api Template Parameter Example
  slug: whatsapp-cloud-api-template-parameter-example
- key_count: 2
  name: WhatsApp Cloud Api Text Message Example
  slug: whatsapp-cloud-api-text-message-example
- key_count: 4
  name: WhatsApp Flow Json Example
  slug: whatsapp-flow-json-example
- key_count: 4
  name: WhatsApp Flows Api Create Flow Request Example
  slug: whatsapp-flows-api-create-flow-request-example
- key_count: 2
  name: WhatsApp Flows Api Cursor Paging Example
  slug: whatsapp-flows-api-cursor-paging-example
- key_count: 10
  name: WhatsApp Flows Api Flow Example
  slug: whatsapp-flows-api-flow-example
- key_count: 8
  name: WhatsApp Flows Api Flow Validation Error Example
  slug: whatsapp-flows-api-flow-validation-error-example
- key_count: 1
  name: WhatsApp Flows Api Success Response Example
  slug: whatsapp-flows-api-success-response-example
- key_count: 4
  name: WhatsApp Flows Api Update Flow Request Example
  slug: whatsapp-flows-api-update-flow-request-example
- key_count: 10
  name: WhatsApp Message Example
  slug: whatsapp-message-example
- key_count: 5
  name: WhatsApp Message Template Example
  slug: whatsapp-message-template-example
- key_count: 2
  name: WhatsApp Webhook Payload Example
  slug: whatsapp-webhook-payload-example
finops:
- has_sources: true
  method: derived
  name: WhatsApp Finops
  primary_unit: 1m tokens
  service_category: ''
  slug: whatsapp-finops
  template: false
image: /assets/icons/whatsapp.png
json_schemas:
- name: AddPhoneNumbersRequest
  property_count: 1
  slug: whatsapp-add-phone-numbers-request
- name: AddPhoneNumbersResponse
  property_count: 1
  slug: whatsapp-add-phone-numbers-response
- name: BusinessComplianceInfo
  property_count: 8
  slug: whatsapp-business-compliance-info
- name: BusinessComplianceInfoUpdateRequest
  property_count: 7
  slug: whatsapp-business-compliance-info-update-request
- name: ConversationAnalytics
  property_count: 1
  slug: whatsapp-business-management-api-conversation-analytics
- name: CreateTemplateRequest
  property_count: 5
  slug: whatsapp-business-management-api-create-template-request
- name: CursorPaging
  property_count: 3
  slug: whatsapp-business-management-api-cursor-paging
- name: MessageTemplate
  property_count: 8
  slug: whatsapp-business-management-api-message-template
- name: PhoneNumber
  property_count: 11
  slug: whatsapp-business-management-api-phone-number
- name: SuccessResponse
  property_count: 1
  slug: whatsapp-business-management-api-success-response
- name: TemplateAnalytics
  property_count: 1
  slug: whatsapp-business-management-api-template-analytics
- name: TemplateButton
  property_count: 8
  slug: whatsapp-business-management-api-template-button
- name: TemplateComponentDefinition
  property_count: 7
  slug: whatsapp-business-management-api-template-component-definition
- name: WhatsAppBusinessAccount
  property_count: 11
  slug: whatsapp-business-management-api-whats-app-business-account
- name: CallPermissionCheckResponsePayload
  property_count: 3
  slug: whatsapp-call-permission-check-response-payload
- name: CallRequestPayload
  property_count: 5
  slug: whatsapp-call-request-payload
- name: CallingSettingsRequest
  property_count: 1
  slug: whatsapp-calling-settings-request
- name: AudioObject
  property_count: 2
  slug: whatsapp-cloud-api-audio-object
- name: ContactObject
  property_count: 7
  slug: whatsapp-cloud-api-contact-object
- name: DocumentObject
  property_count: 4
  slug: whatsapp-cloud-api-document-object
- name: InteractiveMessage
  property_count: 5
  slug: whatsapp-cloud-api-interactive-message
- name: ListSection
  property_count: 2
  slug: whatsapp-cloud-api-list-section
- name: LocationMessage
  property_count: 4
  slug: whatsapp-cloud-api-location-message
- name: MediaObject
  property_count: 3
  slug: whatsapp-cloud-api-media-object
- name: ReactionMessage
  property_count: 2
  slug: whatsapp-cloud-api-reaction-message
- name: SendMessageRequest
  property_count: 19
  slug: whatsapp-cloud-api-send-message-request
- name: SendMessageResponse
  property_count: 3
  slug: whatsapp-cloud-api-send-message-response
- name: StickerObject
  property_count: 2
  slug: whatsapp-cloud-api-sticker-object
- name: TemplateComponent
  property_count: 4
  slug: whatsapp-cloud-api-template-component
- name: TemplateMessage
  property_count: 3
  slug: whatsapp-cloud-api-template-message
- name: TemplateParameter
  property_count: 10
  slug: whatsapp-cloud-api-template-parameter
- name: TextMessage
  property_count: 2
  slug: whatsapp-cloud-api-text-message
- name: ConnectedClientBusinessesResponse
  property_count: 2
  slug: whatsapp-connected-client-businesses-response
- name: ConversationalAutomationRequest
  property_count: 3
  slug: whatsapp-conversational-automation-request
- name: ConversationalAutomationResponse
  property_count: 1
  slug: whatsapp-conversational-automation-response
- name: CreateQrCodeRequest
  property_count: 2
  slug: whatsapp-create-qr-code-request
- name: DeleteQrCodeResponse
  property_count: 1
  slug: whatsapp-delete-qr-code-response
- name: DeregisterResponse
  property_count: 1
  slug: whatsapp-deregister-response
- name: EncryptedMessageRequest
  property_count: 2
  slug: whatsapp-encrypted-message-request
- name: EncryptedMessageResponse
  property_count: 1
  slug: whatsapp-encrypted-message-response
- name: Error
  property_count: 4
  slug: whatsapp-error
- name: WhatsApp Flow JSON
  property_count: 4
  slug: whatsapp-flow-json
- name: CreateFlowRequest
  property_count: 4
  slug: whatsapp-flows-api-create-flow-request
- name: CursorPaging
  property_count: 2
  slug: whatsapp-flows-api-cursor-paging
- name: Flow
  property_count: 10
  slug: whatsapp-flows-api-flow
- name: FlowValidationError
  property_count: 8
  slug: whatsapp-flows-api-flow-validation-error
- name: SuccessResponse
  property_count: 1
  slug: whatsapp-flows-api-success-response
- name: UpdateFlowRequest
  property_count: 4
  slug: whatsapp-flows-api-update-flow-request
- name: GroupInfo
  property_count: 9
  slug: whatsapp-group-info
- name: MarketingMessageRequestPayload
  property_count: 7
  slug: whatsapp-marketing-message-request-payload
- name: MarketingMessageResponsePayload
  property_count: 3
  slug: whatsapp-marketing-message-response-payload
- name: MessageHistoryEventsResponse
  property_count: 2
  slug: whatsapp-message-history-events-response
- name: MessageHistoryResponse
  property_count: 2
  slug: whatsapp-message-history-response
- name: WhatsApp Message
  property_count: 17
  slug: whatsapp-message
- name: WhatsApp Message Template
  property_count: 5
  slug: whatsapp-message-template
- name: MMLiteOnboardingRequest
  property_count: 1
  slug: whatsapp-mmlite-onboarding-request
- name: OfficialBusinessAccountStatus
  property_count: 3
  slug: whatsapp-official-business-account-status
- name: OfficialBusinessAccountUpdateRequest
  property_count: 6
  slug: whatsapp-official-business-account-update-request
- name: OfficialBusinessAccountUpdateResponse
  property_count: 4
  slug: whatsapp-official-business-account-update-response
- name: PagingInfo
  property_count: 3
  slug: whatsapp-paging-info
- name: PayloadEncryptionSettingsRequest
  property_count: 1
  slug: whatsapp-payload-encryption-settings-request
- name: PhoneNumberCreateRequest
  property_count: 5
  slug: whatsapp-phone-number-create-request
- name: PhoneNumberCreateResponse
  property_count: 1
  slug: whatsapp-phone-number-create-response
- name: PhoneNumberInfo
  property_count: 6
  slug: whatsapp-phone-number-info
- name: PhoneNumberSettingsResponse
  property_count: 3
  slug: whatsapp-phone-number-settings-response
- name: PreVerifiedPhoneNumberShareRequest
  property_count: 2
  slug: whatsapp-pre-verified-phone-number-share-request
- name: PreVerifiedPhoneNumberShareResponse
  property_count: 1
  slug: whatsapp-pre-verified-phone-number-share-response
- name: PreVerifiedPhoneNumberValidation
  property_count: 5
  slug: whatsapp-pre-verified-phone-number-validation
- name: PreVerifiedPhoneNumbersResponse
  property_count: 2
  slug: whatsapp-pre-verified-phone-numbers-response
- name: QrCodeList
  property_count: 2
  slug: whatsapp-qr-code-list
- name: QrCodeResponse
  property_count: 4
  slug: whatsapp-qr-code-response
- name: RequestCodeRequest
  property_count: 2
  slug: whatsapp-request-code-request
- name: RequestCodeResponse
  property_count: 1
  slug: whatsapp-request-code-response
- name: ScheduleCreateRequest
  property_count: 9
  slug: whatsapp-schedule-create-request
- name: ScheduleCreateResponse
  property_count: 1
  slug: whatsapp-schedule-create-response
- name: SetSolutionMigrationIntentRequest
  property_count: 5
  slug: whatsapp-set-solution-migration-intent-request
- name: SetSolutionMigrationIntentResponse
  property_count: 4
  slug: whatsapp-set-solution-migration-intent-response
- name: SolutionRejectRequest
  property_count: 3
  slug: whatsapp-solution-reject-request
- name: SolutionRejectResponse
  property_count: 5
  slug: whatsapp-solution-reject-response
- name: StorageConfigurationSettingsRequest
  property_count: 1
  slug: whatsapp-storage-configuration-settings-request
- name: UpdateQrCodeRequest
  property_count: 2
  slug: whatsapp-update-qr-code-request
- name: UserIdentityChangeSettingsRequest
  property_count: 1
  slug: whatsapp-user-identity-change-settings-request
- name: VerifyCodeRequest
  property_count: 1
  slug: whatsapp-verify-code-request
- name: VerifyCodeResponse
  property_count: 2
  slug: whatsapp-verify-code-response
- name: WhatsApp Webhook Payload
  property_count: 2
  slug: whatsapp-webhook-payload
- name: WhatsAppAccountNumber
  property_count: 13
  slug: whatsapp-whats-app-account-number
- name: WhatsAppBusinessAccountMigrationIntent
  property_count: 2
  slug: whatsapp-whats-app-business-account-migration-intent
- name: WhatsAppBusinessAccountPhoneNumbersConnection
  property_count: 2
  slug: whatsapp-whats-app-business-account-phone-numbers-connection
- name: WhatsAppBusinessAccountSchedulesConnection
  property_count: 2
  slug: whatsapp-whats-app-business-account-schedules-connection
- name: WhatsAppBusinessAccount
  property_count: 17
  slug: whatsapp-whats-app-business-account
- name: WhatsAppBusinessEncryptionInfo
  property_count: 2
  slug: whatsapp-whats-app-business-encryption-info
- name: WhatsAppBusinessEncryptionUploadRequest
  property_count: 1
  slug: whatsapp-whats-app-business-encryption-upload-request
- name: WhatsAppBusinessEncryptionUploadResponse
  property_count: 1
  slug: whatsapp-whats-app-business-encryption-upload-response
- name: WhatsAppBusinessPhoneNumberRegistrationRequest
  property_count: 5
  slug: whatsapp-whats-app-business-phone-number-registration-request
- name: WhatsAppBusinessPhoneNumberRegistrationResponse
  property_count: 1
  slug: whatsapp-whats-app-business-phone-number-registration-response
- name: WhatsAppBusinessPreVerifiedPhoneNumberPartnersResponse
  property_count: 2
  slug: whatsapp-whats-app-business-pre-verified-phone-number-partners-response
- name: WhatsAppBusinessProfileNode
  property_count: 11
  slug: whatsapp-whats-app-business-profile-node
- name: WhatsAppBusinessSolutionAcceptRequest
  property_count: 2
  slug: whatsapp-whats-app-business-solution-accept-request
- name: WhatsAppBusinessSolutionAcceptResponse
  property_count: 5
  slug: whatsapp-whats-app-business-solution-accept-response
- name: WhatsAppBusinessSolutionCreateRequest
  property_count: 4
  slug: whatsapp-whats-app-business-solution-create-request
- name: WhatsAppBusinessSolution
  property_count: 6
  slug: whatsapp-whats-app-business-solution
json_structures:
- name: WhatsApp Business Management Api Conversation Analytics Structure
  property_count: 1
  slug: whatsapp-business-management-api-conversation-analytics-structure
- name: WhatsApp Business Management Api Create Template Request Structure
  property_count: 5
  slug: whatsapp-business-management-api-create-template-request-structure
- name: WhatsApp Business Management Api Cursor Paging Structure
  property_count: 3
  slug: whatsapp-business-management-api-cursor-paging-structure
- name: WhatsApp Business Management Api Message Template Structure
  property_count: 8
  slug: whatsapp-business-management-api-message-template-structure
- name: WhatsApp Business Management Api Phone Number Structure
  property_count: 11
  slug: whatsapp-business-management-api-phone-number-structure
- name: WhatsApp Business Management Api Success Response Structure
  property_count: 1
  slug: whatsapp-business-management-api-success-response-structure
- name: WhatsApp Business Management Api Template Analytics Structure
  property_count: 1
  slug: whatsapp-business-management-api-template-analytics-structure
- name: WhatsApp Business Management Api Template Button Structure
  property_count: 8
  slug: whatsapp-business-management-api-template-button-structure
- name: WhatsApp Business Management Api Template Component Definition Structure
  property_count: 7
  slug: whatsapp-business-management-api-template-component-definition-structure
- name: WhatsApp Business Management Api Whats App Business Account Structure
  property_count: 11
  slug: whatsapp-business-management-api-whats-app-business-account-structure
- name: WhatsApp Cloud Api Audio Object Structure
  property_count: 2
  slug: whatsapp-cloud-api-audio-object-structure
- name: WhatsApp Cloud Api Contact Object Structure
  property_count: 7
  slug: whatsapp-cloud-api-contact-object-structure
- name: WhatsApp Cloud Api Document Object Structure
  property_count: 4
  slug: whatsapp-cloud-api-document-object-structure
- name: WhatsApp Cloud Api Interactive Message Structure
  property_count: 5
  slug: whatsapp-cloud-api-interactive-message-structure
- name: WhatsApp Cloud Api List Section Structure
  property_count: 2
  slug: whatsapp-cloud-api-list-section-structure
- name: WhatsApp Cloud Api Location Message Structure
  property_count: 4
  slug: whatsapp-cloud-api-location-message-structure
- name: WhatsApp Cloud Api Media Object Structure
  property_count: 3
  slug: whatsapp-cloud-api-media-object-structure
- name: WhatsApp Cloud Api Reaction Message Structure
  property_count: 2
  slug: whatsapp-cloud-api-reaction-message-structure
- name: WhatsApp Cloud Api Send Message Request Structure
  property_count: 19
  slug: whatsapp-cloud-api-send-message-request-structure
- name: WhatsApp Cloud Api Send Message Response Structure
  property_count: 3
  slug: whatsapp-cloud-api-send-message-response-structure
- name: WhatsApp Cloud Api Sticker Object Structure
  property_count: 2
  slug: whatsapp-cloud-api-sticker-object-structure
- name: WhatsApp Cloud Api Template Component Structure
  property_count: 4
  slug: whatsapp-cloud-api-template-component-structure
- name: WhatsApp Cloud Api Template Message Structure
  property_count: 3
  slug: whatsapp-cloud-api-template-message-structure
- name: WhatsApp Cloud Api Template Parameter Structure
  property_count: 10
  slug: whatsapp-cloud-api-template-parameter-structure
- name: WhatsApp Cloud Api Text Message Structure
  property_count: 2
  slug: whatsapp-cloud-api-text-message-structure
- name: WhatsApp Flow Json Structure
  property_count: 4
  slug: whatsapp-flow-json-structure
- name: WhatsApp Flows Api Create Flow Request Structure
  property_count: 4
  slug: whatsapp-flows-api-create-flow-request-structure
- name: WhatsApp Flows Api Cursor Paging Structure
  property_count: 2
  slug: whatsapp-flows-api-cursor-paging-structure
- name: WhatsApp Flows Api Flow Structure
  property_count: 10
  slug: whatsapp-flows-api-flow-structure
- name: WhatsApp Flows Api Flow Validation Error Structure
  property_count: 8
  slug: whatsapp-flows-api-flow-validation-error-structure
- name: WhatsApp Flows Api Success Response Structure
  property_count: 1
  slug: whatsapp-flows-api-success-response-structure
- name: WhatsApp Flows Api Update Flow Request Structure
  property_count: 4
  slug: whatsapp-flows-api-update-flow-request-structure
- name: WhatsApp Message Structure
  property_count: 17
  slug: whatsapp-message-structure
- name: WhatsApp Message Template Structure
  property_count: 5
  slug: whatsapp-message-template-structure
- name: WhatsApp Webhook Payload Structure
  property_count: 2
  slug: whatsapp-webhook-payload-structure
jsonld:
- class_count: 33
  name: Whatsapp Context
  property_count: 109
  slug: whatsapp-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.facebook.com over streamable HTTP requiring OAuth; 18 tools listed.
  name: WhatsApp Business Tools
  slug: whatsapp-business-tools
modified: '2026-11-05'
name: WhatsApp
nav: Providers
network: true
overview: 'WhatsApp publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 74 APIs, including Flows API, On-Premises API, Analytics API, and 71 more. Tagged areas include Messaging, Analytics, WhatsApp, Business Messaging, and Meta.


  The WhatsApp catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  WhatsApp''s developer surface includes changelog, authentication, getting-started guide, engineering blog, support, developer console, Stack Overflow tag, and 93 more developer resources.'
plans:
- name: WhatsApp Plans Pricing
  plan_count: 2
  slug: whatsapp-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 9
  name: WhatsApp Rate Limits
  slug: whatsapp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: WhatsApp — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: whatsapp-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: WhatsApp — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: whatsapp-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: WhatsApp API Rules
  rule_count: 71
  severity_counts:
    error: 46
    hint: 0
    info: 6
    warn: 19
  slug: whatsapp-rules
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: WhatsApp API Rules
  rule_count: 22
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 8
  slug: whatsapp-spectral-rules
scopes:
- name: WhatsApp Scopes
  scope_count: 5
  slug: whatsapp-scopes
  summary_line: 5 scopes
score:
  band: exemplar
  composite: 73.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    - against: base
      contribution: -3.12
      facet: open_source
      score: 40.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 71.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.7
  coverage:
    artifact_dirs: 50
    catalog_earned: 87.0
    catalog_earned_first_party: 20.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 76.1
    developer_ergonomics: 76.2
    discoverability: 81.7
    operational_transparency: 90.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 40.0
  previous_composite: 73.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 73
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/whatsapp/whatsapp-2026-06-20T201434.png
security:
- kind: authentication
  name: WhatsApp Authentication
  slug: whatsapp-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: WhatsApp Domain Security
  slug: whatsapp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WhatsApp Vulnerability Disclosure
  slug: whatsapp-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 10
skills:
- name: whatsapp-create-qr-code
  slug: whatsapp-create-qr-code
  url: https://artifacts.apis.io/whatsapp/skills/whatsapp-create-qr-code.md
- name: whatsapp-create-template-then-send
  slug: whatsapp-create-template-then-send
  url: https://artifacts.apis.io/whatsapp/skills/whatsapp-create-template-then-send.md
- name: whatsapp-publish-flow-and-send
  slug: whatsapp-publish-flow-and-send
  url: https://artifacts.apis.io/whatsapp/skills/whatsapp-publish-flow-and-send.md
- name: whatsapp-register-phone-number
  slug: whatsapp-register-phone-number
  url: https://artifacts.apis.io/whatsapp/skills/whatsapp-register-phone-number.md
- name: whatsapp-reply-and-mark-read
  slug: whatsapp-reply-and-mark-read
  url: https://artifacts.apis.io/whatsapp/skills/whatsapp-reply-and-mark-read.md
- name: whatsapp-send-template-message
  slug: whatsapp-send-template-message
  url: https://artifacts.apis.io/whatsapp/skills/whatsapp-send-template-message.md
- name: whatsapp-subscribe-webhooks
  slug: whatsapp-subscribe-webhooks
  url: https://artifacts.apis.io/whatsapp/skills/whatsapp-subscribe-webhooks.md
- name: whatsapp-update-business-profile
  slug: whatsapp-update-business-profile
  url: https://artifacts.apis.io/whatsapp/skills/whatsapp-update-business-profile.md
- name: whatsapp-upload-media-send-document
  slug: whatsapp-upload-media-send-document
  url: https://artifacts.apis.io/whatsapp/skills/whatsapp-upload-media-send-document.md
- name: whatsapp-upload-media-send-image
  slug: whatsapp-upload-media-send-image
  url: https://artifacts.apis.io/whatsapp/skills/whatsapp-upload-media-send-image.md
slug: whatsapp
tags:
- Messaging
- Analytics
- WhatsApp
- Business Messaging
- Meta
website: https://www.whatsapp.com/
---
