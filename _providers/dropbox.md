---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 236
  human_in_the_loop: 6
  name: Dropbox Agentic Access
  operation_count: 263
  slug: dropbox-agentic-access
  summary_line: 263 operations · 236 acting · 6 human-in-the-loop
api_count: 4
apis:
- baseURL: https://api.dropboxapi.com
  baseurl_source: declared
  description: The Auth API from Dropbox — 2 operation(s) for auth.
  name: Dropbox Auth API
  phrasing_intents:
  - id: authTokenRevoke
    intent: Revoke the current access token
    question: How do I revoke the access token my app is using?
  phrasing_ops: 1
  slug: dropbox-auth-api
- baseURL: https://api.dropboxapi.com
  baseurl_source: declared
  description: The Check API from Dropbox — 2 operation(s) for check.
  name: Dropbox Check API
  phrasing_intents:
  - id: checkApp
    intent: Test app authentication credentials
    question: How do I check that my app key and secret work before making other calls?
  - id: checkUser
    intent: Test user access token
    question: How can I verify that a user access token is still valid?
  phrasing_ops: 2
  slug: dropbox-check-api
- baseURL: https://api.dropboxapi.com
  baseurl_source: declared
  description: The Contacts API from Dropbox — 2 operation(s) for contacts.
  name: Dropbox Contacts API
  phrasing_intents:
  - id: contactsDeleteManualContacts
    intent: Remove all my manually added contacts
    question: How do I clear every contact I added myself from my Dropbox account?
  - id: contactsDeleteManualContactsBatch
    intent: Remove several manually added contacts
    question: Can I remove a list of contacts I added myself in one request?
  phrasing_ops: 2
  slug: dropbox-contacts-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: _md__OpenApi::TAG::EMBEDDED::DESCRIPTION
  name: Dropbox Embedded API
  phrasing_intents:
  - id: embedded_signUrl
    intent: Get an embedded signature URL
    question: How do I get a link to sign a document embedded in my app?
  - id: embedded_editUrl
    intent: Edit an embedded template
    question: How do I let users edit an embedded template in my app?
  phrasing_ops: 2
  slug: dropbox-embedded-api
- baseURL: https://api.dropboxapi.com
  baseurl_source: declared
  description: This namespace contains endpoints and data types for basic file operations.
  name: Dropbox Files API
  phrasing_intents:
  - id: filesCopyBatchCheckV2
    intent: Check a batch copy job
    question: Has my batch copy job finished yet?
  - id: filesCopyBatchV2
    intent: Copy many files or folders at once
    question: Can I copy a whole list of files and folders to different places in one request?
  - id: filesCopyReferenceGet
    intent: Get a copy reference to a file
    question: How can I share a file with someone else by giving them a copy reference?
  - id: filesCopyReferenceSave
    intent: Save a copy reference
    question: How do I save a copy reference into my own Dropbox?
  - id: filesCopyV2
    intent: Copy a file or folder
    question: How do I copy a folder and everything in it to another location?
  - id: filesCreateFolderBatch
    intent: Create many folders at once
    question: Can I create a whole list of folders in one request?
  - id: filesCreateFolderBatchCheck
    intent: Check a batch folder creation job
    question: Has my batch folder creation job finished?
  - id: filesCreateFolderV2
    intent: Create a folder
    question: How do I create a new folder in my Dropbox?
  phrasing_ops: 42
  slug: dropbox-files-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: _md__OpenApi::TAG::REPORT::DESCRIPTION
  name: Dropbox Report API
  phrasing_intents:
  - id: report_create
    intent: Request a usage or document status report
    question: How do I get a CSV of user activity for last month?
  phrasing_ops: 1
  slug: dropbox-report-api
- baseURL: https://api.dropboxapi.com
  baseurl_source: declared
  description: This namespace contains endpoints and data types for creating and managing shared links and shared folders.
  name: Dropbox Sharing API
  phrasing_intents:
  - id: sharingAddFileMember
    intent: Add members to a shared file
    question: How do I invite someone to a file I shared?
  - id: sharingAddFolderMember
    intent: Add members to a shared folder
    question: How do I add a teammate to a shared folder?
  - id: sharingCheckJobStatus
    intent: Check a sharing job
    question: Has my folder sharing job finished?
  - id: sharingCheckRemoveMemberJobStatus
    intent: Check a remove-member job
    question: Has the job removing a member from a folder finished?
  - id: sharingCheckShareJobStatus
    intent: Check the status of a folder share job
    question: Has my asynchronous folder share finished yet?
  - id: sharingGetFileMetadata
    intent: Get metadata of a shared file
    question: Who has access to a shared file and what permissions do they have?
  - id: sharingGetFileMetadataBatch
    intent: Get metadata of several shared files
    question: Can I fetch metadata for many shared files at once?
  - id: sharingGetFolderMetadata
    intent: Get metadata of a shared folder
    question: What permissions do members have on a shared folder?
  phrasing_ops: 37
  slug: dropbox-sharing-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: _md__OpenApi::TAG::TEMPLATE::DESCRIPTION
  name: Dropbox Template API
  phrasing_intents:
  - id: template_get
    intent: Get a template
    question: How do I fetch the fields and roles of a template?
  - id: template_list
    intent: List templates
    question: Which templates do I have access to?
  - id: template_create
    intent: Create a template
    question: How do I create a template with form fields for a signature request?
  - id: template_createEmbeddedDraft
    intent: Start an embedded template draft
    question: How do I start creating an embedded template in my app?
  - id: template_delete
    intent: Delete a template
    question: How do I delete a template I no longer use?
  - id: template_files
    intent: Download a template's files
    question: How do I download the merged PDF of a template?
  - id: template_filesAsDataUri
    intent: Get a template's files as a data URI
    question: Can I get a base64 data URI of a template's PDF?
  - id: template_filesAsFileUrl
    intent: Get a template's files as a download URL
    question: How do I get a download link for a template's PDF?
  phrasing_ops: 11
  slug: dropbox-template-api
- baseURL: https://api.dropboxapi.com
  baseurl_source: declared
  description: This namespace contains endpoints and data types for user management.
  name: Dropbox Users API
  phrasing_intents:
  - id: usersFeaturesGetValues
    intent: Get feature values configured on an account
    question: Which account features are enabled on my Dropbox account?
  - id: usersGetAccount
    intent: Get information about a user's account
    question: How do I get the account details for a specific user?
  - id: usersGetAccountBatch
    intent: Look up several user accounts at once
    question: Can I fetch information for up to 300 user accounts in one request?
  - id: usersGetCurrentAccount
    intent: Get information about the current user's account
    question: How much space does the current user have on their account?
  - id: usersGetSpaceUsage
    intent: Get space usage for the current user
    question: How much space is the current user using on their account?
  phrasing_ops: 5
  slug: dropbox-users-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: The Callbacks and Events API from Dropbox — 0 operation(s) for callbacks and events.
  name: Dropbox Callbacks and Events API
  slug: dropbox-callbacks-and-events-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: The apiApp API from Dropbox — 3 operation(s) for apiapp.
  name: Dropbox API App API
  phrasing_intents:
  - id: apiApp_get
    intent: Get an API App
    question: What information is stored on an API App I created?
  - id: apiApp_update
    intent: Update an API App
    question: How do I change the callback URL on an API App?
  - id: apiApp_delete
    intent: Delete an API App
    question: How do I delete an API App I no longer need?
  - id: apiApp_list
    intent: List my API Apps
    question: Which API Apps do I have access to?
  - id: apiApp_create
    intent: Create an API App
    question: How do I create a new API App with a callback URL?
  phrasing_ops: 5
  slug: dropbox-apiapp-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: The bulkSendJob API from Dropbox — 2 operation(s) for bulksendjob.
  name: Dropbox Bulk Send Job API
  phrasing_intents:
  - id: bulkSendJob_get
    intent: Get a bulk send job and its signature requests
    question: What is the status of a bulk send job and its signature requests?
  - id: bulkSendJob_list
    intent: List bulk send jobs
    question: Which bulk send jobs have I created?
  phrasing_ops: 2
  slug: dropbox-bulksendjob-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: The document API from Dropbox — 1 operation(s) for document.
  name: Dropbox Document API
  phrasing_intents:
  - id: document_detectFields
    intent: Detect form fields in a PDF
    question: How do I find the form fields in a PDF using its annotations?
  phrasing_ops: 1
  slug: dropbox-document-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: The Fax API from Dropbox — 4 operation(s) for fax.
  name: Dropbox Fax API
  phrasing_intents:
  - id: fax_get
    intent: Get a fax's details
    question: What is the status of a fax I sent?
  - id: fax_delete
    intent: Delete a fax
    question: How do I remove a fax from my account?
  - id: fax_list
    intent: List my faxes
    question: Which faxes have I sent recently?
  - id: fax_files
    intent: Download a fax's files
    question: How do I download the pages of a fax?
  - id: fax_send
    intent: Send a fax
    question: How do I send a document as a fax?
  phrasing_ops: 5
  slug: dropbox-fax-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: The faxLine API from Dropbox — 6 operation(s) for faxline.
  name: Dropbox Fax Line API
  phrasing_intents:
  - id: faxLine_get
    intent: Get a fax line's settings
    question: What are the settings of a particular fax line?
  - id: faxLine_delete
    intent: Delete a fax line
    question: How do I remove a fax line from my subscription?
  - id: faxLine_list
    intent: List fax lines
    question: Which fax lines do I have?
  - id: faxLine_create
    intent: Purchase a new fax line
    question: How do I buy a new fax line in a specific area code?
  - id: faxLine_addUser
    intent: Grant a user access to a fax line
    question: How do I give someone access to a fax line?
  - id: faxLine_removeUser
    intent: Revoke a user's access to a fax line
    question: How do I take away someone's access to a fax line?
  - id: faxLine_areaCodeGet
    intent: List available fax line area codes
    question: Which area codes are available for a new fax line?
  phrasing_ops: 7
  slug: dropbox-faxline-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: The signatureRequest API from Dropbox — 20 operation(s) for signaturerequest.
  name: Dropbox Signature Request API
  phrasing_intents:
  - id: signatureRequest_get
    intent: Get a signature request
    question: Has a particular signature request been signed yet?
  - id: signatureRequest_list
    intent: List signature requests
    question: Which signature requests have I sent or received?
  - id: signatureRequest_files
    intent: Download signature request documents
    question: Can I download the documents of a signature request as a PDF?
  - id: signatureRequest_filesAsDataUri
    intent: Get signature request documents as a data URI
    question: Can I get the documents of a signature request as a base64 data URI?
  - id: signatureRequest_filesAsFileUrl
    intent: Get a download link for signature request documents
    question: Can I get a URL to download the documents of a signature request?
  - id: signatureRequest_send
    intent: Send documents for signature
    question: How do I send a document out for signature?
  - id: signatureRequest_sendWithTemplate
    intent: Send a template-based signature request
    question: Can I send a signature request from a template?
  - id: signatureRequest_bulkSendWithTemplate
    intent: Bulk send template-based signature requests
    question: Can I send many signature requests from a template in one job?
  phrasing_ops: 20
  slug: dropbox-signaturerequest-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: The unclaimedDraft API from Dropbox — 4 operation(s) for unclaimeddraft.
  name: Dropbox Unclaimed Draft API
  phrasing_intents:
  - id: unclaimedDraft_create
    intent: Create a claimable draft from uploaded files
    question: How do I generate a draft link a user can claim with their own signature?
  - id: unclaimedDraft_createEmbedded
    intent: Create an embedded draft for signing in an iFrame
    question: Can I create a draft that a signer must claim inside an embedded iframe?
  - id: unclaimedDraft_createEmbeddedWithTemplate
    intent: Create an embedded draft from a template
    question: How do I create an embedded draft from a saved template?
  - id: unclaimedDraft_editAndResend
    intent: Edit and resend an embedded draft
    question: How do I edit an embedded draft before sending it to recipients?
  phrasing_ops: 4
  slug: dropbox-unclaimeddraft-api
- baseURL: https://api.dropboxapi.com
  baseurl_source: declared
  description: The authDeprecated API from Dropbox, for authdeprecated.
  name: Dropbox Auth Deprecated API
  slug: dropbox-authdeprecated-api
