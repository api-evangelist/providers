---
access_model:
  confidence: medium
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
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 165
  human_in_the_loop: 3
  name: Box Agentic Access
  operation_count: 297
  slug: box-agentic-access
  summary_line: 297 operations · 165 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A set of endpoints used to manage user authorization process.
  name: Box Authorization API
  phrasing_intents:
  - id: get_authorize
    intent: Start OAuth 2.0 user authorization
    question: How do I send a user to Box to grant my app permission?
  - id: post_oauth2_token
    intent: Exchange an authorization code for an access token
    question: How do I turn an OAuth authorization code into an access token?
  - id: post_oauth2_token#refresh
    intent: Refresh an expired access token
    question: How do I get a new access token once the old one expires?
  - id: post_oauth2_revoke
    intent: Revoke an access token
    question: How do I log a user out by revoking their access token?
  phrasing_ops: 4
  slug: box-authorization-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Classification labels are used for content that is sensitive or under security restrictions.
  name: Box Classifications API
  phrasing_intents:
  - id: get_metadata_templates_enterprise_securityClassification-6VMVochwUWo_schema
    intent: List security classifications
    question: What security classifications are available in my enterprise?
  - id: put_metadata_templates_enterprise_securityClassification-6VMVochwUWo_schema#add
    intent: Add security classifications
    question: How do I add a new security classification label?
  - id: put_metadata_templates_enterprise_securityClassification-6VMVochwUWo_schema#update
    intent: Update security classification labels
    question: Can I change the label or description of an existing security classification?
  - id: post_metadata_templates_schema#classifications
    intent: Initialize security classifications
    question: How do I set up security classifications for an enterprise that has none yet?
  phrasing_ops: 4
  slug: box-classifications-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Classification labels are used for files that are sensitive or under security restrictions.
  name: Box Classifications on Files API
  phrasing_intents:
  - id: get_files_id_metadata_enterprise_securityClassification-6VMVochwUWo
    intent: Get a file's security classification
    question: What security classification label is applied to a file?
  - id: post_files_id_metadata_enterprise_securityClassification-6VMVochwUWo
    intent: Add a security classification to a file
    question: How do I apply a security classification label to a file?
  - id: put_files_id_metadata_enterprise_securityClassification-6VMVochwUWo
    intent: Update a file's security classification
    question: Can I change the classification label on a file that already has one?
  - id: delete_files_id_metadata_enterprise_securityClassification-6VMVochwUWo
    intent: Remove a file's security classification
    question: How do I remove the security classification from a file?
  phrasing_ops: 4
  slug: box-classifications-on-files-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Classification labels are used for folders that are sensitive or under security restrictions.
  name: Box Classifications on Folders API
  phrasing_intents:
  - id: get_folders_id_metadata_enterprise_securityClassification-6VMVochwUWo
    intent: Get a folder's security classification
    question: What security classification is applied to a folder?
  - id: post_folders_id_metadata_enterprise_securityClassification-6VMVochwUWo
    intent: Add a security classification to a folder
    question: How do I apply a security classification label to a folder?
  - id: put_folders_id_metadata_enterprise_securityClassification-6VMVochwUWo
    intent: Update a folder's security classification
    question: Can I change the classification label on a folder?
  - id: delete_folders_id_metadata_enterprise_securityClassification-6VMVochwUWo
    intent: Remove a folder's security classification
    question: How do I remove the classification from a folder?
  phrasing_ops: 4
  slug: box-classifications-on-folders-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Collaborations define access permissions for users and groups to files and folders, similar to access control lists.
  name: Box Collaborations API
  phrasing_intents:
  - id: get_collaborations_id
    intent: Get a collaboration
    question: What are the details of a specific collaboration?
  - id: put_collaborations_id
    intent: Update or accept a collaboration
    question: How do I accept a pending collaboration invite?
  - id: delete_collaborations_id
    intent: Remove a collaboration
    question: How do I remove someone's access to a file or folder?
  - id: post_collaborations
    intent: Share a file or folder with a user or group
    question: How do I share a folder with a colleague by email?
  phrasing_ops: 4
  slug: box-collaborations-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A set of endpoints used to retrieve file, folder, pending, and group collaborations.
  name: Box Collaborations (List) API
  phrasing_intents:
  - id: get_files_id_collaborations
    intent: List who has access to a file
    question: Who has been invited to or has access to a particular file?
  - id: get_folders_id_collaborations
    intent: List who has access to a folder
    question: Who has been invited to or has access to a particular folder?
  - id: get_collaborations
    intent: List my pending collaboration invites
    question: Which collaboration invites are still pending for me?
  - id: get_groups_id_collaborations
    intent: List a group's collaborations
    question: Which files and folders has a group been given access to?
  phrasing_ops: 4
  slug: box-collaborations-list-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Collections are a way to group files, folders, and web links without putting them all into a folder.
  name: Box Collections API
  phrasing_intents:
  - id: get_collections
    intent: List a user's collections
    question: Which collections does a user have, like favorites?
  - id: get_collections_id_items
    intent: List the items in a collection
    question: What files and folders are in a collection?
  - id: get_collections_id
    intent: Get a collection by ID
    question: How do I look up a collection by its ID?
  phrasing_ops: 3
  slug: box-collections-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Comments are messages generated users on files, allowing users to collaborate on a file, discussing any feedback they might have on the content.
  name: Box Comments API
  phrasing_intents:
  - id: get_files_id_comments
    intent: List comments on a file
    question: What comments have been left on a file?
  - id: get_comments_id
    intent: Get a comment
    question: Who wrote a specific comment and when?
  - id: put_comments_id
    intent: Edit a comment
    question: Can I edit the text of a comment I already posted?
  - id: delete_comments_id
    intent: Delete a comment
    question: Can I delete a comment I posted by mistake?
  - id: post_comments
    intent: Comment on a file or reply to a comment
    question: How do I leave a comment on a file?
  phrasing_ops: 5
  slug: box-comments-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Device pinners allow enterprises to control what devices can use native Box applications.
  name: Box Device Pinners API
  phrasing_intents:
  - id: get_device_pinners_id
    intent: Get a device pin
    question: How do I look up one device pin by its ID?
  - id: delete_device_pinners_id
    intent: Remove a device pin
    question: How do I unpin a device from the enterprise?
  - id: get_enterprises_id_device_pinners
    intent: List an enterprise's device pins
    question: Which devices are pinned in my enterprise?
  phrasing_ops: 3
  slug: box-device-pinners-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A set of endpoints that manage domains for which users can collaborate with files and folders in an enterprise.
  name: Box Domain Restrictions for Collaborations API
  phrasing_intents:
  - id: get_collaboration_whitelist_entries
    intent: List allowed collaboration domains
    question: Which domains are allowed to collaborate in my enterprise?
  - id: post_collaboration_whitelist_entries
    intent: Add a domain to the allowed collaboration list
    question: How do I let a new domain collaborate with my enterprise?
  - id: get_collaboration_whitelist_entries_id
    intent: Get an allowed collaboration domain
    question: What direction is a specific allowed collaboration domain set to?
  - id: delete_collaboration_whitelist_entries_id
    intent: Remove a domain from allowed collaboration list
    question: How do I stop a domain from collaborating with my enterprise?
  phrasing_ops: 4
  slug: box-domain-restrictions-for-collaborations-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A set of endpoints that allow exempting users from restrictions imposed by the list of allowed collaboration domains for a specific enterprise.
  name: Box Domain Restrictions (User Exemptions) API
  phrasing_intents:
  - id: get_collaboration_whitelist_exempt_targets
    intent: List users exempt from collaboration domain restrictions
    question: Which users are exempt from the allowed collaboration domains?
  - id: post_collaboration_whitelist_exempt_targets
    intent: Exempt a user from collaboration domain restrictions
    question: How do I let a user collaborate outside the allowed domains?
  - id: get_collaboration_whitelist_exempt_targets_id
    intent: Get a user exempt from collaboration domain restrictions
    question: Which user does a specific collaboration exemption apply to?
  - id: delete_collaboration_whitelist_exempt_targets_id
    intent: Remove a user from collaboration domain exemptions
    question: How do I stop a user from collaborating outside the allowed domains?
  phrasing_ops: 4
  slug: box-domain-restrictions-user-exemptions-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Downloads allow saving files to the application's server, or directly by the end user in a browser.
  name: Box Downloads API
  phrasing_intents:
  - id: get_files_id_content
    intent: Download a file
    question: How do I download the raw bytes of a file?
  phrasing_ops: 1
  slug: box-downloads-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Email aliases provide a list of emails additional to the user's primary login email.
  name: Box Email Aliases API
  phrasing_intents:
  - id: get_users_id_email_aliases
    intent: List a user's email aliases
    question: What secondary email addresses are set up on a user's account?
  - id: post_users_id_email_aliases
    intent: Add an email alias to a user
    question: How do I let a user sign in with an extra email address?
  - id: delete_users_id_email_aliases_id
    intent: Remove an email alias
    question: How do I stop a user from signing in with an alias?
  phrasing_ops: 3
  slug: box-email-aliases-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Events provide a way for an application to subscribe to any actions performed by any user, users, or service in an enterprise.
  name: Box Events API
  phrasing_intents:
  - id: options_events
    intent: Get long-poll URLs for events
    question: Which long-poll URLs can I use to get real-time user events?
  - id: get_events
    intent: List user or enterprise events
    question: How do I see a year of past events for a user or the whole enterprise?
  phrasing_ops: 2
  slug: box-events-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: File Requests provide a fast and secure way to request files and associated metadata from anyone. Users can create new file requests based on an existing file request, update file request settings, ac
  name: Box File Requests API
  phrasing_intents:
  - id: get_file_requests_id
    intent: Get a file request
    question: What are the details of a file request?
  - id: put_file_requests_id
    intent: Activate, deactivate or rename a file request
    question: How do I deactivate a file request so no more files can be submitted?
  - id: delete_file_requests_id
    intent: Delete a file request
    question: Can I permanently delete a file request?
  - id: post_file_requests_id_copy
    intent: Copy a file request to another folder
    question: How do I reuse an existing file request on a different folder?
  phrasing_ops: 4
  slug: box-file-requests-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A legal hold is a process that an enterprise can use to preserve all forms of potentially relevant information when litigation is pending or reasonably anticipated. A File Version Legal Hold represent
  name: Box File Version Legal Holds API
  phrasing_intents:
  - id: get_file_version_legal_holds_id
    intent: Get a file version's legal hold
    question: Which legal hold policies apply to a specific file version?
  - id: get_file_version_legal_holds
    intent: List file versions on a legal hold
    question: Which file versions are currently on a legal hold?
  phrasing_ops: 2
  slug: box-file-version-legal-holds-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A retention policy blocks permanent deletion of content for a specified amount of time. A file version retention is a record for a retained file.
  name: Box File Version Retentions API
  phrasing_intents:
  - id: get_file_version_retentions
    intent: List file version retentions (deprecated)
    question: Which file versions are under retention under a legacy policy?
  - id: get_file_version_retentions_id
    intent: Get a file version retention (deprecated)
    question: What does a single file version retention record contain?
  phrasing_ops: 2
  slug: box-file-version-retentions-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A set of endpoints used to manage specific versions of a file.
  name: Box File Versions API
  phrasing_intents:
  - id: get_files_id_versions
    intent: List a file's versions
    question: How do I see all the past versions of a file?
  - id: get_files_id_versions_id
    intent: Get one file version
    question: How do I fetch a single past version of a file?
  - id: delete_files_id_versions_id
    intent: Move a file version to the trash
    question: How do I trash an old version of a file?
  - id: put_files_id_versions_id
    intent: Restore a deleted file version
    question: How do I restore a file version after it was deleted?
  - id: post_files_id_versions_current
    intent: Promote an older file version
    question: How do I make an older version the current file?
  phrasing_ops: 5
  slug: box-file-versions-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Files, together with Folders, are at the core of the Box API. Files can be uploaded and downloaded, as well as hold important metadata information about the content.
  name: Box Files API
  phrasing_intents:
  - id: get_files_id
    intent: Get a file's details
    question: Can I look up the details of a file by its ID?
  - id: put_files_id
    intent: Rename, move or lock a file
    question: How do I rename a file or move it to another folder?
  - id: delete_files_id
    intent: Delete a file
    question: How do I permanently delete a file?
  - id: options_files_content
    intent: Check a file upload before sending it
    question: Will Box accept a file of this name and size before I upload it?
  - id: post_files_id_copy
    intent: Copy a file
    question: How do I make a copy of a file?
  - id: get_files_id_thumbnail_id
    intent: Get a thumbnail of a file
    question: Can I get a small image preview of a file?
  phrasing_ops: 6
  slug: box-files-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Folder locks define access restrictions placed by folder owners to prevent specific folders from being moved or deleted.
  name: Box Folder Locks API
  phrasing_intents:
  - id: get_folder_locks
    intent: List locks on a folder
    question: Which operations are locked on a folder?
  - id: post_folder_locks
    intent: Lock a folder against move or delete
    question: How do I prevent a folder from being moved or deleted?
  - id: delete_folder_locks_id
    intent: Remove a folder lock
    question: How do I remove a lock from a folder?
  phrasing_ops: 3
  slug: box-folder-locks-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Folders, together with Files, are at the core of the Box API. Folders can be uploaded and downloaded, as well as hold important metadata information about the content.
  name: Box Folders API
  phrasing_intents:
  - id: get_folders_id
    intent: Get a folder's details
    question: What are the details of a folder, including its first 100 items?
  - id: put_folders_id
    intent: Update a folder
    question: How do I rename a folder?
  - id: delete_folders_id
    intent: Delete a folder
    question: How do I permanently delete a folder?
  - id: get_folders_id_items
    intent: List items in a folder
    question: What files and folders are inside a folder?
  - id: post_folders
    intent: Create a folder
    question: How do I create a new folder inside a parent folder?
  - id: post_folders_id_copy
    intent: Copy a folder
    question: How do I make a copy of a folder?
  phrasing_ops: 6
  slug: box-folders-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Group memberships signify that a user is a part of the group.
  name: Box Group Memberships API
  phrasing_intents:
  - id: get_users_id_memberships
    intent: List the groups a user belongs to
    question: Which groups is a particular user a member of?
  - id: get_groups_id_memberships
    intent: List the members of a group
    question: Who are the members of a given group?
  - id: post_group_memberships
    intent: Add a user to a group
    question: How do I add a user to a group?
  - id: get_group_memberships_id
    intent: Get a group membership
    question: What role does a specific user hold in a group?
  - id: put_group_memberships_id
    intent: Change a user's role in a group
    question: How do I change a user's role in a group?
  - id: delete_group_memberships_id
    intent: Remove a user from a group
    question: How do I remove a user from a group?
  phrasing_ops: 6
  slug: box-group-memberships-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Groups created in an enterprise.
  name: Box Groups API
  phrasing_intents:
  - id: get_groups
    intent: List enterprise groups
    question: Which groups exist in our enterprise?
  - id: post_groups
    intent: Create an enterprise group
    question: How do I create a new group of users in the enterprise?
  - id: get_groups_id
    intent: Get an enterprise group
    question: What are the details of a specific enterprise group?
  - id: put_groups_id
    intent: Update an enterprise group
    question: How do I rename an existing enterprise group?
  - id: delete_groups_id
    intent: Delete an enterprise group
    question: How do I permanently remove a group from the enterprise?
  phrasing_ops: 5
  slug: box-groups-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Integration Mappings allow the users to manage where content from partner apps is stored in Box.
  name: Box Integration Mappings API
  phrasing_intents:
  - id: get_integration_mappings_slack
    intent: List Slack integration mappings
    question: Which Slack channels are mapped to Box items in my enterprise?
  - id: post_integration_mappings_slack
    intent: Map a Slack channel to a Box item
    question: How do I sync a Slack channel to a Box folder so files are shared automatically?
  - id: put_integration_mappings_slack_id
    intent: Update a Slack integration mapping
    question: Can I change the Box folder a Slack integration mapping points to?
  - id: delete_integration_mappings_slack_id
    intent: Delete a Slack integration mapping
    question: How do I stop a Slack integration mapping from syncing?
  - id: get_integration_mappings_teams
    intent: List Teams integration mappings
    question: Which Teams channels are mapped to Box items in my enterprise?
  - id: post_integration_mappings_teams
    intent: Map a Teams channel to a folder
    question: How do I connect a Teams channel to a Box folder?
  - id: put_integration_mappings_teams_id
    intent: Change the folder a Teams mapping points to
    question: Can I move an existing Teams integration to a different folder?
  - id: delete_integration_mappings_teams_id
    intent: Delete a Teams integration mapping
    question: How do I stop a Teams integration mapping from syncing?
  phrasing_ops: 8
  slug: box-integration-mappings-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Invites are used to invite the user to an enterprise.
  name: Box Invites API
  phrasing_intents:
  - id: post_invites
    intent: Invite an external user to an enterprise
    question: How do I invite an existing external user to my enterprise?
  - id: get_invites_id
    intent: Check an enterprise invite's status
    question: Has the external user accepted my enterprise invite?
  phrasing_ops: 2
  slug: box-invites-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A legal hold is a process that an enterprise can use to preserve all forms of potentially relevant information when litigation is pending or reasonably anticipated.
  name: Box Legal Hold Policies API
  phrasing_intents:
  - id: get_legal_hold_policies
    intent: List legal hold policies
    question: Which legal hold policies exist in my enterprise?
  - id: post_legal_hold_policies
    intent: Create a legal hold policy
    question: How do I put a legal hold on files for a specific date range?
  - id: get_legal_hold_policies_id
    intent: Get a legal hold policy
    question: What are the details of one legal hold policy?
  - id: put_legal_hold_policies_id
    intent: Update a legal hold policy
    question: How do I rename an existing legal hold policy?
  - id: delete_legal_hold_policies_id
    intent: Remove a legal hold policy
    question: How do I delete a legal hold policy?
  phrasing_ops: 5
  slug: box-legal-hold-policies-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A Legal Hold Policy Assignment is a relation between a policy and custodian. In this case, as custodian can be a user, folder, file, or file version.
  name: Box Legal Hold Policy Assignments API
  phrasing_intents:
  - id: get_legal_hold_policy_assignments
    intent: List items a legal hold policy is assigned to
    question: Which files and folders have a legal hold policy applied?
  - id: post_legal_hold_policy_assignments
    intent: Assign a legal hold to an item
    question: How do I put a legal hold on a folder or user?
  - id: get_legal_hold_policy_assignments_id
    intent: Get a legal hold assignment
    question: What does a specific legal hold assignment cover?
  - id: delete_legal_hold_policy_assignments_id
    intent: Remove a legal hold from an item
    question: How do I lift a legal hold from a folder?
  - id: get_legal_hold_policy_assignments_id_files_on_hold
    intent: List files currently on hold
    question: Which files are currently under legal hold?
  - id: get_legal_hold_policy_assignments_id_file_versions_on_hold
    intent: List previous file versions on hold
    question: Which earlier versions of files are still on hold?
  phrasing_ops: 6
  slug: box-legal-hold-policy-assignments-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A metadata cascade policy describes how metadata instances applied to a folder should be applied to any item within that folder.
  name: Box Metadata Cascade Policies API
  phrasing_intents:
  - id: get_metadata_cascade_policies
    intent: List metadata cascade policies on a folder
    question: Which metadata cascade policies are applied to a folder?
  - id: post_metadata_cascade_policies
    intent: Cascade metadata down a folder
    question: How do I apply a metadata template to a folder and its files?
  - id: get_metadata_cascade_policies_id
    intent: Get a metadata cascade policy
    question: What template and scope does a cascade policy use?
  - id: delete_metadata_cascade_policies_id
    intent: Remove a metadata cascade policy
    question: How do I stop a metadata cascade policy from applying?
  - id: post_metadata_cascade_policies_id_apply
    intent: Force a cascade policy onto a folder's children
    question: How do I make a new cascade policy apply to existing files?
  phrasing_ops: 5
  slug: box-metadata-cascade-policies-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A metadata instance describes the relation between a template and a file, including the values that are assigned for every field.
  name: Box Metadata Instances (Files) API
  phrasing_intents:
  - id: get_files_id_metadata
    intent: List metadata templates on a file
    question: Which metadata templates are applied to a file?
  - id: get_files_id_metadata_id_id
    intent: Get a metadata instance on a file
    question: What values are stored in one metadata template on a file?
  - id: post_files_id_metadata_id_id
    intent: Apply a metadata template to a file
    question: How do I attach a metadata template to a file?
  - id: put_files_id_metadata_id_id
    intent: Update a metadata instance on a file
    question: How do I change the values in a metadata template on a file?
  - id: delete_files_id_metadata_id_id
    intent: Remove a metadata instance from a file
    question: How do I remove a metadata template from a file?
  phrasing_ops: 5
  slug: box-metadata-instances-files-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A metadata instance describes the relation between a template and a folder, including the values that are assigned for every field.
  name: Box Metadata Instances (Folders) API
  phrasing_intents:
  - id: get_folders_id_metadata
    intent: List metadata on a folder
    question: What metadata templates are applied to a folder?
  - id: get_folders_id_metadata_id_id
    intent: Get one metadata instance on a folder
    question: What values does one specific metadata template hold on a folder?
  - id: post_folders_id_metadata_id_id
    intent: Apply a metadata template to a folder
    question: How do I tag a folder with a metadata template?
  - id: put_folders_id_metadata_id_id
    intent: Update a folder's metadata instance
    question: How do I change the values of metadata already on a folder?
  - id: delete_folders_id_metadata_id_id
    intent: Remove a folder's metadata instance
    question: How do I remove metadata from a folder?
  phrasing_ops: 5
  slug: box-metadata-instances-folders-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A metadata template describes a reusable set of key/value pairs that can be assigned to a file.
  name: Box Metadata Templates API
  phrasing_intents:
  - id: get_metadata_templates
    intent: Find a metadata template by instance ID
    question: How do I look up a metadata template when I only have an instance ID?
  - id: get_metadata_templates_id_id_schema
    intent: Get a metadata template's schema
    question: What fields does a metadata template define?
  - id: put_metadata_templates_id_id_schema
    intent: Update a metadata template
    question: How do I change the fields on an existing metadata template?
  - id: delete_metadata_templates_id_id_schema
    intent: Delete a metadata template and its instances
    question: Can I permanently delete a metadata template along with all its instances?
  - id: get_metadata_templates_id
    intent: Get a metadata template by ID
    question: How do I retrieve a metadata template when I know its template ID?
  - id: get_metadata_templates_global
    intent: List global metadata templates
    question: What generic metadata templates are available to every enterprise?
  - id: get_metadata_templates_enterprise
    intent: List enterprise metadata templates
    question: Which metadata templates are created for my enterprise?
  - id: post_metadata_templates_schema
    intent: Create a metadata template
    question: How do I create a metadata template for files and folders?
  phrasing_ops: 8
  slug: box-metadata-templates-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Recent items represent items such as files or folders that the user accessed recently.
  name: Box Recent Items API
  phrasing_intents:
  - id: get_recent_items
    intent: List recently accessed items
    question: Which files and folders has my user accessed recently?
  phrasing_ops: 1
  slug: box-recent-items-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A retention policy blocks permanent deletion of content for a specified amount of time. Admins can create retention policies and then assign them to specific folders or their entire enterprise.
  name: Box Retention Policies API
  phrasing_intents:
  - id: get_retention_policies
    intent: List retention policies
    question: Which retention policies are set up in our enterprise?
  - id: post_retention_policies
    intent: Create a retention policy
    question: How do I create a retention policy that deletes content after a set number of days?
  - id: get_retention_policies_id
    intent: Get a retention policy
    question: What disposition action and length does a specific retention policy use?
  - id: put_retention_policies_id
    intent: Update a retention policy
    question: Can I change the disposition action of an existing retention policy?
  - id: delete_retention_policies_id
    intent: Delete a retention policy
    question: How do I permanently delete a retention policy?
  phrasing_ops: 5
  slug: box-retention-policies-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A Retention Policy Assignment is a relation between a policy and folder or enterprise. Creating an assignment puts a retention on all the file versions that belong to that folder or enterprise.
  name: Box Retention Policy Assignments API
  phrasing_intents:
  - id: get_retention_policies_id_assignments
    intent: List items a retention policy is assigned to
    question: Which items have a given retention policy applied?
  - id: post_retention_policy_assignments
    intent: Apply a retention policy to an item
    question: How do I put a retention policy on a folder or file?
  - id: get_retention_policy_assignments_id
    intent: Get a retention policy assignment
    question: What does one retention policy assignment look like?
  - id: delete_retention_policy_assignments_id
    intent: Remove a retention policy assignment
    question: How do I take a retention policy off a folder?
  - id: get_retention_policy_assignments_id_files_under_retention
    intent: List files under retention
    question: Which files are currently under retention?
  - id: get_retention_policy_assignments_id_file_versions_under_retention
    intent: List file versions under retention
    question: Which file versions are under retention?
  phrasing_ops: 6
  slug: box-retention-policy-assignments-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: The Box API provides a way to find content in Box using full-text search queries.
  name: Box Search API
  phrasing_intents:
  - id: post_metadata_queries_execute_read
    intent: Query files and folders by metadata
    question: How do I find files that match a metadata template?
  - id: get_search
    intent: Search files, folders and shared links
    question: How do I search my files for a word?
  phrasing_ops: 2
  slug: box-search-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Session termination API is used to validate the roles and permissions of the group, and creates asynchronous jobs to terminate the group's sessions.
  name: Box Session Termination API
  phrasing_intents:
  - id: post_users_terminate_sessions
    intent: Terminate sessions for users
    question: How do I force all sessions of several users to end?
  - id: post_groups_terminate_sessions
    intent: Terminate sessions for a group
    question: How do I revoke all sessions for every user in a group?
  phrasing_ops: 2
  slug: box-session-termination-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Files shared links are URLs that are generated for files stored in Box, which provide direct, read-only access to the resource.
  name: Box Shared Links (Files) API
  phrasing_intents:
  - id: get_shared_items
    intent: Resolve a shared link to its file
    question: How do I find the file behind a shared link?
  - id: get_files_id#get_shared_link
    intent: Get a file's shared link
    question: What shared link has been set on a file?
  - id: put_files_id#add_shared_link
    intent: Add a shared link to a file
    question: How do I share a file with a link?
  - id: put_files_id#update_shared_link
    intent: Update a file's shared link
    question: Can I change the access level of an existing shared link?
  - id: put_files_id#remove_shared_link
    intent: Remove a shared link from a file
    question: How do I stop sharing a file by removing its link?
  phrasing_ops: 5
  slug: box-shared-links-files-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Folders shared links are URLs that are generated for folders stored in Box, which provide direct, read-only access to the resource.
  name: Box Shared Links (Folders) API
  phrasing_intents:
  - id: get_shared_items#folders
    intent: Find the folder behind a shared link
    question: Which folder does a shared link point to?
  - id: get_folders_id#get_shared_link
    intent: Get a folder's shared link
    question: Is a folder shared, and what are the share settings?
  - id: put_folders_id#add_shared_link
    intent: Share a folder with a link
    question: How do I share a folder with a link anyone can open?
  - id: put_folders_id#update_shared_link
    intent: Change a folder's shared link settings
    question: Can I change who can download a folder's shared link?
  - id: put_folders_id#remove_shared_link
    intent: Remove a folder's shared link
    question: How do I stop sharing a folder by removing its link?
  phrasing_ops: 5
  slug: box-shared-links-folders-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Web links for files are URLs that are generated for web links in Box, which provide direct, read-only access to the resource.
  name: Box Shared Links (Web Links) API
  phrasing_intents:
  - id: get_shared_items#web_links
    intent: Look up a web link from its shared link
    question: How do I get the web link behind a shared link URL?
  - id: get_web_links_id#get_shared_link
    intent: Get a web link's shared link
    question: What shared link settings does a web link have?
  - id: put_web_links_id#add_shared_link
    intent: Add a shared link to a web link
    question: How do I make a web link shareable with a link?
  - id: put_web_links_id#update_shared_link
    intent: Update a web link's shared link
    question: Can I change the password on an existing web link shared link?
  - id: put_web_links_id#remove_shared_link
    intent: Remove a web link's shared link
    question: How do I stop sharing a web link by removing its shared link?
  phrasing_ops: 5
  slug: box-shared-links-web-links-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Shield information barrier reports contain information on what existing collaborations will be removed permanently when the information barrier is enabled.
  name: Box Shield Information Barrier Reports API
  phrasing_intents:
  - id: get_shield_information_barrier_reports
    intent: List information barrier reports
    question: Which information barrier reports exist for a given barrier?
  - id: post_shield_information_barrier_reports
    intent: Create an information barrier report
    question: How do I generate a report for an information barrier?
  - id: get_shield_information_barrier_reports_id
    intent: Get an information barrier report
    question: What does one information barrier report contain?
  phrasing_ops: 3
  slug: box-shield-information-barrier-reports-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Shield information barrier segment member represents a user that is assigned to a specific segment.
  name: Box Shield Information Barrier Segment Members API
  phrasing_intents:
  - id: get_shield_information_barrier_segment_members_id
    intent: Get an information barrier segment member
    question: Which users are members of a given information barrier segment?
  - id: delete_shield_information_barrier_segment_members_id
    intent: Remove an information barrier segment member
    question: How do I remove a user from an information barrier segment?
  - id: get_shield_information_barrier_segment_members
    intent: List users in an information barrier segment
    question: Who is a member of a particular information barrier segment?
  - id: post_shield_information_barrier_segment_members
    intent: Add a user to an information barrier segment
    question: How do I restrict a user from seeing content in a segment?
  phrasing_ops: 4
  slug: box-shield-information-barrier-segment-members-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Shield information barrier segment restriction is an access restriction based on the content (file or folder) owner.
  name: Box Shield Information Barrier Segment Restrictions API
  phrasing_intents:
  - id: get_shield_information_barrier_segment_restrictions_id
    intent: Get an information barrier restriction
    question: What are the details of one information barrier segment restriction?
  - id: delete_shield_information_barrier_segment_restrictions_id
    intent: Delete an information barrier restriction
    question: How do I remove an information barrier restriction?
  - id: get_shield_information_barrier_segment_restrictions
    intent: List information barrier restrictions
    question: Which members are restricted by an information barrier segment?
  - id: post_shield_information_barrier_segment_restrictions
    intent: Create an information barrier restriction
    question: How do I restrict members from sharing within an information barrier segment?
  phrasing_ops: 4
  slug: box-shield-information-barrier-segment-restrictions-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Shield information barrier segment represents a defined group of users. A user can be a member of only one segment, which makes segments different from groups.
  name: Box Shield Information Barrier Segments API
  phrasing_intents:
  - id: get_shield_information_barrier_segments_id
    intent: Get an information barrier segment
    question: What are the details of one information barrier segment?
  - id: delete_shield_information_barrier_segments_id
    intent: Delete an information barrier segment
    question: How do I remove an information barrier segment?
  - id: put_shield_information_barrier_segments_id
    intent: Rename or redescribe an information barrier segment
    question: Can I rename an information barrier segment?
  - id: get_shield_information_barrier_segments
    intent: List segments of an information barrier
    question: Which segments make up an information barrier?
  - id: post_shield_information_barrier_segments
    intent: Create an information barrier segment
    question: How do I create a segment inside an information barrier?
  phrasing_ops: 5
  slug: box-shield-information-barrier-segments-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Shield information barrier in Box defines an ethical wall. An ethical wall is a mechanism that prevents exchanges or communication that could lead to conflicts of interest and therefore result in busi
  name: Box Shield Information Barriers API
  phrasing_intents:
  - id: get_shield_information_barriers_id
    intent: Get an information barrier
    question: How do I look up one information barrier by its ID?
  - id: post_shield_information_barriers_change_status
    intent: Change an information barrier's status
    question: Can I pause or reactivate an information barrier?
  - id: get_shield_information_barriers
    intent: List information barriers
    question: Which information barriers exist in my enterprise?
  - id: post_shield_information_barriers
    intent: Create an information barrier
    question: How do I create an information barrier to separate people in my firm?
  phrasing_ops: 4
  slug: box-shield-information-barriers-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Box Skills are designed to allow custom processing of files uploaded to Box, with the intent of enhancing the underlying metadata of the file.
  name: Box Skills API
  phrasing_intents:
  - id: get_files_id_metadata_global_boxSkillsCards
    intent: List a file's Box Skill cards
    question: Which Box Skill cards are attached to a file?
  - id: post_files_id_metadata_global_boxSkillsCards
    intent: Add Box Skill cards to a file
    question: How do I attach new skill cards to a file?
  - id: put_files_id_metadata_global_boxSkillsCards
    intent: Update skills cards on a file
    question: How do I attach or update skills cards on a file?
  - id: delete_files_id_metadata_global_boxSkillsCards
    intent: Remove Box Skill cards from a file
    question: Can I remove all skill cards from a file?
  - id: put_skill_invocations_id
    intent: Overwrite a file's skill cards via a skill invocation
    question: Can I overwrite every skill card on a file through a skill invocation?
  phrasing_ops: 5
  slug: box-skills-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Storage policy assignment represents the storage zone for items in a given enterprise.
  name: Box Standard and Zones Storage Policies API
  phrasing_intents:
  - id: get_storage_policies
    intent: List storage policies
    question: Which storage policies are configured in my enterprise?
  - id: get_storage_policies_id
    intent: Get a storage policy
    question: What are the settings of one storage policy?
  phrasing_ops: 2
  slug: box-standard-and-zones-storage-policies-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Storage policy assignment represents the relation between storage zone and the assigned item (for example a file stored in a specific zone).
  name: Box Standard and Zones Storage Policy Assignments API
  phrasing_intents:
  - id: get_storage_policy_assignments
    intent: List storage policy assignments
    question: Which storage policies are assigned to a user or the whole enterprise?
  - id: post_storage_policy_assignments
    intent: Assign a storage policy to a user
    question: How do I assign a storage policy to a user?
  - id: get_storage_policy_assignments_id
    intent: Get a storage policy assignment
    question: What storage policy is assigned to a particular user?
  - id: put_storage_policy_assignments_id
    intent: Update a storage policy assignment
    question: Can I change the storage policy on an existing assignment?
  - id: delete_storage_policy_assignments_id
    intent: Unassign a storage policy
    question: What happens to a user's files when I unassign their storage policy?
  phrasing_ops: 5
  slug: box-standard-and-zones-storage-policy-assignments-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A task assignment defines which task is assigned to which user to complete.
  name: Box Task Assignments API
  phrasing_intents:
  - id: get_tasks_id_assignments
    intent: List assignments of a task
    question: Who has been assigned a particular task?
  - id: post_task_assignments
    intent: Assign a task to a user
    question: How do I assign a task to a colleague?
  - id: get_task_assignments_id
    intent: Get a task assignment
    question: What state is a specific task assignment in?
  - id: put_task_assignments_id
    intent: Update a task assignment
    question: How do I mark a task assignment as completed?
  - id: delete_task_assignments_id
    intent: Unassign a task
    question: How do I remove a user's assignment to a task?
  phrasing_ops: 5
  slug: box-task-assignments-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Tasks allow users to request collaborators on a file to review a file or complete a piece of work. Tasks can be used by developers to create file-centric workflows.
  name: Box Tasks API
  phrasing_intents:
  - id: get_files_id_tasks
    intent: List tasks on a file
    question: What tasks are open on a file?
  - id: post_tasks
    intent: Create a task on a file
    question: How do I ask a colleague to review a file?
  - id: get_tasks_id
    intent: Get a task
    question: What is the status of a specific task?
  - id: put_tasks_id
    intent: Update a task
    question: Can I change the due date of an existing task?
  - id: delete_tasks_id
    intent: Remove a task
    question: How do I remove a task from a file?
  phrasing_ops: 5
  slug: box-tasks-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A set of endpoints used to manage terms of service agreements.
  name: Box Terms of Service API
  phrasing_intents:
  - id: get_terms_of_services
    intent: List the enterprise's terms of service
    question: What terms of service does our enterprise currently have?
  - id: post_terms_of_services
    intent: Create terms of service for the enterprise
    question: How do I add new terms of service for our enterprise?
  - id: get_terms_of_services_id
    intent: Get a terms of service document
    question: What are the terms of service text for a version?
  - id: put_terms_of_services_id
    intent: Update a terms of service document
    question: How do I make a new terms of service text live?
  phrasing_ops: 4
  slug: box-terms-of-service-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A set of endpoints used to manage the status of terms of service for a particular user.
  name: Box Terms of Service User Statuses API
  phrasing_intents:
  - id: get_terms_of_service_user_statuses
    intent: List users' terms of service status
    question: Has each user accepted the terms of service?
  - id: post_terms_of_service_user_statuses
    intent: Record a user's terms of service acceptance
    question: How do I record that a new user accepted the terms of service?
  - id: put_terms_of_service_user_statuses_id
    intent: Update a user's terms of service status
    question: Can I change a user's terms of service acceptance after the fact?
  phrasing_ops: 3
  slug: box-terms-of-service-user-statuses-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: API designed to move all of the items (files, folders and workflows) owned by a user into another user's account.
  name: Box Transfer Folders API
  phrasing_intents:
  - id: put_users_id_folders_0
    intent: Move a user's owned folders to another user
    question: How do I move all of a user's owned folders into another user's account?
  phrasing_ops: 1
  slug: box-transfer-folders-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Files that were deleted and are in trash.
  name: Box Trashed Files API
  phrasing_intents:
  - id: post_files_id
    intent: Restore a trashed file
    question: How do I bring a file back from the trash?
  - id: get_files_id_trash
    intent: Get a trashed file
    question: Is a particular file still in the trash?
  - id: delete_files_id_trash
    intent: Permanently delete a trashed file
    question: How do I permanently delete a file from the trash?
  phrasing_ops: 3
  slug: box-trashed-files-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Folders that were deleted and are in trash.
  name: Box Trashed Folders API
  phrasing_intents:
  - id: post_folders_id
    intent: Restore a folder from the trash
    question: How do I bring a folder back from the trash?
  - id: get_folders_id_trash
    intent: Get a folder in the trash
    question: What is the status of a folder that was moved to the trash?
  - id: delete_folders_id_trash
    intent: Permanently delete a folder from the trash
    question: How do I permanently delete a folder from the trash?
  phrasing_ops: 3
  slug: box-trashed-folders-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Items that were deleted and are in trash.
  name: Box Trashed Items API
  phrasing_intents:
  - id: get_folders_trash_items
    intent: List items in the trash
    question: Which files and folders are in the trash?
  phrasing_ops: 1
  slug: box-trashed-items-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Web links that were deleted and are in trash.
  name: Box Trashed Web Links API
  phrasing_intents:
  - id: post_web_links_id
    intent: Restore a trashed web link
    question: How do I bring a web link back from the trash?
  - id: get_web_links_id_trash
    intent: Get a trashed web link
    question: What are the details of a web link that's in the trash?
  - id: delete_web_links_id_trash
    intent: Permanently delete a trashed web link
    question: How do I permanently delete a web link from the trash?
  phrasing_ops: 3
  slug: box-trashed-web-links-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: The direct file upload API supports files up to 50MB in size and sends all the binary data to the Box API in 1 API request.
  name: Box Uploads API
  phrasing_intents:
  - id: post_files_id_content
    intent: Replace a file's content
    question: How do I replace the content of a file I already have in Box?
  - id: post_files_content
    intent: Upload a new file
    question: How do I upload a new file to Box?
  phrasing_ops: 2
  slug: box-uploads-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: The chunked upload endpoints support files from 20MB in size and allow an application to upload the file in parts, allowing for more control to catch any errors and retry parts individually.
  name: Box Uploads (Chunked) API
  phrasing_intents:
  - id: post_files_upload_sessions
    intent: Start a new file upload session
    question: How do I start a new upload session for a file I'm about to upload?
  - id: post_files_id_upload_sessions
    intent: Create an upload session for a file
    question: How do I resume an upload to a file that's already in Box?
  - id: get_files_upload_sessions_id
    intent: Get an upload session
    question: What is the status of an upload session I started?
  - id: put_files_upload_sessions_id
    intent: Upload a chunk of a file
    question: How do I upload a chunk of a file to an upload session?
  - id: delete_files_upload_sessions_id
    intent: Abort an upload session
    question: Can I cancel an upload session and throw away everything I uploaded?
  - id: get_files_upload_sessions_id_parts
    intent: List chunks uploaded to a session
    question: Which chunks of my file have already been uploaded to an upload session?
  - id: post_files_upload_sessions_id_plan
    intent: Plan an upload by checking cached parts
    question: Can I check which parts of a file already exist on the server before uploading?
  - id: post_files_upload_sessions_id_commit
    intent: Commit an upload session into a file
    question: How do I turn an upload session into a real file?
  phrasing_ops: 8
  slug: box-uploads-chunked-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: User avatars are JPG or PNG files uploaded to Box to represent the user image. They are then displayed in the user account.
  name: Box User Avatars API
  phrasing_intents:
  - id: get_users_id_avatar
    intent: Get a user's avatar image
    question: How do I download the profile picture of a user?
  - id: post_users_id_avatar
    intent: Upload or replace a user's avatar
    question: How do I set a profile picture for a user?
  - id: delete_users_id_avatar
    intent: Remove a user's avatar
    question: How do I clear a user's profile picture?
  phrasing_ops: 3
  slug: box-user-avatars-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Box API supports a variety of users, ranging from real employees logging in with their Managed User account, to applications using App Users to drive powerful automation workflows.
  name: Box Users API
  phrasing_intents:
  - id: get_users
    intent: List enterprise users
    question: Who are all the users in my enterprise?
  - id: post_users
    intent: Create a managed user
    question: How do I add a new managed user to my enterprise?
  - id: get_users_me
    intent: Get the current user
    question: What are my own user details?
  - id: get_users_id
    intent: Get an enterprise user
    question: How do I look up one enterprise user by ID?
  - id: put_users_id
    intent: Update an enterprise user
    question: How do I change a user's role or job title?
  - id: delete_users_id
    intent: Delete an enterprise user
    question: How do I delete a user who still owns files?
  phrasing_ops: 6
  slug: box-users-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A watermark is a semi-transparent overlay on an embedded file preview that displays a viewer's email address or user ID and the time of access over the file.
  name: Box Watermarks (Files) API
  phrasing_intents:
  - id: get_files_id_watermark
    intent: Get the watermark on a file
    question: What watermark is applied to a document?
  - id: put_files_id_watermark
    intent: Apply or update a watermark on a file
    question: How do I add a watermark to a document?
  - id: delete_files_id_watermark
    intent: Remove the watermark from a file
    question: How do I remove a watermark from a document?
  phrasing_ops: 3
  slug: box-watermarks-files-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A watermark is a semi-transparent overlay on an embedded folder preview that displays a viewer's email address or user ID and the time of access over the folder content.
  name: Box Watermarks (Folders) API
  phrasing_intents:
  - id: get_folders_id_watermark
    intent: Get a folder's watermark
    question: What watermark is applied to a folder?
  - id: put_folders_id_watermark
    intent: Apply or update a folder watermark
    question: How do I stamp a watermark on a folder?
  - id: delete_folders_id_watermark
    intent: Remove a folder's watermark
    question: How do I remove a watermark from a folder?
  phrasing_ops: 3
  slug: box-watermarks-folders-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Web links are objects that point to URLs. These objects are also known as bookmarks within the Box web application.
  name: Box Web Links API
  phrasing_intents:
  - id: post_web_links
    intent: Create a web link to a URL
    question: How do I create a web link to a website in a folder?
  - id: get_web_links_id
    intent: Get a web link
    question: What URL and description does a web link have?
  - id: put_web_links_id
    intent: Update a web link
    question: How do I change the URL a web link points to?
  - id: delete_web_links_id
    intent: Delete a web link
    question: How do I remove a web link from a folder?
  phrasing_ops: 4
  slug: box-web-links-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Webhooks allow you to monitor Box content for events, and receive notifications to a URL of your choice when they occur. For example, a workflow may include waiting for a file to be downloaded to dele
  name: Box Webhooks API
  phrasing_intents:
  - id: get_webhooks
    intent: List my application's webhooks
    question: Which webhooks has my app registered?
  - id: post_webhooks
    intent: Create a webhook
    question: How do I get notified when a file is shared?
  - id: get_webhooks_id
    intent: Get a webhook
    question: What events does a particular webhook listen for?
  - id: put_webhooks_id
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: delete_webhooks_id
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 5
  slug: box-webhooks-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Box Relay Workflows are objects that represent a named collection of flows.
  name: Box Workflows API
  phrasing_intents:
  - id: get_workflows
    intent: List workflows that start manually
    question: Which workflows can be started manually on a folder?
  - id: post_workflows_id_start
    intent: Start a manual-start workflow
    question: How do I kick off a workflow manually?
  phrasing_ops: 2
  slug: box-workflows-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Zip downloads represent a successful request to create a ZIP archive with files and folders.
  name: Box Zip Downloads API
  phrasing_intents:
  - id: post_zip_downloads
    intent: Request a zip of files and folders
    question: How do I download a large folder and several files as one zip?
  - id: get_zip_downloads_id_content
    intent: Download a zip archive
    question: How do I download the zip once it's ready?
  - id: get_zip_downloads_id_status
    intent: Check a zip download's progress
    question: Has my zip download finished yet?
  phrasing_ops: 3
  slug: box-zip-downloads-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A set of endpoints used to interact with supported LLMs.
  name: Box AI API
  phrasing_intents:
  - id: post_ai_ask
    intent: Ask an AI question about files
    question: Can I ask an AI to summarize a file or a folder?
  - id: post_ai_text_gen
    intent: Generate text from a prompt
    question: Can I get an AI to write text from a prompt?
  - id: get_ai_agent_default
    intent: Get the default AI agent config
    question: What default AI agent settings are available?
  - id: post_ai_extract
    intent: Extract freeform metadata from files
    question: Can I extract key-value metadata from files without a template?
  - id: post_ai_extract_structured
    intent: Extract structured metadata from files
    question: Can I extract metadata into a predefined structure?
  phrasing_ops: 5
  slug: box-ai-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A set of endpoints used to interact with AI Studio.
  name: Box AI Studio API
  phrasing_intents:
  - id: get_ai_agents
    intent: List AI agents
    question: Which AI agents are available for asking questions in AI Studio?
  - id: post_ai_agents
    intent: Create an AI agent
    question: How do I create an AI agent that answers questions?
  - id: put_ai_agents_id
    intent: Update an AI agent
    question: Can I change the capabilities of an existing agent?
  - id: get_ai_agents_id
    intent: Get an AI agent
    question: What capabilities does a specific AI agent have?
  - id: delete_ai_agents_id
    intent: Delete an AI agent
    question: How do I delete an AI agent?
  phrasing_ops: 5
  slug: box-ai-studio-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: The App item associations API from Box — 2 operation(s) for app item associations.
  name: Box App item associations API
  phrasing_intents:
  - id: get_files_id_app_item_associations
    intent: List app items a file is associated with
    question: Which app items are my file associated with?
  - id: get_folders_id_app_item_associations
    intent: List app items a folder is associated with
    question: Which app items are my folder associated with?
  phrasing_ops: 2
  slug: box-app-item-associations-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Box Sign requests are used to submit a file for signature.
  name: Box Box Sign requests API
  phrasing_intents:
  - id: post_sign_requests_id_cancel
    intent: Cancel a Box Sign request
    question: How do I cancel a Box Sign request before it's signed?
  - id: post_sign_requests_id_resend
    intent: Resend a Box Sign request email
    question: How do I resend the signature request email to signers who haven't signed yet?
  - id: get_sign_requests_id
    intent: Get a Box Sign request
    question: What are the details of a specific Box Sign request?
  - id: get_sign_requests
    intent: List Box Sign requests
    question: Which signature requests have I created?
  - id: post_sign_requests
    intent: Create a Box Sign request
    question: How do I send a document out for signature using Box Sign?
  phrasing_ops: 5
  slug: box-box-sign-requests-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: Sign templates allow you to use a predefined Box Sign template when creating a signature request. The template includes placeholders that are automatically populated with data when creating the reques
  name: Box Box Sign templates API
  phrasing_intents:
  - id: get_sign_templates
    intent: List Box Sign templates
    question: Which Box Sign templates have I created?
  - id: get_sign_templates_id
    intent: Get a Box Sign template
    question: What are the details of one Box Sign template?
  phrasing_ops: 2
  slug: box-box-sign-templates-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: A metadata taxonomy is a hierarchical classification system that helps organize and manage metadata within an enterprise.
  name: Box Metadata taxonomies API
  phrasing_intents:
  - id: post_metadata_taxonomies
    intent: Create a metadata taxonomy
    question: How do I create a new metadata taxonomy for my enterprise?
  - id: get_metadata_taxonomies_id
    intent: List metadata taxonomies in a namespace
    question: What metadata taxonomies exist in a given namespace?
  - id: get_metadata_taxonomies_id_id
    intent: Get one metadata taxonomy
    question: How do I look up a single metadata taxonomy by its key?
  - id: patch_metadata_taxonomies_id_id
    intent: Rename a metadata taxonomy
    question: Can I rename an existing metadata taxonomy?
  - id: delete_metadata_taxonomies_id_id
    intent: Delete a metadata taxonomy
    question: How do I permanently delete a metadata taxonomy?
  - id: post_metadata_taxonomies_id_id_levels
    intent: Add levels to a metadata taxonomy
    question: How do I add several new levels to an existing taxonomy?
  - id: patch_metadata_taxonomies_id_id_levels_id
    intent: Rename a taxonomy level
    question: Can I rename one level of a metadata taxonomy?
  - id: post_metadata_taxonomies_id_id_levels:append
    intent: Add a level to the end of a taxonomy
    question: How do I append a new level to the bottom of a metadata taxonomy?
  phrasing_ops: 15
  slug: box-metadata-taxonomies-api
