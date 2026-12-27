---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 156
  human_in_the_loop: 0
  name: Daon Agentic Access
  operation_count: 278
  slug: daon-agentic-access
  summary_line: 278 operations · 156 acting
api_count: 1
apis:
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Admin Sessions API from Daon — 3 operation(s) for admin sessions.
  name: Daon Admin Sessions API
  phrasing_intents:
  - id: getTenantOidcSessionBySessionId
    intent: Get an admin OIDC session by session ID
    question: How do I look up an admin OIDC session when I only have its session ID?
  - id: listTenantOidcSessions
    intent: List admin OIDC sessions for a tenant
    question: Which admin OIDC sessions are active for my tenant?
  - id: getTenantOidcSessionById
    intent: Get an admin OIDC session by ID
    question: How do I fetch an admin OIDC session using its unique ID?
  phrasing_ops: 3
  slug: daon-admin-sessions-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The API Keys API from Daon — 3 operation(s) for api keys.
  name: Daon API Keys API
  phrasing_intents:
  - id: issueTenantJwt
    intent: Get a bearer token for the tenant
    question: How do I get a JWT bearer token for my tenant with an API key?
  - id: listTenantApiKeys
    intent: List the tenant's API keys
    question: Which API keys does my tenant have?
  - id: createTenantApiKey
    intent: Create an API key for the tenant
    question: How do I create a new API key for my tenant?
  - id: getFromTenant
    intent: Get a tenant API key
    question: What permissions does a specific tenant API key have?
  - id: updateTenantApiKey
    intent: Update a tenant API key
    question: How do I change the permissions on an existing tenant API key?
  - id: deleteFromTenant
    intent: Delete a tenant API key
    question: Can a deleted tenant API key be recovered?
  phrasing_ops: 6
  slug: daon-api-keys-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Archive Policies API from Daon — 5 operation(s) for archive policies.
  name: Daon Archive Policies API
  phrasing_intents:
  - id: listArchivePolicies
    intent: List archive policies
    question: Which archive policies exist for my tenant?
  - id: createArchivePolicy
    intent: Create an archive policy
    question: How do I create an archive policy that encrypts data with a passphrase?
  - id: getArchivePolicyByNameAndVersion
    intent: Get an archive policy by name and version
    question: What does a specific version of an archive policy contain?
  - id: listArchivePolicyVersions
    intent: List all versions of an archive policy
    question: What versions of an archive policy exist for a tenant?
  - id: getArchivePolicyUsage
    intent: Check archive policy usage
    question: How many archive policies am I using?
  - id: getArchivePolicy
    intent: Get an archive policy by ID
    question: Can I read an archive policy's passphrase by its ID?
  - id: deleteArchivePolicy
    intent: Delete an archive policy
    question: How do I delete an archive policy?
  phrasing_ops: 7
  slug: daon-archive-policies-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Audits API from Daon — 3 operation(s) for audits.
  name: Daon Audits API
  phrasing_intents:
  - id: getAuditQueryStatus
    intent: Check an audit query's status
    question: Has my audit query finished running?
  - id: startAuditQuery
    intent: Run an audit query
    question: How do I search audit messages for a time range?
  - id: getAuditQueryResults
    intent: Get an audit query's results
    question: Where do I download the results of an audit query?
  phrasing_ops: 3
  slug: daon-audits-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Cloud Secrets API from Daon — 2 operation(s) for cloud secrets.
  name: Daon Cloud Secrets API
  phrasing_intents:
  - id: listCloudSecrets
    intent: List cloud secrets
    question: Which cloud secrets are stored for my tenant?
  - id: addCloudSecret
    intent: Create a cloud secret
    question: How do I store a password or API key as a cloud secret?
  - id: getCloudSecret
    intent: Get a cloud secret
    question: How do I read the value of a cloud secret?
  - id: updateCloudSecret
    intent: Update a cloud secret
    question: Can I rotate the value of an existing cloud secret?
  - id: deleteCloudSecret
    intent: Delete a cloud secret
    question: How do I remove a cloud secret I no longer need?
  phrasing_ops: 5
  slug: daon-cloud-secrets-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Custom Pages API from Daon — 7 operation(s) for custom pages.
  name: Daon Custom Pages API
  phrasing_intents:
  - id: listCustomPages
    intent: List custom pages
    question: Which custom pages exist for my tenant?
  - id: createCustomPage
    intent: Create a custom page
    question: How do I add a new custom page to my theme?
  - id: getCustomPageByNameAndVersion
    intent: Get a custom page by name and version
    question: What does a custom page look like at a specific version?
  - id: createArchivePreview
    intent: Upload a custom page preview archive
    question: How do I preview a custom page from an archive?
  - id: changeCustomPageStatus
    intent: Change a custom page's status
    question: How do I activate or deactivate a custom page?
  - id: exportCustomPageArchive
    intent: Download a custom page as a ZIP archive
    question: How do I download a custom page as a ZIP file?
  - id: deleteCustomPageArchive
    intent: Delete a custom page archive
    question: How do I remove the ZIP archive of a custom page?
  - id: getCustomPage
    intent: Get a custom page
    question: What are the details of one custom page?
  phrasing_ops: 11
  slug: daon-custom-pages-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Process Archive Search API from Daon — 6 operation(s) for process archive search.
  name: Daon Process Archive Search API
  phrasing_intents:
  - id: getQueryStatus
    intent: Check a process archive search query
    question: Has my process archive search finished yet?
  - id: getSignatureFile
    intent: Download a detached signature file
    question: How do I get the detached PGP signature for an archive?
  - id: getArchiveFile
    intent: Download an encrypted process archive ZIP
    question: How do I download the encrypted ZIP of a process archive?
  - id: getQueryResults
    intent: Get results of a completed archive search
    question: What process archives match my search?
  - id: deleteArchive
    intent: Delete a process archive and its signature
    question: How do I permanently delete a process archive?
  - id: startQuery
    intent: Search process archives
    question: How do I search process archives for a customer?
  phrasing_ops: 6
  slug: daon-process-archive-search-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Process Definition Tags API from Daon — 3 operation(s) for process definition tags.
  name: Daon Process Definition Tags API
  phrasing_intents:
  - id: deleteTagFromProcessDefinition
    intent: Delete a tag from a process definition
    question: How do I remove a tag from a process definition?
  - id: tagProcessDefinition
    intent: Tag a process definition
    question: How do I tag a process definition?
  - id: getTagsForTenant
    intent: List process definition tags
    question: Which tags exist for my tenant?
  phrasing_ops: 3
  slug: daon-process-definition-tags-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Process Definitions API from Daon — 1 operation(s) for process definitions.
  name: Daon Process Definitions API
  phrasing_intents:
  - id: listProcessDefinitions
    intent: List process definitions
    question: Which process definitions are available in TrustX?
  phrasing_ops: 1
  slug: daon-process-definitions-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Process Instance API from Daon — 2 operation(s) for process instance.
  name: Daon Process Instance API
  phrasing_intents:
  - id: continueProcess
    intent: Signal a process instance to continue
    question: How do I resume a suspended process instance with a signal?
  - id: startProcessByInstanceId
    intent: Start a process instance by its id
    question: How do I start a process instance using its process instance id?
  phrasing_ops: 2
  slug: daon-process-instance-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Process Instance Archiving API from Daon — 3 operation(s) for process instance archiving.
  name: Daon Process Instance Archiving API
  phrasing_intents:
  - id: getArchiveStatus
    intent: Check whether a process instance is archived
    question: Has my process instance been archived yet?
  - id: getArchiveInflight
    intent: Check the tenant's archive in-flight load
    question: How many process instances are still being archived right now?
  - id: archiveProcessInstances
    intent: Archive process instances
    question: How do I archive process instances that match a filter?
  phrasing_ops: 3
  slug: daon-process-instance-archiving-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Process Instances API from Daon — 9 operation(s) for process instances.
  name: Daon Process Instances API
  phrasing_intents:
  - id: getProcessInstanceFraudState
    intent: Get a process instance's fraud state
    question: Has a fraud state been reported for this process instance?
  - id: updateProcessInstanceFraudState
    intent: Set a process instance's fraud state
    question: How do I mark a process instance as fraudulent?
  - id: getProcessInstance
    intent: Get a process instance
    question: What are the details of a process instance?
  - id: deleteProcessInstance
    intent: Delete a process instance
    question: How do I delete a process instance?
  - id: exportProcessInstancesToCsv
    intent: Export process instances to CSV
    question: How do I export process instances matching a search to CSV?
  - id: getProcessInstancesByIds
    intent: Get process instances by ID
    question: How do I fetch several process instances by their IDs at once?
  - id: createProcessInstance
    intent: Create a process instance
    question: How do I start a new process instance for a given process type?
  - id: searchProcessInstancesBetweenDates
    intent: Search process instances between dates
    question: How do I search process instances created between two dates?
  phrasing_ops: 12
  slug: daon-process-instances-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Process Tokens API from Daon — 2 operation(s) for process tokens.
  name: Daon Process Tokens API
  phrasing_intents:
  - id: getProcessToken
    intent: Get a process token
    question: How do I look up a process token by its ID?
  - id: invalidateProcessToken
    intent: Invalidate a process token
    question: How do I invalidate a process token so it can no longer be used?
  - id: deleteProcessToken
    intent: Delete a process token
    question: How do I permanently delete a process token?
  - id: listProcessTokens
    intent: List process tokens
    question: Which process tokens exist for a given search criteria?
  - id: addProcessToken
    intent: Create a process token
    question: How do I create a new process token for a process definition?
  phrasing_ops: 5
  slug: daon-process-tokens-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Store Appkey Configuration Management API from Daon — 2 operation(s) for store appkey configuration management.
  name: Daon Store Appkey Configuration Management API
  phrasing_intents:
  - id: getStoreAppkeyConfiguration
    intent: Get an appkey config for a relying party
    question: Which trusted facets and policies does a relying party's appkey config use?
  - id: updateStoreAppkeyConfiguration
    intent: Update an appkey config for a relying party
    question: How do I change the trusted facets on an existing appkey configuration?
  - id: deleteStoreAppkeyConfiguration
    intent: Delete an appkey config for a relying party
    question: How do I remove an appkey configuration for a relying party?
  - id: addStoreAppkeyConfiguration
    intent: Create an appkey config for a relying party
    question: How do I add a relying party's appkey configuration to an identity store?
  phrasing_ops: 4
  slug: daon-store-appkey-configuration-management-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Store Management API from Daon — 3 operation(s) for store management.
  name: Daon Store Management API
  phrasing_intents:
  - id: getStore
    intent: Get an identity store's configuration
    question: What face, voice and passkey settings does an identity store have?
  - id: updateStore
    intent: Update an identity store
    question: Can I rename an existing identity store?
  - id: deleteStore
    intent: Delete an identity store
    question: How do I delete an identity store?
  - id: listStores
    intent: List identity stores
    question: Which identity stores exist in my tenant?
  - id: addStore
    intent: Create an identity store
    question: How do I create a new identity store for my tenant?
  - id: getStoreStats
    intent: Get event statistics for an identity store
    question: How many operations has an identity store performed?
  phrasing_ops: 6
  slug: daon-store-management-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Store Passcode Policy Management API from Daon — 2 operation(s) for store passcode policy management.
  name: Daon Store Passcode Policy Management API
  phrasing_intents:
  - id: getStorePasscodePolicy
    intent: Get a passcode policy
    question: What minimum and maximum length does a passcode policy enforce?
  - id: updateStorePasscodePolicy
    intent: Update a passcode policy
    question: How do I raise the minimum length of a passcode policy?
  - id: deleteStorePasscodePolicy
    intent: Delete a passcode policy
    question: How do I remove a passcode policy from an identity store?
  - id: addStorePasscodePolicy
    intent: Create a passcode policy
    question: How do I create a new passcode policy for an identity store?
  phrasing_ops: 4
  slug: daon-store-passcode-policy-management-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Store Passkey Configuration Management API from Daon — 2 operation(s) for store passkey configuration management.
  name: Daon Store Passkey Configuration Management API
  phrasing_intents:
  - id: addStorePasskeyConfiguration
    intent: Create a passkey configuration for a relying party
    question: How do I register a relying party's passkey configuration in an identity store?
  - id: getStorePasskeyConfiguration
    intent: Get a relying party's passkey configuration
    question: What registration and authentication policies does a relying party's passkey config have?
  - id: updateStorePasskeyConfiguration
    intent: Update a relying party's passkey configuration
    question: How do I change the registration policies on an existing relying party passkey config?
  - id: deleteStorePasskeyConfiguration
    intent: Delete a relying party's passkey configuration
    question: How do I remove a relying party's passkey configuration?
  phrasing_ops: 4
  slug: daon-store-passkey-configuration-management-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Store Push Notification Policy Management API from Daon — 3 operation(s) for store push notification policy management.
  name: Daon Store Push Notification Policy Management API
  phrasing_intents:
  - id: getStorePushNotificationPolicy
    intent: Get a push notification policy for a relying party
    question: How do I see the push notification policy for one relying party in an identity store?
  - id: updateStorePushNotificationPolicy
    intent: Update a push notification policy for a relying party
    question: How do I change the APNs or FCM settings of a relying party's push policy?
  - id: deleteStorePushNotificationPolicy
    intent: Delete a push notification policy for a relying party
    question: How do I remove a relying party's push notification policy?
  - id: listPushNotificationRelyingParties
    intent: List relying parties eligible for push notifications
    question: Which relying parties can receive push notifications in an identity store?
  - id: addStorePushNotificationPolicy
    intent: Create a push notification policy for a relying party
    question: How do I set up push notifications for a relying party in an identity store?
  phrasing_ops: 5
  slug: daon-store-push-notification-policy-management-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Store TOTP Policy Management API from Daon — 2 operation(s) for store totp policy management.
  name: Daon Store TOTP Policy Management API
  phrasing_intents:
  - id: getStoreTOTPPolicy
    intent: Get a TOTP policy
    question: What TOTP policy is configured for a store?
  - id: updateStoreTOTPPolicy
    intent: Update a TOTP policy
    question: Can I change the digits or period of an existing TOTP policy?
  - id: deleteStoreTOTPPolicy
    intent: Delete a TOTP policy
    question: Can I delete a TOTP policy I no longer use?
  - id: addStoreTOTPPolicy
    intent: Create a TOTP policy
    question: How do I create a new TOTP policy for an identity store?
  phrasing_ops: 4
  slug: daon-store-totp-policy-management-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Tenant Key Management API from Daon — 2 operation(s) for tenant key management.
  name: Daon Tenant Key Management API
  phrasing_intents:
  - id: rotateTenantKey
    intent: Rotate a tenant's encryption keys
    question: How do I force a rotation of my tenant's CA, KEK and data encryption keys?
  - id: listTenantKeys
    intent: List a tenant's encryption keys
    question: Which keys belong to my tenant?
  phrasing_ops: 2
  slug: daon-tenant-key-management-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Tenant Management API from Daon — 4 operation(s) for tenant management.
  name: Daon Tenant Management API
  phrasing_intents:
  - id: getStoreEventsQueryResults
    intent: Get the results of an identity store event query
    question: How do I fetch the events returned by a long-running identity store event query?
  - id: getStoreEventsQueryStatus
    intent: Check the status of an identity store event query
    question: Has my long-running identity store event query finished yet?
  - id: getTenantStats
    intent: Get tenant identity store statistics
    question: How many users and stores does my tenant have?
  - id: startStoreEventQuery
    intent: Start a long-running identity store event query
    question: How do I search identity store events across a time range?
  phrasing_ops: 4
  slug: daon-tenant-management-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Trends API from Daon — 5 operation(s) for trends.
  name: Daon Trends API
  phrasing_intents:
  - id: listTrendRecords
    intent: List watchlist trend records over time
    question: How has a person's watchlist score trended over a time period?
  - id: addTrendRecord
    intent: Record a watchlist trend
    question: Can I add a phone number to the watchlist trends?
  - id: deleteTrendRecordsByProcessInstanceId
    intent: Delete all watchlist trends for a process
    question: How do I clear every watchlist trend tied to one process instance?
  - id: listProcessInstancesForTrend
    intent: Find processes that share a watchlist trend value
    question: Which processes triggered a watchlist alert for a given email?
  - id: getTrendRecord
    intent: Get one watchlist trend record
    question: What attributes does a single watchlist trend record have?
  - id: getTrendStatistics
    intent: Get watchlist trend statistics over time
    question: What does a watchlist trend look like as a time series?
  phrasing_ops: 6
  slug: daon-trends-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The User Appkey Management API from Daon — 27 operation(s) for user appkey management.
  name: Daon User Appkey Management API
  phrasing_intents:
  - id: deregisterUserAppkeyByUserId
    intent: Deregister one appkey by key ID
    question: How do I remove a single registered appkey from a device by its key ID?
  - id: deregisterUserAppkeys
    intent: Deregister appkeys by device ID
    question: How do I remove all appkeys a user registered on a specific device?
  - id: completeAppkeyAuthenticationWithSession
    intent: Complete an externally managed appkey auth
    question: How do I finish an appkey authentication when session management is external?
  - id: listUserAppkeys
    intent: List a user's registered appkeys
    question: Which appkeys has a user registered in my store?
  - id: createAppkeyAuthenticationForUserByExtId
    intent: Start an appkey auth for a user by external ID
    question: How do I start an appkey authentication for a user whose external ID I know?
  - id: createAppkeyAuthentication
    intent: Start an anonymous appkey auth
    question: Can I start an appkey authentication without knowing the user's internal ID?
  - id: getUserAppkeyRegistrationRecord
    intent: Get an appkey registration audit record
    question: Where can I see the registration audit trail for an appkey?
  - id: updateUserAppkeyPreferredDeviceByExtUserId
    intent: Set a preferred device for a user by external ID
    question: How do I make one device the preferred notification device for a user I know by external ID?
  phrasing_ops: 32
  slug: daon-user-appkey-management-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The User Biometric Management API from Daon — 29 operation(s) for user biometric management.
  name: Daon User Biometric Management API
  phrasing_intents:
  - id: listUserBiometricVersionsByExtUserId
    intent: List biometric versions by external user ID
    question: Which versions of a biometric type and subtype exist for a user with an external ID?
  - id: listUserBiometricsByExtUserId
    intent: List biometrics by external user ID
    question: What biometrics are stored for a user when I only have their external ID?
  - id: listUserBiometricVersions
    intent: List biometric versions for a user
    question: Can I see the different versions of one biometric type for a user?
  - id: continueAuthenticateVoice
    intent: Send more audio to a voice authentication session
    question: How do I send additional audio to a voice authentication session I started?
  - id: authenticateVoice
    intent: Start a voice authentication session
    question: How do I start a voice authentication session for a user?
  - id: deleteUserBiometricByExtId
    intent: Delete a biometric by external user ID
    question: How do I delete a biometric when I only know the user's external ID?
  - id: listUserBiometrics
    intent: List a user's biometrics
    question: What biometrics does a user have enrolled in an identity store?
  - id: addUserBiometric
    intent: Add or update a biometric by internal user ID
    question: How do I add a face or voice biometric for a user?
  phrasing_ops: 32
  slug: daon-user-biometric-management-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The User Management API from Daon — 11 operation(s) for user management.
  name: Daon User Management API
  phrasing_intents:
  - id: listUserAuthenticationsByExtId
    intent: List a user's authentications by external ID
    question: How do I see the authentication history of a user when I only know their external ID?
  - id: getUserAuthenticationPresentedData
    intent: Get presented data for an internal authentication
    question: What did the user present during a specific authentication, given the internal authentication ID?
  - id: listUsers
    intent: List users in an identity store
    question: How do I find a user in an identity store by their external ID?
  - id: createUser
    intent: Create a user in an identity store
    question: How do I add a new user to an identity store with a known external ID?
  - id: getUserAuthenticationPresentedDataByExtUserId
    intent: Get presented data for an authentication by external user ID
    question: What did a user present during one authentication, if I only know their external ID?
  - id: getUser
    intent: Get a user by internal ID
    question: How do I look up a user's profile using their internal user ID?
  - id: updateUser
    intent: Update a user by internal ID
    question: How do I change a user's email or status using their internal ID?
  - id: deleteUser
    intent: Delete a user by internal ID
    question: How do I delete a user from an identity store using their internal ID?
  phrasing_ops: 16
  slug: daon-user-management-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The User Passcode Management API from Daon — 16 operation(s) for user passcode management.
  name: Daon User Passcode Management API
  phrasing_intents:
  - id: completePasscodeRenewal
    intent: Complete a passcode renewal session
    question: How do I finish a passcode renewal session for a user?
  - id: completePasscodeRegistration
    intent: Complete a passcode registration session
    question: How do I finish a passcode registration session for a user?
  - id: createPasscodeRegistrationForUserByExtUserId
    intent: Start a passcode registration for a user by external ID
    question: How do I start a passcode registration for a user when I only have their external ID?
  - id: listUserPasscodesByExtUserId
    intent: List a user's passcodes by external ID
    question: Which passcodes are registered for a user when I only know their external ID?
  - id: createPasscodeAuthenticationForUserByExtUserId
    intent: Start a passcode login for a user by external ID
    question: Can a client start a passcode login for a user identified only by their external ID?
  - id: createPasscodeAuthenticationForUser
    intent: Start a passcode login for a user by internal ID
    question: Can a server start a passcode login for a user with my own internal user ID?
  - id: getUserPasscode
    intent: Get a passcode by internal user ID and passcode ID
    question: How do I fetch one passcode for a user when I know both IDs?
  - id: updateUserPasscode
    intent: Update a passcode's status or expiration by internal ID
    question: How do I change the status or expiration of a passcode by internal user ID?
  phrasing_ops: 21
  slug: daon-user-passcode-management-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The User Passkey Management API from Daon — 17 operation(s) for user passkey management.
  name: Daon User Passkey Management API
  phrasing_intents:
  - id: createPasskeyRegistrationForUserByExtId
    intent: Start passkey registration for a user by external ID
    question: How do I start a passkey registration for a user whose external ID I know?
  - id: completePasskeyRegistrationWithSessionId
    intent: Complete a passkey registration with an internal session ID
    question: How do I finish a passkey registration when the session was managed internally?
  - id: getUserPasskeyByExtUserId
    intent: Get a passkey for a user by external ID
    question: How do I retrieve a passkey for a user whose external ID I know?
  - id: deleteUserPasskeyByExtUserId
    intent: Delete a passkey for a user by external ID
    question: How do I delete a passkey for a user whose external ID I know?
  - id: getUserPasskeyRegistrationRecordByExtUserId
    intent: Get a passkey registration audit for a user by external ID
    question: How do I see the registration audit trail for a user's passkey?
  - id: getUserPasskey
    intent: Get a passkey by user's internal ID
    question: Can I fetch one registered passkey using the user's internal ID and the passkey ID?
  - id: updateUserPasskeyStatus
    intent: Update a passkey's status by internal user ID
    question: How do I disable or rename a passkey for a user identified by internal ID?
  - id: deleteUserPasskey
    intent: Delete a user's stored passkey
    question: Can I delete one stored passkey for a user?
  phrasing_ops: 20
  slug: daon-user-passkey-management-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The User Push Notification Management API from Daon — 6 operation(s) for user push notification management.
  name: Daon User Push Notification Management API
  phrasing_intents:
  - id: sendPushNotification
    intent: Send a push notification to a user
    question: How do I send a push notification to a user's registered devices?
  - id: sendPushNotificationByExtUserId
    intent: Send a push notification to a user
    question: How do I push a TrustX or generic notification to a user's registered devices?
  - id: listUserPushNotifications
    intent: List a user's active push notifications
    question: Which push notifications are still active for a user?
  - id: getUserPushNotificationRecordByExtUserID
    intent: Get a push notification record by external user ID
    question: How do I look up one push notification record for a user when I only have their external ID?
  - id: listUserPushNotificationsByExtUserId
    intent: List a user's push notifications by external user ID
    question: Can I list a user's push notifications using their external ID?
  - id: getUserPushNotificationRecord
    intent: Get a push notification record for a user
    question: What did a push notification sent to a user contain, and was it received?
  phrasing_ops: 6
  slug: daon-user-push-notification-management-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The User TOTP Management API from Daon — 12 operation(s) for user totp management.
  name: Daon User TOTP Management API
  phrasing_intents:
  - id: getUserTOTPByExtUserId
    intent: Get a TOTP for a user by external ID
    question: How do I look up a TOTP record for a user when I only have their external ID?
  - id: updateUserTOTPStatusByExtUserId
    intent: Set the status of a TOTP by external ID
    question: How do I activate or deactivate a TOTP when I know the user's external ID?
  - id: deleteUserTOTPByExtUserId
    intent: Delete a TOTP by external user ID
    question: How do I remove a TOTP from a user when I only have their external ID?
  - id: getTOTPForUser
    intent: Get a TOTP registration for a user by internal ID
    question: How do I get the TOTP registration details for a user when I have their internal ID?
  - id: createTOTPRegistrationForUser
    intent: Start a TOTP registration for a user by internal ID
    question: How do I generate a TOTP QR code for an existing user with an internal ID?
  - id: authenticateWithTOTPForUser
    intent: Authenticate a user with a TOTP code by internal ID
    question: How do I verify a TOTP code for a user when I have their internal ID?
  - id: authenticateWithTOTPForUserByExtUserId
    intent: Authenticate a user against a TOTP policy by external ID
    question: How does a user sign in with their authenticator code?
  - id: deregisterTOTPForUser
    intent: Deregister a TOTP for a user by internal ID
    question: How do I remove a TOTP from a user when I have their internal ID?
  phrasing_ops: 18
  slug: daon-user-totp-management-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The userdata-controller API from Daon — 4 operation(s) for userdata-controller.
  name: Daon Userdata Controller API
  phrasing_intents:
  - id: getChecksByKey
    intent: Get checks for a process instance
    question: What checks were run on a particular process instance?
  - id: getProcessInstanceImages
    intent: Get base64 images from a process instance
    question: How do I get a base64-encoded document or face image from a process instance?
  - id: getProcessInstanceUserData
    intent: Get a process instance's user data
    question: What user data was collected in a process instance?
  - id: getProcessInstanceUserDataArchive
    intent: Download a PII summary archive for a process instance
    question: How do I download a summary archive of a process instance that includes PII?
  phrasing_ops: 4
  slug: daon-userdata-controller-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Watchlist Entry V2 API from Daon — 2 operation(s) for watchlist entry v2.
  name: Daon Watchlist Entry V2 API
  phrasing_intents:
  - id: getWatchlistEntry
    intent: Get a watchlist entry
    question: How do I look up one entry on a watchlist?
  - id: deleteWatchlistEntry
    intent: Delete a watchlist entry
    question: How do I permanently remove an entry from a watchlist?
  - id: listWatchlistEntries
    intent: List entries on a watchlist
    question: Which entries are on a watchlist?
  - id: createWatchlistEntry
    intent: Add an entry to a watchlist
    question: How do I add a phone number to a watchlist?
  phrasing_ops: 4
  slug: daon-watchlist-entry-v2-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Watchlist Management (Deprecated) API from Daon — 2 operation(s) for watchlist management (deprecated).
  name: Daon Watchlist Management (Deprecated) API
  phrasing_intents:
  - id: listWatchLists
    intent: List face watchlists (deprecated)
    question: Which face watchlists exist in the deprecated facewatchlists endpoint?
  - id: createWatchlist
    intent: Create a face watchlist (deprecated)
    question: How do I create a face watchlist with the deprecated endpoint?
  - id: getWatchlist
    intent: Get a face watchlist (deprecated)
    question: What details are stored on one face watchlist?
  - id: updateWatchlist
    intent: Update a face watchlist (deprecated)
    question: Can I rename or deactivate an existing face watchlist?
  - id: deleteWatchlist
    intent: Delete a face watchlist (deprecated)
    question: How do I delete a face watchlist?
  phrasing_ops: 5
  slug: daon-watchlist-management-deprecated-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Watchlist Member Management (Deprecated) API from Daon — 3 operation(s) for watchlist member management (deprecated).
  name: Daon Watchlist Member Management (Deprecated) API
  phrasing_intents:
  - id: listWatchlistMembers
    intent: List members of a face watchlist (deprecated)
    question: How do I list the people on a face watchlist with the older API?
  - id: createWatchlistMember
    intent: Add a person to a face watchlist (deprecated)
    question: How do I add a person to a face watchlist with the older API?
  - id: getWatchlistMember
    intent: Get a face watchlist member (deprecated)
    question: How do I look up one person on a face watchlist with the older API?
  - id: deleteWatchlistMember
    intent: Remove a person from a face watchlist (deprecated)
    question: How do I remove someone from a face watchlist with the older API?
  - id: getWatchlistMemberImage
    intent: Get a face watchlist member's image (deprecated)
    question: How do I download the face image of a watchlist member with the older API?
  phrasing_ops: 5
  slug: daon-watchlist-member-management-deprecated-api
