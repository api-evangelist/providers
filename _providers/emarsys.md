---
access_model:
  confidence: high
  label: Enterprise sales, no self-serve signup
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://emarsys.com/request-pricing/
  - https://emarsys.com/demo/
  - plans/emarsys-plans-pricing.yml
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
    openapi_examples: partial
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
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 72
  human_in_the_loop: 1
  name: SAP Emarsys Agentic Access
  operation_count: 136
  slug: emarsys-agentic-access
  summary_line: 136 operations · 72 acting · 1 human-in-the-loop
api_count: 25
apis:
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Ac API from SAP Emarsys — 2 operation(s) for ac.
  name: SAP Emarsys Ac API
  phrasing_intents:
  - id: listPrograms
    intent: List Automation Center programs
    question: Which Automation Center programs are available to me?
  - id: deleteProgram
    intent: Delete an Automation Center program
    question: How do I delete an Automation Center program?
  phrasing_ops: 2
  slug: emarsys-ac-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Administrator API from SAP Emarsys — 7 operation(s) for administrator.
  name: SAP Emarsys Administrator API
  phrasing_intents:
  - id: createAdministratorAccount
    intent: Create an administrator account
    question: How do I add a new administrator to our account?
  - id: listAdministratorAccounts
    intent: List administrator users
    question: Which administrator users exist in my account?
  - id: GetAdministratorDetails
    intent: Get an administrator account
    question: What access level and language does a specific admin have?
  - id: updateAdministratorAccount
    intent: Update an administrator account
    question: How do I change an existing admin's email or password?
  - id: listAccessLevels
    intent: List administrator access levels
    question: What access levels can I assign to administrators?
  - id: createSessionForAdministratorAccount
    intent: Create an SSO session for an admin
    question: Can I log an administrator in from outside the app with SSO?
  - id: getUserInterfaceLanguages
    intent: List user interface languages
    question: Which languages can the admin interface be shown in?
  - id: listAdministratorStartPages
    intent: List admin start pages
    question: Where are administrators redirected after logging in?
  phrasing_ops: 8
  slug: emarsys-administrator-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Blocklist API from SAP Emarsys — 1 operation(s) for blocklist.
  name: SAP Emarsys Blocklist API
  phrasing_intents:
  - id: blocklistEntries
    intent: Block emails and domains from campaigns
    question: How do I stop certain emails or domains from receiving my campaigns?
  phrasing_ops: 1
  slug: emarsys-blocklist-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Campaigns API from SAP Emarsys — 1 operation(s) for campaigns.
  name: SAP Emarsys Campaigns API
  phrasing_intents:
  - id: postCampaignsResponseSummaryFilter
    intent: Summarize responses across campaigns
    question: How do I get a bulk summary of opens and clicks across several email campaigns?
  phrasing_ops: 1
  slug: emarsys-campaigns-api
- baseURL: https://api.sms-partner.io/sms/partner/v1
  baseurl_source: contract
  description: The Client Configuration API from SAP Emarsys — 1 operation(s) for client configuration.
  name: SAP Emarsys Client Configuration API
  phrasing_intents:
  - id: createOrUpdateClientConfiguration
    intent: Create or update a client's SMS configuration
    question: How do I save the custom field values a partner entered during SMS onboarding?
  - id: getClientConfiguration
    intent: Get a client's SMS configuration
    question: What custom field values are configured for my SMS partner client?
  - id: deleteClientConfiguration
    intent: Delete a client's SMS configuration
    question: Can I remove a client's configuration when they stop using SMS?
  phrasing_ops: 3
  slug: emarsys-client-configuration-api
