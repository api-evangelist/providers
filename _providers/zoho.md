---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 41.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 708
  human_in_the_loop: 7
  name: Zoho Agentic Access
  operation_count: 1270
  slug: zoho-agentic-access
  summary_line: 1270 operations · 708 acting · 7 human-in-the-loop
api_count: 267
apis:
- description: The Zoho Inventory API allows you to perform all the operations that you do with our web client. It is built using REST principles which ensures predictable URLs for accessing resources, and uses HTTP
  name: Zoho Inventory
  slug: zoho-inventory
- description: The Zoho Books API allows you to perform all the operations that you do with the web client. It is built using REST principles which ensures predictable URLs for accessing resources, and uses HTTP res
  name: Zoho Books
  slug: zoho-books
- description: The Zoho Invoice API allows you to perform all the operations that you do with the web client. It is built using REST principles and supports managing invoices, customers, items, and payments programm
  name: Zoho Invoice
  slug: zoho-invoice
- description: The Zoho Billing API allows you to perform all operations from the web client and is built using REST principles. It supports managing subscriptions, plans, customers, invoices, and payment processing
  name: Zoho Billing
  slug: zoho-billing
- description: The Zoho Expense API allows you to manage expenses, expense reports, receipts, trips, and users programmatically. It is built using REST principles and supports integration with third-party applicatio
  name: Zoho Expense
  slug: zoho-expense
- description: The Zoho People API allows you to integrate HR modules with third-party applications, extracting employee data and form data in XML or JSON format. It is independent of programming languages and avail
  name: Zoho People
  slug: zoho-people
- description: The Zoho Recruit API provides REST endpoints with JSON format and OAuth2.0 authentication for integrating recruitment modules with third-party applications. It supports managing candidates, job openin
  name: Zoho Recruit
  slug: zoho-recruit
- description: 'The Zoho Projects API allows you to understand and integrate Zoho Projects service with third-party applications, managing projects, tasks, time tracking, documents, and more programmatically through '
  name: Zoho Projects
  slug: zoho-projects
- description: The Zoho Mail REST API allows developers to fetch email conversations and integrate Zoho Mail into applications, managing accounts, folders, labels, messages, signatures, threads, and organizational p
  name: Zoho Mail
  slug: zoho-mail
- description: The Zoho Sign API helps developers integrate document signing capabilities within applications, enabling users to send, sign, and manage documents programmatically through REST endpoints.
  name: Zoho Sign
  slug: zoho-sign
- description: The Zoho Campaigns API provides programmatic access to email marketing capabilities, allowing integration with Zoho CRM and third-party applications for managing campaigns, contacts, and marketing aut
  name: Zoho Campaigns
  slug: zoho-campaigns
- description: The Zoho SalesIQ API provides JavaScript APIs for customizing chat widgets and REST APIs for integrating live chat and visitor tracking with third-party applications. It uses OAuth 2.0 for authenticat
  name: Zoho SalesIQ
  slug: zoho-salesiq
- description: The Zoho Creator API provides RESTful endpoints to interface with Zoho Creator applications, allowing you to fetch, add, update, and delete data, as well as manage forms and reports programmatically.
  name: Zoho Creator
  slug: zoho-creator
- description: The Zoho Cliq REST API v2 allows developers to extend their web applications by programmatically managing channels, messages, and bots, with OAuth token-based authentication.
  name: Zoho Cliq
  slug: zoho-cliq
- description: The Zoho Meeting API allows you to integrate online meeting and webinar capabilities with third-party applications and websites. It is based on REST and provides JSON responses for managing meetings p
  name: Zoho Meeting
  slug: zoho-meeting
- description: The Zoho Connect API allows users and developers to extend web applications by programmatically fetching and editing data from different modules in Connect, including feeds, tasks, and groups.
  name: Zoho Connect
  slug: zoho-connect
- description: The Zoho WorkDrive API provides programmatic access to cloud file management, allowing developers to manage files, folders, team folders, and sharing capabilities through REST endpoints.
  name: Zoho WorkDrive
  slug: zoho-workdrive
- description: The Zoho Sprints API allows developers to extend web applications and push or pull data to and from Zoho Sprints, supporting agile project management workflows including sprints, backlogs, and epics.
  name: Zoho Sprints
  slug: zoho-sprints
- description: The Zoho Bookings API allows developers to integrate online scheduling and appointment management with third-party applications, supporting booking, fetching, and updating appointments programmaticall
  name: Zoho Bookings
  slug: zoho-bookings
- description: The Zoho Commerce API allows you to perform operations with your web client and is built using REST principles. It supports managing products, orders, customers, and e-commerce workflows programmatica
  name: Zoho Commerce
  slug: zoho-commerce
- description: The Zoho Assist API allows you to integrate remote support and screen sharing capabilities with third-party applications. It is based on REST with JSON responses and supports creating, scheduling, and
  name: Zoho Assist
  slug: zoho-assist
- description: The Zoho BugTracker API uses OAuth 2.0 for authentication and provides REST endpoints for managing bugs, projects, timesheets, documents, and tags programmatically for issue tracking workflows.
  name: Zoho BugTracker
  slug: zoho-bugtracker
- description: The Zoho Writer API provides endpoints to create add-ons that interact with document content and metadata, allowing you to get, create, upload, delete, and download documents programmatically.
  name: Zoho Writer
  slug: zoho-writer
- description: The Zoho Sheet Data API provides programmatic access to read or update spreadsheets in Zoho Sheet, allowing integration with third-party applications for spreadsheet management and data manipulation.
  name: Zoho Sheet
  slug: zoho-sheet
- description: The Zoho Calendar API provides REST endpoints to customize calendar features, allowing you to manage calendars, events, and sharing capabilities programmatically with OAuth 2.0 authentication.
  name: Zoho Calendar
  slug: zoho-calendar
- description: The Zoho Vault API provides REST endpoints to integrate password management functionality within your application, supporting secret management, password retrieval, and secure data operations with OAu
  name: Zoho Vault
  slug: zoho-vault
- description: The Zoho Catalyst API provides programmatic access to serverless application development features, including data store operations, file storage management, and function execution for building and dep
  name: Zoho Catalyst
  slug: zoho-catalyst
- description: The Zoho ZeptoMail API provides REST endpoints for sending transactional emails such as OTPs, password resets, invoices, and more from your application. It supports template-based and batch email send
  name: Zoho ZeptoMail
  slug: zoho-zeptomail
- description: The Zoho Office Integrator API allows you to embed Zoho's document editors for Writer, Sheet, and Show into third-party web applications and services, providing collaborative document editing capabili
  name: Zoho Office Integrator
  slug: zoho-office-integrator
- description: The Zoho PDF Editor API provides REST endpoints for inserting images, splitting pages, extracting specific pages from PDF documents, and uploading PDF documents for online editing with OAuth 2.0 authe
  name: Zoho PDF Editor
  slug: zoho-pdf-editor
- description: The Account API from Zoho — 12 operation(s) for account.
  name: Zoho Account API
  phrasing_intents:
  - id: associateProductsWithAccount
    intent: Associate products with an account
    question: How do I link products to an account?
  - id: mergeAccounts
    intent: Merge accounts
    question: How do I merge several accounts into one?
  - id: getAccountsByContact
    intent: List accounts a contact belongs to
    question: Which accounts are linked to a particular contact?
  - id: getAccountStatistics
    intent: Get overall statistics for an account
    question: What overall statistics are available for an account?
  - id: getTicketsByAccount
    intent: List tickets received from an account
    question: Which tickets have come in from a specific account?
  - id: getAccounts
    intent: List accounts
    question: How do I list all accounts in the help desk?
  - id: createAccount
    intent: Create a new help desk account
    question: How do I add a new company account to my help desk portal?
  - id: getContractsByAccount
    intent: List contracts of an account
    question: Which contracts are held by a particular account?
  phrasing_ops: 14
  slug: zoho-account-api
- description: The AccountAttachment API from Zoho — 2 operation(s) for accountattachment.
  name: Zoho Account Attachment API
  phrasing_intents:
  - id: getAccountAttachments
    intent: List files attached to an account
    question: Which files are attached to a customer account?
  - id: createAccountAttachment
    intent: Attach a file to an account
    question: How do I attach a file to a customer account?
  - id: deleteAccountAttachment
    intent: Delete an attachment from an account
    question: How do I remove a file from a customer account?
  phrasing_ops: 3
  slug: zoho-accountattachment-api
- description: The AccountComments API from Zoho — 2 operation(s) for accountcomments.
  name: Zoho Account Comments API
  phrasing_intents:
  - id: getAccountComment
    intent: Get one comment on an account
    question: How do I read a single comment left on an account?
  - id: updateAccountComment
    intent: Edit an account comment
    question: How do I edit a comment already left on an account?
  - id: deleteAccountComment
    intent: Delete an account comment
    question: How do I remove a comment from an account?
  - id: getAccountComments
    intent: List comments on an account
    question: What comments have been left on an account?
  - id: createAccountComment
    intent: Add a comment to an account
    question: How do I leave a comment on an account?
  phrasing_ops: 5
  slug: zoho-accountcomments-api
- description: The AccountContactMappingInfo API from Zoho — 1 operation(s) for accountcontactmappinginfo.
  name: Zoho Account Contact Mapping Info API
  phrasing_intents:
  - id: updateAccountContactMappingInfo
    intent: Update an account-contact mapping
    question: Can I change which contact is mapped to an account?
  phrasing_ops: 1
  slug: zoho-accountcontactmappinginfo-api
- description: The AccountDeduplication API from Zoho — 3 operation(s) for accountdeduplication.
  name: Zoho Account Deduplication API
  phrasing_intents:
  - id: getDefaultFieldNameForAccountDeduplication
    intent: Get the field used for account deduplication
    question: Which field is currently set as the default for deduplicating accounts?
  - id: setDefaultFieldNameForAccountDeduplication
    intent: Set the field used for account deduplication
    question: How do I make email the field used to find duplicate accounts?
  - id: listGroupedDuplicateAccounts
    intent: List grouped duplicate accounts
    question: Which accounts share the same email, phone or account name?
  - id: listDuplicateAccounts
    intent: List duplicate accounts for a field value
    question: Which accounts are duplicates of a specific email or phone?
  phrasing_ops: 4
  slug: zoho-accountdeduplication-api
- description: The AccountFollowers API from Zoho — 3 operation(s) for accountfollowers.
  name: Zoho Account Followers API
  phrasing_intents:
  - id: removeAccountFollowers
    intent: Remove followers from an account
    question: How do I unfollow an account for several users at once?
  - id: addAccountFollowers
    intent: Add followers to an account
    question: How do I follow an account myself?
  - id: getAccountFollowers
    intent: List users following an account
    question: Who is following a given account?
  phrasing_ops: 3
  slug: zoho-accountfollowers-api
- description: The AccountSla API from Zoho — 2 operation(s) for accountsla.
  name: Zoho Account Sla API
  phrasing_intents:
  - id: associateAndDisassociateSlaInAccount
    intent: Associate or dissociate an SLA with an account
    question: How do I attach an SLA to a customer account?
  - id: getSlasUnderAccount
    intent: List SLAs on an account
    question: Which SLAs are attached to a customer account?
  phrasing_ops: 2
  slug: zoho-accountsla-api
- description: The AccountTimeEntry API from Zoho — 2 operation(s) for accounttimeentry.
  name: Zoho Account Time Entry API
  phrasing_intents:
  - id: getAccountTimeEntries
    intent: List time entries for an account
    question: How much time has been logged on tickets and tasks for an account?
  - id: getSummationOfTimeEntryForAccount
    intent: Summarize an account's time entries
    question: How many hours have been logged on an account's tickets and tasks?
  phrasing_ops: 2
  slug: zoho-accounttimeentry-api
- description: The Activity API from Zoho — 2 operation(s) for activity.
  name: Zoho Activity API
  phrasing_intents:
  - id: deleteSpamActivities
    intent: Delete spam activities
    question: How do I clear out all the spam activities in a department?
  - id: getActivitiesForTicket
    intent: List activities on a ticket
    question: What activities have been logged on a support ticket?
  phrasing_ops: 2
  slug: zoho-activity-api
- description: The Agent API from Zoho — 15 operation(s) for agent.
  name: Zoho Agent API
  phrasing_intents:
  - id: getMyPreference
    intent: Get my agent preferences
    question: What preferences are set for the agent I'm logged in as?
  - id: updateMyPreferences
    intent: Update my agent preferences
    question: Can I change the name pattern my agent uses?
  - id: uploadMyPhoto
    intent: Set my agent profile photo
    question: How do I upload a profile photo for the agent I'm logged in as?
  - id: scheduleAgentReassignment
    intent: Reassign tickets of a deleted agent
    question: How do I reassign tickets and tasks from a deleted agent to another agent?
  - id: getAgentsByIds
    intent: Get several agents by ID
    question: Can I fetch details for a batch of agents using their IDs?
  - id: getAgentProfilePhoto
    intent: Get an agent's profile photo
    question: How do I download the profile photo of another agent?
  - id: activateAgents
    intent: Activate help desk agents
    question: How do I activate agents who were deactivated?
  - id: anonymizeDeletedAgent
    intent: Anonymize a deleted agent
    question: How do I remove the identification details of a deleted agent?
  phrasing_ops: 18
  slug: zoho-agent-api
- description: The AgentPresence API from Zoho — 4 operation(s) for agentpresence.
  name: Zoho Agent Presence API
  phrasing_intents:
  - id: getConfig
    intent: Get the agent availability setting
    question: What agent availability setting is configured in my help desk?
  - id: updateConfig
    intent: Update the agent availability setting
    question: How do I change how long an agent can be idle before being treated as offline?
  - id: getOfflineAgents
    intent: List agents currently offline in a department
    question: Which agents in a department are currently offline?
  - id: getCurrentAvailability
    intent: List current availability of agents in a department
    question: What is the current availability of agents in a department?
  - id: getOnlineAgents
    intent: List agents currently online in a department
    question: Which agents in a department are currently online?
  phrasing_ops: 5
  slug: zoho-agentpresence-api
- description: The AgentSignatures API from Zoho — 2 operation(s) for agentsignatures.
  name: Zoho Agent Signatures API
  phrasing_intents:
  - id: getSignatures
    intent: List an agent's signatures
    question: Which signatures has an agent configured?
  - id: updateSignatures
    intent: Update an agent's signatures
    question: How do I change an agent's default signature?
  - id: updateCustomSignature
    intent: Set an agent's customized signature
    question: How do I set a customized signature for an agent?
  phrasing_ops: 3
  slug: zoho-agentsignatures-api
- description: The AgentTimeEntry API from Zoho — 3 operation(s) for agenttimeentry.
  name: Zoho Agent Time Entry API
  phrasing_intents:
  - id: getTimeEntryByAgentId
    intent: List an agent's time entries
    question: How much time has a particular agent logged on tickets or tasks?
  - id: getSummationOfTimeEntryForAgent
    intent: Summarize an agent's time entries
    question: How many hours has one agent worked across all tickets and tasks?
  - id: getTimeEntryForAgent
    intent: Get one agent time entry
    question: Can I fetch a single time entry logged by an agent?
  phrasing_ops: 3
  slug: zoho-agenttimeentry-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Appointments S API from Zoho — 2 operation(s) for appointments s.
  name: Zoho Appointments S API
  phrasing_intents:
  - id: getAppointmentsS
    intent: List appointment records
    question: What appointments are scheduled in Zoho Appointments?
  - id: putAppointmentsS
    intent: Update many appointment records at once
    question: Can I bulk update several appointments in one request?
  - id: postAppointmentsS
    intent: Create appointment records
    question: How do I add new appointments to the Appointments module?
  - id: deleteAppointmentsS
    intent: Delete appointments by ID
    question: Can I delete several appointments by their IDs?
  - id: getAppointmentById
    intent: Get one appointment
    question: What are the details of a single appointment?
  - id: updateAppointmentById
    intent: Update one appointment
    question: How do I change a single appointment's details?
  - id: deleteId
    intent: Delete one appointment
    question: Can I delete a single appointment by its ID?
  phrasing_ops: 7
  slug: zoho-appointments-s-api
- description: The Article API from Zoho — 7 operation(s) for article.
  name: Zoho Article API
  phrasing_intents:
  - id: getArticles
    intent: List knowledge base articles
    question: Which help articles are published in my knowledge base?
  - id: createArticle
    intent: Create a help article
    question: How do I add a new help article to my knowledge base?
  - id: getArticle
    intent: Get a help article
    question: How do I read the full content of one help article?
  - id: updateArticle
    intent: Update a help article
    question: How do I edit the answer in an existing help article?
  - id: checkArticlePermalinkAvailability
    intent: Check if a permalink is free
    question: Is a permalink already taken by another article?
  - id: getArticleCount
    intent: Count published articles
    question: How many articles are published in my knowledge base?
  - id: previewArticle
    intent: Preview a help article
    question: Can I see how a help article will look before publishing it?
  - id: deleteArticle
    intent: Move articles to the Recycle Bin
    question: How do I delete articles I no longer need?
  phrasing_ops: 9
  slug: zoho-article-api
- description: The ArticleAttachment API from Zoho — 4 operation(s) for articleattachment.
  name: Zoho Article Attachment API
  phrasing_intents:
  - id: removeAttachmentsFromArticleTranslation
    intent: Remove attachments from an article translation
    question: How do I detach files from a localized article translation?
  - id: uploadArticleAttachments
    intent: Upload files to the portal gallery
    question: How do I upload files to the portal gallery?
  - id: getArticleTranslationAttachments
    intent: List attachments on an article translation
    question: Which files are attached to a localized article translation?
  - id: addArticleTranslationAttachment
    intent: Upload a file to an article translation
    question: How do I attach a file to an article translation in a second language?
  - id: associateAttachmentsToArticleTranslation
    intent: Attach gallery files to a translation
    question: How do I attach files I already uploaded to the gallery to a localized article translation?
  phrasing_ops: 5
  slug: zoho-articleattachment-api
- description: The ArticleComment API from Zoho — 2 operation(s) for articlecomment.
  name: Zoho Article Comment API
  phrasing_intents:
  - id: getArticleTranslationComments
    intent: List comments on an article translation
    question: What comments have been left on a translated article?
  - id: createArticleTranslationComment
    intent: Comment on an article translation
    question: How do I leave a comment on a translated article?
  - id: getArticleTranslationComment
    intent: Get one article translation comment
    question: Can I read a single comment on a translated article?
  - id: deleteArticleTranslationComments
    intent: Delete a translation comment
    question: How do I remove a comment from a translated article?
  - id: updateArticleTranslationComment
    intent: Edit a translation comment
    question: Can I edit a comment left on a translated article?
  phrasing_ops: 5
  slug: zoho-articlecomment-api
- description: The ArticleFeedback API from Zoho — 4 operation(s) for articlefeedback.
  name: Zoho Article Feedback API
  phrasing_intents:
  - id: getArticleTranslationFeedbacks
    intent: List feedback on an article translation
    question: What comments have readers left on a translated version of an article?
  - id: getArticleFeedback
    intent: Get a feedback comment
    question: Who left a particular comment on an article?
  - id: deleteArticleFeedback
    intent: Delete a feedback comment
    question: How do I remove a comment readers left on an article?
  - id: getArticleFeedbacks
    intent: List feedback comments on an article
    question: What feedback have users left on an article?
  - id: convertFeedbackToTicket
    intent: Convert feedback into a help desk ticket
    question: How do I turn a reader's comment into a help desk ticket?
  phrasing_ops: 5
  slug: zoho-articlefeedback-api