- baseURL: https://{tenantId}.fir.trustx.com
  baseurl_source: declared
  description: The Watchlist V2 API from Daon — 6 operation(s) for watchlist v2.
  name: Daon Watchlist V2 API
  phrasing_intents:
  - id: getWatchlistV2
    intent: Get a watchlist by ID
    question: How many entries does a particular watchlist contain?
  - id: updateWatchlistV2
    intent: Rename or change a watchlist
    question: Can I rename a watchlist?
  - id: deleteWatchlistV2
    intent: Delete a watchlist and its entries
    question: Can I permanently delete a watchlist and all its entries?
  - id: getLargestWatchlists
    intent: List the largest watchlists
    question: Which watchlists are the biggest by entry count?
  - id: getWatchlistUsage
    intent: Get a watchlist's entry usage
    question: How many entries does a watchlist hold, and how many remain?
  - id: listWatchlistsV2
    intent: List watchlists
    question: Which watchlists exist in my tenant?
  - id: createWatchlistV2
    intent: Create a watchlist
    question: How do I create a watchlist for face matches or IP addresses?
  - id: getWatchlistV2Usage
    intent: Get total watchlist usage statistics
    question: How many watchlists do I have, and how many entries can I still add?
  phrasing_ops: 9
  slug: daon-watchlist-v2-api
