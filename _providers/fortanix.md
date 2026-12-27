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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 175
  human_in_the_loop: 10
  name: Fortanix Agentic Access
  operation_count: 316
  slug: fortanix-agentic-access
  summary_line: 316 operations · 175 acting · 10 human-in-the-loop
api_count: 3
apis:
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: 'REST API for the Fortanix Confidential Computing Manager (CCM) backend: compute-node and application enrollment, enclave image build and conversion, attestation, certificate issuance, container regist'
  name: Fortanix Confidential Computing Manager REST API
  slug: ccm
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Account_extensions API from Fortanix — 1 operation(s) for account_extensions.
  name: Fortanix Account Extensions API
  phrasing_intents:
  - id: CreateAccountExtension
    intent: Create an account extension
    question: How do I create an account extension with a custom metadata policy?
  - id: GetAccountExtension
    intent: Get an account extension
    question: What cryptographic and key policies are set on an account extension?
  - id: UpdateAccountExtension
    intent: Update an account extension
    question: Can I change the cryptographic policy on an existing account extension?
  phrasing_ops: 3
  slug: fortanix-account-extensions-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Accounts API from Fortanix — 9 operation(s) for accounts.
  name: Fortanix Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List accounts in the current user's scope
    question: Which accounts can the current user see?
  - id: createAccount
    intent: Create an account
    question: How do I create a new account with the API?
  - id: getAccount
    intent: Look up an account by ID
    question: How do I look up one account by its ID?
  - id: deleteAccount
    intent: Delete an account
    question: How do I delete an account?
  - id: updateAccount
    intent: Update an account's properties
    question: Can I change an account's properties?
  - id: AccountUsage
    intent: Get usage for an account
    question: How much has an account used of its quota?
  - id: CreateAccount
    intent: Create an account through the sys endpoint
    question: How do I create an account using the sys API?
  - id: ListAccounts
    intent: List accounts the user has access to
    question: Which accounts does the current user have access to?
  phrasing_ops: 18
  slug: fortanix-accounts-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Admin API from Fortanix — 1 operation(s) for admin.
  name: Fortanix Admin API
  phrasing_intents:
  - id: sysadminUpdateClusterConfig
    intent: Modify the cluster configuration
    question: How do I change the cluster-wide configuration?
  - id: sysadminGetClusterConfigure
    intent: Get the cluster configuration
    question: What cluster-wide configuration is currently set?
  phrasing_ops: 2
  slug: fortanix-admin-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The App API from Fortanix — 5 operation(s) for app.
  name: Fortanix App API
  phrasing_intents:
  - id: getAllApps
    intent: List applications with status
    question: Which applications are enrolled in Confidential Computing Manager?
  - id: addApplication
    intent: Enroll an application
    question: How do I enroll a new application?
  - id: getApp
    intent: Get an application's details
    question: What status does a particular application have?
  - id: updateApp
    intent: Update an application's details
    question: Can I change an application's status?
  - id: deleteApp
    intent: Delete an application
    question: How do I remove an application?
  - id: getAppNodeCertificateDetails
    intent: Get an app's certificate details for a node
    question: What certificate details does an app have on a compute node?
  - id: getAppCertificate
    intent: Get an attested app's certificate
    question: Where do I get the attested certificate for an app on a node?
  - id: getAppsUniqueLabels
    intent: Count unique labels across apps
    question: Which labels are used across my applications, and how many apps use each?
  phrasing_ops: 8
  slug: fortanix-app-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The ApplicationConfig API from Fortanix — 4 operation(s) for applicationconfig.
  name: Fortanix Application Config API
  phrasing_intents:
  - id: getAllApplicationConfigs
    intent: List application configurations
    question: Which application configurations have I access to?
  - id: createApplicationConfig
    intent: Create an application configuration
    question: How do I add a new application configuration?
  - id: getRuntimeApplicationConfig
    intent: Get the current app config from a certificate
    question: What application configuration does my certificate authenticate me to?
  - id: getSpecificRuntimeApplicationConfig
    intent: Get a runtime app config by ID
    question: How do I fetch one runtime application configuration by its ID?
  - id: getApplicationConfig
    intent: Get an application configuration
    question: How do I view the details of one application configuration?
  - id: deleteApplicationConfig
    intent: Delete an application configuration
    question: How do I remove an application configuration?
  - id: updateApplicationConfig
    intent: Update an application configuration
    question: How do I change the details of an application configuration?
  phrasing_ops: 7
  slug: fortanix-applicationconfig-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Approval_requests API from Fortanix — 6 operation(s) for approval_requests.
  name: Fortanix Approval Requests API
  phrasing_intents:
  - id: ApproveRequest
    intent: Approve an approval request (v1)
    question: How do I approve a pending approval request through the v1 API?
  - id: CreateApprovalRequest
    intent: Create an approval request (v1)
    question: How do I create a new approval request through the v1 API?
  - id: ListApprovalRequests
    intent: List approval requests (v1)
    question: Which approval requests are pending for me in the v1 API?
  - id: DeleteApprovalRequest
    intent: Delete an approval request (v1)
    question: How do I delete an approval request through the v1 API?
  - id: GetApprovalRequest
    intent: Lookup an approval request (v1)
    question: What is the status of a specific approval request in the v1 API?
  - id: DenyRequest
    intent: Deny an approval request (v1)
    question: How do I deny a pending approval request in the v1 API?
  - id: GetApprovalRequestResult
    intent: Get the result of an approval request (v1)
    question: Did a particular approval request go through or fail?
  - id: MfaChallenge
    intent: Create a 2FA challenge for an approval request
    question: How do I generate a U2F or FIDO2 challenge for an approval request?
  phrasing_ops: 15
  slug: fortanix-approval-requests-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Apps API from Fortanix — 7 operation(s) for apps.
  name: Fortanix Apps API
  phrasing_intents:
  - id: AddGroupMembership
    intent: Assign an app to a new group
    question: How do I give an application access to a new group?
  - id: GetAllGroupMemberships
    intent: List all groups an app belongs to
    question: Which groups is a given application a member of?
  - id: CreateApp
    intent: Create an application
    question: How do I create a new application with a name and description?
  - id: ListApps
    intent: List all accessible applications
    question: What applications can I access?
  - id: DeleteApp
    intent: Delete an application
    question: How do I delete an application?
  - id: GetApp
    intent: Look up an application
    question: What are the details of a specific application?
  - id: UpdateApp
    intent: Update an application's settings
    question: How do I rename an existing application?
  - id: DeleteGroupMembership
    intent: Remove an app from a group
    question: How do I take an application out of a group?
  phrasing_ops: 13
  slug: fortanix-apps-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Auth API from Fortanix — 5 operation(s) for auth.
  name: Fortanix Auth API
  phrasing_intents:
  - id: authenticateUser
    intent: Log in to Confidential Computing Manager
    question: How do I log in to Confidential Computing Manager with my credentials?
  - id: discover
    intent: Find supported login methods for a user
    question: Which authentication methods does a user have available?
  - id: refresh
    intent: Extend an existing session
    question: How do I keep my session alive by refreshing it?
  - id: terminate
    intent: End an authenticated session
    question: How do I log myself out of Confidential Computing Manager?
  - id: selectAccountBodrum
    intent: Switch to a different account
    question: How do I switch to a different account after logging in?
  phrasing_ops: 5
  slug: fortanix-auth-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding creating or ending a session.
  name: Fortanix Authentication API
  phrasing_intents:
  - id: OauthToken
    intent: Get an OAuth 2.0 token for the API
    question: How do I get an API token using the client credentials flow?
  - id: Terminate
    intent: End the current session
    question: How do I log out of the current session?
  phrasing_ops: 2
  slug: fortanix-authentication-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Batch API from Fortanix — 1 operation(s) for batch.
  name: Fortanix Batch API
  phrasing_intents:
  - id: Batch
    intent: Send a batch of operations
    question: How do I run several quorum approval operations in one request?
  phrasing_ops: 1
  slug: fortanix-batch-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Build API from Fortanix — 5 operation(s) for build.
  name: Fortanix Build API
  phrasing_intents:
  - id: getAllBuilds
    intent: List app builds
    question: Which app builds have been created in Confidential Computing Manager?
  - id: createBuild
    intent: Create an app build
    question: How do I create a new app build from a Docker image?
  - id: getBuild
    intent: Get an app build
    question: What are the details of a specific app build?
  - id: deleteBuild
    intent: Delete an app build
    question: How do I delete an app build I no longer need?
  - id: updateBuild
    intent: Update an app build
    question: Can I change the details of an existing app build?
  - id: getBuildDeployments
    intent: List deployments of an app build
    question: Which compute nodes has a particular app build been deployed to?
  - id: convertAppBuildNitroEnclaves
    intent: Convert a Docker image to Nitro enclaves
    question: How do I convert a Docker image into a Nitro enclaves image?
  - id: convertAppBuildAci
    intent: Analyze a Docker image for Confidential ACI
    question: Can Confidential Computing Manager analyze a Docker image and generate Confidential ACI templates?
  phrasing_ops: 8
  slug: fortanix-build-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Certificate API from Fortanix — 1 operation(s) for certificate.
  name: Fortanix Certificate API
  phrasing_intents:
  - id: getCertificate
    intent: Get an issued certificate
    question: How do I fetch the certificate that was issued to a compute node?
  phrasing_ops: 1
  slug: fortanix-certificate-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Credentials API from Fortanix — 3 operation(s) for credentials.
  name: Fortanix Credentials API
  phrasing_intents:
  - id: CreateCredential
    intent: Create an integration credential
    question: How do I add a new credential for an integration?
  - id: GetAllCredentials
    intent: List integration credentials
    question: Which integration credentials do I have access to?
  - id: DeleteCredential
    intent: Delete an integration credential
    question: How do I remove a credential I no longer use?
  - id: GetCredential
    intent: Get an integration credential
    question: What are the details of one credential?
  - id: UpdateCredential
    intent: Update an integration credential
    question: Can I rename an existing credential?
  - id: RotateCredential
    intent: Rotate an integration credential
    question: How do I rotate a credential's secret without deleting it?
  phrasing_ops: 6
  slug: fortanix-credentials-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Crypto API from Fortanix — 24 operation(s) for crypto.
  name: Fortanix Crypto API
  phrasing_intents:
  - id: Agree
    intent: Agree on a key from a public and private key
    question: How do I derive shared secret key material from my private key and a peer's public key?
  - id: BatchDecrypt
    intent: Decrypt several ciphertexts in one request
    question: Can I decrypt many encrypted values in a single request?
  - id: BatchEncrypt
    intent: Encrypt several plaintexts in one request
    question: Can I encrypt many plaintexts in a single request?
  - id: BatchSign
    intent: Sign several messages with one private key
    question: Can I sign many messages with one private key in a single request?
  - id: BatchVerify
    intent: Verify several signatures in one request
    question: Can I verify many signatures against one public key in a single request?
  - id: CreateDigest
    intent: Compute a hash of data
    question: How do I compute a SHA-256 digest of some data?
  - id: Decapsulate
    intent: Decrypt an encapsulated key to get a symmetric key
    question: How do I unwrap a symmetric key from an encapsulated blob?
  - id: Decrypt
    intent: Decrypt data with a key
    question: How do I decrypt a ciphertext with a symmetric key?
  phrasing_ops: 24
  slug: fortanix-crypto-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Dataset API from Fortanix — 2 operation(s) for dataset.
  name: Fortanix Dataset API
  phrasing_intents:
  - id: getAllDatasets
    intent: List datasets
    question: Which datasets does my user have access to?
  - id: createDataset
    intent: Create a dataset
    question: How do I create a new dataset?
  - id: getDataset
    intent: Get a dataset's details
    question: What are the details of a specific dataset?
  - id: deleteDataset
    intent: Delete a dataset
    question: How do I delete a dataset?
  - id: updateDataset
    intent: Update a dataset
    question: Can I rename or relabel an existing dataset?
  phrasing_ops: 5
  slug: fortanix-dataset-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining the reports related to AWS.
  name: Fortanix Discovery Aws Reports API
  phrasing_intents:
  - id: GetScannedAwsAccounts
    intent: List AWS accounts scanned in a discovery scan
    question: Which AWS accounts were scanned in a discovery scan?
  - id: GetAwsScanAssessmentReport
    intent: Get the AWS discovery assessment report
    question: What does the assessment report say about my AWS discovery scan?
  - id: GetAwsScanKeyUsageReport
    intent: Get the AWS key usage report
    question: Which AWS keys were used in a discovery scan?
  - id: GetAwsScanSummaryReport
    intent: Get the AWS discovery summary report
    question: What is the summary of an AWS discovery scan?
  phrasing_ops: 4
  slug: fortanix-discoveryawsreports-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining the reports related to Azure.
  name: Fortanix Discovery Azure Reports API
  phrasing_intents:
  - id: GetAzureScanAssessmentReport
    intent: Get the Azure assessment report for a discovery scan
    question: What does the Azure assessment report say about my discovered resources?
  - id: GetAzureScanKeyUsageReport
    intent: Get the Azure key usage report for a discovery scan
    question: Which Azure keys were used in a discovery scan?
  - id: GetScannedAzureSubscriptions
    intent: List Azure subscriptions scanned in a discovery scan
    question: Which Azure subscriptions did a discovery scan cover?
  - id: GetAzureScanSummaryReport
    intent: Get the summary report for an Azure discovery scan
    question: What does the summary report say about an Azure discovery scan?
  phrasing_ops: 4
  slug: fortanix-discoveryazurereports-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining details about the connection.
  name: Fortanix Discovery Connection API
  phrasing_intents:
  - id: GetAllConnections
    intent: List discovery connections
    question: Which connections are configured for discovery?
  - id: GetConnection
    intent: Get a discovery connection
    question: How do I view one discovery connection?
  phrasing_ops: 2
  slug: fortanix-discoveryconnection-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining the reports related to DSM.
  name: Fortanix Discovery Dsm Reports API
  phrasing_intents:
  - id: GetDsmScanSummaryReport
    intent: Get a DSM summary report for a discovery scan
    question: Can I get a DSM summary report for a discovery scan?
  phrasing_ops: 1
  slug: fortanix-discoverydsmreports-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining the details about the inventory objects.
  name: Fortanix Discovery Inventory API
  phrasing_intents:
  - id: GetInventoryObjects
    intent: List discovered inventory objects
    question: Which databases and servers has Discovery Inventory found?
  - id: GetInventoryObject
    intent: Get one discovered inventory object
    question: What does Discovery Inventory know about a specific discovered object?
  phrasing_ops: 2
  slug: fortanix-discoveryinventory-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining the reports related to On-Prem infrastructure.
  name: Fortanix Discovery On Prem Reports API
  phrasing_intents:
  - id: GetOnpremDatabaseScanAssessmentReport
    intent: Get the assessment of an on-prem database scan
    question: What did the on-prem database discovery scan find?
  - id: GetOnPremFsScanAssessmentReport
    intent: Get the assessment of an on-prem filesystem scan
    question: What did the on-prem filesystem discovery scan find?
  - id: GetOnpremSourceCodeScanAssessmentReport
    intent: Get the assessment of an on-prem source code scan
    question: What did the on-prem source code discovery scan find?
  - id: GetOnpremDatabaseScanSummaryReport
    intent: Get the summary of an on-prem database scan
    question: What is the summary of an on-prem database discovery scan?
  - id: GetOnpremDiscoveryScanSummaryReport
    intent: Get an on-prem discovery assessment summary report
    question: How do I get the assessment summary report for an on-prem discovery scan?
  - id: GetOnPremFsScanSummaryReport
    intent: Get an on-prem filesystem summary report
    question: Where do I get the on-prem filesystem summary report for a scan?
  - id: GetOnpremSourceCodeScanSummaryReport
    intent: Get the summary of an on-prem source code scan
    question: What is the summary of an on-prem source code discovery scan?
  phrasing_ops: 7
  slug: fortanix-discoveryonpremreports-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining details about the policies.
  name: Fortanix Discovery Policies API
  phrasing_intents:
  - id: GetAllPolicies
    intent: List discovery policies
    question: Which discovery policies are configured in Armor?
  - id: GetPolicy
    intent: Get a discovery policy
    question: What does one discovery policy contain?
  phrasing_ops: 2
  slug: fortanix-discoverypolicies-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining the PQC reports.
  name: Fortanix Discovery Pqc Reports API
  phrasing_intents:
  - id: GetPqcReportConnections
    intent: List connections for a PQC report
    question: Which connections have been scanned for post-quantum cryptography readiness?
  - id: GetCumulativePqcReport
    intent: Get the cumulative PQC report
    question: What is the overall post-quantum readiness of my connections?
  - id: GetPqcReportServices
    intent: List services for a PQC report
    question: Which services are included in the PQC report?
  - id: GetPqcReport
    intent: Get the PQC report for one connection
    question: What post-quantum readiness does a single connection have?
  phrasing_ops: 4
  slug: fortanix-discoverypqcreports-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining details about the scans.
  name: Fortanix Discovery Scan API
  phrasing_intents:
  - id: GetAllScans
    intent: List discovery scans
    question: Which discovery scans have been run?
  - id: GetScan
    intent: Get a discovery scan
    question: How do I view one discovery scan?
  phrasing_ops: 2
  slug: fortanix-discoveryscan-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining the details about the inventory objects associated to a scan.
  name: Fortanix Discovery Scan Inventory API
  phrasing_intents:
  - id: GetScanInventoryObjects
    intent: List inventory objects of a discovery scan
    question: Which inventory objects did a discovery scan find?
  - id: GetScanInventoryObject
    intent: Get one inventory object from a discovery scan
    question: What details are stored for one object found by a discovery scan?
  phrasing_ops: 2
  slug: fortanix-discoveryscaninventory-api