- description: The ArticleTranslation API from Zoho — 11 operation(s) for articletranslation.
  name: Zoho Article Translation API
  phrasing_intents:
  - id: getArticleTranslationPermalinks
    intent: Get a translation's permalinks
    question: What are the primary and secondary permalinks of a solution translation?
  - id: dislikeArticleTranslation
    intent: Dislike a translation
    question: Can a user give a negative reaction to a solution translation?
  - id: updateArticleTranslationPermalink
    intent: Update a translation's permalink
    question: Can I change the permalink of a solution translation and keep the old one?
  - id: getArticleTranslations
    intent: List an article's translations
    question: Which languages are available for translating a solution article?
  - id: createArticleTranslation
    intent: Translate an article
    question: How do I add a translated version of a solution article?
  - id: searchArticleTranslations
    intent: Search article translations
    question: Can I search the text of solution article translations across languages?
  - id: downloadArticleTranslationAttachment
    intent: Download an attachment from a translation
    question: How do I download an attachment attached to a solution translation?
  - id: deleteArticleTranslation
    intent: Trash a translation
    question: How do I move a solution translation to the trash?
  phrasing_ops: 12
  slug: zoho-articletranslation-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Attachments API from Zoho — 2 operation(s) for attachments.
  name: Zoho Attachments API
  phrasing_intents:
  - id: getAttachmentById
    intent: Download an attachment file
    question: How do I download the actual file behind an attachment?
  - id: deleteAttachment
    intent: Delete a link attachment
    question: How do I remove a link attachment from a record?
  - id: getAttachments
    intent: List attachments on a record
    question: What attachments are attached to a record?
  - id: uploadAttachment
    intent: Upload a file or URL attachment
    question: How do I attach a file to a record?
  phrasing_ops: 4
  slug: zoho-attachments-api
- description: The AutomationEngine API from Zoho — 3 operation(s) for automationengine.
  name: Zoho Automation Engine API
  phrasing_intents:
  - id: getSupportedActionsEngine
    intent: List an engine's supported actions
    question: Which actions can an AutomationEngine run?
  - id: getSupportedModulesOfEngine
    intent: List modules an engine supports
    question: What modules does an AutomationEngine support?
  - id: getSupportedEventsOfModule
    intent: List events a module supports
    question: Which events can a module trigger?
  phrasing_ops: 3
  slug: zoho-automationengine-api
- description: The AutomationFeatureCount API from Zoho — 1 operation(s) for automationfeaturecount.
  name: Zoho Automation Feature Count API
  phrasing_intents:
  - id: getUsedCountForAutomationFeature
    intent: Get the used count of an automation feature
    question: How many workflows are used in a department?
  phrasing_ops: 1
  slug: zoho-automationfeaturecount-api
- description: The Backup API from Zoho — 3 operation(s) for backup.
  name: Zoho Backup API
  phrasing_intents:
  - id: initiateBulkExport
    intent: Export a module's records in bulk
    question: How do I export all contacts from Zoho CRM to a ZIP file?
  - id: getBulkExport
    intent: Check a bulk export's status
    question: Has my bulk export finished yet?
  - id: downloadBulkExportFile
    intent: Download a bulk export ZIP file
    question: How do I download the ZIP file from a bulk export?
  phrasing_ops: 3
  slug: zoho-backup-api
- description: The Badge API from Zoho — 4 operation(s) for badge.
  name: Zoho Badge API
  phrasing_intents:
  - id: getBadges
    intent: List default and custom badges
    question: What badges are available to give users?
  - id: getUserBadges
    intent: List a user's badges
    question: Which badges has a particular user earned?
  - id: associateBadgesToUsers
    intent: Give badges to a user
    question: How do I award a badge to a user?
  - id: dissociateBadgesFromUsers
    intent: Remove badges from a user
    question: How do I take a badge away from a user?
  phrasing_ops: 4
  slug: zoho-badge-api
- description: The blueprints API from Zoho — 6 operation(s) for blueprints.
  name: Zoho Blueprints API
  phrasing_intents:
  - id: getBluePrints
    intent: List blueprints in a module
    question: Which blueprints exist in a module?
  - id: createBlueprint
    intent: Create a blueprint
    question: How do I create a new workflow blueprint?
  - id: reorderBlueprints
    intent: Reorder blueprints in a module
    question: Can I change the order of blueprints in a module?
  - id: getAppliedBlueprintDetailsForTicket
    intent: Get the blueprint applied to a ticket
    question: Which blueprint is applied to a ticket?
  - id: getBlueprint
    intent: Get a blueprint's details
    question: What states and transitions does a blueprint have?
  - id: deleteBlueprint
    intent: Delete a blueprint
    question: How do I delete a blueprint?
  - id: updateBlueprint
    intent: Update a blueprint
    question: Can I rename an existing blueprint?
  - id: revokeBlueprintForAllEntities
    intent: Revoke a blueprint from all entities
    question: How do I revoke a blueprint from every entity using it?
  phrasing_ops: 9
  slug: zoho-blueprints-api
- description: The blueprintTransitions API from Zoho — 2 operation(s) for blueprinttransitions.
  name: Zoho Blueprint Transitions API
  phrasing_intents:
  - id: viewTemporaryTransitionDraftAttachment
    intent: View an attachment on a draft transition
    question: How do I see the file a user attached to a draft transition?
  - id: deleteTransitionDraftTemporaryAttachment
    intent: Delete an attachment from a draft transition
    question: How do I remove a file from a draft transition?
  phrasing_ops: 2
  slug: zoho-blueprinttransitions-api
- description: The BugInteg API from Zoho — 1 operation(s) for buginteg.
  name: Zoho Bug Integ API
  phrasing_intents:
  - id: getBugLinkedTicketDetails
    intent: Get tickets linked to a bug
    question: Which support tickets are linked to a bug?
  phrasing_ops: 1
  slug: zoho-buginteg-api
- baseURL: https://analyticsapi.zoho.com
  baseurl_source: spec
  description: Asynchronous operations for exporting data in bulk.
  name: Zoho Bulk Export - Asynchronous API
  phrasing_intents:
  - id: createExportJobSQLQuery
    intent: Export workspace data with an SQL query
    question: How do I export data from a workspace using an SQL SELECT statement?
  - id: createExportJobViewId
    intent: Export a view's data by view ID
    question: Can I export a view's data by its view ID instead of a SQL query?
  - id: getExportJobDetails
    intent: Check the status of an export job
    question: Has my export job finished yet?
  - id: downloadExportedData
    intent: Download exported data from a job
    question: How do I download the data once an export job completes?
  phrasing_ops: 4
  slug: zoho-bulk-export-asynchronous-api
- baseURL: https://analyticsapi.zoho.com
  baseurl_source: spec
  description: Synchronous operations for exporting data.
  name: Zoho Bulk Export - Synchronous API
  phrasing_intents:
  - id: exportDataView
    intent: Export data from a view synchronously
    question: How do I pull the rows of a view into a file?
  phrasing_ops: 1
  slug: zoho-bulk-export-synchronous-api
- baseURL: https://analyticsapi.zoho.com
  baseurl_source: spec
  description: Asynchronous operations for importing data in bulk.
  name: Zoho Bulk Import - Asynchronous API
  phrasing_intents:
  - id: createImportJobNewTable
    intent: Import data into a new table asynchronously
    question: How do I load a CSV into a new table in Zoho Analytics without waiting?
  - id: createImportJobExistingTable
    intent: Import data into an existing table asynchronously
    question: Can I append data to a table that already exists?
  - id: getImportJobDetails
    intent: Check the status of an import job
    question: Has my asynchronous import finished?
  phrasing_ops: 3
  slug: zoho-bulk-import-asynchronous-api
- baseURL: https://analyticsapi.zoho.com
  baseurl_source: spec
  description: Operations for importing large data files in batches.
  name: Zoho Bulk Import - Batch API
  phrasing_intents:
  - id: batchImportNewTable
    intent: Import data into a new table
    question: How do I bulk import a large CSV into a new table?
  - id: batchImportExistingTable
    intent: Import data into an existing table
    question: How do I append a large file to an existing table?
  phrasing_ops: 2
  slug: zoho-bulk-import-batch-api
- baseURL: https://analyticsapi.zoho.com
  baseurl_source: spec
  description: Synchronous operations for importing data.
  name: Zoho Bulk Import - Synchronous API
  phrasing_intents:
  - id: importDataNewTable
    intent: Create a new table and import data into it
    question: How do I create a new table and load data into it in one synchronous call?
  - id: importDataExistingTable
    intent: Import data into an existing table
    question: How do I load new rows into a table that already exists?
  phrasing_ops: 2
  slug: zoho-bulk-import-synchronous-api
- description: The Call API from Zoho — 8 operation(s) for call.
  name: Zoho Call API
  phrasing_intents:
  - id: bulkUpdateCalls
    intent: Update many calls at once
    question: How do I change the same custom field on several calls in one request?
  - id: getCall
    intent: Get a call
    question: What are the details of a specific call?
  - id: updateCall
    intent: Update a call
    question: How do I change the subject, owner or status of a call?
  - id: deleteCall
    intent: Move calls to the Recycle Bin
    question: How do I move calls to the Recycle Bin?
  - id: clearLiveCallMapping
    intent: Clear the live call mapping from an activity
    question: How do I unlink a live call from an activity?
  - id: getCalls
    intent: List calls in a department
    question: What calls have been logged in a department?
  - id: createCall
    intent: Add a call to the help desk
    question: How do I log a new call for a ticket?
  - id: deleteSpamCalls
    intent: Delete specific spam calls
    question: How do I permanently delete a few spam calls?
  phrasing_ops: 10
  slug: zoho-call-api
- description: The CallComments API from Zoho — 3 operation(s) for callcomments.
  name: Zoho Call Comments API
  phrasing_intents:
  - id: getCallComment
    intent: Get one comment on a call
    question: Can I read a single comment left on a call?
  - id: updateCallComment
    intent: Edit a comment on a call
    question: Can I edit a comment someone left on a call?
  - id: getCallComments
    intent: List comments on a call
    question: What comments have been left on a call?
  - id: createCallComment
    intent: Add a comment to a call
    question: How do I leave a comment on a call?
  phrasing_ops: 4
  slug: zoho-callcomments-api
- description: The Channel API from Zoho — 3 operation(s) for channel.
  name: Zoho Channel API
  phrasing_intents:
  - id: getChannelPhoto
    intent: Get a channel's logo
    question: How do I get the logo image for a channel?
  - id: getChannelByCode
    intent: Get a channel's details
    question: What are the details of a given channel?
  - id: getChannels
    intent: List configured channels
    question: Which channels are installed on my account?
  phrasing_ops: 3
  slug: zoho-channel-api
- description: The Community API from Zoho — 6 operation(s) for community.
  name: Zoho Community API
  phrasing_intents:
  - id: getCommunityTopicAttachment
    intent: Download a file attached to a forum topic
    question: How do I download an attachment that was posted on a community forum topic?
  - id: getCommunityTopicVotersTrend
    intent: Get the voting trend for a forum topic
    question: How has the number of votes on a community topic changed over time?
  - id: deleteCommunityTopic
    intent: Move a forum topic to the trash
    question: How do I delete a community forum topic?
  - id: getCommunityTopicReplyAttachment
    intent: Download a file attached to a reply on a forum topic
    question: How do I download an attachment from a reply on a community topic?
  - id: lockCommunityTopic
    intent: Lock a forum topic to prevent replies
    question: How do I lock a community forum topic so no one can reply?
  - id: getCommunityTopicCommentAttachment
    intent: Download a file attached to a comment on a forum topic
    question: How do I download an attachment from a comment on a community topic?
  phrasing_ops: 6
  slug: zoho-community-api
- description: The CommunityAttachment API from Zoho — 2 operation(s) for communityattachment.
  name: Zoho Community Attachment API
  phrasing_intents:
  - id: addCommunityAttachment
    intent: Upload a file to the community
    question: How do I attach a file to a community post?
  - id: getUnassociatedCommunityAttachment
    intent: Download an unsaved community attachment
    question: Can I fetch an attachment I uploaded to a community post that hasn't been saved yet?
  phrasing_ops: 2
  slug: zoho-communityattachment-api
- description: The CommunityCategory API from Zoho — 8 operation(s) for communitycategory.
  name: Zoho Community Category API
  phrasing_intents:
  - id: disableCommunityCategory
    intent: Disable a community category or forum
    question: How do I stop users from posting in a community category?
  - id: enableCommunityCategory
    intent: Enable a community category or forum
    question: How do I turn a disabled community category back on?
  - id: getCommunityCategory
    intent: List community categories
    question: Which community categories exist?
  - id: followCommunityCategory
    intent: Follow a community category or forum
    question: How do I follow a community category?
  - id: unfollowCommunityCategory
    intent: Unfollow a community category or forum
    question: How do I stop following a community category?
  - id: getCommunityCategoryFollowers
    intent: List followers of a community category
    question: Who is following a community category?
  - id: getACategoryByPermalink
    intent: Get a community category by permalink
    question: How do I find a community category from its permalink?
  - id: getACategory
    intent: Get a community category by its ID
    question: What are the details of the community category with a given category ID?
  phrasing_ops: 8
  slug: zoho-communitycategory-api
- description: The CommunityComment API from Zoho — 15 operation(s) for communitycomment.
  name: Zoho Community Comment API
  phrasing_intents:
  - id: markACommentAsSpam
    intent: Report a community comment as spam
    question: Can I flag a forum comment as spam?
  - id: markAllCommentsAsSpam
    intent: Mark several comments as spam at once
    question: Can I report a batch of comments as spam in one call?
  - id: restoreCommunityTrashedComments
    intent: Restore comments from the trash
    question: How do I bring back comments that were trashed from forum topics?
  - id: getCommunityTopicModerationComments
    intent: List comments awaiting moderation
    question: Which forum comments are waiting for me to approve or reject?
  - id: deleteCommunityTopicComments
    intent: Permanently delete comments from the trash
    question: How do I permanently delete comments that are already in the trash?
  - id: getCommunityCommentViewCount
    intent: Count comments in a view
    question: How many comments exist in a particular view?
  - id: getCommunityTopicComment
    intent: Get one community topic comment
    question: How do I read a single comment on a forum topic?
  - id: updateCommunityTopicComment
    intent: Edit a published forum comment
    question: How do I edit a comment I already posted on a forum topic?
  phrasing_ops: 17
  slug: zoho-communitycomment-api
- description: The CommunityPreferences API from Zoho — 2 operation(s) for communitypreferences.
  name: Zoho Community Preferences API
  phrasing_intents:
  - id: getCommunityPreferences
    intent: Get the user community's portal settings
    question: What settings are defined for the user community in my help desk portal?
  - id: updateCommunityPreferences
    intent: Set the user community's portal settings
    question: How do I change the landing page shown on the community portal?
  - id: getModerationCounts
    intent: Get community topic and comment moderation stats
    question: How many topics and comments are waiting for moderation in the community?
  phrasing_ops: 3
  slug: zoho-communitypreferences-api
- description: The CommunityTopic API from Zoho — 32 operation(s) for communitytopic.
  name: Zoho Community Topic API
  phrasing_intents:
  - id: unmoderateCommunityTopic
    intent: Unmoderate a single forum topic
    question: How do I publish comments on one topic that was under moderation?
  - id: getAllCommunityTopics
    intent: List forum topics
    question: What topics are in my community?
  - id: addCommunityTopic
    intent: Create a forum topic
    question: How do I post a new discussion topic in a community category?
  - id: deleteTrashedCommunityTopics
    intent: Permanently delete forum topics from trash
    question: How do I permanently remove topics that were moved to trash?
  - id: addTagsToCommunityTopic
    intent: Add tags to a forum topic
    question: How do I tag an existing forum topic?
  - id: approveTopics
    intent: Approve pending forum topics
    question: How do I publish the forum topics waiting for moderation?
  - id: markATopicAsSpam
    intent: Report a forum topic as spam
    question: How do I flag a single forum topic as spam?
  - id: updateDraftedCommunityTopic
    intent: Update a forum topic draft
    question: How do I edit a draft of a forum topic I haven't posted yet?
  phrasing_ops: 36
  slug: zoho-communitytopic-api
- description: The CommunityUser API from Zoho — 6 operation(s) for communityuser.
  name: Zoho Community User API
  phrasing_intents:
  - id: getCommunityUserInfo
    intent: Get a community user's details
    question: What are the details of a user in the community?
  - id: updateCommunityUserInfo
    intent: Moderate a community user
    question: How do I mark a community user as moderated?
  - id: getAllCommunityUserFollowers
    intent: List a community user's followers
    question: Who is following a community user?
  - id: unmoderateCommunityUsers
    intent: Unmoderate several community users
    question: How do I stop moderating a batch of community users?
  - id: getAllCommunityModeratedUsers
    intent: List moderated community users
    question: Which community users are currently moderated?
  - id: updateFollowersToCommunityUser
    intent: Follow a community user
    question: How do I follow another community user?
  - id: updateUnFollowersToCommunityUser
    intent: Unfollow a community user
    question: How do I stop following a community user?
  phrasing_ops: 7
  slug: zoho-communityuser-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Composite Requests API from Zoho — 1 operation(s) for composite requests.
  name: Zoho Composite Requests API
  phrasing_intents:
  - id: composite
    intent: Send several API requests in one call
    question: Can I bundle several Zoho API requests into a single call?
  phrasing_ops: 1
  slug: zoho-composite-requests-api
- description: The Contact API from Zoho — 23 operation(s) for contact.
  name: Zoho Contact API
  phrasing_intents:
  - id: getContactsUnderProduct
    intent: List contacts linked to a product
    question: Which contacts are associated with a given product?
  - id: inviteContactsAsEndUser
    intent: Invite contacts as end-users to a help center
    question: How do I invite several contacts to my help center?
  - id: deleteContactPhoto
    intent: Remove a contact's display picture
    question: How do I remove a contact's photo?
  - id: getContactStatistics
    intent: Get overall statistics for a contact
    question: What overall statistics exist for a contact?
  - id: dissociateAccountsWithContact
    intent: Dissociate several accounts from a contact
    question: How do I unlink multiple accounts from a contact?
  - id: deleteContact
    intent: Move contacts to the Recycle Bin
    question: How do I move contacts to the Recycle Bin?
  - id: dissociateAccountWithContact
    intent: Dissociate one account from a contact
    question: How do I unlink a single account from a contact?
  - id: getContactActivationStatusAcrossHelpCenters
    intent: Check a contact's help center activation status
    question: Is a contact activated in each help center they belong to?
  phrasing_ops: 25
  slug: zoho-contact-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Contact Roles API from Zoho — 2 operation(s) for contact roles.
  name: Zoho Contact Roles API
  phrasing_intents:
  - id: getAssociatedContactRoles
    intent: List the contacts on a deal and their roles
    question: Which contacts are associated with a deal and what roles do they play?
  - id: upsertContactRoleRelations
    intent: Add or update several contact roles on a deal
    question: How do I bulk add or replace the contacts on a deal?
  - id: deleteContactRoleRelations
    intent: Remove several contact roles from a deal
    question: How do I unlink multiple contacts from a deal at once?
  - id: getDealContactRoleForContact
    intent: Get one contact's role on a deal
    question: What role does a specific contact hold on a deal?
  - id: associateContactRoleToDeal
    intent: Assign a role to a contact on a deal
    question: How do I mark a contact as the decision maker on a deal?
  - id: deleteContactRoleRelation
    intent: Remove a contact from a deal
    question: How do I unlink a contact from a deal?
  phrasing_ops: 6
  slug: zoho-contact-roles-api
- description: The ContactAttachment API from Zoho — 2 operation(s) for contactattachment.
  name: Zoho Contact Attachment API
  phrasing_intents:
  - id: getContactAttachments
    intent: List files attached to a contact
    question: Which files have been attached to a particular contact?
  - id: createContactAttachment
    intent: Attach a file to a contact
    question: How do I attach a document to a contact?
  - id: deleteContactAttachment
    intent: Remove an attachment from a contact
    question: How do I remove a file from a contact?
  phrasing_ops: 3
  slug: zoho-contactattachment-api
- description: The ContactComments API from Zoho — 2 operation(s) for contactcomments.
  name: Zoho Contact Comments API
  phrasing_intents:
  - id: getContactComments
    intent: List comments on a contact
    question: What has been written on a contact's record?
  - id: createContactComment
    intent: Add a comment to a contact
    question: How do I add a note to a contact?
  - id: getContactComment
    intent: Get one comment on a contact
    question: What does a specific comment on a contact say?
  - id: updateContactComment
    intent: Edit a contact comment
    question: Can I change what a comment on a contact says?
  - id: deleteContactComment
    intent: Delete a contact comment
    question: How do I remove a comment from a contact?
  phrasing_ops: 5
  slug: zoho-contactcomments-api
