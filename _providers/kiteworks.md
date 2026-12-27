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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: full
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
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 207
  human_in_the_loop: 5
  name: Kiteworks Agentic Access
  operation_count: 400
  slug: kiteworks-agentic-access
  summary_line: 400 operations · 207 acting · 5 human-in-the-loop
api_count: 2
apis:
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The activities API from Kiteworks — 2 operation(s) for activities.
  name: Kiteworks Activities API
  phrasing_intents:
  - id: getRestActivities
    intent: List all user activity across files and folders
    question: What has my user done across all files and folders they can access?
  - id: getRestFilesByFileIdActivities
    intent: List activity on a single file
    question: Who changed a particular file and when?
  phrasing_ops: 2
  slug: kiteworks-activities-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The admin API from Kiteworks — 19 operation(s) for admin.
  name: Kiteworks Admin API
  phrasing_intents:
  - id: getRestAdminHostnames
    intent: List alias hostnames
    question: Which subdomain hostnames are configured for my tenants?
  - id: deleteRestAdminHostnames
    intent: Delete multiple hostnames at once
    question: Can I delete several tenant hostnames in a single request?
  - id: postRestAdminHostnames
    intent: Create a tenant alias hostname
    question: How do I add a subdomain alias hostname to my tenant?
  - id: getRestAdminHostnamesById
    intent: Get an alias hostname
    question: What is the status of one hostname?
  - id: putRestAdminHostnamesById
    intent: Enable or disable an alias hostname
    question: How do I temporarily disable a hostname?
  - id: deleteRestAdminHostnamesById
    intent: Soft-delete one hostname
    question: How do I mark a single hostname as deleted?
  - id: getRestAdminMail
    intent: List system emails
    question: Which emails has every user sent or received?
  - id: deleteRestAdminMailActionsWithdrawFilesUsersByUserId
    intent: Withdraw files from a user's emails
    question: How do I pull sent files back from the emails of someone who was deleted or demoted?
  phrasing_ops: 29
  slug: kiteworks-admin-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The advancedForms API from Kiteworks — 1 operation(s) for advancedforms.
  name: Kiteworks Advanced Forms API
  phrasing_intents:
  - id: postRestAdvancedFormsByIdSubmissions
    intent: Create an upload link for an Advanced Form
    question: How does a user upload files to an Advanced Form?
  phrasing_ops: 1
  slug: kiteworks-advancedforms-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The cards API from Kiteworks — 3 operation(s) for cards.
  name: Kiteworks Cards API
  phrasing_intents:
  - id: getRestAdminCards
    intent: List admin dashboard cards
    question: Which content encryption cards are showing up on the admin dashboard?
  - id: getRestAdminCardsDetails
    intent: Get details of an admin dashboard card
    question: What is the status of a specific content encryption card?
  - id: postRestAdminCardsActions
    intent: Retry or delete an admin card
    question: How do I retry a failed content encryption card?
  phrasing_ops: 3
  slug: kiteworks-cards-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The clientEventLogs API from Kiteworks — 1 operation(s) for clienteventlogs.
  name: Kiteworks Client Event Logs API
  phrasing_intents:
  - id: postRestClientsActionEventLog
    intent: Submit client event log entries
    question: How do I send client-side event log entries to the server?
  phrasing_ops: 1
  slug: kiteworks-clienteventlogs-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The clients API from Kiteworks — 4 operation(s) for clients.
  name: Kiteworks Clients API
  phrasing_intents:
  - id: getRestClients
    intent: List registered OAuth clients
    question: Which OAuth clients are registered in Kiteworks?
  - id: postRestClients
    intent: Create an OAuth client
    question: How do I register a custom mobile app as an OAuth client?
  - id: getRestClientsMe
    intent: Get the current client's settings
    question: What PIN policy and token lifetime does the client I'm calling from have?
  - id: getRestClientsById
    intent: Get an OAuth client's settings
    question: What scope and token lifetime does a specific OAuth client have?
  - id: putRestClientsById
    intent: Update an OAuth client's settings
    question: How do I change the redirect URI of an existing OAuth client?
  - id: deleteRestClientsById
    intent: Delete an OAuth client
    question: Can I delete a built-in system client?
  - id: getRestClientsByIdScopes
    intent: List a client's authorized scopes
    question: Which folders, files and comments can a given client access?
  phrasing_ops: 7
  slug: kiteworks-clients-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The comments API from Kiteworks — 4 operation(s) for comments.
  name: Kiteworks Comments API
  phrasing_intents:
  - id: getRestCommentsById
    intent: Get a comment on a file
    question: What does a specific comment on a file say?
  - id: putRestCommentsById
    intent: Edit a comment on a file
    question: Can I change what a comment on a file says?
  - id: deleteRestCommentsById
    intent: Delete a comment on a file
    question: Can I delete a comment from a file?
  - id: getRestFilesByIdComments
    intent: List comments on a file
    question: What comments have been posted on a file?
  - id: postRestFilesByIdComments
    intent: Comment on a file
    question: How do I leave a comment on a file?
  - id: getRestFoldersByIdComments
    intent: List comments on files in a folder
    question: What comments exist across all files in a folder?
  - id: getRestPermissionsCommentByCommentId
    intent: Check my permissions on a comment
    question: What can I do with a particular comment on a file?
  phrasing_ops: 7
  slug: kiteworks-comments-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The contacts API from Kiteworks — 2 operation(s) for contacts.
  name: Kiteworks Contacts API
  phrasing_intents:
  - id: postRestContacts
    intent: Add a contact
    question: How do I add a new contact to my list?
  - id: getRestContacts
    intent: List my contacts
    question: Who are the people I've shared files with?
  - id: putRestContactsById
    intent: Update a contact
    question: How do I change a contact's name or emails?
  - id: getRestContactsById
    intent: Get a contact
    question: What email addresses are on file for a contact?
  - id: deleteRestContactsById
    intent: Delete a contact
    question: How do I permanently remove a contact?
  phrasing_ops: 5
  slug: kiteworks-contacts-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The devices API from Kiteworks — 6 operation(s) for devices.
  name: Kiteworks Devices API
  phrasing_intents:
  - id: getRestDevices
    intent: List devices that have authenticated
    question: Which devices have logged in to Kiteworks recently?
  - id: postRestDevices
    intent: Register a new device
    question: How do I register a device when a user logs in?
  - id: patchRestDevicesMeActionsWipe
    intent: Report a remote wipe as completed
    question: How do I tell the server a remote wipe finished?
  - id: getRestDevicesById
    intent: Get a registered device
    question: What are the details of a specific registered device?
  - id: putRestDevicesById
    intent: Update a registered device
    question: How do I change the messaging registration token on a device?
  - id: deleteRestDevicesById
    intent: Delete a registered device
    question: How do I remove a device from Kiteworks?
  - id: getRestDevicesByInstallTagIdWipe
    intent: Check a device's remote wipe status
    question: Has the remote wipe been completed on a device?
  - id: getRestUsersByIdDevices
    intent: List devices registered to a user
    question: Which devices has a particular user registered?
  phrasing_ops: 9
  slug: kiteworks-devices-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The dli API from Kiteworks — 18 operation(s) for dli.
  name: Kiteworks Dli API
  phrasing_intents:
  - id: getRestDliExports
    intent: List all data exports
    question: Which users have generated data exports?
  - id: postRestDliExportsUsersById
    intent: Start data exports for a user
    question: How do I generate a data export for a user?
  - id: getRestDliExportsById
    intent: Get a data export
    question: Has my data export finished and where is the download link?
  - id: deleteRestDliExportsById
    intent: Delete a data export
    question: Can I permanently delete a data export record?
  - id: getRestDliExportsByIdContent
    intent: Download a completed data export
    question: How do I download the file from a finished data export?
  - id: getRestDliFilesByFileIdUsersByUserIdActivities
    intent: List a user's activities on a file
    question: What has a user done to a specific file?
  - id: getRestDliFilesById
    intent: Get file metadata
    question: What is the size, MIME type and fingerprint of a file?
  - id: getRestDliFilesByIdContent
    intent: Download a file's content
    question: How do I download the content of a file?
  phrasing_ops: 19
  slug: kiteworks-dli-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The externalDL API from Kiteworks — 1 operation(s) for externaldl.
  name: Kiteworks External DL API
  phrasing_intents:
  - id: postRestExternalDL
    intent: Add emails to my external distribution lists
    question: How do I add a batch of email addresses to my external distribution lists?
  - id: getRestExternalDL
    intent: List my external distribution lists
    question: Which external distribution lists do I have?
  - id: deleteRestExternalDL
    intent: Remove emails from my external distribution lists
    question: How do I remove email addresses from my external distribution lists?
  phrasing_ops: 3
  slug: kiteworks-externaldl-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The favorites API from Kiteworks — 3 operation(s) for favorites.
  name: Kiteworks Favorites API
  phrasing_intents:
  - id: postRestFavorites
    intent: Favorite a file or folder
    question: How do I mark a folder as a favorite?
  - id: getRestFavorites
    intent: List my favorite files and folders
    question: Which files and folders have I marked as favorites?
  - id: deleteRestFavoritesById
    intent: Remove a favorite
    question: How do I unmark a folder as a favorite?
  - id: postRestFoldersActionsFavorite
    intent: Favorite multiple folders
    question: How do I mark several folders as favorites at once?
  - id: deleteRestFoldersActionsFavorite
    intent: Remove folders from favorites
    question: How do I unstar a list of folders?
  phrasing_ops: 5
  slug: kiteworks-favorites-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The files API from Kiteworks — 61 operation(s) for files.
  name: Kiteworks Files API
  phrasing_intents:
  - id: deleteRestFiles
    intent: Delete files
    question: How do I delete files so they can still be recovered later?
  - id: postRestFilesActionsCopy
    intent: Copy files to a folder
    question: How do I copy files into a folder?
  - id: patchRestFilesActionsLock
    intent: Lock files
    question: How do I prevent other users from editing or deleting files?
  - id: postRestFilesActionsMobileSyncItems
    intent: Add files to my mobile sync list
    question: How do I sync files to my mobile device?
  - id: deleteRestFilesActionsMobileSyncItems
    intent: Remove files from my mobile sync list
    question: How do I stop syncing files to my mobile device?
  - id: postRestFilesActionsMove
    intent: Move files to a folder
    question: How do I move files into a folder?
  - id: deleteRestFilesActionsPermanent
    intent: Permanently delete files
    question: How do I permanently delete files so they can't be recovered?
  - id: postRestFilesActionsPush
    intent: Push files to all folder members' mobile sync
    question: How do I sync files to every member of a folder?
  phrasing_ops: 74
  slug: kiteworks-files-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The folders API from Kiteworks — 30 operation(s) for folders.
  name: Kiteworks Folders API
  phrasing_intents:
  - id: deleteRestFolders
    intent: Delete several folders at once
    question: How do I delete a batch of folders in one request?
  - id: postRestFoldersActionsFavorite
    intent: Mark folders as favorites
    question: How do I favorite several folders in one request?
  - id: deleteRestFoldersActionsFavorite
    intent: Remove folders from favorites
    question: How do I remove folders from my favorites?
  - id: deleteRestFoldersActionsPermanent
    intent: Permanently delete folders
    question: How do I permanently delete folders so they can't be recovered?
  - id: patchRestFoldersActionsRecover
    intent: Recover deleted folders
    question: How do I recover folders I deleted by mistake?
  - id: postRestFoldersActionsScan
    intent: Trigger an on-demand AV/DLP scan on folders
    question: Can I run an antivirus or data loss prevention scan on folders on demand?
  - id: getRestFoldersShared
    intent: List top-level shared folders
    question: Which folders have I shared with others?
  - id: postRestFoldersByIdActionsMove
    intent: Move a folder to another folder
    question: How do I move a folder into a different parent folder?
  phrasing_ops: 39
  slug: kiteworks-folders-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The groups API from Kiteworks — 2 operation(s) for groups.
  name: Kiteworks Groups API
  phrasing_intents:
  - id: postRestGroups
    intent: Create a group
    question: How do I create a new group of users?
  - id: getRestGroups
    intent: List groups and their members
    question: Which groups have I been added to, and who is in each?
  - id: putRestGroupsById
    intent: Update a group's name and members
    question: How do I rename an existing group?
  - id: getRestGroupsById
    intent: List the users in a group
    question: Who is in a particular group?
  - id: deleteRestGroupsById
    intent: Delete a group
    question: How do I delete a group I no longer need?
  phrasing_ops: 5
  slug: kiteworks-groups-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The internal API from Kiteworks — 1 operation(s) for internal.
  name: Kiteworks Internal API
  phrasing_intents:
  - id: postRestAdvancedFormsByIdSubmissions
    intent: Create an upload link for an Advanced Form
    question: How do I get an upload link for a form submission?
  phrasing_ops: 1
  slug: kiteworks-internal-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The languages API from Kiteworks — 2 operation(s) for languages.
  name: Kiteworks Languages API
  phrasing_intents:
  - id: getRestLanguages
    intent: List supported languages
    question: Which languages are supported for my Kiteworks account?
  - id: getRestLanguagesById
    intent: Get a language's details
    question: What is the name and symbol of a specific language?
  phrasing_ops: 2
  slug: kiteworks-languages-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The ldapGroups API from Kiteworks — 2 operation(s) for ldapgroups.
  name: Kiteworks Ldap Groups API
  phrasing_intents:
  - id: getRestLdapGroups
    intent: List LDAP groups
    question: Which LDAP groups are enabled in kiteworks?
  - id: postRestLdapGroups
    intent: Create an LDAP group from a DN
    question: How do I import an LDAP group by its distinguished name?
  - id: getRestLdapGroupsById
    intent: Get an LDAP group
    question: What are the name, email and description of an LDAP group?
  - id: putRestLdapGroupsById
    intent: Update an LDAP group
    question: Can I change the email address of an LDAP group?
  - id: deleteRestLdapGroupsById
    intent: Delete an LDAP group
    question: How do I permanently remove an LDAP group?
  phrasing_ops: 5
  slug: kiteworks-ldapgroups-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The locations API from Kiteworks — 2 operation(s) for locations.
  name: Kiteworks Locations API
  phrasing_intents:
  - id: postRestLocations
    intent: Create a server location
    question: How do I add a new server location with its own domain?
  - id: getRestLocations
    intent: List server locations
    question: Which server locations are available for my Kiteworks server?
  - id: getRestLocationsById
    intent: Get a server location
    question: What is the domain of a specific server location?
  - id: deleteRestLocationsById
    intent: Delete a server location
    question: How do I permanently remove a server location?
  phrasing_ops: 4
  slug: kiteworks-locations-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The mail API from Kiteworks — 29 operation(s) for mail.
  name: Kiteworks Mail API
  phrasing_intents:
  - id: getRestMail
    intent: List messages across mail folders
    question: Which emails are in my Inbox, Sent and Tracked, Drafts, Trash and Outbox?
  - id: deleteRestMail
    intent: Delete draft messages
    question: How do I permanently delete several draft emails at once?
  - id: getRestMailActionsCounters
    intent: Count messages in mail folders
    question: How many emails are in my Sent, Drafts, Trash and Outbox folders?
  - id: patchRestMailActionsDeletePermanent
    intent: Permanently delete messages from Inbox and Sent
    question: How do I permanently delete emails from my Inbox and Sent folders?
  - id: getRestMailActionsDistributionList
    intent: Expand a distribution list
    question: How do I see who is on a distribution list?
  - id: patchRestMailActionsRead
    intent: Mark messages as read
    question: How do I mark several Inbox messages as read?
  - id: patchRestMailActionsRecover
    intent: Recover messages from Trash
    question: How do I restore deleted messages from Trash back to the Inbox?
  - id: postRestMailActionsSendFile
    intent: Send files as an email
    question: How do I send a file attachment securely through Kiteworks?
  phrasing_ops: 32
  slug: kiteworks-mail-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The mobileSync API from Kiteworks — 5 operation(s) for mobilesync.
  name: Kiteworks Mobile Sync API
  phrasing_intents:
  - id: postRestFilesActionsMobileSyncItems
    intent: Add files to my mobile sync list
    question: How do I add several files to my mobile sync list at once?
  - id: deleteRestFilesActionsMobileSyncItems
    intent: Remove files from my mobile sync list
    question: How do I remove files from my mobile sync list in bulk?
  - id: postRestFilesActionsPush
    intent: Push files to all folder members' mobile sync
    question: How do I push a file to every member of its parent folder's mobile sync list?
  - id: deleteRestFilesActionsPush
    intent: Un-push files from all folder members' mobile sync
    question: How do I stop a file from syncing to every member of its parent folder?
  - id: postRestFilesByIdActionsPush
    intent: Add a file to the mobile sync list
    question: How do I sync a file to every member of its folder on mobile?
  - id: deleteRestFilesByIdActionsPush
    intent: Unsync a file from the mobile sync list
    question: How do I stop mobile sync for a file shared with a folder?
  - id: postRestMobileSyncItems
    intent: Add a file to my mobile sync list
    question: How do I add a file to my own mobile sync list?
  - id: getRestMobileSyncItems
    intent: List my mobile sync items
    question: Which files am I syncing to my mobile device?
  phrasing_ops: 10
  slug: kiteworks-mobilesync-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The notifications API from Kiteworks — 3 operation(s) for notifications.
  name: Kiteworks Notifications API
  phrasing_intents:
  - id: putRestFoldersByIdActionsSetNotifications
    intent: Subscribe to folder notifications
    question: How do I get notified when files are added to a folder?
  - id: getRestNotifications
    intent: List my notification subscriptions
    question: Which folders am I subscribed to for notifications?
  - id: deleteRestNotificationsByObjectId
    intent: Unsubscribe from a folder's notifications
    question: How do I stop getting notified about a folder?
  phrasing_ops: 3
  slug: kiteworks-notifications-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The permissions API from Kiteworks — 4 operation(s) for permissions.
  name: Kiteworks Permissions API
  phrasing_intents:
  - id: getRestPermissionsCommentByCommentId
    intent: Check my permissions on a comment
    question: Which actions can I perform on a specific comment?
  - id: getRestPermissionsFileByFileId
    intent: Check my permissions on a file
    question: What can I do with a particular file, like download or edit?
  - id: getRestPermissionsFiles
    intent: Check my permissions on several files
    question: What actions am I allowed on a batch of files?
  - id: getRestPermissionsTaskByTaskId
    intent: Check my permissions on a task
    question: Which actions can I perform on a specific task?
  phrasing_ops: 4
  slug: kiteworks-permissions-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The profiles API from Kiteworks — 3 operation(s) for profiles.
  name: Kiteworks Profiles API
  phrasing_intents:
  - id: postRestProfiles
    intent: Create a custom user type profile
    question: How do I create a new user type profile from an existing built-in one?
  - id: getRestProfilesById
    intent: Get a user type profile's details
    question: What are the settings of my own user type profile?
  - id: putRestProfilesById
    intent: Update a user type profile's settings
    question: How do I change the storage quota on a user type profile?
  - id: deleteRestProfilesByIdReplaceByNewProfile
    intent: Delete a custom profile and reassign users
    question: How do I permanently remove a custom profile and move its users to another profile?
  phrasing_ops: 4
  slug: kiteworks-profiles-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The requestFile API from Kiteworks — 13 operation(s) for requestfile.
  name: Kiteworks Request File API
  phrasing_intents:
  - id: postRestFoldersByIdActionsRequestFile
    intent: Request files to a folder
    question: How do I ask someone to send files to a folder?
  - id: deleteRestRequestFileByRef
    intent: Expire a file request link
    question: How do I stop a file request link from accepting uploads?
  - id: getRestRequestFileByRef
    intent: Get a file request link's details
    question: What are the details of a file request link?
  - id: postRestRequestFileByRefActionsFile
    intent: Upload a file in response to a request
    question: How do I upload a file in response to a file request?
  - id: postRestRequestFileByRefCommentByObjectId
    intent: Comment on an uploaded file
    question: How do I comment on a file someone uploaded in response to a request?
  - id: getRestRequestFileByRefPreviewByObjectId
    intent: Preview a source file
    question: Can I preview a file the requester attached to a request?
  - id: getRestRequestFileByRefSources
    intent: List source files in a request
    question: Which files did the requester attach to a file request?
  - id: getRestRequestFileByRefSourcesByObjectId
    intent: Get source file metadata
    question: What metadata does a specific source file in a request have?
  phrasing_ops: 15
  slug: kiteworks-requestfile-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The roles API from Kiteworks — 2 operation(s) for roles.
  name: Kiteworks Roles API
  phrasing_intents:
  - id: getRestRoles
    intent: List user roles
    question: Which roles are available for users in Kiteworks?
  - id: getRestRolesById
    intent: Get a user role
    question: How do I look up one role's rank and type by its ID?
  phrasing_ops: 2
  slug: kiteworks-roles-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The scim API from Kiteworks — 9 operation(s) for scim.
  name: Kiteworks SCIM API
  phrasing_intents:
  - id: postRestScimUsers
    intent: Create a SCIM user
    question: How do I provision a new user to SCIM?
  - id: getRestScimUsers
    intent: List SCIM users
    question: Which users are provisioned to SCIM in Kiteworks?
  - id: postRestScimUsers
    intent: Create a SCIM user
    question: How do I provision a new user through SCIM?
  - id: getRestScimUsers
    intent: List SCIM users
    question: How do I pull all the users provisioned through SCIM?
  - id: putRestScimUsersById
    intent: Update a SCIM user's profile
    question: Can I change the phone numbers or display name on an existing SCIM user?
  - id: getRestScimUsersById
    intent: Get a SCIM user
    question: What are the details of one provisioned SCIM user?
  - id: deleteRestScimUsersById
    intent: Delete a SCIM user and handle their data
    question: Can I transfer a deleted SCIM user's data to another user?
  - id: putRestScimUsersById
    intent: Update a SCIM user
    question: How do I deactivate a SCIM user?
  phrasing_ops: 15
  slug: kiteworks-scim-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The search API from Kiteworks — 3 operation(s) for search.
  name: Kiteworks Search API
  phrasing_intents:
  - id: getRestSearch
    intent: Search files, folders and emails
    question: Can I search emails along with files and folders?
  - id: getRestSourcesByIdQuery
    intent: Search SharePoint sites in a source connection
    question: How do I find SharePoint sites through a SharePoint Online source connection?
  - id: getRestQuery
    intent: Search files, folders and emails
    question: How do I search files, folders and emails by name or content?
  phrasing_ops: 3
  slug: kiteworks-search-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The settings API from Kiteworks — 2 operation(s) for settings.
  name: Kiteworks Settings API
  phrasing_intents:
  - id: getRestSettingsPasswordPolicy
    intent: Get the system password policy
    question: What is the minimum password length and required character types?
  - id: getRestSettingsSystem
    intent: Get system-level settings
    question: What language and location are set for the system?
  phrasing_ops: 2
  slug: kiteworks-settings-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The sharedMailbox API from Kiteworks — 6 operation(s) for sharedmailbox.
  name: Kiteworks Shared Mailbox API
  phrasing_intents:
  - id: patchRestSharedMailboxes
    intent: Turn shared mailboxes on or off
    question: How do I deactivate a shared mailbox?
  - id: getRestSharedMailboxes
    intent: List shared mailboxes I can access
    question: Which shared mailboxes are available to me?
  - id: getRestSharedMailboxesMailActionsCounters
    intent: Get unread counts for shared mailboxes
    question: How many unread messages do I have across my shared mailboxes?
  - id: getRestSharedMailboxesByIdSettings
    intent: Get a shared mailbox's settings
    question: What settings does a shared mailbox have?
  - id: getRestSharedMailboxesByIdWebForms
    intent: List web forms for a shared mailbox
    question: Which web forms are available to a shared mailbox?
  - id: postRestAdminSharedMailboxes
    intent: Convert a user into a shared mailbox
    question: How do I turn a user account into a shared mailbox?
  - id: getRestAdminSharedMailboxes
    intent: List shared mailboxes
    question: Which shared mailboxes exist in my Kiteworks system?
  - id: deleteRestAdminSharedMailboxes
    intent: Delete shared mailboxes and restore users
    question: How do I delete shared mailboxes and restore the user accounts?
  phrasing_ops: 9
  slug: kiteworks-sharedmailbox-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The sources API from Kiteworks — 15 operation(s) for sources.
  name: Kiteworks Sources API
  phrasing_intents:
  - id: postRestSources
    intent: Add an ECM source
    question: How do I connect a new external cloud storage system to Kiteworks?
  - id: getRestSources
    intent: List my ECM sources
    question: Which external cloud storage and SharePoint connections do I have access to?
  - id: patchRestSourcesActionsLock
    intent: Lock Repositories Gateway files
    question: Can I lock several Repositories Gateway files in one request?
  - id: patchRestSourcesActionsUnlock
    intent: Unlock Repositories Gateway files
    question: How do I unlock files that were locked by Repositories Gateway?
  - id: postRestSourcesAuth
    intent: Complete the cloud ECM login
    question: How do I finish the OAuth login flow for a cloud ECM source?
  - id: getRestSourcesFilesActionsTransferStatus
    intent: Check file transfer status to Repositories Gateway
    question: Has my file transfer to Repositories Gateway completed?
  - id: getRestSourcesFilesById
    intent: Get a Repositories Gateway file
    question: What are the name, parent and timestamps of a Repositories Gateway file?
  - id: deleteRestSourcesFilesById
    intent: Delete a Repositories Gateway file
    question: How do I permanently delete a file from Repositories Gateway?
  phrasing_ops: 20
  slug: kiteworks-sources-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The system API from Kiteworks — 6 operation(s) for system.
  name: Kiteworks System API
  phrasing_intents:
  - id: getRestNodeHealthStatus
    intent: Check node health status
    question: Is the Kiteworks node healthy right now?
  - id: postRestSystemEpgdbImportById
    intent: Upload a chunk of an EPGDB backup
    question: How do I upload a chunk of an EPGDB backup to an existing session?
  - id: postRestSystemEpgdbImport
    intent: Start an EPGDB database restore upload
    question: How do I start restoring the database from an EPGDB backup file?
  - id: getRestSystemEpgdbImport
    intent: Check an EPGDB import session
    question: Has my EPGDB database restore finished?
  - id: deleteRestSystemEpgdbImport
    intent: Cancel an EPGDB import session
    question: How do I cancel an EPGDB database restore that is still in progress?
  - id: getRestSystemEpgdbExportByFilename
    intent: Download an EPGDB export file
    question: How do I download an EPGDB export file?
  - id: postRestSystemEpgdbExport
    intent: Start an EPGDB database export
    question: How do I start exporting the database to an EPGDB file?
  - id: getRestSystemEpgdbExport
    intent: Check an EPGDB export session
    question: Has my EPGDB database export finished?
  phrasing_ops: 10
  slug: kiteworks-system-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The tasks API from Kiteworks — 3 operation(s) for tasks.
  name: Kiteworks Tasks API
  phrasing_intents:
  - id: getRestFilesByIdTasks
    intent: List tasks assigned to a file
    question: Which tasks are assigned to a specific file?
  - id: postRestFilesByIdTasks
    intent: Assign a task to a user on a file
    question: How do I assign a follow-up task on a file to a colleague?
  - id: getRestFoldersByIdTasks
    intent: List tasks on all files in a folder
    question: What tasks exist across every file in a folder?
  - id: getRestPermissionsTaskByTaskId
    intent: Check what I can do with a task
    question: What actions am I allowed to perform on a specific task?
  phrasing_ops: 4
  slug: kiteworks-tasks-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The uploads API from Kiteworks — 10 operation(s) for uploads.
  name: Kiteworks Uploads API
  phrasing_intents:
  - id: getRestUploads
    intent: List my active upload sessions
    question: Which upload sessions have I started but not finished yet?
  - id: getRestUploadsConfig
    intent: Get the upload server configuration
    question: What is the maximum chunk size allowed for uploads?
  - id: getRestUploadsById
    intent: Get an upload session
    question: How far along is a particular upload session?
  - id: deleteRestUploadsById
    intent: Cancel an upload session
    question: How do I stop an upload that is still in progress?
  - id: postRestFoldersByIdActionsInitiateUploadZip
    intent: Start a ZIP archive upload to a folder
    question: How do I upload a ZIP archive to a folder so it gets extracted automatically?
  - id: postRestFoldersByIdActionsInitiateUpload
    intent: Start a file upload to a folder
    question: How do I upload a single file into a folder?
  - id: postRestRequestFileByRefActionsInitiateUpload
    intent: Start an upload to a request file
    question: How do I upload a file to a request file I was given?
  - id: postRestMailByIdActionsInitiateUpload
    intent: Start an attachment upload to an email
    question: How do I attach a file to an email I sent?
  phrasing_ops: 11
  slug: kiteworks-uploads-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The users API from Kiteworks — 30 operation(s) for users.
  name: Kiteworks Users API
  phrasing_intents:
  - id: deleteRestUsers
    intent: Delete users
    question: How do I delete several users at once?
  - id: postRestUsersActionsLogin
    intent: Log in a user
    question: How do I log a user in with a username and password?
  - id: putRestUsersAliveToken
    intent: Keep the session alive
    question: How do I refresh my session so it doesn't time out?
  - id: getRestUsersLdapSearch
    intent: Search LDAP for users
    question: How do I find a user in our LDAP directory by name or email?
  - id: putRestUsersMe
    intent: Update the logged-in user's details
    question: How do I change my own name or password?
  - id: getRestUsersMe
    intent: Get the logged-in user's details
    question: What email and name does the current user have?
  - id: postRestUsersMeForcedPasswordChange
    intent: Change password after expiry
    question: How do I change my password after it expired?
  - id: putRestUsersMeMobileNumber
    intent: Set or test a mobile number for 2FA
    question: How do I set my mobile number for two-factor authentication?
  phrasing_ops: 36
  slug: kiteworks-users-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The userSshPublicKeys API from Kiteworks — 7 operation(s) for usersshpublickeys.
  name: Kiteworks User Ssh Public Keys API
  phrasing_intents:
  - id: postRestUserSshPublicKeysCreate
    intent: Register an SSH public key for the current user
    question: How do I add an existing SSH public key so I can SFTP in?
  - id: postRestUserSshPublicKeysGenerate
    intent: Generate an SSH key pair for the current user
    question: Can I generate a new SSH key pair and have the public key registered automatically?
  - id: deleteRestUserSshPublicKeysById
    intent: Delete one of my own SSH public keys
    question: How do I remove an SSH public key I no longer use?
  - id: getRestUserSshPublicKeys
    intent: List my own SSH public keys
    question: Which SSH public keys are registered on my account?
  - id: getRestAdminUsersByIdUserSshPublicKeys
    intent: List a user's SSH public keys
    question: How do I see all the SSH public keys a user has registered?
  - id: postRestAdminUsersByIdUserSshPublicKeysCreate
    intent: Register an SSH public key for another user
    question: How do I add an SSH public key for a colleague so they can SFTP?
  - id: postRestAdminUsersByIdUserSshPublicKeysGenerate
    intent: Generate an SSH key pair for another user
    question: Can an admin generate a new SSH key pair for a user and store the public key?
  phrasing_ops: 7
  slug: kiteworks-usersshpublickeys-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The webForms API from Kiteworks — 2 operation(s) for webforms.
  name: Kiteworks Web Forms API
  phrasing_intents:
  - id: getRestWebForms
    intent: List web forms
    question: Which web forms are available to me?
  - id: getRestWebFormsById
    intent: Get a web form
    question: How do I see the fields and URL of one web form?
  phrasing_ops: 2
  slug: kiteworks-webforms-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The webhook API from Kiteworks — 2 operation(s) for webhook.
  name: Kiteworks Webhook API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are configured for my NATS subject subscriptions?
  - id: postWebhooks
    intent: Create a webhook
    question: How do I register a new webhook to receive Kiteworks events?
  - id: getWebhooksById
    intent: Get a webhook
    question: What URL and subscriptions does a specific webhook have?
  - id: putWebhooksById
    intent: Replace a webhook
    question: How do I overwrite an existing webhook's URL and subscriptions?
  - id: patchWebhooksById
    intent: Update selected fields of a webhook
    question: Can I disable a webhook without resending its secret?
  - id: deleteWebhooksById
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  phrasing_ops: 6
  slug: kiteworks-webhook-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The Admin Roles API from Kiteworks — 4 operation(s) for admin roles.
  name: Kiteworks Admin Roles API
  phrasing_intents:
  - id: getRestAdminRoles
    intent: List admin roles
    question: Which admin roles exist in Kiteworks, like System Admin and Application Admin?
  - id: getRestAdminRolesById
    intent: Get an admin role
    question: What are the details of one admin role?
  - id: getRestAdminRolesByIdUsers
    intent: List users with an admin role
    question: Who holds a particular admin role?
  - id: putRestAdminRolesByIdUsersByUserId
    intent: Assign an admin role to a user
    question: How do I make a user an admin?
  - id: deleteRestAdminRolesByIdUsersByUserId
    intent: Remove an admin role from a user
    question: How do I take an admin role away from a user?
  phrasing_ops: 5
  slug: kiteworks-admin-roles-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The Short Links API from Kiteworks — 1 operation(s) for short links.
  name: Kiteworks Short Links API
  phrasing_intents:
  - id: getRestShortLinksByRef
    intent: Look up a short link
    question: How do I see the destination of a short link?
  phrasing_ops: 1
  slug: kiteworks-short-links-api