- baseURL: https://account.box.com/api/oauth2
  baseurl_source: declared
  description: URLs generated for app items stored in Box, which provide direct, read-only access to the resource.
  name: Box Shared links (App Items) API
  phrasing_intents:
  - id: get_shared_items#app_items
    intent: Resolve a shared link to its item
    question: What file or folder does a shared link point to?
  phrasing_ops: 1
  slug: box-shared-links-app-items-api
artifact_total: 600
collections:
- collection_type: postman
  name: Box Authorize Authorization API
  slug: postman-box-authorization-api
- collection_type: postman
  name: Box Authorization Authorize API
  slug: postman-box-authorize-api
- collection_type: postman
  name: Box Authorize Authorization Classifications API
  slug: postman-box-classifications-api
- collection_type: postman
  name: Box Authorize Authorization Classifications on Files API
  slug: postman-box-classifications-on-files-api
- collection_type: postman
  name: Box Authorize Authorization Classifications on Folders API
  slug: postman-box-classifications-on-folders-api
- collection_type: postman
  name: Box Authorize Authorization Collaboration Whitelist Entries API
  slug: postman-box-collaboration-whitelist-entries-api
- collection_type: postman
  name: Box Authorize Authorization Collaboration Whitelist Exempt Targets API
  slug: postman-box-collaboration-whitelist-exempt-targets-api