- description: The ContactDeduplication API from Zoho — 3 operation(s) for contactdeduplication.
  name: Zoho Contact Deduplication API
  phrasing_intents:
  - id: getDuplicateContactFieldValueCounts
    intent: Count duplicate values for a field
    question: How many duplicate contacts share the same email address?
  - id: getDefaultFieldNameForContactDeduplication
    intent: Get the default deduplication field
    question: Which field is set as the default for deduplicating contacts?
  - id: setDefaultFieldNameForContactDeduplication
    intent: Set the default deduplication field
    question: How do I make email the default field for deduplicating contacts?
  - id: listGroupedDuplicateContacts
    intent: List duplicate contacts grouped by field values
    question: Which contacts are duplicates of each other for a given field value?
  phrasing_ops: 4
  slug: zoho-contactdeduplication-api
- description: The ContactFollowers API from Zoho — 3 operation(s) for contactfollowers.
  name: Zoho Contact Followers API
  phrasing_intents:
  - id: removeContactFollowers
    intent: Remove followers from a contact
    question: How do I stop certain users from following a contact?
  - id: addContactFollowers
    intent: Add followers to a contact
    question: How do I let other users follow a contact?
  - id: getContactFollowers
    intent: List a contact's followers
    question: Who is following a particular contact?
  phrasing_ops: 3
  slug: zoho-contactfollowers-api
- description: The ContactProfile API from Zoho — 1 operation(s) for contactprofile.
  name: Zoho Contact Profile API
  phrasing_intents:
  - id: getContactProfiles
    intent: List a contact's profiles across channels
    question: Which social media and messaging profiles are linked to a contact?
  phrasing_ops: 1
  slug: zoho-contactprofile-api
- description: The ContactTimeEntry API from Zoho — 2 operation(s) for contacttimeentry.
  name: Zoho Contact Time Entry API
  phrasing_intents:
  - id: getSummationOfTimeEntryForContact
    intent: Summarize a contact's time entries
    question: How many hours has a contact logged across tickets or tasks?
  - id: getContactTimeEntries
    intent: List a contact's time entries
    question: What time did a contact log on tickets or tasks?
  phrasing_ops: 2
  slug: zoho-contacttimeentry-api
- description: The Contract API from Zoho — 4 operation(s) for contract.
  name: Zoho Contract API
  phrasing_intents:
  - id: updateMany
    intent: Update several contracts at once
    question: How do I change the same field on many contracts in one request?
  - id: getContracts
    intent: List contracts
    question: Which contracts exist in my helpdesk?
  - id: createContract
    intent: Create a contract
    question: How do I create a new contract for an account?
  - id: getContract
    intent: Get a contract
    question: How do I look up one contract by ID?
  - id: updateContract
    intent: Update a contract
    question: How do I change an existing contract's end date?
  - id: getContractsCount
    intent: Count contracts in a view and department
    question: How many contracts are in a custom view for a department?
  phrasing_ops: 6
  slug: zoho-contract-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Coql API from Zoho — 1 operation(s) for coql.
  name: Zoho Coql API
  phrasing_intents:
  - id: executeCOQLQuery
    intent: Run a COQL select query
    question: How do I fetch records with a COQL select query?
  phrasing_ops: 1
  slug: zoho-coql-api
- description: The CountriesAndLanguages API from Zoho — 3 operation(s) for countriesandlanguages.
  name: Zoho Countries And Languages API
  phrasing_intents:
  - id: getAllCountries
    intent: List countries available for locales
    question: Which countries can I set as a locale in Zoho Desk?
  - id: getAllLanguages
    intent: List languages available for locales
    question: Which languages can I set as a locale in Zoho Desk?
  - id: getAllTimeZones
    intent: List time zones available for locales
    question: Which time zones can I set as a locale in Zoho Desk?
  phrasing_ops: 3
  slug: zoho-countriesandlanguages-api
- description: The CustomerHappiness API from Zoho — 1 operation(s) for customerhappiness.
  name: Zoho Customer Happiness API
  phrasing_intents:
  - id: GetCustomerHappinessLinkHolder
    intent: Get a placeholder for the customer feedback link
    question: How do I get a customer feedback link to insert into my reply email?
  phrasing_ops: 1
  slug: zoho-customerhappiness-api
- description: The CustomView API from Zoho — 7 operation(s) for customview.
  name: Zoho Custom View API
  phrasing_intents:
  - id: updateRecentView
    intent: Record the last view a user opened
    question: How do I mark a view as the one a user last accessed?
  - id: addStarredView
    intent: Star a view for quick access
    question: How do I star a view so I can open it quickly?
  - id: getRecentView
    intent: Get the view a user last opened
    question: Which view did a user open most recently?
  - id: removeStarredView
    intent: Unstar a view
    question: How do I stop a view from being starred?
  - id: updateStarredViewOrder
    intent: Reorder starred views
    question: How do I change the order of my starred views?
  - id: getViews
    intent: List views in a module
    question: What views are configured in a module?
  - id: getStarredViews
    intent: List starred views
    question: Which views have I starred?
  phrasing_ops: 7
  slug: zoho-customview-api
- description: The DashboardMetrics API from Zoho — 8 operation(s) for dashboardmetrics.
  name: Zoho Dashboard Metrics API
  phrasing_intents:
  - id: getOnholdTickets
    intent: Count tickets on hold
    question: How many tickets are currently on hold?
  - id: getSolvedTickets
    intent: Count resolved tickets
    question: How many tickets were resolved in a given period?
  - id: getBacklogTickets
    intent: Count unresolved tickets
    question: How many tickets have remained unresolved over a period?
  - id: getReopenedTickets
    intent: Count reopened tickets
    question: How many tickets were reopened in a period?
  - id: getResolutionTime
    intent: List ticket resolution times
    question: How long does it take to resolve tickets on average?
  - id: getCreatedTickets
    intent: Count tickets created
    question: How many tickets were created in a period?
  - id: getResponseCount
    intent: Count agent responses
    question: How many responses have agents sent in a period?
  - id: getResponseTime
    intent: List ticket response times
    question: How long does it take agents to respond to tickets?
  phrasing_ops: 8
  slug: zoho-dashboardmetrics-api
- description: The Dashboards API from Zoho — 1 operation(s) for dashboards.
  name: Zoho Dashboards API
  phrasing_intents:
  - id: getDashboard
    intent: Get a dashboard
    question: How do I fetch one dashboard by its ID?
  phrasing_ops: 1
  slug: zoho-dashboards-api
- baseURL: https://analyticsapi.zoho.com
  baseurl_source: spec
  description: Data APIs are used to perform addition, update, deletion actions on Zoho Analytics tables.
  name: Zoho Data APIs API
  phrasing_intents:
  - id: addRow
    intent: Add a row to a Zoho Analytics table
    question: How do I add a new row to a Zoho Analytics table?
  - id: updateRows
    intent: Update rows in a Zoho Analytics table
    question: How do I edit existing rows in a Zoho Analytics table?
  - id: deleteRows
    intent: Delete rows from a Zoho Analytics table
    question: How do I delete rows from a Zoho Analytics table?
  phrasing_ops: 3
  slug: zoho-data-apis-api
- description: The Department API from Zoho — 11 operation(s) for department.
  name: Zoho Department API
  phrasing_intents:
  - id: associateAgentsToDepartment
    intent: Add agents to a department
    question: How do I assign several agents to a department at once?
  - id: getDepartment
    intent: Get a department's details
    question: What are the details of a particular department?
  - id: updateDepartment
    intent: Update a department's settings
    question: How do I rename a department in the help center?
  - id: getDepartmentLogo
    intent: Get a department's logo
    question: What logo is set for a department?
  - id: updateDepartmentLogo
    intent: Upload a logo for a department
    question: How do I upload a new logo for a department?
  - id: deleteDepartmentLogo
    intent: Remove a department's logo
    question: How do I clear the logo from a department?
  - id: enableDepartment
    intent: Enable a disabled department
    question: How do I turn a disabled department back on?
  - id: disableDepartment
    intent: Disable a department
    question: How do I turn off a department in the help desk portal?
  phrasing_ops: 15
  slug: zoho-department-api
- description: The DependencyMappings API from Zoho — 2 operation(s) for dependencymappings.
  name: Zoho Dependency Mappings API
  phrasing_intents:
  - id: getAvailableDepMappings
    intent: List fields available for dependency mapping
    question: Which parent and child fields can I map as dependencies in a layout?
  - id: getDependencyMappingsByLayoutId
    intent: List configured dependency mappings
    question: Which dependency mappings are already configured in a layout?
  phrasing_ops: 2
  slug: zoho-dependencymappings-api
- description: The DisplayEntity API from Zoho — 1 operation(s) for displayentity.
  name: Zoho Display Entity API
  phrasing_intents:
  - id: displayEntity
    intent: Open a record in an agent's browser
    question: How does an agent's browser open a ticket automatically?
  phrasing_ops: 1
  slug: zoho-displayentity-api
- description: The DomainMapping API from Zoho — 5 operation(s) for domainmapping.
  name: Zoho Domain Mapping API
  phrasing_intents:
  - id: getDomain
    intent: Get a help desk domain
    question: What are the details of a domain in my help desk?
  - id: deleteUnusedDomain
    intent: Delete an unused help desk domain
    question: How do I remove a domain from my help desk that I no longer use?
  - id: applyDomain
    intent: Map a domain to the default portal
    question: How do I map a domain to my help desk's default portal?
  - id: listDomains
    intent: List domains in the help desk
    question: Which domains are configured in my help desk?
  - id: addDomain
    intent: Add a domain to the help desk
    question: How do I add a new domain to my help desk?
  - id: verifyDomain
    intent: Verify a help desk domain
    question: How do I verify a domain in my help desk?
  - id: resetCurrentDomain
    intent: Reset the default portal's domain
    question: How do I reset the current domain of the default portal?
  phrasing_ops: 7
  slug: zoho-domainmapping-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Email Drafts API from Zoho — 2 operation(s) for email drafts.
  name: Zoho Email Drafts API
  phrasing_intents:
  - id: getEmailDrafts
    intent: List email drafts for a record
    question: Which email drafts are saved for a contact or lead?
  - id: createEmailDrafts
    intent: Save email drafts for a record
    question: How do I save a draft email for a contact or lead?
  - id: getEmailDraft
    intent: Get an email draft
    question: What are the details of one saved email draft?
  - id: updateEmailDrafts
    intent: Update an email draft
    question: How do I edit a saved email draft?
  - id: deleteEmailDrafts
    intent: Delete an email draft
    question: How do I delete a saved email draft?
  phrasing_ops: 5
  slug: zoho-email-drafts-api
- description: The EmailFailureAlert API from Zoho — 1 operation(s) for emailfailurealert.
  name: Zoho Email Failure Alert API
  phrasing_intents:
  - id: getEmailFailureAlerts
    intent: List email delivery failure alerts
    question: Which emails failed to deliver in a department?
  - id: clearEmailFailureAlerts
    intent: Clear email delivery failure alerts
    question: How do I clear all email delivery failure alerts for a department?
  phrasing_ops: 2
  slug: zoho-emailfailurealert-api
- baseURL_template: https://www.zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Emails Sharing Details API from Zoho — 1 operation(s) for emails sharing details.
  name: Zoho Emails Sharing Details API
  phrasing_intents:
  - id: getEmailSharingDetail
    intent: Get who a record's emails can be shared with
    question: Who is allowed to share the emails on a record?
  phrasing_ops: 1
  slug: zoho-emails-sharing-details-api
- baseURL: https://analyticsapi.zoho.com
  baseurl_source: spec
  description: Embed APIs let you dynamically integrate Zoho Analytics reports and dashboards into your websites and applications.
  name: Zoho Embed APIs API
  phrasing_intents:
  - id: getViewUrl
    intent: Get a public URL to view a report
    question: How do I get a shareable link to a Zoho Analytics report?
  - id: getEmbedUrl
    intent: Get an embed URL for a report
    question: How do I embed a report into a webpage?
  - id: getPrivateUrl
    intent: Get a private link to a report
    question: How do I get a private link to a report that only I can access?
  - id: createPrivateUrl
    intent: Create a private link to a report
    question: How do I create a private link to a report for a colleague?
  - id: removePrivateAccess
    intent: Remove private access to a report
    question: How do I revoke a private link to a report?
  - id: makeViewsPublic
    intent: Make a report publicly accessible
    question: How do I make a report public so anyone can view it?
  - id: removePublicPermission
    intent: Remove public access to a report
    question: How do I take a public report offline?
  - id: getPublishConfigurations
    intent: Get a report's publish settings
    question: What publish settings are configured for a report?
  phrasing_ops: 15
  slug: zoho-embed-apis-api
- description: The EntityBlueprints API from Zoho — 2 operation(s) for entityblueprints.
  name: Zoho Entity Blueprints API
  phrasing_intents:
  - id: deleteDuringActionTransitionDraft
    intent: Discard a draft transition on a ticket
    question: How do I clear the draft of a transition on a ticket?
  - id: saveDuringActionTransitionDraft
    intent: Save a draft transition on a ticket
    question: How do I save a draft of a transition on a ticket?
  phrasing_ops: 2
  slug: zoho-entityblueprints-api
- description: The Event API from Zoho — 7 operation(s) for event.
  name: Zoho Event API
  phrasing_intents:
  - id: getEvents
    intent: List events in a department
    question: How do I list events for a help desk department?
  - id: createEvent
    intent: Create an event on a ticket
    question: How do I log a new event on a help desk ticket?
  - id: getEvent
    intent: Get one event
    question: What are the details of a single event?
  - id: updateEvent
    intent: Update an event
    question: How do I change the owner or status of an existing event?
  - id: deleteSpamEvents
    intent: Delete specific spam events
    question: How do I delete a list of spam events?
  - id: bulkUpdateEvents
    intent: Update a field across many events
    question: How do I change a custom field value on many events at once?
  - id: deleteEvent
    intent: Move events to the Recycle Bin
    question: How do I move events to the Recycle Bin?
  - id: getEventsByTicket
    intent: List events on a ticket
    question: What events have been logged on a ticket?
  phrasing_ops: 9
  slug: zoho-event-api
- description: The EventComments API from Zoho — 2 operation(s) for eventcomments.
  name: Zoho Event Comments API
  phrasing_intents:
  - id: getEventComments
    intent: List comments on an event
    question: What comments have been left on an event?
  - id: createEventComment
    intent: Comment on an event
    question: How do I leave a comment on an event?
  - id: getEventComment
    intent: Get one event comment
    question: How do I read a single comment on an event?
  - id: updateEventComment
    intent: Edit an event comment
    question: How do I edit a comment I already posted on an event?
  phrasing_ops: 4
  slug: zoho-eventcomments-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Events API from Zoho — 1 operation(s) for events.
  name: Zoho Events API
  phrasing_intents:
  - id: cancelMeetings
    intent: Cancel a meeting and email participants
    question: How do I cancel a meeting and send the cancellation email to attendees?
  phrasing_ops: 1
  slug: zoho-events-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Features API from Zoho — 2 operation(s) for features.
  name: Zoho Features API
  phrasing_intents:
  - id: getFeatureDetails
    intent: List feature details for the current edition
    question: Which features are available in my current Zoho edition?
  - id: getFeatureSepcificDetails
    intent: Get details of one feature
    question: What does a single feature offer in my current edition?
  phrasing_ops: 2
  slug: zoho-features-api
- description: The Field API from Zoho — 4 operation(s) for field.
  name: Zoho Field API
  phrasing_intents:
  - id: getField
    intent: Get a custom field
    question: How do I look up one custom field by its ID?
  - id: updateField
    intent: Edit a custom field
    question: Can I rename or change a custom field's type?
  - id: getFieldPermissions
    intent: Get a field's profile permissions
    question: Which profiles can see or edit a given field?
  - id: updateFieldPermissions
    intent: Update a field's profile permissions
    question: Can I restrict which profiles can edit a field?
  - id: getCustomFieldCount
    intent: Count custom fields in a module
    question: How many custom fields are allowed in a module?
  - id: getFields
    intent: List a module's fields
    question: What fields are defined in a module?
  - id: createField
    intent: Create a custom field
    question: How do I add a custom field to Contacts?
  phrasing_ops: 7
  slug: zoho-field-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Files API from Zoho — 1 operation(s) for files.
  name: Zoho Files API
  phrasing_intents:
  - id: uploadFiles
    intent: Upload a file to Zoho Files
    question: How do I upload a file so I can attach it to a CRM record?
  - id: getFile
    intent: Download a file from Zoho Files
    question: How do I download a file I uploaded to Zoho Files?
  phrasing_ops: 2
  slug: zoho-files-api
- description: The Finance API from Zoho — 6 operation(s) for finance.
  name: Zoho Finance API
  phrasing_intents:
  - id: getInvoices
    intent: List invoices
    question: How do I list invoices in Zoho Finance?
  - id: getEstimates
    intent: List estimates
    question: How do I list estimates?
  - id: updateEstimateStatus
    intent: Change an estimate's status
    question: How do I mark an estimate as sent or declined?
  - id: updateInvoiceStatus
    intent: Change an invoice's status
    question: How do I mark an invoice as paid or void?
  - id: markInvoicesAsSent
    intent: Mark invoices as sent
    question: How do I mark several invoices as sent?
  - id: getTicketsForInvoiceId
    intent: Get tickets linked to an invoice
    question: Which tickets are linked to an invoice?
  phrasing_ops: 6
  slug: zoho-finance-api
- description: The Followers API from Zoho — 4 operation(s) for followers.
  name: Zoho Followers API
  phrasing_intents:
  - id: getEntityFollowersCount
    intent: Count followers of a record
    question: How many people follow a particular account or contact?
  - id: getEntityFollowers
    intent: List followers of a record
    question: Who is following a given account or contact?
  - id: unfollowEntity
    intent: Stop following a record
    question: How do I unfollow an account or contact?
  - id: followEntity
    intent: Follow a record
    question: How do I follow an account or contact?
  phrasing_ops: 4
  slug: zoho-followers-api
- description: The GenericAction API from Zoho — 1 operation(s) for genericaction.
  name: Zoho Generic Action API
  phrasing_intents:
  - id: executeAction
    intent: Execute an action on entities
    question: How do I run a saved action on several records at once?
  phrasing_ops: 1
  slug: zoho-genericaction-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Global Picklists API from Zoho — 3 operation(s) for global picklists.
  name: Zoho Global Picklists API
  phrasing_intents:
  - id: replacePicklistValues
    intent: Replace values in a global picklist
    question: How do I swap one picklist value for another across all modules?
  - id: getReplacedValues
    intent: List values being replaced in a global picklist
    question: Which picklist values are queued for replacement in a global picklist?
  - id: getGlobalPickListFieldAssociations
    intent: List fields using a global picklist
    question: Which modules, fields and layouts use a given global picklist?
  phrasing_ops: 3
  slug: zoho-global-picklists-api
- description: The HelpcenterGroups API from Zoho — 5 operation(s) for helpcentergroups.
  name: Zoho Helpcenter Groups API
  phrasing_intents:
  - id: getHelpCenterGroupUsers
    intent: List users in a help center group
    question: Which users belong to a particular help center group?
  - id: getHelpCenterGroup
    intent: Get a help center group's details
    question: What are the details of a help center user group?
  - id: deleteHelpCenterUserGroup
    intent: Delete a help center user group
    question: How do I delete a help center user group?
  - id: updateHelpCenterUserGroup
    intent: Update a help center user group
    question: Can I rename or change the description of a help center group?
  - id: deleteHCGroupUsers
    intent: Remove users from a help center group
    question: How do I take users out of a help center group?
  - id: getHelpCenterGroupList
    intent: List help center user groups
    question: What user groups exist in my help center?
  - id: addHelpCenterGroup
    intent: Create a help center user group
    question: How do I create a new user group in the help center?
  - id: addHelpCenterGroupUsers
    intent: Add users to a help center group
    question: How do I add users to a help center group?
  phrasing_ops: 8
  slug: zoho-helpcentergroups-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: Operations for managing holidays that affect business hours and shift schedules
  name: Zoho Holidays API
  phrasing_intents:
  - id: getHolidays
    intent: List business and shift holidays
    question: Which holidays are scheduled for a given year?
  - id: createHolidays
    intent: Create business and shift holidays
    question: How do I add a new holiday that applies to all users?
  - id: updateHolidays
    intent: Bulk update existing holidays
    question: Can I edit several holidays in one request?
  - id: updateHoliday
    intent: Update a holiday
    question: Can I rename an existing holiday?
  - id: getHoliday
    intent: Get a holiday
    question: What date and type is a specific holiday?
  - id: deleteHoliday
    intent: Delete a holiday
    question: How do I permanently remove a holiday?
  phrasing_ops: 6
  slug: zoho-holidays-api
