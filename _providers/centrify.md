---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 747
  human_in_the_loop: 17
  name: Centrify Agentic Access
  operation_count: 905
  slug: centrify-agentic-access
  summary_line: 905 operations · 747 acting · 17 human-in-the-loop
api_count: 15
apis:
- description: REST API for the Centrify Identity Platform / Cloud Suite (PAS). Programmatic access to authentication profiles, users, directories, roles, sets, resources, secrets, privileged access requests, connec
  name: Centrify Identity Services API
  slug: centrify-identity-services-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The Apis API from Centrify — 5 operation(s) for apis.
  name: Centrify APIs API
  phrasing_intents:
  - id: apisaccess_tokensidactivate
    intent: Activate an Analytics access token
    question: How do I turn an Analytics access token back on after deactivating it?
  - id: apisaccess_tokensidinactivate
    intent: Deactivate an Analytics access token
    question: How do I disable an Analytics access token?
  - id: apisaccess_tokens
    intent: Create an Analytics access token
    question: How do I get a new access token for the Analytics APIs?
  - id: apisaccess_tokens-1
    intent: List Analytics access tokens
    question: Which Analytics access tokens exist for my tenant?
  - id: apisaccess_tokensid
    intent: Revoke an Analytics access token
    question: How do I permanently delete an Analytics access token?
  - id: apisscopes
    intent: List Analytics scopes
    question: What scopes are available for Analytics access tokens?
  phrasing_ops: 6
  slug: centrify-apis-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Manage applications and SaaS
  name: Centrify Application Management API
  phrasing_intents:
  - id: postCoreGetPurchasedLicenses
    intent: List product licenses for the tenant
    question: Which product licenses has my tenant purchased?
  - id: postOAuth2GetMeta
    intent: Get OAuth2 metadata for a service
    question: What metadata does OAuth2 need to connect to a service?
  - id: postSaasManageCheckIfAppsHaveUpdates
    intent: Check which apps need updating
    question: Are any of my SaaS apps out of date?
  - id: postSaasManageDeleteApplication
    intent: Delete a SaaS application
    question: How do I remove an app from my SaaS catalog?
  - id: postSaasManageGetAllUpdatableApps
    intent: List apps that can be updated
    question: Which SaaS apps can I update right now?
  - id: postSaasManageGetAppCreds
    intent: Get credentials to launch an app
    question: What credentials do I need to launch a SaaS app?
  - id: postSaasManageGetAppIDByServiceName
    intent: Get an app's ID from its service name
    question: How do I find an app's ID when I only know its service name?
  - id: postSaasManageGetAppUnsupportedList
    intent: List apps that are no longer supported
    question: Which SaaS apps are no longer supported?
  phrasing_ops: 21
  slug: centrify-application-management-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Authenticate to cloud service, MFA
  name: Centrify Authentication API
  phrasing_intents:
  - id: postAclCheckRowRight
    intent: Check row-level access rights
    question: Can I check whether a user has a specific right on a row in a table?
  - id: postAclGetAce
    intent: Get an access control entry
    question: How do I look up a single ACE by its ID?
  - id: postAclGetCollectionAces
    intent: List access rights for a collection
    question: Who has access to a particular collection of items?
  - id: postAclGetDirAces
    intent: List who has rights on a directory
    question: Which users or groups have what rights on a folder?
  - id: postAclGetEffectiveDirRights
    intent: Get effective directory rights
    question: What rights does a user actually have on a set of directories?
  - id: postAclGetEffectiveFileRights
    intent: Get effective file rights
    question: What rights does a user actually have on a file?
  - id: postAclGetEffectiveRowRights
    intent: Get effective row rights
    question: What row-level rights does the current user have?
  - id: postAclGetFileAces
    intent: Get ACLs on a file
    question: What access control entries are on a file?
  phrasing_ops: 56
  slug: centrify-authentication-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Manage users for the Centrify Cloud Directory Service
  name: Centrify Cloud User Management API
  phrasing_intents:
  - id: postAclGetEffectiveRowRights
    intent: Get a user's effective row rights
    question: Which row rights does a user have in the cloud directory?
  - id: postCDirectoryServiceChangeUser
    intent: Change a cloud user's properties
    question: How do I change a cloud user's phone number or display name?
  - id: postCDirectoryServiceCreateUser
    intent: Create a cloud user
    question: How do I create a new user in the cloud directory?
  - id: postCDirectoryServiceCreateUserQuick
    intent: Create a user in the cloud directory
    question: Can I on-board a new user with just a name and email?
  - id: postCDirectoryServiceCreateUsers
    intent: Bulk create cloud users
    question: How do I bulk import a list of users into the cloud directory?
  - id: postCDirectoryServiceDeleteUser
    intent: Delete a cloud user (deprecated)
    question: Is there a deprecated way to delete a cloud user?
  - id: postCDirectoryServiceExemptUserFromMfa
    intent: Exempt a user from MFA for a time
    question: How do I temporarily exempt a user from multi-factor authentication?
  - id: postCDirectoryServiceGetBulkImportWithExtAtt
    intent: Bulk import users from a CSV
    question: How do I bulk import users from a CSV file?
  phrasing_ops: 62
  slug: centrify-cloud-user-management-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Utility functions and basic ops
  name: Centrify Core Services API
  slug: centrify-core-services-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The Dataset API from Centrify — 1 operation(s) for dataset.
  name: Centrify Dataset API
  phrasing_intents:
  - id: datasetsystemmodels
    intent: List analytics system models
    question: Which models are defined in the analytics system?
  phrasing_ops: 1
  slug: centrify-dataset-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Manage devices
  name: Centrify Device Management API
  phrasing_intents:
  - id: postMobilePasDeleteDevice
    intent: Remove a mobile or macOS device
    question: How do I remove a stolen iPhone from the device management system?
  - id: postMobilePasDisableSSO
    intent: Turn off single sign-on on a device
    question: How do I disable SSO on a device that was compromised?
  - id: postMobilePasEnableSSO
    intent: Turn on single sign-on on a device
    question: How do I re-enable single sign-on on a device?
  - id: postMobilePasLockClientApp
    intent: Lock the client app on a device
    question: How do I lock the client app on a device remotely?
  - id: postMobilePasPingDevice
    intent: Ping a device to check it's reachable
    question: How do I check that a device is reachable before sending a command?
  - id: postMobilePasReapplyDevicePolicy
    intent: Reapply device policies to a device
    question: How do I force a device to reapply its policies?
  - id: postMobilePasResetClientAppLockPin
    intent: Reset the client app lock pin
    question: How do I reset the client app lock pin for a device?
  - id: postMobilePasSetDevicePermissions
    intent: Grant permissions on devices
    question: How do I give a user or role permission to manage devices?
  phrasing_ops: 11
  slug: centrify-device-management-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Manage directory services
  name: Centrify Directory Services API
  phrasing_intents:
  - id: postCDirectoryServiceGetBulkImportWithExtAtt
    intent: Bulk import users from a CSV file
    question: How do I bulk import users from a CSV file into the directory service?
  - id: postCDirectoryServiceRefreshToken
    intent: Refresh a user's cached identity
    question: How do I force the cloud to reload a user's cached identity from the directory service?
  - id: postCDirectoryServiceStandardJsonResultWithPermissionCheck
    intent: Perform an action after permission check
    question: How do I perform an action only if I have permission to do so?
  - id: postLDAPDirectoryServiceAddLDAPDirectoryServiceConfig
    intent: Add an LDAP directory service configuration
    question: How do I add a new Lightweight Directory Access Protocol (LDAP) service?
  - id: postLDAPDirectoryServiceDeleteLDAPDirectoryServiceConfig
    intent: Remove an LDAP directory service configuration
    question: How do I remove an LDAP service configuration?
  - id: postLDAPDirectoryServiceGetCloudConnectors
    intent: List cloud connectors with the LDAP module
    question: Which cloud connectors have the LDAP module enabled?
  - id: postLDAPDirectoryServiceGetDirectoryServiceVersion
    intent: Get the LDAP directory service version
    question: What version is my LDAP directory service running?
  - id: postLDAPDirectoryServiceGetLDAPDirectoryServiceConfig
    intent: Get an LDAP directory service's configuration
    question: How do I read the LDAP configuration of an LDAP directory service?
  phrasing_ops: 19
  slug: centrify-directory-services-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The File API from Centrify — 2 operation(s) for file.
  name: Centrify File API
  phrasing_intents:
  - id: fileexportruleswebhookname
    intent: Export webhook rules to JSON
    question: How do I export my webhook rules to a JSON file?
  - id: fileimportruleswebhook
    intent: Import webhook rules from a JSON file
    question: How do I import webhook rules I exported earlier?
  phrasing_ops: 2
  slug: centrify-file-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The GetDiscoveryProfiles API from Centrify — 1 operation(s) for getdiscoveryprofiles.
  name: Centrify Get Discovery Profiles API
  phrasing_intents:
  - id: get-discovery-profiles
    intent: List discovery profiles
    question: What discovery profiles are configured for device discovery?
  phrasing_ops: 1
  slug: centrify-getdiscoveryprofiles-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The GetDiscoveryStatus API from Centrify — 1 operation(s) for getdiscoverystatus.
  name: Centrify Get Discovery Status API
  phrasing_intents:
  - id: get-discovery-status
    intent: Check a discovery job's status
    question: Has my discovery job finished?
  phrasing_ops: 1
  slug: centrify-getdiscoverystatus-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The GetRoleApps API from Centrify — 1 operation(s) for getroleapps.
  name: Centrify Get Role Apps API
  phrasing_intents:
  - id: saasmanagegetroleapps
    intent: List applications assigned to a role
    question: Which SaaS applications are assigned to a given role?
  phrasing_ops: 1
  slug: centrify-getroleapps-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The GetScript API from Centrify — 1 operation(s) for getscript.
  name: Centrify Get Script API
  phrasing_intents:
  - id: saasmanagegetscript
    intent: Get an application's script
    question: What script is attached to a SaaS application?
  phrasing_ops: 1
  slug: centrify-getscript-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The GetSSOToken API from Centrify — 1 operation(s) for getssotoken.
  name: Centrify Get SSO Token API
  phrasing_intents:
  - id: getssotoken
    intent: Get a single sign-on token
    question: How do I get an SSO token for an application?
  phrasing_ops: 1
  slug: centrify-getssotoken-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The HandleAppClick API from Centrify — 1 operation(s) for handleappclick.
  name: Centrify Handle App Click API
  phrasing_intents:
  - id: handleappclick
    intent: Get SAML assertions for an app launch
    question: How do I get the SAML assertions a user needs to launch an app?
  phrasing_ops: 1
  slug: centrify-handleappclick-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The Jumpterm API from Centrify — 1 operation(s) for jumpterm.
  name: Centrify Jumpterm API
  phrasing_intents:
  - id: serversessionjumpterm
    intent: Open an SSH or RDP session to a remote system
    question: How do I open a jump session to a remote server through Jumpterm?
  phrasing_ops: 1
  slug: centrify-jumpterm-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Access Cloud Service database
  name: Centrify Reports API
  phrasing_intents:
  - id: postReportAddReport
    intent: Add a custom report
    question: How do I create a new custom report from a query?
  - id: postReportAddReports
    intent: Bulk add several reports
    question: Can I create multiple reports in one request?
  - id: postReportCopyReport
    intent: Copy an existing report
    question: How do I duplicate a report by name or UUID?
  - id: postReportDeleteReport
    intent: Delete a report
    question: How do I delete a single report by UUID?
  - id: postReportDeleteReports
    intent: Delete several reports by UUID
    question: Can I delete multiple reports at once by UUID?
  - id: postReportEmailReport
    intent: Run a report and email the results
    question: How do I email a report's results to a colleague?
  - id: postReportGetDefaultReportCategories
    intent: List default report categories
    question: What are the default categories for reports?
  - id: postReportGetReport
    intent: Get a report by name or UUID
    question: How do I fetch a report by its name or UUID?
  phrasing_ops: 15
  slug: centrify-reports-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Manage resources and accounts for CPS
  name: Centrify Resource Management API
  slug: centrify-resource-management-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Manage roles and admin rights
  name: Centrify Role Management API
  phrasing_intents:
  - id: postCoreAssignDirectoryFileRightsToRoles
    intent: Assign file rights to roles
    question: How do I grant roles access to a specific file or directory file?
  - id: postCoreAssignDirectoryRightsToRoles
    intent: Assign directory rights to roles
    question: How do I give roles access to a folder?
  - id: postCoreAssignFileRightsToRoles
    intent: Grant file rights to roles
    question: How do I give a role read or write rights to a file?
  - id: postCoreGetAssignedAdministrativeRights
    intent: List a role's administrative rights
    question: Which administrative rights are assigned to a role?
  - id: postCoreGetDirectoryFileRolesAndRights
    intent: List roles and rights on a file
    question: Which roles have access to a file and what rights do they have?
  - id: postCoreGetDirectoryRolesAndRights
    intent: List roles and rights on a folder
    question: Which roles have access to a folder and what rights do they have?
  - id: postCoreGetFileRolesAndRights
    intent: List the roles and rights of a file
    question: Which roles hold rights on a given file in the Centrify Identity Platform?
  - id: postJsManageGetDashboardRolesAndRights
    intent: List the roles and rights of a dashboard
    question: Which roles have access to a dashboard and what rights do they have?
  phrasing_ops: 22
  slug: centrify-role-management-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The Rules API from Centrify — 5 operation(s) for rules.
  name: Centrify Rules API
  phrasing_intents:
  - id: rules
    intent: List webhooks on the tenant
    question: Which webhooks are configured on my tenant?
  - id: ruleswebhook
    intent: Create a webhook
    question: How do I send security alert events to my own endpoint?
  - id: ruleswebhooktest
    intent: Test a webhook's connection
    question: Can I check that my webhook URL is reachable before saving it?
  - id: rulesid
    intent: Delete a webhook
    question: How do I remove a webhook I no longer use?
  - id: rulesidstatus
    intent: Enable or disable a webhook
    question: How do I temporarily disable a webhook without deleting it?
  phrasing_ops: 5
  slug: centrify-rules-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The RunDiscovery API from Centrify — 1 operation(s) for rundiscovery.
  name: Centrify Run Discovery API
  phrasing_intents:
  - id: run-discovery
    intent: Run discovery on discovery profiles
    question: How do I kick off discovery for a discovery profile?
  phrasing_ops: 1
  slug: centrify-rundiscovery-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The ServerAgent API from Centrify — 1 operation(s) for serveragent.
  name: Centrify Server Agent API
  phrasing_intents:
  - id: serveragentaddenrollmentcode
    intent: Generate a server enrollment code
    question: How do I generate an enrollment code for joining many servers?
  phrasing_ops: 1
  slug: centrify-serveragent-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: The SetApplicationPermissions API from Centrify — 1 operation(s) for setapplicationpermissions.
  name: Centrify Set Application Permissions API
  phrasing_intents:
  - id: saasmanagesetapplicationpermissions
    intent: Set permissions on an application
    question: How do I grant a user or group rights on an application?
  phrasing_ops: 1
  slug: centrify-setapplicationpermissions-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Manage users for all Directory Services (AD, Cloud, LDAP, etc)
  name: Centrify User Management API
  phrasing_intents:
  - id: postAclGetEffectiveRowRights
    intent: Get a user's effective row rights
    question: Which row-level rights does a user actually have?
  - id: postCDirectoryServiceBulkDeleteUsers
    intent: Bulk delete users (deprecated)
    question: Can I delete many users at once with a permission check?
  - id: postCDirectoryServiceCreateUserBulk
    intent: Bulk create users from a file
    question: How do I import a batch of users into the Cloud Directory Service?
  - id: postCDirectoryServiceDelete
    intent: Delete a user
    question: Can I delete a user by their ID?
  - id: postCDirectoryServiceExemptUserFromMfa
    intent: Exempt a user from MFA for a time
    question: How do I let a user skip multi-factor authentication for a while?
  - id: postCDirectoryServiceGetBulkImportWithExtAtt
    intent: Import users from a CSV file
    question: What's the call to bulk import users from a CSV file?
  - id: postCDirectoryServiceGetUserAttributes
    intent: Get the current user's details
    question: What details are stored for the user I'm logged in as?
  - id: postCDirectoryServiceGetUsersFromCsvFile
    intent: Read users from a CSV file
    question: How do I read user records from a CSV file before importing?
  phrasing_ops: 75
  slug: centrify-user-management-api
