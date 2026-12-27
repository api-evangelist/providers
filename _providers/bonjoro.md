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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    pagination_ratio: false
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
  score: 33.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Authentications API from Bonjoro — 1 operation(s) for authentications.
  name: Bonjoro Authentications API
  phrasing_intents:
  - id: authenticate
    intent: Exchange credentials for an OAuth token
    question: How do I get an access token using my client credentials?
  phrasing_ops: 1
  slug: bonjoro-authentications-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Automation Accounts API from Bonjoro — 3 operation(s) for automation accounts.
  name: Bonjoro Automation Accounts API
  phrasing_intents:
  - id: getAutomationAccounts
    intent: List automation accounts
    question: Which automation accounts are set up for a service?
  - id: getAutomationAccount
    intent: Get an automation account
    question: What are the settings of one automation account?
  - id: deleteAutomationAccount
    intent: Delete an automation account
    question: How do I remove an automation account?
  - id: testAutomationAccount
    intent: Test an automation account
    question: Can I check that an automation account is working?
  phrasing_ops: 4
  slug: bonjoro-automation-accounts-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Automation Actions API from Bonjoro — 2 operation(s) for automation actions.
  name: Bonjoro Automation Actions API
  phrasing_intents:
  - id: addAutomationAction
    intent: Add an automation action
    question: How do I add an action to a workflow trigger?
  - id: updateAutomationAction
    intent: Update an automation action
    question: How do I change an existing automation action?
  phrasing_ops: 2
  slug: bonjoro-automation-actions-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Automation Services API from Bonjoro — 4 operation(s) for automation services.
  name: Bonjoro Automation Services API
  phrasing_intents:
  - id: getAutomationServices
    intent: List automation services
    question: Which automation services are available?
  - id: getAutomationService
    intent: Get an automation service
    question: How do I look up one automation service by id?
  - id: getAutomationSericeContacts
    intent: List contacts for an automation service
    question: Which contacts are assigned to an automation service?
  - id: getAutomationSericeContactParameters
    intent: Create an automation contact for an account
    question: How do I create a new automation contact for an account?
  phrasing_ops: 4
  slug: bonjoro-automation-services-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Automation Triggers API from Bonjoro — 2 operation(s) for automation triggers.
  name: Bonjoro Automation Triggers API
  phrasing_intents:
  - id: getAutomationTriggers
    intent: List automation triggers
    question: Which automation triggers are set up?
  - id: postAutomationTrigger
    intent: Add a trigger to a service
    question: How do I add a trigger to a service?
  - id: putAutomationTrigger
    intent: Assign an account to a trigger
    question: How do I assign an account to a trigger?
  phrasing_ops: 3
  slug: bonjoro-automation-triggers-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Automations API from Bonjoro — 2 operation(s) for automations.
  name: Bonjoro Automations API
  phrasing_intents:
  - id: getAutomations
    intent: List automations
    question: Which automations are set up in my account?
  - id: getAutomation
    intent: Get an automation
    question: What name and enabled state does a specific automation have?
  - id: putAutomation
    intent: Rename or enable an automation
    question: Can I rename an automation?
  - id: deleteAutomation
    intent: Delete an automation
    question: Can I delete an automation I no longer use?
  phrasing_ops: 4
  slug: bonjoro-automations-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Campaigns API from Bonjoro — 3 operation(s) for campaigns.
  name: Bonjoro Campaigns API
  phrasing_intents:
  - id: getCampaigns
    intent: List campaigns
    question: Which campaigns have I created?
  - id: getSegmentedCampaigns
    intent: List segmented campaigns
    question: What campaigns are segmented?
  - id: getCampaign
    intent: Get a campaign
    question: How do I view one campaign's details?
  - id: putCampaign
    intent: Update a campaign
    question: Can I rename a campaign or change its goal?
  - id: deleteCampaign
    intent: Delete a campaign
    question: How do I delete a campaign?
  phrasing_ops: 5
  slug: bonjoro-campaigns-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Checklist API from Bonjoro — 1 operation(s) for checklist.
  name: Bonjoro Checklist API
  phrasing_intents:
  - id: getChecklist
    intent: List checklists
    question: What checklists exist in my Bonjoro account?
  phrasing_ops: 1
  slug: bonjoro-checklist-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Devices API from Bonjoro — 1 operation(s) for devices.
  name: Bonjoro Devices API
  phrasing_intents:
  - id: postUserDevices
    intent: Register a device for the signed-in user
    question: How do I register a new device for the user I'm signed in as?
  phrasing_ops: 1
  slug: bonjoro-devices-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Domains API from Bonjoro — 4 operation(s) for domains.
  name: Bonjoro Domains API
  phrasing_intents:
  - id: getDomain
    intent: Check whether a domain name is available
    question: Is the domain name I want still available?
  - id: getDomains
    intent: List my registered domains
    question: Which domains have I added to Bonjoro?
  - id: postDomain
    intent: Add a domain
    question: How do I add a new domain to my account?
  - id: deleteDomain
    intent: Delete a domain
    question: Can I remove a domain from my account?
  - id: putVerifyDomain
    intent: Verify a domain
    question: How do I verify a domain I've added?
  phrasing_ops: 5
  slug: bonjoro-domains-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Editor Actions API from Bonjoro — 1 operation(s) for editor actions.
  name: Bonjoro Editor Actions API
  phrasing_intents:
  - id: getEditorAction
    intent: Get an editor action
    question: How do I fetch an editor action by its ID?
  phrasing_ops: 1
  slug: bonjoro-editor-actions-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Editor Automation Actions API from Bonjoro — 1 operation(s) for editor automation actions.
  name: Bonjoro Editor Automation Actions API
  phrasing_intents:
  - id: getEditorActions
    intent: Get an editor action for a trigger
    question: What editor action runs when a new Bonjoro is created?
  phrasing_ops: 1
  slug: bonjoro-editor-automation-actions-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Editor Automation Parameters API from Bonjoro — 1 operation(s) for editor automation parameters.
  name: Bonjoro Editor Automation Parameters API
  phrasing_intents:
  - id: getEditorParameter
    intent: Get an editor parameter value
    question: What value is stored in a specific editor parameter of a trigger or action?
  phrasing_ops: 1
  slug: bonjoro-editor-automation-parameters-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Editor Automation Services API from Bonjoro — 1 operation(s) for editor automation services.
  name: Bonjoro Editor Automation Services API
  phrasing_intents:
  - id: getEditorServices
    intent: List editor automation services
    question: Which automation services are available in the editor?
  phrasing_ops: 1
  slug: bonjoro-editor-automation-services-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Editor Automation Triggers API from Bonjoro — 1 operation(s) for editor automation triggers.
  name: Bonjoro Editor Automation Triggers API
  phrasing_intents:
  - id: getEditorServices
    intent: List automation triggers for an editor service
    question: Which automation triggers can I use in the editor?
  phrasing_ops: 1
  slug: bonjoro-editor-automation-triggers-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Editor Automations API from Bonjoro — 2 operation(s) for editor automations.
  name: Bonjoro Editor Automations API
  phrasing_intents:
  - id: getEditorAutomation
    intent: List editor automations
    question: Which automations are set up in the editor?
  - id: getAutomationForEditor
    intent: Get an editor automation
    question: How do I see one editor automation?
  - id: updateAutomationEditor
    intent: Update an editor automation
    question: How do I turn an editor automation on or off?
  - id: deleteAutomationEditor
    intent: Delete an editor automation
    question: How do I delete an editor automation?
  phrasing_ops: 4
  slug: bonjoro-editor-automations-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Editor Services API from Bonjoro — 1 operation(s) for editor services.
  name: Bonjoro Editor Services API
  phrasing_intents:
  - id: getEditorService
    intent: Get an editor service
    question: What does a specific editor service do?
  phrasing_ops: 1
  slug: bonjoro-editor-services-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Events API from Bonjoro — 1 operation(s) for events.
  name: Bonjoro Events API
  phrasing_intents:
  - id: getEvents
    intent: List events
    question: What events have happened in my account?
  phrasing_ops: 1
  slug: bonjoro-events-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Feedback API from Bonjoro — 1 operation(s) for feedback.
  name: Bonjoro Feedback API
  phrasing_intents:
  - id: postFeedback
    intent: Submit product feedback
    question: How do I send feedback about a feature on the product?
  phrasing_ops: 1
  slug: bonjoro-feedback-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Greets API from Bonjoro — 14 operation(s) for greets.
  name: Bonjoro Greets API
  phrasing_intents:
  - id: getGreets
    intent: List greets assigned to a profile
    question: Which greets are assigned to a particular profile?
  - id: postGreet
    intent: Add a greet for a profile
    question: How do I send a personalized video greeting to a contact?
  - id: deleteMultipleGreets
    intent: Delete several greets at once
    question: Can I delete multiple greets in one request?
  - id: updateManyGreets
    intent: Change assignee or campaign of several greets
    question: Can I reassign a batch of greets to a different person?
  - id: putGreet
    intent: Reassign a single greet
    question: How do I reassign one greet to someone else?
  - id: deleteGreet
    intent: Delete a single greet
    question: How do I delete one greet?
  - id: bulkCreateGreets
    intent: Create greets from a list of lines
    question: Can I create greets from a spreadsheet of contacts?
  - id: sendNotification
    intent: Mark a greet as complete
    question: How do I mark a greet as completed?
  phrasing_ops: 18
  slug: bonjoro-greets-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Industries API from Bonjoro — 1 operation(s) for industries.
  name: Bonjoro Industries API
  phrasing_intents:
  - id: getIndustries
    intent: List valid industries
    question: Which industries can I pick from when creating a profile?
  phrasing_ops: 1
  slug: bonjoro-industries-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Integrations API from Bonjoro — 2 operation(s) for integrations.
  name: Bonjoro Integrations API
  phrasing_intents:
  - id: getIntegrations
    intent: List integrations
    question: Which integrations are available to connect?
  - id: getIntegration
    intent: Get one integration
    question: What details does a single integration expose?
  phrasing_ops: 2
  slug: bonjoro-integrations-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Invites API from Bonjoro — 3 operation(s) for invites.
  name: Bonjoro Invites API
  phrasing_intents:
  - id: getInvites
    intent: List team invites
    question: Which invites have been sent to my team?
  - id: postInvite
    intent: Invite a teammate to the team
    question: How do I invite a teammate to my team?
  - id: resendInvite
    intent: Resend an invite
    question: Can I resend an invite that bounced?
  - id: deleteInvite
    intent: Delete an invite
    question: How do I withdraw an invite I sent by mistake?
  phrasing_ops: 4
  slug: bonjoro-invites-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Links API from Bonjoro — 2 operation(s) for links.
  name: Bonjoro Links API
  phrasing_intents:
  - id: getLinks
    intent: List message template links
    question: Which message template links have I created?
  - id: getLink
    intent: Get a message template link
    question: How do I look up one message template link by its ID?
  phrasing_ops: 2
  slug: bonjoro-links-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Login API from Bonjoro — 2 operation(s) for login.
  name: Bonjoro Login API
  phrasing_intents:
  - id: loginViaGoogle
    intent: Get a token from a Google auth code
    question: How do I exchange a Google auth code for a Bonjoro token?
  - id: loginViaBranch
    intent: Get a token from a branch token
    question: How do I sign in to Bonjoro with a branch token?
  phrasing_ops: 2
  slug: bonjoro-login-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Media API from Bonjoro — 2 operation(s) for media.
  name: Bonjoro Media API
  phrasing_intents:
  - id: getAllMedia
    intent: List media files
    question: Which media files have I uploaded?
  - id: postMedia
    intent: Upload a media file
    question: How do I upload a video or image to Bonjoro?
  - id: deleteMedia
    intent: Delete a media file
    question: How do I remove a media file?
  phrasing_ops: 3
  slug: bonjoro-media-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Message Templates API from Bonjoro — 3 operation(s) for message templates.
  name: Bonjoro Message Templates API
  phrasing_intents:
  - id: getMessageTemplates
    intent: List message templates
    question: Which message templates do I have saved?
  - id: postMessageTemplates
    intent: Create a message template
    question: How do I save a new message template?
  - id: getMessageTemplate
    intent: Get a message template
    question: What does one message template contain?
  - id: putMessageTemplate
    intent: Update a message template
    question: How do I change the theme of an existing message template?
  - id: deleteMessageTemplate
    intent: Delete a message template
    question: How do I remove a message template I no longer use?
  - id: updateDemoTemplate
    intent: Update the demo message template
    question: How do I change the demo template's landing page?
  phrasing_ops: 6
  slug: bonjoro-message-templates-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Notifications API from Bonjoro — 2 operation(s) for notifications.
  name: Bonjoro Notifications API
  phrasing_intents:
  - id: getNotifications
    intent: List my notifications
    question: What notifications have I received?
  - id: postMarkRead
    intent: Mark a notification as read
    question: How do I mark a notification as read?
  phrasing_ops: 2
  slug: bonjoro-notifications-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Pricing API from Bonjoro — 1 operation(s) for pricing.
  name: Bonjoro Pricing API
  phrasing_intents:
  - id: getPricing
    intent: Get pricing details for all plans
    question: What pricing plans and rates does Bonjoro offer?
  phrasing_ops: 1
  slug: bonjoro-pricing-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Profile Attributes API from Bonjoro — 2 operation(s) for profile attributes.
  name: Bonjoro Profile Attributes API
  phrasing_intents:
  - id: getAttributes
    intent: Get a recipient's profile attributes
    question: What profile attributes are stored for a recipient?
  - id: getAttributeTypes
    intent: List profile attribute types
    question: What attribute types can I store on a profile?
  phrasing_ops: 2
  slug: bonjoro-profile-attributes-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Profiles API from Bonjoro — 2 operation(s) for profiles.
  name: Bonjoro Profiles API
  phrasing_intents:
  - id: getProfiles
    intent: List profiles
    question: How do I get all profiles in my account?
  - id: postProfile
    intent: Add a profile
    question: How do I add a new profile with an email?
  - id: patchProfile
    intent: Bulk update profiles
    question: Can I update many profiles in one request?
  - id: getProfile
    intent: Get a profile
    question: How do I look up one profile by ID?
  - id: putProfile
    intent: Replace a profile
    question: How do I overwrite an existing profile's email?
  phrasing_ops: 5
  slug: bonjoro-profiles-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Recordings API from Bonjoro — 3 operation(s) for recordings.
  name: Bonjoro Recordings API
  phrasing_intents:
  - id: getRecordings
    intent: List my video recordings
    question: Which video recordings have I made?
  - id: updateARecording
    intent: Update a recording's thumbnail image
    question: How do I set a custom thumbnail image on a recording?
  - id: getRecording
    intent: Get a recording
    question: What are the details of one recording?
  - id: deleteRecordings
    intent: Delete a recording
    question: How do I delete a recording?
  - id: getUploadURL
    intent: Get a recording upload URL
    question: How do I upload a recording part to a recording?
  phrasing_ops: 5
  slug: bonjoro-recordings-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Replies API from Bonjoro — 1 operation(s) for replies.
  name: Bonjoro Replies API
  phrasing_intents:
  - id: getReplies
    intent: List replies to a greeting
    question: What replies have been sent to a particular greeting?
  - id: postReply
    intent: Reply to a greeting
    question: How do I reply to a greeting a recipient sent?
  phrasing_ops: 2
  slug: bonjoro-replies-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Results API from Bonjoro — 2 operation(s) for results.
  name: Bonjoro Results API
  phrasing_intents:
  - id: getResults
    intent: Get the result of a greeting
    question: Did the recipient open or reply to my Bonjoro greeting?
  - id: putResult
    intent: Mark a greeting result as replied
    question: How do I mark a greeting as replied in the results?
  - id: getResultStats
    intent: Get lightweight stats for a greeting result
    question: What are the lightweight stats for a greeting result?
  phrasing_ops: 3
  slug: bonjoro-results-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Signature Avalabilities API from Bonjoro — 1 operation(s) for signature avalabilities.
  name: Bonjoro Signature Avalabilities API
  phrasing_intents:
  - id: getSignatureAvalability
    intent: Check whether an email can receive a signature
    question: Is a given email address able to receive a signature?
  phrasing_ops: 1
  slug: bonjoro-signature-avalabilities-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Signatures API from Bonjoro — 3 operation(s) for signatures.
  name: Bonjoro Signatures API
  phrasing_intents:
  - id: getSignatures
    intent: List sender signatures
    question: What sender signatures are set up in Bonjoro?
  - id: postSignature
    intent: Add a sender signature
    question: How do I add a new signature for a sender?
  - id: deleteSignature
    intent: Delete a sender signature
    question: How do I remove a sender signature?
  - id: verifySignature
    intent: Verify a sender signature
    question: How do I confirm a sender signature is valid?
  phrasing_ops: 4
  slug: bonjoro-signatures-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Stats API from Bonjoro — 3 operation(s) for stats.
  name: Bonjoro Stats API
  phrasing_intents:
  - id: getStats
    intent: List team-wide Bonjoro stats
    question: How is my team performing overall in Bonjoro?
  - id: getStat
    intent: Get one user's stats
    question: How is a specific teammate doing in Bonjoro?
  - id: getTeamStam
    intent: Get team stats
    question: What are the team's stats?
  phrasing_ops: 3
  slug: bonjoro-stats-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Stock Media API from Bonjoro — 1 operation(s) for stock media.
  name: Bonjoro Stock Media API
  phrasing_intents:
  - id: getStockMedia
    intent: List stock media
    question: Can I find royalty-free stock media by tag?
  phrasing_ops: 1
  slug: bonjoro-stock-media-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Task List API from Bonjoro — 1 operation(s) for task list.
  name: Bonjoro Task List API
  phrasing_intents:
  - id: getAttributes
    intent: Get task list counts
    question: How many tasks are on my task list?
  phrasing_ops: 1
  slug: bonjoro-task-list-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Teams API from Bonjoro — 3 operation(s) for teams.
  name: Bonjoro Teams API
  phrasing_intents:
  - id: getTeams
    intent: List teams
    question: Which teams exist in my account?
  - id: getTeam
    intent: Get a team
    question: What is the name and details of a team?
  - id: putTeam
    intent: Update a team's landing page subdomain
    question: How do I change the landing page subdomain for a team?
  - id: getTeamLinks
    intent: Get a team's link
    question: What are the details of a specific link on a team's page?
  phrasing_ops: 4
  slug: bonjoro-teams-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Transmissions API from Bonjoro — 1 operation(s) for transmissions.
  name: Bonjoro Transmissions API
  phrasing_intents:
  - id: getTransmissions
    intent: Get a transmitted greeting's data
    question: Did the greeting I sent to a recipient go through?
  phrasing_ops: 1
  slug: bonjoro-transmissions-api