- description: The IM_Channel API from Zoho — 2 operation(s) for im_channel.
  name: Zoho IM Channel API
  phrasing_intents:
  - id: getIMChannel
    intent: Get an IM channel
    question: What are the details of one IM channel?
  - id: getIMChannelsList
    intent: List IM channels
    question: Which IM channels exist in a department?
  phrasing_ops: 2
  slug: zoho-im-channel-api
- description: The IM_Message API from Zoho — 2 operation(s) for im_message.
  name: Zoho IM Message API
  phrasing_intents:
  - id: initiateSessionUsingTemplate
    intent: Send a template message to a contact
    question: How do I send a pre-written WhatsApp template message to a customer?
  - id: uploadChannelPhoto
    intent: Upload a logo for a channel
    question: How do I change a channel's logo?
  phrasing_ops: 2
  slug: zoho-im-message-api
- description: The IM_Metrics API from Zoho — 1 operation(s) for im_metrics.
  name: Zoho IM Metrics API
  phrasing_intents:
  - id: getAgentMetrics
    intent: Get agent performance metrics
    question: How is each agent performing in a department over a time period?
  phrasing_ops: 1
  slug: zoho-im-metrics-api
- description: The IM_Session API from Zoho — 2 operation(s) for im_session.
  name: Zoho IM Session API
  phrasing_intents:
  - id: getSessions
    intent: List IM chat sessions
    question: Which live chat sessions are open or on hold?
  - id: getSession
    intent: Get an IM chat session
    question: How do I see the details of one chat session?
  phrasing_ops: 2
  slug: zoho-im-session-api
- description: The IMCannedMessage API from Zoho — 2 operation(s) for imcannedmessage.
  name: Zoho IM Canned Message API
  phrasing_intents:
  - id: getCannedMessage
    intent: Get a canned message template
    question: How do I read one canned message template?
  - id: getCannedMessages
    intent: List canned messages for a contact and department
    question: Which canned messages can I send to a particular contact?
  phrasing_ops: 2
  slug: zoho-imcannedmessage-api
- description: The Import API from Zoho — 3 operation(s) for import.
  name: Zoho Import API
  phrasing_intents:
  - id: getImportMappings
    intent: Map external IDs to help desk entity IDs
    question: How do I find the help desk entity IDs for a batch of external IDs?
  - id: getImport
    intent: Get a help desk import
    question: What is the status of a help desk import I started?
  - id: createImport
    intent: Import data into a help desk scope
    question: How do I import data into a help desk scope?
  phrasing_ops: 3
  slug: zoho-import-api
- description: The KbCategory API from Zoho — 1 operation(s) for kbcategory.
  name: Zoho Kb Category API
  phrasing_intents:
  - id: getArticlesForRepositioning
    intent: List articles for manual sorting
    question: How do I get article positions so I can sort them manually?
  - id: updateKBArticlesRepositioning
    intent: Reposition articles in a category
    question: How do I manually sort articles in a category?
  phrasing_ops: 2
  slug: zoho-kbcategory-api
- description: The KbCategoryLogo API from Zoho — 1 operation(s) for kbcategorylogo.
  name: Zoho Kb Category Logo API
  phrasing_intents:
  - id: updateKBCategoryLogo
    intent: Upload a knowledge base category logo
    question: How do I upload a logo image for a knowledge base category?
  phrasing_ops: 1
  slug: zoho-kbcategorylogo-api
- description: The KBRootCategory API from Zoho — 10 operation(s) for kbrootcategory.
  name: Zoho KB Root Category API
  phrasing_intents:
  - id: deleteKBCategoryReviewOwners
    intent: Remove review owners from a helpdesk category
    question: How do I take review ownership off a helpdesk root category?
  - id: getKBRootCategory
    intent: Get a helpdesk root category
    question: What are the details of a helpdesk root category?
  - id: getAllKBRootCategories
    intent: List helpdesk root categories
    question: Which root categories exist in my helpdesk knowledge base?
  - id: addKBRootCategory
    intent: Create a knowledge base root category
    question: How do I create a parent category for help articles in the knowledge base?
  - id: addKBRootCategoryModerators
    intent: Add moderators to a helpdesk category
    question: How do I add moderators to a helpdesk root category?
  - id: getKBRootCategoryReviewOwners
    intent: List review owners of a helpdesk category
    question: Who are the review owners of a helpdesk root category?
  - id: addKBRootCategoryReviewOwners
    intent: Add review owners to a helpdesk category
    question: How do I add review owners to a helpdesk root category?
  - id: deleteKBRootCategoryPermalink
    intent: Remove a permalink from a category translation
    question: How do I remove a permalink from a translated helpdesk category?
  phrasing_ops: 11
  slug: zoho-kbrootcategory-api
- description: The KBSection API from Zoho — 2 operation(s) for kbsection.
  name: Zoho KB Section API
  phrasing_intents:
  - id: addKBSection
    intent: Create a helpdesk knowledge base section
    question: How do I add a new section to my helpdesk knowledge base?
  - id: getKBSection
    intent: Get a helpdesk knowledge base section
    question: How do I look up one knowledge base section by its ID?
  - id: updateKBSection
    intent: Update a helpdesk knowledge base section
    question: How do I change the visibility of a knowledge base section?
  phrasing_ops: 3
  slug: zoho-kbsection-api
- description: The Label API from Zoho — 5 operation(s) for label.
  name: Zoho Label API
  phrasing_intents:
  - id: getUsersByLabel
    intent: List users under a label
    question: Which users are assigned to a particular label?
  - id: getLabels
    intent: List labels in a help center
    question: What labels exist in my help center?
  - id: createLabel
    intent: Create a label
    question: How do I create a new label for my help center?
  - id: getLabel
    intent: Get a label's details
    question: What are the details of one label?
  - id: deleteLabel
    intent: Delete a label
    question: How do I delete a label from my help center?
  - id: updateLabel
    intent: Update a label
    question: Can I rename a label or change its logo?
  - id: assignLabelToUsers
    intent: Assign a label to users
    question: How do I tag several users with the same label?
  - id: removeLabelsFromUsers
    intent: Remove a label from users
    question: How do I untag all users under a label?
  phrasing_ops: 8
  slug: zoho-label-api
- description: The Layout API from Zoho — 13 operation(s) for layout.
  name: Zoho Layout API
  phrasing_intents:
  - id: getLayouts
    intent: List layouts for a module
    question: What layouts are configured for a module?
  - id: createLayout
    intent: Create a layout for a module
    question: How do I create a new layout for a module?
  - id: getStandardLayoutFormat
    intent: Get the standard layout format for a module
    question: What fields does a standard layout for a module include?
  - id: cloneLayout
    intent: Clone an existing layout
    question: How do I copy a layout to a new one?
  - id: exportPickListValues
    intent: Export picklist values for a field
    question: How do I download the picklist values of a field?
  - id: deactivateLayout
    intent: Deactivate a layout
    question: How do I deactivate a layout?
  - id: getLayout
    intent: Get a layout
    question: What sections and fields does a layout contain?
  - id: deleteLayout
    intent: Delete a layout
    question: How do I delete a layout?
  phrasing_ops: 17
  slug: zoho-layout-api
- description: The LayoutRuleCriteria API from Zoho — 1 operation(s) for layoutrulecriteria.
  name: Zoho Layout Rule Criteria API
  phrasing_intents:
  - id: getLayoutRuleCriteria
    intent: List fields usable in layout rule criteria
    question: Which fields can I use in layout rules for a module?
  phrasing_ops: 1
  slug: zoho-layoutrulecriteria-api
- description: The LayoutRules API from Zoho — 3 operation(s) for layoutrules.
  name: Zoho Layout Rules API
  phrasing_intents:
  - id: getLayoutRule
    intent: Get one rule from a help desk layout
    question: How do I fetch a single layout rule from a help desk layout?
  - id: deleteLayoutRule
    intent: Delete a layout rule
    question: How do I remove a layout rule from a help desk layout?
  - id: updateLayoutRule
    intent: Update a layout rule
    question: How do I change the conditions of an existing layout rule?
  - id: createLayoutRule
    intent: Create a layout rule for a field
    question: How do I add a new rule to a help desk layout?
  - id: getLayoutRules
    intent: List a department's layout rules
    question: What layout rules are configured for a department's tickets or contacts?
  phrasing_ops: 5
  slug: zoho-layoutrules-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Layouts API from Zoho — 1 operation(s) for layouts.
  name: Zoho Layouts API
  phrasing_intents:
  - id: updateLayout
    intent: Update a custom layout
    question: How do I rename a custom layout or change its sections?
  phrasing_ops: 1
  slug: zoho-layouts-api
- description: Operations related to license features and plan information.
  name: Zoho License API
  phrasing_intents:
  - id: featureInfo
    intent: List license features and their limits
    question: Which license features are currently allowed and what are their usage limits?
  - id: checkLicenseAvailability
    intent: Check if a feature license is available
    question: Is a particular license feature available for my entity?
  - id: planinfo
    intent: Get the current license plan details
    question: What license plan is my account on?
  phrasing_ops: 3
  slug: zoho-license-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Locking Information S API from Zoho — 2 operation(s) for locking information s.
  name: Zoho Locking Information S API
  phrasing_intents:
  - id: getRecordLockingInformationOfTheRecord
    intent: Get locking info for a locked record
    question: Who is currently holding the lock on a record?
  - id: lockRecord
    intent: Lock a record in a module
    question: How do I lock a record so no one else edits it?
  - id: updateReasonofLockedRecord
    intent: Change the locking reason
    question: Can I change the reason given when a record was locked?
  - id: removeLockFromLockedRecord
    intent: Remove a lock from a record
    question: How do I unlock a record so others can edit it?
  phrasing_ops: 4
  slug: zoho-locking-information-s-api
- description: The MailReplyAddress API from Zoho — 2 operation(s) for mailreplyaddress.
  name: Zoho Mail Reply Address API
  phrasing_intents:
  - id: sendVerificationEmail
    intent: Send a reply address verification email
    question: How do I resend the verification email for a reply address?
  - id: getReplyMailAddresses
    intent: List mail reply addresses
    question: Which reply addresses are configured in my help desk?
  phrasing_ops: 2
  slug: zoho-mailreplyaddress-api
- baseURL: https://analyticsapi.zoho.com
  baseurl_source: spec
  description: Metadata APIs are used to fetch information about the reporting Workspaces, tables, reports, and dashboards created in Zoho Analytics.
  name: Zoho Metadata APIs API
  phrasing_intents:
  - id: getOrganizations
    intent: List organizations I can access
    question: Which Zoho Analytics organizations can I access?
  - id: getAllWorkspaces
    intent: List all workspaces in an organization
    question: What workspaces exist in my organization?
  - id: getOwnedWorkspaces
    intent: List workspaces I own
    question: Which workspaces do I own?
  - id: getSharedWorkspaces
    intent: List workspaces shared with me
    question: Which workspaces have been shared with me?
  - id: getViews
    intent: List views in a workspace
    question: What views exist in a given workspace?
  - id: getFolders
    intent: List folders in a workspace
    question: Which folders are in a workspace?
  - id: getRecentViews
    intent: List recently accessed views
    question: Which views have I accessed recently?
  - id: getTrashViews
    intent: List views in a workspace's trash
    question: Which views are in the trash of a workspace?
  phrasing_ops: 43
  slug: zoho-metadata-apis-api
- baseURL: https://analyticsapi.zoho.com
  baseurl_source: spec
  description: Modeling APIs manage workspaces, views, columns, and folders, and support copying across or within Zoho Analytics accounts.
  name: Zoho Modeling APIs API
  phrasing_intents:
  - id: createWorkspace
    intent: Create a blank workspace
    question: How do I create a blank workspace in an organization?
  - id: copyWorkspace
    intent: Copy a workspace to another org
    question: How do I copy a workspace into a different organization?
  - id: renameWorkspace
    intent: Rename a workspace
    question: Can I rename an existing workspace?
  - id: deleteWorkspace
    intent: Delete a workspace
    question: How do I delete a workspace?
  - id: createTable
    intent: Create a table in a workspace
    question: How do I add a new table to a workspace?
  - id: createQueryTable
    intent: Create a query table from a SQL query
    question: How do I import data into Zoho Analytics through a SQL query?
  - id: editQueryTable
    intent: Update a query table's SQL
    question: Can I change the SQL of an existing query table?
  - id: createReport
    intent: Create a report in a workspace
    question: How do I create a chart, table or pivot report in a workspace?
  phrasing_ops: 58
  slug: zoho-modeling-apis-api
- description: The Module API from Zoho — 5 operation(s) for module.
  name: Zoho Module API
  phrasing_intents:
  - id: getModule
    intent: Get one custom module
    question: How do I look up a single custom module by ID?
  - id: updateModule
    intent: Update a module's label and departments
    question: Can I change the plural and singular labels of a custom module?
  - id: getMyModules
    intent: List custom modules I can access
    question: Which custom modules can my user profile access?
  - id: getModulesDeprecated
    intent: List all modules (deprecated)
    question: What modules exist in Zoho Desk using the older, deprecated modules endpoint?
  - id: getModules
    intent: List all custom modules
    question: How do I get the full list of custom modules in my organization?
  - id: createModule
    intent: Create a custom module
    question: How do I create a custom module for a department?
  - id: getCustomModuleRecordsCount
    intent: Count records in a custom module
    question: How many records are in a custom module for a given view?
  phrasing_ops: 7
  slug: zoho-module-api
- description: The NewTicketHistory API from Zoho — 1 operation(s) for newtickethistory.
  name: Zoho New Ticket History API
  phrasing_intents:
  - id: getTicketHistory
    intent: Get the history of actions on a ticket
    question: What actions have been taken on a ticket, like comments and time entries?
  phrasing_ops: 1
  slug: zoho-newtickethistory-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Notes API from Zoho — 4 operation(s) for notes.
  name: Zoho Notes API
  phrasing_intents:
  - id: getNotesModule
    intent: List all notes
    question: How do I get every note in my Zoho account?
  - id: createNotesModule
    intent: Create several notes at once
    question: Can I create multiple notes in a single request?
  - id: updateNotesModule
    intent: Update several notes at once
    question: Can I edit many notes in one call?
  - id: deleteNotesModule
    intent: Delete several notes by ID
    question: How do I permanently delete several notes at once?
  - id: getNoteById
    intent: Get one note by ID
    question: What's the title and content of a single note?
  - id: updateNoteById
    intent: Update one note by ID
    question: Can I change the title or content of a single note?
  - id: deleteNoteById
    intent: Delete one note by ID
    question: How do I delete a single note?
  - id: getNotes
    intent: List notes on a CRM record
    question: How do I see the notes left on a contact or deal?
  phrasing_ops: 14
  slug: zoho-notes-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Org API from Zoho — 5 operation(s) for org.
  name: Zoho Org API
  phrasing_intents:
  - id: getOrganization
    intent: Get company details
    question: What company details are stored for my organization?
  - id: getOrgPhoto
    intent: Get the organization photo
    question: Where can I download the company logo?
  - id: uploadOrganizationPhoto
    intent: Upload an organization photo
    question: How do I upload a new company logo?
  - id: delete
    intent: Delete the organization photo
    question: How do I remove the company logo?
  phrasing_ops: 4
  slug: zoho-org-api
- description: The Organization API from Zoho — 6 operation(s) for organization.
  name: Zoho Organization API
  phrasing_intents:
  - id: getOrganization
    intent: Get an organization's details
    question: What details are stored for a help desk organization?
  - id: updateOrganization
    intent: Update an organization's details
    question: How do I change an organization's phone number or website?
  - id: getOrganizationFavicon
    intent: Get an organization's favicon
    question: What favicon is set for my help desk portal?
  - id: updateOrganizationFavicon
    intent: Set an organization's favicon
    question: How do I upload a new favicon for my help desk portal?
  - id: deleteOrganizationFavicon
    intent: Remove an organization's favicon
    question: How do I clear the favicon from my help desk portal?
  - id: updateDefaultOrganizaion
    intent: Set the default organization
    question: How do I make one organization my default in Zoho Desk?
  - id: getOrganizationLogo
    intent: Get an organization's logo
    question: What logo is set for my help desk portal?
  - id: updateOrganizationLogo
    intent: Set an organization's logo
    question: How do I upload a new logo for my help desk portal?
  phrasing_ops: 11
  slug: zoho-organization-api
- description: The PendingApproval API from Zoho — 1 operation(s) for pendingapproval.
  name: Zoho Pending Approval API
  phrasing_intents:
  - id: getMyPendingApprovals
    intent: List pending approvals for a user
    question: Which approvals are waiting on me to act?
  phrasing_ops: 1
  slug: zoho-pendingapproval-api
- description: The Permalink API from Zoho — 2 operation(s) for permalink.
  name: Zoho Permalink API
  phrasing_intents:
  - id: checkPermalinkAvailability
    intent: Check if a permalink is free
    question: Is a permalink already taken on the community?
  - id: getTopicPermalinks
    intent: List a topic's permalinks
    question: What permalinks exist for a community topic?
  - id: updateTopicPermalinks
    intent: Set a topic's primary permalink
    question: How do I change the main permalink of a community topic?
  phrasing_ops: 3
  slug: zoho-permalink-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Photo API from Zoho — 1 operation(s) for photo.
  name: Zoho Photo API
  phrasing_intents:
  - id: getPhoto
    intent: Get a record's photo
    question: How do I fetch the photo attached to a contact or account record?
  - id: uploadPhoto
    intent: Upload a photo to a record
    question: How do I attach a new photo to a contact or account?
  - id: deletePhoto
    intent: Delete a record's photo
    question: How do I remove the photo from a contact or account record?
  phrasing_ops: 3
  slug: zoho-photo-api
- description: The PinnedConversation API from Zoho — 2 operation(s) for pinnedconversation.
  name: Zoho Pinned Conversation API
  phrasing_intents:
  - id: unPinConversations
    intent: Unpin a comment or thread from a ticket
    question: How do I remove a pinned comment from a ticket?
  - id: getPinnedConversations
    intent: List pins on a ticket
    question: Which comments or threads are pinned on a ticket?
  - id: pinConversationOnTicket
    intent: Pin a comment or thread to a ticket
    question: How do I pin a comment to a ticket?
  phrasing_ops: 3
  slug: zoho-pinnedconversation-api
- description: The Product API from Zoho — 8 operation(s) for product.
  name: Zoho Product API
  phrasing_intents:
  - id: getProduct
    intent: Get a product
    question: How do I look up one product in the help desk?
  - id: updateProduct
    intent: Update a product
    question: How do I change a product's description or owner?
  - id: getProducts
    intent: List products in a view
    question: How do I list products in a custom view?
  - id: createProduct
    intent: Create a product
    question: How do I add a new product to the help desk?
  - id: deleteProduct
    intent: Move products to the recycle bin
    question: How do I delete products by moving them to the recycle bin?
  - id: associateAccountsWithProduct
    intent: Associate accounts with a product
    question: How do I link accounts to a product?
  - id: associateContactsWithProduct
    intent: Associate contacts with a product
    question: How do I link contacts to a product?
  - id: searchProductDuplicates
    intent: Find duplicate products
    question: How do I find duplicate records of a product?
  phrasing_ops: 10
  slug: zoho-product-api