- baseURL: https://api.sms-partner.io/sms/partner/v1
  baseurl_source: contract
  description: The Client Configuration Test API from SAP Emarsys — 1 operation(s) for client configuration test.
  name: SAP Emarsys Client Configuration Test API
  phrasing_intents:
  - id: testConnection
    intent: Test the connection to the SMS partner service
    question: How do I check that my SMS partner service connection works?
  phrasing_ops: 1
  slug: emarsys-client-configuration-test-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Condition API from SAP Emarsys — 1 operation(s) for condition.
  name: SAP Emarsys Condition API
  phrasing_intents:
  - id: listConditionalTextRules
    intent: List conditional text rules
    question: Which conditional text rules are set up for personalizing email content?
  phrasing_ops: 1
  slug: emarsys-condition-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Contact API from SAP Emarsys — 10 operation(s) for contact.
  name: SAP Emarsys Contact API
  phrasing_intents:
  - id: exportChangedContacts
    intent: Export contacts changed from a source
    question: How do I export contacts whose opt-in status changed from a form submission?
  - id: exportContactRegistrations
    intent: Export form registrations as CSV
    question: How do I export all contacts who registered through a form in a date range?
  - id: createContacts
    intent: Create new contacts
    question: How do I add new contacts to my account with their data mapped to field identifiers?
  - id: updateContacts
    intent: Update or create contacts
    question: How do I update existing contacts and create new ones if they don't exist?
  - id: deleteContactsBackup
    intent: Delete contacts
    question: How do I permanently delete contacts from my account?
  - id: listContactData
    intent: List values of a contact field
    question: How do I get the values of a specific field across all my contacts?
  - id: getContactId
    intent: Find a contact's internal ID
    question: How do I get the internal contact ID from an email or custom field value?
  - id: getContactData
    intent: Get field values for contacts
    question: How do I fetch the field values of specific contacts by their internal ID?
  phrasing_ops: 10
  slug: emarsys-contact-api