- baseURL: https://developer.delinea.com/reference
  baseurl_source: declared
  description: Manage workflows
  name: Centrify Workflow Management API
  phrasing_intents:
  - id: postJobFlowDeleteJob
    intent: Delete a workflow job
    question: How do I remove a workflow job I no longer need?
  - id: postJobFlowEvent
    intent: Send an event to a workflow
    question: How do I trigger a workflow with an event?
  - id: postJobFlowGetJob
    intent: Get a workflow job
    question: What is the status of a specific workflow job?
  - id: postJobFlowGetJobs
    intent: List workflow jobs
    question: Which workflow jobs are running right now?
  - id: postJobFlowGetMyJobs
    intent: List my workflow jobs
    question: What workflow jobs have I requested?
  - id: postJobFlowStartJob
    intent: Start a workflow
    question: How do I kick off a workflow script?
  phrasing_ops: 6
  slug: centrify-workflow-management-api
artifact_total: 77
common:
- group: other
  href: https://artifacts.apis.io/centrify/capabilities/centrify-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/centrify-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/centrify/plans/centrify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/centrify-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/centrify/agentic-access/centrify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/centrify-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/centrify/rules/centrify-rules.yml
  title: ''
  type: Spectral
  url: rules/centrify-rules.yml
- group: design
  href: https://artifacts.apis.io/centrify/json-ld/centrify-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/centrify-context.jsonld