- description: The ProductAttachment API from Zoho — 2 operation(s) for productattachment.
  name: Zoho Product Attachment API
  phrasing_intents:
  - id: getProductAttachments
    intent: List attachments on a product
    question: What files are attached to a product?
  - id: createProductAttachment
    intent: Attach a file to a product
    question: How do I attach a product brochure to a product?
  - id: deleteProductAttachment
    intent: Remove an attachment from a product
    question: How do I remove a file from a product?
  phrasing_ops: 3
  slug: zoho-productattachment-api
- description: The Profile API from Zoho — 9 operation(s) for profile.
  name: Zoho Profile API
  phrasing_intents:
  - id: getMyProfile
    intent: Get my own profile details
    question: What permissions and settings are configured for the profile of the user I'm logged in as?
  - id: getProfile
    intent: Get a user profile
    question: How do I look up one user profile by its ID?
  - id: updateProfile
    intent: Update a user profile
    question: How do I rename an existing user profile?
  - id: getProfileCount
    intent: Count user profiles
    question: How many user profiles are configured in my help desk?
  - id: getLightAgentProfile
    intent: Get light agent profile permissions
    question: What permissions does the light agent profile grant?
  - id: cloneProfile
    intent: Clone a user profile
    question: How do I duplicate an existing user profile?
  - id: deleteProfile
    intent: Delete a user profile
    question: How do I remove a user profile from my help desk?
  - id: getProfileList
    intent: List user profiles
    question: Which user profiles exist in my help desk?
  phrasing_ops: 10
  slug: zoho-profile-api
- baseURL_template: https://zohoapis.{dc}/crm/bulk/{version}
  baseurl_source: spec_template
  description: The Read API from Zoho — 3 operation(s) for read.
  name: Zoho Read API
  phrasing_intents:
  - id: createBulkReadJob
    intent: Run a bulk read query
    question: How do I run a large read query on Zoho CRM and get a callback when it finishes?
  - id: getBulkReadJobDetails
    intent: Check a bulk read job
    question: Has my bulk read finished yet?
  - id: downloadResult
    intent: Download a bulk read result
    question: How do I download the results of a finished bulk read?
  phrasing_ops: 3
  slug: zoho-read-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Records API from Zoho — 3 operation(s) for records.
  name: Zoho Records API
  phrasing_intents:
  - id: getCount
    intent: Count records in a module
    question: How many records are in a module?
  - id: getRecords
    intent: List records in a module
    question: How do I fetch all the Leads from the Leads module?
  - id: createRecords
    intent: Create records in a module
    question: How do I add new contacts or leads to a module?
  - id: updateRecords
    intent: Update many records in a module
    question: How do I update several existing records in one module at once?
  - id: deleteRecords
    intent: Delete many records from a module
    question: How do I permanently delete several records from a module?
  - id: getRecord
    intent: Get one record in a module
    question: How do I look up a single contact's details by its ID?
  - id: updateRecord
    intent: Update one record in a module
    question: How do I edit a single contact's details?
  - id: deleteRecord
    intent: Delete one record by ID
    question: How do I permanently delete a single record?
  phrasing_ops: 8
  slug: zoho-records-api
- description: The Reports API from Zoho — 1 operation(s) for reports.
  name: Zoho Reports API
  phrasing_intents:
  - id: getReportIntegrationFields
    intent: List report fields for a module
    question: Which fields can I report on for a given module?
  phrasing_ops: 1
  slug: zoho-reports-api
- description: The Role API from Zoho — 7 operation(s) for role.
  name: Zoho Role API
  phrasing_intents:
  - id: getRole
    intent: Get a role
    question: What are the details of a specific role in my help desk?
  - id: updateRole
    intent: Update a role
    question: Can I rename or change the description of an existing role?
  - id: getRolesByIds
    intent: Look up roles by ID
    question: Can I fetch several roles at once by their IDs?
  - id: getPersonalRole
    intent: Get the personal role
    question: What are the ticket permissions of the personal role?
  - id: getRoleCount
    intent: Count roles
    question: How many roles are configured in my help desk?
  - id: getAgentsByRole
    intent: List agents with a role
    question: Which agents are mapped to a particular role?
  - id: deleteRole
    intent: Delete a role
    question: How do I delete a role from my help desk?
  - id: getRoles
    intent: List roles
    question: What roles exist in my help desk?
  phrasing_ops: 9
  slug: zoho-role-api
- description: The RoutingPreference API from Zoho — 1 operation(s) for routingpreference.
  name: Zoho Routing Preference API
  phrasing_intents:
  - id: getRoutingPreference
    intent: Get a department's ticket routing preference
    question: How are tickets routed to agents in a department?
  - id: updateRoutingPreference
    intent: Update a department's ticket routing preference
    question: How do I change how a department routes tickets?
  phrasing_ops: 2
  slug: zoho-routingpreference-api
- description: The RuleGroup API from Zoho — 2 operation(s) for rulegroup.
  name: Zoho Rule Group API
  phrasing_intents:
  - id: getRuleGroups
    intent: List rule groups for an automation engine
    question: Which rule groups are configured for my workflows engine?
  - id: createRuleGroup
    intent: Create a rule group
    question: How do I create a new rule group for a module?
  - id: updateRuleGroup
    intent: Update a rule group
    question: Can I change the rules or events on an existing rule group?
  phrasing_ops: 3
  slug: zoho-rulegroup-api
- description: The Search API from Zoho — 12 operation(s) for search.
  name: Zoho Search API
  phrasing_intents:
  - id: searchTickets
    intent: Search help desk tickets
    question: How do I find tickets raised by a particular customer?
  - id: searchRecords
    intent: Search records in a module
    question: Can I find records in a module by their values?
  - id: searchCalls
    intent: Search call records
    question: How do I find calls made to a specific ticket?
  - id: searchAccounts
    intent: Search accounts
    question: How do I find accounts by name?
  - id: searchSolutions
    intent: Search help articles
    question: How do I find help articles about a particular product?
  - id: searchProducts
    intent: Search products
    question: How do I find products by name or code?
  - id: searchContacts
    intent: Search contacts
    question: How do I find a contact by last name?
  - id: searchActivities
    intent: Search activities
    question: How do I find activities on a particular ticket?
  phrasing_ops: 12
  slug: zoho-search-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Services S API from Zoho — 2 operation(s) for services s.
  name: Zoho Services S API
  phrasing_intents:
  - id: getServicesS
    intent: List service records
    question: What service records exist in the Services__s object?
  - id: putServicesS
    intent: Update many service records
    question: How do I update several service records at once?
  - id: postServicesS
    intent: Create service records
    question: How do I create new service records?
  - id: deleteServicesS
    intent: Delete many service records
    question: How do I delete several service records by id?
  - id: getServiceById
    intent: Get a service record
    question: How do I look up one service record by id?
  - id: putServiceById
    intent: Update a service record
    question: How do I update one service record?
  - id: deleteServiceById
    intent: Delete a service record
    question: How do I delete one service record?
  phrasing_ops: 7
  slug: zoho-services-s-api
- baseURL: https://analyticsapi.zoho.com
  baseurl_source: spec
  description: APIs for sharing views (reports and dashboards) with users, managing permissions, and removing sharing in Zoho Analytics.
  name: Zoho Sharing & Collaboration APIs API
  phrasing_intents:
  - id: getOrgAdmins
    intent: List organization admins
    question: Who are the admins of my Zoho Analytics organization?
  - id: getWorkspaceAdmins
    intent: List a workspace's admins
    question: Who are the admins of a particular workspace?
  - id: addWorkspaceAdmins
    intent: Add admins to a workspace
    question: How do I make someone a workspace admin?
  - id: removeWorkspaceAdmins
    intent: Remove admins from a workspace
    question: How do I take away admin rights from a user on a workspace?
  - id: getWorkspaceSharedDetails
    intent: Get sharing details for all views in a workspace
    question: Who has access to which views in my workspace?
  - id: shareViews
    intent: Share views with users or groups
    question: How do I share specific views with a user or group?
  - id: removeShare
    intent: Stop sharing views with users or groups
    question: How do I stop sharing views with a particular user?
  - id: UpdateSharedDetailsForView
    intent: Update a view's sharing settings
    question: How do I change the permissions on a single view?
  phrasing_ops: 17
  slug: zoho-sharing-collaboration-apis-api
- description: The SharingRule API from Zoho — 1 operation(s) for sharingrule.
  name: Zoho Sharing Rule API
  phrasing_intents:
  - id: getDataSharingRules
    intent: List data sharing rules
    question: What sharing rules are configured for my help desk portal?
  - id: updateDataSharingRules
    intent: Update data sharing rules
    question: How do I change the sharing rules for tickets or accounts?
  phrasing_ops: 2
  slug: zoho-sharingrule-api
- description: The Skill API from Zoho — 9 operation(s) for skill.
  name: Zoho Skill API
  phrasing_intents:
  - id: getSkills
    intent: List skills in a department
    question: Which skills are available in a department?
  - id: createSkill
    intent: Create a skill
    question: How do I define a new skill with criteria?
  - id: reorderSkills
    intent: Reorder skills in a department
    question: How do I change the order of skills in a department?
  - id: executeSkillbasedAssignment
    intent: Assign tickets by skill
    question: How do I assign a ticket to agents based on their skills?
  - id: getSkill
    intent: Get a skill's details
    question: What are the criteria and status of a skill?
  - id: deleteSkill
    intent: Delete a skill
    question: How do I remove a skill from my help desk?
  - id: updateSkill
    intent: Update a skill
    question: Can I rename a skill or change its status?
  - id: getCriteriaFieldsForSkills
    intent: List fields usable in skill criteria
    question: Which fields can I use in a skill's criteria for tickets, contacts or accounts?
  phrasing_ops: 12
  slug: zoho-skill-api
- description: The SkillConfiguration API from Zoho — 1 operation(s) for skillconfiguration.
  name: Zoho Skill Configuration API
  phrasing_intents:
  - id: getSkillConfiguration
    intent: Get a department's skill configuration
    question: What skill configuration is set for a department?
  - id: updateSkillConfiguration
    intent: Update a department's skill configuration
    question: How do I turn on auto skill stamping for a department?
  phrasing_ops: 2
  slug: zoho-skillconfiguration-api
- description: The SkillType API from Zoho — 2 operation(s) for skilltype.
  name: Zoho Skill Type API
  phrasing_intents:
  - id: getSkillTypes
    intent: List skill types in a department
    question: Which skill types exist in a department?
  - id: createSkillType
    intent: Create a skill type
    question: How do I add a new skill type to a department?
  - id: getSkillType
    intent: Get a skill type
    question: What are the details of one skill type?
  - id: deleteSkillType
    intent: Delete a skill type
    question: How do I remove a skill type?
  - id: updateSkillType
    intent: Rename a skill type
    question: Can I rename an existing skill type?
  phrasing_ops: 5
  slug: zoho-skilltype-api
- description: The SubjectAccessRequest API from Zoho — 8 operation(s) for subjectaccessrequest.
  name: Zoho Subject Access Request API
  phrasing_intents:
  - id: sarExportAll
    intent: Export all data for a subject
    question: How do I export every record about a customer from Zoho Desk?
  - id: getFieldsAndConditions
    intent: List fields and conditions for SAR exports
    question: Which fields and conditions can I use when exporting subject data?
  - id: getSubjectAccessRequest
    intent: Get a subject access request
    question: What are the details of a particular subject access request?
  - id: sarEraseAll
    intent: Erase all data for a subject
    question: How do I delete every record about a customer from Zoho Desk?
  - id: getSubjectAccessRequestList
    intent: List subject access requests
    question: Which subject access requests have been made recently?
  - id: sarExport
    intent: Export specific resources for a subject
    question: How do I export only certain records for a subject access request?
  - id: getCount
    intent: Count resources for a subject access request
    question: How many records are related to a subject access request?
  - id: sarErase
    intent: Erase specific resources for a subject
    question: How do I delete only certain records for a subject access request?
  phrasing_ops: 8
  slug: zoho-subjectaccessrequest-api
- description: The SupportEmailDomain API from Zoho — 1 operation(s) for supportemaildomain.
  name: Zoho Support Email Domain API
  phrasing_intents:
  - id: getSupportEmailAddressDomain
    intent: Get the support email subdomain
    question: What subdomain is my support email address on?
  - id: updateSupportEmailAddressDomain
    intent: Change the support email subdomain
    question: How do I change the subdomain of my support email address?
  phrasing_ops: 2
  slug: zoho-supportemaildomain-api
- description: The SupportPlan API from Zoho — 2 operation(s) for supportplan.
  name: Zoho Support Plan API
  phrasing_intents:
  - id: getSupportPlanDetails
    intent: Get a support plan
    question: What does a particular support plan cover?
  - id: deleteSupportPlan
    intent: Delete a support plan
    question: How do I remove a support plan?
  - id: updateSupportPlan
    intent: Update a support plan
    question: Can I change the SLA on an existing support plan?
  - id: getSupportPlans
    intent: List support plans
    question: Which support plans exist in a department?
  - id: createSupportPlan
    intent: Create a support plan
    question: How do I create a new support plan?
  phrasing_ops: 5
  slug: zoho-supportplan-api
- description: The Task API from Zoho — 8 operation(s) for task.
  name: Zoho Task API
  phrasing_intents:
  - id: bulkUpdateTasks
    intent: Update several tasks at once
    question: How do I change the same custom field on many tasks in one request?
  - id: deleteSpamTasks
    intent: Delete specific spam tasks
    question: How do I remove a few spam tasks from my help desk?
  - id: getTask
    intent: Get a help desk task
    question: What are the details of a single help desk task?
  - id: updateTask
    intent: Update a help desk task
    question: How do I change the due date and owner of a help desk task?
  - id: deleteAllSpamTasks
    intent: Empty the spam folder of tasks
    question: How do I clear out every spam task in a department at once?
  - id: deleteTask
    intent: Move tasks to the recycle bin
    question: How do I move tasks to the recycle bin instead of deleting them?
  - id: getTasks
    intent: List help desk tasks
    question: What tasks are assigned to me in the help desk?
  - id: createTask
    intent: Create a help desk task
    question: How do I create a new help desk task for a ticket?
  phrasing_ops: 10
  slug: zoho-task-api
- description: The TaskAttachment API from Zoho — 2 operation(s) for taskattachment.
  name: Zoho Task Attachment API
  phrasing_intents:
  - id: getTaskAttachments
    intent: List files attached to a task
    question: Which files are attached to a task?
  - id: createTaskAttachment
    intent: Attach a file to a task
    question: How do I attach a file to a task?
  - id: deleteTaskAttachment
    intent: Remove an attachment from a task
    question: How do I remove a file from a task?
  phrasing_ops: 3
  slug: zoho-taskattachment-api
- description: The TaskTimeEntry API from Zoho — 3 operation(s) for tasktimeentry.
  name: Zoho Task Time Entry API
  phrasing_intents:
  - id: getTaskTimeEntries
    intent: List time entries on a task
    question: How do I see every time entry logged against a help desk task?
  - id: createTaskTimeEntry
    intent: Record time spent on a task
    question: How do I log how long I worked on a help desk ticket?
  - id: getSummationOfTimeEntryForTask
    intent: Total time spent on a task
    question: How many hours have been logged on a task in total?
  - id: getTaskTimeEntry
    intent: Get one time entry on a task
    question: How do I look up a single time entry I recorded on a task?
  - id: updateTaskTimeEntry
    intent: Edit a time entry on a task
    question: How do I correct the hours logged on a task time entry?
  phrasing_ops: 5
  slug: zoho-tasktimeentry-api
- description: The TaskTimer API from Zoho — 3 operation(s) for tasktimer.
  name: Zoho Task Timer API
  phrasing_intents:
  - id: getTaskTimer
    intent: Get a task's timer state and time elapsed
    question: How much time has been logged on a task so far?
  - id: updateTaskTimerState
    intent: Start, stop, pause or resume a task timer
    question: How do I pause the timer on a task I'm working on?
  - id: getActiveTimersForTask
    intent: List timers running on a task
    question: Which tasks have timers running right now?
  phrasing_ops: 3
  slug: zoho-tasktimer-api
- description: The Team API from Zoho — 9 operation(s) for team.
  name: Zoho Team API
  phrasing_intents:
  - id: getTeamsInDepartment
    intent: List teams in a department
    question: Which teams belong to a given department?
  - id: getTeams
    intent: List all teams across departments
    question: What teams exist across all departments I belong to?
  - id: createTeam
    intent: Create a team
    question: How do I create a new team in a department?
  - id: deleteTeam
    intent: Delete a team and reassign its tickets and tasks
    question: How do I delete a team and move its open tickets and tasks?
  - id: getSubTeamsIds
    intent: List teams that can be sub-teams
    question: Which other teams can be added as sub-teams to this team?
  - id: getAssociatedTeamsForRole
    intent: List teams assigned to a role
    question: Which teams are assigned to a particular role?
  - id: listAssociatedTeamsForAgent
    intent: List teams an agent belongs to
    question: Which teams is a given agent a member of?
  - id: getTeamMembersDetails
    intent: List members of a team
    question: Who are the members of a particular team?
  phrasing_ops: 10
  slug: zoho-team-api
- description: The Thread API from Zoho — 6 operation(s) for thread.
  name: Zoho Thread API
  phrasing_intents:
  - id: updateDrafts
    intent: Update a draft reply on a ticket thread
    question: How do I edit a draft reply I started on a ticket thread?
  - id: getOriginalMailContent
    intent: Get the original email headers of a thread
    question: Can I see the original mail headers a customer's email came in with?
  - id: sendReply
    intent: Send an email reply to a ticket
    question: How do I reply to a customer's email on a ticket?
  - id: draftsReply
    intent: Draft an email reply to a ticket
    question: Can I draft a reply to a ticket without sending it yet?
  - id: getThreads
    intent: List all threads on a ticket
    question: What conversations are on a ticket?
  - id: deleteAttachment
    intent: Delete an attachment from a draft thread
    question: How do I remove an attachment from a draft reply?
  phrasing_ops: 6
  slug: zoho-thread-api
- description: The Ticket API from Zoho — 23 operation(s) for ticket.
  name: Zoho Ticket API
  phrasing_intents:
  - id: getTicketResolution
    intent: Get a ticket's resolution
    question: What resolution was added to a ticket?
  - id: deleteTicketResolution
    intent: Delete a ticket's resolution
    question: Can I remove the resolution I added to a ticket?
  - id: updateTicketResolution
    intent: Update a ticket's resolution
    question: How do I change the resolution text on a ticket?
  - id: getAgentsTicketsCount
    intent: Count tickets assigned to agents
    question: How many tickets are assigned to each of these agents?
  - id: deleteTicket
    intent: Move tickets to the Recycle Bin
    question: How do I move tickets to the Recycle Bin?
  - id: getAssociatedTickets
    intent: List tickets associated with me
    question: Which tickets am I following or commenting on?
  - id: bulkUpdateTickets
    intent: Update many tickets at once
    question: Can I change a custom field on a batch of tickets?
  - id: deleteSpamTickets
    intent: Delete spam tickets
    question: How do I delete tickets marked as spam?
  phrasing_ops: 27
  slug: zoho-ticket-api
- description: The TicketApprovals API from Zoho — 2 operation(s) for ticketapprovals.
  name: Zoho Ticket Approvals API
  phrasing_intents:
  - id: getTicketApprovals
    intent: List approvals on a ticket
    question: Who has approved a ticket in my help desk?
  - id: createTicketApproval
    intent: Start an approval on a ticket
    question: How do I get a manager to approve a ticket?
  - id: getTicketApproval
    intent: Get a ticket approval
    question: What are the details of one approval on a ticket?
  - id: updateTicketApproval
    intent: Change a ticket approval's status
    question: How do I approve or reject a ticket approval?
  phrasing_ops: 4
  slug: zoho-ticketapprovals-api