- baseURL: https://your.kiteworks.domain/rest
  baseurl_source: declared
  description: The Source Types API from Kiteworks — 2 operation(s) for source types.
  name: Kiteworks Source Types API
  phrasing_intents:
  - id: getRestSourceTypes
    intent: List ECM source types
    question: Which Enterprise Content Management source types can users configure?
  - id: getRestSourceTypesById
    intent: Get an ECM source type
    question: What does a particular ECM source type allow users to configure?
  phrasing_ops: 2
  slug: kiteworks-source-types-api
artifact_total: 99
asyncapis:
- description: ''
  name: Kiteworks Pubsub Webhooks
  slug: kiteworks-pubsub-webhooks
collections:
- collection_type: open
  name: Kiteworks API Documentation activities API
  slug: open-kiteworks-activities-api
- collection_type: open
  name: Kiteworks API Documentation activities admin API
  slug: open-kiteworks-admin-api
- collection_type: open
  name: Kiteworks API Documentation activities adminRoles API
  slug: open-kiteworks-adminroles-api
- collection_type: open
  name: Kiteworks API Documentation activities advancedForms API
  slug: open-kiteworks-advancedforms-api
- collection_type: open
  name: Kiteworks API Documentation activities cards API
  slug: open-kiteworks-cards-api