- baseURL: https://www.bonjoro.com/api/v2
  baseurl_source: declared
  description: The Users API from Bonjoro — 6 operation(s) for users.
  name: Bonjoro Users API
  phrasing_intents:
  - id: getUsers
    intent: List team members
    question: Who are the other users on my team?
  - id: addUser
    intent: Add a new user
    question: How do I add a user to Bonjoro with an email and password?
  - id: getUser
    intent: Get a user
    question: What details are stored for a specific team member?
  - id: updateUserBio
    intent: Update a user's bio
    question: How do I change a team member's bio?
  - id: getUserCampaigns
    intent: List a user's campaigns
    question: Which campaigns has a team member sent?
  - id: getUserSegmentedCampaigns
    intent: List a user's segmented campaigns
    question: What segmented campaigns has a user created?
  - id: updateSelfBio
    intent: Update my own bio
    question: How do I change my own bio?
  - id: updateUserAndTeamOnboarding
    intent: Complete onboarding for a user
    question: How do I finish onboarding a new team member?
  phrasing_ops: 8
  slug: bonjoro-users-api
artifact_total: 54
asyncapis:
- description: ''
  name: Bonjoro Webhooks
  slug: bonjoro-webhooks
collections:
- collection_type: open
  name: Bonjoro API V2
  slug: open-bonjoro-api-v2