- baseURL: https://api.dropboxapi.com
  baseurl_source: declared
  description: 'This namespace contains helpers for property and template metadata endpoints. These endpoints enable you to tag arbitrary key/value data to Dropbox files. The most basic unit in this namespace is the '
  name: Dropbox File Properties API
  slug: dropbox-fileproperties-api
- baseURL: https://api.dropboxapi.com
  baseurl_source: declared
  description: The filePropertiesTeam API from Dropbox, for filepropertiesteam.
  name: Dropbox File Properties Team API
  slug: dropbox-filepropertiesteam-api
- baseURL: https://api.dropboxapi.com
  baseurl_source: declared
  description: This namespace contains endpoints and data types for file request operations.
  name: Dropbox File Requests API
  slug: dropbox-filerequests-api
- baseURL: https://api.dropboxapi.com
  baseurl_source: declared
  description: The filesDeprecated API from Dropbox, for filesdeprecated.
  name: Dropbox Files Deprecated API
  slug: dropbox-filesdeprecated-api
- baseURL: https://api.dropboxapi.com
  baseurl_source: declared
  description: The openid API from Dropbox, for openid.
  name: Dropbox OpenID API
  slug: dropbox-openid-api
- baseURL: https://api.dropboxapi.com
  baseurl_source: declared
  description: This namespace contains endpoints and data types for managing docs and folders in Dropbox Paper. New Paper users will see docs they create in their filesystem as '.paper' files alongside their other D
  name: Dropbox Paper API
  slug: dropbox-paper-api
- baseURL: https://api.dropboxapi.com
  baseurl_source: declared
  description: The paperDeprecated API from Dropbox, for paperdeprecated.
  name: Dropbox Paper Deprecated API
  slug: dropbox-paperdeprecated-api
- baseURL: https://api.dropboxapi.com
  baseurl_source: declared
  description: The sharingDeprecated API from Dropbox, for sharingdeprecated.
  name: Dropbox Sharing Deprecated API
  slug: dropbox-sharingdeprecated-api
- baseURL: https://api.dropboxapi.com
  baseurl_source: declared
  description: The teamLogTeam API from Dropbox, for teamlogteam.
  name: Dropbox Team Log Team API
  slug: dropbox-teamlogteam-api
- baseURL: https://api.dropboxapi.com
  baseurl_source: declared
  description: The teamTeam API from Dropbox, for teamteam.
  name: Dropbox Team Team API
  slug: dropbox-teamteam-api
- baseURL: https://api.dropboxapi.com
  baseurl_source: declared
  description: The teamTeamDeprecated API from Dropbox, for teamteamdeprecated.
  name: Dropbox Team Team Deprecated API
  slug: dropbox-teamteamdeprecated-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: The Account API from Dropbox, for account.
  name: Dropbox Account API
  phrasing_intents:
  - id: accountSetProfilePhoto
    intent: Set a user's profile photo
    question: How do I upload a profile photo for my Dropbox account?
  - id: account_get
    intent: Get my account properties and settings
    question: What are my account's properties and settings?
  - id: account_update
    intent: Update my account's callback URL and locale
    question: Can I change the callback URL my account posts events to?
  - id: account_create
    intent: Create a new Dropbox Sign account
    question: How do I create a new Dropbox Sign account for an email address?
  - id: account_verify
    intent: Check whether a Dropbox Sign account exists for an email
    question: Does a Dropbox Sign account already exist for this email address?
  phrasing_ops: 5
  slug: dropbox-account-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: The Team API from Dropbox, for team.
  name: Dropbox Team API
  phrasing_intents:
  - id: team_get
    intent: Get team info and members
    question: What is the name of my team and who are its members?
  - id: team_update
    intent: Rename my team
    question: How do I rename the team I belong to?
  - id: team_info
    intent: Get info about a team
    question: Can I get information about a team by its ID?
  - id: team_members
    intent: List a team's members
    question: Who are the members of a given team?
  - id: team_subTeams
    intent: List sub-teams of a team
    question: Which sub-teams belong to a parent team?
  - id: team_create
    intent: Create a new team
    question: How do I create a new team?
  - id: team_delete
    intent: Delete my team
    question: How do I delete my team?
  - id: team_addMember
    intent: Invite a user to my team
    question: How do I invite a colleague to my team?
  phrasing_ops: 10
  slug: dropbox-team-api
- baseURL: https://api.hellosign.com/v3
  baseurl_source: declared
  description: The API Reference API from Dropbox, for api reference.
  name: Dropbox API Reference API
  slug: dropbox-api-reference-api
- baseURL: https://api.dropbox.com
  baseurl_source: declared
  description: 'This namespace contains helpers for property and template metadata endpoints. These endpoints enable you to tag arbitrary key/value data to Dropbox files. The most basic unit in this namespace is the '
  name: Dropbox File Properties API
  phrasing_intents:
  - id: post2FilePropertiesPropertiesAdd
    intent: Add property groups to a file
    question: How do I attach property groups to a file?
  - id: post2FilePropertiesPropertiesOverwrite
    intent: Replace a file's property groups
    question: How do I replace all property groups on a file in one call?
  - id: post2FilePropertiesPropertiesRemove
    intent: Remove a property group from a file
    question: How do I permanently remove a property group from a file?
  - id: post2FilePropertiesPropertiesSearch
    intent: Search files by property field values
    question: How do I find files that have a particular property field value?
  - id: post2FilePropertiesPropertiesSearchContinue
    intent: Continue a property search with a cursor
    question: How do I fetch the rest of a property search after the first page?
  - id: post2FilePropertiesPropertiesUpdate
    intent: Add, update or remove properties on a file
    question: How do I change a few property values on a file without replacing the rest?
  - id: post2FilePropertiesTemplatesAddForTeam
    intent: Add a team-owned property template
    question: How do I add a property template that all team members can use?
  - id: post2FilePropertiesTemplatesAddForUser
    intent: Add a user property template
    question: How do I create a property template for my own files?
  phrasing_ops: 16
  slug: dropbox-file-properties-api
- baseURL: https://api.dropbox.com
  baseurl_source: declared
  description: This namespace contains endpoints and data types for file request operations.
  name: Dropbox File Requests API
  phrasing_intents:
  - id: post2FileRequestsCount
    intent: Count my file requests
    question: How many file requests have I created?
  - id: post2FileRequestsCreate
    intent: Create a file request
    question: How do I ask people to send files to me?
  - id: post2FileRequestsDelete
    intent: Delete closed file requests
    question: Can I delete several closed file requests at once?
  - id: post2FileRequestsDeleteAllClosed
    intent: Delete all closed file requests
    question: How do I clear out every closed file request?
  - id: post2FileRequestsGet
    intent: Get a file request
    question: How do I look up one file request by ID?
  - id: post2FileRequestsListV2
    intent: List my file requests
    question: Which file requests have I created?
  - id: post2FileRequestsListContinue
    intent: Continue listing file requests
    question: How do I page through all my file requests?
  - id: post2FileRequestsUpdate
    intent: Update a file request
    question: How do I change the details of an existing file request?
  phrasing_ops: 8
  slug: dropbox-file-requests-api
- baseURL: https://api.dropbox.com
  baseurl_source: declared
  description: The Team > Devices API from Dropbox, for team > devices.
  name: Dropbox Team > Devices API
  phrasing_intents:
  - id: post2TeamDevicesListMemberDevices
    intent: List one team member's device sessions
    question: Which devices has a team member signed in on?
  - id: post2TeamDevicesListMembersDevices
    intent: List device sessions for all team members
    question: Can I see every device session across the whole team?
  - id: post2TeamDevicesRevokeDeviceSession
    intent: Revoke one team member's device session
    question: How do I sign a team member out of one device?
  - id: post2TeamDevicesRevokeDeviceSessionBatch
    intent: Revoke several team member device sessions at once
    question: Can I revoke many team device sessions in one request?
  phrasing_ops: 4
  slug: dropbox-team-devices-api
- baseURL: https://api.dropbox.com
  baseurl_source: declared
  description: The Team > Groups API from Dropbox, for team > groups.
  name: Dropbox Team > Groups API
  phrasing_intents:
  - id: post2TeamGroupsCreate
    intent: Create a team group
    question: How do I create a new group for my team?
  - id: post2TeamGroupsDelete
    intent: Delete a team group
    question: How do I delete a group from my team?
  - id: post2TeamGroupsGetInfo
    intent: Get information about a group
    question: What details are stored for a team group?
  - id: post2TeamGroupsJobStatusGet
    intent: Check a group job's status
    question: Has the revoking of group-owned resources finished?
  - id: post2TeamGroupsList
    intent: List team groups
    question: Which groups exist on my team?
  - id: post2TeamGroupsListContinue
    intent: List more team groups
    question: How do I fetch the next page of team groups?
  - id: post2TeamGroupsMembersAdd
    intent: Add members to a group
    question: How do I add people to a team group?
  - id: post2TeamGroupsMembersList
    intent: List members of a group
    question: Who belongs to a particular group?
  phrasing_ops: 12
  slug: dropbox-team-groups-api
- baseURL: https://api.dropbox.com
  baseurl_source: declared
  description: The Team > Legal_holds API from Dropbox, for team > legal_holds.
  name: Dropbox Team > Legal_holds API
  phrasing_intents:
  - id: post2TeamLegalHoldsCreatePolicy
    intent: Create a legal hold policy
    question: How do I place a legal hold on files for a team member?
  - id: post2TeamLegalHoldsGetPolicy
    intent: Look up a team legal hold by its ID
    question: How do I check the details of one specific legal hold on my Dropbox team?
  - id: post2TeamLegalHoldsListHeldRevisions
    intent: List file revisions under a legal hold
    question: Which file revisions are currently preserved under a given legal hold?
  - id: post2TeamLegalHoldsListHeldRevisionsContinue
    intent: Get the next page of held file revisions
    question: How do I fetch the next page of held revisions after my first listing?
  - id: post2TeamLegalHoldsListPolicies
    intent: List legal hold policies
    question: What legal hold policies exist on my team?
  - id: post2TeamLegalHoldsReleasePolicy
    intent: Release a team legal hold
    question: How do I release a legal hold so its files are no longer preserved?
  - id: post2TeamLegalHoldsUpdatePolicy
    intent: Update an existing team legal hold
    question: How do I edit a legal hold I already created?
  phrasing_ops: 7
  slug: dropbox-team-legal-holds-api
- baseURL: https://api.dropbox.com
  baseurl_source: declared
  description: The Team > Linked_apps API from Dropbox, for team > linked_apps.
  name: Dropbox Team > Linked_apps API
  phrasing_intents:
  - id: post2TeamLinkedAppsListMemberLinkedApps
    intent: List a member's linked apps
    question: Which third-party apps have a specific team member linked to their account?
  - id: post2TeamLinkedAppsListMembersLinkedApps
    intent: List linked apps across members
    question: Which apps have been linked across the whole team?
  - id: post2TeamLinkedAppsRevokeLinkedApp
    intent: Revoke one member's linked app
    question: How do I revoke a linked app for one team member?
  - id: post2TeamLinkedAppsRevokeLinkedAppBatch
    intent: Revoke several members' linked apps
    question: Can I revoke linked apps for a batch of team members at once?
  phrasing_ops: 4
  slug: dropbox-team-linked-apps-api
- baseURL: https://api.dropbox.com
  baseurl_source: declared
  description: The Team_log API from Dropbox, for team_log.
  name: Dropbox Team Log API
  phrasing_intents:
  - id: post2TeamLogGetEvents
    intent: Retrieve team audit events
    question: How do I pull the team's activity log for auditing in Dropbox?
  - id: post2TeamLogGetEventsContinue
    intent: Page through more team audit events
    question: How do I get the next page of team events after my first request returns has_more?
  phrasing_ops: 2
  slug: dropbox-team-log-api