- collection_type: open
  name: Kiteworks API Documentation activities clientEventLogs API
  slug: open-kiteworks-clienteventlogs-api
- collection_type: open
  name: Kiteworks API Documentation activities clients API
  slug: open-kiteworks-clients-api
- collection_type: open
  name: Kiteworks API Documentation activities comments API
  slug: open-kiteworks-comments-api
- collection_type: open
  name: Kiteworks API Documentation activities contacts API
  slug: open-kiteworks-contacts-api
- collection_type: open
  name: Kiteworks API Documentation activities devices API
  slug: open-kiteworks-devices-api
- collection_type: open
  name: Kiteworks API Documentation activities dli API
  slug: open-kiteworks-dli-api
- collection_type: open
  name: Kiteworks API Documentation activities externalDL API
  slug: open-kiteworks-externaldl-api
- collection_type: open
  name: Kiteworks API Documentation activities favorites API
  slug: open-kiteworks-favorites-api
- collection_type: open
  name: Kiteworks API Documentation activities files API
  slug: open-kiteworks-files-api
- collection_type: open
  name: Kiteworks API Documentation activities folders API
  slug: open-kiteworks-folders-api
- collection_type: open
  name: Kiteworks API Documentation activities groups API
  slug: open-kiteworks-groups-api
- collection_type: open
  name: Kiteworks API Documentation activities internal API
  slug: open-kiteworks-internal-api