- collection_type: postman
  name: Box Authorize Authorization Collaborations API
  slug: postman-box-collaborations-api
- collection_type: postman
  name: Box Authorize Authorization Collaborations (List) API
  slug: postman-box-collaborations-list-api
- collection_type: postman
  name: Box Authorize Authorization Collections API
  slug: postman-box-collections-api
- collection_type: postman
  name: Box Authorize Authorization Comments API
  slug: postman-box-comments-api
- collection_type: postman
  name: Box Authorize Authorization Device Pinners API
  slug: postman-box-device-pinners-api
- collection_type: postman
  name: Box Authorize Authorization Domain Restrictions for Collaborations API
  slug: postman-box-domain-restrictions-for-collaborations-api
- collection_type: postman
  name: Box Authorize Authorization Domain Restrictions (User Exemptions) API
  slug: postman-box-domain-restrictions-user-exemptions-api
- collection_type: postman
  name: Box Authorize Authorization Downloads API
  slug: postman-box-downloads-api
- collection_type: postman
  name: Box Authorize Authorization Email Aliases API
  slug: postman-box-email-aliases-api
- collection_type: postman
  name: Box Authorize Authorization Enterprises API
  slug: postman-box-enterprises-api
- collection_type: postman
  name: Box Authorize Authorization Events API
  slug: postman-box-events-api