- baseURL: https://api.armor.fortanix.com
  baseurl_source: declared
  description: APIs regarding obtaining the reports for Services.
  name: Fortanix Discovery Services Reports API
  phrasing_intents:
  - id: GetAwsServicesReportGroupedByAccounts
    intent: Report AWS services grouped by account
    question: Which AWS services were found in each account from a discovery scan?
  - id: GetAzureServicesReportGroupedBySubscriptions
    intent: Report Azure services grouped by subscription
    question: Which Azure services were found in each subscription from a discovery scan?
  - id: GetServicesReportGroupedByServiceType
    intent: Report discovered services by service type
    question: What kinds of discovered services were found, grouped by type?
  - id: GetServicesReportGroupedByViolationType
    intent: Report discovered services by violation type
    question: Which discovered services violated which types of rules?
  phrasing_ops: 4
  slug: fortanix-discoveryservicesreports-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The External_roles API from Fortanix — 3 operation(s) for external_roles.
  name: Fortanix External Roles API
  phrasing_intents:
  - id: CreateExternalRole
    intent: Create an external role
    question: How do I create a role that syncs with an external identity provider?
  - id: ListExternalRoles
    intent: List external roles
    question: Which external roles are configured in Data Security Manager?
  - id: DeleteExternalRole
    intent: Delete an external role
    question: How do I remove an external role that is no longer used?
  - id: GetExternalRole
    intent: Look up an external role
    question: What groups and source does a particular external role have?
  - id: UpdateExternalRole
    intent: Update an external role
    question: Can I change the groups on an existing external role?
  - id: SyncExternalRole
    intent: Resync an external role from its source
    question: How do I refresh an external role's groups from the identity provider?
  phrasing_ops: 6
  slug: fortanix-external-roles-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Fido API from Fortanix — 2 operation(s) for fido.
  name: Fortanix Fido API
  phrasing_intents:
  - id: CompleteFido2Auth
    intent: Complete a FIDO2 authentication
    question: How do I finish a FIDO2 authentication with a security key?
  - id: MfaNewChallenge
    intent: Get FIDO2 registration options
    question: What does the browser need to register a FIDO2 key?
  phrasing_ops: 2
  slug: fortanix-fido-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Groups API from Fortanix — 10 operation(s) for groups.
  name: Fortanix Groups API
  phrasing_intents:
  - id: AsyncScanHmg
    intent: Scan external objects into a group asynchronously
    question: Can I import external objects into a group without waiting for it to finish?
  - id: GetAllHmgScans
    intent: List external object scans for a group
    question: Which external objects have been scanned into a group?
  - id: CheckHmg
    intent: Check an external group's HMG configuration
    question: Is the HMG configuration for a group valid and reachable?
  - id: CheckHmgConfig
    intent: Check an HMG configuration against the cloud
    question: Can I validate an HMG configuration against the cloud before using it?
  - id: CreateGroup
    intent: Create a new group
    question: How do I create a new group backed by external HSMs?
  - id: ListGroups
    intent: List groups I can access
    question: Which groups can I access?
  - id: DeleteGroup
    intent: Delete a group
    question: How do I delete a group?
  - id: GetGroup
    intent: Look up a group
    question: What are the properties of a specific group?
  phrasing_ops: 14
  slug: fortanix-groups-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Keys API from Fortanix — 20 operation(s) for keys.
  name: Fortanix Keys API
  phrasing_intents:
  - id: ActivateSobject
    intent: Activate a security object
    question: How do I activate a key so it can be used for crypto operations?
  - id: CopySobject
    intent: Copy a security object to a group
    question: How do I copy a key's material into a different group?
  - id: CreateSobject
    intent: Generate a new security object
    question: How do I generate a new RSA key pair or AES key?
  - id: ImportSobject
    intent: Import a security object
    question: How do I import an existing key into DSM?
  - id: ListSobjects
    intent: List security objects
    question: Which keys and security objects do I have access to?
  - id: DeleteSobject
    intent: Delete a security object
    question: How do I permanently delete a key I no longer need?
  - id: UpdateSobject
    intent: Update a security object's properties
    question: How do I rename a key or change its description?
  - id: DestroySobject
    intent: Destroy a security object
    question: How do I mark a key as destroyed so it can't be used?
  phrasing_ops: 23
  slug: fortanix-keys-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Logs API from Fortanix — 1 operation(s) for logs.
  name: Fortanix Logs API
  phrasing_intents:
  - id: GetAllLogs
    intent: List logs visible to me
    question: Which logs can I see in Fortanix Data Security Manager?
  phrasing_ops: 1
  slug: fortanix-logs-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Marketplace API from Fortanix — 1 operation(s) for marketplace.
  name: Fortanix Marketplace API
  phrasing_intents:
  - id: GetMarketplace
    intent: List plugins from the marketplace
    question: Which plugins are available in the marketplace?
  phrasing_ops: 1
  slug: fortanix-marketplace-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  conformant_ops: 2
  description: The Misc API from Fortanix — 9 operation(s) for misc.
  name: Fortanix Misc API
  phrasing_intents:
  - id: GetAllServices
    intent: List connected services
    question: Which services are connected to my Fortanix DSM instance?
  - id: GetHealth
    intent: Check server health
    question: Is the server currently handling requests?
  - id: GetService
    intent: Check a connected service
    question: How do I check the status of one specific service?
  - id: LdapSearch
    intent: Search LDAP objects in a directory
    question: How do I search for LDAP objects in a directory?
  - id: SamlSpMetadata
    intent: Get SAML SP metadata
    question: Where do I get the SAML service provider metadata file for my cluster?
  - id: SystemInfo
    intent: Get system information
    question: What version is my Fortanix Data Security Manager running?
  - id: TestLdapConfig
    intent: Test an LDAP connection
    question: How do I test the LDAP connection using the saved SSO configuration?
  - id: TlsCertsSpki
    intent: Get TLS cert SPKIs (legacy)
    question: What does the deprecated TLS cert SPKI endpoint return?
  phrasing_ops: 9
  slug: fortanix-misc-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Node API from Fortanix — 5 operation(s) for node.
  name: Fortanix Node API
  phrasing_intents:
  - id: getAllNodes
    intent: List compute nodes
    question: Which compute nodes are enrolled in Confidential Computing Manager?
  - id: provisionNode
    intent: Provision a compute node
    question: How do I enroll a new compute node?
  - id: getNode
    intent: Get a compute node's details
    question: What are the details of one compute node?
  - id: updateNode
    intent: Update a compute node's details
    question: Can I rename or retag an existing compute node?
  - id: getNodeCertificate
    intent: Get a node's attested certificate
    question: Where do I get the attested certificate for a node?
  - id: getNodeCertificateDetails
    intent: Get a node's certificate details
    question: What's in a compute node's certificate?
  - id: deactivateNode
    intent: Deactivate a compute node
    question: How do I deactivate a compute node?
  phrasing_ops: 7
  slug: fortanix-node-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Plugins API from Fortanix — 2 operation(s) for plugins.
  name: Fortanix Plugins API
  phrasing_intents:
  - id: CreatePlugin
    intent: Create a new plugin
    question: How do I add a new plugin to my account?
  - id: ListPlugins
    intent: List accessible plugins
    question: Which plugins can my account access?
  - id: DeletePlugin
    intent: Delete a plugin
    question: How do I remove a plugin from my account?
  - id: GetPlugin
    intent: Look up a plugin
    question: What are the details of one specific plugin?
  - id: InvokePlugin
    intent: Run a plugin
    question: How do I execute a plugin with an input?
  - id: UpdatePlugin
    intent: Update a plugin's properties
    question: How do I rename a plugin or change its description?
  phrasing_ops: 6
  slug: fortanix-plugins-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Registry API from Fortanix — 4 operation(s) for registry.
  name: Fortanix Registry API
  phrasing_intents:
  - id: createRegistry
    intent: Add a new image registry to an account
    question: How do I register a new Docker image registry so my apps can pull images?
  - id: getAllRegistries
    intent: List all registries in the account
    question: Which image registries are registered in my Confidential Computing Manager account?
  - id: getRegistry
    intent: Get details of an image registry
    question: What credential does a particular registry use?
  - id: updateRegistry
    intent: Update an image registry's description or credential
    question: Can I change the description or credential of an existing registry?
  - id: deleteRegistry
    intent: Delete an image registry
    question: Can I remove a Docker registry I no longer trust?
  - id: getRegistryForApp
    intent: Find the registry used by an app
    question: Which registry does a given app image pull from?
  - id: getRegistryForImage
    intent: Find the registry for a Docker image
    question: Which registry hosts a particular Docker image?
  phrasing_ops: 7
  slug: fortanix-registry-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Roles API from Fortanix — 2 operation(s) for roles.
  name: Fortanix Roles API
  phrasing_intents:
  - id: CreateRole
    intent: Create a custom role
    question: How do I define a new custom role with a name and description?
  - id: ListRoles
    intent: List custom roles
    question: Which custom roles are defined in my Data Security Manager?
  - id: DeleteRole
    intent: Delete a custom role
    question: How do I remove a custom role I no longer need?
  - id: GetRole
    intent: Look up a custom role
    question: What are the details of one custom role?
  - id: UpdateRole
    intent: Update a custom role
    question: Can I rename an existing custom role?
  phrasing_ops: 5
  slug: fortanix-roles-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Session API from Fortanix — 11 operation(s) for session.
  name: Fortanix Session API
  phrasing_intents:
  - id: AuthDiscover
    intent: Discover auth methods for a login email
    question: Which sign-in methods, like password or LDAP, are available for a given user email?
  - id: Authenticate
    intent: Start a session for a user or app
    question: How do I log in as a user and get a bearer token for the session?
  - id: Config2faAuth
    intent: Re-authenticate to unlock 2FA configuration
    question: How do I unlock two-factor configuration to add a device?
  - id: Config2faTerminate
    intent: Lock two-factor configuration
    question: How do I lock two-factor configuration after reconfiguring it?
  - id: Reauthenticate
    intent: Start a new session for an app
    question: Can an app create a fresh session using its own bearer token?
  - id: RecoveryCodeAuth
    intent: Complete 2FA with a recovery code
    question: How do I finish two-factor authentication using a backup recovery code?
  - id: Refresh
    intent: Keep the session alive
    question: How do I keep my session from timing out?
  - id: SelectAccount
    intent: Switch the selected account
    question: How do I switch to a different account in my session?
  phrasing_ops: 11
  slug: fortanix-session-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Stats API from Fortanix — 5 operation(s) for stats.
  name: Fortanix Stats API
  phrasing_intents:
  - id: GetAppAggregate
    intent: Get aggregate transaction stats for all apps
    question: What are the total transaction counts across all applications?
  - id: GetAppStats
    intent: Get transaction stats for one application
    question: How many transactions has a particular application performed?
  - id: GetGroupAggregate
    intent: Get aggregate transaction stats for all groups
    question: What are the total transaction counts across all key groups?
  - id: GetGroupStats
    intent: Get transaction stats for one key group
    question: How many transactions has a particular key group performed?
  - id: GetSobjectStats
    intent: Get transaction statistics for a key
    question: How many transactions has a given security object seen?
  phrasing_ops: 5
  slug: fortanix-stats-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  conformant_ops: 1
  description: The System API from Fortanix — 1 operation(s) for system.
  name: Fortanix System API
  phrasing_intents:
  - id: getManagerVersion
    intent: Get the Confidential Computing Manager version
    question: Which version of the Confidential Computing Manager is running?
  phrasing_ops: 1
  slug: fortanix-system-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Task API from Fortanix — 3 operation(s) for task.
  name: Fortanix Task API
  phrasing_intents:
  - id: getAllTasks
    intent: List approval tasks
    question: Which approval tasks are waiting for me to act?
  - id: getTask
    intent: Get a task's details
    question: What are the details of a specific task?
  - id: UpdateTask
    intent: Approve or reject a task
    question: How do I approve a pending task?
  - id: deleteTask
    intent: Delete a task
    question: Can I delete a task that is still pending?
  - id: getTaskStatus
    intent: Check a task's result
    question: Has my task completed, and what did it return?
  phrasing_ops: 5
  slug: fortanix-task-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Tools API from Fortanix — 2 operation(s) for tools.
  name: Fortanix Tools API
  phrasing_intents:
  - id: convertAppNitroEnclaves
    intent: Convert an app to run in Nitro Enclaves
    question: How do I convert my application to run in Nitro Enclaves?
  - id: convertAppAci
    intent: Convert an app to run in ACI
    question: How do I convert an application to run in Azure Confidential Instances?
  phrasing_ops: 2
  slug: fortanix-tools-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Users API from Fortanix — 20 operation(s) for users.
  name: Fortanix Users API
  phrasing_intents:
  - id: getLoggedInUser
    intent: Get the current logged-in user
    question: Who am I logged in as?
  - id: getAllUsers
    intent: List all users with status
    question: Which users exist in the system and what is their status?
  - id: createUser
    intent: Sign up a new user
    question: How do I sign up a new user through the API?
  - id: inviteUser
    intent: Invite a user to an account
    question: How do I invite someone to join my account?
  - id: getUser
    intent: Get a user's details
    question: What are the details of a specific user?
  - id: UpdateUser
    intent: Update a user's status, name or role
    question: How do I change a user's role or status?
  - id: deleteUserAccount
    intent: Delete a user's profile
    question: How do I remove a user from the system entirely?
  - id: getUserAccounts
    intent: List accounts a user belongs to
    question: Which accounts is a given user a member of?
  phrasing_ops: 28
  slug: fortanix-users-api