- collection_type: open
  name: Kiteworks API Documentation activities languages API
  slug: open-kiteworks-languages-api
- collection_type: open
  name: Kiteworks API Documentation activities ldapGroups API
  slug: open-kiteworks-ldapgroups-api
- collection_type: open
  name: Kiteworks API Documentation activities locations API
  slug: open-kiteworks-locations-api
- collection_type: open
  name: Kiteworks API Documentation activities mail API
  slug: open-kiteworks-mail-api
- collection_type: open
  name: Kiteworks API Documentation activities mobileSync API
  slug: open-kiteworks-mobilesync-api
- collection_type: open
  name: Kiteworks API Documentation activities notifications API
  slug: open-kiteworks-notifications-api
- collection_type: open
  name: Kiteworks API Documentation activities permissions API
  slug: open-kiteworks-permissions-api
- collection_type: open
  name: Kiteworks API Documentation activities profiles API
  slug: open-kiteworks-profiles-api
- collection_type: open
  name: Kiteworks API Documentation activities requestFile API
  slug: open-kiteworks-requestfile-api
- collection_type: open
  name: Kiteworks API Documentation activities roles API
  slug: open-kiteworks-roles-api
- collection_type: open
  name: Kiteworks API Documentation activities scim API
  slug: open-kiteworks-scim-api
