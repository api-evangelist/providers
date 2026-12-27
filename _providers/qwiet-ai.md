---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 2
  name: Qwiet Ai Agentic Access
  operation_count: 150
  slug: qwiet-ai-agentic-access
  summary_line: 150 operations · 58 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: Notification and alerting related endpoints (such as webhooks)
  name: Qwiet Ai Alerting API
  phrasing_intents:
  - id: SetUpWebhook
    intent: Set up a webhook for alerting events
    question: How do I send Qwiet alerting events to my own endpoint?
  - id: DeleteWebhook
    intent: Delete the alerting webhook
    question: How do I stop Qwiet from sending alerting events to my endpoint?
  - id: GetWebhook
    intent: Get the alerting webhook URL
    question: What URL and token ID does my organization's alerting webhook use?
  - id: GetAlertingEvents
    intent: List alerting events for webhooks
    question: Which events can I subscribe to for webhook notifications?
  phrasing_ops: 4
  slug: qwiet-ai-alerting-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The analyze API from Qwiet Ai — 2 operation(s) for analyze.
  name: Qwiet Ai Analyze API
  phrasing_intents:
  - id: ListAnalyzeFailures
    intent: List local analyze failures
    question: Which client-side analyze failures happened before cloud submission in my org?
  - id: GetAnalyzeFailure
    intent: Get one analyze failure
    question: What details are recorded for a single client-side analyze failure?
  phrasing_ops: 2
  slug: qwiet-ai-analyze-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The user-created groups of applications. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-collection/9829310-3251cbed-4ae3-4b06-8cad-c8748e49c7ec?action=collection%2
  name: Qwiet Ai App Groups API
  phrasing_intents:
  - id: ReadOrgGroups
    intent: List an organization's app groups
    question: Which application groups exist in my organization?
  - id: ReadAppGroup
    intent: Get an app group
    question: What applications are in a particular app group?
  - id: UpsertAppGroup
    intent: Create or update an app group
    question: How do I create a new group of applications?
  - id: DeleteAppGroup
    intent: Delete an app group
    question: Can I delete an application group I no longer use?
  phrasing_ops: 4
  slug: qwiet-ai-app-groups-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The user-created application labels. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-collection/30743751-da3c929b-651f-414c-993c-ee2b2573b2f4?action=collection%2Ffo
  name: Qwiet Ai App Labels API
  phrasing_intents:
  - id: UpdateAppLabels
    intent: Update an application's labels
    question: How do I tag an application with new labels?
  phrasing_ops: 1
  slug: qwiet-ai-app-labels-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The applications submitted for analysis. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-collection/9829310-e9d0bf19-30bd-46f4-b40c-9df03d2a463a?action=collection%2
  name: Qwiet Ai Apps API
  phrasing_intents:
  - id: CreateApp
    intent: Create an application
    question: How do I add a new application to my organization?
  - id: ListApps
    intent: List an organization's apps
    question: Which applications does my organization own?
  - id: DeleteApp
    intent: Delete an application
    question: How do I remove an application from my organization?
  - id: ReadApp
    intent: Get an application
    question: What details are stored for one application?
  - id: ListAppsBranches
    intent: List branches scanned for an app
    question: Which branches of an app have been scanned?
  - id: ReadAppConfig
    intent: Get an application's configuration
    question: What configuration is set on an application?
  - id: UpdateAppConfig
    intent: Replace an application's configuration
    question: How do I overwrite an app's configuration entirely?
  - id: PatchAppConfig
    intent: Partially update an application's configuration
    question: Can I change just the default branch of an app without resending everything?
  phrasing_ops: 10
  slug: qwiet-ai-apps-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The AutoFix suggestions for findings in applications. Harness SAST and SCA AutoFix uses large language models (LLMs) to generate potential code fix suggestions for findings produced by Qwiet AI by Har
  name: Qwiet Ai Autofix API
  phrasing_intents:
  - id: getFixesPerCompoundStats
    intent: Count fixes per compound
    question: How many fixes are available per compound in my org?
  - id: ReadRecommendedFix
    intent: Read a finding's recommended fix
    question: What fix does Qwiet recommend for a specific finding?
  - id: ReadFindingFix
    intent: Read the fix for a finding
    question: Is there a fix recorded for a specific vulnerability finding?
  phrasing_ops: 3
  slug: qwiet-ai-autofix-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The endpoints to manage the Azure Boards integration.
  name: Qwiet Ai Azureboard API
  phrasing_intents:
  - id: GetAzureAuthorizationStatus
    intent: Check Azure DevOps authorization status
    question: Is my organization authorized to use Azure DevOps integration?
  - id: AzureAuthorization
    intent: Get Azure DevOps authorization for an organization
    question: What Azure DevOps authorization does my organization have?
  - id: AzureCallback
    intent: Handle the Azure DevOps OAuth2 callback
    question: What URL does Azure DevOps redirect to after authorization?
  - id: GetAzureboardAssociation
    intent: Get an app's Azure DevOps board association
    question: Which Azure DevOps project is my application associated with?
  - id: PutAzureboardAssociation
    intent: Associate an app with an Azure DevOps project
    question: How do I link a Qwiet app to an Azure DevOps project?
  - id: DeleteAzureboardAssociation
    intent: Remove an app's Azure DevOps board association
    question: How do I unlink a Qwiet app from Azure DevOps?
  - id: GetAzureOrgList
    intent: List Azure organizations in an integration
    question: Which Azure organizations are configured in an Azure DevOps integration?
  - id: GetAssociationAzureBoardByFindingID
    intent: Get an Azure DevOps work item for a finding
    question: Which Azure DevOps work item was created for a specific finding?
  phrasing_ops: 9
  slug: qwiet-ai-azureboard-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The branch information for scans of applications.
  name: Qwiet Ai Branches API
  phrasing_intents:
  - id: ListAppBranches
    intent: List branches scanned for an app
    question: Which branches of my application have been scanned?
  phrasing_ops: 1
  slug: qwiet-ai-branches-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The text threads (with individual comments ordered by time) attached to findings. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-collection/9829310-49dbc330-9cb4-4
  name: Qwiet Ai Comments API
  phrasing_intents:
  - id: CreateAppFindingComment
    intent: Comment on a finding
    question: How do I add a comment to a finding?
  - id: ListAppFindingComments
    intent: List comments on a finding
    question: What comments have been left on a specific finding?
  - id: ReadOneAppFindingComment
    intent: Read one comment on a finding
    question: Can I read a single comment on a specific finding?
  phrasing_ops: 3
  slug: qwiet-ai-comments-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: Multi-Language Apps are groups of applications that are scanned together as a single application. This is useful for applications that are a compound of various programming languages and configuration
  name: Qwiet Ai Compounds API
  phrasing_intents:
  - id: ToggleCompoundArchive
    intent: Archive or unarchive a compound
    question: How do I archive a compound so it's hidden from view?
  - id: GetStreamlinedScans
    intent: List streamlined scan summaries for a compound
    question: What scan summaries can I get back for a compound without the full details?
  - id: ReadCompoundScan
    intent: Read one scan of a compound
    question: What did a specific scan of a compound find?
  - id: CompoundBranches
    intent: List branches of a compound
    question: Which branches does a compound have?
  - id: ListScansInCompound
    intent: List scans of a compound
    question: What scans have been run against a compound?
  - id: ListOrgCompounds
    intent: List compounds in an organization
    question: Which compounds exist in my organization?
  - id: ReadCompoundShallow
    intent: Get a compound's basic details
    question: What is the name and description of a compound?
  - id: ReadCompoundShallowByID
    intent: Get a compound's ID, name and app IDs
    question: Which apps are part of a compound?
  phrasing_ops: 11
  slug: qwiet-ai-compounds-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The results of a scan (which can include vulnerabilities, secrets, or insights). [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-collection/9829310-156075f8-c7cf-4e
  name: Qwiet Ai Findings API
  phrasing_intents:
  - id: ListAppFindings
    intent: List findings for an app
    question: What vulnerabilities and secrets were found in my application?
  - id: ListCompoundFindingsDEPRECATED
    intent: List findings for a compound (deprecated)
    question: Is the older compound findings endpoint still supported?
  - id: ListCompoundFindings
    intent: List findings for a compound
    question: What findings did Qwiet find in a polyglot scan of a compound?
  - id: ReadAppFinding
    intent: Get a finding's details
    question: What does a specific finding say about a vulnerability?
  - id: SetAppFindingStatus
    intent: Set a finding's status
    question: How do I mark a finding as resolved?
  - id: SetAppFindingAssignee
    intent: Assign a finding to a user
    question: How do I assign a finding to a teammate?
  - id: SetAppMultipleFindingsStatus
    intent: Set status on several findings
    question: Can I resolve many findings at once?
  - id: SetAppMultipleFindingsAssignee
    intent: Assign several findings to a user
    question: Can I assign a batch of findings to one person?
  phrasing_ops: 12
  slug: qwiet-ai-findings-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The endpoints for downloading backups of an organization's data.
  name: Qwiet Ai Org Backup API
  phrasing_intents:
  - id: DownloadOrganizationBackup
    intent: Download an organization's backup
    question: How do I download a backup of my organization's data?
  - id: ListOrganizationBackups
    intent: List an organization's backups
    question: Which backups exist for my organization?
  phrasing_ops: 2
  slug: qwiet-ai-org-backup-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The logical grouping (e.g., tenant/account) within Qwiet that defines a set of users, teams, and applications. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-colle
  name: Qwiet Ai Orgs API
  phrasing_intents:
  - id: DownloadAuditLog
    intent: Download an organization's monthly audit log
    question: Can I download the monthly audit log for my organization?
  - id: DownloadDailyAuditLog
    intent: Download an organization's daily audit log
    question: How do I download the daily audit log for one of my organizations?
  - id: UpsertCheckAnalysisConfiguration
    intent: Upload a check-analysis policy
    question: How do I upload a check-analysis policy file for my organization?
  - id: ResolveCheckAnalysisConfiguration
    intent: Get a check-analysis policy file
    question: How do I fetch the raw check-analysis policy file for a reference?
  - id: ListCheckAnalysisConfiguration
    intent: List check-analysis policies
    question: Which check-analysis policies are configured for my organization?
  - id: GetOrgSCMSecretsAuditLog
    intent: Get the SCM secrets audit log
    question: How many times were secrets attempted to be committed to our repositories?
  - id: UpdateOrgConfig
    intent: Replace an organization's configuration
    question: Does a full update of org configuration overwrite everything that's already there?
  - id: PatchOrgConfig
    intent: Partially update an organization's configuration
    question: Can I change just some fields of an organization's configuration without touching the rest?
  phrasing_ops: 12
  slug: qwiet-ai-orgs-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: Roles-based access control (RBAC) allows you to control the permissions users in an organization are granted. The permissions granted to a user are additive. The base level of a user's permission is d
  name: Qwiet Ai Rbac API
  phrasing_intents:
  - id: ListOrgRBACRoles
    intent: List the roles available to an organization
    question: Which roles can I assign to users in my organization?
  - id: CreateCustomRBACRole
    intent: Create a custom role for an organization
    question: How do I create a custom role with specific scopes for my organization?
  - id: UpdateRBACRole
    intent: Update the scopes of an existing role
    question: How do I change the scopes granted by a role I already created?
  - id: DeleteCustomRBACRole
    intent: Delete a custom role
    question: How do I delete a custom role I no longer need?
  - id: ListAvailableRBACScopes
    intent: List the scopes available for custom roles
    question: What scopes can I grant when creating a custom role?
  - id: ListOrgRBACUsers
    intent: List users in an organization
    question: Who are the users in my organization and what roles do they hold?
  - id: ListOrgRBACInvitations
    intent: List pending user invitations
    question: Which invitations to my organization are still pending?
  - id: UpdateOrgUser
    intent: Assign an org role to a user
    question: How do I give a user an organization-wide role?
  phrasing_ops: 24
  slug: qwiet-ai-rbac-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The summaries of applications and their findings for a specific organization. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-collection/9829310-b675d7af-bdd5-49a4-
  name: Qwiet Ai Reports API
  phrasing_intents:
  - id: ReadScanPCIDSSReport
    intent: Get an HTML PCI DSS report for a scan
    question: Can I download a PCI DSS report for a specific scan?
  - id: ReadDetailedOWASPReport
    intent: Get a detailed OWASP report for a scan
    question: Can I get a detailed OWASP report for a scan in a specific year?
  - id: ReadCWEReport
    intent: Get a CWE report for a scan
    question: Can I get a CWE report for a scan?
  phrasing_ops: 3
  slug: qwiet-ai-reports-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The integration endpoints allowing orgs to configure Qwiet to act as a SAML service provider (SP) that uses the customer's identity provider (IdP) to log users in. [![Run in Postman](https://run.pstmn
  name: Qwiet Ai SAML API
  phrasing_intents:
  - id: CreateOrgSAMLConfig
    intent: Create a SAML configuration for an org
    question: How do I set up SSO for my organization using an identity provider's metadata URL?
  - id: ListOrgSAMLConfigs
    intent: List SAML configurations for an org
    question: Which SAML configurations are set up for my organization?
  - id: UpdateOrgSAMLConfig
    intent: Update a SAML configuration for an org
    question: Can I change the default role assigned to new SAML users?
  - id: DeleteOrgSAMLConfig
    intent: Delete a SAML configuration for an org
    question: How do I remove a SAML configuration from my organization?
  - id: ProvisionSAMLUsers
    intent: Provision or update SAML users
    question: How do I sync SAML users into my organization?
  - id: ResetSAMLUserAccessToken
    intent: Reset a SAML user's access token
    question: How do I force a SAML user to re-authenticate by resetting their access token?
  - id: BulkResetSAMLUserAccessTokens
    intent: Reset access tokens for several SAML users
    question: Can I reset the access tokens of many SAML users at once?
  phrasing_ops: 7
  slug: qwiet-ai-saml-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The integration endpoints for generating and downloading SARIF reports for applications.
  name: Qwiet Ai Sarif API
  phrasing_intents:
  - id: DownloadSarifReport
    intent: Download a compound's SARIF scan report
    question: How do I download the SARIF report for a compound?
  phrasing_ops: 1
  slug: qwiet-ai-sarif-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The saved searches endpoints allow users to save specific search queries for organization and app findings
  name: Qwiet Ai Saved Searches API
  phrasing_intents:
  - id: ListSavedSearches
    intent: List a user's saved searches
    question: Which saved searches have I saved in Qwiet?
  - id: CreateSavedSearch
    intent: Save a new search
    question: How do I save a search so I can run it again later?
  - id: UpdateSavedSearch
    intent: Update a saved search
    question: Can I rename or change an existing saved search?
  - id: DeleteSavedSearch
    intent: Delete a saved search
    question: How do I remove a saved search I no longer need?
  phrasing_ops: 4
  slug: qwiet-ai-saved-searches-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The summaries of software composition analysis (SCA) results for apps in an organization. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-collection/30743751-08a1d6
  name: Qwiet Ai Sca API
  phrasing_intents:
  - id: ReadCompoundSCAPackages
    intent: List SCA packages found in a compound scan
    question: Which packages were found in a compound's latest scan?
  - id: ReadAppSCAPackages
    intent: List SCA packages found in an app scan
    question: What packages did a specific app scan find?
  - id: SearchDependency
    intent: Search an org's dependencies
    question: Which dependencies in my org match a keyword?
  - id: RetrievePackageInfo
    intent: Get CVE and license info for PURLs
    question: What CVEs and licenses are known for a list of packages?
  phrasing_ops: 4
  slug: qwiet-ai-sca-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The instances where Qwiet AI by Harness is invoked to identify findings in an application. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-collection/9829310-dc6a68
  name: Qwiet Ai Scans API
  phrasing_intents:
  - id: ListScans
    intent: List recent scans of an app
    question: What were the most recent scans run on my application?
  - id: ListScansCompare
    intent: Compare two scans of an app
    question: How do I see what changed between two scans of an application?
  - id: CheckScans
    intent: Check a scan against rules
    question: How do I validate a scan against a set of rules using another scan as a reference?
  - id: ReadScan
    intent: Get details of an app scan
    question: What does a specific scan of my application include?
  - id: ScansCheckReport
    intent: Read a Check Scans report
    question: Where can I read the Check Scans report for a scan?
  - id: GetStreamlinedScans
    intent: List scans of a compound with minimal data
    question: Can I get just the scan summaries for a compound without full details?
  - id: ReadCompoundScan
    intent: Get details of a compound scan
    question: What does a specific scan of a compound contain?
  - id: ListScansInCompound
    intent: List a compound's scans
    question: What scans has Qwiet run against one compound?
  phrasing_ops: 9
  slug: qwiet-ai-scans-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: Scopes define the type of resource and the operation that you can perform with the access token you bear. For example, `scans:create` means that the bearer of the token with this scope can create scan
  name: Qwiet Ai Scopes API
  phrasing_intents:
  - id: ListMyOrgScopes
    intent: List the scopes my token has in an org
    question: Which actions can my API token perform across the whole organization?
  - id: ListMyAppScopes
    intent: List the scopes my token has on an app
    question: Which actions can my API token perform on a specific application?
  - id: ListMyTeamScopes
    intent: List the scopes my token has on a team
    question: Which actions can my API token perform on a specific team?
  phrasing_ops: 3
  slug: qwiet-ai-scopes-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The integration endpoints enabling users to set up a Slack integration.
  name: Qwiet Ai Slack API
  phrasing_intents:
  - id: AuthorizeSlack
    intent: Authorize Slack for an org
    question: How do I connect Slack to my Qwiet organization?
  - id: SlackCallback
    intent: Complete Slack authorization
    question: What happens after I approve Slack access in the authorization prompt?
  - id: DeleteSlackConfiguration
    intent: Disconnect Slack from an org
    question: How do I disconnect Slack from my organization?
  phrasing_ops: 3
  slug: qwiet-ai-slack-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The endpoints to manage team-level configuration.
  name: Qwiet Ai Team Config API
  phrasing_intents:
  - id: ReadTeamConfig
    intent: Get a team's analysis configuration
    question: What analysis configuration does a team have set?
  - id: UpdateTeamConfig
    intent: Replace a team's analysis configuration
    question: How do I overwrite a team's analysis configuration entirely?
  - id: PatchTeamConfig
    intent: Partially update a team's analysis configuration
    question: Can I change just one field of a team's analysis configuration?
  - id: ReadMergedTeamConfig
    intent: Get a team's effective RBAC configuration
    question: Which RBAC permissions would a user in a team actually have?
  phrasing_ops: 4
  slug: qwiet-ai-team-config-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: Used to authenticate with the API. Can be issued by org admins. Each access token is owned by the org that issued it. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/ru
  name: Qwiet Ai Tokens API
  phrasing_intents:
  - id: ListRoles
    intent: List roles available to an access token
    question: Which roles can my access token use in Qwiet?
  - id: ListTokens
    intent: List issued access tokens
    question: What API tokens has my organization issued?
  - id: CreateToken
    intent: Create an API access token
    question: How do I generate a new API token for my organization?
  - id: DeleteToken
    intent: Revoke an access token
    question: How do I revoke an API token?
  phrasing_ops: 4
  slug: qwiet-ai-tokens-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: Users pertains the users in general as qwiet.ai users and of each org as organization users.
  name: Qwiet Ai Users API
  phrasing_intents:
  - id: ReadUser
    intent: Get my user and organization details
    question: Which organization am I a member of and what invites do I have?
  phrasing_ops: 1
  slug: qwiet-ai-users-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The specific instances of an application scanned using Qwiet AI by Harness. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-collection/9829310-d8e4a6f2-bdce-4807-a8
  name: Qwiet Ai Versions API
  phrasing_intents:
  - id: ListAppVersions
    intent: List versions of an app Qwiet scanned
    question: Which versions of my app has Qwiet scanned?
  - id: ReadAppVersion
    intent: Summarize findings for one app version
    question: What vulnerabilities were found in a specific version of my app?
  phrasing_ops: 2
  slug: qwiet-ai-versions-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The endpoints to manage the Wiz integration.
  name: Qwiet Ai Wiz API
  phrasing_intents:
  - id: getWizCreds
    intent: Get Wiz client credentials
    question: Where do I find the Wiz client ID and secret for my organization?
  - id: storeWizCreds
    intent: Store Wiz client credentials
    question: How do I save my Wiz client ID and secret so scans can run?
  - id: getWizCompoundEnrollmentStatus
    intent: Check Wiz enrollment for a compound
    question: Is a specific compound enrolled in Wiz for SAST or SCA?
  - id: updateWizCompoundEnrollment
    intent: Enroll a compound in Wiz
    question: How do I turn on Wiz SAST or SCA for one compound?
  - id: removeWizCompoundEnrollment
    intent: Unenroll a compound from Wiz
    question: How do I stop a compound from being scanned by Wiz?
  - id: getWizOrgEnrollmentStatus
    intent: Check Wiz enrollment for the organization
    question: Is my whole organization enrolled in Wiz?
  - id: updateWizOrgEnrollment
    intent: Enroll the organization in Wiz
    question: How do I enroll every compound in my organization in Wiz?
  phrasing_ops: 7
  slug: qwiet-ai-wiz-api
artifact_total: 67
asyncapis:
- description: ''
  name: Qwiet Ai Alerting Webhooks
  slug: qwiet-ai-alerting-webhooks
collections:
- collection_type: open
  name: alerting API
  slug: open-qwiet-ai-alerting-api
- collection_type: open
  name: alerting analyze API
  slug: open-qwiet-ai-analyze-api
- collection_type: open
  name: alerting app_groups API
  slug: open-qwiet-ai-app-groups-api
- collection_type: open
  name: alerting app_labels API
  slug: open-qwiet-ai-app-labels-api
- collection_type: open
  name: alerting apps API
  slug: open-qwiet-ai-apps-api
- collection_type: open
  name: alerting autofix API
  slug: open-qwiet-ai-autofix-api
- collection_type: open
  name: alerting azureboard API
  slug: open-qwiet-ai-azureboard-api
- collection_type: open
  name: alerting branches API
  slug: open-qwiet-ai-branches-api
- collection_type: open
  name: alerting comments API
  slug: open-qwiet-ai-comments-api
- collection_type: open
  name: alerting compounds API
  slug: open-qwiet-ai-compounds-api
- collection_type: open
  name: alerting findings API
  slug: open-qwiet-ai-findings-api
- collection_type: open
  name: alerting org_backup API
  slug: open-qwiet-ai-org-backup-api
- collection_type: open
  name: alerting orgs API
  slug: open-qwiet-ai-orgs-api
- collection_type: open
  name: alerting rbac API
  slug: open-qwiet-ai-rbac-api
- collection_type: open
  name: alerting reports API
  slug: open-qwiet-ai-reports-api
- collection_type: open
  name: alerting SAML API
  slug: open-qwiet-ai-saml-api
- collection_type: open
  name: alerting sarif API
  slug: open-qwiet-ai-sarif-api
- collection_type: open
  name: alerting saved_searches API
  slug: open-qwiet-ai-saved-searches-api
- collection_type: open
  name: alerting sca API
  slug: open-qwiet-ai-sca-api
- collection_type: open
  name: alerting scans API
  slug: open-qwiet-ai-scans-api
- collection_type: open
  name: alerting scopes API
  slug: open-qwiet-ai-scopes-api
- collection_type: open
  name: alerting slack API
  slug: open-qwiet-ai-slack-api
- collection_type: open
  name: alerting team_config API
  slug: open-qwiet-ai-team-config-api
- collection_type: open
  name: alerting tokens API
  slug: open-qwiet-ai-tokens-api
- collection_type: open
  name: alerting users API
  slug: open-qwiet-ai-users-api
- collection_type: open
  name: alerting versions API
  slug: open-qwiet-ai-versions-api
- collection_type: open
  name: alerting wiz API
  slug: open-qwiet-ai-wiz-api
common:
- group: commercial
  href: https://artifacts.apis.io/qwiet-ai/plans/qwiet-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qwiet-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/qwiet-ai/capabilities/qwiet-ai-capability-edges.yml
  title: Qwiet Ai Business Capability Map
  type: CapabilityMap
  url: capabilities/qwiet-ai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://qwiet.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.harness.io/docs/sast-and-sca/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shiftleft.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shiftleft.io/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shiftleft.io/inspect/getting-started/quickstart
- group: start
  title: ''
  type: Login
  url: https://app.shiftleft.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ShiftLeftSecurity
- group: operate
  title: ''
  type: Support
  url: https://www.harness.io/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.harness.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.harness.io/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.harness.io/legal/privacy
- group: auth
  href: https://artifacts.apis.io/qwiet-ai/authentication/qwiet-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qwiet-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qwiet-ai/security/qwiet-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qwiet-ai-domain-security.yml
- group: design
  href: https://artifacts.apis.io/qwiet-ai/lifecycle/qwiet-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qwiet-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/qwiet-ai/conventions/qwiet-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qwiet-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/qwiet-ai/errors/qwiet-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qwiet-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qwiet-ai/data-model/qwiet-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qwiet-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/qwiet-ai/conformance/qwiet-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qwiet-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/qwiet-ai/overlays/qwiet-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/qwiet-ai-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/qwiet-ai/packages/qwiet-ai-packages.yml
  title: ''
  type: Packages
  url: packages/qwiet-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/qwiet-ai/packages/qwiet-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/qwiet-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/qwiet-ai/cli/qwiet-ai-cli.yml
  title: ''
  type: CLI
  url: cli/qwiet-ai-cli.yml
- group: agent
  href: https://artifacts.apis.io/qwiet-ai/mcp/qwiet-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qwiet-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/qwiet-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/qwiet-ai/asyncapi/qwiet-ai-alerting-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/qwiet-ai-alerting-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/qwiet-ai/llms/qwiet-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qwiet-ai-llms.txt
- group: build
  title: ''
  type: Postman
  url: https://god.gw.postman.com/run-collection/9829310-3251cbed-4ae3-4b06-8cad-c8748e49c7ec
- group: company
  title: ''
  type: Blog
  url: https://qwiet.ai/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shiftleft.io
- group: operate
  href: https://artifacts.apis.io/qwiet-ai/lifecycle/qwiet-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/qwiet-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/qwiet-ai/agentic-access/qwiet-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qwiet-ai-agentic-access.yml
created: '2026-07-17'
description: Qwiet AI (by Harness, formerly ShiftLeft) is an application security testing platform that unifies SAST, SCA, secrets, IaC, and container scanning with AI-assisted AutoFix remediation. The Qwiet AI API v4 (https://app.shiftleft.io/api/v4) lets teams programmatically manage applications, run and read code scans, work with findings and source-to-sink data flows, request and apply AutoFix recommendations, look up package CVEs (Intelligent SCA), manage RBAC/teams/tokens, and configure alerting webhooks and Slack notifications. Qwiet also ships a first-party CLI (`sl`), a published MCP server (harness-code-security-mcp), and packaged agent skills, making its code-security workflows agent-ready. Surfaced as a portfolio company of Mayfield and enriched from the provider's public developer surface.
finops:
- has_sources: true
  method: derived
  name: Qwiet Ai Finops
  primary_unit: ''
  service_category: ''
  slug: qwiet-ai-finops
  template: true
image: https://docs.shiftleft.io/img/sl-logo.svg
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 15 tools listed.
  name: Qwiet Ai MCP Server
  slug: harness-code-security-mcp
modified: '2026-08-08'
name: Qwiet Ai
nav: Providers
network: true
overview: 'Qwiet Ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Alerting API, Analyze API, App Groups API, and 24 more. Tagged areas include Company, Security, Application Security, SAST, and Software Composition Analysis.


  The Qwiet Ai catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Qwiet Ai''s developer surface includes documentation, API reference, getting-started guide, support, pricing, authentication, CLI, and 26 more developer resources.'
plans:
- name: Qwiet Ai Plans Pricing
  plan_count: 3
  slug: qwiet-ai-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Qwiet Ai API Rules
  rule_count: 56
  severity_counts:
    error: 34
    hint: 0
    info: 4
    warn: 18
  slug: qwiet-ai-rules
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.66
  coverage:
    artifact_dirs: 32
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 55.0
    developer_ergonomics: 74.4
    discoverability: 71.7
    operational_transparency: 38.1
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/qwiet-ai/qwiet-ai-2026-08-17T081438.png
security:
- kind: authentication
  name: Qwiet Ai Authentication
  slug: qwiet-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Qwiet Ai Domain Security
  slug: qwiet-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: autofix-vuln
  slug: qwiet-ai-autofix-vuln
  url: https://artifacts.apis.io/qwiet-ai/skills/qwiet-ai-autofix-vuln.md
- name: run-security-scan
  slug: qwiet-ai-run-security-scan
  url: https://artifacts.apis.io/qwiet-ai/skills/qwiet-ai-run-security-scan.md
- name: setup-harness-code-security-mcp
  slug: qwiet-ai-setup-harness-code-security-mcp
  url: https://artifacts.apis.io/qwiet-ai/skills/qwiet-ai-setup-harness-code-security-mcp.md
- name: setup-harness-code-security-mcp
  slug: qwiet-ai-setup-mcp
  url: https://artifacts.apis.io/qwiet-ai/skills/qwiet-ai-setup-mcp.md
- name: triage-vuln
  slug: qwiet-ai-triage-vuln
  url: https://artifacts.apis.io/qwiet-ai/skills/qwiet-ai-triage-vuln.md
slug: qwiet-ai
tags:
- Company
- Security
- Application Security
- SAST
- Software Composition Analysis
- Code Security
- Vulnerability Management
- DevSecOps
- autofix
website: https://qwiet.ai
---