- baseURL: https://api.emarsys.net/sms/partner/v1
  baseurl_source: contract
  description: The Delivery Reports API from SAP Emarsys — 1 operation(s) for delivery reports.
  name: SAP Emarsys Delivery Reports API
  phrasing_intents:
  - id: sendDeliveryReports
    intent: Send delivery reports for SMS messages
    question: How do I report delivery status for SMS messages sent through Emarsys?
  phrasing_ops: 1
  slug: emarsys-delivery-reports-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Email API from SAP Emarsys — 34 operation(s) for email.
  name: SAP Emarsys Email API
  phrasing_intents:
  - id: exportContactList
    intent: Export a contact list as CSV
    question: How do I export a contact list to CSV for a file download?
  - id: exportResponses
    intent: Export email response data to CSV
    question: How do I export contacts who replied to a campaign in a date range?
  - id: previewEmailCampaignContents
    intent: Preview an email campaign
    question: Can I see how an email will render in HTML, plain text or mobile?
  - id: sendTestEmail
    intent: Send a test email to a recipient list
    question: How do I send a test email to a segment or contact list?
  - id: launchEmailCampaign
    intent: Launch an existing email campaign
    question: How do I send an email campaign to contacts already in the database?
  - id: launchEmailCampaignVirtualContacts
    intent: Launch an email to virtual contacts
    question: How do I send an email to a recipient who is not in the contact database?
  - id: stopEmailCampaign
    intent: Stop an existing email campaign
    question: How do I stop a triggered email campaign that is still running?
  - id: queryDeliveryStatus
    intent: Check the delivery status of an email
    question: Did my email campaign get delivered to recipients?
  phrasing_ops: 36
  slug: emarsys-email-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Emailcategory API from SAP Emarsys — 1 operation(s) for emailcategory.
  name: SAP Emarsys Emailcategory API
  phrasing_intents:
  - id: getEmailCampaignCategories
    intent: List email campaign categories
    question: What categories can I group email campaigns into?
  phrasing_ops: 1
  slug: emarsys-emailcategory-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Event API from SAP Emarsys — 6 operation(s) for event.
  name: SAP Emarsys Event API
  phrasing_intents:
  - id: createExternalEvent
    intent: Create an external event
    question: How do I create an external event so my CRM can trigger it?
  - id: listExternalEvents
    intent: List external events
    question: Which external events have I created for triggering emails?
  - id: QueryExternalEvent
    intent: Look up an external event
    question: What name does a given external event have?
  - id: updateExternalEvent
    intent: Rename an external event
    question: Can I rename an external event I already created?
  - id: listUsesOfExternalEvent
    intent: List programs and emails an external event triggers
    question: Which emails and programs use a given external event?
  - id: deleteExternalEvent
    intent: Delete an external event
    question: How do I delete an external event?
  - id: triggerExternalEvents
    intent: Trigger an external event for a contact
    question: How do I fire an external event for a contact?
  phrasing_ops: 7
  slug: emarsys-event-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Export API from SAP Emarsys — 3 operation(s) for export.
  name: SAP Emarsys Export API
  phrasing_intents:
  - id: exportSegment
    intent: Export a segment as CSV
    question: How do I export all the contacts in a segment to a CSV file?
  - id: checkExportStatus
    intent: Check an export's status
    question: Has my segment export finished yet?
  - id: downloadExportData
    intent: Download an export's CSV data
    question: How do I download the CSV file of a finished export?
  phrasing_ops: 3
  slug: emarsys-export-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Field API from SAP Emarsys — 5 operation(s) for field.
  name: SAP Emarsys Field API
  phrasing_intents:
  - id: createField
    intent: Create a custom contact field
    question: How do I add a new custom field to the contact database?
  - id: listAvailableFields
    intent: List the contact fields available for translation
    question: Which contact fields exist in a given language?
  - id: listAvailableChoicesOfASingleField
    intent: List options of a single-choice field
    question: What options are available for a single-choice field?
  - id: listAvailableChoicesOfMultipleField
    intent: List options of a multi-choice field
    question: What options exist for a multi-choice field?
  - id: deleteField
    intent: Delete a custom contact field
    question: How do I delete a custom field from the contact database?
  phrasing_ops: 5
  slug: emarsys-field-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The File API from SAP Emarsys — 4 operation(s) for file.
  name: SAP Emarsys File API
  phrasing_intents:
  - id: getMediaDatabaseFile
    intent: Get a media database file
    question: How do I fetch the details of a file in the media database?
  - id: listMediaDatabaseFiles
    intent: List media database files
    question: Which files are stored in the media database?
  - id: uploadFileIntoMediaDatabase
    intent: Upload a file to the media database
    question: How do I upload an image or document into the media database?
  - id: deleteMediaDatabaseFile
    intent: Delete a media database file
    question: How do I remove a file from the media database?
  phrasing_ops: 4
  slug: emarsys-file-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Filter API from SAP Emarsys — 10 operation(s) for filter.
  name: SAP Emarsys Filter API
  phrasing_intents:
  - id: createSegment
    intent: Create a contact segment
    question: How do I create a segment of contacts who opened a certain email?
  - id: listSegments
    intent: List contact segments
    question: Which contact segments have I defined?
  - id: updateContactCriteriaInSegment
    intent: Update a segment's contact criteria
    question: Can I change the contact rules of an existing segment?
  - id: getSegmentContactCriteria
    intent: Get a segment's contact criteria
    question: What contact criteria define a segment?
  - id: deleteSegment
    intent: Delete a contact segment
    question: How do I delete a segment I no longer need?
  - id: countContactsInSegment
    intent: Count contacts in a segment
    question: How many contacts are in a segment?
  - id: lookUpContactInSegment
    intent: Check if a contact is in a segment
    question: Is a particular contact included in a segment?
  - id: runContactSegmentSingle
    intent: Run a segment on one contact
    question: How do I check a single contact against a segment's rules?
  phrasing_ops: 11
  slug: emarsys-filter-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Folder API from SAP Emarsys — 1 operation(s) for folder.
  name: SAP Emarsys Folder API
  phrasing_intents:
  - id: createMediaDatabaseFolder
    intent: Create a folder in the media database
    question: How do I create a folder inside an existing media folder?
  - id: listMediaDatabaseFolders
    intent: List folders in the media database
    question: Which folders exist in my media database?
  phrasing_ops: 2
  slug: emarsys-folder-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Form API from SAP Emarsys — 2 operation(s) for form.
  name: SAP Emarsys Form API
  phrasing_intents:
  - id: listCustomerForms
    intent: List forms for collecting contact data
    question: What forms are set up to collect data from contacts?
  - id: triggerContactRegistration
    intent: Register a contact in a form
    question: How do I register a new contact in a form and trigger its campaigns?
  phrasing_ops: 2
  slug: emarsys-form-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: 'The Https: API from SAP Emarsys — 1 operation(s) for https:.'
  name: 'SAP Emarsys Https: API'
  phrasing_intents:
  - id: requestExternalContent
    intent: Request external content for personalization
    question: How do I get my own API's data to personalize messages?
  phrasing_ops: 1
  slug: emarsys-https-api
