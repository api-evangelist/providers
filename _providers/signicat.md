---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    cli: false
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 222
  human_in_the_loop: 3
  name: Signicat Agentic Access
  operation_count: 453
  slug: signicat-agentic-access
  summary_line: 453 operations · 222 acting · 3 human-in-the-loop
api_count: 24
apis:
- description: Legacy SOAP web services for Signicat Enterprise signing (document, archive and packaging services), listed by the CXF service list at api.signicat.com/enterprise/ws/; the archive and packaging servic
  name: Signicat Enterprise SOAP Web Services
  slug: enterprise-ws
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: Provides management endpoints for Accounts.
  name: Signicat Account API
  phrasing_intents:
  - id: list_accounts
    intent: List accounts
    question: Which Signicat accounts exist in my organization?
  - id: postAccounts
    intent: Create an account
    question: How do I create a new account under an organization?
  - id: retrieve_account
    intent: Get an account
    question: What are the details of one account?
  - id: putAccountsByAccountId
    intent: Update an account's name or status
    question: How do I rename an existing account?
  - id: deleteAccountsByAccountId
    intent: Delete an account
    question: How do I delete an account?
  - id: putAccountsByAccountIdDeleteProtection
    intent: Protect an account from deletion
    question: How do I protect an account from being deleted?
  - id: postAccountsByAccountIdUndelete
    intent: Restore a deleted account
    question: How do I bring back an account I deleted?
  phrasing_ops: 7
  slug: signicat-account-api
- baseURL: https://api.signicat.com/mobileid/core
  baseurl_source: contract
  description: 'The MobileID account recovery API provides you with operations for our MobileID account recovery feature. ----- <b>Note</b>: The request and response samples are for illustrative purposes only, and di'
  name: Signicat Account recovery API
  phrasing_intents:
  - id: getAccountRecovery
    intent: Get a device account recovery
    question: What state is a device account recovery in?
  phrasing_ops: 1
  slug: signicat-account-recovery-api