common:
- group: other
  href: https://artifacts.apis.io/bonjoro/capabilities/bonjoro-capability-edges.yml
  title: Bonjoro Business Capability Map
  type: CapabilityMap
  url: capabilities/bonjoro-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bonjoro/overlays/bonjoro-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bonjoro-api-v2-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://bonjoro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vimily.github.io/bonjoro-api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://vimily.github.io/bonjoro-api-docs/
- group: operate
  title: ''
  type: Support
  url: https://www.bonjoro.com/support-center
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.bonjoro.com/
- group: company
  title: ''
  type: Blog
  url: https://www.bonjoro.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bonjoro.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.bonjoro.com/auth/register
- group: start
  title: ''
  type: Login
  url: https://www.bonjoro.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bonjoro.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bonjoro.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.bonjoro.com/integration
- group: commercial
  href: https://artifacts.apis.io/bonjoro/plans/bonjoro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bonjoro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bonjoro/rate-limits/bonjoro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bonjoro-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/bonjoro/authentication/bonjoro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bonjoro-authentication.yml
- group: design
  href: https://artifacts.apis.io/bonjoro/conventions/bonjoro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bonjoro-conventions.yml
- group: design
  href: https://artifacts.apis.io/bonjoro/errors/bonjoro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bonjoro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bonjoro/lifecycle/bonjoro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bonjoro-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bonjoro/data-model/bonjoro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bonjoro-data-model.yml