- baseURL: https://api.emarsys.net/sms/partner/v1
  baseurl_source: contract
  description: The inbound-messages API from SAP Emarsys — 1 operation(s) for inbound-messages.
  name: SAP Emarsys Inbound Messages API
  phrasing_intents:
  - id: sendInboundMessages
    intent: Send inbound SMS messages to Emarsys
    question: How does a partner send inbound SMS messages back to Emarsys?
  phrasing_ops: 1
  slug: emarsys-inbound-messages-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Keyring API from SAP Emarsys — 2 operation(s) for keyring.
  name: SAP Emarsys Keyring API
  phrasing_intents:
  - id: listKeysInKeyring
    intent: List keys in the keyring
    question: Which SFTP keys are stored in my keyring?
  - id: deleteKeyFromKeyring
    intent: Delete a key from the keyring
    question: How do I remove an old SFTP key from the keyring?
  phrasing_ops: 2
  slug: emarsys-keyring-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Language API from SAP Emarsys — 1 operation(s) for language.
  name: SAP Emarsys Language API
  phrasing_intents:
  - id: getEmailCampaignLanguages
    intent: List languages available for emails
    question: Which languages can I use when creating an email?
  phrasing_ops: 1
  slug: emarsys-language-api
- baseURL: https://api.sms-partner.io/sms/partner/v1
  baseurl_source: contract
  description: The Outbound Message Sending API from SAP Emarsys — 1 operation(s) for outbound message sending.
  name: SAP Emarsys Outbound Message Sending API
  phrasing_intents:
  - id: sendMessages
    intent: Send SMS messages to the partner API
    question: How does a partner send SMS messages triggered by an Emarsys campaign?
  phrasing_ops: 1
  slug: emarsys-outbound-message-sending-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Programresource API from SAP Emarsys — 1 operation(s) for programresource.
  name: SAP Emarsys Programresource API
  phrasing_intents:
  - id: listProgramResourcesInUse
    intent: List resources used by program resources
    question: Which external services and resources are in use in the Automation Center?
  phrasing_ops: 1
  slug: emarsys-programresource-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Rds API from SAP Emarsys — 3 operation(s) for rds.
  name: SAP Emarsys Rds API
  phrasing_intents:
  - id: queryRecordsInRdsTable
    intent: Query records in an RDS table
    question: How do I read rows from a custom table in the Relational Data Service?
  - id: insertRecordsIntoRdsTable
    intent: Insert records into an RDS table
    question: How do I add new rows to a custom RDS table?
  - id: updateRecordsInRdsTable
    intent: Update records in an RDS table
    question: How do I change existing rows in a custom RDS table?
  - id: replaceRdsTable
    intent: Replace all records in an RDS table
    question: How do I overwrite every row in a custom RDS table?
  - id: upsertRecordsInRdsTable
    intent: Insert or update records in an RDS table
    question: How do I insert new rows or update existing ones in an RDS table?
  - id: deleteRecordsFromRdsTable
    intent: Delete records from an RDS table
    question: How do I remove rows from a custom RDS table?
  phrasing_ops: 6
  slug: emarsys-rds-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Settings API from SAP Emarsys — 9 operation(s) for settings.
  name: SAP Emarsys Settings API
  phrasing_intents:
  - id: getCustomerSettings
    intent: Get the account's timezone and name settings
    question: What timezone and name is my account currently set to?
  - id: getAccountLanguages
    intent: List the languages available to the account
    question: Which languages can my account translate into?
  - id: POST_v2-settings-autoimports
    intent: Create an auto-import profile
    question: How do I set up an auto-import of files from a folder?
  - id: listAutoimportProfiles
    intent: List all auto-import profiles
    question: Which auto-import profiles are set up on my account?
  - id: getAutoimportProfile
    intent: Get one auto-import profile
    question: What are the settings of a specific auto-import profile?
  - id: deleteAutoimportProfile
    intent: Delete an auto-import profile
    question: How do I remove an auto-import profile?
  - id: createKeyInKeyring
    intent: Create an SFTP key in the keyring
    question: How do I add an SFTP key for file transfers?
  - id: retrieveKeyFromKeyring
    intent: Retrieve an SFTP key from the keyring
    question: How do I download an SFTP key from the keyring?
  phrasing_ops: 9
  slug: emarsys-settings-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Source API from SAP Emarsys — 2 operation(s) for source.
  name: SAP Emarsys Source API
  phrasing_intents:
  - id: listContactSources
    intent: List contact sources
    question: Which contact sources are defined in my account?
  - id: deleteContactSource
    intent: Delete a contact source
    question: How do I remove a contact source I no longer use?
  phrasing_ops: 2
  slug: emarsys-source-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Trendreporting API from SAP Emarsys — 1 operation(s) for trendreporting.
  name: SAP Emarsys Trendreporting API
  phrasing_intents:
  - id: trendreporting
    intent: Get email campaign behavior trends (deprecated)
    question: How did email campaigns perform over a period in Emarsys?
  phrasing_ops: 1
  slug: emarsys-trendreporting-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Wishlist API from SAP Emarsys — 1 operation(s) for wishlist.
  name: SAP Emarsys Wishlist API
  phrasing_intents:
  - id: triggerWishlistUpdate
    intent: Trigger a wishlist update for contacts
    question: How do I push a wishlist update event for a list of contacts?
  phrasing_ops: 1
  slug: emarsys-wishlist-api