- baseURL: https://amer.smartkey.io
  baseurl_source: declared
  description: The Version API from Fortanix — 1 operation(s) for version.
  name: Fortanix Version API
  phrasing_intents:
  - id: Version
    intent: Get the DSM server and client API version
    question: Which DSM server version and API version am I connected to?
  phrasing_ops: 1
  slug: fortanix-version-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Workflow API from Fortanix — 2 operation(s) for workflow.
  name: Fortanix Workflow API
  phrasing_intents:
  - id: getAllWorkflowGraphs
    intent: Search draft workflow graphs
    question: How do I find the workflow draft graphs I created?
  - id: createWorkflowGraph
    intent: Create a draft workflow graph
    question: How do I create a new workflow graph as a draft?
  - id: getWorkflowGraph
    intent: Get a draft workflow graph
    question: How do I view the details of one draft workflow graph?
  - id: updateWorkflowGraph
    intent: Update a draft workflow graph
    question: How do I edit an existing draft workflow graph?
  - id: deleteWorkflowGraph
    intent: Delete a draft workflow graph
    question: How do I delete a workflow draft I no longer need?
  phrasing_ops: 5
  slug: fortanix-workflow-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The WorkflowFinal API from Fortanix — 3 operation(s) for workflowfinal.
  name: Fortanix Workflow Final API
  phrasing_intents:
  - id: getAllFinalWorkflowGraphs
    intent: List finalized workflow graphs
    question: Which finalized workflow graphs exist in my project?
  - id: createFinalWorkflowGraph
    intent: Submit a finalized workflow graph for approval
    question: How do I submit a finalized workflow graph for approval?
  - id: updateFinalWorkflowGraph
    intent: Create a new version of a finalized workflow graph
    question: How do I create a new version of a finalized workflow graph?
  - id: getFullFinalWorkflowGraph
    intent: Get a finalized workflow graph
    question: What does a particular finalized workflow graph contain?
  - id: updateFinalWorkflowGraphName
    intent: Rename or redescribe a finalized workflow graph
    question: Can I rename a finalized workflow graph?
  - id: getFinalWorkflowGraph
    intent: Get a final workflow graph version
    question: How do I look up the steps of a final workflow graph version?
  - id: deleteFinalWorkflowGraph
    intent: Delete a version of a finalized workflow graph
    question: How do I delete a version of a finalized workflow graph?
  - id: updateFinalWorkflowGraphRuntime
    intent: Point a final workflow graph to a cluster
    question: How do I attach a final workflow graph to a compute cluster?
  phrasing_ops: 8
  slug: fortanix-workflowfinal-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Zone API from Fortanix — 5 operation(s) for zone.
  name: Fortanix Zone API
  phrasing_intents:
  - id: getZones
    intent: List all zones
    question: Which zones exist in my Confidential Computing Manager?
  - id: getZone
    intent: Get a zone's details
    question: What are the details of one zone?
  - id: getZoneJoinToken
    intent: Get a zone's join token
    question: How do I enroll compute nodes into a zone?
  - id: GetZoneCertificates
    intent: List certificates in a zone
    question: What certificates are in a zone?
  - id: createZoneCertificate
    intent: Create a certificate in a zone
    question: How do I add a new certificate to a zone?
  - id: rotateZoneCertificate
    intent: Rotate a zone's certificate
    question: How do I rotate the certificate on a zone?
  phrasing_ops: 6
  slug: fortanix-zone-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Compute Clusters API from Fortanix — 2 operation(s) for compute clusters.
  name: Fortanix Compute Clusters API
  phrasing_intents:
  - id: createComputeCluster
    intent: Add a compute cluster
    question: How do I add a new compute cluster to my account?
  - id: getAllComputeClusters
    intent: List compute clusters
    question: Which compute clusters exist in my account?
  - id: getComputeClusters
    intent: Get a compute cluster
    question: What details are stored for one compute cluster?
  - id: updateComputeCluster
    intent: Update a compute cluster
    question: Can I rename or redescribe an existing compute cluster?
  - id: deleteComputeCluster
    intent: Delete a compute cluster
    question: How do I remove a compute cluster from my account?
  phrasing_ops: 5
  slug: fortanix-compute-clusters-api