- baseURL: https://api.dropbox.com
  baseurl_source: declared
  description: The Team > Member_space_limits API from Dropbox, for team > member_space_limits.
  name: Dropbox Team > Member_space_limits API
  phrasing_intents:
  - id: post2TeamMemberSpaceLimitsExcludedUsersAdd
    intent: Add users to the space limits excluded list
    question: How do I exempt certain users from team member space limits?
  - id: post2TeamMemberSpaceLimitsExcludedUsersList
    intent: List users excluded from space limits
    question: Which users are currently excluded from member space limits?
  - id: post2TeamMemberSpaceLimitsExcludedUsersListContinue
    intent: Continue listing excluded users
    question: How do I fetch the next page of users on the excluded list?
  - id: post2TeamMemberSpaceLimitsExcludedUsersRemove
    intent: Remove users from the space limits excluded list
    question: How do I stop excluding users from member space limits?
  - id: post2TeamMemberSpaceLimitsGetCustomQuota
    intent: Get custom quotas for users
    question: What custom quotas have been set for team members?
  - id: post2TeamMemberSpaceLimitsRemoveCustomQuota
    intent: Remove custom quotas for users
    question: How do I reset custom quotas back to the default?
  - id: post2TeamMemberSpaceLimitsSetCustomQuota
    intent: Set custom quotas for users
    question: How do I give certain users a custom storage quota?
  phrasing_ops: 7
  slug: dropbox-team-member-space-limits-api
- baseURL: https://api.dropbox.com
  baseurl_source: declared
  description: The Team Members API from Dropbox, for team members.
  name: Dropbox Team Members API
  phrasing_intents:
  - id: post2TeamMembersAdd
    intent: Add new members to the team
    question: How do I invite several new employees to join our Dropbox team at once?
  - id: post2TeamMembersAddJobStatusGet
    intent: Check a bulk add job's status
    question: Has the bulk invite of new members finished?
  - id: post2TeamMembersDeleteProfilePhoto
    intent: Remove a team member's profile photo
    question: Can I remove a team member's profile photo?
  - id: post2TeamMembersGetInfo
    intent: Look up several team members
    question: Can I fetch information about several team members by their IDs?
  - id: post2TeamMembersList
    intent: List all team members
    question: Who are the members of our team?
  - id: post2TeamMembersListContinue
    intent: Continue paginating team members
    question: How do I fetch the rest of the team members after the first page?
  - id: post2TeamMembersMoveFormerMemberFiles
    intent: Move files of a removed member
    question: How do I move the files of a former team member to someone else?
  - id: post2TeamMembersMoveFormerMemberFilesJobStatusCheck
    intent: Check a former-member file move job
    question: Has the transfer of a former member's files finished?
  phrasing_ops: 20
  slug: dropbox-team-members-api
- baseURL: https://api.dropbox.com
  baseurl_source: declared
  description: The Team > Namespaces API from Dropbox, for team > namespaces.
  name: Dropbox Team > Namespaces API
  phrasing_intents:
  - id: post2TeamNamespacesList
    intent: List team-accessible namespaces
    question: Which team folders, shared folders and home namespaces can admins see?
  - id: post2TeamNamespacesListContinue
    intent: Get the next page of team namespaces
    question: How do I page through all team-accessible namespaces after the first list call?
  phrasing_ops: 2
  slug: dropbox-team-namespaces-api
- baseURL: https://api.dropbox.com
  baseurl_source: declared
  description: The Team > Reports API from Dropbox, for team > reports.
  name: Dropbox Team > Reports API
  phrasing_intents:
  - id: post2TeamReportsGetActivity
    intent: Get team user activity reports
    question: How active are my team members across the whole company?
  - id: post2TeamReportsGetDevices
    intent: Get team device reports
    question: Which devices are linked to my team?
  - id: post2TeamReportsGetMembership
    intent: Get team membership reports
    question: Who is on my team right now?
  - id: post2TeamReportsGetStorage
    intent: Get team storage usage reports
    question: How much storage is my team using?
  phrasing_ops: 4
  slug: dropbox-team-reports-api
- baseURL: https://api.dropbox.com
  baseurl_source: declared
  description: The Team > Team_folder API from Dropbox, for team > team_folder.
  name: Dropbox Team > Team_folder API
  phrasing_intents:
  - id: post2TeamTeamFolderActivate
    intent: Activate an archived team folder
    question: How do I bring an archived team folder back into use?
  - id: post2TeamTeamFolderArchive
    intent: Archive a team folder
    question: How do I archive a team folder so no one can add members to it?
  - id: post2TeamTeamFolderArchiveCheck
    intent: Check an archived team folder job
    question: Has the asynchronous job to archive a team folder finished?
  - id: post2TeamTeamFolderCreate
    intent: Create a new team folder
    question: How do I create a new team folder with no members?
  - id: post2TeamTeamFolderGetInfo
    intent: Get team folder metadata
    question: How do I look up the metadata of a team folder?
  - id: post2TeamTeamFolderList
    intent: List all team folders
    question: Which team folders exist in our account?
  - id: post2TeamTeamFolderListContinue
    intent: Continue listing team folders
    question: How do I page through the rest of the team folder list?
  - id: post2TeamTeamFolderPermanentlyDelete
    intent: Permanently delete an archived team folder
    question: How do I permanently delete an archived team folder?
  phrasing_ops: 10
  slug: dropbox-team-team-folder-api
artifact_total: 545
asyncapis:
- description: ''
  name: Dropbox Webhooks
  slug: dropbox-webhooks
collections:
- collection_type: open
  name: Dropbox API Reference Account API
  slug: open-dropbox-account-api
- collection_type: open
  name: Dropbox API Reference Account Api App API
  slug: open-dropbox-api-app-api
- collection_type: open
  name: Dropbox API Reference Account Auth API
  slug: open-dropbox-auth-api
- collection_type: open
  name: Dropbox API Reference Account Bulk Send Job API
  slug: open-dropbox-bulk-send-job-api
- collection_type: open
  name: Dropbox API Reference Account Check API
  slug: open-dropbox-check-api
- collection_type: open
  name: Dropbox API Reference Account Contacts API
  slug: open-dropbox-contacts-api
- collection_type: open
  name: Dropbox API Reference Account Embedded API
  slug: open-dropbox-embedded-api
- collection_type: open
  name: Dropbox API Reference Account File_properties API
  slug: open-dropbox-file-properties-api
- collection_type: open
  name: Dropbox API Reference Account File_requests API
  slug: open-dropbox-file-requests-api
- collection_type: open
  name: Dropbox API Reference Account Files API
  slug: open-dropbox-files-api
- collection_type: open
  name: Dropbox API Reference Account OAuth API
  slug: open-dropbox-oauth-api
- collection_type: open
  name: Dropbox API Reference Account Report API
  slug: open-dropbox-report-api
- collection_type: open
  name: Dropbox API Reference Account Sharing API
  slug: open-dropbox-sharing-api
- collection_type: open
  name: Dropbox API Reference Account Signature Request API
  slug: open-dropbox-signature-request-api
- collection_type: open
  name: Dropbox API Reference Account Team API
  slug: open-dropbox-team-api
- collection_type: open
  name: Dropbox API Reference Account Team > Devices API
  slug: open-dropbox-team-devices-api
- collection_type: open
  name: Dropbox API Reference Account Team > Groups API
  slug: open-dropbox-team-groups-api
- collection_type: open
  name: Dropbox API Reference Account Team > Legal_holds API
  slug: open-dropbox-team-legal-holds-api
- collection_type: open
  name: Dropbox API Reference Account Team > Linked_apps API
  slug: open-dropbox-team-linked-apps-api
- collection_type: open
  name: Dropbox API Reference Account Team_log API
  slug: open-dropbox-team-log-api
- collection_type: open
  name: Dropbox API Reference Account Team > Member_space_limits API
  slug: open-dropbox-team-member-space-limits-api
- collection_type: open
  name: Dropbox API Reference Account Team > Members API
  slug: open-dropbox-team-members-api
- collection_type: open
  name: Dropbox API Reference Account Team > Namespaces API
  slug: open-dropbox-team-namespaces-api
- collection_type: open
  name: Dropbox API Reference Account Team > Reports API
  slug: open-dropbox-team-reports-api
- collection_type: open
  name: Dropbox API Reference Account Team > Team_folder API
  slug: open-dropbox-team-team-folder-api
- collection_type: open
  name: Dropbox API Reference Account Template API
  slug: open-dropbox-template-api
- collection_type: open
  name: Dropbox API Reference Account Unclaimed Draft API
  slug: open-dropbox-unclaimed-draft-api
- collection_type: open
  name: Dropbox API Reference Account Users API
  slug: open-dropbox-users-api
common:
- group: agent
  href: https://artifacts.apis.io/dropbox/mcp/dropbox-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dropbox-mcp.yml
- group: design
  href: https://artifacts.apis.io/dropbox/rules/dropbox-rules.yml
  title: ''
  type: Spectral
  url: rules/dropbox-rules.yml
- group: design
  href: https://artifacts.apis.io/dropbox/rules/dropbox-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/dropbox-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/dropbox/json-ld/dropbox-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dropbox-context.jsonld
- group: design
  href: https://artifacts.apis.io/dropbox/vocabulary/dropbox-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dropbox-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dropbox/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dropbox/asyncapi/dropbox-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dropbox-webhooks.yml
- group: design
  href: https://artifacts.apis.io/dropbox/data-model/dropbox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dropbox-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.dropbox.com/
- group: design
  href: https://artifacts.apis.io/dropbox/errors/dropbox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dropbox-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dropbox/conformance/dropbox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dropbox-conformance.yml
- group: other
  href: https://artifacts.apis.io/dropbox/overlays/dropbox-account-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dropbox-account-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dropbox/llms/dropbox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dropbox-llms.txt
- group: auth
  href: https://artifacts.apis.io/dropbox/well-known/dropbox-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dropbox-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/dropbox/well-known/dropbox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dropbox-well-known.yml
- group: other
  href: https://artifacts.apis.io/dropbox/hosts/dropbox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dropbox-hosts.yml
- group: build
  href: https://artifacts.apis.io/dropbox/integrations/dropbox-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dropbox-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dropbox/vendors/dropbox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dropbox-vendors.yml
- group: build
  href: https://artifacts.apis.io/dropbox/packages/dropbox-packages.yml
  title: ''
  type: Packages
  url: packages/dropbox-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dropbox.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dropbox.com/
- group: auth
  title: ''
  type: Security
  url: https://help.dropbox.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dropbox.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dropbox.com/plans
- group: company
  title: ''
  type: Newsroom
  url: https://www.dropbox.com/business/solutions/media
- group: start
  title: ''
  type: Login
  url: https://www.dropbox.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://dash.dropbox.com/resources/dash-chat-quick-start-guide
- group: docs
  title: ''
  type: Documentation
  url: https://help.dropbox.com/
- group: auth
  href: https://artifacts.apis.io/dropbox/scopes/dropbox-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dropbox-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/dropbox/plans/dropbox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dropbox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dropbox/rate-limits/dropbox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dropbox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dropbox/finops/dropbox-finops.yml
  title: ''
  type: FinOps
  url: finops/dropbox-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.dropbox.com/
- group: other
  href: https://artifacts.apis.io/dropbox/capabilities/dropbox-capability-edges.yml
  title: Dropbox Business Capability Map
  type: CapabilityMap
  url: capabilities/dropbox-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dropbox/agentic-access/dropbox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dropbox-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dropbox/security/dropbox-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dropbox-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dropbox/security/dropbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dropbox-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dropbox/authentication/dropbox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dropbox-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dropbox
- group: start
  title: ''
  type: Portal
  url: https://www.dropbox.com/developers
- group: operate
  title: ''
  type: Support
  url: https://www.dropbox.com/developers/support
- group: commercial
  title: ''
  type: Plans
  url: https://www.dropbox.com/plans
- group: start
  title: ''
  type: Signup
  url: https://www.dropbox.com/register
- group: docs
  title: ''
  type: Guides
  url: https://www.dropbox.com/developers/reference
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/dropbox/dropbox-api-spec/commits/main
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/dropbox
- group: build
  title: ''
  type: Community SDKs
  url: https://www.dropbox.com/developers/documentation/communitysdks
- group: company
  title: ''
  type: Blog
  url: https://blog.dropbox.com/
- group: other
  href: https://artifacts.apis.io/dropbox/compliance/dropbox-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dropbox-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dropbox/dropbox-ai-plugins