- baseURL: https://api.emarsys.net/api
  baseurl_source: declared
  description: The Contact List API from SAP Emarsys — 10 operation(s) for contact list.
  name: SAP Emarsys Contact List API
  phrasing_intents:
  - id: createContactList
    intent: Create or update a contact list
    question: How do I create a new contact list from a set of email addresses?
  - id: listContactLists
    intent: List contact lists
    question: Which contact lists do I have in Emarsys?
  - id: renameContactList
    intent: Rename a contact list
    question: How do I rename an existing contact list?
  - id: replaceContactList
    intent: Replace all contacts in a list
    question: How do I overwrite a contact list with a fresh set of email addresses?
  - id: deleteContactList
    intent: Delete a contact list
    question: How do I delete a contact list I no longer use?
  - id: addContactsToContactList
    intent: Add contacts to a list
    question: How do I add new email addresses to an existing contact list?
  - id: countContactsInContactLict
    intent: Count contacts in a list
    question: How many contacts are in a given contact list?
  - id: listContactsInContactList
    intent: List contacts in a list (deprecated)
    question: How do I get the contact IDs of everyone in a list?
  phrasing_ops: 11
  slug: emarsys-contact-list-api
artifact_total: 71
asyncapis:
- description: ''
  name: Emarsys Webhooks
  slug: emarsys-webhooks
collections:
- collection_type: open
  name: Emarsys Core API - Accounts endpoint batch
  slug: open-emarsys-accounts
- collection_type: open
  name: Emarsys Core API - Auto-import profiles endpoint batch
  slug: open-emarsys-auto-import-profiles
- collection_type: open
  name: Bulk Response Summary
  slug: open-emarsys-bulk-response-summary
- collection_type: open
  name: Emarsys Core API - Conditional text rules endpoint batch
  slug: open-emarsys-conditional-text-rules
- collection_type: open
  name: Emarsys Core API - Contact and email data endpoint batch
  slug: open-emarsys-contact-and-email-data
- collection_type: open
  name: Emarsys Core API - Contact lists endpoint batch
  slug: open-emarsys-contact-lists