- baseURL: https://ccm.fortanix.com
  baseurl_source: declared
  description: The Workflow Runs API from Fortanix — 5 operation(s) for workflow runs.
  name: Fortanix Workflow Runs API
  phrasing_intents:
  - id: getAllWorkflowRuns
    intent: List running workflow runs
    question: Which workflows are currently running on my orchestrator?
  - id: startWorkflowRun
    intent: Start a workflow run
    question: How do I kick off a new workflow run from a graph?
  - id: updateWorkflowRun
    intent: Update a workflow run
    question: Can I change the properties of a workflow run that is already running?
  - id: getWorkflowRunStatus
    intent: Get the status of a workflow run
    question: Is my workflow run still running or has it finished?
  - id: getWorkflowRunLogs
    intent: Get logs from a workflow run
    question: Where can I read the logs from an app inside a workflow run?
  - id: stopWorkflowRun
    intent: Stop a running workflow run
    question: How do I halt a workflow run that is still executing?
  phrasing_ops: 6
  slug: fortanix-workflow-runs-api
artifact_total: 66
collections:
- collection_type: open
  name: Armor API
  slug: open-fortanix-armor-key-insight-openapi-original
- collection_type: open
  name: Confidential Computing Manager
  slug: open-fortanix-ccm-openapi-original