artifact_total: 117
common:
- group: other
  href: https://artifacts.apis.io/daon/capabilities/daon-capability-edges.yml
  title: Daon Business Capability Map
  type: CapabilityMap
  url: capabilities/daon-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/daon/well-known/daon-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/daon-status-security.txt
- group: agent
  href: https://artifacts.apis.io/daon/agentic-access/daon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/daon-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/daon/rate-limits/daon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/daon-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/daon/rules/daon-rules.yml
  title: ''
  type: Spectral
  url: rules/daon-rules.yml
- group: design
  href: https://artifacts.apis.io/daon/json-ld/daon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/daon-context.jsonld
- group: design
  href: https://artifacts.apis.io/daon/vocabulary/daon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/daon-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/daon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/daon/data-model/daon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/daon-data-model.yml
- group: design
  href: https://artifacts.apis.io/daon/components/daon-components.yml
  title: ''
  type: Components
  url: components/daon-components.yml
- group: operate
  href: https://artifacts.apis.io/daon/changelog/daon-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/daon-changelog.yml
- group: design
  href: https://artifacts.apis.io/daon/conventions/daon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/daon-conventions.yml
- group: start
  href: https://artifacts.apis.io/daon/sandbox/daon-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/daon-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.daon.com/
- group: operate
  href: https://artifacts.apis.io/daon/lifecycle/daon-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/daon-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/daon/lifecycle/daon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/daon-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/daon/errors/daon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/daon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/daon/conformance/daon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/daon-conformance.yml