- collection_type: open
  name: Emarsys Core API - Contact sources endpoint batch
  slug: open-emarsys-contact-sources
- collection_type: open
  name: Emarsys Core API - Contacts endpoint batch
  slug: open-emarsys-contacts
- collection_type: open
  name: Emarsys Core API - Email campaign lifecycle endpoint batch
  slug: open-emarsys-email-campaign-lifecycle
- collection_type: open
  name: Emarsys Core API - Email campaigns endpoint batch
  slug: open-emarsys-email-campaigns
- collection_type: open
  name: Email Reporting API
  slug: open-emarsys-email-reporting-api
- collection_type: open
  name: Emarsys Core API - Email templates endpoint batch
  slug: open-emarsys-email-templates
- collection_type: open
  name: Emarsys Core API - Events endpoint batch
  slug: open-emarsys-events
- collection_type: open
  name: Emarsys Core API - External Content endpoint batch
  slug: open-emarsys-external-content
- collection_type: open
  name: Emarsys Core API - Fields endpoint batch
  slug: open-emarsys-fields
- collection_type: open
  name: Emarsys Core API - Forms endpoint batch
  slug: open-emarsys-forms
- collection_type: open
  name: Emarsys Core API - Keys endpoint batch
  slug: open-emarsys-keys
- collection_type: open
  name: Emarsys Core API - Media Database endpoint batch
  slug: open-emarsys-media-database
- collection_type: open
  name: Emarsys Core API - Programs endpoint batch
  slug: open-emarsys-programs
- collection_type: open
  name: Emarsys Core API - Relational Data endpoint batch
  slug: open-emarsys-relational-data
- collection_type: open
  name: Emarsys Core API - Sections endpoint batch
  slug: open-emarsys-sections
- collection_type: open
  name: Emarsys Core API - Segments endpoint batch
  slug: open-emarsys-segments
- collection_type: open
  name: Provider callbacks
  slug: open-emarsys-sms-partner-callbacks
- collection_type: open
  name: SAP Emarsys SMS Partner Service
  slug: open-emarsys-sms-partner-service
- collection_type: open
  name: Emarsys Core API - Tracked links endpoint batch
  slug: open-emarsys-tracked-links
common:
- group: other
  title: SAP
  type: ParentCompany
  url: https://apis.io/providers/sap/
- group: other
  href: https://artifacts.apis.io/emarsys/capabilities/emarsys-capability-edges.yml
  title: SAP Emarsys Business Capability Map
  type: CapabilityMap
  url: capabilities/emarsys-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-accounts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-auto-import-profiles-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-auto-import-profiles-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-bulk-response-summary-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-bulk-response-summary-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-conditional-text-rules-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-conditional-text-rules-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-contact-and-email-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-contact-and-email-data-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-contact-lists-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-contact-lists-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-contact-sources-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-contact-sources-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-contacts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-contacts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-email-campaign-lifecycle-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-email-campaign-lifecycle-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-email-campaigns-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-email-campaigns-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-email-reporting-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-email-reporting-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-email-templates-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-email-templates-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-events-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-events-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-external-content-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-external-content-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-fields-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-fields-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-forms-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-forms-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-keys-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-keys-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-media-database-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-media-database-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-programs-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-programs-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-relational-data-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-relational-data-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-sections-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-sections-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-segments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-segments-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-sms-partner-callbacks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-sms-partner-callbacks-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-sms-partner-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-sms-partner-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/emarsys/overlays/emarsys-tracked-links-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emarsys-tracked-links-overlay.yaml
- group: build
  href: https://artifacts.apis.io/emarsys/packages/emarsys-packages.yml
  title: ''
  type: Packages
  url: packages/emarsys-packages.yml
- group: build
  href: https://artifacts.apis.io/emarsys/packages/emarsys-packages.yml
  title: ''
  type: SDKs
  url: packages/emarsys-packages.yml
- group: agent
  href: https://artifacts.apis.io/emarsys/well-known/emarsys-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emarsys-well-known.yml