- collection_type: open
  name: Fortanix DSM REST API
  slug: open-fortanix-dsm-openapi-original
common:
- group: other
  href: https://artifacts.apis.io/fortanix/capabilities/fortanix-capability-edges.yml
  title: Fortanix Business Capability Map
  type: CapabilityMap
  url: capabilities/fortanix-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/fortanix/overlays/fortanix-dsm-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fortanix-dsm-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fortanix/overlays/fortanix-armor-key-insight-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fortanix-armor-key-insight-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fortanix/mcp/fortanix-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fortanix-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fortanix/agentic-access/fortanix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fortanix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fortanix/security/fortanix-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fortanix-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fortanix/security/fortanix-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fortanix-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.fortanix.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.fortanix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.fortanix.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://support.fortanix.com/apidocs/dsm-introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://support.fortanix.com/docs/getting-started-with-fortanix-dsm
- group: operate
  title: ''
  type: Support
  url: https://support.fortanix.com/docs/fortanix-support
- group: company
  title: ''
  type: Blog
  url: https://www.fortanix.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fortanix
- group: start
  title: ''
  type: SignUp
  url: https://www.fortanix.com/start-your-free-trial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fortanix.com/legal/agreements-and-standard-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fortanix.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fortanix.com/
- group: start
  title: ''
  type: Console
  url: https://amer.smartkey.io/