- group: other
  href: https://artifacts.apis.io/daon/overlays/daon-trustx-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/daon-trustx-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/daon/llms/daon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/daon-llms.txt
- group: agent
  href: https://artifacts.apis.io/daon/well-known/daon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/daon-well-known.yml
- group: other
  href: https://artifacts.apis.io/daon/hosts/daon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/daon-hosts.yml
- group: build
  href: https://artifacts.apis.io/daon/integrations/daon-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/daon-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/daon/vendors/daon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/daon-vendors.yml
- group: build
  href: https://artifacts.apis.io/daon/packages/daon-packages.yml
  title: ''
  type: SDKs
  url: packages/daon-packages.yml
- group: build
  href: https://artifacts.apis.io/daon/packages/daon-packages.yml
  title: ''
  type: Packages
  url: packages/daon-packages.yml
- group: auth
  href: https://artifacts.apis.io/daon/authentication/daon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/daon-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.daon.com/
- group: auth
  href: https://artifacts.apis.io/daon/security/daon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/daon-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/daon/security/daon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daon-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.daon.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trustx.com/trust
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trustx.com/trustx-api-reference
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.trustx.com/trust/api-changelog
- group: operate
  title: ''
  type: Support
  url: https://www.daon.com/customer-support/
- group: operate
  title: ''
  type: Contact
  url: https://www.daon.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.daon.com/type/article/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.daon.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/daoninc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/daon/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.daon.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.daon.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/daon/terms/daon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/daon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/daon/privacy/daon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/daon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/daon/eligibility/daon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/daon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/daon/ai-preferences/daon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/daon-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/daon/data-license/daon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/daon-data-license.yml