- collection_type: open
  name: Kiteworks API Documentation activities search API
  slug: open-kiteworks-search-api
- collection_type: open
  name: Kiteworks API Documentation activities settings API
  slug: open-kiteworks-settings-api
- collection_type: open
  name: Kiteworks API Documentation activities sharedMailbox API
  slug: open-kiteworks-sharedmailbox-api
- collection_type: open
  name: Kiteworks API Documentation activities shortLinks API
  slug: open-kiteworks-shortlinks-api
- collection_type: open
  name: Kiteworks API Documentation activities sources API
  slug: open-kiteworks-sources-api
- collection_type: open
  name: Kiteworks API Documentation activities sourceTypes API
  slug: open-kiteworks-sourcetypes-api
- collection_type: open
  name: Kiteworks API Documentation activities system API
  slug: open-kiteworks-system-api
- collection_type: open
  name: Kiteworks API Documentation activities tasks API
  slug: open-kiteworks-tasks-api
- collection_type: open
  name: Kiteworks API Documentation activities uploads API
  slug: open-kiteworks-uploads-api
- collection_type: open
  name: Kiteworks API Documentation activities users API
  slug: open-kiteworks-users-api
- collection_type: open
  name: Kiteworks API Documentation activities userSshPublicKeys API
  slug: open-kiteworks-usersshpublickeys-api