coverage:
  checked: '2026-12-08'
  detail: Fetched OpenAPI file from Dropbox GitHub repo is not a valid OpenAPI document for the provider.
  evidence:
  - status: 200
    url: https://raw.githubusercontent.com/dropbox/dropbox-api-spec/main/openapi/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-06-07T00:00:00.000Z'
description: Dropbox is a file hosting service operated by the American company Dropbox, Inc., headquartered in San Francisco, California, U.S. that offers cloud storage, file synchronization, personal cloud, and client software.
examples:
- key_count: 6
  name: Dropbox Post 2Accountset Profile Photo Example
  slug: dropbox-post-2accountset-profile-photo-example
- key_count: 6
  name: Dropbox Post 2Authtokenfrom Oauth1 Example
  slug: dropbox-post-2authtokenfrom-oauth1-example
- key_count: 6
  name: Dropbox Post 2Checkapp Example
  slug: dropbox-post-2checkapp-example
- key_count: 6
  name: Dropbox Post 2Checkuser Example
  slug: dropbox-post-2checkuser-example
- key_count: 6
  name: Dropbox Post 2File Propertiespropertiessearch Example
  slug: dropbox-post-2file-propertiespropertiessearch-example
- key_count: 6
  name: Dropbox Post 2File Propertiespropertiessearchcontinue Example
  slug: dropbox-post-2file-propertiespropertiessearchcontinue-example
- key_count: 6
  name: Dropbox Post 2File Propertiestemplatesadd For Team Example
  slug: dropbox-post-2file-propertiestemplatesadd-for-team-example
- key_count: 6
  name: Dropbox Post 2File Propertiestemplatesadd For User Example
  slug: dropbox-post-2file-propertiestemplatesadd-for-user-example
- key_count: 6
  name: Dropbox Post 2File Propertiestemplatesget For Team Example
  slug: dropbox-post-2file-propertiestemplatesget-for-team-example
- key_count: 6
  name: Dropbox Post 2File Propertiestemplatesget For User Example
  slug: dropbox-post-2file-propertiestemplatesget-for-user-example
- key_count: 6
  name: Dropbox Post 2File Propertiestemplateslist For Team Example
  slug: dropbox-post-2file-propertiestemplateslist-for-team-example
- key_count: 6
  name: Dropbox Post 2File Propertiestemplateslist For User Example
  slug: dropbox-post-2file-propertiestemplateslist-for-user-example
- key_count: 6
  name: Dropbox Post 2File Propertiestemplatesupdate For Team Example
  slug: dropbox-post-2file-propertiestemplatesupdate-for-team-example
- key_count: 6
  name: Dropbox Post 2File Propertiestemplatesupdate For User Example
  slug: dropbox-post-2file-propertiestemplatesupdate-for-user-example
- key_count: 6
  name: Dropbox Post 2File Requestscount Example
  slug: dropbox-post-2file-requestscount-example
- key_count: 6
  name: Dropbox Post 2File Requestscreate Example
  slug: dropbox-post-2file-requestscreate-example
- key_count: 6
  name: Dropbox Post 2File Requestsdelete All Closed Example
  slug: dropbox-post-2file-requestsdelete-all-closed-example
- key_count: 6
  name: Dropbox Post 2File Requestsdelete Example
  slug: dropbox-post-2file-requestsdelete-example
- key_count: 6
  name: Dropbox Post 2File Requestsget Example
  slug: dropbox-post-2file-requestsget-example
- key_count: 6
  name: Dropbox Post 2File Requestslist V2 Example
  slug: dropbox-post-2file-requestslist-v2-example
- key_count: 6
  name: Dropbox Post 2File Requestslistcontinue Example
  slug: dropbox-post-2file-requestslistcontinue-example
- key_count: 6
  name: Dropbox Post 2File Requestsupdate Example
  slug: dropbox-post-2file-requestsupdate-example
- key_count: 6
  name: Dropbox Post 2Filescopy Batch V2 Example
  slug: dropbox-post-2filescopy-batch-v2-example
- key_count: 6
  name: Dropbox Post 2Filescopy Batchcheck V2 Example
  slug: dropbox-post-2filescopy-batchcheck-v2-example
- key_count: 6
  name: Dropbox Post 2Filescopy Referenceget Example
  slug: dropbox-post-2filescopy-referenceget-example
- key_count: 6
  name: Dropbox Post 2Filescopy Referencesave Example
  slug: dropbox-post-2filescopy-referencesave-example
- key_count: 6
  name: Dropbox Post 2Filescopy V2 Example
  slug: dropbox-post-2filescopy-v2-example
- key_count: 6
  name: Dropbox Post 2Filescreate Folder Batch Example
  slug: dropbox-post-2filescreate-folder-batch-example
- key_count: 6
  name: Dropbox Post 2Filescreate Folder Batchcheck Example
  slug: dropbox-post-2filescreate-folder-batchcheck-example
- key_count: 6
  name: Dropbox Post 2Filescreate Folder V2 Example
  slug: dropbox-post-2filescreate-folder-v2-example
- key_count: 6
  name: Dropbox Post 2Filesdelete Batch Example
  slug: dropbox-post-2filesdelete-batch-example
- key_count: 6
  name: Dropbox Post 2Filesdelete Batchcheck Example
  slug: dropbox-post-2filesdelete-batchcheck-example
- key_count: 6
  name: Dropbox Post 2Filesdelete V2 Example
  slug: dropbox-post-2filesdelete-v2-example
- key_count: 6
  name: Dropbox Post 2Filesdownload Example
  slug: dropbox-post-2filesdownload-example
- key_count: 6
  name: Dropbox Post 2Filesdownload Zip Example
  slug: dropbox-post-2filesdownload-zip-example
- key_count: 6
  name: Dropbox Post 2Filesexport Example
  slug: dropbox-post-2filesexport-example
- key_count: 6
  name: Dropbox Post 2Filesget File Lock Batch Example
  slug: dropbox-post-2filesget-file-lock-batch-example
- key_count: 6
  name: Dropbox Post 2Filesget Metadata Example
  slug: dropbox-post-2filesget-metadata-example
- key_count: 6
  name: Dropbox Post 2Filesget Preview Example
  slug: dropbox-post-2filesget-preview-example
- key_count: 6
  name: Dropbox Post 2Filesget Temporary Link Example
  slug: dropbox-post-2filesget-temporary-link-example
- key_count: 6
  name: Dropbox Post 2Filesget Temporary Upload Link Example
  slug: dropbox-post-2filesget-temporary-upload-link-example
- key_count: 6
  name: Dropbox Post 2Filesget Thumbnail Batch Example
  slug: dropbox-post-2filesget-thumbnail-batch-example
- key_count: 6
  name: Dropbox Post 2Filesget Thumbnail V2 Example
  slug: dropbox-post-2filesget-thumbnail-v2-example
- key_count: 6
  name: Dropbox Post 2Fileslist Folder Example
  slug: dropbox-post-2fileslist-folder-example
- key_count: 6
  name: Dropbox Post 2Fileslist Foldercontinue Example
  slug: dropbox-post-2fileslist-foldercontinue-example
- key_count: 6
  name: Dropbox Post 2Fileslist Folderget Latest Cursor Example
  slug: dropbox-post-2fileslist-folderget-latest-cursor-example
- key_count: 6
  name: Dropbox Post 2Fileslist Folderlongpoll Example
  slug: dropbox-post-2fileslist-folderlongpoll-example
- key_count: 6
  name: Dropbox Post 2Fileslist Revisions Example
  slug: dropbox-post-2fileslist-revisions-example
- key_count: 6
  name: Dropbox Post 2Fileslock File Batch Example
  slug: dropbox-post-2fileslock-file-batch-example
- key_count: 6
  name: Dropbox Post 2Filesmove Batch V2 Example
  slug: dropbox-post-2filesmove-batch-v2-example
- key_count: 6
  name: Dropbox Post 2Filesmove Batchcheck V2 Example
  slug: dropbox-post-2filesmove-batchcheck-v2-example
- key_count: 6
  name: Dropbox Post 2Filesmove V2 Example
  slug: dropbox-post-2filesmove-v2-example
- key_count: 6
  name: Dropbox Post 2Filesrestore Example
  slug: dropbox-post-2filesrestore-example
- key_count: 6
  name: Dropbox Post 2Filessave Url Example
  slug: dropbox-post-2filessave-url-example
- key_count: 6
  name: Dropbox Post 2Filessave Urlcheck Job Status Example
  slug: dropbox-post-2filessave-urlcheck-job-status-example
- key_count: 6
  name: Dropbox Post 2Filessearch V2 Example
  slug: dropbox-post-2filessearch-v2-example
- key_count: 6
  name: Dropbox Post 2Filessearchcontinue V2 Example
  slug: dropbox-post-2filessearchcontinue-v2-example
- key_count: 6
  name: Dropbox Post 2Filesunlock File Batch Example
  slug: dropbox-post-2filesunlock-file-batch-example
- key_count: 6
  name: Dropbox Post 2Filesupload Example
  slug: dropbox-post-2filesupload-example
- key_count: 6
  name: Dropbox Post 2Filesupload Sessionfinish Batch Example
  slug: dropbox-post-2filesupload-sessionfinish-batch-example
- key_count: 6
  name: Dropbox Post 2Filesupload Sessionfinish Batchcheck Example
  slug: dropbox-post-2filesupload-sessionfinish-batchcheck-example
- key_count: 6
  name: Dropbox Post 2Filesupload Sessionfinish Example
  slug: dropbox-post-2filesupload-sessionfinish-example
- key_count: 6
  name: Dropbox Post 2Filesupload Sessionstart Example
  slug: dropbox-post-2filesupload-sessionstart-example
- key_count: 6
  name: Dropbox Post 2Sharingadd File Member Example
  slug: dropbox-post-2sharingadd-file-member-example
- key_count: 6
  name: Dropbox Post 2Sharingcheck Job Status Example
  slug: dropbox-post-2sharingcheck-job-status-example
- key_count: 6
  name: Dropbox Post 2Sharingcheck Remove Member Job Status Example
  slug: dropbox-post-2sharingcheck-remove-member-job-status-example
- key_count: 6
  name: Dropbox Post 2Sharingcheck Share Job Status Example
  slug: dropbox-post-2sharingcheck-share-job-status-example
- key_count: 6
  name: Dropbox Post 2Sharingget File Metadata Example
  slug: dropbox-post-2sharingget-file-metadata-example
- key_count: 6
  name: Dropbox Post 2Sharingget File Metadatabatch Example
  slug: dropbox-post-2sharingget-file-metadatabatch-example
- key_count: 6
  name: Dropbox Post 2Sharingget Folder Metadata Example
  slug: dropbox-post-2sharingget-folder-metadata-example
- key_count: 6
  name: Dropbox Post 2Sharingget Shared Link File Example
  slug: dropbox-post-2sharingget-shared-link-file-example
- key_count: 6
  name: Dropbox Post 2Sharingget Shared Link Metadata Example
  slug: dropbox-post-2sharingget-shared-link-metadata-example
- key_count: 6
  name: Dropbox Post 2Sharinglist File Members Example
  slug: dropbox-post-2sharinglist-file-members-example
- key_count: 6
  name: Dropbox Post 2Sharinglist File Membersbatch Example
  slug: dropbox-post-2sharinglist-file-membersbatch-example
- key_count: 6
  name: Dropbox Post 2Sharinglist File Memberscontinue Example
  slug: dropbox-post-2sharinglist-file-memberscontinue-example
- key_count: 6
  name: Dropbox Post 2Sharinglist Folder Memberscontinue Example
  slug: dropbox-post-2sharinglist-folder-memberscontinue-example
- key_count: 6
  name: Dropbox Post 2Sharinglist Folders Example
  slug: dropbox-post-2sharinglist-folders-example
- key_count: 6
  name: Dropbox Post 2Sharinglist Folderscontinue Example
  slug: dropbox-post-2sharinglist-folderscontinue-example
- key_count: 6
  name: Dropbox Post 2Sharinglist Mountable Folders Example
  slug: dropbox-post-2sharinglist-mountable-folders-example
- key_count: 6
  name: Dropbox Post 2Sharinglist Mountable Folderscontinue Example
  slug: dropbox-post-2sharinglist-mountable-folderscontinue-example