- collection_type: postman
  name: Box Authorize Authorization File Requests API
  slug: postman-box-file-requests-api
- collection_type: postman
  name: Box Authorize Authorization File Version Legal Holds API
  slug: postman-box-file-version-legal-holds-api
- collection_type: postman
  name: Box Authorize Authorization File Version Retentions API
  slug: postman-box-file-version-retentions-api
- collection_type: postman
  name: Box Authorize Authorization File Versions API
  slug: postman-box-file-versions-api
- collection_type: postman
  name: Box Authorize Authorization Files API
  slug: postman-box-files-api
- collection_type: postman
  name: Box Authorize Authorization Folder Locks API
  slug: postman-box-folder-locks-api
- collection_type: postman
  name: Box Authorize Authorization Folders API
  slug: postman-box-folders-api
- collection_type: postman
  name: Box Authorize Authorization Group Memberships API
  slug: postman-box-group-memberships-api
- collection_type: postman
  name: Box Authorize Authorization Groups API
  slug: postman-box-groups-api
- collection_type: postman
  name: Box Authorize Authorization Integration Mappings API
  slug: postman-box-integration-mappings-api
- collection_type: postman
  name: Box Authorize Authorization Invites API
  slug: postman-box-invites-api
- collection_type: postman
  name: Box Authorize Authorization Legal Hold Policies API
  slug: postman-box-legal-hold-policies-api