- collection_type: open
  name: Kiteworks API Documentation activities webForms API
  slug: open-kiteworks-webforms-api
- collection_type: open
  name: Kiteworks API Documentation activities webhook API
  slug: open-kiteworks-webhook-api
common:
- group: commercial
  href: https://artifacts.apis.io/kiteworks/plans/kiteworks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kiteworks-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/kiteworks/capabilities/kiteworks-capability-edges.yml
  title: Kiteworks Business Capability Map
  type: CapabilityMap
  url: capabilities/kiteworks-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/kiteworks/overlays/kiteworks-core-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kiteworks-core-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kiteworks/agentic-access/kiteworks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kiteworks-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.kiteworks.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.kiteworks.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.kiteworks.com/api-concepts.html
- group: docs
  title: ''
  type: APIReference
  url: https://developer.kiteworks.com/api-reference.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.kiteworks.com/quick-start.html
- group: operate
  title: ''
  type: Support
  url: https://www.kiteworks.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.kiteworks.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kiteworks
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kiteworks.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://info.kiteworks.com/demo-request
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kiteworks.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kiteworks.com/privacy-policy/
- group: start
  title: ''
  type: Sandbox
  url: https://developer.kiteworks.com/api-playground.html
- group: auth
  href: https://artifacts.apis.io/kiteworks/authentication/kiteworks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kiteworks-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kiteworks/scopes/kiteworks-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kiteworks-scopes.yml