- key_count: 6
  name: Dropbox Post 2Sharinglist Received Files Example
  slug: dropbox-post-2sharinglist-received-files-example
- key_count: 6
  name: Dropbox Post 2Sharinglist Received Filescontinue Example
  slug: dropbox-post-2sharinglist-received-filescontinue-example
- key_count: 6
  name: Dropbox Post 2Sharinglist Shared Links Example
  slug: dropbox-post-2sharinglist-shared-links-example
- key_count: 6
  name: Dropbox Post 2Sharingmodify Shared Link Settings Example
  slug: dropbox-post-2sharingmodify-shared-link-settings-example
- key_count: 6
  name: Dropbox Post 2Sharingmount Folder Example
  slug: dropbox-post-2sharingmount-folder-example
- key_count: 6
  name: Dropbox Post 2Sharingrelinquish Folder Membership Example
  slug: dropbox-post-2sharingrelinquish-folder-membership-example
- key_count: 6
  name: Dropbox Post 2Sharingremove File Member 2 Example
  slug: dropbox-post-2sharingremove-file-member-2-example
- key_count: 6
  name: Dropbox Post 2Sharingremove Folder Member Example
  slug: dropbox-post-2sharingremove-folder-member-example
- key_count: 6
  name: Dropbox Post 2Sharingset Access Inheritance Example
  slug: dropbox-post-2sharingset-access-inheritance-example
- key_count: 6
  name: Dropbox Post 2Sharingshare Folder Example
  slug: dropbox-post-2sharingshare-folder-example
- key_count: 6
  name: Dropbox Post 2Sharingunshare Folder Example
  slug: dropbox-post-2sharingunshare-folder-example
- key_count: 6
  name: Dropbox Post 2Sharingupdate File Member Example
  slug: dropbox-post-2sharingupdate-file-member-example
- key_count: 6
  name: Dropbox Post 2Sharingupdate Folder Member Example
  slug: dropbox-post-2sharingupdate-folder-member-example
- key_count: 6
  name: Dropbox Post 2Sharingupdate Folder Policy Example
  slug: dropbox-post-2sharingupdate-folder-policy-example
- key_count: 6
  name: Dropbox Post 2Team Logget Events Example
  slug: dropbox-post-2team-logget-events-example
- key_count: 6
  name: Dropbox Post 2Team Logget Eventscontinue Example
  slug: dropbox-post-2team-logget-eventscontinue-example
- key_count: 6
  name: Dropbox Post 2Teamfeaturesget Values Example
  slug: dropbox-post-2teamfeaturesget-values-example
- key_count: 6
  name: Dropbox Post 2Teamget Info Example
  slug: dropbox-post-2teamget-info-example
- key_count: 6
  name: Dropbox Post 2Teamgroupscreate Example
  slug: dropbox-post-2teamgroupscreate-example
- key_count: 6
  name: Dropbox Post 2Teamgroupsdelete Example
  slug: dropbox-post-2teamgroupsdelete-example
- key_count: 6
  name: Dropbox Post 2Teamgroupsget Info Example
  slug: dropbox-post-2teamgroupsget-info-example
- key_count: 6
  name: Dropbox Post 2Teamgroupsjob Statusget Example
  slug: dropbox-post-2teamgroupsjob-statusget-example
- key_count: 6
  name: Dropbox Post 2Teamgroupslist Example
  slug: dropbox-post-2teamgroupslist-example
- key_count: 6
  name: Dropbox Post 2Teamgroupslistcontinue Example
  slug: dropbox-post-2teamgroupslistcontinue-example
- key_count: 6
  name: Dropbox Post 2Teamgroupsmembersadd Example
  slug: dropbox-post-2teamgroupsmembersadd-example
- key_count: 6
  name: Dropbox Post 2Teamgroupsmemberslist Example
  slug: dropbox-post-2teamgroupsmemberslist-example
- key_count: 6
  name: Dropbox Post 2Teamgroupsmemberslistcontinue Example
  slug: dropbox-post-2teamgroupsmemberslistcontinue-example
- key_count: 6
  name: Dropbox Post 2Teamgroupsmembersremove Example
  slug: dropbox-post-2teamgroupsmembersremove-example
- key_count: 6
  name: Dropbox Post 2Teamgroupsmembersset Access Type Example
  slug: dropbox-post-2teamgroupsmembersset-access-type-example
- key_count: 6
  name: Dropbox Post 2Teamgroupsupdate Example
  slug: dropbox-post-2teamgroupsupdate-example
- key_count: 6
  name: Dropbox Post 2Teamlegal Holdscreate Policy Example
  slug: dropbox-post-2teamlegal-holdscreate-policy-example
- key_count: 6
  name: Dropbox Post 2Teamlegal Holdsget Policy Example
  slug: dropbox-post-2teamlegal-holdsget-policy-example
- key_count: 6
  name: Dropbox Post 2Teamlegal Holdslist Held Revisions Continue Example
  slug: dropbox-post-2teamlegal-holdslist-held-revisions-continue-example
- key_count: 6
  name: Dropbox Post 2Teamlegal Holdslist Held Revisions Example
  slug: dropbox-post-2teamlegal-holdslist-held-revisions-example
- key_count: 6
  name: Dropbox Post 2Teamlegal Holdslist Policies Example
  slug: dropbox-post-2teamlegal-holdslist-policies-example
- key_count: 6
  name: Dropbox Post 2Teamlegal Holdsupdate Policy Example
  slug: dropbox-post-2teamlegal-holdsupdate-policy-example
- key_count: 6
  name: Dropbox Post 2Teammember Space Limitsexcluded Usersadd Example
  slug: dropbox-post-2teammember-space-limitsexcluded-usersadd-example
- key_count: 6
  name: Dropbox Post 2Teammember Space Limitsexcluded Userslist Example
  slug: dropbox-post-2teammember-space-limitsexcluded-userslist-example
- key_count: 6
  name: Dropbox Post 2Teammember Space Limitsexcluded Userslistcontinue Example
  slug: dropbox-post-2teammember-space-limitsexcluded-userslistcontinue-example
- key_count: 6
  name: Dropbox Post 2Teammember Space Limitsexcluded Usersremove Example
  slug: dropbox-post-2teammember-space-limitsexcluded-usersremove-example
- key_count: 6
  name: Dropbox Post 2Teammember Space Limitsget Custom Quota Example
  slug: dropbox-post-2teammember-space-limitsget-custom-quota-example
- key_count: 6
  name: Dropbox Post 2Teammember Space Limitsremove Custom Quota Example
  slug: dropbox-post-2teammember-space-limitsremove-custom-quota-example
- key_count: 6
  name: Dropbox Post 2Teammember Space Limitsset Custom Quota Example
  slug: dropbox-post-2teammember-space-limitsset-custom-quota-example
- key_count: 6
  name: Dropbox Post 2Teammembersadd Example
  slug: dropbox-post-2teammembersadd-example
- key_count: 6
  name: Dropbox Post 2Teammembersaddjob Statusget Example
  slug: dropbox-post-2teammembersaddjob-statusget-example
- key_count: 6
  name: Dropbox Post 2Teammembersdelete Profile Photo Example
  slug: dropbox-post-2teammembersdelete-profile-photo-example
- key_count: 6
  name: Dropbox Post 2Teammembersget Info Example
  slug: dropbox-post-2teammembersget-info-example
- key_count: 6
  name: Dropbox Post 2Teammemberslist Example
  slug: dropbox-post-2teammemberslist-example
- key_count: 6
  name: Dropbox Post 2Teammemberslistcontinue Example
  slug: dropbox-post-2teammemberslistcontinue-example
- key_count: 6
  name: Dropbox Post 2Teammembersmove Former Member Files Example
  slug: dropbox-post-2teammembersmove-former-member-files-example
- key_count: 6
  name: Dropbox Post 2Teammembersmove Former Member Filesjob Statuscheck Example
  slug: dropbox-post-2teammembersmove-former-member-filesjob-statuscheck-example
- key_count: 6
  name: Dropbox Post 2Teammembersremove Example
  slug: dropbox-post-2teammembersremove-example
- key_count: 6
  name: Dropbox Post 2Teammembersremovejob Statusget Example
  slug: dropbox-post-2teammembersremovejob-statusget-example
- key_count: 6
  name: Dropbox Post 2Teammemberssecondary Emailsadd Example
  slug: dropbox-post-2teammemberssecondary-emailsadd-example
- key_count: 6
  name: Dropbox Post 2Teammemberssecondary Emailsdelete Example
  slug: dropbox-post-2teammemberssecondary-emailsdelete-example
- key_count: 6
  name: Dropbox Post 2Teammemberssecondary Emailsresend Verification Emails Example
  slug: dropbox-post-2teammemberssecondary-emailsresend-verification-emails-example
- key_count: 6
  name: Dropbox Post 2Teammembersset Admin Permissions Example
  slug: dropbox-post-2teammembersset-admin-permissions-example
- key_count: 6
  name: Dropbox Post 2Teammembersset Profile Example
  slug: dropbox-post-2teammembersset-profile-example
- key_count: 6
  name: Dropbox Post 2Teammembersset Profile Photo Example
  slug: dropbox-post-2teammembersset-profile-photo-example
- key_count: 6
  name: Dropbox Post 2Teamnamespaceslist Example
  slug: dropbox-post-2teamnamespaceslist-example
- key_count: 6
  name: Dropbox Post 2Teamnamespaceslistcontinue Example
  slug: dropbox-post-2teamnamespaceslistcontinue-example
- key_count: 6
  name: Dropbox Post 2Teamteam Folderactivate Example
  slug: dropbox-post-2teamteam-folderactivate-example
- key_count: 6
  name: Dropbox Post 2Teamteam Folderarchive Example
  slug: dropbox-post-2teamteam-folderarchive-example
- key_count: 6
  name: Dropbox Post 2Teamteam Folderarchivecheck Example
  slug: dropbox-post-2teamteam-folderarchivecheck-example
- key_count: 6
  name: Dropbox Post 2Teamteam Foldercreate Example
  slug: dropbox-post-2teamteam-foldercreate-example
- key_count: 6
  name: Dropbox Post 2Teamteam Folderlist Example
  slug: dropbox-post-2teamteam-folderlist-example
- key_count: 6
  name: Dropbox Post 2Teamteam Folderlistcontinue Example
  slug: dropbox-post-2teamteam-folderlistcontinue-example
- key_count: 6
  name: Dropbox Post 2Teamteam Folderrename Example
  slug: dropbox-post-2teamteam-folderrename-example
- key_count: 6
  name: Dropbox Post 2Teamteam Folderupdate Sync Settings Example
  slug: dropbox-post-2teamteam-folderupdate-sync-settings-example
- key_count: 6
  name: Dropbox Post 2Teamtokenget Authenticated Admin Example
  slug: dropbox-post-2teamtokenget-authenticated-admin-example
- key_count: 6
  name: Dropbox Post 2Usersfeaturesget Values Example
  slug: dropbox-post-2usersfeaturesget-values-example
- key_count: 6
  name: Dropbox Post 2Usersget Account Batch Example
  slug: dropbox-post-2usersget-account-batch-example
- key_count: 6
  name: Dropbox Post 2Usersget Account Example
  slug: dropbox-post-2usersget-account-example
- key_count: 6
  name: Dropbox Post 2Usersget Current Account Example
  slug: dropbox-post-2usersget-current-account-example
- key_count: 6
  name: Dropbox Post 2Usersget Space Usage Example
  slug: dropbox-post-2usersget-space-usage-example
features:
- Standard at $15/user/mo with 3 TB pooled storage
- Advanced at $24/user/mo with 15 TB and end-to-end encryption
- 180-day (Standard) or 1-year (Advanced) deleted-file recovery
- 100 GB Transfer for large file delivery
- Dropbox Sign integrated PDF signatures
- REST API at api.dropboxapi.com/2/
- Default 1,200 req/min per app rate limit
- OAuth 2.0 with team and individual scopes
- Webhooks for file change notifications
- List folder with cursor-based pagination
- Paper for collaborative documents
- Capture for screen recording
- Replay for video review
- Tiered admin (Advanced)
- SSO, SCIM provisioning (Advanced)
- Compliance tracking and EKM (Advanced)
finops:
- has_sources: true
  method: derived
  name: Dropbox Finops
  primary_unit: user
  service_category: ''
  slug: dropbox-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dropbox.png