- collection_type: postman
  name: Box Authorize Authorization Legal Hold Policy Assignments API
  slug: postman-box-legal-hold-policy-assignments-api
- collection_type: postman
  name: Box Authorize Authorization Metadata Cascade Policies API
  slug: postman-box-metadata-cascade-policies-api
- collection_type: postman
  name: Box Authorize Authorization Metadata Instances (Files) API
  slug: postman-box-metadata-instances-files-api
- collection_type: postman
  name: Box Authorize Authorization Metadata Instances (Folders) API
  slug: postman-box-metadata-instances-folders-api
- collection_type: postman
  name: Box Authorize Authorization Metadata Queries API
  slug: postman-box-metadata-queries-api
- collection_type: postman
  name: Box Authorize Authorization Metadata Templates API
  slug: postman-box-metadata-templates-api
- collection_type: postman
  name: Box Authorize Authorization Oauth2 API
  slug: postman-box-oauth2-api
- collection_type: postman
  name: Box Authorize Authorization Recent Items API
  slug: postman-box-recent-items-api
- collection_type: postman
  name: Box Authorize Authorization Retention Policies API
  slug: postman-box-retention-policies-api
- collection_type: postman
  name: Box Authorize Authorization Retention Policy Assignments API
  slug: postman-box-retention-policy-assignments-api
- collection_type: postman
  name: Box Authorize Authorization Search API
  slug: postman-box-search-api
- collection_type: postman
  name: Box Authorize Authorization Session Termination API
  slug: postman-box-session-termination-api
- collection_type: postman
  name: Box Authorize Authorization Shared Items API
  slug: postman-box-shared-items-api
- collection_type: postman
  name: Box Authorize Authorization Shared Items#folders API
  slug: postman-box-shared-items-folders-api
- collection_type: postman
  name: Box Authorize Authorization Shared Items#web Links API
  slug: postman-box-shared-items-web-links-api
- collection_type: postman
  name: Box Authorize Authorization Shared Links (Files) API
  slug: postman-box-shared-links-files-api
- collection_type: postman
  name: Box Authorize Authorization Shared Links (Folders) API
  slug: postman-box-shared-links-folders-api
- collection_type: postman
  name: Box Authorize Authorization Shared Links (Web Links) API
  slug: postman-box-shared-links-web-links-api
- collection_type: postman
  name: Box Authorize Authorization Shield Information Barrier Reports API
  slug: postman-box-shield-information-barrier-reports-api
- collection_type: postman
  name: Box Authorize Authorization Shield Information Barrier Segment Members API
  slug: postman-box-shield-information-barrier-segment-members-api
- collection_type: postman
  name: Box Authorize Authorization Shield Information Barrier Segment Restrictions API
  slug: postman-box-shield-information-barrier-segment-restrictions-api
- collection_type: postman
  name: Box Authorize Authorization Shield Information Barrier Segments API
  slug: postman-box-shield-information-barrier-segments-api
- collection_type: postman
  name: Box Authorize Authorization Shield Information Barriers API
  slug: postman-box-shield-information-barriers-api
- collection_type: postman
  name: Box Authorize Authorization Sign Requests API
  slug: postman-box-sign-requests-api
- collection_type: postman
  name: Box Authorize Authorization Sign Templates API
  slug: postman-box-sign-templates-api
- collection_type: postman
  name: Box Authorize Authorization Skill Invocations API
  slug: postman-box-skill-invocations-api
- collection_type: postman
  name: Box Authorize Authorization Skills API
  slug: postman-box-skills-api
- collection_type: postman
  name: Box Authorize Authorization Standard and Zones Storage Policies API
  slug: postman-box-standard-and-zones-storage-policies-api
- collection_type: postman
  name: Box Authorize Authorization Standard and Zones Storage Policy Assignments API
  slug: postman-box-standard-and-zones-storage-policy-assignments-api
- collection_type: postman
  name: Box Authorize Authorization Storage Policies API
  slug: postman-box-storage-policies-api
- collection_type: postman
  name: Box Authorize Authorization Storage Policy Assignments API
  slug: postman-box-storage-policy-assignments-api
- collection_type: postman
  name: Box Authorize Authorization Task Assignments API
  slug: postman-box-task-assignments-api
- collection_type: postman
  name: Box Authorize Authorization Tasks API
  slug: postman-box-tasks-api
- collection_type: postman
  name: Box Authorize Authorization Terms of Service API
  slug: postman-box-terms-of-service-api
- collection_type: postman
  name: Box Authorize Authorization Terms of Service User Statuses API
  slug: postman-box-terms-of-service-user-statuses-api
- collection_type: postman
  name: Box Authorize Authorization Terms of Services API
  slug: postman-box-terms-of-services-api
- collection_type: postman
  name: Box Authorize Authorization Transfer Folders API
  slug: postman-box-transfer-folders-api
- collection_type: postman
  name: Box Authorize Authorization Trashed Files API
  slug: postman-box-trashed-files-api
- collection_type: postman
  name: Box Authorize Authorization Trashed Folders API
  slug: postman-box-trashed-folders-api
- collection_type: postman
  name: Box Authorize Authorization Trashed Items API
  slug: postman-box-trashed-items-api
- collection_type: postman
  name: Box Authorize Authorization Trashed Web Links API
  slug: postman-box-trashed-web-links-api
- collection_type: postman
  name: Box Authorize Authorization Uploads API
  slug: postman-box-uploads-api
- collection_type: postman
  name: Box Authorize Authorization Uploads (Chunked) API
  slug: postman-box-uploads-chunked-api
- collection_type: postman
  name: Box Authorize Authorization User Avatars API
  slug: postman-box-user-avatars-api
- collection_type: postman
  name: Box Authorize Authorization Users API
  slug: postman-box-users-api
- collection_type: postman
  name: Box Authorize Authorization Watermarks (Files) API
  slug: postman-box-watermarks-files-api
- collection_type: postman
  name: Box Authorize Authorization Watermarks (Folders) API
  slug: postman-box-watermarks-folders-api
- collection_type: postman
  name: Box Authorize Authorization Web Links API
  slug: postman-box-web-links-api
- collection_type: postman
  name: Box Authorize Authorization Webhooks API
  slug: postman-box-webhooks-api
- collection_type: postman
  name: Box Authorize Authorization Workflows API
  slug: postman-box-workflows-api
- collection_type: postman
  name: Box Authorize Authorization Zip Downloads API
  slug: postman-box-zip-downloads-api
- collection_type: open
  name: Box Authorize Authorization API
  slug: open-box-authorization-api
- collection_type: open
  name: Box Authorization Authorize API
  slug: open-box-authorize-api
- collection_type: open
  name: Box Authorize Authorization Classifications API
  slug: open-box-classifications-api
- collection_type: open
  name: Box Authorize Authorization Classifications on Files API
  slug: open-box-classifications-on-files-api
- collection_type: open
  name: Box Authorize Authorization Classifications on Folders API
  slug: open-box-classifications-on-folders-api
- collection_type: open
  name: Box Authorize Authorization Collaboration Whitelist Entries API
  slug: open-box-collaboration-whitelist-entries-api
- collection_type: open
  name: Box Authorize Authorization Collaboration Whitelist Exempt Targets API
  slug: open-box-collaboration-whitelist-exempt-targets-api
- collection_type: open
  name: Box Authorize Authorization Collaborations API
  slug: open-box-collaborations-api
- collection_type: open
  name: Box Authorize Authorization Collaborations (List) API
  slug: open-box-collaborations-list-api
- collection_type: open
  name: Box Authorize Authorization Collections API
  slug: open-box-collections-api
- collection_type: open
  name: Box Authorize Authorization Comments API
  slug: open-box-comments-api
- collection_type: open
  name: Box Authorize Authorization Device Pinners API
  slug: open-box-device-pinners-api
- collection_type: open
  name: Box Authorize Authorization Domain Restrictions for Collaborations API
  slug: open-box-domain-restrictions-for-collaborations-api
- collection_type: open
  name: Box Authorize Authorization Domain Restrictions (User Exemptions) API
  slug: open-box-domain-restrictions-user-exemptions-api
- collection_type: open
  name: Box Authorize Authorization Downloads API
  slug: open-box-downloads-api
- collection_type: open
  name: Box Authorize Authorization Email Aliases API
  slug: open-box-email-aliases-api
- collection_type: open
  name: Box Authorize Authorization Enterprises API
  slug: open-box-enterprises-api
- collection_type: open
  name: Box Authorize Authorization Events API
  slug: open-box-events-api
- collection_type: open
  name: Box Authorize Authorization File Requests API
  slug: open-box-file-requests-api
- collection_type: open
  name: Box Authorize Authorization File Version Legal Holds API
  slug: open-box-file-version-legal-holds-api
- collection_type: open
  name: Box Authorize Authorization File Version Retentions API
  slug: open-box-file-version-retentions-api
- collection_type: open
  name: Box Authorize Authorization File Versions API
  slug: open-box-file-versions-api
- collection_type: open
  name: Box Authorize Authorization Files API
  slug: open-box-files-api
- collection_type: open
  name: Box Authorize Authorization Folder Locks API
  slug: open-box-folder-locks-api
- collection_type: open
  name: Box Authorize Authorization Folders API
  slug: open-box-folders-api
- collection_type: open
  name: Box Authorize Authorization Group Memberships API
  slug: open-box-group-memberships-api
- collection_type: open
  name: Box Authorize Authorization Groups API
  slug: open-box-groups-api
- collection_type: open
  name: Box Authorize Authorization Integration Mappings API
  slug: open-box-integration-mappings-api
- collection_type: open
  name: Box Authorize Authorization Invites API
  slug: open-box-invites-api
- collection_type: open
  name: Box Authorize Authorization Legal Hold Policies API
  slug: open-box-legal-hold-policies-api
- collection_type: open
  name: Box Authorize Authorization Legal Hold Policy Assignments API
  slug: open-box-legal-hold-policy-assignments-api
- collection_type: open
  name: Box Authorize Authorization Metadata Cascade Policies API
  slug: open-box-metadata-cascade-policies-api
- collection_type: open
  name: Box Authorize Authorization Metadata Instances (Files) API
  slug: open-box-metadata-instances-files-api
- collection_type: open
  name: Box Authorize Authorization Metadata Instances (Folders) API
  slug: open-box-metadata-instances-folders-api
- collection_type: open
  name: Box Authorize Authorization Metadata Queries API
  slug: open-box-metadata-queries-api
- collection_type: open
  name: Box Authorize Authorization Metadata Templates API
  slug: open-box-metadata-templates-api
- collection_type: open
  name: Box Authorize Authorization Oauth2 API
  slug: open-box-oauth2-api
- collection_type: open
  name: Box Authorize Authorization Recent Items API
  slug: open-box-recent-items-api
- collection_type: open
  name: Box Authorize Authorization Retention Policies API
  slug: open-box-retention-policies-api
- collection_type: open
  name: Box Authorize Authorization Retention Policy Assignments API
  slug: open-box-retention-policy-assignments-api
- collection_type: open
  name: Box Authorize Authorization Search API
  slug: open-box-search-api
- collection_type: open
  name: Box Authorize Authorization Session Termination API
  slug: open-box-session-termination-api
- collection_type: open
  name: Box Authorize Authorization Shared Items API
  slug: open-box-shared-items-api
- collection_type: open
  name: Box Authorize Authorization Shared Items#folders API
  slug: open-box-shared-items-folders-api
- collection_type: open
  name: Box Authorize Authorization Shared Items#web Links API
  slug: open-box-shared-items-web-links-api
- collection_type: open
  name: Box Authorize Authorization Shared Links (Files) API
  slug: open-box-shared-links-files-api
- collection_type: open
  name: Box Authorize Authorization Shared Links (Folders) API
  slug: open-box-shared-links-folders-api
- collection_type: open
  name: Box Authorize Authorization Shared Links (Web Links) API
  slug: open-box-shared-links-web-links-api
- collection_type: open
  name: Box Authorize Authorization Shield Information Barrier Reports API
  slug: open-box-shield-information-barrier-reports-api
- collection_type: open
  name: Box Authorize Authorization Shield Information Barrier Segment Members API
  slug: open-box-shield-information-barrier-segment-members-api
- collection_type: open
  name: Box Authorize Authorization Shield Information Barrier Segment Restrictions API
  slug: open-box-shield-information-barrier-segment-restrictions-api
- collection_type: open
  name: Box Authorize Authorization Shield Information Barrier Segments API
  slug: open-box-shield-information-barrier-segments-api
- collection_type: open
  name: Box Authorize Authorization Shield Information Barriers API
  slug: open-box-shield-information-barriers-api