created: '2026-10-18'
description: Daon, which calls itself the Digital Identity Trust Company, enables organizations worldwide to proof, verify, authenticate and secure identities across the customer lifecycle. Its product suite includes the IdentityX hosted platform and the TrustX SaaS identity verification and orchestration platform, plus xAuth multi-factor authentication, xProof identity verification (IDV), xFace facial authentication, xVoice voice authentication and xDeTECH synthetic/deepfake detection. Developers integrate through the TrustX REST API documented at docs.trustx.com and through mobile SDKs (face, FIDO, NFC) published in the daoninc GitHub organization.
image: https://www.daon.com/wp-content/uploads/2024/06/DaonWebDefault.webp
json_schemas:
- name: AbstractTrendRecordDto
  property_count: 9
  slug: daon-abstract-trend-record-dto
- name: ApiKey
  property_count: 14
  slug: daon-api-key
- name: ArchiveInflightResponse
  property_count: 3
  slug: daon-archive-inflight-response
- name: ArchivePolicyResponse
  property_count: 15
  slug: daon-archive-policy-response
- name: ArchivePolicyUsageResponse
  property_count: 3
  slug: daon-archive-policy-usage-response
- name: ArchiveProcessInstancesRequest
  property_count: 4
  slug: daon-archive-process-instances-request