- baseURL: https://api.signicat.com/mobileid/admin
  baseurl_source: contract
  description: 'The MobileID Admin accounts API provides you with operations related to administering your MobileID account, such as adding an account, and fetching information about an account. ----- **Note**: The r'
  name: Signicat Accounts API
  phrasing_intents:
  - id: getAccount
    intent: Get a MobileID account
    question: What are the properties of my MobileID account?
  - id: addAccount
    intent: Onboard a MobileID account
    question: How do I onboard my account to MobileID?
  - id: updateAccount
    intent: Update a MobileID account
    question: Can I change the state of an existing MobileID account?
  phrasing_ops: 3
  slug: signicat-accounts-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: This API returns information about a account. Learn more about the different data sources in the [developer documentation](https://developer.signicat.com/docs/data-verification/data-sources/). Also, r
  name: Signicat Accounts And Attributes API
  phrasing_intents:
  - id: AccountsAndAttributes_GetFraudRisk_GET
    intent: Check fraud risk for an email or phone
    question: Is this email address a fraud risk?
  phrasing_ops: 1
  slug: signicat-accountsandattributes-api
- baseURL: https://api.signicat.com/mobileid/admin
  baseurl_source: contract
  description: 'The MobileID Admin **APNs tokens** API provides you with operations related to creating and managing Apple Push Notifications service (APNs) tokens. APNs tokens can be used so that your end-users can '
  name: Signicat APNs tokens API
  phrasing_intents:
  - id: getAPNSTokens
    intent: List APNs tokens
    question: Which Apple Push Notification Service tokens are registered for my organisation?
  - id: addAPNSToken
    intent: Add an APNs token
    question: How do I register a new Apple Push Notification Service token for MobileID?
  - id: getAPNSToken
    intent: Get an APNs token
    question: What key details are stored on one APNs token?
  - id: deleteAPNSToken
    intent: Delete an APNs token
    question: How do I remove an Apple Push Notification Service token from MobileID?
  phrasing_ops: 4
  slug: signicat-apns-tokens-api
- baseURL: https://api.signicat.com/mobileid/admin
  baseurl_source: contract
  description: The MobileID Admin **Application configuration** API provides you with operations related to administering your <a href="https://developer.signicat.com/docs/mobile-identity/mobileid/features/applicati
  name: Signicat Application configuration API
  phrasing_intents:
  - id: getAppConfigurationState
    intent: Get the state of the application configuration
    question: Is the application configuration currently enabled or disabled?
  - id: updateAppConfigurationState
    intent: Enable or disable the application configuration
    question: How do I disable the application configuration for a while?
  - id: getAppConfigurationApnsUuid
    intent: Get the APNs UUID of the application configuration
    question: Which Apple Push Notification Service UUID is set on my application configuration?
  - id: updateAppConfigurationApnsUuid
    intent: Update the APNs UUID of the application configuration
    question: How do I change the Apple Push Notification Service UUID on my application configuration?
  - id: getAppConfigurationProperties
    intent: Get the properties of the application configuration
    question: What properties are configured on my application configuration?
  - id: updateAppConfigurationProperties
    intent: Update properties of the application configuration
    question: How do I change the maximum PIN length on my application configuration?
  - id: getAppConfiguration
    intent: Get the full application configuration
    question: What does the complete application configuration look like?
  phrasing_ops: 7
  slug: signicat-application-configuration-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: The Archive API from Signicat — 2 operation(s) for archive.
  name: Signicat Archive API
  phrasing_intents:
  - id: api_archive_get
    intent: List archived files
    question: Which archived files match a keyword?
  - id: api_archive_post
    intent: Archive a file
    question: How do I archive a document for a set retention period?
  - id: api_archive_objectId_get
    intent: Get an archived file
    question: What are the details of one archived file?
  - id: api_archive_objectId_delete
    intent: Remove an archived file
    question: How do I delete an archived file?
  - id: api_archive_objectId_patch
    intent: Extend an archive's retention
    question: Can I extend the retention period of an existing archive?
  phrasing_ops: 5
  slug: signicat-archive-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: The Archive Direct API from Signicat — 1 operation(s) for archive direct.
  name: Signicat Archive Direct API
  phrasing_intents:
  - id: api_archivedirect_post
    intent: Archive a file with a direct upload
    question: How do I archive a document so it can be retrieved later?
  phrasing_ops: 1
  slug: signicat-archive-direct-api
- baseURL: https://api.signicat.com/enterprise/sign
  baseurl_source: contract
  description: Archived documents are stored long-term in Signicat's document archive. Archived documents are referenced by an *archiveID*.
  name: Signicat Archive Document API
  phrasing_intents:
  - id: getArchiveDocument
    intent: Get a document from the archive
    question: How do I retrieve a document I archived with Signicat?
  - id: deleteArchivedDocument
    intent: Delete an archived document
    question: How do I remove a document from the document archive?
  phrasing_ops: 2
  slug: signicat-archive-document-api
- baseURL: https://api.signicat.com/assure
  baseurl_source: contract
  description: The Assure API from Signicat — 3 operation(s) for assure.
  name: Signicat Assure API
  phrasing_intents:
  - id: watermark
    intent: Apply a watermark on an image
    question: How do I add a watermark with a title and date to a document image?
  - id: redact
    intent: Redact fields in a document image
    question: How do I redact sensitive fields from a driver's license image?
  - id: getDocumentTypes
    intent: List document types a provider supports
    question: Which document types does a given ID document provider support?
  phrasing_ops: 3
  slug: signicat-assure-api
- baseURL: https://api.signicat.com/express/sign
  baseurl_source: contract
  description: The Attachments API from Signicat — 2 operation(s) for attachments.
  name: Signicat Attachments API
  phrasing_intents:
  - id: postDocumentsByDocumentIdAttachments
    intent: Add an attachment to a document
    question: How do I attach a PDF to a signing document?
  - id: getDocumentsByDocumentIdAttachments
    intent: List attachments on a document
    question: Which attachments have been added to a signing document?
  - id: getDocumentsByDocumentIdAttachmentsByAttachmentId
    intent: Get one attachment on a document
    question: What title and type does a specific attachment on a document have?
  - id: patchDocumentsByDocumentIdAttachmentsByAttachmentId
    intent: Update an attachment on a document
    question: Can I change the title or signers of an attachment on a document?
  - id: deleteDocumentsByDocumentIdAttachmentsByAttachmentId
    intent: Delete an attachment from a document
    question: Can I remove an attachment from a document before anyone signs it?
  phrasing_ops: 5
  slug: signicat-attachments-api
- baseURL: https://api.signicat.com/mobileid/core
  baseurl_source: contract
  description: 'The MobileID authentication API provides you with operations related to authentication and authorisation for MobileID. ----- <b>Note</b>: The request and response samples are for illustrative purposes'
  name: Signicat Authentication API
  phrasing_intents:
  - id: addAuthentication
    intent: Start an authentication on the user's device
    question: How do I start an authentication on the user's phone?
  - id: getAuthentication
    intent: Check the state of an authentication
    question: Has the user completed the authentication yet?
  - id: cancelAuthentication
    intent: Cancel an ongoing authentication
    question: Can I cancel an authentication the user hasn't finished?
  phrasing_ops: 3
  slug: signicat-authentication-api
- baseURL: https://api.signicat.com/auth/rest
  baseurl_source: contract
  description: The Authentication Session API from Signicat — 3 operation(s) for authentication session.
  name: Signicat Authentication Session API
  phrasing_intents:
  - id: CreateSession
    intent: Start an authentication session
    question: How do I start a Signicat authentication session for a user?
  - id: GetSession
    intent: Check an authentication session's status
    question: Has the user finished the authentication session I started?
  - id: CancelSession
    intent: Cancel an authentication session
    question: How do I cancel an authentication session before the user finishes?
  phrasing_ops: 3
  slug: signicat-authentication-session-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  conformant_ops: 1
  description: This API returns information about a business registry.
  name: Signicat Business Registry API
  phrasing_intents:
  - id: BusinessRegistry_ListRegistrationAuthorities_GET
    intent: List business registration authorities
    question: Which business registration authorities exist globally?
  - id: BusinessRegistry_GetRegistrationAuthorityByAuthorityCode_GET
    intent: Get a business registration authority
    question: What details are held for a specific registration authority?
  phrasing_ops: 2
  slug: signicat-businessregistry-api
- baseURL: https://api.signicat.com/assure
  baseurl_source: contract
  description: The Capture API from Signicat — 3 operation(s) for capture.
  name: Signicat Capture API
  phrasing_intents:
  - id: getCaptureConfiguration
    intent: Get a capture configuration
    question: What does a capture configuration control, like colors and document types?
  - id: updateCaptureConfiguration
    intent: Update a capture configuration
    question: How do I change the colors or document types in a capture configuration?
  - id: createCaptureConfiguration
    intent: Create a capture configuration
    question: How do I set up the ID document capture flow for my users?
  - id: deleteCaptureConfiguration
    intent: Delete a capture configuration
    question: How do I delete a capture configuration I no longer use?
  - id: createArtifact
    intent: Start a document capture flow
    question: How do I start a web-based identity document capture for a dossier?
  - id: getCaptureConfigurations
    intent: List capture configuration IDs
    question: Which capture configuration IDs exist?
  phrasing_ops: 6
  slug: signicat-capture-api
- baseURL: https://api.signicat.com/info/monitor/person
  baseurl_source: contract
  description: Endpoint for retrieving person changes for a specific monitor.
  name: Signicat Changes API
  phrasing_intents:
  - id: getMonitorsByMonitorIdChanges
    intent: List changes since the last read
    question: What changes have happened since my last read of a monitor?
  - id: postMonitorsByMonitorIdChangesMark
    intent: Mark changes as read up to a change
    question: How do I mark changes on a monitor as read?
  - id: postMonitorsByMonitorIdChangesMock
    intent: Mock changes on a mock monitor
    question: How do I manually add registry changes to a mock monitor?
  - id: getMonitorsByMonitorIdChangesPersonsByReferenceKey
    intent: List changes for one person
    question: What changes happened to a single person on a monitor?
  phrasing_ops: 4
  slug: signicat-changes-api
- baseURL: https://api.signicat.com
  baseurl_source: contract
  description: The Changes Endpoints API from Signicat — 2 operation(s) for changes endpoints.
  name: Signicat Changes Endpoints API
  phrasing_intents:
  - id: GetChangesByMonitorId
    intent: List changes for a monitor
    question: What changes have been detected by a monitor?
  - id: GetChangesByMonitorIdAndChangeId
    intent: Get one change from a monitor
    question: How do I read a single change detected by a monitor?
  phrasing_ops: 2
  slug: signicat-changes-endpoints-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: The Clients API from Signicat — 7 operation(s) for clients.
  name: Signicat Clients API
  phrasing_intents:
  - id: getClients
    intent: List OIDC clients
    question: Which OIDC clients have I configured?
  - id: postClients
    intent: Create an OIDC client
    question: How do I register a new OIDC client?
  - id: getClientsByClientId
    intent: Get an OIDC client's configuration
    question: What grant type and redirect URIs does a client use?
  - id: putClientsByClientId
    intent: Replace an OIDC client's configuration
    question: How do I overwrite a client's configuration entirely?
  - id: patchClientsByClientId
    intent: Patch an OIDC client's configuration
    question: Can I change just a client's redirect URIs without resending everything?
  - id: deleteClientsByClientId
    intent: Delete an OIDC client
    question: How do I remove an OIDC client I no longer use?
  - id: getClientsByClientIdLookup
    intent: Look up a client's org or account ID
    question: Which organization or account owns a given OIDC client?
  - id: postClientsByClientIdClone
    intent: Clone an OIDC client
    question: How do I duplicate an existing client's configuration?
  phrasing_ops: 11
  slug: signicat-clients-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: Provides management endpoints for contact persons.
  name: Signicat Contact API
  phrasing_intents:
  - id: list_contacts
    intent: List contacts
    question: Who are the contacts in my organization?
  - id: postContacts
    intent: Create a contact
    question: How do I add a new contact to my organization?
  - id: retrieve_contact
    intent: Get a contact
    question: What are the details of one contact?
  - id: putContactsByContactId
    intent: Replace a contact
    question: How do I overwrite a contact's details completely?
  - id: patchContactsByContactId
    intent: Update a contact
    question: How do I change just a contact's email address?
  - id: deleteContactsByContactId
    intent: Delete a contact
    question: How do I remove a contact from my organization?
  phrasing_ops: 6
  slug: signicat-contact-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: The Custom claims API from Signicat — 2 operation(s) for custom claims.
  name: Signicat Custom claims API
  phrasing_intents:
  - id: getClientsByClientIdCustomClaims
    intent: List a client's custom claims
    question: Which custom claims are configured on my OIDC client?
  - id: postClientsByClientIdCustomClaims
    intent: Add a custom claim alias to a client
    question: How do I map a custom claim to an alias for my OIDC client?
  - id: getClientsByClientIdCustomClaimsByCustomClaimId
    intent: Get one custom claim on a client
    question: What alias is a particular custom claim mapped to on my client?
  - id: putClientsByClientIdCustomClaimsByCustomClaimId
    intent: Update a custom claim alias
    question: How do I change the alias of an existing custom claim on a client?
  - id: deleteClientsByClientIdCustomClaimsByCustomClaimId
    intent: Remove a custom claim alias
    question: How do I stop a custom claim from being sent to a client?
  phrasing_ops: 5
  slug: signicat-custom-claims-api
- baseURL: https://api.signicat.com/events-management
  baseurl_source: contract
  description: The DeliveryLogs API from Signicat — 3 operation(s) for deliverylogs.
  name: Signicat Delivery Logs API
  phrasing_intents:
  - id: query_delivery_logs
    intent: List delivery log entries
    question: Which events failed to deliver to my webhook subscription?
  - id: getSubscriptionsBySubscriptionIdDeliveryLogsById
    intent: Get one delivery log entry
    question: What happened when a specific event delivery failed?
  - id: postSubscriptionsBySubscriptionIdDeliveryLogsByIdReplay
    intent: Replay a failed event delivery
    question: How do I resend a webhook event that failed to deliver?
  phrasing_ops: 3
  slug: signicat-deliverylogs-api
- baseURL: https://api.signicat.com/mobileid/core
  baseurl_source: contract
  description: 'The MobileID device management API provides you with operations related to device management for MobileID. ----- <b>Note</b>: The request and response samples are for illustrative purposes only, and d'
  name: Signicat Device management API
  phrasing_intents:
  - id: getRecoveryLockStatus
    intent: Check whether account recovery is locked on a device
    question: Is the account recovery feature locked on a user's device?
  - id: putRecoveryLockStatus
    intent: Lock or unlock account recovery on a device
    question: How do I disable account recovery for a device?
  - id: getGeofencingSettings
    intent: Get a device's geofencing settings
    question: What geofencing settings are configured for a device?
  - id: putGeofencingSettings
    intent: Set a device's geofencing settings
    question: How do I restrict a device to certain countries?
  - id: deleteGeofencingSettings
    intent: Remove a device's geofencing settings
    question: How do I clear the geofencing settings on a device?
  - id: getDevice
    intent: Get a device's details
    question: What details are stored for a user's device?
  - id: deleteDevice
    intent: Delete a user's device
    question: How do I remove a device from a user's account?
  - id: updateDevice
    intent: Rename or lock a device
    question: How do I rename a user's device?
  phrasing_ops: 10
  slug: signicat-device-management-api
- baseURL: https://api.signicat.com/enterprise/sign
  baseurl_source: contract
  description: Documents are stored short-term in Signicat's Session Data Storage. Documents are referenced by a *documentID*.
  name: Signicat Document API
  phrasing_intents:
  - id: getSdsDocument
    intent: Get a stored document
    question: How do I fetch a document from Signicat's document storage?
  - id: deleteFileOnSds
    intent: Delete a stored document
    question: How do I delete a document from Signicat's document storage?
  - id: uploadFileToSds
    intent: Upload a document to session storage
    question: How do I upload a document to Signicat's session data storage?
  phrasing_ops: 3
  slug: signicat-document-api
- baseURL: https://api.signicat.com/sign
  baseurl_source: contract
  description: The Document collections API from Signicat — 2 operation(s) for document collections.
  name: Signicat Document collections API
  phrasing_intents:
  - id: createDocumentCollection
    intent: Create a collection of documents to sign together
    question: How do I group several documents so they are all signed in one session?
  - id: getDocumentCollection
    intent: Get a document collection
    question: What documents are in a collection I created?
  - id: deleteDocumentCollection
    intent: Delete a document collection
    question: How do I remove a document collection I no longer need?
  phrasing_ops: 3
  slug: signicat-document-collections-api
- baseURL: https://api.signicat.com/sign
  baseurl_source: contract
  description: The Documents API from Signicat — 7 operation(s) for documents.
  name: Signicat Documents API
  phrasing_intents:
  - id: uploadDocument
    intent: Upload a document to Signicat
    question: How do I upload a signed document so it can be sent out for signing?
  - id: getDocument
    intent: Download a stored document
    question: Can I download the actual signed document back after it's been stored?
  - id: deleteDocument
    intent: Permanently delete a stored document
    question: How do I permanently remove a document and its metadata from Signicat?
  - id: patchDocumentsByDocumentId
    intent: Update a document's settings
    question: Can I change the title or description of a document after it's uploaded?
  - id: updateDocumentMetadata
    intent: Set a document's filename, title and description
    question: How do I give a stored document a filename and description?
  - id: getDocumentInfo
    intent: Get all stored information about a document
    question: What metadata is stored about a document besides the document itself?
  - id: postDocumentsByDocumentIdCancel
    intent: Cancel a document so it can't be signed
    question: How do I cancel a document so no one can sign it?
  - id: getDocumentsByDocumentIdStatus
    intent: Check a document's signing status
    question: Is a particular document still awaiting signatures?
  phrasing_ops: 10
  slug: signicat-documents-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: 'Endpoints for managing your domains. See [our documentation](https://developer.signicat.com/docs/dashboard/organisation-management/domains/) in order to become familiar with what domains are used for '
  name: Signicat Domains API
  phrasing_intents:
  - id: list_domains
    intent: List domains on my account
    question: Which domains are associated with my account?
  - id: postDomains
    intent: Add a domain to my account
    question: How do I add a new domain to my account?
  - id: getDomainsByDomainId
    intent: Get a domain's configuration
    question: What are the settings of a particular domain?
  - id: patchDomainsByDomainId
    intent: Update a domain's configuration
    question: Can I change the default domain setting for an existing domain?
  - id: deleteDomainsByDomainId
    intent: Remove a domain from my account
    question: How do I remove a domain from my account?
  - id: getDomainsByDomainIdCheckDnsSetup
    intent: Check DNS records for a domain
    question: Are the DNS records for my customer-managed domain valid?
  - id: putDomainsByDomainIdCertificate
    intent: Replace a customer-managed domain's certificate
    question: How do I upload a new TLS certificate to a customer-managed domain?
  - id: postDomainsByDomainIdSetDefaultDomain
    intent: Make a domain the account's default
    question: How do I make a specific domain the default for my account?
  phrasing_ops: 8
  slug: signicat-domains-api
- baseURL: https://api.signicat.com/assure
  baseurl_source: contract
  description: The Dossiers API from Signicat — 5 operation(s) for dossiers.
  name: Signicat Dossiers API
  phrasing_intents:
  - id: getUserData
    intent: Get a user's data in a dossier
    question: What data is stored about the end-user in a dossier?
  - id: updateUserData
    intent: Update a user's data in a dossier
    question: How do I change existing user data in a dossier?
  - id: setUserData
    intent: Add user data to a dossier
    question: How do I store form data entered by the end-user in a dossier?
  - id: deleteUserData
    intent: Delete a user's data from a dossier
    question: How do I clear all user data from a dossier?
  - id: getDossiers
    intent: List my dossiers
    question: Which dossiers have I created recently?
  - id: createDossier
    intent: Create a dossier for identity verification
    question: How do I start identity verification for a new end-user?
  - id: getFile
    intent: Get an ID document or selfie file from a dossier
    question: How do I download the front or back of an ID document stored in a dossier?
  - id: setFiles
    intent: Upload ID document and selfie files to a dossier
    question: How do I upload the front and back of an ID document into a dossier?
  phrasing_ops: 12
  slug: signicat-dossiers-api
- baseURL: https://api.signicat.com/mobileid/admin
  baseurl_source: contract
  description: The MobileID Admin end-to-end (E2E) keys API provides you with operations related to creating and managing your E2E keys. We use E2E keys to create an extra encryption layer in addition to the TLS bet
  name: Signicat End-to-end (E2E) keys API
  phrasing_intents:
  - id: updateE2EKeyStatus
    intent: Change an end-to-end key's state
    question: How do I disable an end-to-end key so it stops being usable?
  - id: getE2EKeys
    intent: List end-to-end keys
    question: What end-to-end keys does my organisation have?
  - id: addE2EKey
    intent: Create an end-to-end key
    question: How do I generate a new end-to-end key for my app?
  - id: getE2EKey
    intent: Get an end-to-end key
    question: What algorithm and state does a specific end-to-end key have?
  - id: deleteE2EKey
    intent: Delete an end-to-end key
    question: How do I permanently remove an end-to-end key?
  phrasing_ops: 5
  slug: signicat-end-to-end-e2e-keys-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: The Errors API from Signicat — 2 operation(s) for errors.
  name: Signicat Errors API
  phrasing_intents:
  - id: getErrors
    intent: List error codes
    question: What error codes does Signicat return?
  - id: getErrorsByErrorCode
    intent: Look up an error code
    question: What does a particular error code mean?
  phrasing_ops: 2
  slug: signicat-errors-api
- baseURL: https://api.signicat.com/events-management
  baseurl_source: contract
  description: The Events API from Signicat — 2 operation(s) for events.
  name: Signicat Events API
  phrasing_intents:
  - id: list_events
    intent: List events
    question: What events have been logged in Signicat recently?
  - id: get_event
    intent: Retrieve an event
    question: How do I look up one event by its ID?
  phrasing_ops: 2
  slug: signicat-events-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: The File API from Signicat — 1 operation(s) for file.
  name: Signicat File API
  phrasing_intents:
  - id: api_archive_objectIdfile_get
    intent: Download a file from the archive
    question: How do I download a file that was archived?
  - id: api_archive_objectIdfile_post
    intent: Upload a file to the archive
    question: How do I archive a file so it can be retrieved later?
  phrasing_ops: 2
  slug: signicat-file-api
- baseURL: https://api.signicat.com/secure-share
  baseurl_source: contract
  description: Contains requests related to files
  name: Signicat Files API
  phrasing_intents:
  - id: DeleteFileEndpoint
    intent: Remove a file from a share
    question: How do I delete a file from a share?
  - id: UploadFileEndpoint
    intent: Upload a file to a share
    question: How do I upload a file to a share?
  - id: getDocumentsByDocumentIdFiles
    intent: Download a signed document
    question: How do I download the signed version of a document?
  - id: getDocumentsByDocumentIdFilesSignersBySignerId
    intent: Download a signed document for one signer
    question: How do I download the signed document for a specific signer?
  - id: getDocumentsByDocumentIdFilesAttachmentsByAttachmentId
    intent: Download an attachment
    question: How do I download an attachment from a document?
  - id: getDocumentsByDocumentIdFilesAttachmentsByAttachmentIdSignersBySignerId
    intent: Download an attachment for one signer
    question: How do I download an attachment for a specific signer?
  phrasing_ops: 6
  slug: signicat-files-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  conformant_ops: 1
  description: This API returns information about geo data.
  name: Signicat Geodata API
  phrasing_intents:
  - id: Geodata_ListCountries_GET
    intent: List countries with codes
    question: Which countries exist with their ISO 3166-1 alpha-2 codes?
  - id: Geodata_GetCountryInfo_GET
    intent: Get geographical info for a country
    question: What geographical information is available for a country?
  - id: Geodata_ListCountrySubdivisions_GET
    intent: List a country's administrative subdivisions
    question: What top-level administrative subdivisions does a country have?
  phrasing_ops: 3
  slug: signicat-geodata-api
- baseURL: https://api.signicat.com/mobileid/core
  baseurl_source: contract
  description: The MobileID identity verification API provides you with operations related to managing the results of identity verification processes, and allows you to link them to the MobileID users that perform t
  name: Signicat Identity verification API
  phrasing_intents:
  - id: addIDVerification
    intent: Add an identity verification to a dossier
    question: How do I add an identity verification to a user's dossier?
  - id: getIDVerification
    intent: Get an identity verification
    question: How do I check the status of an identity verification?
  - id: deleteIDVerification
    intent: Delete an identity verification
    question: How do I remove an identity verification from a dossier?
  phrasing_ops: 3
  slug: signicat-identity-verification-api
- baseURL: https://api.signicat.com/dem
  baseurl_source: contract
  description: The info API from Signicat — 3 operation(s) for info.
  name: Signicat Info API
  phrasing_intents:
  - id: getCollectionStats
    intent: Get record statistics from DEM
    question: How many records are stored in my digital evidence management collection?
  - id: getCustomMetaFields
    intent: List unique customer meta fields
    question: Which custom meta fields exist across all my records?
  - id: getCustomMetaFields_1
    intent: List all customer meta fields
    question: What are all the customer meta fields across every record type?
  phrasing_ops: 3
  slug: signicat-info-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: The Invoice API from Signicat — 3 operation(s) for invoice.
  name: Signicat Invoice API
  phrasing_intents:
  - id: getInvoices
    intent: List invoices
    question: Which invoices have I issued?
  - id: getInvoicesByInvoiceNumber
    intent: Get an invoice
    question: What are the details of one invoice?
  - id: getInvoicesByInvoiceNumberPdf
    intent: Download an invoice as PDF
    question: Can I download an invoice as a PDF?
  phrasing_ops: 3
  slug: signicat-invoice-api
- baseURL: https://api.signicat.com/mint
  baseurl_source: contract
  description: The Journey notes API from Signicat — 2 operation(s) for journey notes.
  name: Signicat Journey notes API
  phrasing_intents:
  - id: CreateJourneyNote
    intent: Add a note to a journey
    question: How do I add a note to a customer journey?
  - id: ListJourneyNotes
    intent: List notes on a journey
    question: What notes have been added to a customer journey?
  - id: UpdateJourneyNote
    intent: Edit a journey note
    question: How do I edit a note already on a journey?
  - id: DeleteJourneyNote
    intent: Delete a journey note
    question: Can I remove a note from a journey?
  phrasing_ops: 4
  slug: signicat-journey-notes-api
- baseURL: https://api.signicat.com/mint
  baseurl_source: contract
  description: The Journeys API from Signicat — 10 operation(s) for journeys.
  name: Signicat Journeys API
  phrasing_intents:
  - id: ListJourneys
    intent: List journeys
    question: Which journeys are currently running or finished?
  - id: GetJourney
    intent: Get a journey
    question: What is the status of a specific journey?
  - id: DeleteJourney
    intent: Delete a journey
    question: How do I permanently delete a journey?
  - id: CancelJourney
    intent: Cancel a journey
    question: Can I stop a journey that is still running?
  - id: ResumeJourney
    intent: Resume a journey from a step
    question: How do I continue a journey stuck on a step?
  - id: ApproveJourney
    intent: Approve or reject a pending journey
    question: How do I approve a journey waiting for approval?
  - id: CreateJourneyUrl
    intent: Create a time-limited journey link
    question: Can I generate a short-lived link to a journey?
  - id: GetJourneyExecutionLog
    intent: Get a journey's execution log
    question: What happened during the execution of a journey?
  phrasing_ops: 12
  slug: signicat-journeys-api
- baseURL: https://api.signicat.com/express/sign
  baseurl_source: contract
  description: The Jwt API from Signicat — 1 operation(s) for jwt.
  name: Signicat JWT API
  phrasing_intents:
  - id: postJwtValidate
    intent: Validate a redirect JWT
    question: How do I check that a JWT from a redirect contains a valid signature?
  phrasing_ops: 1
  slug: signicat-jwt-api
- baseURL: https://api.signicat.com/mint
  baseurl_source: contract
  description: The Liquid API from Signicat — 1 operation(s) for liquid.
  name: Signicat Liquid API
  phrasing_intents:
  - id: ValidateLiquid
    intent: Validate a Liquid template
    question: Is my Liquid template valid before I use it?
  phrasing_ops: 1
  slug: signicat-liquid-api
- baseURL: https://api.signicat.com/assure
  baseurl_source: contract
  description: The Matching API from Signicat — 3 operation(s) for matching.
  name: Signicat Matching API
  phrasing_intents:
  - id: getMatchingConfiguration
    intent: Get one matching configuration
    question: What settings does a specific matching configuration use?
  - id: updateMatchingConfiguration
    intent: Update a matching configuration
    question: How do I change the settings of an existing matching configuration?
  - id: createMatchingConfiguration
    intent: Create a matching configuration
    question: How do I define a new matching configuration?
  - id: deleteMatchingConfiguration
    intent: Delete a matching configuration
    question: How do I remove a matching configuration I no longer use?
  - id: match
    intent: Corroborate an identity across sources
    question: How do I corroborate a user's identity against different data sources?
  - id: getMatchingConfigurations
    intent: List matching configuration IDs
    question: Which matching configurations exist in my account?
  phrasing_ops: 6
  slug: signicat-matching-api
- baseURL: https://api.signicat.com/sign
  baseurl_source: contract
  description: The Merchant signing API from Signicat — 1 operation(s) for merchant signing.
  name: Signicat Merchant signing API
  phrasing_intents:
  - id: merchantSign
    intent: Sign documents with a merchant certificate
    question: How do I sign a B2B document with my merchant certificate?
  phrasing_ops: 1
  slug: signicat-merchant-signing-api
- baseURL: https://api.signicat.com/express/sign
  baseurl_source: contract
  description: The MerchantSign API from Signicat — 1 operation(s) for merchantsign.
  name: Signicat Merchant Sign API
  phrasing_intents:
  - id: postMerchantSignature
    intent: Sign data for a merchant
    question: How do I sign a document for a merchant?
  phrasing_ops: 1
  slug: signicat-merchantsign-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: The Metadata API from Signicat — 3 operation(s) for metadata.
  name: Signicat Metadata API
  phrasing_intents:
  - id: getMetadataCountries
    intent: List countries supported by the API
    question: Which countries can I use for an account?
  - id: getMetadataCheckNameValidity
    intent: Check if an account or organization name is valid
    question: Is a company name valid for creating an account?
  - id: list_event_definitions
    intent: List events I can subscribe to
    question: Which events can I subscribe to?
  phrasing_ops: 3
  slug: signicat-metadata-api
- baseURL: https://api.signicat.com/reuseid/core
  baseurl_source: contract
  description: 'You can use the **MobileID account recovery** resource for operations related to MobileID account recovery for your ReuseID users. ## Useful information - A MobileID account recovery operation is iden'
  name: Signicat MobileID account recovery API
  phrasing_intents:
  - id: getAccountRecovery
    intent: Get a device account recovery
    question: Did a user recover their account on a specific device?
  phrasing_ops: 1
  slug: signicat-mobileid-account-recovery-api
- baseURL: https://api.signicat.com/reuseid/core
  baseurl_source: contract
  description: 'You can use the **MobileID device authentication** resource for operations related to authenticating and authorising with MobileID devices for your ReuseID users. ## Useful information - A MobileID de'
  name: Signicat MobileID device authentication API
  phrasing_intents:
  - id: addAuthentication
    intent: Start a MobileID device authentication
    question: How do I start a MobileID authentication on a user's phone?
  - id: getAuthentication
    intent: Check a MobileID authentication
    question: Has the user approved the MobileID authentication yet?
  - id: cancelAuthentication
    intent: Cancel a MobileID authentication
    question: Can I cancel a MobileID authentication that's still pending?
  phrasing_ops: 3
  slug: signicat-mobileid-device-authentication-api
- baseURL: https://api.signicat.com/reuseid/core
  baseurl_source: contract
  description: 'You can use the device hashes resource for operations related to: - Reviewing or locking flagged device hashes. - Blocking and unblocking device hashes. --- **Note**: The request and response samples '
  name: Signicat MobileID device hash management API
  phrasing_intents:
  - id: lockDevicesWithDeviceHash
    intent: Lock all devices with a given hash
    question: How do I lock every device that shares a particular device hash?
  - id: getDeviceHashFromBlockList
    intent: Check whether a device hash is blocked
    question: Is a given device hash on the blocklist?
  - id: addDeviceHashToBlockList
    intent: Add a device hash to the blocklist
    question: How do I block a device hash so it can't sign in?
  - id: deleteDeviceHashFromBlockList
    intent: Remove a device hash from the blocklist
    question: How do I unblock a device hash?
  - id: getDeviceHashFromAllowlist
    intent: Check whether a device hash is allowed
    question: Is a given device hash on the allowlist?
  - id: addDeviceHashToAllowlist
    intent: Add a device hash to the allowlist
    question: How do I allow a device hash to sign in?
  - id: deleteDeviceHashFromAllowlist
    intent: Remove a device hash from the allowlist
    question: How do I remove a device hash from the allowlist?
  - id: getDevicesWithDeviceHash
    intent: List devices sharing a device hash
    question: Which devices are registered under a given device hash?
  phrasing_ops: 9
  slug: signicat-mobileid-device-hash-management-api
- baseURL: https://api.signicat.com/reuseid/core
  baseurl_source: contract
  description: 'You can use the **MobileID device management** resource for operations related to managing MobileID devices for your ReuseID users. ## Useful information All device management operations require both:'
  name: Signicat MobileID device management API
  phrasing_intents:
  - id: getRecoveryLockStatus
    intent: Check whether a device's account recovery is locked
    question: Is the account recovery feature locked on a user's device?
  - id: putRecoveryLockStatus
    intent: Lock or unlock a device's account recovery
    question: How do I lock account recovery on a user's device?
  - id: getGeofencingSettings
    intent: Get a device's geofencing settings
    question: Which countries and continents is a user's device allowed to authenticate from?
  - id: putGeofencingSettings
    intent: Set a device's geofencing settings
    question: How do I restrict a user's device to authenticate only from certain countries?
  - id: deleteGeofencingSettings
    intent: Remove a device's geofencing settings
    question: How do I clear the geofencing restrictions on a device?
  - id: getDevice
    intent: Get a user's device details
    question: What is registered about a user's device?
  - id: deleteDevice
    intent: Delete a user's device
    question: How do I remove a device from a user's account?
  - id: updateDevice
    intent: Rename or lock a user's device
    question: How do I rename a user's device?
  phrasing_ops: 9
  slug: signicat-mobileid-device-management-api
- baseURL: https://api.signicat.com/reuseid/core
  baseurl_source: contract
  description: 'You can use the **MobileID device registration** resource for operations related to registering MobileID devices for your ReuseID users. ## Useful information - A MobileID device registration operatio'
  name: Signicat MobileID device registration API
  phrasing_intents:
  - id: addRegistration
    intent: Start a MobileID device registration
    question: How do I register a user's phone for MobileID?
  - id: getRegistration
    intent: Check a MobileID registration
    question: Has the user finished registering their phone with MobileID?
  - id: cancelRegistration
    intent: Cancel a MobileID registration
    question: Can I cancel a MobileID registration before the user finishes?
  phrasing_ops: 3
  slug: signicat-mobileid-device-registration-api
- baseURL: https://api.signicat.com/reuseid/core
  baseurl_source: contract
  description: 'You can use the **MobileID device signature** resource for operations related to signing with MobileID devices for your ReuseID users. ## Useful information - A MobileID device signature operation is '
  name: Signicat MobileID device signature API
  phrasing_intents:
  - id: addSignature
    intent: Start a MobileID device signature
    question: How do I start a signature on a user's device through MobileID?
  - id: getSignature
    intent: Get a device signature transaction
    question: Has the user finished signing on their device yet?
  - id: cancelSignature
    intent: Cancel a device signature
    question: Can I cancel a MobileID device signing that hasn't finished?
  phrasing_ops: 3
  slug: signicat-mobileid-device-signature-api
- baseURL: https://api.signicat.com
  baseurl_source: contract
  description: The Monitor Endpoints API from Signicat — 3 operation(s) for monitor endpoints.
  name: Signicat Monitor Endpoints API
  phrasing_intents:
  - id: GetMonitor
    intent: Get a monitor
    question: How do I look up a monitor by its ID?
  - id: CreateMonitor
    intent: Create a monitor
    question: How do I set up a new monitor for a person or organisation?
  - id: UpdateMonitor
    intent: Activate or deactivate a monitor
    question: How do I pause a monitor without deleting it?
  phrasing_ops: 3
  slug: signicat-monitor-endpoints-api
- baseURL: https://api.signicat.com/info/monitor/person
  baseurl_source: contract
  description: Endpoints for performing CRUD operations on a monitor. A monitor is a collection of persons to monitor for changes.
  name: Signicat Monitors API
  phrasing_intents:
  - id: postMonitors
    intent: Create a person monitor
    question: How do I set up a monitor that watches a person's data for changes?
  - id: deleteMonitorsByMonitorId
    intent: Delete a person monitor
    question: How do I remove a monitor and all its stored person data?
  - id: GetPersonMonitor
    intent: Get a person monitor
    question: What sources and settings does a monitor use?
  - id: getMonitorsSummary
    intent: List person monitor summaries
    question: Which person monitors do I have set up?
  phrasing_ops: 4
  slug: signicat-monitors-api
- baseURL: https://api.signicat.com/express/sign
  baseurl_source: contract
  description: The Notifications API from Signicat — 2 operation(s) for notifications.
  name: Signicat Notifications API
  phrasing_intents:
  - id: getDocumentsByDocumentIdNotifications
    intent: List notifications sent for a document
    question: Which notifications have been sent or attempted for a document?
  - id: postDocumentsByDocumentIdNotificationsReminder
    intent: Send a reminder to signers
    question: How do I remind signers who haven't signed a document yet?
  phrasing_ops: 2
  slug: signicat-notifications-api
- baseURL: https://api.signicat.com
  baseurl_source: contract
  description: 'The ReuseID **Onboarding** API provides you with operations related to the onboarding flow, such as starting and getting information about a ReuseID session. ### About the onboarding flow 1. The onboa'
  name: Signicat Onboarding API
  phrasing_intents:
  - id: startOnboarding
    intent: Start a MobileID onboarding session
    question: How do I start a MobileID onboarding session for a new user?
  - id: getOnboarding
    intent: Get an onboarding session
    question: What is the status of a MobileID onboarding session?
  phrasing_ops: 2
  slug: signicat-onboarding-api
- baseURL: https://api.signicat.com
  baseurl_source: contract
  description: The Organisation Endpoints API from Signicat — 4 operation(s) for organisation endpoints.
  name: Signicat Organisation Endpoints API
  phrasing_intents:
  - id: GetLatestOrganizationSnapshot
    intent: Get the latest state of an organisation
    question: What is the most recent state of an organisation in a monitor?
  - id: DeleteOrganization
    intent: Delete an organisation from a monitor
    question: How do I remove an organisation from a monitor?
  - id: GetOrganizationChanges
    intent: List changes to an organisation (deprecated)
    question: Can I still see changes to an organisation by reference key?
  - id: GetOrganizationChangesByMonitorId
    intent: List organisation changes for a monitor (deprecated)
    question: Can I still get organisation changes for a whole monitor?
  - id: AddOrganization
    intent: Add an organisation to a monitor
    question: How do I start monitoring a new organisation?
  phrasing_ops: 5
  slug: signicat-organisation-endpoints-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: Provides management endpoints for Organizations.
  name: Signicat Organization API
  phrasing_intents:
  - id: list_organizations
    intent: List organizations
    question: Which organizations exist in my account management?
  - id: postOrganizations
    intent: Create an organization
    question: How do I create a new organization under my account?
  - id: retrieve_organization
    intent: Get an organization
    question: What are the details of one organization?
  - id: patchOrganizationsByOrganizationId
    intent: Update an organization
    question: How do I change an organization's website or billing contact?
  - id: deleteOrganizationsByOrganizationId
    intent: Delete an organization
    question: How do I delete an organization?
  phrasing_ops: 5
  slug: signicat-organization-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: This API returns information about an organization. Learn more about the different data sources in the [developer documentation](https://developer.signicat.com/docs/data-verification/data-sources/). A
  name: Signicat Organizations API
  phrasing_intents:
  - id: Organization_GetBasicOrganizationInfo_GET
    intent: Get basic info about an organization
    question: What basic details are available for a company in a given country?
  - id: Organization_GetAuthorization_GET
    intent: List who is allowed to sign for an organization
    question: Who is authorized to sign documents on behalf of a company?
  - id: Organization_GetOwnership_GET
    intent: Get ownership details of an organization
    question: Who owns a company and what are their shares?
  - id: Organization_GetRoles_GET
    intent: List roles in an organization
    question: What roles exist in a company and who holds them?
  - id: Organization_GetUbo_GET
    intent: Get ultimate beneficial owners of an organization
    question: Who are the ultimate beneficial owners of a company?
  - id: Organization_GetFinance_GET
    intent: Get financial info for an organization
    question: What financial data is available for a company?
  - id: Organization_VerifyAccountNumber_GET
    intent: Check a bank account against a company name
    question: Does a bank account number belong to the company I named?
  - id: OrganizationGlobal_Screening_GET
    intent: Screen an entity for PEP, sanctions, adverse media
    question: Is this company or person on a sanctions or PEP watchlist?
  phrasing_ops: 10
  slug: signicat-organizations-api
- baseURL: https://api.signicat.com/reuseid/core
  baseurl_source: contract
  description: 'You can use the **Passkey authentication** resource for operations related to authenticating and authorising with passkeys for your ReuseID users. ## Useful information - A passkey authentication oper'
  name: Signicat Passkey authentication API
  phrasing_intents:
  - id: addPasskeyAuthentication
    intent: Start a passkey authentication
    question: How do I start a passkey login for a ReuseID user?
  - id: getPasskeyAuthentication
    intent: Get a passkey authentication result
    question: Did the user finish their passkey authentication?
  - id: cancelPasskeyAuthentication
    intent: Cancel a passkey authentication
    question: Can I cancel a passkey login that is still in progress?
  phrasing_ops: 3
  slug: signicat-passkey-authentication-api
- baseURL: https://api.signicat.com/reuseid/core
  baseurl_source: contract
  description: 'You can use the **Passkey management** resource for operations related to managing passkeys for your ReuseID users. ## Useful information All passkey management operations require both: - A ReuseID us'
  name: Signicat Passkey management API
  phrasing_intents:
  - id: getPasskey
    intent: Get a user's passkey
    question: What information is stored on a ReuseID user's passkey?
  - id: deletePasskey
    intent: Delete a user's passkey
    question: How do I remove a user's passkey?
  - id: getPasskeyTransactions
    intent: List a user's passkey transactions
    question: Which transactions has a user's passkey carried out?
  phrasing_ops: 3
  slug: signicat-passkey-management-api
- baseURL: https://api.signicat.com/reuseid/core
  baseurl_source: contract
  description: 'You can use the **Passkey registration** resource for operations related to registering passkeys for your ReuseID users. ## Useful information - A passkey registration operation is identified by its `'
  name: Signicat Passkey registration API
  phrasing_intents:
  - id: addPasskeyRegistration
    intent: Start a passkey registration for a user
    question: How do I register a passkey for a ReuseID user?
  - id: getPasskeyRegistration
    intent: Get a passkey registration's response
    question: What did the browser return after a passkey registration?
  - id: cancelPasskeyRegistration
    intent: Cancel a passkey registration
    question: How do I cancel a passkey registration that's still in progress?
  phrasing_ops: 3
  slug: signicat-passkey-registration-api
- baseURL: https://api.signicat.com
  baseurl_source: contract
  description: The Person Endpoints API from Signicat — 2 operation(s) for person endpoints.
  name: Signicat Person Endpoints API
  phrasing_intents:
  - id: GetLatestPersonSnapshot
    intent: Get the latest person snapshot
    question: What is the most recent state of a person on a monitor?
  - id: DeletePerson
    intent: Delete a person from a monitor
    question: Can I remove a person from a monitor?
  - id: AddPerson
    intent: Add persons to a monitor
    question: How do I add people to be monitored on a monitor?
  phrasing_ops: 3
  slug: signicat-person-endpoints-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: This API returns information about a person. Learn more about the different data sources in the [developer documentation](https://developer.signicat.com/docs/data-verification/data-sources/). Also, re
  name: Signicat Persons API
  phrasing_intents:
  - id: Person_GetBasic_GET
    intent: Get basic person information
    question: Can I look up a person's name, birth date and gender by national ID number?
  - id: Person_GetAddress_GET
    intent: Get a person's address (deprecated)
    question: Is the old address lookup endpoint still available?
  - id: Person_GetFinance_GET
    intent: Get a person's financial information
    question: Can I pull a person's financial details by national ID?
  - id: Person_GetContacts_GET
    intent: Get a person's contact details
    question: Can I find a person's phone number and postal code?
  - id: Person_VerifyAddress_GET
    intent: Verify a person's identity
    question: Can I verify a person's identity using their national ID and birth date?
  - id: Person_VerifyAccountNumber_GET
    intent: Check an IBAN matches a name
    question: Can I confirm a bank account belongs to a person by IBAN?
  - id: PersonGlobal_Search_GET
    intent: Search persons across countries
    question: Can I search for a person by name across several countries?
  - id: PersonGlobal_Screening_GET
    intent: Screen a person against sanctions and PEP lists
    question: Is a person on a sanctions or PEP list?
  phrasing_ops: 13
  slug: signicat-persons-api
- baseURL: https://api.signicat.com/dem
  baseurl_source: contract
  conformant_ops: 0
  description: The ping-rest-controller API from Signicat — 1 operation(s) for ping-rest-controller.
  name: Signicat Ping Rest Controller API
  phrasing_intents:
  - id: signicat
    intent: Check the Signicat service status
    question: Is the Signicat service up and responding?
  phrasing_ops: 1
  slug: signicat-ping-rest-controller-api
- baseURL: https://api.signicat.com/assure
  baseurl_source: contract
  description: The Processes API from Signicat — 9 operation(s) for processes.
  name: Signicat Processes API
  phrasing_intents:
  - id: createProcess
    intent: Create an identity document verification process
    question: How do I start a document verification for a user in a dossier?
  - id: getProcess
    intent: Get a process's status and result
    question: Has a user's document verification passed or failed?
  - id: startVerification
    intent: Start the document verification
    question: How do I kick off the verification once the ID images are uploaded?
  - id: deleteProcess
    intent: Delete a verification process
    question: How do I delete a process in a dossier?
  - id: getImages
    intent: Get a process's images
    question: Where are the front, back and selfie images of a process?
  - id: setImages
    intent: Upload ID images to a process
    question: How do I upload a user's ID front and back images to a process?
  - id: setFailedProcess
    intent: Mark a process as failed
    question: How do I clear processes stuck in pending status?
  - id: getAllProcess
    intent: List my processes
    question: How many of my processes failed last month?
  phrasing_ops: 12
  slug: signicat-processes-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: The Public keys API from Signicat — 2 operation(s) for public keys.
  name: Signicat Public keys API
  phrasing_intents:
  - id: getClientsByClientIdPublicKeys
    intent: List a client's public keys
    question: Which public keys have I configured for a client?
  - id: postClientsByClientIdPublicKeys
    intent: Upload a public key for a client
    question: How do I add a public key to a client?
  - id: putClientsByClientIdPublicKeysByKeyId
    intent: Update a client public key
    question: How do I rotate or change an existing public key on a client?
  - id: getClientsByClientIdPublicKeysByKeyId
    intent: Get one client public key
    question: What are the details of a single public key on a client?
  - id: deleteClientsByClientIdPublicKeysByKeyId
    intent: Revoke a client public key
    question: How do I revoke a public key from a client?
  phrasing_ops: 5
  slug: signicat-public-keys-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: The Query API from Signicat — 4 operation(s) for query.
  name: Signicat Query API
  phrasing_intents:
  - id: getQueryCursorByCursor
    intent: Get one audit log item by cursor
    question: Can I fetch a single audit log item from a cursor?
  - id: getQueryMetadata
    intent: Get audit log query metadata
    question: What fields can I query on in the audit log?
  - id: getQueryMetadataEvent
    intent: Get audit log properties for an event
    question: What properties does a specific audit log event have?
  - id: query
    intent: Query audit logs
    question: How do I find audit log entries for a service over a date range?
  phrasing_ops: 4
  slug: signicat-query-api
- baseURL: https://api.signicat.com/secure-share
  baseurl_source: contract
  description: Contains requests related to recipients
  name: Signicat Recipients API
  phrasing_intents:
  - id: CreateRecipientEndpoint
    intent: Add a recipient to a share
    question: How do I invite a new person to a secure file share?
  - id: DeleteRecipientEndpoint
    intent: Remove a recipient from a share
    question: How do I take someone off a file share?
  - id: GetRecipientEndpoint
    intent: Get a recipient from a share
    question: What email and authentication does a recipient have?
  - id: UpdateRecipientEndpoint
    intent: Update a recipient on a share
    question: Can I change the email or authentication of an existing recipient?
  - id: ReminderNotificationEndpoint
    intent: Remind a recipient
    question: Can I send a reminder to a recipient who hasn't opened the share?
  phrasing_ops: 5
  slug: signicat-recipients-api
- baseURL: https://api.signicat.com/dem
  baseurl_source: contract
  description: The records API from Signicat — 3 operation(s) for records.
  name: Signicat Records API
  phrasing_intents:
  - id: postNewRecord
    intent: Create a new evidence record
    question: How do I store a GDPR compliance record as digital evidence in Signicat?
  - id: setExpiryDates
    intent: Set expiry dates for records matching a query
    question: Can I set a new expiry date for records that match a query?
  - id: query
    intent: Search records by conditions
    question: Can I find records that match several conditions at once?
  - id: getRecordById
    intent: Get a record by ID
    question: How do I fetch a record when I have its ID?
  - id: setExpiryDate
    intent: Change when a record is deleted
    question: Can I change how soon a single record gets automatically deleted?
  phrasing_ops: 5
  slug: signicat-records-api
- baseURL: https://api.signicat.com/mobileid/core
  baseurl_source: contract
  description: 'The MobileID registration API provides you with operations related to registering devices for MobileID. ----- <b>Note</b>: The request and response samples are for illustrative purposes only, and disc'
  name: Signicat Registration API
  phrasing_intents:
  - id: addRegistration
    intent: Start a user's device registration
    question: How do I start registering a user's phone for Mobile ID?
  - id: getRegistration
    intent: Check a registration's state
    question: Has the user completed the registration on their device yet?
  - id: cancelRegistration
    intent: Cancel a registration
    question: Can I cancel a registration that hasn't finished yet?
  phrasing_ops: 3
  slug: signicat-registration-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: The Report API from Signicat — 1 operation(s) for report.
  name: Signicat Report API
  phrasing_intents:
  - id: api_archive_objectIdreport_get
    intent: Get a report
    question: How do I retrieve a report by its object ID?
  phrasing_ops: 1
  slug: signicat-report-api
- baseURL: https://api.signicat.com/dem
  baseurl_source: contract
  description: The reports API from Signicat — 1 operation(s) for reports.
  name: Signicat Reports API
  phrasing_intents:
  - id: generateReport
    intent: Get a PDF report for a record
    question: How do I get a PDF report for a record?
  phrasing_ops: 1
  slug: signicat-reports-api
- baseURL: https://api.signicat.com/mobileid/admin
  baseurl_source: contract
  description: 'You can use the Risk indicators configuration resource for operations related to retrieving and updating risk indicator properties. ----- <b>Note</b>: The request and response samples are for illustra'
  name: Signicat Risk indicators configuration API
  phrasing_intents:
  - id: getRiskIndicators
    intent: Get the risk indicators configuration
    question: Which risk indicators are configured for my account?
  - id: updateRiskIndicators
    intent: Update the risk indicators configuration
    question: How do I change the risk indicators for an account?
  phrasing_ops: 2
  slug: signicat-risk-indicators-configuration-api
- baseURL: https://api.signicat.com/ownidp
  baseurl_source: contract
  description: The SCIM - Custom attribute management API from Signicat — 6 operation(s) for scim - custom attribute management.
  name: Signicat SCIM - Custom attribute management API
  phrasing_intents:
  - id: createSubjectCustomAttributeDefinition
    intent: Create a custom attribute for subjects
    question: How do I add a custom field to the subject schema?
  - id: createOrganizationUserCustomAttributeDefinition
    intent: Create a custom attribute for organization users
    question: How do I add a custom field to organization users?
  - id: createOrganizationCustomAttributeDefinition
    intent: Create an organization custom attribute
    question: How do I add a custom attribute to org users in Signicat?
  - id: deleteUserCustomAttributeDefinition
    intent: Delete a user custom attribute
    question: How do I remove a custom attribute from the user schema?
  - id: deleteOrganizationUserCustomAttributeDefinition
    intent: Delete an organization user custom attribute
    question: How do I remove a custom attribute from organization users?
  - id: deleteOrganizationCustomAttributeDefinition
    intent: Delete an organization custom attribute
    question: How do I remove a custom attribute definition used for org users?
  phrasing_ops: 6
  slug: signicat-scim-custom-attribute-management-api
- baseURL: https://api.signicat.com/ownidp
  baseurl_source: contract
  description: The SCIM - External idp management API from Signicat — 2 operation(s) for scim - external idp management.
  name: Signicat SCIM - External idp management API
  phrasing_intents:
  - id: getExternalIdps
    intent: List external identity providers
    question: Which external identity providers are configured for my account?
  - id: createExternalIdp
    intent: Create an external identity provider
    question: How do I register a new external identity provider?
  - id: getExternalIdp
    intent: Get an external identity provider
    question: What issuer and external ID does a given external IDP have?
  - id: deleteExternalIdp
    intent: Delete an external identity provider
    question: How do I remove an external identity provider?
  - id: patchExternalIdp
    intent: Update an external identity provider
    question: Can I change the external ID of an existing external identity provider?
  phrasing_ops: 5
  slug: signicat-scim-external-idp-management-api
- baseURL: https://api.signicat.com/ownidp
  baseurl_source: contract
  description: The SCIM - Membership management API from Signicat — 2 operation(s) for scim - membership management.
  name: Signicat SCIM - Membership management API
  phrasing_intents:
  - id: getMemberships
    intent: List memberships
    question: Which users belong to which groups in my directory?
  - id: createMembership
    intent: Add a user to a group
    question: How do I add a user to a group in my directory?
  - id: getMembership
    intent: Get a membership
    question: What roles does a specific membership have?
  - id: deleteMembership
    intent: Remove a user from a group
    question: How do I remove a user from a group?
  - id: patchMembership
    intent: Change a membership's roles
    question: Can I change a membership's roles without resending it?
  phrasing_ops: 5
  slug: signicat-scim-membership-management-api
- baseURL: https://api.signicat.com/ownidp
  baseurl_source: contract
  description: The SCIM - Organization management API from Signicat — 2 operation(s) for scim - organization management.
  name: Signicat SCIM - Organization management API
  phrasing_intents:
  - id: getOrganizations
    intent: List organizations
    question: Which organizations exist in my Signicat account?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization for my users?
  - id: getOrganization
    intent: Get an organization
    question: What are the details of one organization?
  - id: deleteOrganization
    intent: Delete an organization
    question: How do I remove an organization?
  - id: patchOrganization
    intent: Update an organization
    question: How do I rename an organization?
  phrasing_ops: 5
  slug: signicat-scim-organization-management-api
- baseURL: https://api.signicat.com/ownidp
  baseurl_source: contract
  description: The SCIM - Role management API from Signicat — 2 operation(s) for scim - role management.
  name: Signicat SCIM - Role management API
  phrasing_intents:
  - id: getRoles
    intent: List roles in an account
    question: Which roles are defined in my Signicat account?
  - id: createRole
    intent: Create a role with permissions
    question: How do I create a role that grants certain permissions?
  - id: getRole
    intent: Get a role by ID
    question: What permissions does a particular role have?
  - id: deleteRole
    intent: Delete a role
    question: How do I remove a role I no longer need?
  - id: patchRole
    intent: Update a role's permissions
    question: Can I change the permissions on an existing role?
  phrasing_ops: 5
  slug: signicat-scim-role-management-api
- baseURL: https://api.signicat.com/ownidp
  baseurl_source: contract
  description: The SCIM Schemas API from Signicat — 2 operation(s) for scim schemas.
  name: Signicat SCIM Schemas API
  phrasing_intents:
  - id: getSchemas
    intent: List SCIM schemas
    question: Which SCIM schemas does the identity provider support?
  - id: getSchema
    intent: Get a SCIM schema
    question: What attributes does a particular SCIM resource schema define?
  phrasing_ops: 2
  slug: signicat-scim-schemas-api
- baseURL: https://api.signicat.com/ownidp
  baseurl_source: contract
  description: The SCIM - User invitation management API from Signicat — 5 operation(s) for scim - user invitation management.
  name: Signicat SCIM - User invitation management API
  phrasing_intents:
  - id: inviteUser
    intent: Invite a new user to my account
    question: How do I invite a new person to my ownIDP account?
  - id: inviteUserGlobal
    intent: Invite a user on the global context
    question: Can I invite a user to the global context with roles?
  - id: inviteUserGlobal_1
    intent: Invite a new user to my identity provider
    question: How do I send an invitation for a new user who isn't set up in my identity provider yet?
  - id: getInvitations
    intent: List user invitations
    question: Which invitations have been sent to my account?
  - id: getInvitation
    intent: Get one user invitation
    question: What is the status of a specific invitation?
  - id: deleteInvitation
    intent: Delete a user invitation
    question: How do I revoke an invitation I sent?
  phrasing_ops: 6
  slug: signicat-scim-user-invitation-management-api
- baseURL: https://api.signicat.com/ownidp
  baseurl_source: contract
  description: The SCIM - User management API from Signicat — 5 operation(s) for scim - user management.
  name: Signicat SCIM - User management API
  phrasing_intents:
  - id: getUsers
    intent: List users in the SCIM directory
    question: How do I find users in the SCIM directory by email or username?
  - id: createUser
    intent: Create a user in the SCIM directory
    question: How do I add a new user to the SCIM directory?
  - id: getUser
    intent: Get a SCIM user
    question: How do I look up one user's details in the SCIM directory?
  - id: deleteUser
    intent: Delete a SCIM user
    question: How do I remove a user from the SCIM directory?
  - id: updateUser
    intent: Update a user with SCIM patch operations
    question: Can I change a user's attributes through the SCIM /api/scim/v2 path?
  - id: startResetPassword
    intent: Start a password reset for a user
    question: How do I start a password reset for a user in the SCIM directory?
  - id: getTotpDevices
    intent: List TOTP devices
    question: Which two-factor TOTP devices are registered for a user?
  - id: getTotpDevice
    intent: Get a TOTP device
    question: How do I view one TOTP device's configuration?
  phrasing_ops: 9
  slug: signicat-scim-user-management-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: The Secrets API from Signicat — 2 operation(s) for secrets.
  name: Signicat Secrets API
  phrasing_intents:
  - id: getClientsByClientIdSecrets
    intent: List a client's secrets
    question: Which client secrets are configured for my OIDC client?
  - id: postClientsByClientIdSecrets
    intent: Generate a client secret
    question: How do I generate a new secret for an OIDC client?
  - id: getClientsByClientIdSecretsBySecretId
    intent: Get a client secret
    question: What are the details of one secret on a client?
  - id: deleteClientsByClientIdSecretsBySecretId
    intent: Revoke a client secret
    question: How do I revoke a client secret?
  phrasing_ops: 4
  slug: signicat-secrets-api
- baseURL: https://api.signicat.com/secure-share
  baseurl_source: contract
  description: Contains requests related to share objects
  name: Signicat Shares API
  phrasing_intents:
  - id: CreateShareEndpoint
    intent: Create a secure share
    question: How do I create a share to upload files into?
  - id: ListSharesEndpoint
    intent: List secure shares
    question: Which secure shares have I created?
  - id: GetShareEndpoint
    intent: Get a secure share
    question: What are the details of one share?
  - id: HardDeleteShareEndpoint
    intent: Delete a secure share
    question: How do I permanently delete a share with all its data?
  - id: UpdateShare
    intent: Update a secure share
    question: Can I change the expiry date of an existing share?
  phrasing_ops: 5
  slug: signicat-shares-api
- baseURL: https://api.signicat.com/mobileid/core
  baseurl_source: contract
  description: The MobileID signature API provides you with operations related to signing for MobileID. You can read more about the signature operation in our [Signature](https://developer.signicat.com/docs/mobile-i
  name: Signicat Signature API
  phrasing_intents:
  - id: addSignature
    intent: Start a signing on the user's device
    question: How do I start a signature request on the user's phone?
  - id: getSignature
    intent: Check the status of a signing
    question: Has the user finished signing yet?
  - id: cancelSignature
    intent: Cancel a signing in progress
    question: Can I stop a signing request before the user finishes?
  phrasing_ops: 3
  slug: signicat-signature-api
- baseURL: https://api.signicat.com/express/sign
  baseurl_source: contract
  description: The SignatureMethods API from Signicat — 2 operation(s) for signaturemethods.
  name: Signicat Signature Methods API
  phrasing_intents:
  - id: getSignatureMethods
    intent: List supported signature methods
    question: Which signature methods are supported for signing documents?
  - id: getSignatureMethodsAccount
    intent: List signature methods available to my account
    question: Which signature methods can my account actually use?
  phrasing_ops: 2
  slug: signicat-signaturemethods-api
- baseURL: https://api.signicat.com/express/sign
  baseurl_source: contract
  description: The Signers API from Signicat — 3 operation(s) for signers.
  name: Signicat Signers API
  phrasing_intents:
  - id: getDocumentsByDocumentIdSignersBySignerId
    intent: Get one signer on a document
    question: What are the details of a specific signer on a document?
  - id: deleteDocumentsByDocumentIdSignersBySignerId
    intent: Remove a signer from a document
    question: How do I take a signer off a document?
  - id: patchDocumentsByDocumentIdSignersBySignerId
    intent: Update a signer's settings
    question: Can I change a signer's signature type or authentication?
  - id: getDocumentsByDocumentIdSigners
    intent: List signers on a document
    question: Who are the signers on a document?
  - id: postDocumentsByDocumentIdSigners
    intent: Add a signer to a document
    question: How do I add a new signer to a document?
  - id: deleteDocumentsByDocumentIdSignersBySignerIdSignature
    intent: Delete a signer's signature
    question: Can I remove a signer's signature from a document?
  phrasing_ops: 6
  slug: signicat-signers-api
- baseURL: https://api.signicat.com/mobileid/admin
  baseurl_source: contract
  description: 'The MobileID Admin signing certificates API allows you to get signing certificates, which can be used for certificate verification. ## Useful information JSON Web Tokens (JWTs) are returned as a resul'
  name: Signicat Signing certificates API
  phrasing_intents:
  - id: getSigningCertificates
    intent: List MobileID signing certificates
    question: Which signing certificates are currently active for MobileID?
  phrasing_ops: 1
  slug: signicat-signing-certificates-api
- baseURL: https://api.signicat.com/enterprise/sign
  baseurl_source: contract
  description: A signing order represents a single signing process, which can consist of one or more documents and signees
  name: Signicat Signing Order API
  phrasing_intents:
  - id: createRequest
    intent: Create a signing order
    question: How do I start a signing order for a document?
  - id: getSigningOrder
    intent: Get a signing order
    question: What is the status of a signing order?
  - id: deleteSigningOrder
    intent: Delete a signing order
    question: How do I delete a signing order?
  - id: getResultDocument
    intent: Get a packaging task's result document
    question: Where do I download the signed package a packaging task produced?
  - id: getStatus
    intent: Get a packaging task's status
    question: Is the packaging task finished yet?
  - id: createArtifact
    intent: Generate a signing artifact for a task
    question: How do I get the authentication artifact for a signing task?
  - id: getGeneratedDocument
    intent: Get a generated document
    question: Where can I download the generated version of a document?
  - id: getOriginalDocument
    intent: Get an original document
    question: Can I retrieve the original document a signer uploaded?
  phrasing_ops: 12
  slug: signicat-signing-order-api
- baseURL: https://api.signicat.com/sign
  baseurl_source: contract
  description: The Signing sessions API from Signicat — 2 operation(s) for signing sessions.
  name: Signicat Signing sessions API
  phrasing_intents:
  - id: createSigningSession
    intent: Create a signing session
    question: How do I start a new signing session?
  - id: listSigningSessions
    intent: List signing sessions
    question: Which signing sessions are waiting for a signer?
  - id: getSigningSession
    intent: Get a signing session
    question: What is the status of a signing session?
  - id: deleteSigningSession
    intent: Delete a signing session
    question: How do I delete a signing session I no longer need?
  - id: patchSigningSession
    intent: Update a signing session's due date
    question: Can I change the due date of an existing signing session?
  phrasing_ops: 5
  slug: signicat-signing-sessions-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: 'Contains information about the different sources used by the API. It is possible to instruct the API to use a preferred source across profiles by including a JWT of the following model in the request '
  name: Signicat Sources API
  phrasing_intents:
  - id: Source_GetOrganizationAvailability_GET
    intent: List data sources for organizations
    question: Which data sources can I verify for an organization?
  - id: Source_GetPersonAvailability_GET
    intent: List data sources for natural persons
    question: Which sources can I verify for a natural person?
  - id: Source_GetAccountsAndAttributesAvailability_GET
    intent: List data sources for accounts and attributes
    question: Which sources can I verify for accounts and attributes?
  phrasing_ops: 3
  slug: signicat-sources-api
- baseURL: https://api.signicat.com/mobileid/admin
  baseurl_source: contract
  description: The Statistics API from Signicat — 5 operation(s) for statistics.
  name: Signicat Statistics API
  phrasing_intents:
  - id: getUserAccountStatisticsByNumberOfDays
    intent: Get active users and devices per day
    question: How many active users and devices has my account had each day over the last 30 days?
  - id: getUserAccountStatistics
    intent: Get active users and devices for a date range
    question: How many users and devices were active between two dates?
  - id: getAccountStatistics
    intent: Get detailed device statistics
    question: Which devices are most active on my account?
  - id: getDeviceHashStatistics
    intent: Get device hash statistics
    question: Which mobile device hashes are shared by more than one user?
  - id: getBatteryLevelStatistics
    intent: Find devices with suspicious battery level patterns
    question: Which devices show suspicious battery level drops across transactions?
  phrasing_ops: 5
  slug: signicat-statistics-api
- baseURL: https://api.signicat.com/mint
  baseurl_source: contract
  description: The Step definitions API from Signicat — 2 operation(s) for step definitions.
  name: Signicat Step definitions API
  phrasing_intents:
  - id: ListStepDefinitions
    intent: List step definitions
    question: Which step definitions are available for my MFA flows?
  - id: GetStepDefinitionSchemas
    intent: Get the JSON schema for a step definition
    question: What fields does a specific step type expect?
  phrasing_ops: 2
  slug: signicat-step-definitions-api
- baseURL: https://api.signicat.com
  baseurl_source: contract
  description: 'The ReuseID **Step-up** API provides you with operations related to the step-up flow, such as starting and getting information about a ReuseID step-up session. ### About the step-up flow 1. The step-u'
  name: Signicat Step Up API
  phrasing_intents:
  - id: startStepup
    intent: Start a step-up session
    question: How do I start a step-up session for a user with MobileID authentication?
  - id: getStepup
    intent: Get a step-up session
    question: What is the status of a step-up session I started?
  phrasing_ops: 2
  slug: signicat-step-up-api
- baseURL: https://api.signicat.com/events-management
  baseurl_source: contract
  description: Subscriptions are used to listen to events generated by Signicat services. Different types of subscriptions are available, allowing your application to listen to events in the way best suited for you.
  name: Signicat Subscriptions API
  phrasing_intents:
  - id: getSubscriptions
    intent: List event subscriptions
    question: Which event subscriptions have I created?
  - id: postSubscriptions
    intent: Create an event subscription
    question: How do I subscribe to events on my account?
  - id: retrieve_subscription
    intent: Get an event subscription
    question: What are the settings of one event subscription?
  - id: putSubscriptionsBySubscriptionId
    intent: Update an event subscription
    question: How do I change the filter on an existing subscription?
  - id: deleteSubscriptionsBySubscriptionId
    intent: Delete an event subscription
    question: How do I stop receiving events by deleting a subscription?
  - id: postSubscriptionsBySubscriptionIdSendMockEvent
    intent: Send a mocked event to a subscription
    question: Can I test a subscription by sending it a mock event?
  phrasing_ops: 6
  slug: signicat-subscriptions-api
- baseURL: https://api.signicat.com/express/sign
  baseurl_source: contract
  description: The Themes API from Signicat — 2 operation(s) for themes.
  name: Signicat Themes API
  phrasing_intents:
  - id: getThemesListThemes
    intent: List color themes for signing
    question: Which color themes can I use in the sign application?
  - id: getThemesListSpinners
    intent: List spinners for signing
    question: Which spinner animations can I use in the sign application?
  phrasing_ops: 2
  slug: signicat-themes-api
- baseURL: https://api.signicat.com
  baseurl_source: contract
  description: Api for reading usage Note! Header signicat-organizationid or signicat-accountid must be provided for all calls
  name: Signicat Usage API
  phrasing_intents:
  - id: getUsageTransactions
    intent: Read usage data for an organisation or account
    question: How much usage has my organisation or account racked up?
  phrasing_ops: 1
  slug: signicat-usage-api
- baseURL: https://api.signicat.com/mobileid/core
  baseurl_source: contract
  description: 'The MobileID user API provides you with operations related to creating and managing users (sometimes referred to as <i>identities</i>) for MobileID. ----- <b>Note</b>: The request and response samples'
  name: Signicat User API
  phrasing_intents:
  - id: addUser
    intent: Create a MobileID user
    question: How do I create a new user in MobileID?
  - id: resolveUserIDByExtref
    intent: Resolve an external reference to a user ID
    question: How do I find the MobileID user ID for an external reference?
  - id: getUser
    intent: Get a MobileID user
    question: What state is a MobileID user in?
  - id: deleteUser
    intent: Delete a MobileID user
    question: Can I delete a MobileID user?
  - id: updateUser
    intent: Update a MobileID user
    question: How do I change a MobileID user's attributes?
  - id: getUserTransactions
    intent: List a user's device transactions
    question: What device transactions has a user carried out?
  - id: getIDVerifications
    intent: List a user's identity verifications
    question: Which identity verifications has a ReuseID user completed?
  - id: addIDVerification
    intent: Add an identity verification for a user
    question: How do I record an identity verification for a ReuseID user?
  phrasing_ops: 11
  slug: signicat-user-api
- baseURL: https://api.signicat.com/info/lookup
  baseurl_source: declared
  description: The Utilities API from Signicat — 2 operation(s) for utilities.
  name: Signicat Utilities API
  phrasing_intents:
  - id: postCheckDomainAvailability
    intent: Check whether a domain name is available
    question: Is a domain name already taken in my Signicat account?
  - id: getUtilitiesMetadata
    intent: Get domain creation parameters
    question: What domain suffix should I use for a new domain?
  phrasing_ops: 2
  slug: signicat-utilities-api
- baseURL: https://api.signicat.com/express/sign
  baseurl_source: contract
  description: The Validate API from Signicat — 3 operation(s) for validate.
  name: Signicat Validate API
  phrasing_intents:
  - id: postValidateNbidSdo
    intent: Validate a Norwegian eID SDO
    question: How do I check that the signatures in a Norwegian eID SDO are valid?
  - id: postValidateNbidSdoParse
    intent: Parse and validate a Norwegian eID SDO
    question: Can I parse a Norwegian eID SDO into readable signature and document info?
  - id: postValidateNbidSdoParseXml
    intent: Convert a Norwegian eID SDO to XML
    question: How do I convert a Norwegian eID SDO into XML format?
  phrasing_ops: 3
  slug: signicat-validate-api
- baseURL: https://api.signicat.com/mint
  baseurl_source: contract
  description: The Workflow secrets API from Signicat — 2 operation(s) for workflow secrets.
  name: Signicat Workflow secrets API
  phrasing_intents:
  - id: ListWorkflowSecrets
    intent: List workflow secrets
    question: Which secrets are stored for my workflows?
  - id: CreateWorkflowSecret
    intent: Create a workflow secret
    question: How do I store a password for a workflow step?
  - id: GetWorkflowSecret
    intent: Retrieve a workflow secret
    question: What value is stored in a particular workflow secret?
  - id: UpdateWorkflowSecret
    intent: Update a workflow secret
    question: Can I rotate the value of a workflow secret?
  - id: DeleteWorkflowSecret
    intent: Delete a workflow secret
    question: How do I remove a secret from a workflow?
  phrasing_ops: 5
  slug: signicat-workflow-secrets-api
- baseURL: https://api.signicat.com/mint
  baseurl_source: contract
  description: The Workflow templates API from Signicat — 4 operation(s) for workflow templates.
  name: Signicat Workflow templates API
  phrasing_intents:
  - id: ListWorkflowTemplates
    intent: List workflow templates
    question: Which workflow templates are available to import?
  - id: GetWorkflowTemplate
    intent: Retrieve a workflow template
    question: What does a particular workflow template contain?
  - id: DownloadWorkflowTemplateFile
    intent: Download a file from a workflow template
    question: Can I download a file attached to a workflow template?
  - id: ImportWorkflowTemplate
    intent: Create a workflow from a workflow template
    question: How do I create a new workflow from a workflow template?
  phrasing_ops: 4
  slug: signicat-workflow-templates-api
- baseURL: https://api.signicat.com/mint
  baseurl_source: contract
  description: The Workflows API from Signicat — 10 operation(s) for workflows.
  name: Signicat Workflows API
  phrasing_intents:
  - id: ListWorkflows
    intent: List workflows
    question: Which workflows are available to me?
  - id: CreateWorkflow
    intent: Create a workflow
    question: How do I define a new workflow with steps?
  - id: GetWorkflow
    intent: Retrieve a workflow
    question: What steps and connections does a workflow contain?
  - id: UpdateWorkflow
    intent: Update a workflow
    question: How do I change the steps of an existing workflow?
  - id: DeleteWorkflow
    intent: Delete a workflow and its journeys
    question: Does deleting a workflow also remove its journeys?
  - id: StartJourney
    intent: Start a journey from a workflow
    question: How do I kick off a new journey from a workflow?
  - id: PublishWorkflow
    intent: Publish a workflow
    question: How do I publish a workflow so it can be used?
  - id: UnpublishWorkflow
    intent: Unpublish a workflow
    question: How do I unpublish a workflow so journeys can't start from it?
  phrasing_ops: 14
  slug: signicat-workflows-api
- baseURL: https://api.signicat.com/enterprise/ws
  baseurl_source: declared
  description: The Audit Log API from Signicat — 1 operation(s) for audit log.
  name: Signicat Audit Log API
  phrasing_intents:
  - id: api_archive_objectIdaudit-log_get_collection
    intent: List the audit log for an archive object
    question: Who changed an archive object and when?
  phrasing_ops: 1
  slug: signicat-audit-log-api
artifact_total: 240
common:
- group: other
  href: https://artifacts.apis.io/signicat/capabilities/signicat-capability-edges.yml
  title: Signicat Business Capability Map
  type: CapabilityMap
  url: capabilities/signicat-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/signicat/agentic-access/signicat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signicat-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/signicat/rules/signicat-rules.yml
  title: ''
  type: Spectral
  url: rules/signicat-rules.yml
- group: design
  href: https://artifacts.apis.io/signicat/json-ld/signicat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signicat-context.jsonld
- group: design
  href: https://artifacts.apis.io/signicat/vocabulary/signicat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signicat-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/signicat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/signicat/data-model/signicat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signicat-data-model.yml
- group: operate
  href: https://artifacts.apis.io/signicat/changelog/signicat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/signicat-changelog.yml
- group: design
  href: https://artifacts.apis.io/signicat/conventions/signicat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/signicat-conventions.yml
- group: start
  href: https://artifacts.apis.io/signicat/sandbox/signicat-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/signicat-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://www.signicat.com/security-and-compliance
- group: operate
  href: https://artifacts.apis.io/signicat/lifecycle/signicat-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/signicat-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/signicat/lifecycle/signicat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/signicat-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/signicat/errors/signicat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signicat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signicat/conformance/signicat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signicat-conformance.yml
- group: other
  href: https://artifacts.apis.io/signicat/overlays/signicat-account-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/signicat-account-management-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/signicat/llms/signicat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signicat-llms.txt
- group: build
  href: https://artifacts.apis.io/signicat/mcp/signicat-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/signicat-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/signicat/mcp/signicat-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signicat-mcp.yml
- group: auth
  href: https://artifacts.apis.io/signicat/well-known/signicat-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signicat-security.txt
- group: auth
  href: https://artifacts.apis.io/signicat/well-known/signicat-login-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signicat-login-security.txt
- group: auth
  href: https://artifacts.apis.io/signicat/well-known/signicat-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signicat-developer-security.txt
- group: auth
  href: https://artifacts.apis.io/signicat/well-known/signicat-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signicat-dashboard-security.txt
- group: auth
  href: https://artifacts.apis.io/signicat/well-known/signicat-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signicat-api-security.txt
- group: agent
  href: https://artifacts.apis.io/signicat/well-known/signicat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signicat-well-known.yml
- group: other
  href: https://artifacts.apis.io/signicat/hosts/signicat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signicat-hosts.yml
- group: other
  href: https://artifacts.apis.io/signicat/vendors/signicat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signicat-vendors.yml
- group: build
  href: https://artifacts.apis.io/signicat/packages/signicat-packages.yml
  title: ''
  type: SDKs
  url: packages/signicat-packages.yml
- group: build
  href: https://artifacts.apis.io/signicat/packages/signicat-packages.yml
  title: ''
  type: Packages
  url: packages/signicat-packages.yml
- group: auth
  href: https://artifacts.apis.io/signicat/authentication/signicat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signicat-authentication.yml
- group: auth
  href: https://artifacts.apis.io/signicat/scopes/signicat-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/signicat-scopes.yml
- group: auth
  href: https://artifacts.apis.io/signicat/security/signicat-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/signicat-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signicat/security/signicat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signicat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signicat.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.signicat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.signicat.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.signicat.com/apis/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.signicat.com/docs/dashboard/connect-to-signicat-apis/quick-start-guide/
- group: operate
  title: ''
  type: Support
  url: https://www.signicat.com/contact/contact-support
- group: company
  title: ''
  type: Blog
  url: https://www.signicat.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/signicat
- group: commercial
  title: ''
  type: Pricing
  url: https://www.signicat.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://login.signicat.com/ownidp/web/registration
- group: start
  title: ''
  type: Login
  url: https://dashboard.signicat.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.signicat.com/about/terms-of-use-signicat-dashboard
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.signicat.com/about/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.signicat.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/signicat/
- group: commercial
  href: https://artifacts.apis.io/signicat/terms/signicat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/signicat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/signicat/privacy/signicat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/signicat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/signicat/compliance/signicat-compliance.yml
  title: ''
  type: Attestations
  url: compliance/signicat-compliance.yml
- group: other
  href: https://artifacts.apis.io/signicat/eligibility/signicat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/signicat-eligibility.yml
created: '2026-10-18'
description: Signicat is a European digital identity company offering "one point of integration for all your digital identity needs across borders – in every step of the customer journey." Its products cover identity proofing (eID and Wallet Hub, ID document and biometric verification, ReuseID, data verification, ongoing monitoring), authentication (MobileID, passkeys), electronic signing (Electronic Signature API and the Dokobit signature portal), trust orchestration (Signicat Mint no-code workflows, RiskFlow) and digital evidence management, all exposed to developers through the APIs documented at developer.signicat.com.
image: https://signicat.imgix.net/blog/homepage-featured-signicat.png?auto=format&crop=focalpoint&domain=signicat.imgix.net&fit=crop&fp-x=0.5&fp-y=0.5&h=630&ixlib=php-3.3.1&q=82&usm=20&w=1200&s=8a19581e3ec3eb39eb2d37431ebe788e
json_schemas:
- name: AccountPlatformAllDetailsStatistic
  property_count: 7
  slug: signicat-account-platform-all-details-statistic
- name: AccountRead
  property_count: 13
  slug: signicat-account-read
- name: AccountRecoveryDetails
  property_count: 12
  slug: signicat-account-recovery-details
- name: AccountResponse
  property_count: 13
  slug: signicat-account-response
- name: APNSToken
  property_count: 8
  slug: signicat-apnstoken
- name: ApplicationConfigProperties
  property_count: 49
  slug: signicat-application-config-properties
- name: ApplicationConfigUpdateRequest
  property_count: 47
  slug: signicat-application-config-update-request
- name: Archive.ArchiveObjectsRepresentation.jsonld
  property_count: 7
  slug: signicat-archive-archive-objects-representation-jsonld
- name: Archive-archive.patch
  property_count: 3
  slug: signicat-archive-archive-patch
- name: Archive.Direct.jsonld
  property_count: 3
  slug: signicat-archive-direct-jsonld
- name: Archive.jsonld
  property_count: 12
  slug: signicat-archive-jsonld
- name: Archive
  property_count: 9
  slug: signicat-archive
- name: Artifact
  property_count: 4
  slug: signicat-artifact
- name: AttachmentRequest
  property_count: 7
  slug: signicat-attachment-request
- name: AuditLog.jsonld
  property_count: 10
  slug: signicat-audit-log-jsonld
- name: AuditLog
  property_count: 19
  slug: signicat-audit-log
- name: AuditQueryResult_AuditLog
  property_count: 4
  slug: signicat-audit-query-result-audit-log
- name: Authentication
  property_count: 12
  slug: signicat-authentication
- name: BaseMonitorPerson
  property_count: 8
  slug: signicat-base-monitor-person
- name: BusinessRegistry.RegistrationAuthorityDto
  property_count: 9
  slug: signicat-business-registry-registration-authority-dto
- name: BusinessRegistry.RegistrationAuthorityItemDto
  property_count: 7
  slug: signicat-business-registry-registration-authority-item-dto
- name: CaptureConfigurationResponse
  property_count: 47
  slug: signicat-capture-configuration-response
- name: CaptureConfiguration
  property_count: 44
  slug: signicat-capture-configuration
- name: CheckDnsSetupResponse
  property_count: 2
  slug: signicat-check-dns-setup-response
- name: CheckDomainAvailability
  property_count: 3
  slug: signicat-check-domain-availability
- name: ClientDto
  property_count: 46
  slug: signicat-client-dto
- name: CreateMonitorRequestDto
  property_count: 5
  slug: signicat-create-monitor-request-dto
- name: CreateRecipientDto
  property_count: 8
  slug: signicat-create-recipient-dto
- name: CreateShareDto
  property_count: 9
  slug: signicat-create-share-dto
- name: CreateWorkflowRequest
  property_count: 8
  slug: signicat-create-workflow-request
- name: CustomClaimDto
  property_count: 4
  slug: signicat-custom-claim-dto
- name: DeviceAuthentication
  property_count: 12
  slug: signicat-device-authentication
- name: DeviceRegistration
  property_count: 12
  slug: signicat-device-registration
- name: DeviceSignature
  property_count: 13
  slug: signicat-device-signature
- name: DocumentCollection
  property_count: 5
  slug: signicat-document-collection
- name: Document
  property_count: 7
  slug: signicat-document
- name: DocumentSummary
  property_count: 16
  slug: signicat-document-summary
- name: DomainCreate
  property_count: 5
  slug: signicat-domain-create
- name: DomainPatch
  property_count: 2
  slug: signicat-domain-patch
- name: DomainRead
  property_count: 11
  slug: signicat-domain-read
- name: E2EKey
  property_count: 9
  slug: signicat-e2-ekey
- name: EventLogItem
  property_count: 4
  slug: signicat-event-log-item
- name: Event
  property_count: 3
  slug: signicat-event
- name: ForwardingInfo
  property_count: 8
  slug: signicat-forwarding-info
- name: Geodata.CountryInfoDto
  property_count: 12
  slug: signicat-geodata-country-info-dto
- name: GetMetadataResponse
  property_count: 5
  slug: signicat-get-metadata-response
- name: GroupCustomAttributeDefinitionResource
  property_count: 11
  slug: signicat-group-custom-attribute-definition-resource
- name: IDVerificationAddRequest
  property_count: 5
  slug: signicat-idverification-add-request
- name: InvoiceItem
  property_count: 27
  slug: signicat-invoice-item
- name: InvoiceListItem
  property_count: 26
  slug: signicat-invoice-list-item
- name: Journey
  property_count: 18
  slug: signicat-journey
- name: MatchResponse
  property_count: 5
  slug: signicat-match-response
- name: MembershipCustomAttributeDefinitionResource
  property_count: 13
  slug: signicat-membership-custom-attribute-definition-resource
- name: MembershipResource
  property_count: 10
  slug: signicat-membership-resource
- name: MerchantSignRequest
  property_count: 2
  slug: signicat-merchant-sign-request
- name: MonitorChangesDto
  property_count: 7
  slug: signicat-monitor-changes-dto
- name: MonitorCreate
  property_count: 6
  slug: signicat-monitor-create
- name: MonitorDto
  property_count: 10
  slug: signicat-monitor-dto
- name: MonitorGet
  property_count: 10
  slug: signicat-monitor-get
- name: MonitorPersonGet
  property_count: 12
  slug: signicat-monitor-person-get
- name: OrganisationDataDto
  property_count: 21
  slug: signicat-organisation-data-dto
- name: OrganisationRequestDto
  property_count: 6
  slug: signicat-organisation-request-dto
- name: Organization.BasicInfoDto
  property_count: 14
  slug: signicat-organization-basic-info-dto
- name: OrganizationCreate
  property_count: 9
  slug: signicat-organization-create
- name: OrganizationListResponse
  property_count: 10
  slug: signicat-organization-list-response
- name: Organization.OwnershipDto
  property_count: 5
  slug: signicat-organization-ownership-dto
- name: OrganizationRead
  property_count: 15
  slug: signicat-organization-read
- name: OrganizationWrite
  property_count: 9
  slug: signicat-organization-write
- name: PackagingTaskStatusInfo
  property_count: 4
  slug: signicat-packaging-task-status-info
- name: Page_SubscriptionListItem
  property_count: 2
  slug: signicat-page-subscription-list-item
- name: PagedCollection`1
  property_count: 5
  slug: signicat-paged-collection-1
- name: PaginatedSigningSessionResponse
  property_count: 5
  slug: signicat-paginated-signing-session-response
- name: PasskeyAuthenticationResponse
  property_count: 14
  slug: signicat-passkey-authentication-response
- name: PasskeyRegistrationResponse
  property_count: 14
  slug: signicat-passkey-registration-response
- name: PatchClientDto
  property_count: 41
  slug: signicat-patch-client-dto
- name: Person.BasicInfoDto
  property_count: 10
  slug: signicat-person-basic-info-dto
- name: PersonChanges
  property_count: 6
  slug: signicat-person-changes
- name: PersonResponseDto
  property_count: 19
  slug: signicat-person-response-dto
- name: PostDocumentResponse
  property_count: 4
  slug: signicat-post-document-response
- name: ProcessRequest
  property_count: 9
  slug: signicat-process-request
- name: ProcessResponse
  property_count: 14
  slug: signicat-process-response
- name: Process
  property_count: 12
  slug: signicat-process
- name: PublicKeyDto
  property_count: 8
  slug: signicat-public-key-dto
- name: QueryMetadataResponseEventTypeProperties
  property_count: 1
  slug: signicat-query-metadata-response-event-type-properties
- name: QueryMetadataResponse
  property_count: 2
  slug: signicat-query-metadata-response
- name: QueryRecordResponse
  property_count: 5
  slug: signicat-query-record-response
- name: QueryRequestBody
  property_count: 3
  slug: signicat-query-request-body
- name: Query
  property_count: 3
  slug: signicat-query
- name: RecipientDto
  property_count: 12
  slug: signicat-recipient-dto
- name: RecordResponse
  property_count: 7
  slug: signicat-record-response
- name: Registration
  property_count: 12
  slug: signicat-registration
- name: SecretDto
  property_count: 5
  slug: signicat-secret-dto
- name: SessionDataDto
  property_count: 27
  slug: signicat-session-data-dto
- name: SessionRequestDto
  property_count: 19
  slug: signicat-session-request-dto
- name: ShareResponseDto
  property_count: 15
  slug: signicat-share-response-dto
- name: Signature
  property_count: 13
  slug: signicat-signature
- name: SignerRequest
  property_count: 15
  slug: signicat-signer-request
- name: SignerResponse
  property_count: 19
  slug: signicat-signer-response
- name: SignicatErrorTemplateDto
  property_count: 5
  slug: signicat-signicat-error-template-dto
- name: SigningOrder
  property_count: 8
  slug: signicat-signing-order
- name: SigningSession
  property_count: 25
  slug: signicat-signing-session
- name: Stats
  property_count: 4
  slug: signicat-stats
- name: StepDefinition
  property_count: 10
  slug: signicat-step-definition
- name: SubjectCustomAttributeDefinitionResource
  property_count: 13
  slug: signicat-subject-custom-attribute-definition-resource
- name: SubscriptionCreate
  property_count: 7
  slug: signicat-subscription-create
- name: SubscriptionEventDeliveryAttempt
  property_count: 10
  slug: signicat-subscription-event-delivery-attempt
- name: SubscriptionGet
  property_count: 12
  slug: signicat-subscription-get
- name: SubscriptionUpdate
  property_count: 8
  slug: signicat-subscription-update
- name: TaskStatusInfo
  property_count: 7
  slug: signicat-task-status-info
- name: UpdateRecipientDto
  property_count: 8
  slug: signicat-update-recipient-dto
- name: UpdateShareDto
  property_count: 4
  slug: signicat-update-share-dto
- name: UpdateSignerRequest
  property_count: 13
  slug: signicat-update-signer-request
- name: UpdateSignerResponse
  property_count: 19
  slug: signicat-update-signer-response
- name: UpdateWorkflowRequest
  property_count: 8
  slug: signicat-update-workflow-request
- name: UsageSet
  property_count: 3
  slug: signicat-usage-set
- name: UserResource
  property_count: 16
  slug: signicat-user-resource
- name: User
  property_count: 7
  slug: signicat-user
- name: Workflow
  property_count: 16
  slug: signicat-workflow
- name: WorkflowTemplate
  property_count: 12
  slug: signicat-workflow-template
jsonld:
- class_count: 120
  name: Signicat Context
  property_count: 272
  slug: signicat-context
layout: provider
mcp_servers:
- description: Signicat documentation MCP server (hosted on kapa.ai). Searches and retrieves Signicat developer documentation; it does not invoke Signicat product APIs.
  name: Signicat MCP Server
  slug: signicat-docs
modified: '2026-10-18'
name: Signicat
nav: Providers
network: true
overview: 'Signicat publishes 24 API contracts, indexed on the [APIs.io](https://apis.io/) network as 103 APIs, including Account API, Account recovery API, Accounts API, and 100 more. Tagged areas include Company, Digital Identity, Authentication, E-Signature, and KYC.


  The Signicat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Signicat''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 45 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Signicat API Rules
  rule_count: 11
  severity_counts:
    error: 5
    hint: 0
    info: 3
    warn: 3
  slug: signicat-rules
scopes:
- name: Signicat Scopes
  scope_count: 2
  slug: signicat-scopes
  summary_line: 2 scopes · clientCredentials/authorizationCode
score:
  band: exemplar
  composite: 66.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 62.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.65
  coverage:
    artifact_dirs: 40
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 72.1
    developer_ergonomics: 71.5
    discoverability: 90.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 85.3
      derived: 0
      marker_coverage: 0.0
      total: 102
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eidas
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/signicat/signicat-2026-11-03T143204.png
security:
- kind: authentication
  name: Signicat Authentication
  slug: signicat-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Signicat Domain Security
  slug: signicat-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Signicat Vulnerability Disclosure
  slug: signicat-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
skill_count: 10
skills:
- name: signicat-authenticate-a-user-with-an-eid
  slug: signicat-authenticate-a-user-with-an-eid
  url: https://artifacts.apis.io/signicat/skills/signicat-authenticate-a-user-with-an-eid.md
- name: signicat-create-and-manage-dossier
  slug: signicat-create-and-manage-dossier
  url: https://artifacts.apis.io/signicat/skills/signicat-create-and-manage-dossier.md
- name: signicat-create-and-manage-signature
  slug: signicat-create-and-manage-signature
  url: https://artifacts.apis.io/signicat/skills/signicat-create-and-manage-signature.md
- name: signicat-create-and-manage-verification-process
  slug: signicat-create-and-manage-verification-process
  url: https://artifacts.apis.io/signicat/skills/signicat-create-and-manage-verification-process.md
- name: signicat-monitor-customers
  slug: signicat-monitor-customers
  url: https://artifacts.apis.io/signicat/skills/signicat-monitor-customers.md
- name: signicat-sign-a-document
  slug: signicat-sign-a-document
  url: https://artifacts.apis.io/signicat/skills/signicat-sign-a-document.md
- name: signicat-start-and-track-onboarding
  slug: signicat-start-and-track-onboarding
  url: https://artifacts.apis.io/signicat/skills/signicat-start-and-track-onboarding.md
- name: signicat-upload-and-manage-document
  slug: signicat-upload-and-manage-document
  url: https://artifacts.apis.io/signicat/skills/signicat-upload-and-manage-document.md
- name: signicat-verify-an-id-document
  slug: signicat-verify-an-id-document
  url: https://artifacts.apis.io/signicat/skills/signicat-verify-an-id-document.md
- name: signicat-verify-an-organisation
  slug: signicat-verify-an-organisation
  url: https://artifacts.apis.io/signicat/skills/signicat-verify-an-organisation.md
slug: signicat
tags:
- Company
- Digital Identity
- Authentication
- E-Signature
- KYC
- Identity Verification
- eID
- Fraud Prevention
website: https://signicat.com
---