json_schemas:
- name: AccountCreateRequest
  property_count: 4
  slug: dropbox-account-create-request
- name: AccountCreateResponse
  property_count: 3
  slug: dropbox-account-create-response
- name: AccountGetResponse
  property_count: 2
  slug: dropbox-account-get-response
- name: AccountUpdateRequest
  property_count: 3
  slug: dropbox-account-update-request
- name: AccountVerifyRequest
  property_count: 1
  slug: dropbox-account-verify-request
- name: AccountVerifyResponse
  property_count: 2
  slug: dropbox-account-verify-response
- name: AccountCreateRequest
  property_count: 4
  slug: dropbox-accountcreaterequest
- name: AccountCreateResponse
  property_count: 3
  slug: dropbox-accountcreateresponse
- name: AccountGetResponse
  property_count: 2
  slug: dropbox-accountgetresponse
- name: AccountResponse
  property_count: 10
  slug: dropbox-accountresponse
- name: AccountResponseQuotas
  property_count: 5
  slug: dropbox-accountresponsequotas
- name: AccountUpdateRequest
  property_count: 3
  slug: dropbox-accountupdaterequest
- name: AccountVerifyRequest
  property_count: 1
  slug: dropbox-accountverifyrequest
- name: AccountVerifyResponse
  property_count: 2
  slug: dropbox-accountverifyresponse
- name: AccountVerifyResponseAccount
  property_count: 1
  slug: dropbox-accountverifyresponseaccount
- name: ApiAppCreateRequest
  property_count: 7
  slug: dropbox-api-app-create-request
- name: ApiAppGetResponse
  property_count: 2
  slug: dropbox-api-app-get-response
- name: ApiAppListResponse
  property_count: 3
  slug: dropbox-api-app-list-response
- name: ApiAppUpdateRequest
  property_count: 7
  slug: dropbox-api-app-update-request
- name: ApiAppCreateRequest
  property_count: 7
  slug: dropbox-apiappcreaterequest
- name: ApiAppGetResponse
  property_count: 2
  slug: dropbox-apiappgetresponse
- name: ApiAppListResponse
  property_count: 3
  slug: dropbox-apiapplistresponse
- name: ApiAppResponse
  property_count: 10
  slug: dropbox-apiappresponse
- name: ApiAppResponseOAuth
  property_count: 4
  slug: dropbox-apiappresponseoauth
- name: ApiAppResponseOptions
  property_count: 1
  slug: dropbox-apiappresponseoptions
- name: ApiAppResponseOwnerAccount
  property_count: 2
  slug: dropbox-apiappresponseowneraccount
- name: ApiAppResponseWhiteLabelingOptions
  property_count: 14
  slug: dropbox-apiappresponsewhitelabelingoptions
- name: ApiAppUpdateRequest
  property_count: 7
  slug: dropbox-apiappupdaterequest
- name: auth_apiv2.TokenFromOAuth1Arg
  property_count: 2
  slug: dropbox-auth-apiv2-token-from-oauth1-arg
- name: auth_apiv2.TokenFromOAuth1Result
  property_count: 1
  slug: dropbox-auth-apiv2-token-from-oauth1-result
- name: BulkSendJobGetResponse
  property_count: 4
  slug: dropbox-bulk-send-job-get-response
- name: BulkSendJobListResponse
  property_count: 3
  slug: dropbox-bulk-send-job-list-response
- name: BulkSendJobGetResponse
  property_count: 4
  slug: dropbox-bulksendjobgetresponse
- name: BulkSendJobGetResponseSignatureRequests
  property_count: 1
  slug: dropbox-bulksendjobgetresponsesignaturerequests
- name: BulkSendJobListResponse
  property_count: 3
  slug: dropbox-bulksendjoblistresponse
- name: BulkSendJobResponse
  property_count: 4
  slug: dropbox-bulksendjobresponse
- name: BulkSendJobSendResponse
  property_count: 2
  slug: dropbox-bulksendjobsendresponse
- name: DocumentFieldDetectionRequest
  property_count: 4
  slug: dropbox-document-field-detection-request
- name: DocumentFieldDetectionResponse
  property_count: 2
  slug: dropbox-document-field-detection-response
- name: EmbeddedEditUrlRequest
  property_count: 10
  slug: dropbox-embedded-edit-url-request
- name: EmbeddedEditUrlResponse
  property_count: 2
  slug: dropbox-embedded-edit-url-response
- name: EmbeddedSignUrlResponse
  property_count: 2
  slug: dropbox-embedded-sign-url-response
- name: EmbeddedEditUrlRequest
  property_count: 10
  slug: dropbox-embeddedediturlrequest
- name: EmbeddedEditUrlResponse
  property_count: 2
  slug: dropbox-embeddedediturlresponse
- name: EmbeddedEditUrlResponseEmbedded
  property_count: 2
  slug: dropbox-embeddedediturlresponseembedded
- name: EmbeddedSignUrlResponse
  property_count: 2
  slug: dropbox-embeddedsignurlresponse
- name: EmbeddedSignUrlResponseEmbedded
  property_count: 2
  slug: dropbox-embeddedsignurlresponseembedded
- name: ErrorResponse
  property_count: 1
  slug: dropbox-errorresponse
- name: ErrorResponseError
  property_count: 3
  slug: dropbox-errorresponseerror
- name: EventCallbackRequest
  property_count: 4
  slug: dropbox-eventcallbackrequest
- name: EventCallbackRequestEvent
  property_count: 4
  slug: dropbox-eventcallbackrequestevent
- name: EventCallbackRequestEventMetadata
  property_count: 4
  slug: dropbox-eventcallbackrequesteventmetadata
- name: FaxGetResponse
  property_count: 2
  slug: dropbox-fax-get-response
- name: FaxLineAddUserRequest
  property_count: 3
  slug: dropbox-fax-line-add-user-request
- name: FaxLineAreaCodeGetResponse
  property_count: 1
  slug: dropbox-fax-line-area-code-get-response
- name: FaxLineCreateRequest
  property_count: 4
  slug: dropbox-fax-line-create-request
- name: FaxLineListResponse
  property_count: 3
  slug: dropbox-fax-line-list-response
- name: FaxLineRemoveUserRequest
  property_count: 3
  slug: dropbox-fax-line-remove-user-request
- name: FaxLineResponse
  property_count: 2
  slug: dropbox-fax-line-response
- name: FaxListResponse
  property_count: 2
  slug: dropbox-fax-list-response
- name: FaxSendRequest
  property_count: 9
  slug: dropbox-fax-send-request
- name: file_properties.AddPropertiesArg
  property_count: 2
  slug: dropbox-file-properties-add-properties-arg
- name: file_properties.AddTemplateArg
  property_count: 3
  slug: dropbox-file-properties-add-template-arg
- name: file_properties.AddTemplateResult
  property_count: 1
  slug: dropbox-file-properties-add-template-result
- name: file_properties.GetTemplateArg
  property_count: 1
  slug: dropbox-file-properties-get-template-arg
- name: file_properties.ListTemplateResult
  property_count: 1
  slug: dropbox-file-properties-list-template-result
- name: file_properties.OverwritePropertyGroupArg
  property_count: 2
  slug: dropbox-file-properties-overwrite-property-group-arg
- name: file_properties.PropertiesSearchArg
  property_count: 2
  slug: dropbox-file-properties-properties-search-arg
- name: file_properties.PropertiesSearchResult
  property_count: 2
  slug: dropbox-file-properties-properties-search-result
- name: file_properties.RemovePropertiesArg
  property_count: 2
  slug: dropbox-file-properties-remove-properties-arg
- name: file_properties.UpdateTemplateArg
  property_count: 4
  slug: dropbox-file-properties-update-template-arg
- name: file_properties.UpdateTemplateResult
  property_count: 1
  slug: dropbox-file-properties-update-template-result
- name: file_requests_apiv2.CreateFileRequestArgs
  property_count: 6
  slug: dropbox-file-requests-apiv2-create-file-request-args
- name: file_requests_apiv2.DeleteAllClosedFileRequestsResult
  property_count: 1
  slug: dropbox-file-requests-apiv2-delete-all-closed-file-requests-result
- name: file_requests_apiv2.FileRequest
  property_count: 10
  slug: dropbox-file-requests-apiv2-file-request
- name: file_requests_apiv2.ListFileRequestsResult
  property_count: 1
  slug: dropbox-file-requests-apiv2-list-file-requests-result
- name: file_requests_apiv2.ListFileRequestsV2Result
  property_count: 3
  slug: dropbox-file-requests-apiv2-list-file-requests-v2-result
- name: file_requests_apiv2.UpdateFileRequestArgs
  property_count: 6
  slug: dropbox-file-requests-apiv2-update-file-request-args
- name: FileResponse
  property_count: 2
  slug: dropbox-fileresponse
- name: FileResponseDataUri
  property_count: 1
  slug: dropbox-fileresponsedatauri
- name: files.FileMetadata
  property_count: 20
  slug: dropbox-files-file-metadata
- name: files.FolderMetadata
  property_count: 9
  slug: dropbox-files-folder-metadata
- name: files.Metadata
  property_count: 0
  slug: dropbox-files-metadata
- name: files.PaperCreateResult
  property_count: 4
  slug: dropbox-files-paper-create-result
- name: files.RelocationBatchLaunch
  property_count: 0
  slug: dropbox-files-relocation-batch-launch
- name: files.SearchResult
  property_count: 3
  slug: dropbox-files-search-result
- name: files.UploadSessionFinishBatchArg
  property_count: 1
  slug: dropbox-files-upload-session-finish-batch-arg
- name: files.UploadSessionFinishBatchLaunch
  property_count: 0
  slug: dropbox-files-upload-session-finish-batch-launch
- name: files.UploadSessionFinishBatchResult
  property_count: 1
  slug: dropbox-files-upload-session-finish-batch-result
- name: files.UploadSessionStartBatchArg
  property_count: 2
  slug: dropbox-files-upload-session-start-batch-arg
- name: files.UploadSessionStartBatchResult
  property_count: 1
  slug: dropbox-files-upload-session-start-batch-result
- name: ListInfoResponse
  property_count: 4
  slug: dropbox-listinforesponse
- name: OAuthTokenGenerateRequest
  property_count: 5
  slug: dropbox-oauthtokengeneraterequest
- name: OAuthTokenRefreshRequest
  property_count: 2
  slug: dropbox-oauthtokenrefreshrequest
- name: OAuthTokenResponse
  property_count: 5
  slug: dropbox-oauthtokenresponse
- name: openid.UserInfoArgs
  property_count: 0
  slug: dropbox-openid-user-info-args
- name: openid.UserInfoResult
  property_count: 6
  slug: dropbox-openid-user-info-result
- name: paper_apiv2.AddPaperDocUser
  property_count: 4
  slug: dropbox-paper-apiv2-add-paper-doc-user
- name: paper_apiv2.GetDocMetadataArg
  property_count: 2
  slug: dropbox-paper-apiv2-get-doc-metadata-arg
- name: paper_apiv2.ListPaperDocsArgs
  property_count: 5
  slug: dropbox-paper-apiv2-list-paper-docs-args
- name: paper_apiv2.ListPaperDocsResponse
  property_count: 3
  slug: dropbox-paper-apiv2-list-paper-docs-response
- name: paper_apiv2.ListUsersOnFolderResponse
  property_count: 4
  slug: dropbox-paper-apiv2-list-users-on-folder-response
- name: paper_apiv2.ListUsersOnPaperDocResponse
  property_count: 5
  slug: dropbox-paper-apiv2-list-users-on-paper-doc-response
- name: paper_apiv2.PaperDocGetMetadataResult
  property_count: 8
  slug: dropbox-paper-apiv2-paper-doc-get-metadata-result
- name: paper_apiv2.PaperFolderCreateArg
  property_count: 3
  slug: dropbox-paper-apiv2-paper-folder-create-arg
- name: ReportCreateRequest
  property_count: 3
  slug: dropbox-report-create-request
- name: ReportCreateResponse
  property_count: 2
  slug: dropbox-report-create-response