- group: design
  href: https://artifacts.apis.io/bonjoro/conformance/bonjoro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bonjoro-conformance.yml
- group: build
  href: https://artifacts.apis.io/bonjoro/packages/bonjoro-packages.yml
  title: ''
  type: Packages
  url: packages/bonjoro-packages.yml
- group: design
  href: https://artifacts.apis.io/bonjoro/asyncapi/bonjoro-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bonjoro-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/bonjoro/llms/bonjoro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bonjoro-llms.txt
- group: agent
  href: https://artifacts.apis.io/bonjoro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/bonjoro/security/bonjoro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bonjoro-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bonjoro/terms/bonjoro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bonjoro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bonjoro/privacy/bonjoro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bonjoro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bonjoro/eligibility/bonjoro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bonjoro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bonjoro/ai-preferences/bonjoro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bonjoro-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bonjoro/data-license/bonjoro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bonjoro-data-license.yml
created: '2026-08-12'
description: 'Bonjoro is a personal-video customer engagement platform operated by Vimily Pty Ltd of Sydney, Australia. Sales, marketing, customer success and education teams use it to record short one-to-one videos — "Bonjoros" — and deliver them at the moments that decide a relationship: signup, onboarding, first purchase, renewal and churn risk. Alongside the messaging product it runs a video testimonial collection surface. Bonjoro publishes a REST API (API V2, 94 paths and 123 operations) covering greets, recipient profiles, campaigns and workspaces, recordings and media, message templates, engagement results and stats, transmissions and deliverability, replies, teams and users, custom sending domains and verified signatures, and the trigger/action automation engine that wires Bonjoro into CRMs and email platforms. REST API access is published as a Company-tier entitlement; the wider integration surface runs through 18+ native connectors and a first-party Zapier app.'
finops:
- has_sources: true
  method: derived
  name: Bonjoro Finops
  primary_unit: subscription
  service_category: ''
  slug: bonjoro-finops
  template: false