- group: design
  href: https://artifacts.apis.io/centrify/vocabulary/centrify-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/centrify-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/centrify/data-model/centrify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/centrify-data-model.yml
- group: design
  href: https://artifacts.apis.io/centrify/errors/centrify-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/centrify-problem-types.yml
- group: other
  href: https://artifacts.apis.io/centrify/hosts/centrify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/centrify-hosts.yml
- group: other
  href: https://artifacts.apis.io/centrify/vendors/centrify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/centrify-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://delinea.com/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.delinea.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://delinea.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://delinea.com/news
- group: other
  title: ''
  type: Leadership
  url: https://delinea.com/leadership
- group: company
  title: ''
  type: Website
  url: https://www.centrify.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.delinea.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.delinea.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.delinea.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.delinea.com/docs/getting-access-to-the-api
- group: docs
  title: ''
  type: DocumentationLibrary
  url: https://docs.centrify.com/
- group: operate
  title: ''
  type: Support
  url: https://support.delinea.com/s/
- group: company
  title: ''
  type: Blog
  url: https://delinea.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://delinea.com/centrify
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DelineaXPM
- group: auth
  href: https://artifacts.apis.io/centrify/authentication/centrify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/centrify-authentication.yml
- group: build
  href: https://artifacts.apis.io/centrify/packages/centrify-packages.yml
  title: ''
  type: SDKs
  url: packages/centrify-packages.yml