- name: ReportCreateRequest
  property_count: 3
  slug: dropbox-reportcreaterequest
- name: ReportCreateResponse
  property_count: 2
  slug: dropbox-reportcreateresponse
- name: ReportResponse
  property_count: 4
  slug: dropbox-reportresponse
- name: sharing_apiv2.CreateSharedLinkArg
  property_count: 3
  slug: dropbox-sharing-apiv2-create-shared-link-arg
- name: sharing_apiv2.CreateSharedLinkWithSettingsArg
  property_count: 2
  slug: dropbox-sharing-apiv2-create-shared-link-with-settings-arg
- name: sharing_apiv2.GetSharedLinksArg
  property_count: 1
  slug: dropbox-sharing-apiv2-get-shared-links-arg
- name: sharing_apiv2.GetSharedLinksResult
  property_count: 1
  slug: dropbox-sharing-apiv2-get-shared-links-result
- name: sharing_apiv2.ListFolderMembersArgs
  property_count: 4
  slug: dropbox-sharing-apiv2-list-folder-members-args
- name: sharing_apiv2.PathLinkMetadata
  property_count: 4
  slug: dropbox-sharing-apiv2-path-link-metadata
- name: sharing_apiv2.SharedFileMetadata
  property_count: 14
  slug: dropbox-sharing-apiv2-shared-file-metadata
- name: sharing_apiv2.SharedFolderMembers
  property_count: 4
  slug: dropbox-sharing-apiv2-shared-folder-members
- name: sharing_apiv2.SharedLinkMetadata
  property_count: 0
  slug: dropbox-sharing-apiv2-shared-link-metadata
- name: sharing_apiv2.UpdateFilePolicyArg
  property_count: 4
  slug: dropbox-sharing-apiv2-update-file-policy-arg
- name: SignatureRequestBulkCreateEmbeddedWithTemplateRequest
  property_count: 14
  slug: dropbox-signature-request-bulk-create-embedded-with-template-request
- name: SignatureRequestBulkSendWithTemplateRequest
  property_count: 14
  slug: dropbox-signature-request-bulk-send-with-template-request
- name: SignatureRequestCreateEmbeddedRequest
  property_count: 25
  slug: dropbox-signature-request-create-embedded-request
- name: SignatureRequestEditEmbeddedRequest
  property_count: 25
  slug: dropbox-signature-request-edit-embedded-request
- name: SignatureRequestEditRequest
  property_count: 26
  slug: dropbox-signature-request-edit-request
- name: SignatureRequestSendRequest
  property_count: 26
  slug: dropbox-signature-request-send-request
- name: SignatureRequestBulkCreateEmbeddedWithTemplateRequest
  property_count: 13
  slug: dropbox-signaturerequestbulkcreateembeddedwithtemplaterequest
- name: SignatureRequestBulkSendWithTemplateRequest
  property_count: 13
  slug: dropbox-signaturerequestbulksendwithtemplaterequest
- name: SignatureRequestCreateEmbeddedRequest
  property_count: 24
  slug: dropbox-signaturerequestcreateembeddedrequest
- name: SignatureRequestCreateEmbeddedWithTemplateRequest
  property_count: 15
  slug: dropbox-signaturerequestcreateembeddedwithtemplaterequest
- name: SignatureRequestEditEmbeddedRequest
  property_count: 24
  slug: dropbox-signaturerequesteditembeddedrequest
- name: SignatureRequestEditEmbeddedWithTemplateRequest
  property_count: 15
  slug: dropbox-signaturerequesteditembeddedwithtemplaterequest
- name: SignatureRequestEditRequest
  property_count: 26
  slug: dropbox-signaturerequesteditrequest
- name: SignatureRequestEditWithTemplateRequest
  property_count: 17
  slug: dropbox-signaturerequesteditwithtemplaterequest
- name: SignatureRequestGetResponse
  property_count: 2
  slug: dropbox-signaturerequestgetresponse
- name: SignatureRequestListResponse
  property_count: 3
  slug: dropbox-signaturerequestlistresponse
- name: SignatureRequestRemindRequest
  property_count: 2
  slug: dropbox-signaturerequestremindrequest
- name: SignatureRequestResponse
  property_count: 25
  slug: dropbox-signaturerequestresponse
- name: SignatureRequestResponseAttachment
  property_count: 6
  slug: dropbox-signaturerequestresponseattachment
- name: SignatureRequestResponseCustomFieldBase
  property_count: 5
  slug: dropbox-signaturerequestresponsecustomfieldbase
- name: SignatureRequestResponseCustomFieldCheckbox
  property_count: 2
  slug: dropbox-signaturerequestresponsecustomfieldcheckbox
- name: SignatureRequestResponseCustomFieldText
  property_count: 2
  slug: dropbox-signaturerequestresponsecustomfieldtext
- name: SignatureRequestResponseCustomFieldTypeEnum
  property_count: 0
  slug: dropbox-signaturerequestresponsecustomfieldtypeenum
- name: SignatureRequestResponseDataBase
  property_count: 5
  slug: dropbox-signaturerequestresponsedatabase
- name: SignatureRequestResponseDataTypeEnum
  property_count: 0
  slug: dropbox-signaturerequestresponsedatatypeenum
- name: SignatureRequestResponseDataValueCheckbox
  property_count: 2
  slug: dropbox-signaturerequestresponsedatavaluecheckbox
- name: SignatureRequestResponseDataValueCheckboxMerge
  property_count: 2
  slug: dropbox-signaturerequestresponsedatavaluecheckboxmerge
- name: SignatureRequestResponseDataValueDateSigned
  property_count: 2
  slug: dropbox-signaturerequestresponsedatavaluedatesigned
- name: SignatureRequestResponseDataValueDropdown
  property_count: 2
  slug: dropbox-signaturerequestresponsedatavaluedropdown
- name: SignatureRequestResponseDataValueInitials
  property_count: 2
  slug: dropbox-signaturerequestresponsedatavalueinitials
- name: SignatureRequestResponseDataValueRadio
  property_count: 2
  slug: dropbox-signaturerequestresponsedatavalueradio
- name: SignatureRequestResponseDataValueSignature
  property_count: 2
  slug: dropbox-signaturerequestresponsedatavaluesignature
- name: SignatureRequestResponseDataValueText
  property_count: 2
  slug: dropbox-signaturerequestresponsedatavaluetext
- name: SignatureRequestResponseDataValueTextMerge
  property_count: 2
  slug: dropbox-signaturerequestresponsedatavaluetextmerge
- name: SignatureRequestResponseSignatures
  property_count: 19
  slug: dropbox-signaturerequestresponsesignatures
- name: SignatureRequestSendRequest
  property_count: 26
  slug: dropbox-signaturerequestsendrequest
- name: SignatureRequestSendWithTemplateRequest
  property_count: 17
  slug: dropbox-signaturerequestsendwithtemplaterequest
- name: SignatureRequestUpdateRequest
  property_count: 4
  slug: dropbox-signaturerequestupdaterequest
- name: SubAttachment
  property_count: 4
  slug: dropbox-subattachment
- name: SubBulkSignerList
  property_count: 2
  slug: dropbox-subbulksignerlist
- name: SubBulkSignerListCustomField
  property_count: 2
  slug: dropbox-subbulksignerlistcustomfield
- name: SubCC
  property_count: 2
  slug: dropbox-subcc
- name: SubCustomField
  property_count: 4
  slug: dropbox-subcustomfield
- name: SubEditorOptions
  property_count: 2
  slug: dropbox-subeditoroptions
- name: SubFieldOptions
  property_count: 1
  slug: dropbox-subfieldoptions
- name: SubFormFieldGroup
  property_count: 3
  slug: dropbox-subformfieldgroup
- name: SubFormFieldRule
  property_count: 4
  slug: dropbox-subformfieldrule
- name: SubFormFieldRuleAction
  property_count: 4
  slug: dropbox-subformfieldruleaction
- name: SubFormFieldRuleTrigger
  property_count: 4
  slug: dropbox-subformfieldruletrigger
- name: SubFormFieldsPerDocumentBase
  property_count: 11
  slug: dropbox-subformfieldsperdocumentbase
- name: SubFormFieldsPerDocumentCheckbox
  property_count: 3
  slug: dropbox-subformfieldsperdocumentcheckbox
- name: SubFormFieldsPerDocumentCheckboxMerge
  property_count: 1
  slug: dropbox-subformfieldsperdocumentcheckboxmerge
- name: SubFormFieldsPerDocumentDateSigned
  property_count: 3
  slug: dropbox-subformfieldsperdocumentdatesigned
- name: SubFormFieldsPerDocumentDropdown
  property_count: 5
  slug: dropbox-subformfieldsperdocumentdropdown
- name: SubFormFieldsPerDocumentFontEnum
  property_count: 0
  slug: dropbox-subformfieldsperdocumentfontenum
- name: SubFormFieldsPerDocumentHyperlink
  property_count: 5
  slug: dropbox-subformfieldsperdocumenthyperlink
- name: SubFormFieldsPerDocumentInitials
  property_count: 1
  slug: dropbox-subformfieldsperdocumentinitials
- name: SubFormFieldsPerDocumentRadio
  property_count: 3
  slug: dropbox-subformfieldsperdocumentradio
- name: SubFormFieldsPerDocumentSignature
  property_count: 1
  slug: dropbox-subformfieldsperdocumentsignature
- name: SubFormFieldsPerDocumentText
  property_count: 11
  slug: dropbox-subformfieldsperdocumenttext
- name: SubFormFieldsPerDocumentTextMerge
  property_count: 3
  slug: dropbox-subformfieldsperdocumenttextmerge
- name: SubFormFieldsPerDocumentTypeEnum
  property_count: 0
  slug: dropbox-subformfieldsperdocumenttypeenum
- name: SubMergeField
  property_count: 2
  slug: dropbox-submergefield
- name: SubOAuth
  property_count: 2
  slug: dropbox-suboauth
- name: SubOptions
  property_count: 1
  slug: dropbox-suboptions
- name: SubSignatureRequestGroupedSigners
  property_count: 3
  slug: dropbox-subsignaturerequestgroupedsigners
- name: SubSignatureRequestSigner
  property_count: 6
  slug: dropbox-subsignaturerequestsigner
- name: SubSignatureRequestTemplateSigner
  property_count: 6
  slug: dropbox-subsignaturerequesttemplatesigner
- name: SubSigningOptions
  property_count: 5
  slug: dropbox-subsigningoptions
- name: SubTeamResponse
  property_count: 2
  slug: dropbox-subteamresponse
- name: SubTemplateRole
  property_count: 2
  slug: dropbox-subtemplaterole
- name: SubUnclaimedDraftSigner
  property_count: 3
  slug: dropbox-subunclaimeddraftsigner
- name: SubUnclaimedDraftTemplateSigner
  property_count: 3
  slug: dropbox-subunclaimeddrafttemplatesigner
- name: SubWhiteLabelingOptions
  property_count: 15
  slug: dropbox-subwhitelabelingoptions
- name: TeamAddMemberRequest
  property_count: 3
  slug: dropbox-team-add-member-request
- name: team_apiv2.GroupFullInfo
  property_count: 7
  slug: dropbox-team-apiv2-group-full-info
- name: team_apiv2.GroupMembersChangeResult
  property_count: 2
  slug: dropbox-team-apiv2-group-members-change-result
- name: TeamGetInfoResponse
  property_count: 2
  slug: dropbox-team-get-info-response
- name: TeamInvitesResponse
  property_count: 2
  slug: dropbox-team-invites-response
- name: team_log_apiv2.GetTeamEventsArg
  property_count: 5
  slug: dropbox-team-log-apiv2-get-team-events-arg
- name: team_log_apiv2.GetTeamEventsContinueArg
  property_count: 1
  slug: dropbox-team-log-apiv2-get-team-events-continue-arg
- name: team_log_apiv2.GetTeamEventsResult
  property_count: 3
  slug: dropbox-team-log-apiv2-get-team-events-result
- name: team.MembersListResult
  property_count: 3
  slug: dropbox-team-members-list-result
- name: team.MembersListV2Result
  property_count: 3
  slug: dropbox-team-members-list-v2-result