- group: auth
  href: https://artifacts.apis.io/fortanix/authentication/fortanix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fortanix-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fortanix/scopes/fortanix-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fortanix-scopes.yml
- group: auth
  href: https://artifacts.apis.io/fortanix/security/fortanix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortanix-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://www.fortanix.com/trust-center
- group: auth
  title: ''
  type: Compliance
  url: https://www.fortanix.com/trust-center
- group: auth
  href: https://artifacts.apis.io/fortanix/well-known/fortanix-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortanix-security.txt
- group: agent
  href: https://artifacts.apis.io/fortanix/well-known/fortanix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fortanix-well-known.yml
- group: build
  href: https://artifacts.apis.io/fortanix/packages/fortanix-packages.yml
  title: ''
  type: Packages
  url: packages/fortanix-packages.yml
- group: build
  href: https://artifacts.apis.io/fortanix/packages/fortanix-packages.yml
  title: ''
  type: SDKs
  url: packages/fortanix-packages.yml
- group: build
  href: https://artifacts.apis.io/fortanix/cli/fortanix-cli.yml
  title: ''
  type: CLI
  url: cli/fortanix-cli.yml
- group: start
  href: https://artifacts.apis.io/fortanix/sandbox/fortanix-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fortanix-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fortanix/lifecycle/fortanix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fortanix-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/fortanix/changelog/fortanix-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fortanix-changelog.yml