- group: design
  href: https://artifacts.apis.io/kiteworks/conventions/kiteworks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kiteworks-conventions.yml
- group: operate
  href: https://artifacts.apis.io/kiteworks/rate-limits/kiteworks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kiteworks-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/kiteworks/errors/kiteworks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kiteworks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kiteworks/lifecycle/kiteworks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kiteworks-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kiteworks/data-model/kiteworks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kiteworks-data-model.yml
- group: design
  href: https://artifacts.apis.io/kiteworks/conformance/kiteworks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kiteworks-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.kiteworks.com/platform/compliance/
- group: build
  href: https://artifacts.apis.io/kiteworks/packages/kiteworks-packages.yml
  title: ''
  type: Packages
  url: packages/kiteworks-packages.yml
- group: agent
  href: https://artifacts.apis.io/kiteworks/mcp/kiteworks-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kiteworks-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kiteworks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kiteworks/asyncapi/kiteworks-pubsub-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kiteworks-pubsub-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/kiteworks/well-known/kiteworks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kiteworks-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kiteworks/well-known/kiteworks-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kiteworks-security.txt
- group: auth
  title: ''
  type: Security
  url: https://security.kiteworks.com
- group: auth
  href: https://artifacts.apis.io/kiteworks/security/kiteworks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kiteworks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kiteworks/security/kiteworks-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kiteworks-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kiteworks/security/kiteworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kiteworks-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/kiteworks/changelog/kiteworks-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kiteworks-changelog.yml