- collection_type: open
  name: Box Authorize Authorization Sign Requests API
  slug: open-box-sign-requests-api
- collection_type: open
  name: Box Authorize Authorization Sign Templates API
  slug: open-box-sign-templates-api
- collection_type: open
  name: Box Authorize Authorization Skill Invocations API
  slug: open-box-skill-invocations-api
- collection_type: open
  name: Box Authorize Authorization Skills API
  slug: open-box-skills-api
- collection_type: open
  name: Box Authorize Authorization Standard and Zones Storage Policies API
  slug: open-box-standard-and-zones-storage-policies-api
- collection_type: open
  name: Box Authorize Authorization Standard and Zones Storage Policy Assignments API
  slug: open-box-standard-and-zones-storage-policy-assignments-api
- collection_type: open
  name: Box Authorize Authorization Storage Policies API
  slug: open-box-storage-policies-api
- collection_type: open
  name: Box Authorize Authorization Storage Policy Assignments API
  slug: open-box-storage-policy-assignments-api
- collection_type: open
  name: Box Authorize Authorization Task Assignments API
  slug: open-box-task-assignments-api
- collection_type: open
  name: Box Authorize Authorization Tasks API
  slug: open-box-tasks-api
- collection_type: open
  name: Box Authorize Authorization Terms of Service API
  slug: open-box-terms-of-service-api
- collection_type: open
  name: Box Authorize Authorization Terms of Service User Statuses API
  slug: open-box-terms-of-service-user-statuses-api
- collection_type: open
  name: Box Authorize Authorization Terms of Services API
  slug: open-box-terms-of-services-api
- collection_type: open
  name: Box Authorize Authorization Transfer Folders API
  slug: open-box-transfer-folders-api
- collection_type: open
  name: Box Authorize Authorization Trashed Files API
  slug: open-box-trashed-files-api
- collection_type: open
  name: Box Authorize Authorization Trashed Folders API
  slug: open-box-trashed-folders-api
- collection_type: open
  name: Box Authorize Authorization Trashed Items API
  slug: open-box-trashed-items-api
- collection_type: open
  name: Box Authorize Authorization Trashed Web Links API
  slug: open-box-trashed-web-links-api
- collection_type: open
  name: Box Authorize Authorization Uploads API
  slug: open-box-uploads-api
- collection_type: open
  name: Box Authorize Authorization Uploads (Chunked) API
  slug: open-box-uploads-chunked-api
- collection_type: open
  name: Box Authorize Authorization User Avatars API
  slug: open-box-user-avatars-api
- collection_type: open
  name: Box Authorize Authorization Users API
  slug: open-box-users-api
- collection_type: open
  name: Box Authorize Authorization Watermarks (Files) API
  slug: open-box-watermarks-files-api
- collection_type: open
  name: Box Authorize Authorization Watermarks (Folders) API
  slug: open-box-watermarks-folders-api
- collection_type: open
  name: Box Authorize Authorization Web Links API
  slug: open-box-web-links-api
- collection_type: open
  name: Box Authorize Authorization Webhooks API
  slug: open-box-webhooks-api
- collection_type: open
  name: Box Authorize Authorization Workflows API
  slug: open-box-workflows-api
- collection_type: open
  name: Box Authorize Authorization Zip Downloads API
  slug: open-box-zip-downloads-api
common:
- group: operate
  href: https://artifacts.apis.io/box/changelog/box-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/box-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.box.com/guides/tooling/sdks/sdk-versioning.md
- group: design
  href: https://artifacts.apis.io/box/lifecycle/box-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/box-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/box/rules/box-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/box-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/box/rules/box-rules.yml
  title: ''
  type: Spectral
  url: rules/box-rules.yml
- group: design
  href: https://artifacts.apis.io/box/rules/box-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/box-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/box/json-ld/box-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/box-context.jsonld
- group: design
  href: https://artifacts.apis.io/box/vocabulary/box-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/box-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/box/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/box/data-model/box-data-model.yml
  title: ''
  type: DataModel
  url: data-model/box-data-model.yml
- group: design
  href: https://artifacts.apis.io/box/errors/box-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/box-problem-types.yml
- group: design
  href: https://artifacts.apis.io/box/conformance/box-conformance.yml
  title: ''
  type: Conformance
  url: conformance/box-conformance.yml
- group: other
  href: https://artifacts.apis.io/box/overlays/box-ai-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/box-ai-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/box/llms/box-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/box-llms.txt
- group: other
  href: https://artifacts.apis.io/box/a2a/box-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/box-a2a.yml
- group: agent
  href: https://artifacts.apis.io/box/well-known/box-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/box-well-known.yml
- group: other
  href: https://artifacts.apis.io/box/hosts/box-hosts.yml
  title: ''
  type: Hosts
  url: hosts/box-hosts.yml
- group: build
  href: https://artifacts.apis.io/box/integrations/box-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/box-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/box/vendors/box-vendors.yml
  title: ''
  type: Vendors
  url: vendors/box-vendors.yml
- group: build
  href: https://artifacts.apis.io/box/packages/box-packages.yml
  title: ''
  type: SDKs
  url: packages/box-packages.yml
- group: build
  href: https://artifacts.apis.io/box/packages/box-packages.yml
  title: ''
  type: Packages
  url: packages/box-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.box.com/trust
- group: company
  title: ''
  type: Newsroom
  url: https://www.box.com/about-us/press
- group: other
  title: ''
  type: Leadership
  url: https://www.box.com/about-us/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.box.com/guides/cli/quick-start/build-commands-help
- group: docs
  title: ''
  type: APIReference
  url: https://developer.box.com/reference
- group: commercial
  href: https://artifacts.apis.io/box/plans/box-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/box-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/box/rate-limits/box-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/box-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/box/finops/box-finops.yml
  title: ''
  type: FinOps
  url: finops/box-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.box.com/
- group: other
  href: https://artifacts.apis.io/box/capabilities/box-capability-edges.yml
  title: Box Business Capability Map
  type: CapabilityMap
  url: capabilities/box-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/box/overview
- group: agent
  href: https://artifacts.apis.io/box/agentic-access/box-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/box-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/box/security/box-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/box-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/box/authentication/box-authentication.yml
  title: ''
  type: Authentication
  url: authentication/box-authentication.yml
- group: auth
  href: https://artifacts.apis.io/box/scopes/box-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/box-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/box
- group: company
  title: ''
  type: Blog
  url: https://medium.com/box-developer-blog
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/box-developer-blog
- group: company
  title: ''
  type: Newsletter
  url: https://developer.box.com/newsletter/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.box.com/changelog/
- group: build
  title: ''
  type: Examples
  url: https://github.com/box/samples
- group: operate
  title: ''
  type: Forums
  url: https://support.box.com/hc/en-us/community/topics/360001932973-Platform-and-Developer-Forum
- group: operate
  title: ''
  type: StatusPage
  url: https://status.box.com/
- group: other
  title: ''
  type: Feedback
  url: https://pulse.box.com/forums/909778-product-feedback?category_id=330838
- group: start
  title: ''
  type: Login
  url: https://account.box.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.box.com/pricing
- group: build
  title: ''
  type: Node SDK
  url: https://github.com/box/box-node-sdk
- group: build
  title: ''
  type: Java SDK
  url: https://github.com/box/box-java-sdk
- group: build
  title: ''
  type: Python SDK
  url: https://github.com/box/box-python-sdk
- group: build
  title: ''
  type: .NET SDK
  url: https://github.com/box/box-windows-sdk-v2
- group: build
  title: ''
  type: iOS Content SDK
  url: https://github.com/box/box-ios-sdk
- group: build
  title: ''
  type: CLI
  url: https://github.com/box/boxcli
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.box.com/
- group: operate
  title: ''
  type: Support
  url: https://support.box.com/
- group: operate
  title: ''
  type: Community
  url: https://community.box.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.box.com/legal/termsofservice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.box.com/legal/privacypolicy
- group: start
  title: ''
  type: Signup
  url: https://account.box.com/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/box
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/box
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/box/mcp-server-box-remote
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/box/box-skills-kit-nodejs
- group: commercial
  href: https://artifacts.apis.io/box/terms/box-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/box-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/box/eligibility/box-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/box-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/box/ai-preferences/box-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/box-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/box/data-license/box-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/box-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/box/skills
coverage:
  checked: '2026-12-07'
  detail: Box provides only markdown documentation (llms.txt) with no public spec.
  evidence:
  - status: 200
    url: https://developer.box.com/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: 2023/11/09
description: Box is a cloud content management and file sharing service for businesses. Box provides a secure platform for storing, managing, and sharing files and content, with features for collaboration, workflow automation, and integration with other business applications.
examples:
- key_count: 6
  name: Box Get Files Idget Shared Link Example
  slug: box-get-files-idget-shared-link-example
- key_count: 6
  name: Box Get Folders Idget Shared Link Example
  slug: box-get-folders-idget-shared-link-example
- key_count: 6
  name: Box Get Web Links Idget Shared Link Example
  slug: box-get-web-links-idget-shared-link-example
- key_count: 6
  name: Box Post Zip Downloads Example
  slug: box-post-zip-downloads-example
- key_count: 6
  name: Box Put Files Idadd Shared Link Example
  slug: box-put-files-idadd-shared-link-example
- key_count: 6
  name: Box Put Files Idremove Shared Link Example
  slug: box-put-files-idremove-shared-link-example
- key_count: 6
  name: Box Put Files Idupdate Shared Link Example
  slug: box-put-files-idupdate-shared-link-example
- key_count: 6
  name: Box Put Folders Idadd Shared Link Example
  slug: box-put-folders-idadd-shared-link-example
- key_count: 6
  name: Box Put Folders Idremove Shared Link Example
  slug: box-put-folders-idremove-shared-link-example
- key_count: 6
  name: Box Put Folders Idupdate Shared Link Example
  slug: box-put-folders-idupdate-shared-link-example
- key_count: 6
  name: Box Put Web Links Idadd Shared Link Example
  slug: box-put-web-links-idadd-shared-link-example
- key_count: 6
  name: Box Put Web Links Idremove Shared Link Example
  slug: box-put-web-links-idremove-shared-link-example
- key_count: 6
  name: Box Put Web Links Idupdate Shared Link Example
  slug: box-put-web-links-idupdate-shared-link-example
features:
- Individual Free with 10 GB and 5 Box Sign requests/mo
- Business at unlimited storage, 50K API calls/mo, integrated Box AI
- Business Plus with unlimited external collaborators
- Enterprise with 1K AI Units/mo, 100K API calls, FedRAMP/HIPAA
- Enterprise Plus with 2K AI Units, 24-hr enhanced support
- Enterprise Advanced (35-user min) with 20K AI Units, 200K API calls, Box Agent
- REST API for files, folders, users, collaborations, metadata
- Box Sign API for e-signatures
- Box AI API for content Q&A and generation
- Per-user 1,000 req/min cap
- 100 concurrent upload sessions
- Webhooks v2 for content events
- OAuth 2.0, JWT app auth, CCG (Client Credentials Grant)
- Box Skills for AI-powered metadata extraction
- Box Relay for workflow automation
- 1,500+ integrations on Business+
finops:
- has_sources: true
  method: derived
  name: Box Finops
  primary_unit: user
  service_category: ''
  slug: box-finops
  template: false
image: https://www.box.com/themes/custom/box/logo.svg
json_schemas:
- name: Access token
  property_count: 6
  slug: box-access-token
- name: Access token
  property_count: 6
  slug: box-accesstoken
- name: AI ask request
  property_count: 6
  slug: box-ai-ask
- name: AI metadata freeform extraction request
  property_count: 3
  slug: box-ai-extract
- name: AI extract structured response
  property_count: 6
  slug: box-ai-extract-structured-response
- name: AI Extract Structured Request
  property_count: 7
  slug: box-ai-extract-structured
- name: AI agents list
  property_count: 4
  slug: box-ai-multiple-agent-response
- name: AI response
  property_count: 4
  slug: box-ai-response
- name: AI agent (Full)
  property_count: 14
  slug: box-ai-single-agent-response-full
- name: AI text gen request
  property_count: 4
  slug: box-ai-text-gen
- name: App item associations
  property_count: 4
  slug: box-app-item-associations
- name: App item
  property_count: 3
  slug: box-app-item
- name: Classification
  property_count: 8
  slug: box-classification
- name: Classification Template
  property_count: 8
  slug: box-classification-template
- name: Classification Template
  property_count: 8
  slug: box-classificationtemplate
- name: Client error
  property_count: 7
  slug: box-clienterror
- name: Allowed collaboration domains
  property_count: 4
  slug: box-collaboration-allowlist-entries
- name: Allowed collaboration domain
  property_count: 6
  slug: box-collaboration-allowlist-entry
- name: Allowed collaboration domains user exemption
  property_count: 6
  slug: box-collaboration-allowlist-exempt-target
- name: Allowed collaboration domains user exemptions
  property_count: 4
  slug: box-collaboration-allowlist-exempt-targets
- name: Collaboration
  property_count: 14
  slug: box-collaboration
- name: Allowed collaboration domains
  property_count: 4
  slug: box-collaborationallowlistentries
- name: Allowed collaboration domain
  property_count: 6
  slug: box-collaborationallowlistentry
- name: Allowed collaboration domains user exemption
  property_count: 6
  slug: box-collaborationallowlistexempttarget