- group: design
  href: https://artifacts.apis.io/fortanix/conventions/fortanix-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fortanix-conventions.yml
- group: design
  href: https://artifacts.apis.io/fortanix/conformance/fortanix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fortanix-conformance.yml
- group: design
  href: https://artifacts.apis.io/fortanix/errors/fortanix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fortanix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fortanix/data-model/fortanix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fortanix-data-model.yml
- group: agent
  href: https://artifacts.apis.io/fortanix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/fortanix/llms/fortanix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fortanix-llms.txt
created: '2026-08-01'
description: Fortanix is a data-security company building the Fortanix Data & AI Security Platform, a unified control plane for enterprise cryptography. Its products include Data Security Manager (DSM) — a FIPS 140-2 Level 3 validated key-management, HSM, tokenization and secrets service delivered as SaaS or as on-premises appliances; Confidential Computing Manager (CCM) for enclave conversion, attestation and workload signing on Intel SGX and AWS Nitro; Key Insight for cryptographic discovery, posture and post-quantum readiness across cloud and on-premises estates; and Fortanix Armor. All three products publish public REST APIs with machine-readable OpenAPI/Swagger contracts, and Fortanix ships first-party client SDKs (Java, Python, Go, Rust, C#, PHP, JavaScript), a Python CLI (sdkms-cli), Terraform providers, and legacy cryptographic interfaces (PKCS#11, Microsoft CNG, Java JCE).
image: https://cdn.aglty.io/fortanix/global-header/fortanix-logo.svg
layout: provider
modified: '2026-08-01'
name: Fortanix
nav: Providers
network: true
overview: 'Fortanix publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Confidential Computing Manager REST API, Account Extensions API, Accounts API, and 47 more. Tagged areas include Company, Security, Encryption, Key Management, and Cryptography.


  The Fortanix catalog on APIs.io includes 1 Spectral governance ruleset.


  Fortanix''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, developer console, and 32 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Fortanix API Rules
  rule_count: 60
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 11
  slug: fortanix-rules
scopes:
- name: Fortanix Scopes
  scope_count: 0
  slug: fortanix-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.07
      facet: regulatory
      mean: 15.1
      score: 42.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.95
  coverage:
    artifact_dirs: 33
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 53.7
    developer_ergonomics: 80.8
    discoverability: 78.6
    operational_transparency: 42.9
  previous_composite: 54.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 49
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fortanix/fortanix-2026-08-07T165417.png
security:
- kind: authentication
  name: Fortanix Authentication
  slug: fortanix-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Fortanix Domain Security
  slug: fortanix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fortanix Vulnerability Disclosure
  slug: fortanix-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Fortanix Trust Center
  slug: fortanix-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, FIPS 140-2 Level 3, CIS Benchmarks
skill_count: 6
skills:
- name: Authenticate a Fortanix DSM session
  slug: fortanix-authenticate-session
  url: https://artifacts.apis.io/fortanix/skills/fortanix-authenticate-session.md
- name: Create a key and encrypt data with Fortanix DSM
  slug: fortanix-create-key-and-encrypt
  url: https://artifacts.apis.io/fortanix/skills/fortanix-create-key-and-encrypt.md
- name: Read Fortanix Key Insight discovery scans and PQC reports
  slug: fortanix-key-insight-discovery-scan
  url: https://artifacts.apis.io/fortanix/skills/fortanix-key-insight-discovery-scan.md
- name: Provision a Fortanix DSM application identity
  slug: fortanix-provision-application-identity
  url: https://artifacts.apis.io/fortanix/skills/fortanix-provision-application-identity.md
- name: Run a Fortanix DSM quorum approval workflow
  slug: fortanix-quorum-approval-workflow
  url: https://artifacts.apis.io/fortanix/skills/fortanix-quorum-approval-workflow.md
- name: Rotate and retire a Fortanix DSM key
  slug: fortanix-rotate-and-retire-key
  url: https://artifacts.apis.io/fortanix/skills/fortanix-rotate-and-retire-key.md
slug: fortanix
tags:
- Company
- Security
- Encryption
- Key Management
- Cryptography
- Confidential Computing
- HSM
- Data Security
- Post-Quantum
- Secrets Management
website: https://www.fortanix.com/
---