- name: ArchiveProcessInstancesResponse
  property_count: 4
  slug: daon-archive-process-instances-response
- name: AuditMessageQueryRequestDto
  property_count: 9
  slug: daon-audit-message-query-request-dto
- name: AuditMessageQueryResponseDto
  property_count: 2
  slug: daon-audit-message-query-response-dto
- name: CloudSecret
  property_count: 10
  slug: daon-cloud-secret
- name: CompletePasscodeAuthenticationResponse
  property_count: 2
  slug: daon-complete-passcode-authentication-response
- name: CompletePasscodeRenewalResponse
  property_count: 2
  slug: daon-complete-passcode-renewal-response
- name: CreateArchivePolicyRequest
  property_count: 8
  slug: daon-create-archive-policy-request
- name: CreateCustomPageRequestDto
  property_count: 4
  slug: daon-create-custom-page-request-dto
- name: CustomPageCreateResponseDto
  property_count: 7
  slug: daon-custom-page-create-response-dto
- name: CustomPageDetailsDto
  property_count: 14
  slug: daon-custom-page-details-dto
- name: CustomPageDto
  property_count: 12
  slug: daon-custom-page-dto
- name: CustomPagePreviewCreateResponseDto
  property_count: 3
  slug: daon-custom-page-preview-create-response-dto