- name: Allowed collaboration domains user exemptions
  property_count: 4
  slug: box-collaborationallowlistexempttargets
- name: Collaborations
  property_count: 4
  slug: box-collaborations-offset-paginated
- name: Collaborations
  property_count: 5
  slug: box-collaborations
- name: Collection
  property_count: 4
  slug: box-collection
- name: Collections
  property_count: 5
  slug: box-collections
- name: Comment (Base)
  property_count: 2
  slug: box-comment-base
- name: Comment (Full)
  property_count: 1
  slug: box-comment-full
- name: Comment
  property_count: 6
  slug: box-comment
- name: Comments
  property_count: 5
  slug: box-comments
- name: Conflict error
  property_count: 1
  slug: box-conflicterror
- name: Create AI agent request
  property_count: 8
  slug: box-create-ai-agent
- name: Device pinner
  property_count: 4
  slug: box-device-pinner
- name: Device pinners
  property_count: 4
  slug: box-device-pinners
- name: Device pinner
  property_count: 4
  slug: box-devicepinner
- name: Device pinners
  property_count: 4
  slug: box-devicepinners
- name: Email alias
  property_count: 4
  slug: box-email-alias
- name: Email aliases
  property_count: 2
  slug: box-email-aliases
- name: Email alias
  property_count: 4
  slug: box-emailalias
- name: Email aliases
  property_count: 2
  slug: box-emailaliases
- name: Enterprise (Base)
  property_count: 2
  slug: box-enterprise-base
- name: Event
  property_count: 9
  slug: box-event
- name: Events
  property_count: 3
  slug: box-events
- name: Event source
  property_count: 6
  slug: box-eventsource
- name: File (Base)
  property_count: 3
  slug: box-file-base
- name: File (Full)
  property_count: 20
  slug: box-file-full
- name: File (Mini)
  property_count: 4
  slug: box-file-mini
- name: File Request (Copy)
  property_count: 7
  slug: box-file-request-copy-request
- name: File Request
  property_count: 15
  slug: box-file-request
- name: File Request (Update)
  property_count: 6
  slug: box-file-request-update-request
- name: File
  property_count: 15
  slug: box-file
- name: File version (Full)
  property_count: 15
  slug: box-file-version-full
- name: File version legal hold
  property_count: 6
  slug: box-file-version-legal-hold
- name: File version legal holds
  property_count: 4
  slug: box-file-version-legal-holds
- name: File version retention
  property_count: 7
  slug: box-file-version-retention
- name: File version retentions
  property_count: 4
  slug: box-file-version-retentions
- name: File versions on hold
  property_count: 4
  slug: box-file-versions-on-hold
- name: File versions
  property_count: 5
  slug: box-file-versions
- name: File (Conflict)
  property_count: 2
  slug: box-fileconflict
- name: File or folder scope
  property_count: 2
  slug: box-fileorfolderscope
- name: File Request
  property_count: 15
  slug: box-filerequest
- name: File Request (Copy)
  property_count: 1
  slug: box-filerequestcopyrequest
- name: File Request (Update)
  property_count: 6
  slug: box-filerequestupdaterequest
- name: Files on hold
  property_count: 4
  slug: box-files-on-hold
- name: Files
  property_count: 2
  slug: box-files
- name: Files under retention
  property_count: 4
  slug: box-files-under-retention
- name: Files under retention
  property_count: 4
  slug: box-filesunderretention
- name: File version (Base)
  property_count: 2
  slug: box-fileversion-base
- name: File version (Full)
  property_count: 1
  slug: box-fileversion-full
- name: File version (Mini)
  property_count: 1
  slug: box-fileversion-mini
- name: File version
  property_count: 11
  slug: box-fileversion
- name: File version legal hold
  property_count: 6
  slug: box-fileversionlegalhold
- name: File version legal holds
  property_count: 4
  slug: box-fileversionlegalholds
- name: File version retention
  property_count: 7
  slug: box-fileversionretention
- name: File version retentions
  property_count: 4
  slug: box-fileversionretentions
- name: File versions
  property_count: 5
  slug: box-fileversions
- name: Folder (Base)
  property_count: 3
  slug: box-folder-base
- name: Folder (Full)
  property_count: 14
  slug: box-folder-full
- name: Folder Lock
  property_count: 7
  slug: box-folder-lock
- name: Folder Locks
  property_count: 3
  slug: box-folder-locks
- name: Folder (Mini)
  property_count: 2
  slug: box-folder-mini
- name: Folder
  property_count: 17
  slug: box-folder
- name: Folder Lock
  property_count: 7
  slug: box-folderlock
- name: Folder Locks
  property_count: 3
  slug: box-folderlocks
- name: Generic source
  property_count: 0
  slug: box-genericsource
- name: Group (Base)
  property_count: 2
  slug: box-group-base
- name: Group (Full)
  property_count: 6
  slug: box-group-full
- name: Group membership
  property_count: 7
  slug: box-group-membership
- name: Group memberships
  property_count: 5
  slug: box-group-memberships
- name: Group (Mini)
  property_count: 2
  slug: box-group-mini
- name: Group
  property_count: 2
  slug: box-group
- name: Group membership
  property_count: 7
  slug: box-groupmembership
- name: Group memberships
  property_count: 5
  slug: box-groupmemberships
- name: Groups
  property_count: 5
  slug: box-groups
- name: Integration mapping Slack
  property_count: 11
  slug: box-integration-mapping
- name: Create Slack integration mapping request
  property_count: 3
  slug: box-integration-mapping-slack-create-request
- name: Integration mapping options for type Slack
  property_count: 1
  slug: box-integration-mapping-slack-options
- name: Create teams integration mapping request
  property_count: 2
  slug: box-integration-mapping-teams-create-request
- name: Integration mapping Teams
  property_count: 8
  slug: box-integration-mapping-teams
- name: Integration mappings Slack
  property_count: 3
  slug: box-integration-mappings
- name: Integration mapping (Base)
  property_count: 2
  slug: box-integrationmapping-base
- name: Integration mapping (Mini)
  property_count: 4
  slug: box-integrationmapping-mini
- name: Integration mapping
  property_count: 9
  slug: box-integrationmapping
- name: Integration mapping Box item schema for type Slack
  property_count: 2
  slug: box-integrationmappingboxitemslack
- name: Integration mapping mapped item schema for type Slack
  property_count: 4
  slug: box-integrationmappingpartneritemslack
- name: Integration mappings
  property_count: 3
  slug: box-integrationmappings
- name: Create integration mapping request
  property_count: 3
  slug: box-integrationmappingslackcreaterequest
- name: Integration mapping options for type Slack
  property_count: 1
  slug: box-integrationmappingslackoptions
- name: Invite
  property_count: 8
  slug: box-invite
- name: Items
  property_count: 5
  slug: box-items-offset-paginated
- name: Items
  property_count: 5
  slug: box-items
- name: Keyword Skill Card
  property_count: 7
  slug: box-keywordskillcard
- name: Legal hold policies
  property_count: 4
  slug: box-legal-hold-policies
- name: Legal hold policy assignment
  property_count: 7
  slug: box-legal-hold-policy-assignment
- name: Legal hold policy assignments
  property_count: 4
  slug: box-legal-hold-policy-assignments
- name: Legal hold policy
  property_count: 13
  slug: box-legal-hold-policy
- name: Legal hold policies
  property_count: 4
  slug: box-legalholdpolicies
- name: Legal hold policy (Mini)
  property_count: 2
  slug: box-legalholdpolicy-mini
- name: Legal hold policy
  property_count: 11
  slug: box-legalholdpolicy
- name: Legal hold policy assignment (Base)
  property_count: 2
  slug: box-legalholdpolicyassignment-base
- name: Legal hold policy assignment
  property_count: 5
  slug: box-legalholdpolicyassignment
- name: Legal hold policy assignments
  property_count: 4
  slug: box-legalholdpolicyassignments
- name: Metadata instance (Base)
  property_count: 4
  slug: box-metadata-base
- name: Metadata cascade policies
  property_count: 4
  slug: box-metadata-cascade-policies
- name: Metadata cascade policy
  property_count: 6
  slug: box-metadata-cascade-policy
- name: Metadata instance (Full)
  property_count: 4
  slug: box-metadata-full
- name: Metadata Instance Value
  property_count: 0
  slug: box-metadata-instance-value
- name: Metadata query search results
  property_count: 3
  slug: box-metadata-query-results
- name: Metadata query search request
  property_count: 8
  slug: box-metadata-query
- name: Metadata instance
  property_count: 0
  slug: box-metadata
- name: Metadata taxonomies
  property_count: 4
  slug: box-metadata-taxonomies
- name: Metadata taxonomy level
  property_count: 3
  slug: box-metadata-taxonomy-level
- name: Metadata taxonomy levels
  property_count: 1
  slug: box-metadata-taxonomy-levels
- name: Metadata taxonomy node
  property_count: 6
  slug: box-metadata-taxonomy-node
- name: Metadata taxonomy nodes
  property_count: 4
  slug: box-metadata-taxonomy-nodes
- name: Metadata taxonomy
  property_count: 5
  slug: box-metadata-taxonomy
- name: Metadata template
  property_count: 8
  slug: box-metadata-template
- name: Metadata templates
  property_count: 4
  slug: box-metadata-templates
- name: Metadata cascade policies
  property_count: 4
  slug: box-metadatacascadepolicies
- name: Metadata cascade policy
  property_count: 6
  slug: box-metadatacascadepolicy
- name: Metadata field filter (date range)
  property_count: 0
  slug: box-metadatafieldfilterdaterange
- name: Metadata field filter (float)
  property_count: 0
  slug: box-metadatafieldfilterfloat
- name: Metadata field filter (float range)
  property_count: 0
  slug: box-metadatafieldfilterfloatrange
- name: Metadata field filter (multi-select)
  property_count: 0
  slug: box-metadatafieldfiltermultiselect
- name: Metadata field filter (string)
  property_count: 0
  slug: box-metadatafieldfilterstring
- name: Metadata filter
  property_count: 3
  slug: box-metadatafilter
- name: Metadata query search request
  property_count: 8
  slug: box-metadataquery
- name: Metadata query index
  property_count: 4
  slug: box-metadataqueryindex
- name: Metadata query search results
  property_count: 3
  slug: box-metadataqueryresults
- name: Metadata instances
  property_count: 2
  slug: box-metadatas
- name: Metadata template
  property_count: 8
  slug: box-metadatatemplate
- name: Metadata templates
  property_count: 4
  slug: box-metadatatemplates
- name: OAuth 2.0 error
  property_count: 2
  slug: box-oauth2error
- name: Outcome
  property_count: 6
  slug: box-outcome
- name: Token revocation request
  property_count: 3
  slug: box-post-oauth2-revoke
- name: Refresh access token
  property_count: 4
  slug: box-post-oauth2-token-refresh-access-token
- name: Token request
  property_count: 15
  slug: box-post-oauth2-token
- name: Token revocation request
  property_count: 3
  slug: box-postoauth2revoke
- name: Refresh access token
  property_count: 4
  slug: box-postoauth2token-refreshaccesstoken
- name: Token request
  property_count: 15
  slug: box-postoauth2token
- name: Real-time server
  property_count: 5
  slug: box-realtimeserver
- name: Real-time servers
  property_count: 2
  slug: box-realtimeservers
- name: Recent items
  property_count: 4
  slug: box-recent-items
- name: Recent item
  property_count: 5
  slug: box-recentitem
- name: Recent items
  property_count: 4
  slug: box-recentitems
- name: Retention policies
  property_count: 3
  slug: box-retention-policies
- name: Retention policy assignment
  property_count: 8
  slug: box-retention-policy-assignment
- name: Retention policy assignments
  property_count: 3
  slug: box-retention-policy-assignments
- name: Retention policy max extension length (request)
  property_count: 0
  slug: box-retention-policy-max-extension-length-request
- name: Retention policy
  property_count: 17
  slug: box-retention-policy
- name: Retention policies
  property_count: 3
  slug: box-retentionpolicies
- name: Retention policy (Base)
  property_count: 2
  slug: box-retentionpolicy-base
- name: Retention policy (Mini)
  property_count: 3
  slug: box-retentionpolicy-mini
- name: Retention policy
  property_count: 11
  slug: box-retentionpolicy
- name: Retention policy assignment (Base)
  property_count: 2
  slug: box-retentionpolicyassignment-base
- name: Retention policy assignment
  property_count: 8
  slug: box-retentionpolicyassignment
- name: Retention policy assignments
  property_count: 3
  slug: box-retentionpolicyassignments
- name: Search results response
  property_count: 0
  slug: box-search-results-response
- name: Search Results
  property_count: 5
  slug: box-searchresults
- name: Search Results (including Shared Links)
  property_count: 5
  slug: box-searchresultswithsharedlinks
- name: Search Result (including Shared Link)
  property_count: 3
  slug: box-searchresultwithsharedlink
- name: Session termination message
  property_count: 1
  slug: box-session-termination-message
- name: Session termination message
  property_count: 1
  slug: box-sessionterminationmessage
- name: Shared link OTP settings (Write)
  property_count: 0
  slug: box-shared-link-otp-writable
- name: Shield information barrier (Base)
  property_count: 2
  slug: box-shield-information-barrier-base
- name: Shield information barrier reference
  property_count: 1
  slug: box-shield-information-barrier-reference
- name: Shield information barrier report
  property_count: 8
  slug: box-shield-information-barrier-report