- group: auth
  href: https://artifacts.apis.io/emarsys/well-known/emarsys-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/emarsys-security.txt
- group: agent
  href: https://artifacts.apis.io/emarsys/llms/emarsys-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emarsys-llms.txt
- group: design
  href: https://artifacts.apis.io/emarsys/conformance/emarsys-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emarsys-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.sap.com/about/trust-center/certification-compliance.html
- group: auth
  href: https://artifacts.apis.io/emarsys/security/emarsys-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/emarsys-trust-center.yml
- group: design
  href: https://artifacts.apis.io/emarsys/errors/emarsys-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/emarsys-error-codes.yml
- group: design
  href: https://artifacts.apis.io/emarsys/lifecycle/emarsys-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/emarsys-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.emarsys.com
- group: operate
  title: ''
  type: Deprecation
  url: https://dev.emarsys.com/docs/changelog/z1yoegvlz20pg-changelog
- group: operate
  href: https://artifacts.apis.io/emarsys/changelog/emarsys-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/emarsys-changelog.yml
- group: design
  href: https://artifacts.apis.io/emarsys/conventions/emarsys-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emarsys-conventions.yml
- group: design
  href: https://artifacts.apis.io/emarsys/data-model/emarsys-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emarsys-data-model.yml
- group: design
  href: https://artifacts.apis.io/emarsys/asyncapi/emarsys-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/emarsys-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/emarsys/rate-limits/emarsys-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emarsys-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/emarsys/plans/emarsys-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emarsys-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/emarsys/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/emarsys/agentic-access/emarsys-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/emarsys-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/emarsys/authentication/emarsys-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emarsys-authentication.yml
- group: auth
  href: https://artifacts.apis.io/emarsys/scopes/emarsys-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/emarsys-scopes.yml
- group: auth
  href: https://artifacts.apis.io/emarsys/security/emarsys-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/emarsys-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.sap.com/report-a-vulnerability
- group: auth
  href: https://artifacts.apis.io/emarsys/security/emarsys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emarsys-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emarsys.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.emarsys.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.emarsys.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.emarsys.com/docs/core-api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.emarsys.com/docs/emarsys-core-api-guides/tv7m82af5d5hn-1-prerequisites
- group: auth
  title: ''
  type: Authentication
  url: https://dev.emarsys.com/docs/emarsys-core-api-guides/b3c3a1eba8515-authentication
- group: start
  title: ''
  type: SAP Help Portal
  url: https://help.sap.com/docs/SAP_EMARSYS
- group: other
  title: ''
  type: API Credentials
  url: https://help.sap.com/docs/SAP_EMARSYS/5d44574160f44536b0130abf58cb87cc/fdf4b58974c110149353957a3e7ef453.html
- group: build
  title: ''
  type: Postman
  url: https://github.com/emartech/SAP-Engagement-Cloud-postman-collection
- group: build
  title: ''
  type: PostmanCollection
  url: https://github.com/emartech/Emarsys-postman-collection
- group: commercial
  title: ''
  type: Pricing
  url: https://emarsys.com/request-pricing/
- group: start
  title: ''
  type: Login
  url: https://login.emarsys.net/
- group: operate
  title: ''
  type: Support
  url: https://emarsys.com/contact-us/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.emarsys.com/
- group: company
  title: ''
  type: Blog
  url: https://emarsys.com/learn/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emarsys.com/privacy-statement/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emarsys.com/legal-notice/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/emartech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/emarsys
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/emarsys
- group: other
  href: https://artifacts.apis.io/emarsys/privacy/emarsys-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/emarsys-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/emarsys/deprecation/emarsys-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/emarsys-deprecation-policy.yml