- name: DocumentNumberTrendRecordDto
  property_count: 10
  slug: daon-document-number-trend-record-dto
- name: EmailTrendRecordDto
  property_count: 10
  slug: daon-email-trend-record-dto
- name: JWTTokenResponse
  property_count: 2
  slug: daon-jwttoken-response
- name: PageApiKey
  property_count: 11
  slug: daon-page-api-key
- name: PageCloudSecretDto
  property_count: 11
  slug: daon-page-cloud-secret-dto
- name: PageCustomPageDto
  property_count: 11
  slug: daon-page-custom-page-dto
- name: PageProcessDefinition
  property_count: 11
  slug: daon-page-process-definition
- name: PageProcessInstance
  property_count: 11
  slug: daon-page-process-instance
- name: PageProcessManageProcessInstanceSearchResultDto
  property_count: 11
  slug: daon-page-process-manage-process-instance-search-result-dto
- name: PageProcessTokenLight
  property_count: 11
  slug: daon-page-process-token-light
- name: Page
  property_count: 11
  slug: daon-page
- name: PasscodePolicy
  property_count: 20
  slug: daon-passcode-policy
- name: PhoneNumberTrendRecordDto
  property_count: 11
  slug: daon-phone-number-trend-record-dto
- name: ProcessArchiveQueryRequestDto
  property_count: 29
  slug: daon-process-archive-query-request-dto
- name: ProcessArchiveQueryResponseDto
  property_count: 2
  slug: daon-process-archive-query-response-dto
- name: ProcessDefinitionTagCreateListDto
  property_count: 1
  slug: daon-process-definition-tag-create-list-dto
- name: ProcessDefinitionTagListDto
  property_count: 1
  slug: daon-process-definition-tag-list-dto
- name: ProcessInstanceArchiveStatusResponse
  property_count: 2
  slug: daon-process-instance-archive-status-response
- name: ProcessInstanceDetailsDto
  property_count: 23
  slug: daon-process-instance-details-dto
- name: ProcessInstanceFraudStateResponse
  property_count: 4
  slug: daon-process-instance-fraud-state-response