- group: build
  href: https://artifacts.apis.io/centrify/packages/centrify-packages.yml
  title: ''
  type: Packages
  url: packages/centrify-packages.yml
- group: build
  href: https://artifacts.apis.io/centrify/cli/centrify-cli.yml
  title: ''
  type: CLI
  url: cli/centrify-cli.yml
- group: agent
  href: https://artifacts.apis.io/centrify/well-known/centrify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/centrify-well-known.yml
- group: auth
  href: https://artifacts.apis.io/centrify/well-known/centrify-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/centrify-security.txt
- group: auth
  href: https://artifacts.apis.io/centrify/security/centrify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/centrify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/centrify/security/centrify-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/centrify-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.delinea.com/
- group: auth
  href: https://artifacts.apis.io/centrify/security/centrify-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/centrify-trust-center.yml
- group: design
  href: https://artifacts.apis.io/centrify/conformance/centrify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/centrify-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.delinea.com/
- group: commercial
  href: https://artifacts.apis.io/centrify/terms/centrify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/centrify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/centrify/privacy/centrify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/centrify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/centrify/eligibility/centrify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/centrify-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/centrify/data-license/centrify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/centrify-data-license.yml
created: '2026-07-17'
description: Centrify is an identity and privileged access management (PAM) platform now delivered as part of Delinea (the company formed from the Centrify + Thycotic merger). The Centrify Identity Platform / Cloud Suite / Privileged Access Service secures access to applications, servers, network infrastructure, and privileged accounts with adaptive multi-factor authentication, single sign-on, least-privilege enforcement, session auditing, and analytics. The Centrify REST API exposes the full platform programmatically — authentication profiles, users and directories, roles and sets, resources and secrets, privileged access requests, connectors, webhooks, and audit/reporting — authenticated via OAuth2, bearer tokens, or MFA-aware session cookies. centrify.com now redirects to delinea.com and the developer documentation is served at developer.delinea.com.
finops:
- has_sources: true
  method: derived
  name: Centrify Finops
  primary_unit: ''
  service_category: ''
  slug: centrify-finops
  template: true