created: '2026-05-11'
description: SAP Emarsys (formerly Emarsys, acquired by SAP in 2020 and now marketed as part of SAP Engagement Cloud) is an omnichannel customer engagement and marketing automation platform used by retail and consumer brands to run personalized email, SMS, mobile, web and ads campaigns from a unified customer data layer with AI-driven segmentation. The developer surface is the Emarsys Core API — 23 published endpoint batches covering contacts and custom contact fields, static contact lists and rule-based segments, email campaign creation, preview, test-send, launch and stop, delivery status and response-metric reporting, external event triggers that start Automation Centre programs, media assets, tracked links, account and API-user administration, and the Relational Data Store (RDS) custom-object layer for purchase and product data. A separately published SMS Partner API lets SMS aggregators integrate with the Emarsys SMS channel. Authentication is the legacy X-WSSE UsernameToken header,
  which SAP Emarsys has deprecated with a final sunset at the end of 2026 in favour of OAuth 2.0 client credentials / OpenID Connect on the v3 surface. Rate limiting is 1000 requests per minute per API user with published X-RateLimit-* headers, and errors are returned as a proprietary replyCode/replyText/data envelope that can carry failures inside HTTP 200 responses.
finops:
- has_sources: true
  method: derived
  name: SAP Emarsys Finops
  primary_unit: ''
  service_category: ''
  slug: emarsys-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/emarsys.png
layout: provider
modified: '2026-08-13'
name: SAP Emarsys
nav: Providers
network: true
overview: 'SAP Emarsys publishes 25 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Ac API, Administrator API, Blocklist API, and 27 more. Tagged areas include Marketing Automation, Customer Engagement, Email Marketing, Omnichannel, and Customer Data Platform.


  The SAP Emarsys catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  SAP Emarsys'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, support, and 67 more developer resources.'
plans:
- name: SAP Emarsys Plans Pricing
  plan_count: 0
  slug: emarsys-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: SAP Emarsys Rate Limits
  slug: emarsys-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: SAP Emarsys API Rules
  rule_count: 63
  severity_counts:
    error: 32
    hint: 0
    info: 7
    warn: 24
  slug: emarsys-rules
scopes:
- name: SAP Emarsys Scopes
  scope_count: 156
  slug: emarsys-scopes
  summary_line: 156 scopes · clientCredentials
score:
  band: strong
  composite: 65.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 20.4
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 57.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.44
  coverage:
    artifact_dirs: 38
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 55.4
    developer_ergonomics: 69.2
    discoverability: 89.3
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 90.0
      derived: 0
      marker_coverage: 16.7
      total: 30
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
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/emarsys/emarsys-2026-06-20T180628.png
security:
- kind: authentication
  name: SAP Emarsys Authentication
  slug: emarsys-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: SAP Emarsys Domain Security
  slug: emarsys-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: SAP Emarsys Vulnerability Disclosure
  slug: emarsys-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SAP Emarsys Trust Center
  slug: emarsys-trust-center
  summary_line: SOC 1, SOC 2, ISO 27001, ISO 22301, PCI DSS, FedRAMP, BSI C5, TISAX, CSA STAR
skill_count: 5
skills:
- name: Build, test and launch an SAP Emarsys email campaign
  slug: emarsys-build-and-launch-email-campaign
  url: https://artifacts.apis.io/emarsys/skills/emarsys-build-and-launch-email-campaign.md
- name: Import and update SAP Emarsys contacts
  slug: emarsys-import-and-update-contacts
  url: https://artifacts.apis.io/emarsys/skills/emarsys-import-and-update-contacts.md
- name: Load custom objects into SAP Emarsys Relational Data (RDS)
  slug: emarsys-load-relational-data
  url: https://artifacts.apis.io/emarsys/skills/emarsys-load-relational-data.md
- name: Build an SAP Emarsys audience with segments and contact lists
  slug: emarsys-segment-and-target-audience
  url: https://artifacts.apis.io/emarsys/skills/emarsys-segment-and-target-audience.md
- name: Trigger SAP Emarsys external events for real-time automation
  slug: emarsys-trigger-external-events
  url: https://artifacts.apis.io/emarsys/skills/emarsys-trigger-external-events.md
slug: emarsys
tags:
- Marketing Automation
- Customer Engagement
- Email Marketing
- Omnichannel
- Customer Data Platform
- SAP
- Segmentation
- SMS
- Marketing Analytics
- Retail
- Personalization
- Campaign Management
website: https://emarsys.com
---