- name: ProcessInstanceFullDetailsDto
  property_count: 30
  slug: daon-process-instance-full-details-dto
- name: ProcessManageProcessInstanceSearchResultDto
  property_count: 18
  slug: daon-process-manage-process-instance-search-result-dto
- name: ProcessTokenDto
  property_count: 22
  slug: daon-process-token-dto
- name: ProcessToken
  property_count: 24
  slug: daon-process-token
- name: PushNotificationRecord
  property_count: 18
  slug: daon-push-notification-record
- name: PushNotificationSummary
  property_count: 13
  slug: daon-push-notification-summary
- name: RotateRequest
  property_count: 3
  slug: daon-rotate-request
- name: SendPushNotificationRequest
  property_count: 5
  slug: daon-send-push-notification-request
- name: SendPushNotificationResponse
  property_count: 1
  slug: daon-send-push-notification-response
- name: ShortOIDCSession
  property_count: 11
  slug: daon-short-oidcsession
- name: StartPasscodeAuthenticationResponse
  property_count: 2
  slug: daon-start-passcode-authentication-response
- name: StartPasscodeRegistrationResponse
  property_count: 3
  slug: daon-start-passcode-registration-response
- name: StartPasscodeRenewalResponse
  property_count: 3
  slug: daon-start-passcode-renewal-response
- name: StartTOTPRegRequest
  property_count: 1
  slug: daon-start-totpreg-request
- name: StartTOTPRegistrationResponse
  property_count: 4
  slug: daon-start-totpregistration-response
- name: StoreEventQueryRequest
  property_count: 30
  slug: daon-store-event-query-request
- name: TenantKey
  property_count: 9
  slug: daon-tenant-key
- name: TOTPValidationRequest
  property_count: 2
  slug: daon-totpvalidation-request
- name: TOTPValidationResult
  property_count: 2
  slug: daon-totpvalidation-result
- name: TrendProcessInstancesResponseDto
  property_count: 5
  slug: daon-trend-process-instances-response-dto
- name: TrendStatisticsResponseDto
  property_count: 9
  slug: daon-trend-statistics-response-dto
- name: UpdateTOTPStatusRequest
  property_count: 1
  slug: daon-update-totpstatus-request
- name: UserAppkey
  property_count: 22
  slug: daon-user-appkey
- name: UserDataResponse
  property_count: 15
  slug: daon-user-data-response
- name: UserPasscode
  property_count: 13
  slug: daon-user-passcode
- name: UserPasskey
  property_count: 29
  slug: daon-user-passkey
- name: User
  property_count: 19
  slug: daon-user
- name: UserTOTP
  property_count: 16
  slug: daon-user-totp
jsonld:
- class_count: 120
  name: Daon Context
  property_count: 318
  slug: daon-context
layout: provider
modified: '2026-10-18'
name: Daon
nav: Providers
network: true
overview: 'Daon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Admin Sessions API, API Keys API, Archive Policies API, and 31 more. Tagged areas include Company, Digital Identity, Identity Verification, Authentication, and Biometrics.


  The Daon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Daon''s developer surface includes changelog, sandbox, authentication, documentation, API reference, support, engineering blog, and 40 more developer resources.'
plans:
- name: Daon Plans Pricing
  plan_count: 0
  slug: daon-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Daon Rate Limits
  slug: daon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Daon API Rules
  rule_count: 74
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 15
  slug: daon-rules
score:
  band: strong
  composite: 63.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 17.9
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 59.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.64
  coverage:
    artifact_dirs: 44
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 79.9
    developer_ergonomics: 50.6
    discoverability: 83.9
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 34
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/daon/daon-2026-11-03T130048.png
security:
- kind: authentication
  name: Daon Authentication
  slug: daon-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Daon Domain Security
  slug: daon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Daon Trust Center
  slug: daon-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, GDPR, CSA STAR
skill_count: 9
skills:
- name: daon-api-process-instance
  slug: daon-api-process-instance
  url: https://artifacts.apis.io/daon/skills/daon-api-process-instance.md
- name: daon-archive-and-audit-search
  slug: daon-archive-and-audit-search
  url: https://artifacts.apis.io/daon/skills/daon-archive-and-audit-search.md
- name: daon-create-and-manage-identity-store
  slug: daon-create-and-manage-identity-store
  url: https://artifacts.apis.io/daon/skills/daon-create-and-manage-identity-store.md
- name: daon-create-and-manage-process-instances
  slug: daon-create-and-manage-process-instances
  url: https://artifacts.apis.io/daon/skills/daon-create-and-manage-process-instances.md
- name: daon-create-and-manage-user
  slug: daon-create-and-manage-user
  url: https://artifacts.apis.io/daon/skills/daon-create-and-manage-user.md
- name: daon-passkey-registration
  slug: daon-passkey-registration
  url: https://artifacts.apis.io/daon/skills/daon-passkey-registration.md
- name: daon-process-instance
  slug: daon-process-instance
  url: https://artifacts.apis.io/daon/skills/daon-process-instance.md
- name: daon-process-token-onboarding
  slug: daon-process-token-onboarding
  url: https://artifacts.apis.io/daon/skills/daon-process-token-onboarding.md
- name: daon-watchlist-screening
  slug: daon-watchlist-screening
  url: https://artifacts.apis.io/daon/skills/daon-watchlist-screening.md
slug: daon
tags:
- Company
- Digital Identity
- Identity Verification
- Authentication
- Biometrics
- Fraud Prevention
- Multi-Factor Authentication
- FIDO
website: https://www.daon.com/
---