image: https://delinea.com/hubfs/Delinea/images/logos/delinea-logo.svg
json_schemas:
- name: AclGetCollectionAces
  property_count: 4
  slug: centrify-acl-get-collection-aces
- name: AclGetDirAces
  property_count: 4
  slug: centrify-acl-get-dir-aces
- name: AclGetFileAces
  property_count: 4
  slug: centrify-acl-get-file-aces
- name: AclGetRowAces
  property_count: 4
  slug: centrify-acl-get-row-aces
- name: AuthProfileGetProfileList
  property_count: 4
  slug: centrify-auth-profile-get-profile-list
- name: CoreGetAdTopology
  property_count: 4
  slug: centrify-core-get-ad-topology
- name: CoreGetDirectoryFileRolesAndRights
  property_count: 4
  slug: centrify-core-get-directory-file-roles-and-rights
- name: CoreGetDirectoryRolesAndRights
  property_count: 4
  slug: centrify-core-get-directory-roles-and-rights
- name: JobFlowDeleteJob
  property_count: 4
  slug: centrify-job-flow-delete-job
- name: JobFlowEvent
  property_count: 4
  slug: centrify-job-flow-event
- name: JobFlowGetJob
  property_count: 4
  slug: centrify-job-flow-get-job
- name: JobFlowGetJobs
  property_count: 4
  slug: centrify-job-flow-get-jobs