- group: agent
  href: https://artifacts.apis.io/kiteworks/llms/kiteworks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kiteworks-llms.txt
- group: commercial
  href: https://artifacts.apis.io/kiteworks/terms/kiteworks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kiteworks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kiteworks/privacy/kiteworks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kiteworks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kiteworks/compliance/kiteworks-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kiteworks-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/kiteworks/data-license/kiteworks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kiteworks-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kiteworks/claude-agent-marketplace
created: '2026-07-17'
description: Kiteworks operates a Private Data Network (PDN) that unifies secure email, secure file sharing, secure web forms, managed file transfer (MFT), and SFTP behind a single hardened virtual appliance with a common governance, encryption, and audit layer. The platform targets regulated industries — government, defense, healthcare, financial services, legal, manufacturing, and higher education — where sensitive content leaving the organization must be tracked and provably compliant with regimes such as CMMC 2.0, FedRAMP, HIPAA, GDPR, and NIST 800-171. Kiteworks exposes its platform through a versioned REST API (currently v28) covering files, folders, mail, web forms, users, admin, SCIM provisioning, and search across roughly 400 endpoints, plus a PubSub webhook service for real-time event delivery and an Apache-2.0 licensed Model Context Protocol (MCP) server that lets AI assistants operate on Kiteworks content under OAuth 2.1. The company was formerly known as Accellion.
finops:
- has_sources: true
  method: derived
  name: Kiteworks Finops
  primary_unit: ''
  service_category: ''
  slug: kiteworks-finops
  template: true
image: https://www.kiteworks.com/wp-content/uploads/2026/07/kiteworks-logo-1.svg
layout: provider
mcp_servers:
- description: Official Kiteworks MCP Server (Apache-2.0) letting LLM applications operate on Kiteworks files, folders, forms and user info.
  name: Kiteworks MCP Server
  slug: kiteworks
modified: '2026-07-19'
name: Kiteworks
nav: Providers
network: true
overview: 'Kiteworks publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Activities API, Admin API, Advanced Forms API, and 38 more. Tagged areas include Company, Secure File Sharing, Managed File Transfer, Secure Email, and Data Governance.


  The Kiteworks catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kiteworks'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: Kiteworks Plans Pricing
  plan_count: 2
  slug: kiteworks-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: Kiteworks Rate Limits
  slug: kiteworks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Kiteworks API Rules
  rule_count: 49
  severity_counts:
    error: 33
    hint: 0
    info: 3
    warn: 13
  slug: kiteworks-rules
scopes:
- name: Kiteworks Scopes
  scope_count: 0
  slug: kiteworks-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 59.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.01
  coverage:
    artifact_dirs: 40
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 56.1
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 65.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 41
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/kiteworks/kiteworks-2026-07-25T223908.png
security:
- kind: authentication
  name: Kiteworks Authentication
  slug: kiteworks-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Kiteworks Domain Security
  slug: kiteworks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kiteworks Vulnerability Disclosure
  slug: kiteworks-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Kiteworks Trust Center
  slug: kiteworks-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, FedRAMP, CMMC, FIPS, HIPAA, NIST 800-171, NIST CSF 2.0, GDPR, NIS 2, DORA, TISAX, BSI C5, Cyber Essentials Plus, IRAP, Essential Eight, CPS 234, ITAR, CJIS
skill_count: 5
skills:
- name: Authenticate to the Kiteworks REST API
  slug: kiteworks-authenticate
  url: https://artifacts.apis.io/kiteworks/skills/kiteworks-authenticate.md
- name: Provision and deprovision Kiteworks users over SCIM 2.0
  slug: kiteworks-provision-users-scim
  url: https://artifacts.apis.io/kiteworks/skills/kiteworks-provision-users-scim.md
- name: Request files from an external party and collect the uploads
  slug: kiteworks-request-files-from-external-party
  url: https://artifacts.apis.io/kiteworks/skills/kiteworks-request-files-from-external-party.md
- name: Subscribe to Kiteworks platform events with PubSub webhooks
  slug: kiteworks-subscribe-to-events
  url: https://artifacts.apis.io/kiteworks/skills/kiteworks-subscribe-to-events.md
- name: Upload a file to a Kiteworks folder and share it by secure mail
  slug: kiteworks-upload-and-share-file
  url: https://artifacts.apis.io/kiteworks/skills/kiteworks-upload-and-share-file.md
slug: kiteworks
tags:
- Company
- Secure File Sharing
- Managed File Transfer
- Secure Email
- Data Governance
- Regulatory Compliance
- Content Security
- Private Data Network
- CMMC
- SCIM
website: https://www.kiteworks.com/
---