- name: team.MembersRemoveArg
  property_count: 7
  slug: dropbox-team-members-remove-arg
- name: TeamMembersResponse
  property_count: 3
  slug: dropbox-team-members-response
- name: TeamRemoveMemberRequest
  property_count: 5
  slug: dropbox-team-remove-member-request
- name: team_reports_apiv2.GetActivityReport
  property_count: 15
  slug: dropbox-team-reports-apiv2-get-activity-report
- name: TeamSubTeamsResponse
  property_count: 3
  slug: dropbox-team-sub-teams-response
- name: team.TeamGetInfoResult
  property_count: 6
  slug: dropbox-team-team-get-info-result
- name: TeamAddMemberRequest
  property_count: 3
  slug: dropbox-teamaddmemberrequest
- name: TeamCreateRequest
  property_count: 1
  slug: dropbox-teamcreaterequest
- name: TeamGetInfoResponse
  property_count: 2
  slug: dropbox-teamgetinforesponse
- name: TeamGetResponse
  property_count: 2
  slug: dropbox-teamgetresponse
- name: TeamInfoResponse
  property_count: 5
  slug: dropbox-teaminforesponse
- name: TeamInviteResponse
  property_count: 6
  slug: dropbox-teaminviteresponse
- name: TeamInvitesResponse
  property_count: 2
  slug: dropbox-teaminvitesresponse
- name: TeamMemberResponse
  property_count: 3
  slug: dropbox-teammemberresponse
- name: TeamMembersResponse
  property_count: 3
  slug: dropbox-teammembersresponse
- name: TeamParentResponse
  property_count: 2
  slug: dropbox-teamparentresponse
- name: TeamRemoveMemberRequest
  property_count: 5
  slug: dropbox-teamremovememberrequest
- name: TeamResponse
  property_count: 4
  slug: dropbox-teamresponse
- name: TeamSubTeamsResponse
  property_count: 3
  slug: dropbox-teamsubteamsresponse
- name: TeamUpdateRequest
  property_count: 1
  slug: dropbox-teamupdaterequest
- name: TemplateAddUserRequest
  property_count: 3
  slug: dropbox-template-add-user-request
- name: TemplateCreateEmbeddedDraftRequest
  property_count: 26
  slug: dropbox-template-create-embedded-draft-request
- name: TemplateCreateRequest
  property_count: 19
  slug: dropbox-template-create-request
- name: TemplateListResponse
  property_count: 3
  slug: dropbox-template-list-response
- name: TemplateRemoveUserRequest
  property_count: 2
  slug: dropbox-template-remove-user-request
- name: TemplateUpdateFilesRequest
  property_count: 6
  slug: dropbox-template-update-files-request
- name: TemplateAddUserRequest
  property_count: 3
  slug: dropbox-templateadduserrequest
- name: TemplateCreateEmbeddedDraftRequest
  property_count: 25
  slug: dropbox-templatecreateembeddeddraftrequest
- name: TemplateCreateEmbeddedDraftResponse
  property_count: 2
  slug: dropbox-templatecreateembeddeddraftresponse
- name: TemplateCreateEmbeddedDraftResponseTemplate
  property_count: 4
  slug: dropbox-templatecreateembeddeddraftresponsetemplate
- name: TemplateCreateRequest
  property_count: 18
  slug: dropbox-templatecreaterequest
- name: TemplateCreateResponse
  property_count: 2
  slug: dropbox-templatecreateresponse
- name: TemplateCreateResponseTemplate
  property_count: 1
  slug: dropbox-templatecreateresponsetemplate
- name: TemplateEditResponse
  property_count: 1
  slug: dropbox-templateeditresponse
- name: TemplateGetResponse
  property_count: 2
  slug: dropbox-templategetresponse
- name: TemplateListResponse
  property_count: 3
  slug: dropbox-templatelistresponse
- name: TemplateRemoveUserRequest
  property_count: 2
  slug: dropbox-templateremoveuserrequest
- name: TemplateResponse
  property_count: 15
  slug: dropbox-templateresponse
- name: TemplateResponseAccount
  property_count: 6
  slug: dropbox-templateresponseaccount
- name: TemplateResponseAccountQuota
  property_count: 4
  slug: dropbox-templateresponseaccountquota
- name: TemplateResponseCCRole
  property_count: 1
  slug: dropbox-templateresponseccrole
- name: TemplateResponseDocument
  property_count: 6
  slug: dropbox-templateresponsedocument
- name: TemplateResponseDocumentCustomFieldBase
  property_count: 10
  slug: dropbox-templateresponsedocumentcustomfieldbase
- name: TemplateResponseDocumentCustomFieldCheckbox
  property_count: 1
  slug: dropbox-templateresponsedocumentcustomfieldcheckbox
- name: TemplateResponseDocumentCustomFieldText
  property_count: 5
  slug: dropbox-templateresponsedocumentcustomfieldtext
- name: TemplateResponseDocumentFieldGroup
  property_count: 2
  slug: dropbox-templateresponsedocumentfieldgroup
- name: TemplateResponseDocumentFieldGroupRule
  property_count: 2
  slug: dropbox-templateresponsedocumentfieldgrouprule
- name: TemplateResponseDocumentFormFieldBase
  property_count: 10
  slug: dropbox-templateresponsedocumentformfieldbase
- name: TemplateResponseDocumentFormFieldCheckbox
  property_count: 1
  slug: dropbox-templateresponsedocumentformfieldcheckbox
- name: TemplateResponseDocumentFormFieldDateSigned
  property_count: 1
  slug: dropbox-templateresponsedocumentformfielddatesigned
- name: TemplateResponseDocumentFormFieldDropdown
  property_count: 1
  slug: dropbox-templateresponsedocumentformfielddropdown
- name: TemplateResponseDocumentFormFieldHyperlink
  property_count: 5
  slug: dropbox-templateresponsedocumentformfieldhyperlink
- name: TemplateResponseDocumentFormFieldInitials
  property_count: 1
  slug: dropbox-templateresponsedocumentformfieldinitials
- name: TemplateResponseDocumentFormFieldRadio
  property_count: 1
  slug: dropbox-templateresponsedocumentformfieldradio
- name: TemplateResponseDocumentFormFieldSignature
  property_count: 1
  slug: dropbox-templateresponsedocumentformfieldsignature
- name: TemplateResponseDocumentFormFieldText
  property_count: 6
  slug: dropbox-templateresponsedocumentformfieldtext
- name: TemplateResponseDocumentStaticFieldBase
  property_count: 10
  slug: dropbox-templateresponsedocumentstaticfieldbase
- name: TemplateResponseDocumentStaticFieldCheckbox
  property_count: 1
  slug: dropbox-templateresponsedocumentstaticfieldcheckbox
- name: TemplateResponseDocumentStaticFieldDateSigned
  property_count: 1
  slug: dropbox-templateresponsedocumentstaticfielddatesigned
- name: TemplateResponseDocumentStaticFieldDropdown
  property_count: 1
  slug: dropbox-templateresponsedocumentstaticfielddropdown
- name: TemplateResponseDocumentStaticFieldHyperlink
  property_count: 1
  slug: dropbox-templateresponsedocumentstaticfieldhyperlink
- name: TemplateResponseDocumentStaticFieldInitials
  property_count: 1
  slug: dropbox-templateresponsedocumentstaticfieldinitials
- name: TemplateResponseDocumentStaticFieldRadio
  property_count: 1
  slug: dropbox-templateresponsedocumentstaticfieldradio
- name: TemplateResponseDocumentStaticFieldSignature
  property_count: 1
  slug: dropbox-templateresponsedocumentstaticfieldsignature
- name: TemplateResponseDocumentStaticFieldText
  property_count: 1
  slug: dropbox-templateresponsedocumentstaticfieldtext
- name: TemplateResponseFieldAvgTextLength
  property_count: 2
  slug: dropbox-templateresponsefieldavgtextlength
- name: TemplateResponseSignerRole
  property_count: 2
  slug: dropbox-templateresponsesignerrole
- name: TemplateUpdateFilesRequest
  property_count: 6
  slug: dropbox-templateupdatefilesrequest
- name: TemplateUpdateFilesResponse
  property_count: 1
  slug: dropbox-templateupdatefilesresponse
- name: TemplateUpdateFilesResponseTemplate
  property_count: 2
  slug: dropbox-templateupdatefilesresponsetemplate
- name: UnclaimedDraftCreateEmbeddedRequest
  property_count: 37
  slug: dropbox-unclaimed-draft-create-embedded-request
- name: UnclaimedDraftCreateEmbeddedWithTemplateRequest
  property_count: 30
  slug: dropbox-unclaimed-draft-create-embedded-with-template-request
- name: UnclaimedDraftCreateRequest
  property_count: 25
  slug: dropbox-unclaimed-draft-create-request
- name: UnclaimedDraftCreateResponse
  property_count: 2
  slug: dropbox-unclaimed-draft-create-response
- name: UnclaimedDraftEditAndResendRequest
  property_count: 8
  slug: dropbox-unclaimed-draft-edit-and-resend-request
- name: UnclaimedDraftCreateEmbeddedRequest
  property_count: 36
  slug: dropbox-unclaimeddraftcreateembeddedrequest
- name: UnclaimedDraftCreateEmbeddedWithTemplateRequest
  property_count: 30
  slug: dropbox-unclaimeddraftcreateembeddedwithtemplaterequest
- name: UnclaimedDraftCreateRequest
  property_count: 24
  slug: dropbox-unclaimeddraftcreaterequest
- name: UnclaimedDraftCreateResponse
  property_count: 2
  slug: dropbox-unclaimeddraftcreateresponse
- name: UnclaimedDraftEditAndResendRequest
  property_count: 8
  slug: dropbox-unclaimeddrafteditandresendrequest
- name: UnclaimedDraftResponse
  property_count: 6
  slug: dropbox-unclaimeddraftresponse
- name: WarningResponse
  property_count: 2
  slug: dropbox-warningresponse
json_structures:
- name: Dropbox Structure
  property_count: 0
  slug: dropbox-structure
jsonld:
- class_count: 120
  name: Dropbox Context
  property_count: 119
  slug: dropbox-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.dropboxapi.com.
  name: Dropbox MCP Server
  slug: dropbox-mcp-yml
modified: '2026-05-19'
name: Dropbox
nav: Providers
network: true
overview: 'Dropbox publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Auth API, Check API, Contacts API, and 41 more. Tagged areas include Documents, Collaboration, Storage, Cloud Storage, and File Sharing.


  The Dropbox catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Dropbox''s developer surface includes pricing, getting-started guide, documentation, authentication, developer portal, support, signup flow, and 43 more developer resources.'
plans:
- name: Dropbox Plans Pricing
  plan_count: 5
  slug: dropbox-plans-pricing
- name: Dropbox Price Estimates
  plan_count: 0
  slug: dropbox-price-estimates
random_paper: 6
rate_limits:
- limit_count: 3
  name: Dropbox Rate Limits
  slug: dropbox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Dropbox — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: dropbox-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Dropbox API Rules
  rule_count: 63
  severity_counts:
    error: 41
    hint: 0
    info: 8
    warn: 14
  slug: dropbox-rules
scopes:
- name: Dropbox Scopes
  scope_count: 29
  slug: dropbox-scopes
  summary_line: 29 scopes · clientCredentials/authorizationCode
score:
  band: exemplar
  composite: 71.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.79
      facet: regulatory
      mean: 15.1
      score: 40.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.11
  coverage:
    artifact_dirs: 41
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 76.3
    developer_ergonomics: 57.6
    discoverability: 91.7
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 71.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 22.7
      total: 44
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dropbox/dropbox-2026-06-20T180244.png
security:
- kind: authentication
  name: Dropbox Authentication
  slug: dropbox-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Dropbox Domain Security
  slug: dropbox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Dropbox Trust Center
  slug: dropbox-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR, CSA STAR
skill_count: 1
skills:
- name: dropbox-download-file
  slug: dropbox-download-file
  url: https://artifacts.apis.io/dropbox/skills/dropbox-download-file.md
slug: dropbox
tags:
- Documents
- Collaboration
- Storage
- Cloud Storage
- File Sharing
website: https://www.dropbox.com/
---