- name: JobFlowGetMyJobs
  property_count: 4
  slug: centrify-job-flow-get-my-jobs
- name: JobFlowStartJob
  property_count: 4
  slug: centrify-job-flow-start-job
- name: JsManageGetDashboardRolesAndRights
  property_count: 4
  slug: centrify-js-manage-get-dashboard-roles-and-rights
- name: JsManageGetReportRolesAndRights
  property_count: 4
  slug: centrify-js-manage-get-report-roles-and-rights
- name: LDAPDirectoryServiceGetCloudConnectors
  property_count: 4
  slug: centrify-ldapdirectory-service-get-cloud-connectors
- name: LDAPDirectoryServiceGetLDAPDirectoryServiceUuidByName
  property_count: 4
  slug: centrify-ldapdirectory-service-get-ldapdirectory-service-uuid-by-name
- name: LDAPDirectoryServiceGetMappableAttributeList
  property_count: 4
  slug: centrify-ldapdirectory-service-get-mappable-attribute-list
- name: LDAPDirectoryServiceSetPropertyToAttributeMappings
  property_count: 4
  slug: centrify-ldapdirectory-service-set-property-to-attribute-mappings
- name: LDAPDirectoryServiceTestUserLookup
  property_count: 4
  slug: centrify-ldapdirectory-service-test-user-lookup