image: https://www.bonjoro.com/apple-touch-icon-180x180.png
layout: provider
modified: '2026-08-12'
name: Bonjoro
nav: Providers
network: true
overview: 'Bonjoro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Authentications API, Automation Accounts API, Automation Actions API, and 39 more. Tagged areas include Video Messaging, Customer Engagement, Customer Success, Sales Engagement, and Marketing Automation.


  The Bonjoro catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Bonjoro''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 25 more developer resources.'
plans:
- name: Bonjoro Plans Pricing
  plan_count: 10
  slug: bonjoro-plans-pricing
- name: Bonjoro Price Estimates
  plan_count: 0
  slug: bonjoro-price-estimates
random_paper: 1
rate_limits:
- limit_count: 1
  name: Bonjoro Rate Limits
  slug: bonjoro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Bonjoro API Rules
  rule_count: 44
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 9
  slug: bonjoro-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.01
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 53.4
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 50.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bonjoro/bonjoro-2026-08-17T080658.png
security:
- kind: authentication
  name: Bonjoro Authentication
  slug: bonjoro-authentication
  summary_line: oauth2/http-bearer · 2 schemes
- kind: domain-security
  name: Bonjoro Domain Security
  slug: bonjoro-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Automate Bonjoro greet creation from a connected service
  slug: bonjoro-automate-greet-creation
  url: https://artifacts.apis.io/bonjoro/skills/bonjoro-automate-greet-creation.md
- name: Send a personal Bonjoro video to a new customer
  slug: bonjoro-send-personal-video
  url: https://artifacts.apis.io/bonjoro/skills/bonjoro-send-personal-video.md
- name: Track engagement on sent Bonjoro videos
  slug: bonjoro-track-video-engagement
  url: https://artifacts.apis.io/bonjoro/skills/bonjoro-track-video-engagement.md
slug: bonjoro
tags:
- Video Messaging
- Customer Engagement
- Customer Success
- Sales Engagement
- Marketing Automation
- Video
- CRM Integration
- Testimonials
- Software-as-a-Service
- Australia
website: https://bonjoro.com/
---