- description: The TicketAttachment API from Zoho — 2 operation(s) for ticketattachment.
  name: Zoho Ticket Attachment API
  phrasing_intents:
  - id: getTicketAttachments
    intent: List files attached to a ticket
    question: Which files have been attached to a ticket?
  - id: createTicketAttachment
    intent: Attach a file to a ticket
    question: How do I attach a file to a support ticket?
  - id: deleteTicketAttachment
    intent: Delete an attachment from a ticket
    question: Can I remove a file from a ticket?
  - id: updateTicketAttachment
    intent: Make an existing ticket attachment public or private
    question: Can I change whether an existing ticket attachment is public?
  phrasing_ops: 4
  slug: zoho-ticketattachment-api
- description: The TicketComment API from Zoho — 3 operation(s) for ticketcomment.
  name: Zoho Ticket Comment API
  phrasing_intents:
  - id: getTicketCommentHistory
    intent: Get the edit history of a ticket comment
    question: How do I see who edited a comment and when?
  - id: getTicketComment
    intent: Get a single ticket comment
    question: What does a specific comment on a ticket say?
  - id: deleteTicketComment
    intent: Delete a ticket comment
    question: How do I remove a comment from a ticket?
  - id: updateTicketComment
    intent: Edit an existing ticket comment
    question: How do I correct a typo in a comment?
  - id: getTicketComments
    intent: List comments on a ticket
    question: What comments have been posted on a ticket?
  - id: createTicketComment
    intent: Add a comment to a ticket
    question: How do I reply to a ticket with text and attachments?
  phrasing_ops: 6
  slug: zoho-ticketcomment-api
- description: The TicketCount API from Zoho — 2 operation(s) for ticketcount.
  name: Zoho Ticket Count API
  phrasing_intents:
  - id: getTicketsCount
    intent: Get the total ticket count
    question: How many tickets are in my help desk?
  - id: ticketsCountByFieldValues
    intent: Count tickets by a field
    question: How many tickets are open by status?
  phrasing_ops: 2
  slug: zoho-ticketcount-api
- description: The TicketFollowers API from Zoho — 3 operation(s) for ticketfollowers.
  name: Zoho Ticket Followers API
  phrasing_intents:
  - id: removeTicketFollowers
    intent: Remove followers from a ticket
    question: How do I stop certain users from following a ticket?
  - id: addTicketFollowers
    intent: Add followers to a ticket
    question: How do I add users as followers on a ticket?
  - id: getTicketFollowers
    intent: List who follows a ticket
    question: Who is following a particular ticket?
  phrasing_ops: 3
  slug: zoho-ticketfollowers-api
- description: The TicketTag API from Zoho — 9 operation(s) for tickettag.
  name: Zoho Ticket Tag API
  phrasing_intents:
  - id: getTicketTags
    intent: List tags on a ticket
    question: Which tags are attached to a specific ticket?
  - id: dissociateTicketTags
    intent: Remove tags from a ticket
    question: How do I remove a tag from a ticket?
  - id: getRecentTags
    intent: List recently used ticket tags
    question: What are the five most recently used ticket tags?
  - id: updateRecentTags
    intent: Add a tag to recently viewed
    question: How do I add a tag to my recently viewed list?
  - id: replaceTag
    intent: Replace one tag with another
    question: How do I swap one tag for a different tag?
  - id: getTicketsTags
    intent: List ticket tags in a department
    question: What ticket tags exist in my help desk?
  - id: associateTicketTags
    intent: Add tags to a ticket
    question: How do I add a tag to a ticket?
  - id: getTags
    intent: Search ticket tags
    question: How do I search my ticket tags by keyword?
  phrasing_ops: 9
  slug: zoho-tickettag-api
- description: The TicketTemplate API from Zoho — 3 operation(s) for tickettemplate.
  name: Zoho Ticket Template API
  phrasing_intents:
  - id: deleteTicketTemplates
    intent: Delete ticket templates
    question: How do I remove several ticket templates from my help desk portal at once?
  - id: getTicketTemplate
    intent: Get a ticket template
    question: What does a specific ticket template contain?
  - id: updateTicketTemplate
    intent: Update a ticket template
    question: How do I change the name or layout of an existing ticket template?
  - id: getTicketTemplates
    intent: List ticket templates
    question: Which ticket templates are available in a department?
  - id: createTicketTemplate
    intent: Create a ticket template
    question: How do I create a new ticket template from a layout?
  phrasing_ops: 5
  slug: zoho-tickettemplate-api
- description: The TicketTimeEntry API from Zoho — 6 operation(s) for tickettimeentry.
  name: Zoho Ticket Time Entry API
  phrasing_intents:
  - id: getTicketTimeEntry
    intent: Get one time entry on a ticket
    question: Can I pull a single time entry recorded on a ticket?
  - id: deleteTicketTimeEntry
    intent: Delete a time entry on a ticket
    question: How do I remove a time entry from a ticket?
  - id: getTicketTimeEntries
    intent: List time entries on a ticket
    question: Which time entries have been recorded on a ticket?
  - id: updateTicketTimeEntry
    intent: Update a time entry on a ticket
    question: How do I correct the hours spent on a ticket time entry?
  - id: getSummationOfTimeEntryForTicket
    intent: Sum time entries on a ticket
    question: How many hours have been logged on a ticket?
  - id: createTicketTimeEntry
    intent: Add a time entry to a ticket
    question: How do I record time spent on a ticket?
  - id: getTicketTimeEntriesByBillingType
    intent: List ticket time entries by billing type
    question: Which time entries on a ticket were recorded under a particular billing type?
  phrasing_ops: 7
  slug: zoho-tickettimeentry-api
- description: The TicketTimer API from Zoho — 4 operation(s) for tickettimer.
  name: Zoho Ticket Timer API
  phrasing_intents:
  - id: getActiveTimers
    intent: List active timers in a department
    question: Which timers are running in a department right now?
  - id: getTicketTimer
    intent: Get a ticket's timer state and time
    question: How much time has been logged on a ticket so far?
  - id: updateTicketTimerState
    intent: Start, stop, pause or resume a ticket timer
    question: Can I pause a ticket timer that's running?
  - id: getMyActiveTimers
    intent: Get an agent's active timers
    question: What timer is an agent currently running?
  - id: getActiveTimersForTicket
    intent: List timers active on a ticket
    question: Which timers are currently running on a ticket?
  phrasing_ops: 5
  slug: zoho-tickettimer-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Timeline API from Zoho — 1 operation(s) for timeline.
  name: Zoho Timeline API
  phrasing_intents:
  - id: getTimelines
    intent: Get the timeline of a record
    question: What has happened on a contact or lead record over time?
  phrasing_ops: 1
  slug: zoho-timeline-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Upload API from Zoho — 2 operation(s) for upload.
  name: Zoho Upload API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a file to the uploads endpoint
    question: How do I upload a file to the v1 uploads endpoint?
  - id: postUpload
    intent: Upload a file to the CRM
    question: How do I upload a file to the CRM system?
  phrasing_ops: 2
  slug: zoho-upload-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Upsert API from Zoho — 1 operation(s) for upsert.
  name: Zoho Upsert API
  phrasing_intents:
  - id: upsertRecords
    intent: Upsert records using duplicate check fields
    question: How do I insert a new record or update an existing one based on duplicate check fields?
  phrasing_ops: 1
  slug: zoho-upsert-api
- description: The User API from Zoho — 9 operation(s) for user.
  name: Zoho User API
  phrasing_intents:
  - id: getUserDetails
    intent: Get a help center user's details
    question: What are the details of a particular help center user?
  - id: updateUserDetails
    intent: Update a help center user's details
    question: How do I deactivate a help center user?
  - id: associateGroupsToUsers
    intent: Add a user to groups
    question: How do I add a help center user to several groups at once?
  - id: getUserLabels
    intent: List labels on a user
    question: Which labels are attached to a particular help center user?
  - id: removeLabelsFromUser
    intent: Remove labels from a user
    question: How do I take labels off a help center user?
  - id: deleteGroupsFromUsers
    intent: Remove a user from groups
    question: How do I take a user out of several groups?
  - id: deleteEndUser
    intent: Anonymize a help center end user
    question: How do I permanently delete a customer's identifying data from the help center?
  - id: getUsers
    intent: List help center users
    question: Who are the help center users?
  phrasing_ops: 10
  slug: zoho-user-api
- baseURL: https://analyticsapi.zoho.com
  baseurl_source: spec
  description: Manage User APIs allow you to add, remove, activate, or deactivate users in your Zoho Analytics organization programmatically.
  name: Zoho User Management APIs API
  phrasing_intents:
  - id: getUsers
    intent: List users in an organization
    question: Which users are in my Zoho Analytics organization?
  - id: addUsers
    intent: Add users to an organization
    question: How do I invite new users to my analytics organization?
  - id: removeUsers
    intent: Remove users from an organization
    question: How do I remove users from my analytics organization?
  - id: activateUsers
    intent: Activate users in an organization
    question: How do I reactivate users in my analytics organization?
  - id: deActivateUsers
    intent: Deactivate users in an organization
    question: How do I deactivate users in my analytics organization?
  - id: changeUserRole
    intent: Change roles of users in an organization
    question: How do I change the role of users in my analytics organization?
  - id: getSubscriptionDetails
    intent: Get a workspace organization's subscription
    question: Which Zoho Analytics subscription does my organization have?
  - id: getResourceDetails
    intent: Get an organization's resource usage
    question: How much storage and compute is my analytics organization using?
  phrasing_ops: 13
  slug: zoho-user-management-apis-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Users API from Zoho — 10 operation(s) for users.
  name: Zoho Users API
  phrasing_intents:
  - id: getUsers
    intent: List users
    question: How do I get all the users in my organization?
  - id: createUser
    intent: Create users
    question: How do I add new users to my organization?
  - id: updateUser
    intent: Update several users at once
    question: Can I update multiple users in one request?
  - id: getSingleUser
    intent: Get a single user
    question: What are the details of one specific user?
  - id: updateSingleUser
    intent: Update one user
    question: How do I change a single user's details?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from my organization?
  - id: userTransfer
    intent: Transfer a user's records and delete them
    question: How do I move a departing employee's records to someone else and delete them?
  - id: userTransferWithoutId
    intent: Transfer a user's records without the user ID
    question: Can I transfer a user's records and criteria without knowing their user ID?
  phrasing_ops: 12
  slug: zoho-users-api
- description: The ValidationRuleCriteria API from Zoho — 1 operation(s) for validationrulecriteria.
  name: Zoho Validation Rule Criteria API
  phrasing_intents:
  - id: getValidationRuleCriteria
    intent: List fields usable in validation rule criteria
    question: Which fields can I use in validation rules for a module?
  phrasing_ops: 1
  slug: zoho-validationrulecriteria-api
- description: The Webhook API from Zoho — 2 operation(s) for webhook.
  name: Zoho Webhook API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhooks in the help desk
    question: Which webhooks are configured in my help desk?
  - id: createWebhook
    intent: Create a webhook subscription
    question: How do I subscribe a URL to receive help desk events?
  - id: getWebhook
    intent: Get one webhook
    question: What events and URL does a specific webhook use?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: updateWebhook
    intent: Update a webhook's URL or events
    question: How do I change the URL of an existing webhook?
  phrasing_ops: 5
  slug: zoho-webhook-api
- description: The Widget API from Zoho — 1 operation(s) for widget.
  name: Zoho Widget API
  phrasing_intents:
  - id: deleteWidget
    intent: Delete a widget
    question: How do I remove a widget I no longer use?
  phrasing_ops: 1
  slug: zoho-widget-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Workflow Configurations API from Zoho — 1 operation(s) for workflow configurations.
  name: Zoho Workflow Configurations API
  phrasing_intents:
  - id: getWorkflowConfigurations
    intent: Get workflow configuration metadata
    question: What triggers and actions does a module support for workflows?
  phrasing_ops: 1
  slug: zoho-workflow-configurations-api
- baseURL_template: https://zohoapis.{dc}/crm/bulk/{version}
  baseurl_source: spec_template
  description: The Write API from Zoho — 2 operation(s) for write.
  name: Zoho Write API
  phrasing_intents:
  - id: createBulkWriteJob
    intent: Run a bulk insert or update job
    question: How do I insert or update a large batch of records in one job?
  - id: getJobDetails
    intent: Check a bulk write job's status
    question: Has my bulk write job finished?
  phrasing_ops: 2
  slug: zoho-write-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Zia Org Enrichment API from Zoho — 2 operation(s) for zia org enrichment.
  name: Zoho Zia Org Enrichment API
  phrasing_intents:
  - id: submitOrgEnrichmentRequest
    intent: Enrich a CRM record's organization
    question: How do I trigger organization enrichment for a company record?
  - id: getZiaOrgEnrichment
    intent: List organization enrichment jobs
    question: Which organization enrichment jobs have failed?
  - id: getOrgEnrichmentById
    intent: Get organization enrichment results
    question: What company data was returned for an enrichment job?
  phrasing_ops: 3
  slug: zoho-zia-org-enrichment-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Zoho CRM Related Records API API from Zoho — 2 operation(s) for zoho crm related records api.
  name: Zoho CRM Related Records API
  phrasing_intents:
  - id: getRelatedRecords
    intent: List records linked to a parent record
    question: Which deals are linked to a particular account?
  - id: updateRelatedRecords
    intent: Update several linked records at once
    question: Can I change the amount on many deals linked to an account in one call?
  - id: delinkRelatedRecords
    intent: Remove several linked records
    question: How do I unlink multiple deals from an account?
  - id: getRelatedRecord
    intent: Get one linked record
    question: What are the details of a single deal linked to an account?
  - id: updateSpecificRelatedRecord
    intent: Update one linked record
    question: Can I change the stage of a single deal linked to an account?
  - id: delinkSpecificRelatedRecord
    intent: Remove one linked record
    question: How do I unlink a single deal from an account?
  phrasing_ops: 6
  slug: zoho-zoho-crm-related-records-api-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Apis API from Zoho — 1 operation(s) for apis.
  name: Zoho APIS API
  phrasing_intents:
  - id: getAvailableApis
    intent: List the REST APIs available to me
    question: Which REST API endpoints can I call in my Zoho CRM tenant?
  phrasing_ops: 1
  slug: zoho-apis-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Actions API from Zoho, for actions.
  name: Zoho Actions API
  phrasing_intents:
  - id: postUnenrolFromCadences
    intent: Unenroll records from cadences
    question: How do I remove several leads from a sales cadence?
  - id: postEnrolInCadences
    intent: Enroll records into cadences
    question: How do I add leads to a sales cadence?
  - id: singleUpdate
    intent: Change the owner of one record
    question: How do I transfer a single lead to another owner?
  - id: bulkChangeOwner
    intent: Change owner of several records at once
    question: How do I bulk change the owner of many contacts or leads?
  - id: associateEmail
    intent: Associate emails with a record
    question: How do I link email addresses to a contact or lead record?
  - id: fetchFullDataForMultipleRecords
    intent: Fetch rich text field content for many records
    question: How do I get the full content of rich text fields for several records at once?
  - id: fetchFullDataForSingleRecord
    intent: Fetch rich text field content for one record
    question: How do I read the full content of rich text fields for a single contact?
  - id: getMergeJobStatus
    intent: Check a record merge job's status
    question: Has my record merge job finished yet?
  phrasing_ops: 48
  slug: zoho-actions-api
- description: The Bulk Import API from Zoho, for bulk import.
  name: Zoho Bulk Import API
  phrasing_intents:
  - id: getBulkImportSampleData
    intent: Get sample data for a bulk import
    question: What headers and sample records does a bulk import need for a module?
  phrasing_ops: 1
  slug: zoho-bulk-import-api
- description: The Business Hour API from Zoho, for business hour.
  name: Zoho Business Hour API
  phrasing_intents:
  - id: getBusinessHour
    intent: Get a business hours set
    question: What hours and days are set for a business hours set?
  - id: updateBusinessHour
    intent: Update a business hours set
    question: Can I change the hours or days of an existing business hours set?
  - id: getBusinessHours
    intent: List business hours sets
    question: Which business hours sets are configured in my help desk?
  - id: createBusinessHour
    intent: Create a business hours set
    question: How do I define business hours for my help desk?
  - id: getRelatedRulesForBusinessHour
    intent: List automation rules using a business hours set
    question: Which automation rules use a particular business hours set?
  phrasing_ops: 5
  slug: zoho-business-hour-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Contacts API from Zoho, for contacts.
  name: Zoho Contacts API
  phrasing_intents:
  - id: getContactRoles
    intent: List contact roles
    question: What contact roles are defined in my CRM?
  - id: createRoles
    intent: Create contact roles
    question: How do I add a new role like Sales Rep to contacts?
  - id: updateRoles
    intent: Update several contact roles at once
    question: Can I change multiple contact roles in one call?
  - id: deleteRoles
    intent: Delete several contact roles
    question: Can I delete several contact roles by their IDs?
  - id: getRole
    intent: Get one contact role
    question: What are the details of a single contact role?
  - id: updateRole
    intent: Update one contact role
    question: How do I rename or change a single contact role?
  - id: deleteRole
    intent: Delete one contact role
    question: How do I delete a single contact role?
  - id: linkEmailsToDeals
    intent: Link emails to deals
    question: How do I attach a contact's emails to a deal?
  phrasing_ops: 11
  slug: zoho-contacts-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Deleted API from Zoho, for deleted.
  name: Zoho Deleted API
  phrasing_intents:
  - id: getDeletedRelatedRecord
    intent: List records deleted from a related list
    question: How do I find records that were removed from a related list?
  - id: getDeletedRecords
    intent: List deleted records in a module
    question: How do I see records that were deleted from a module?
  phrasing_ops: 2
  slug: zoho-deleted-api
- description: The Email Templates API from Zoho, for email templates.
  name: Zoho Email Templates API
  phrasing_intents:
  - id: getTemplates
    intent: List email templates
    question: Which email templates exist in a department for a module?
  - id: addTemplate
    intent: Create an email template
    question: How do I create a new email template for a record type?
  - id: cloneTemplateAttachments
    intent: Clone an email template's attachments
    question: Can I copy the attachments from an existing email template?
  - id: getPlaceHolders
    intent: List email template placeholders
    question: What placeholders can I use in email templates for a module?
  - id: getTemplate
    intent: View an email template
    question: How do I see the subject and body of one email template?
  - id: updateTemplate
    intent: Update an email template
    question: Can I change the subject or body of an existing email template?
  - id: deleteTemplate
    intent: Delete an email template
    question: How do I delete an email template?
  - id: applyTemplate
    intent: Render an email template
    question: How do I preview an email template with real entity data?
  phrasing_ops: 8
  slug: zoho-email-templates-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Emails API from Zoho, for emails.
  name: Zoho Emails API
  phrasing_intents:
  - id: downloadEmailAttachments
    intent: Download an email attachment
    question: How do I download the file attachment from an email on a CRM record?
  - id: getDownloadInlineImages
    intent: Download inline images from an email
    question: How do I download the images embedded inside an email on a record?
  phrasing_ops: 2
  slug: zoho-emails-api
- description: The Help Center API from Zoho, for help center.
  name: Zoho Help Center API
  phrasing_intents:
  - id: createSiteMaps
    intent: Generate sitemaps for a help center
    question: How do I generate sitemaps for a help center?
  - id: getAllHelpCenters
    intent: List help centers
    question: Which help centers exist in my Desk portal?
  - id: getHelpCenter
    intent: Get a help center's details
    question: What are the details of one help center?
  phrasing_ops: 3
  slug: zoho-help-center-api
- description: The Holiday List API from Zoho, for holiday list.
  name: Zoho Holiday List API
  phrasing_intents:
  - id: getHolidayLists
    intent: List holiday lists
    question: Which holiday lists are configured in my help desk portal?
  - id: createHolidayList
    intent: Create a holiday list
    question: How do I create a new holiday list for my help desk?
  - id: getHolidayList
    intent: Get a holiday list
    question: What holidays are in a particular holiday list?
  - id: updateHolidayList
    intent: Update a holiday list
    question: Can I change the holidays in an existing holiday list?
  phrasing_ops: 4
  slug: zoho-holiday-list-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Leads API from Zoho, for leads.
  name: Zoho Leads API
  phrasing_intents:
  - id: convertLead
    intent: Convert a lead into a contact, account or deal
    question: How do I turn a lead into a contact and account at once?
  - id: getLeadConversionOptions
    intent: See how a lead can be converted
    question: Which contacts and accounts match a lead before I convert it?
  - id: massConvert
    intent: Convert many leads in one job
    question: Can I convert up to 50 leads into contacts and deals in one request?
  - id: getJobStatus
    intent: Check a scheduled mass lead conversion
    question: Has my scheduled mass lead conversion finished?
  phrasing_ops: 4
  slug: zoho-leads-api