- name: MobilePasDeleteDevice
  property_count: 4
  slug: centrify-mobile-pas-delete-device
- name: MobilePasDisableSSO
  property_count: 4
  slug: centrify-mobile-pas-disable-sso
- name: MobilePasEnableSSO
  property_count: 4
  slug: centrify-mobile-pas-enable-sso
- name: MobilePasLockClientApp
  property_count: 4
  slug: centrify-mobile-pas-lock-client-app
- name: MobilePasPingDevice
  property_count: 4
  slug: centrify-mobile-pas-ping-device
- name: MobilePasReapplyDevicePolicy
  property_count: 4
  slug: centrify-mobile-pas-reapply-device-policy
- name: OAuth2Token
  property_count: 4
  slug: centrify-oauth2-token
- name: ReportAddReports
  property_count: 4
  slug: centrify-report-add-reports
- name: ReportCopyReport
  property_count: 4
  slug: centrify-report-copy-report
- name: ReportGetDefaultReportCategories
  property_count: 4
  slug: centrify-report-get-default-report-categories
- name: ReportGetReportCollectionPermissions
  property_count: 4
  slug: centrify-report-get-report-collection-permissions
- name: ReportGetReportPermissions
  property_count: 4
  slug: centrify-report-get-report-permissions
- name: ReportGetReports
  property_count: 4
  slug: centrify-report-get-reports
- name: SaasManageGetApplication
  property_count: 4
  slug: centrify-saas-manage-get-application
- name: SaasManageGetRoleMembers
  property_count: 4
  slug: centrify-saas-manage-get-role-members
- name: SaasManageGetRole
  property_count: 4
  slug: centrify-saas-manage-get-role
- name: ServerManageGetDiscoveryProfiles
  property_count: 4
  slug: centrify-server-manage-get-discovery-profiles
- name: ServerManageGetMyWorkspaceAccounts
  property_count: 4
  slug: centrify-server-manage-get-my-workspace-accounts
- name: UPRestGetResultantAppsForUser
  property_count: 4
  slug: centrify-uprest-get-resultant-apps-for-user
- name: UserMgmtDirectoryServiceQuery
  property_count: 4
  slug: centrify-user-mgmt-directory-service-query
- name: UserMgmtGetUserInfo
  property_count: 4
  slug: centrify-user-mgmt-get-user-info
jsonld:
- class_count: 120
  name: Centrify Context
  property_count: 4
  slug: centrify-context
layout: provider
modified: '2026-07-18'
name: Centrify
nav: Providers
network: true
overview: 'Centrify publishes 15 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including APIs API, Application Management API, Authentication API, and 23 more. Tagged areas include Company, Identity, Privileged Access Management, Identity and Access Management, and Authentication.


  The Centrify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Centrify''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 34 more developer resources.'
plans:
- name: Centrify Plans Pricing
  plan_count: 0
  slug: centrify-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Centrify API Rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 1
  slug: centrify-rules
score:
  band: strong
  composite: 61.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 52.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.04
  coverage:
    artifact_dirs: 37
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 64.8
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 25
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/centrify/centrify-2026-07-25T204934.png
security:
- kind: authentication
  name: Centrify Authentication
  slug: centrify-authentication
  summary_line: oauth2/http/apiKey · 4 schemes
- kind: domain-security
  name: Centrify Domain Security
  slug: centrify-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Centrify Vulnerability Disclosure
  slug: centrify-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Centrify Trust Center
  slug: centrify-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, ISO/IEC 27001:2022, PCI DSS v4.0.1, GDPR, EU-US Data Privacy Framework, CCPA, FedRAMP, DESC Cloud Service Provider
slug: centrify
tags:
- Company
- Identity
- Privileged Access Management
- Identity and Access Management
- Authentication
- SSO
- Multi-Factor Authentication
- Security
- Zero Trust
website: https://www.centrify.com/
---