- name: List of Shield Information Barrier Reports
  property_count: 3
  slug: box-shield-information-barrier-reports
- name: Shield information barrier
  property_count: 10
  slug: box-shield-information-barrier
- name: Shield information barrier segment member
  property_count: 9
  slug: box-shield-information-barrier-segment-member
- name: List of Shield Information Barrier Segment Members
  property_count: 3
  slug: box-shield-information-barrier-segment-members
- name: Shield information barrier segment restriction
  property_count: 9
  slug: box-shield-information-barrier-segment-restriction
- name: List of Shield Information Barrier Segment Restrictions
  property_count: 3
  slug: box-shield-information-barrier-segment-restrictions
- name: Shield information barrier segment
  property_count: 9
  slug: box-shield-information-barrier-segment
- name: List of Shield Information Barrier Segments
  property_count: 3
  slug: box-shield-information-barrier-segments
- name: List of Shield Information Barriers
  property_count: 3
  slug: box-shield-information-barriers
- name: Shield information barrier (Base)
  property_count: 2
  slug: box-shieldinformationbarrier-base
- name: Shield information barrier
  property_count: 10
  slug: box-shieldinformationbarrier
- name: Shield information barrier reference
  property_count: 1
  slug: box-shieldinformationbarrierreference
- name: Shield information barrier report (Base)
  property_count: 2
  slug: box-shieldinformationbarrierreport-base
- name: Shield information barrier report
  property_count: 6
  slug: box-shieldinformationbarrierreport
- name: Shield information barrier report details
  property_count: 1
  slug: box-shieldinformationbarrierreportdetails
- name: List of Shield Information Barrier Reports
  property_count: 3
  slug: box-shieldinformationbarrierreports
- name: List of Shield Information Barriers
  property_count: 3
  slug: box-shieldinformationbarriers
- name: Shield information barrier segment
  property_count: 9
  slug: box-shieldinformationbarriersegment
- name: Shield information barrier segment member (Base)
  property_count: 2
  slug: box-shieldinformationbarriersegmentmember-base
- name: Shield information barrier segment member (Mini)
  property_count: 1
  slug: box-shieldinformationbarriersegmentmember-mini
- name: Shield information barrier segment member
  property_count: 7
  slug: box-shieldinformationbarriersegmentmember
- name: List of Shield Information Barrier Segment Members
  property_count: 3
  slug: box-shieldinformationbarriersegmentmembers
- name: Shield information barrier segment restriction (Base)
  property_count: 2
  slug: box-shieldinformationbarriersegmentrestriction-base
- name: Shield information barrier segment restriction (Mini)
  property_count: 2
  slug: box-shieldinformationbarriersegmentrestriction-mini
- name: Shield information barrier segment restriction
  property_count: 5
  slug: box-shieldinformationbarriersegmentrestriction
- name: List of Shield Information Barrier Segment Restrictions
  property_count: 3
  slug: box-shieldinformationbarriersegmentrestrictions
- name: List of Shield Information Barrier Segments
  property_count: 3
  slug: box-shieldinformationbarriersegments
- name: Sign request cancel request
  property_count: 1
  slug: box-sign-request-cancel-request
- name: Create a Box Sign request
  property_count: 18
  slug: box-sign-request-create-request
- name: Box Sign request
  property_count: 32
  slug: box-sign-request
- name: Box Sign requests
  property_count: 3
  slug: box-sign-requests
- name: Box Sign template
  property_count: 18
  slug: box-sign-template
- name: Box Sign templates
  property_count: 4
  slug: box-sign-templates
- name: Sign Request (Base)
  property_count: 13
  slug: box-signrequest-base
- name: Sign Request
  property_count: 11
  slug: box-signrequest
- name: Create a sign request
  property_count: 4
  slug: box-signrequestcreaterequest
- name: Signer fields for Create Sign Request
  property_count: 11
  slug: box-signrequestcreatesigner
- name: Sign Request Prefill Tag
  property_count: 4
  slug: box-signrequestprefilltag
- name: Box Sign
  property_count: 3
  slug: box-signrequests
- name: Signer fields for GET Sign Request response
  property_count: 5
  slug: box-signrequestsigner
- name: Sign Request Signer Input
  property_count: 4
  slug: box-signrequestsignerinput
- name: Box Sign template
  property_count: 17
  slug: box-signtemplate
- name: Box Sign templates
  property_count: 4
  slug: box-signtemplates
- name: Box Skill card
  property_count: 0
  slug: box-skill-card
- name: Skills metadata instance
  property_count: 9
  slug: box-skill-cards-metadata
- name: Skills metadata instance
  property_count: 9
  slug: box-skillcardsmetadata
- name: Skill webhook payload
  property_count: 10
  slug: box-skillinvocation
- name: Status Skill Card
  property_count: 7
  slug: box-statusskillcard
- name: Storage policies
  property_count: 4
  slug: box-storage-policies
- name: Storage policy assignment
  property_count: 4
  slug: box-storage-policy-assignment
- name: Storage policy assignments
  property_count: 4
  slug: box-storage-policy-assignments
- name: Storage policy
  property_count: 3
  slug: box-storage-policy
- name: Storage policies
  property_count: 4
  slug: box-storagepolicies
- name: Storage policy (Mini)
  property_count: 2
  slug: box-storagepolicy-mini
- name: Storage policy
  property_count: 1
  slug: box-storagepolicy
- name: Storage policy assignment
  property_count: 4
  slug: box-storagepolicyassignment
- name: Storage policy assignments
  property_count: 4
  slug: box-storagepolicyassignments
- name: Task assignment
  property_count: 10
  slug: box-task-assignment
- name: Task assignments
  property_count: 2
  slug: box-task-assignments
- name: Task
  property_count: 11
  slug: box-task
- name: Task assignment
  property_count: 10
  slug: box-taskassignment
- name: Task assignments
  property_count: 2
  slug: box-taskassignments
- name: Tasks
  property_count: 2
  slug: box-tasks
- name: Signer fields for Templates
  property_count: 6
  slug: box-templatesigner
- name: Template Signer Input
  property_count: 11
  slug: box-templatesignerinput
- name: Terms of service
  property_count: 8
  slug: box-terms-of-service
- name: Terms of service user status
  property_count: 7
  slug: box-terms-of-service-user-status
- name: Terms of service user statuses
  property_count: 2
  slug: box-terms-of-service-user-statuses
- name: Terms of services
  property_count: 2
  slug: box-terms-of-services
- name: Terms of service (Base)
  property_count: 2
  slug: box-termsofservice-base
- name: Terms of service
  property_count: 6
  slug: box-termsofservice
- name: Terms of services
  property_count: 2
  slug: box-termsofservices
- name: Terms of service user status
  property_count: 7
  slug: box-termsofserviceuserstatus
- name: Terms of service user statuses
  property_count: 2
  slug: box-termsofserviceuserstatuses
- name: Timeline Skill Card
  property_count: 8
  slug: box-timelineskillcard
- name: Tracking code
  property_count: 3
  slug: box-tracking-code
- name: Tracking code
  property_count: 3
  slug: box-trackingcode
- name: Transcript Skill Card
  property_count: 8
  slug: box-transcriptskillcard
- name: Trashed File (Restored)
  property_count: 22
  slug: box-trash-file-restored
- name: Trashed File
  property_count: 22
  slug: box-trash-file
- name: Trashed Folder (Restored)
  property_count: 21
  slug: box-trash-folder-restored
- name: Trashed Folder
  property_count: 21
  slug: box-trash-folder
- name: Trashed Web Link (Restored)
  property_count: 18
  slug: box-trash-web-link-restored
- name: Trashed Web Link
  property_count: 18
  slug: box-trash-web-link
- name: Trashed File
  property_count: 22
  slug: box-trashfile
- name: Trashed File (Restored)
  property_count: 22
  slug: box-trashfilerestored
- name: Trashed Folder
  property_count: 21
  slug: box-trashfolder
- name: Trashed Folder (Restored)
  property_count: 21
  slug: box-trashfolderrestored
- name: Trashed Web Link
  property_count: 18
  slug: box-trashweblink
- name: Trashed Web Link (Restored)
  property_count: 18
  slug: box-trashweblinkrestored
- name: Upload parts
  property_count: 5
  slug: box-upload-parts
- name: Upload session plan response
  property_count: 3
  slug: box-upload-session-plan-response
- name: Upload session
  property_count: 7
  slug: box-upload-session
- name: Uploaded part
  property_count: 1
  slug: box-uploadedpart
- name: Upload part (Mini)
  property_count: 3
  slug: box-uploadpart-mini
- name: Upload part
  property_count: 1
  slug: box-uploadpart
- name: Upload parts
  property_count: 5
  slug: box-uploadparts
- name: Upload session
  property_count: 7
  slug: box-uploadsession
- name: Upload URL
  property_count: 2
  slug: box-uploadurl
- name: User avatar
  property_count: 1
  slug: box-user-avatar
- name: User (Base)
  property_count: 2
  slug: box-user-base
- name: User (Collaborations)
  property_count: 2
  slug: box-user-collaborations
- name: User (Full)
  property_count: 12
  slug: box-user-full
- name: User (Mini)
  property_count: 2
  slug: box-user-mini
- name: User
  property_count: 13
  slug: box-user
- name: User avatar
  property_count: 1
  slug: box-useravatar
- name: User (Integration Mappings)
  property_count: 2
  slug: box-userintegrationmappings
- name: Users
  property_count: 5
  slug: box-users
- name: Watermark
  property_count: 1
  slug: box-watermark
- name: Web link
  property_count: 20
  slug: box-web-link
- name: Webhook (Mini)
  property_count: 3
  slug: box-webhook-mini
- name: Webhook
  property_count: 4
  slug: box-webhook
- name: Webhook (V2) payload
  property_count: 7
  slug: box-webhookinvocation
- name: Webhooks
  property_count: 4
  slug: box-webhooks
- name: Web link (Base)
  property_count: 3
  slug: box-weblink-base
- name: Web link (Mini)
  property_count: 3
  slug: box-weblink-mini
- name: Web link
  property_count: 12
  slug: box-weblink
- name: Workflow (Full)
  property_count: 4
  slug: box-workflow-full
- name: Workflow (Mini)
  property_count: 5
  slug: box-workflow-mini
- name: Workflow
  property_count: 1
  slug: box-workflow
- name: Workflows
  property_count: 4
  slug: box-workflows
- name: Create a `zip` archive
  property_count: 2
  slug: box-zip-download-request
- name: Zip download
  property_count: 4
  slug: box-zip-download
- name: Zip download status
  property_count: 5
  slug: box-zip-download-status
- name: Zip download
  property_count: 4
  slug: box-zipdownload
- name: Create a `zip` archive
  property_count: 2
  slug: box-zipdownloadrequest
- name: Zip download status
  property_count: 5
  slug: box-zipdownloadstatus
json_structures:
- name: Box Structure
  property_count: 0
  slug: box-structure
jsonld:
- class_count: 120
  name: Box Context
  property_count: 205
  slug: box-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.box.com over HTTP.
  name: Box MCP Server
  slug: box
modified: '2026-05-19'
name: Box
nav: Providers
network: true
overview: 'Box publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 73 APIs, including Authorization API, Classifications API, Classifications on Files API, and 70 more. Tagged areas include Cloud Storage, Collaboration, Content Management, Documents, and Enterprise.


  The Box catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Box''s developer surface includes changelog, getting-started guide, API reference, authentication, engineering blog, code examples, pricing, and 61 more developer resources.'
plans:
- name: Box Plans Pricing
  plan_count: 13
  slug: box-plans-pricing
- name: Box Price Estimates
  plan_count: 0
  slug: box-price-estimates
random_paper: 9
rate_limits:
- limit_count: 5
  name: Box Rate Limits
  slug: box-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Box — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: box-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 121
  extends:
  - spectral:oas
  name: Box API Rules
  rule_count: 80
  severity_counts:
    error: 60
    hint: 0
    info: 3
    warn: 17
  slug: box-rules
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Box API Rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 9
  slug: box-spectral-rules
scopes:
- name: Box Scopes
  scope_count: 9
  slug: box-scopes
  summary_line: 9 scopes · authorizationCode
score:
  band: exemplar
  composite: 78.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.28
      facet: regulatory
      mean: 15.1
      score: 37.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 73.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.69
  coverage:
    artifact_dirs: 49
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 85.9
    developer_ergonomics: 87.8
    discoverability: 78.3
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 78.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 73
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/box/box-2026-06-20T173623.png
security:
- kind: authentication
  name: Box Authentication
  slug: box-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Box Domain Security
  slug: box-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: box-create-and-view-folder
  slug: box-create-and-view-folder
  url: https://artifacts.apis.io/box/skills/box-create-and-view-folder.md
- name: box-duplicate-file-get-thumbnail
  slug: box-duplicate-file-get-thumbnail
  url: https://artifacts.apis.io/box/skills/box-duplicate-file-get-thumbnail.md
- name: box-upload-file
  slug: box-upload-file
  url: https://artifacts.apis.io/box/skills/box-upload-file.md
- name: box-webhook-lifecycle
  slug: box-webhook-lifecycle
  url: https://artifacts.apis.io/box/skills/box-webhook-lifecycle.md
slug: box
tags:
- Cloud Storage
- Collaboration
- Content Management
- Documents
- Enterprise
- File Sharing
- Box
- Storage
website: https://www.box.com/
---