- description: The recycle bin API from Zoho, for recycle bin.
  name: Zoho recycle bin API
  phrasing_intents:
  - id: restoreEntities
    intent: Restore deleted records from the recycle bin
    question: How do I bring back records I deleted from the recycle bin?
  - id: restoreAllEntities
    intent: Restore every record in the recycle bin
    question: How do I restore all records from the recycle bin at once?
  - id: getRecycleBinEntities
    intent: List deleted records in the recycle bin
    question: Which records are sitting in the recycle bin?
  - id: deleteEntities
    intent: Permanently delete records from the recycle bin
    question: How do I permanently delete records from the recycle bin?
  - id: deleteAllEntities
    intent: Permanently delete everything in the recycle bin
    question: How do I empty the recycle bin permanently?
  phrasing_ops: 5
  slug: zoho-recycle-bin-api
- baseURL_template: https://zohoapis.{dc}/crm/{version}
  baseurl_source: spec_template
  description: The Settings API from Zoho, for settings.
  name: Zoho Settings API
  slug: zoho-settings-api
- description: The Task Comments API from Zoho, for task comments.
  name: Zoho Task Comments API
  phrasing_intents:
  - id: getTaskComment
    intent: Get a comment on a task
    question: What does a specific comment on a task say?
  - id: updateTaskComment
    intent: Edit a comment on a task
    question: Can I change what a comment on a task says?
  - id: getTaskComments
    intent: List comments on a task
    question: What comments have been left on a task?
  - id: createTaskComment
    intent: Comment on a task
    question: How do I leave a comment on a task?
  phrasing_ops: 4
  slug: zoho-task-comments-api
- description: The Template Folders API from Zoho, for template folders.
  name: Zoho Template Folders API
  phrasing_intents:
  - id: getTemplateFolders
    intent: List template folders
    question: Which template folders exist in a department?
  - id: addTemplateFolder
    intent: Create a template folder
    question: How do I create a folder for templates in a department?
  - id: getTemplateFolder
    intent: Get a template folder
    question: What are the details of one template folder?
  - id: updateTemplateFolder
    intent: Update a template folder
    question: Can I rename an existing template folder?
  - id: deleteTemplateFolder
    intent: Delete a template folder
    question: How do I delete a template folder?
  phrasing_ops: 5
  slug: zoho-template-folders-api
- description: The Time Tracking API from Zoho, for time tracking.
  name: Zoho Time Tracking API
  phrasing_intents:
  - id: getTimeTrackingSetup
    intent: Get a department's time tracking settings
    question: Is time tracking turned on for a department?
  - id: updateTimeTrackingSettings
    intent: Update a department's time tracking settings
    question: How do I change the billing type for time tracking in a department?
  - id: saveTimeTrackingSettings
    intent: Create a department's time tracking settings
    question: How do I turn on time tracking for a new department?
  - id: getTimeTrackBillingHistory
    intent: List time tracking billing history for a department
    question: What changes have been made to time tracking billing preferences?
  phrasing_ops: 4
  slug: zoho-time-tracking-api
- description: The Validation Rules API from Zoho, for validation rules.
  name: Zoho Validation Rules API
  phrasing_intents:
  - id: getValidationRule
    intent: Get a layout validation rule
    question: How do I see the conditions of one validation rule on a layout?
  - id: deleteValidationRule
    intent: Delete a layout validation rule
    question: How do I remove a validation rule from a layout?
  - id: updateValidationRule
    intent: Update a layout validation rule
    question: How do I change the field conditions of an existing layout validation rule?
  - id: createValidationRule
    intent: Create a validation rule on a layout
    question: How do I add a validation rule that checks a field's value on a layout?
  - id: getValidationRules
    intent: List validation rules for a layout
    question: Which validation rules exist for a layout in my department?
  phrasing_ops: 5
  slug: zoho-validation-rules-api
artifact_total: 516
collections:
- collection_type: open
  name: Helpcenter Account API
  slug: open-zoho-account-api
- collection_type: open
  name: Helpcenter AccountAttachment API
  slug: open-zoho-accountattachment-api
- collection_type: open
  name: Helpcenter AccountComments API
  slug: open-zoho-accountcomments-api
- collection_type: open
  name: Helpcenter AccountContactMappingInfo API
  slug: open-zoho-accountcontactmappinginfo-api
- collection_type: open
  name: Helpcenter AccountDeduplication API
  slug: open-zoho-accountdeduplication-api
- collection_type: open
  name: Helpcenter AccountFollowers API
  slug: open-zoho-accountfollowers-api
- collection_type: open
  name: Helpcenter AccountSla API
  slug: open-zoho-accountsla-api
- collection_type: open
  name: Helpcenter AccountTimeEntry API
  slug: open-zoho-accounttimeentry-api
- collection_type: open
  name: Helpcenter Actions API
  slug: open-zoho-actions-api
- collection_type: open
  name: Helpcenter Activity API
  slug: open-zoho-activity-api
- collection_type: open
  name: Helpcenter Agent API
  slug: open-zoho-agent-api
- collection_type: open
  name: Helpcenter AgentPresence API
  slug: open-zoho-agentpresence-api
- collection_type: open
  name: Helpcenter AgentSignatures API
  slug: open-zoho-agentsignatures-api
- collection_type: open
  name: Helpcenter AgentTimeEntry API
  slug: open-zoho-agenttimeentry-api
- collection_type: open
  name: Helpcenter Apis API
  slug: open-zoho-apis-api
- collection_type: open
  name: Helpcenter Appointments S API
  slug: open-zoho-appointments-s-api
- collection_type: open
  name: Helpcenter Article API
  slug: open-zoho-article-api
- collection_type: open
  name: Helpcenter ArticleAttachment API
  slug: open-zoho-articleattachment-api
- collection_type: open
  name: Helpcenter ArticleComment API
  slug: open-zoho-articlecomment-api
- collection_type: open
  name: Helpcenter ArticleFeedback API
  slug: open-zoho-articlefeedback-api
- collection_type: open
  name: Helpcenter ArticleTranslation API
  slug: open-zoho-articletranslation-api
- collection_type: open
  name: Helpcenter Attachments API
  slug: open-zoho-attachments-api
- collection_type: open
  name: Helpcenter AutomationEngine API
  slug: open-zoho-automationengine-api
- collection_type: open
  name: Helpcenter AutomationFeatureCount API
  slug: open-zoho-automationfeaturecount-api
- collection_type: open
  name: Helpcenter Backup API
  slug: open-zoho-backup-api
- collection_type: open
  name: Helpcenter Badge API
  slug: open-zoho-badge-api
- collection_type: open
  name: Helpcenter blueprints API
  slug: open-zoho-blueprints-api
- collection_type: open
  name: Helpcenter blueprintTransitions API
  slug: open-zoho-blueprinttransitions-api
- collection_type: open
  name: Helpcenter BugInteg API
  slug: open-zoho-buginteg-api
- collection_type: open
  name: Helpcenter Bulk Export - Asynchronous API
  slug: open-zoho-bulk-export-asynchronous-api
- collection_type: open
  name: Helpcenter Bulk Export - Synchronous API
  slug: open-zoho-bulk-export-synchronous-api
- collection_type: open
  name: Helpcenter Bulk Import - Asynchronous API
  slug: open-zoho-bulk-import-asynchronous-api
- collection_type: open
  name: Helpcenter Bulk Import - Batch API
  slug: open-zoho-bulk-import-batch-api
- collection_type: open
  name: Helpcenter Bulk Import - Synchronous API
  slug: open-zoho-bulk-import-synchronous-api
- collection_type: open
  name: Helpcenter BulkImport API
  slug: open-zoho-bulkimport-api
- collection_type: open
  name: Helpcenter BusinessHour API
  slug: open-zoho-businesshour-api
- collection_type: open
  name: Helpcenter Call API
  slug: open-zoho-call-api
- collection_type: open
  name: Helpcenter CallComments API
  slug: open-zoho-callcomments-api
- collection_type: open
  name: Helpcenter Channel API
  slug: open-zoho-channel-api
- collection_type: open
  name: Helpcenter Community API
  slug: open-zoho-community-api
- collection_type: open
  name: Helpcenter CommunityAttachment API
  slug: open-zoho-communityattachment-api
- collection_type: open
  name: Helpcenter CommunityCategory API
  slug: open-zoho-communitycategory-api
- collection_type: open
  name: Helpcenter CommunityComment API
  slug: open-zoho-communitycomment-api
- collection_type: open
  name: Helpcenter CommunityPreferences API
  slug: open-zoho-communitypreferences-api
- collection_type: open
  name: Helpcenter CommunityTopic API
  slug: open-zoho-communitytopic-api
- collection_type: open
  name: Helpcenter CommunityUser API
  slug: open-zoho-communityuser-api
- collection_type: open
  name: Helpcenter Composite Requests API
  slug: open-zoho-composite-requests-api
- collection_type: open
  name: Helpcenter Contact API
  slug: open-zoho-contact-api
- collection_type: open
  name: Helpcenter Contact Roles API
  slug: open-zoho-contact-roles-api
- collection_type: open
  name: Helpcenter ContactAttachment API
  slug: open-zoho-contactattachment-api
- collection_type: open
  name: Helpcenter ContactComments API
  slug: open-zoho-contactcomments-api
- collection_type: open
  name: Helpcenter ContactDeduplication API
  slug: open-zoho-contactdeduplication-api
- collection_type: open
  name: Helpcenter ContactFollowers API
  slug: open-zoho-contactfollowers-api
- collection_type: open
  name: Helpcenter ContactProfile API
  slug: open-zoho-contactprofile-api
- collection_type: open
  name: Helpcenter Contacts API
  slug: open-zoho-contacts-api
- collection_type: open
  name: Helpcenter ContactTimeEntry API
  slug: open-zoho-contacttimeentry-api
- collection_type: open
  name: Helpcenter Contract API
  slug: open-zoho-contract-api
- collection_type: open
  name: Helpcenter Coql API
  slug: open-zoho-coql-api
- collection_type: open
  name: Helpcenter CountriesAndLanguages API
  slug: open-zoho-countriesandlanguages-api
- collection_type: open
  name: Helpcenter CustomerHappiness API
  slug: open-zoho-customerhappiness-api
- collection_type: open
  name: Helpcenter CustomView API
  slug: open-zoho-customview-api
- collection_type: open
  name: Helpcenter DashboardMetrics API
  slug: open-zoho-dashboardmetrics-api
- collection_type: open
  name: Helpcenter Dashboards API
  slug: open-zoho-dashboards-api
- collection_type: open
  name: Helpcenter Data APIs API
  slug: open-zoho-data-apis-api
- collection_type: open
  name: Helpcenter Deleted API
  slug: open-zoho-deleted-api
- collection_type: open
  name: Helpcenter Department API
  slug: open-zoho-department-api
- collection_type: open
  name: Helpcenter DependencyMappings API
  slug: open-zoho-dependencymappings-api
- collection_type: open
  name: Helpcenter DisplayEntity API
  slug: open-zoho-displayentity-api
- collection_type: open
  name: Helpcenter DomainMapping API
  slug: open-zoho-domainmapping-api
- collection_type: open
  name: Helpcenter Email Drafts API
  slug: open-zoho-email-drafts-api
- collection_type: open
  name: Helpcenter EmailFailureAlert API
  slug: open-zoho-emailfailurealert-api
- collection_type: open
  name: Helpcenter Emails API
  slug: open-zoho-emails-api
- collection_type: open
  name: Helpcenter Emails Sharing Details API
  slug: open-zoho-emails-sharing-details-api
- collection_type: open
  name: Helpcenter EmailTemplates API
  slug: open-zoho-emailtemplates-api
- collection_type: open
  name: Helpcenter Embed APIs API
  slug: open-zoho-embed-apis-api
- collection_type: open
  name: Helpcenter EntityBlueprints API
  slug: open-zoho-entityblueprints-api
- collection_type: open
  name: Helpcenter Event API
  slug: open-zoho-event-api
- collection_type: open
  name: Helpcenter EventComments API
  slug: open-zoho-eventcomments-api
- collection_type: open
  name: Helpcenter Events API
  slug: open-zoho-events-api
- collection_type: open
  name: Helpcenter Features API
  slug: open-zoho-features-api
- collection_type: open
  name: Helpcenter Field API
  slug: open-zoho-field-api
- collection_type: open
  name: Helpcenter Files API
  slug: open-zoho-files-api
- collection_type: open
  name: Helpcenter Finance API
  slug: open-zoho-finance-api
- collection_type: open
  name: Helpcenter Followers API
  slug: open-zoho-followers-api
- collection_type: open
  name: Helpcenter GenericAction API
  slug: open-zoho-genericaction-api
- collection_type: open
  name: Helpcenter Global Picklists API
  slug: open-zoho-global-picklists-api
- collection_type: open
  name: Helpcenter API
  slug: open-zoho-helpcenter-api
- collection_type: open
  name: Helpcenter HelpcenterGroups API
  slug: open-zoho-helpcentergroups-api
- collection_type: open
  name: Helpcenter HolidayList API
  slug: open-zoho-holidaylist-api
- collection_type: open
  name: Helpcenter Holidays API
  slug: open-zoho-holidays-api
- collection_type: open
  name: Helpcenter IM_Channel API
  slug: open-zoho-im-channel-api
- collection_type: open
  name: Helpcenter IM_Message API
  slug: open-zoho-im-message-api
- collection_type: open
  name: Helpcenter IM_Metrics API
  slug: open-zoho-im-metrics-api
- collection_type: open
  name: Helpcenter IM_Session API
  slug: open-zoho-im-session-api
- collection_type: open
  name: Helpcenter IMCannedMessage API
  slug: open-zoho-imcannedmessage-api
- collection_type: open
  name: Helpcenter Import API
  slug: open-zoho-import-api
- collection_type: open
  name: Helpcenter IMTemplateMessage API
  slug: open-zoho-imtemplatemessage-api
- collection_type: open
  name: Helpcenter KbCategory API
  slug: open-zoho-kbcategory-api
- collection_type: open
  name: Helpcenter KbCategoryLogo API
  slug: open-zoho-kbcategorylogo-api
- collection_type: open
  name: Helpcenter KBRootCategory API
  slug: open-zoho-kbrootcategory-api
- collection_type: open
  name: Helpcenter KBSection API
  slug: open-zoho-kbsection-api
- collection_type: open
  name: Helpcenter Label API
  slug: open-zoho-label-api
- collection_type: open
  name: Helpcenter Layout API
  slug: open-zoho-layout-api
- collection_type: open
  name: Helpcenter LayoutRuleCriteria API
  slug: open-zoho-layoutrulecriteria-api
- collection_type: open
  name: Helpcenter LayoutRules API
  slug: open-zoho-layoutrules-api
- collection_type: open
  name: Helpcenter Layouts API
  slug: open-zoho-layouts-api
- collection_type: open
  name: Helpcenter Leads API
  slug: open-zoho-leads-api
- collection_type: open
  name: Helpcenter License API
  slug: open-zoho-license-api
- collection_type: open
  name: Helpcenter Locking Information S API
  slug: open-zoho-locking-information-s-api
- collection_type: open
  name: Helpcenter MailReplyAddress API
  slug: open-zoho-mailreplyaddress-api
- collection_type: open
  name: Helpcenter Metadata APIs API
  slug: open-zoho-metadata-apis-api
- collection_type: open
  name: Helpcenter Modeling APIs API
  slug: open-zoho-modeling-apis-api
- collection_type: open
  name: Helpcenter Module API
  slug: open-zoho-module-api
- collection_type: open
  name: Helpcenter NewTicketHistory API
  slug: open-zoho-newtickethistory-api
- collection_type: open
  name: Helpcenter Notes API
  slug: open-zoho-notes-api
- collection_type: open
  name: Helpcenter Org API
  slug: open-zoho-org-api
- collection_type: open
  name: Helpcenter Organization API
  slug: open-zoho-organization-api
- collection_type: open
  name: Helpcenter PendingApproval API
  slug: open-zoho-pendingapproval-api
- collection_type: open
  name: Helpcenter Permalink API
  slug: open-zoho-permalink-api
- collection_type: open
  name: Helpcenter Photo API
  slug: open-zoho-photo-api
- collection_type: open
  name: Helpcenter PinnedConversation API
  slug: open-zoho-pinnedconversation-api
- collection_type: open
  name: Helpcenter Product API
  slug: open-zoho-product-api
- collection_type: open
  name: Helpcenter ProductAttachment API
  slug: open-zoho-productattachment-api
- collection_type: open
  name: Helpcenter Profile API
  slug: open-zoho-profile-api
- collection_type: open
  name: Helpcenter Read API
  slug: open-zoho-read-api
- collection_type: open
  name: Helpcenter Records API
  slug: open-zoho-records-api
- collection_type: open
  name: Helpcenter Recyclebin API
  slug: open-zoho-recyclebin-api
- collection_type: open
  name: Helpcenter Reports API
  slug: open-zoho-reports-api
- collection_type: open
  name: Helpcenter Role API
  slug: open-zoho-role-api
- collection_type: open
  name: Helpcenter RoutingPreference API
  slug: open-zoho-routingpreference-api
- collection_type: open
  name: Helpcenter RuleGroup API
  slug: open-zoho-rulegroup-api
- collection_type: open
  name: Helpcenter Search API
  slug: open-zoho-search-api
- collection_type: open
  name: Helpcenter Services S API
  slug: open-zoho-services-s-api
- collection_type: open
  name: Helpcenter Settings API
  slug: open-zoho-settings-api
- collection_type: open
  name: Helpcenter Sharing & Collaboration APIs API
  slug: open-zoho-sharing-collaboration-apis-api
- collection_type: open
  name: Helpcenter SharingRule API
  slug: open-zoho-sharingrule-api
- collection_type: open
  name: Helpcenter Skill API
  slug: open-zoho-skill-api
- collection_type: open
  name: Helpcenter SkillConfiguration API
  slug: open-zoho-skillconfiguration-api
- collection_type: open
  name: Helpcenter SkillType API
  slug: open-zoho-skilltype-api
- collection_type: open
  name: Helpcenter SubjectAccessRequest API
  slug: open-zoho-subjectaccessrequest-api
- collection_type: open
  name: Helpcenter SupportEmailDomain API
  slug: open-zoho-supportemaildomain-api
- collection_type: open
  name: Helpcenter SupportPlan API
  slug: open-zoho-supportplan-api
- collection_type: open
  name: Helpcenter Task API
  slug: open-zoho-task-api
- collection_type: open
  name: Helpcenter TaskAttachment API
  slug: open-zoho-taskattachment-api
- collection_type: open
  name: Helpcenter TaskComments API
  slug: open-zoho-taskcomments-api
- collection_type: open
  name: Helpcenter TaskTimeEntry API
  slug: open-zoho-tasktimeentry-api
- collection_type: open
  name: Helpcenter TaskTimer API
  slug: open-zoho-tasktimer-api
- collection_type: open
  name: Helpcenter Team API
  slug: open-zoho-team-api
- collection_type: open
  name: Helpcenter TemplateFolders API
  slug: open-zoho-templatefolders-api
- collection_type: open
  name: Helpcenter Thread API
  slug: open-zoho-thread-api
- collection_type: open
  name: Helpcenter Ticket API
  slug: open-zoho-ticket-api
- collection_type: open
  name: Helpcenter TicketApprovals API
  slug: open-zoho-ticketapprovals-api
- collection_type: open
  name: Helpcenter TicketAttachment API
  slug: open-zoho-ticketattachment-api
- collection_type: open
  name: Helpcenter TicketComment API
  slug: open-zoho-ticketcomment-api
- collection_type: open
  name: Helpcenter TicketCount API
  slug: open-zoho-ticketcount-api
- collection_type: open
  name: Helpcenter TicketFollowers API
  slug: open-zoho-ticketfollowers-api
- collection_type: open
  name: Helpcenter TicketTag API
  slug: open-zoho-tickettag-api
- collection_type: open
  name: Helpcenter TicketTemplate API
  slug: open-zoho-tickettemplate-api
- collection_type: open
  name: Helpcenter TicketTimeEntry API
  slug: open-zoho-tickettimeentry-api
- collection_type: open
  name: Helpcenter TicketTimer API
  slug: open-zoho-tickettimer-api
- collection_type: open
  name: Helpcenter Timeline API
  slug: open-zoho-timeline-api
- collection_type: open
  name: Helpcenter TimeTracking API
  slug: open-zoho-timetracking-api
- collection_type: open
  name: Helpcenter Upload API
  slug: open-zoho-upload-api
- collection_type: open
  name: Helpcenter Upsert API
  slug: open-zoho-upsert-api
- collection_type: open
  name: Helpcenter User API
  slug: open-zoho-user-api
- collection_type: open
  name: Helpcenter User Management APIs API
  slug: open-zoho-user-management-apis-api
- collection_type: open
  name: Helpcenter Users API
  slug: open-zoho-users-api
- collection_type: open
  name: Helpcenter ValidationRuleCriteria API
  slug: open-zoho-validationrulecriteria-api
- collection_type: open
  name: Helpcenter ValidationRules API
  slug: open-zoho-validationrules-api
- collection_type: open
  name: Helpcenter Webhook API
  slug: open-zoho-webhook-api
- collection_type: open
  name: Helpcenter Widget API
  slug: open-zoho-widget-api
- collection_type: open
  name: Helpcenter Workflow Configurations API
  slug: open-zoho-workflow-configurations-api
- collection_type: open
  name: Helpcenter Write API
  slug: open-zoho-write-api
- collection_type: open
  name: Helpcenter Zia Org Enrichment API
  slug: open-zoho-zia-org-enrichment-api
- collection_type: open
  name: Helpcenter Zoho CRM Related Records API API
  slug: open-zoho-zoho-crm-related-records-api-api
common:
- group: agent
  href: https://artifacts.apis.io/zoho/agentic-access/zoho-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zoho-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zoho/rules/zoho-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho/json-ld/zoho-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zoho-context.jsonld
- group: design
  href: https://artifacts.apis.io/zoho/vocabulary/zoho-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoho-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zoho/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zoho/data-model/zoho-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zoho-data-model.yml
- group: design
  href: https://artifacts.apis.io/zoho/conventions/zoho-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zoho-conventions.yml
- group: design
  href: https://artifacts.apis.io/zoho/conventions/zoho-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoho-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://bugbounty.zohocorp.com/bb/info
- group: design
  href: https://artifacts.apis.io/zoho/errors/zoho-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoho-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zoho/conformance/zoho-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoho-conformance.yml
- group: other
  href: https://artifacts.apis.io/zoho/overlays/zoho-account-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zoho-account-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zoho/llms/zoho-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoho-llms.txt
- group: auth
  href: https://artifacts.apis.io/zoho/well-known/zoho-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoho-security.txt
- group: agent
  href: https://artifacts.apis.io/zoho/well-known/zoho-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoho-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoho/hosts/zoho-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoho-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoho/integrations/zoho-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zoho-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoho/vendors/zoho-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoho-vendors.yml
- group: build
  href: https://artifacts.apis.io/zoho/packages/zoho-packages.yml
  title: ''
  type: Packages
  url: packages/zoho-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.zoho.com/signup.html?src=zindex
- group: company
  title: ''
  type: Newsroom
  url: https://www.zoho.com/news/mercedes-benz-india-and-zoho-launches-skyline-a-bespoke-and-decentralized-dealer-management-system-redefining-customer-experience-by-offering-a-state-of-art-seamless-and-integrated-customer-journey.html
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.zoho.com/
- group: auth
  href: https://artifacts.apis.io/zoho/authentication/zoho-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoho-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zoho/scopes/zoho-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zoho-scopes.yml
- group: operate
  title: ''
  type: Support
  url: https://help.zoho.com/portal/en/home
- group: operate
  href: https://artifacts.apis.io/zoho/rate-limits/zoho-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoho-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zoho/finops/zoho-finops.yml
  title: ''
  type: FinOps
  url: finops/zoho-finops.yml
- group: commercial
  href: https://artifacts.apis.io/zoho/plans/zoho-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoho-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.zoho.com/
- group: other
  href: https://artifacts.apis.io/zoho/capabilities/zoho-capability-edges.yml
  title: Zoho Business Capability Map
  type: CapabilityMap
  url: capabilities/zoho-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/zoho/security/zoho-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoho-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoho/security/zoho-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoho-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zoho
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zoho.com/developer/
- group: auth
  title: ''
  type: Authentication
  url: https://www.zoho.com/developer/rest-api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zoho.com/developer/help/extensions/getting-started.html
- group: start
  title: ''
  type: Signup
  url: https://www.zoho.com/developer/signup.html
- group: company
  title: ''
  type: Blog
  url: https://www.zoho.com/blog/developer
- group: operate
  title: ''
  type: StatusPage
  url: https://zohostatus.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoho.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoho.com/terms.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zoho
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoho.com/one/pricing/
- group: build
  title: Embedded App JS SDK
  type: Tools
  url: https://github.com/zoho/embeddedApp-js-sdk
- group: build
  title: Hawking - Natural Language Date Parser
  type: Tools
  url: https://github.com/zoho/hawking
- group: build
  title: Zoho Flow Connector for Moodle
  type: Integrations
  url: https://github.com/zoho/moodle-local_zohoflow
- group: build
  title: Zoho Tables n8n Node
  type: Integrations
  url: https://github.com/zoho/zoho_tables_n8n
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/zoho/analytics-mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zoho/zohosheet-cli-agent-skill
- group: commercial
  href: https://artifacts.apis.io/zoho/terms/zoho-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zoho-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zoho/privacy/zoho-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zoho-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zoho/eligibility/zoho-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zoho-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zoho/zoho-billing-ai
created: '2025-02-08'
description: Zoho is a comprehensive cloud software suite offering 55+ integrated business applications for sales, marketing, customer service, finance, HR, collaboration, and custom solutions, trusted by over 130 million users worldwide.
features:
- 'Zoho CRM Standard: ₹800/user/mo (~$10)'
- 'Zoho CRM Professional: ₹1,400/user/mo (CPQ, inventory)'
- 'Zoho CRM Enterprise: ₹2,400/user/mo (Zia AI)'
- 'Zoho CRM Ultimate: ₹2,600/user/mo'
- 'Zoho One (45+ apps bundle): ~$37/user/mo annual all-employee'
- REST API v2/v8 for CRM, Books, Mail, etc.
- 'API credits scale with tier: 5K (Std), 10K (Pro), 25K (Ent), 50K (Ult) per day'
- Per-user 10 concurrent calls
- OAuth 2.0 + self-client tokens
- Webhooks for record changes
- Zia AI assistant (Enterprise+)
- Deluge custom scripting language
- Marketplace extensions
- Multi-region data centers (US, EU, IN, AU, JP, CA)
- GDPR + HIPAA + SOC 2
- 'Bundles: Zoho One (full suite), Workplace, CRM Plus, Finance Plus, etc.'
finops:
- has_sources: true
  method: derived
  name: Zoho Finops
  primary_unit: user
  service_category: ''
  slug: zoho-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: ActionResponse
  property_count: 1
  slug: zoho-action-response
- name: AddColumnConfig
  property_count: 4
  slug: zoho-add-column-config
- name: AddRowConfig
  property_count: 3
  slug: zoho-add-row-config
- name: ApiName
  property_count: 0
  slug: zoho-api-name
- name: AttachmentListResponse
  property_count: 2
  slug: zoho-attachment-list-response
- name: AttachmentSuccessResponse
  property_count: 1
  slug: zoho-attachment-success-response
- name: BatchImportSuccessResponse
  property_count: 3
  slug: zoho-batch-import-success-response
- name: BulkOperationResponse
  property_count: 1
  slug: zoho-bulk-operation-response
- name: ChangeWorkspaceUsersRoleConfig
  property_count: 3
  slug: zoho-change-workspace-users-role-config
- name: ChangeWorkspaceUsersStatusConfig
  property_count: 3
  slug: zoho-change-workspace-users-status-config
- name: ConversionRequestWrapper
  property_count: 1
  slug: zoho-conversion-request-wrapper
- name: ConversionScheduledWrapper
  property_count: 1
  slug: zoho-conversion-scheduled-wrapper
- name: ConversionSuccessWrapper
  property_count: 1
  slug: zoho-conversion-success-wrapper
- name: CoqlFieldSchema
  property_count: 74
  slug: zoho-coql-field-schema
- name: CreateAutoMLAnalysisConfig
  property_count: 8
  slug: zoho-create-auto-mlanalysis-config
- name: CreateAutoMLAnalysisDeploymentConfig
  property_count: 9
  slug: zoho-create-auto-mlanalysis-deployment-config
- name: CreateGroupConfig
  property_count: 7
  slug: zoho-create-group-config
- name: CreatePrivateUrlConfig
  property_count: 10
  slug: zoho-create-private-url-config
- name: CreateReportConfig
  property_count: 10
  slug: zoho-create-report-config
- name: CreateSimilarViewsConfig
  property_count: 4
  slug: zoho-create-similar-views-config
- name: currencyFieldJson
  property_count: 7
  slug: zoho-currency-field-json
- name: currencyFieldResponse
  property_count: 3
  slug: zoho-currency-field-response
- name: DataError
  property_count: 4
  slug: zoho-data-error
- name: decimalFieldJson
  property_count: 5
  slug: zoho-decimal-field-json
- name: DeleteRelationsSuccessResponse
  property_count: 1
  slug: zoho-delete-relations-success-response
- name: DeleteRowsConfig
  property_count: 2
  slug: zoho-delete-rows-config
- name: Delete207SuccessResponse
  property_count: 4
  slug: zoho-delete207-success-response
- name: emailThreadResponseJson
  property_count: 29
  slug: zoho-email-thread-response-json
- name: emailThreadSendReply
  property_count: 6
  slug: zoho-email-thread-send-reply
- name: Error Response Core
  property_count: 4
  slug: zoho-error-response-core1168955151
- name: Error Response Core
  property_count: 4
  slug: zoho-error-response-core1544688711
- name: Error Response Core
  property_count: 4
  slug: zoho-error-response-core2137699283
- name: Error Response Core
  property_count: 4
  slug: zoho-error-response-core297287888
- name: ExistImportSuccessResponse
  property_count: 3
  slug: zoho-exist-import-success-response
- name: ExportJobCreationResponse
  property_count: 3
  slug: zoho-export-job-creation-response
- name: ExportJobDetailsResponse
  property_count: 3
  slug: zoho-export-job-details-response
- name: faceBookThreadResponse
  property_count: 23
  slug: zoho-face-book-thread-response
- name: facebookSendReply
  property_count: 1
  slug: zoho-facebook-send-reply
- name: FieldLabel
  property_count: 0
  slug: zoho-field-label
- name: FieldRequestBodySchema
  property_count: 1
  slug: zoho-field-request-body-schema
- name: FieldSchema
  property_count: 72
  slug: zoho-field-schema
- name: FieldUpdateRequestBodySchema
  property_count: 1
  slug: zoho-field-update-request-body-schema
- name: forumSendReply
  property_count: 1
  slug: zoho-forum-send-reply
- name: fourmsThreadResponse
  property_count: 23
  slug: zoho-fourms-thread-response
- name: GetAllRuleGroupsResponse
  property_count: 1
  slug: zoho-get-all-rule-groups-response
- name: GetAutoMLAnalysisDetailsResponse
  property_count: 3
  slug: zoho-get-auto-mlanalysis-details-response
- name: GetDatasourcesResponse
  property_count: 3
  slug: zoho-get-datasources-response
- name: GetPublishConfigurationsResponse
  property_count: 3
  slug: zoho-get-publish-configurations-response
- name: GetQueryTableDetailsResponse
  property_count: 3
  slug: zoho-get-query-table-details-response
- name: GetResourceDetailsResponse
  property_count: 3
  slug: zoho-get-resource-details-response
- name: GetSlideshowDetailsResponse
  property_count: 3
  slug: zoho-get-slideshow-details-response
- name: GetSlideshowsResponse
  property_count: 3
  slug: zoho-get-slideshows-response
- name: GetSubscriptionDetailsResponse
  property_count: 3
  slug: zoho-get-subscription-details-response
- name: GetTableMetadataResponse
  property_count: 3
  slug: zoho-get-table-metadata-response
- name: GetUsersResponse
  property_count: 3
  slug: zoho-get-users-response
- name: GetWorkspaceSharedDetailsResponse
  property_count: 3
  slug: zoho-get-workspace-shared-details-response
- name: GetWorkspaceUsersResponse
  property_count: 3
  slug: zoho-get-workspace-users-response
- name: GetservicessResponse200
  property_count: 1
  slug: zoho-getservicess-response200
- name: GetworkflowconfigurationsResponse200
  property_count: 1
  slug: zoho-getworkflowconfigurations-response200
- name: GroupMembersConfig
  property_count: 3
  slug: zoho-group-members-config
- name: GroupMembersRemovalConfig
  property_count: 3
  slug: zoho-group-members-removal-config
- name: HolidaysSuccessResponse
  property_count: 1
  slug: zoho-holidays-success-response
- name: Id
  property_count: 0
  slug: zoho-id
- name: ImportJobCreationResponse
  property_count: 3
  slug: zoho-import-job-creation-response
- name: ImportJobDetailsResponse
  property_count: 3
  slug: zoho-import-job-details-response
- name: ImportSuccessResponse
  property_count: 3
  slug: zoho-import-success-response
- name: Info
  property_count: 4
  slug: zoho-info
- name: integerFieldJson
  property_count: 4
  slug: zoho-integer-field-json
- name: IsAllowedResponse
  property_count: 1
  slug: zoho-is-allowed-response
- name: LicenseFeatureListResponse
  property_count: 1
  slug: zoho-license-feature-list-response
- name: MakeViewsPublicConfig
  property_count: 6
  slug: zoho-make-views-public-config
- name: ModulepluralLabel
  property_count: 0
  slug: zoho-moduleplural-label
- name: OrgDetails
  property_count: 37
  slug: zoho-org-details
- name: phoneFieldJson
  property_count: 4
  slug: zoho-phone-field-json
- name: PickListDisplayValue
  property_count: 0
  slug: zoho-pick-list-display-value
- name: PickListReferenceValue
  property_count: 0
  slug: zoho-pick-list-reference-value
- name: PlanInfoResponse
  property_count: 8
  slug: zoho-plan-info-response
- name: Post207multistatusResponse207
  property_count: 4
  slug: zoho-post207multistatus-response207
- name: PostappointmentssRequest
  property_count: 1
  slug: zoho-postappointmentss-request
- name: PostservicessRequest
  property_count: 2
  slug: zoho-postservicess-request
- name: RecordGETSucessResponse
  property_count: 2
  slug: zoho-record-getsucess-response
- name: RecordSuccessResponse
  property_count: 1
  slug: zoho-record-success-response
- name: RecordsInputSchema
  property_count: 4
  slug: zoho-records-input-schema
- name: RelatedList
  property_count: 21
  slug: zoho-related-list
- name: RuleGroupCreateRequest
  property_count: 7
  slug: zoho-rule-group-create-request
- name: RuleGroupResponse
  property_count: 12
  slug: zoho-rule-group-response
- name: RuleGroupUpdateRequest
  property_count: 8
  slug: zoho-rule-group-update-request
- name: SendMailRequest
  property_count: 1
  slug: zoho-send-mail-request
- name: ShareViewsConfig
  property_count: 15
  slug: zoho-share-views-config
- name: SuccessResponse
  property_count: 1
  slug: zoho-success-response
- name: TerritoryGetResponse
  property_count: 2
  slug: zoho-territory-get-response
- name: TerritoryGETSchema
  property_count: 14
  slug: zoho-territory-getschema
- name: TerritorySchedueledSuccessCode
  property_count: 1
  slug: zoho-territory-schedueled-success-code
- name: textFieldJson
  property_count: 4
  slug: zoho-text-field-json
- name: UpdateLayoutRequest
  property_count: 1
  slug: zoho-update-layout-request
- name: UpdateLayoutSuccessResponse
  property_count: 1
  slug: zoho-update-layout-success-response
- name: UpdatePublishConfigurationsConfig
  property_count: 13
  slug: zoho-update-publish-configurations-config
- name: UpdateReportConfig
  property_count: 8
  slug: zoho-update-report-config
- name: UpdateRowsConfig
  property_count: 6
  slug: zoho-update-rows-config
- name: UpdateSharedDetailsConfig
  property_count: 10
  slug: zoho-update-shared-details-config
- name: UpsertRelationsRequest
  property_count: 1
  slug: zoho-upsert-relations-request
- name: UpsertRelationsSuccessResponse
  property_count: 1
  slug: zoho-upsert-relations-success-response
- name: UserDetails
  property_count: 54
  slug: zoho-user-details
- name: User
  property_count: 46
  slug: zoho-user
- name: ValidationErrorWrapper
  property_count: 1
  slug: zoho-validation-error-wrapper
jsonld:
- class_count: 120
  name: Zoho Context
  property_count: 81
  slug: zoho-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-16'
name: Zoho
nav: Providers
network: true
overview: 'Zoho publishes 267 API contracts, indexed on the [APIs.io](https://apis.io/) network as 204 APIs, including Books, Billing, Account API, and 201 more. Tagged areas include Analytics, Collaboration, CRM, Customer Service, and Email.


  The Zoho catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zoho''s developer surface includes signup flow, documentation, authentication, support, getting-started guide, engineering blog, pricing, and 46 more developer resources.'
plans:
- name: Zoho Plans Pricing
  plan_count: 2
  slug: zoho-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 7
  name: Zoho Rate Limits
  slug: zoho-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Zoho API Rules
  rule_count: 59
  severity_counts:
    error: 30
    hint: 0
    info: 7
    warn: 22
  slug: zoho-rules
scopes:
- name: Zoho Scopes
  scope_count: 438
  slug: zoho-scopes
  summary_line: 438 scopes · authorizationCode
score:
  band: exemplar
  composite: 69.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.37
      facet: regulatory
      mean: 18.8
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 63.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.49
  coverage:
    artifact_dirs: 43
    catalog_earned: 74.8
    catalog_earned_first_party: 20.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 61.9
    developer_ergonomics: 78.5
    discoverability: 82.1
    operational_transparency: 57.1
  previous_composite: 69.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 36.3
      derived: 0
      marker_coverage: 0.0
      total: 441
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/zoho/zoho-2026-06-20T201931.png
security:
- kind: authentication
  name: Zoho Authentication
  slug: zoho-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Zoho Domain Security
  slug: zoho-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoho Vulnerability Disclosure
  slug: zoho-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: zoho-manage-account
  slug: zoho-manage-account
  url: https://artifacts.apis.io/zoho/skills/zoho-manage-account.md
- name: zoho-mark-invoices-sent
  slug: zoho-mark-invoices-sent
  url: https://artifacts.apis.io/zoho/skills/zoho-mark-invoices-sent.md
- name: zoho-read-bulk-job
  slug: zoho-read-bulk-job
  url: https://artifacts.apis.io/zoho/skills/zoho-read-bulk-job.md
- name: zoho-record-crud
  slug: zoho-record-crud
  url: https://artifacts.apis.io/zoho/skills/zoho-record-crud.md
- name: zoho-write-bulk-job
  slug: zoho-write-bulk-job
  url: https://artifacts.apis.io/zoho/skills/zoho-write-bulk-job.md
slug: zoho
tags:
- Analytics
- Collaboration
- CRM
- Customer Service
- Email
- Finance
- Human Resources
- Project Management
- Zoho
website: https://www.zoho.com/
---
