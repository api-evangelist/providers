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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 189
  human_in_the_loop: 2
  name: GitBook Agentic Access
  operation_count: 409
  slug: gitbook-agentic-access
  summary_line: 409 operations · 189 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Manage content within a change request.
  name: GitBook Change Request Content API
  phrasing_intents:
  - id: getRevisionOfChangeRequestById
    intent: Get the latest content revision of a change request
    question: What does a change request's content look like right now, as a full page tree?
  - id: updateChangeRequestContent
    intent: Apply a batch of content changes to a change request
    question: How do I create, rename or move pages inside a change request in one batch?
  - id: listPagesInChangeRequest
    intent: List all pages in a change request
    question: Which pages are in a change request's current draft?
  - id: listFilesInChangeRequestById
    intent: List files in a change request
    question: What images and attachments are in a change request's draft?
  - id: getFileInChangeRequestById
    intent: Get a file in a change request
    question: Where do I get the download URL for an image inside a change request?
  - id: getPageInChangeRequestById
    intent: Get a page in a change request by ID
    question: What is the title, metadata and body of a page in a change request?
  - id: listChangeRequestPageMetaLinks
    intent: Get a change request page's navigation links
    question: Which parent, previous and next pages does a change request page have?
  - id: getReusableContentInChangeRequestById
    intent: Get a reusable content block in a change request
    question: What does a reusable content block look like in a change request's draft?
  phrasing_ops: 10
  slug: gitbook-change-request-content-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Manage reviewers for change requests.
  name: GitBook Change Request Reviewers API
  phrasing_intents:
  - id: getRequestedReviewersByChangeRequestId
    intent: List users requested to review a change request
    question: Who has been asked to review a change request?
  - id: requestReviewersForChangeRequest
    intent: Request reviewers for a change request
    question: How do I ask specific users to review a change request?
  - id: removeRequestedReviewerFromChangeRequest
    intent: Remove a reviewer from a change request
    question: How do I take a reviewer off a change request?
  phrasing_ops: 3
  slug: gitbook-change-request-reviewers-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Create, list, review, merge, and update change requests for collaborative editing.
  name: GitBook Change Requests API
  phrasing_intents:
  - id: createChangeRequest
    intent: Create a change request in a space
    question: How do I create a draft change request for a space before editing its content?
  - id: listChangeRequestsForSpace
    intent: List change requests in a space
    question: Which change requests exist in a particular space?
  - id: getChangeRequestById
    intent: Get a change request in a space
    question: What is the status and subject of a specific change request?
  - id: updateChangeRequestById
    intent: Update a change request's subject or status
    question: Can I rename a change request or change its status without merging it?
  - id: mergeChangeRequest
    intent: Merge a change request into live content
    question: How do I make the changes in a change request live?
  - id: updateChangeRequest
    intent: Sync a change request with live content
    question: How do I pull the latest live content into an open change request?
  - id: getChangeRequestPDF
    intent: Download a change request as a PDF
    question: Can I export a change request's draft content as a PDF?
  - id: listChangeRequestsForOrganization
    intent: List change requests organization-wide
    question: Which change requests exist across my whole organization?
  phrasing_ops: 8
  slug: gitbook-change-requests-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Organize and manage grouped sets of spaces.
  name: GitBook Collections API
  phrasing_intents:
  - id: getCollectionById
    intent: Get a collection
    question: How do I look up a collection by its ID?
  - id: updateCollectionById
    intent: Update a collection
    question: Can I change the title or description of a collection?
  - id: deleteCollectionById
    intent: Delete a collection
    question: How do I delete a collection?
  - id: listSpacesInCollectionById
    intent: List the spaces in a collection
    question: Which spaces are in a particular collection?
  - id: moveCollection
    intent: Reorder a collection
    question: How do I move a collection to a different position?
  - id: transferCollection
    intent: Transfer a collection to another organization
    question: How do I hand over a collection to another organization?
  - id: listCollectionsInOrganizationById
    intent: List an organization's collections
    question: What collections exist in my organization?
  - id: createCollection
    intent: Create a collection
    question: How do I create a new collection in an organization?
  phrasing_ops: 8
  slug: gitbook-collections-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Configure custom hostnames for docs sites.
  name: GitBook Custom Hostnames API
  phrasing_intents:
  - id: getCustomHostname
    intent: Look up a custom hostname
    question: Is a given custom hostname configured for my site?
  - id: dnsRevalidateCustomHostname
    intent: Recheck a custom hostname's DNS
    question: My DNS records changed; how do I refresh the hostname status?
  - id: removeCustomHostname
    intent: Remove a custom hostname
    question: How do I stop using a custom domain?
  phrasing_ops: 3
  slug: gitbook-custom-hostnames-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Import content into spaces.
  name: GitBook Imports API
  phrasing_intents:
  - id: listImportRuns
    intent: List content import runs
    question: Which content imports have run in my organization?
  - id: startImportRun
    intent: Import website content into a space
    question: How do I import a website into a GitBook space?
  - id: getImportRun
    intent: Get a content import run
    question: What happened in a specific import run?
  - id: cancelImportRun
    intent: Cancel a content import run
    question: How do I stop an import that is still running?
  phrasing_ops: 4
  slug: gitbook-imports-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  conformant_ops: 0
  description: Install and manage third-party integrations.
  name: GitBook Integrations API
  phrasing_intents:
  - id: installIntegrationOnSpace
    intent: Install an integration on one space
    question: How do I enable an existing organization installation on a single space?
  - id: listIntegrationInstallationSpaces
    intent: List spaces an integration is installed on
    question: Which spaces has a given integration installation been enabled on?
  - id: listIntegrations
    intent: Browse integrations in the marketplace
    question: What integrations are available in the GitBook marketplace?
  - id: getIntegrationByName
    intent: Get an integration's details
    question: What permissions and configuration does a specific integration request?
  - id: publishIntegration
    intent: Publish an integration
    question: How do I publish my own integration to the marketplace?
  - id: unpublishIntegration
    intent: Unpublish an integration
    question: How do I remove my integration from the marketplace?
  - id: listIntegrationInstallations
    intent: List an integration's installations
    question: Which organizations have installed a given integration?
  - id: installIntegration
    intent: Install an integration at the organization level
    question: How do I install an integration so it can be enabled on spaces and sites?
  phrasing_ops: 35
  slug: gitbook-integrations-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Manage members and their roles within an organization.
  name: GitBook Organization Members API
  phrasing_intents:
  - id: listMembersInOrganizationById
    intent: List members of an organization
    question: Who are the members of my GitBook organization?
  - id: getMemberInOrganizationById
    intent: Get an organization member
    question: What role does a specific member have in my organization?
  - id: updateMemberInOrganizationById
    intent: Change a member's role in an organization
    question: Can I promote a member to admin in my organization?
  - id: removeMemberFromOrganizationById
    intent: Remove a member from an organization
    question: How do I remove someone from my organization?
  - id: updateOrganizationMemberLastSeenAt
    intent: Ping an organization to record a member's last seen time
    question: Can I record that a member was active in my organization?
  - id: setUserAsSSOMemberForOrganization
    intent: Make a user a single sign-on member of an organization
    question: How do I make a user an SSO member of my organization?
  - id: listSpacesForOrganizationMember
    intent: List a member's space permissions in an organization
    question: Which spaces can a member edit in my organization?
  - id: listTeamsForOrganizationMember
    intent: List the teams a member belongs to in an organization
    question: Which teams is a member part of in my organization?
  phrasing_ops: 8
  slug: gitbook-organization-members-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Create and configure organizations to group users, spaces, and collections.
  name: GitBook Organizations API
  phrasing_intents:
  - id: listOrganizationsForAuthenticatedUser
    intent: List organizations I belong to
    question: Which GitBook organizations does my account belong to?
  - id: createOrganization
    intent: Create a new organization
    question: How do I create a new organization for our company in GitBook?
  - id: getOrganizationById
    intent: Get an organization
    question: What are the details of one organization?
  - id: updateOrganizationById
    intent: Update an organization
    question: How do I change an organization's name or default role?
  - id: listOrganizationAuditEventActions
    intent: List audit event actions for an org
    question: Which audit event actions are supported for my organization?
  - id: listOrganizationAuditEvents
    intent: List an organization's audit events
    question: Who changed what in my organization recently?
  - id: getOrganizationAuditEvent
    intent: Get one organization audit event
    question: What exactly happened in a specific organization audit event?
  - id: listOrganizationStyleguides
    intent: List style guides in an organization
    question: Which style guides exist in my organization?
  phrasing_ops: 20
  slug: gitbook-organizations-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Manage spaces within a docs site.
  name: GitBook Site Spaces API
  phrasing_intents:
  - id: addSpaceToSite
    intent: Add a space as a site content source
    question: How do I add an existing space to my site?
  - id: listSiteSpaces
    intent: List spaces linked to a site
    question: Which content source spaces are linked to my site?
  - id: updateSiteSpaceById
    intent: Update a site space's settings
    question: How do I hide a site space from navigation?
  - id: deleteSiteSpaceById
    intent: Remove a site space
    question: How do I unlink a space from my site?
  - id: duplicateSiteSpace
    intent: Duplicate a site space
    question: How do I copy a site space into a new sibling section?
  - id: moveSiteSpace
    intent: Move a site space (deprecated)
    question: Is there an older way to move a site space by position?
  phrasing_ops: 6
  slug: gitbook-site-spaces-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Manage pages and content within a space.
  name: GitBook Space Content API
  phrasing_intents:
  - id: searchSpaceContent
    intent: Search a space's published pages
    question: How do I find a page by keyword in a published GitBook space?
  - id: getCurrentRevision
    intent: Get the live published content of a space
    question: What does the currently published content of my space look like?
  - id: applyTemplateToSpace
    intent: Bootstrap a space with a content template
    question: How do I populate a new space with a standard documentation layout?
  - id: listPages
    intent: List all pages in a space
    question: What pages exist in my space and how are they nested?
  - id: listFiles
    intent: List uploaded files in a space
    question: Which images and attachments are uploaded to my space?
  - id: getFileById
    intent: Get an uploaded file by ID
    question: How do I get the download URL and MIME type of a file I already uploaded?
  - id: getPageById
    intent: Get a page by ID
    question: How do I fetch the content of one page when I know its ID?
  - id: listSpacePageMetaLinks
    intent: Get a page's previous, next and parent links
    question: What are the previous and next pages in the navigation flow for a page?
  phrasing_ops: 25
  slug: gitbook-space-content-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Manage spaces which are containers for documentation or knowledge base content.
  name: GitBook Spaces API
  phrasing_intents:
  - id: getSpaceById
    intent: Get a documentation space
    question: How do I get the full metadata for a documentation space?
  - id: updateSpaceById
    intent: Rename or reconfigure a space
    question: How do I change the title or icon of a documentation space?
  - id: deleteSpaceById
    intent: Delete a documentation space
    question: How do I permanently remove a documentation space?
  - id: duplicateSpace
    intent: Copy a documentation space
    question: How do I make a full copy of a documentation space?
  - id: restoreSpace
    intent: Restore a deleted space
    question: How do I bring back a documentation space I deleted?
  - id: moveSpace
    intent: Move a space in the hierarchy
    question: How do I move a documentation space under a different parent collection?
  - id: listSpacesInOrganizationById
    intent: List an organization's documentation spaces
    question: Which documentation spaces belong to my organization?
  - id: createSpace
    intent: Create a documentation space
    question: How do I create a new documentation space in an organization?
  phrasing_ops: 9
  slug: gitbook-spaces-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Resolve and manage content URLs.
  name: GitBook URLs API
  phrasing_intents:
  - id: getContentByUrl
    intent: Resolve a URL to a space, collection or page
    question: How do I find out which page a public URL points to?
  - id: getEmbedByUrl
    intent: Resolve a URL to an embed
    question: Can I get the embed code for a GitBook page from its URL?
  - id: getPublishedContentByUrl
    intent: Resolve a published URL to its content
    question: Where can I find the live page behind a published link?
  - id: resolvePublishedContentByUrl
    intent: Resolve a published URL (POST)
    question: Can I resolve a published URL with a POST request?
  phrasing_ops: 4
  slug: gitbook-urls-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Manage user accounts and profiles.
  name: GitBook Users API
  phrasing_intents:
  - id: getAuthenticatedUser
    intent: Get my own user profile
    question: Which GitBook account is my token authenticated against?
  - id: createUserNotificationsToken
    intent: Get a token for in-app notifications
    question: How do I get a JWT to read my in-app notifications?
  - id: getUserById
    intent: Get a public user profile
    question: What public information is available about a GitBook user?
  - id: updateUserById
    intent: Update a user's display name or photo
    question: How do I change a user's display name in GitBook?
  phrasing_ops: 4
  slug: gitbook-users-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: The agents API from GitBook — 3 operation(s) for agents.
  name: GitBook Agents API
  phrasing_intents:
  - id: getOrganizationAgentInstructions
    intent: Get the Docs agent's instructions
    question: What instructions does the Docs agent follow for my organization?
  - id: updateOrganizationAgentInstructions
    intent: Update the Docs agent's instructions
    question: How do I change what the Docs agent says when it answers?
  - id: listOrganizationAgentConversations
    intent: List the organization's agent conversations
    question: Which AI agent conversations has my organization had?
  - id: provisionOrganizationAgentConversation
    intent: Provision an agent conversation
    question: How do I connect to the organization agent before sending messages?
  - id: updateOrganizationAgentConversation
    intent: Rename an agent conversation
    question: Can I rename an AI agent conversation?
  - id: deleteOrganizationAgentConversation
    intent: Delete an agent conversation
    question: How do I delete an AI agent conversation I no longer need?
  phrasing_ops: 6
  slug: gitbook-agents-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Centralize billing activities here, including updating payment methods, adjusting subscriptions, or reviewing invoices. Simplify how you track and control costs.
  name: GitBook Billing API
  phrasing_intents:
  - id: getOrganizationAIUsage
    intent: Get an organization's AI credit usage
    question: How much AI credit has my organization used this month?
  phrasing_ops: 1
  slug: gitbook-billing-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: This API powers the inline discussion around any new or updated documentation. Participate in comment threads and resolve them after reaching consensus. {% openapi-schemas spec="gitbook" schemas="Comm
  name: GitBook Change Request Comments API
  phrasing_intents:
  - id: listCommentsInChangeRequest
    intent: List comments on a change request
    question: What comments have been posted on a change request?
  - id: postCommentInChangeRequest
    intent: Comment on a change request
    question: How do I leave review feedback on a change request?
  - id: getCommentInChangeRequest
    intent: Get one change request comment by ID
    question: What are the full details of a single comment from a notification on a change request?
  - id: deleteCommentInChangeRequest
    intent: Delete a change request comment
    question: How do I delete a comment on a change request?
  - id: updateCommentInChangeRequest
    intent: Edit or resolve a change request comment
    question: How do I edit a comment I posted on a change request?
  - id: listCommentRepliesInChangeRequest
    intent: List replies to a change request comment
    question: What replies have been posted on a change request comment?
  - id: postCommentReplyInChangeRequest
    intent: Reply to a change request comment
    question: How do I respond to a reviewer's comment on a change request?
  - id: getCommentReplyInChangeRequest
    intent: Get a reply to a change request comment
    question: What does a reply to a change request comment say?
  phrasing_ops: 11
  slug: gitbook-change-request-comments-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Quickly access the full list of collaborators and their contributions within a change request for better traceability and communication. {% openapi-schemas spec="gitbook" schemas="UserContributor" gro
  name: GitBook Change Request Contributors API
  phrasing_intents:
  - id: getContributorsByChangeRequestId
    intent: List users who edited a change request
    question: Who has been editing a change request draft?
  phrasing_ops: 1
  slug: gitbook-change-request-contributors-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: The change-request-conversations API from GitBook — 2 operation(s) for change-request-conversations.
  name: GitBook Change Request Conversations API
  phrasing_intents:
  - id: listChangeRequestConversations
    intent: List AI agent conversations on a change request
    question: What AI-assisted editing sessions contributed to a change request draft?
  - id: updateChangeRequestConversation
    intent: Rename an AI agent conversation on a change request
    question: Can I rename an AI agent conversation on a change request?
  - id: deleteChangeRequestConversation
    intent: Delete an AI agent conversation on a change request
    question: Can I delete an AI agent conversation from a change request?
  phrasing_ops: 3
  slug: gitbook-change-request-conversations-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: The change-requests-reviews API from GitBook — 3 operation(s) for change-requests-reviews.
  name: GitBook Change Requests Reviews API
  phrasing_intents:
  - id: getReviewsByChangeRequestId
    intent: List reviews on a change request
    question: Have all reviewers responded to a change request yet?
  - id: submitChangeRequestReview
    intent: Approve or request changes on a change request
    question: How do I approve a change request after reviewing it?
  - id: getReviewStatsByChangeRequestId
    intent: Summarize review totals for a change request
    question: What's the overall approval status of a change request?
  - id: getChangeRequestReviewById
    intent: Get one review on a change request
    question: Who wrote a specific review on a change request?
  phrasing_ops: 4
  slug: gitbook-change-requests-reviews-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Control which users and teams have access to a collection's spaces. This ensures only the right individuals can view or modify sensitive content.
  name: GitBook Collection Permissions API
  phrasing_intents:
  - id: inviteToCollection
    intent: Invite a user to a collection
    question: How do I add a teammate to a GitBook collection?
  - id: listTeamPermissionsInCollection
    intent: List an org team's permission in a collection
    question: What role does each team have in a collection?
  - id: updateTeamPermissionInCollection
    intent: Change an org team's permission in a collection
    question: Can I change a team's role in a collection?
  - id: removeTeamFromCollection
    intent: Remove an org team from a collection
    question: How do I revoke a team's access to a collection?
  - id: listUserPermissionsInCollection
    intent: List individual user permissions in a collection
    question: Which individual users have access to a collection?
  - id: updateUserPermissionInCollection
    intent: Change a user's permission in a collection
    question: Can I change one user's role in a collection?
  - id: removeUserFromCollection
    intent: Remove a user from a collection
    question: How do I remove a single user from a collection?
  phrasing_ops: 7
  slug: gitbook-collection-permissions-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: The critical API from GitBook — 12 operation(s) for critical.
  name: GitBook Critical API
  phrasing_intents:
  - id: getAuthenticatedUser
    intent: Get my own GitBook profile
    question: Which GitBook account is my API token authenticated as?
  - id: getUserById
    intent: Look up a GitBook user by ID
    question: How do I find out who a GitBook user ID belongs to?
  - id: updateUserById
    intent: Update a GitBook user's profile
    question: Can I change a user's display name or photo URL?
  - id: getSpaceById
    intent: Get full details of a space
    question: How do I resolve a space ID into a complete space object?
  - id: listCommentsInSpace
    intent: List top-level comments on a space
    question: Who has posted comments directly on a space?
  - id: listCommentersInSpace
    intent: List participants who commented in a space
    question: Who has posted comments in a space?
  - id: listCommentersInChangeRequest
    intent: List commenters in a change request
    question: Who is actively commenting on a change request?
  - id: listOrganizationsForAuthenticatedUser
    intent: List organizations I belong to
    question: Which organizations does my GitBook account belong to?
  phrasing_ops: 13
  slug: gitbook-critical-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Upload and manage custom fonts for branding or aesthetic purposes. Once added, fonts can be applied to your spaces or sites to achieve a unique look. {% openapi-schemas spec="gitbook" schemas="Customi
  name: GitBook Custom Fonts API
  phrasing_intents:
  - id: listCustomFonts
    intent: List custom fonts in an organization
    question: Which custom fonts has my organization uploaded?
  - id: createCustomFont
    intent: Upload a custom font
    question: How do I add a custom font to my organization's site?
  - id: getCustomFont
    intent: Get a custom font
    question: What font faces make up a custom font?
  - id: updateCustomFont
    intent: Update a custom font
    question: Can I change the font family of an existing custom font?
  - id: deleteCustomFont
    intent: Delete a custom font
    question: How do I remove a custom font from my organization?
  phrasing_ops: 5
  slug: gitbook-custom-fonts-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: The git API from GitBook — 9 operation(s) for git.
  name: GitBook Git API
  phrasing_intents:
  - id: listSiteGitSyncInstallations
    intent: List Git Sync installations on a site
    question: Which Git Sync installations are set up on my site?
  - id: installGitSyncProviderOnTarget
    intent: Install a Git Sync provider on a target
    question: How do I connect a GitHub or GitLab repo to my site?
  - id: getGitSyncInstallationById
    intent: Get a Git Sync installation
    question: What are the settings of one Git Sync installation?
  - id: updateGitSyncInstallationById
    intent: Update a Git Sync installation
    question: How do I change the branch a Git Sync installation pulls from?
  - id: uninstallGitSyncInstallation
    intent: Uninstall a Git Sync installation
    question: How do I disconnect a Git Sync installation from my site?
  - id: listGitHubRepositoriesForGitSyncInstallation
    intent: List GitHub repos available to a Git Sync installation
    question: Which GitHub repositories can a Git Sync installation sync with?
  - id: listGitHubRepoBranchesForGitSyncInstallation
    intent: List branches of a GitHub repo for a Git Sync installation
    question: What branches of a GitHub repo can a Git Sync installation sync?
  - id: getGitHubRepoFileForGitSyncInstallation
    intent: Get a file from a GitHub repo for a Git Sync installation
    question: How do I read a file from a GitHub repo through a Git Sync installation?
  phrasing_ops: 11
  slug: gitbook-git-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: 'Define terms and specify their translations for different languages to ensure consistent wording. {% openapi-schemas spec="gitbook" schemas="GlossaryEntry" grouped="false" %} The GlossaryEntry object '
  name: GitBook Glossary API
  phrasing_intents:
  - id: listGlossaryEntries
    intent: List an organization's translation glossary
    question: What terms are in my organization's translation glossary?
  - id: updateGlossaryEntries
    intent: Update glossary entries
    question: How do I add or change terms in the organization glossary?
  - id: getGlossaryEntry
    intent: Get one glossary entry
    question: What does a specific glossary term mean?
  phrasing_ops: 3
  slug: gitbook-glossary-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Keep a history of your OpenAPI specs, enabling you to compare different versions, revert, or maintain multiple concurrent versions for testing or documentation. {% openapi-schemas spec="gitbook" schem
  name: GitBook Openapi Versions API
  phrasing_intents:
  - id: listOpenAPISpecVersions
    intent: List versions of an OpenAPI spec
    question: Which versions of an OpenAPI spec have been published?
  - id: getLatestOpenAPISpecVersion
    intent: Get the latest OpenAPI spec version
    question: What is the latest version of an OpenAPI spec?
  - id: getLatestOpenAPISpecVersionContent
    intent: Get the latest OpenAPI spec as JSON
    question: Can I download the current OpenAPI spec as JSON?
  - id: getLatestOpenAPISpecVersionContentRaw
    intent: Get the raw latest OpenAPI spec
    question: Can I get the unprocessed raw text of the newest OpenAPI spec?
  - id: getOpenAPISpecVersionById
    intent: Get an OpenAPI spec version by ID
    question: Can I fetch one OpenAPI spec version by its ID?
  - id: getOpenAPISpecVersionContentById
    intent: Get an OpenAPI spec version's content
    question: Can I fetch the JSON of one OpenAPI spec version?
  phrasing_ops: 6
  slug: gitbook-openapi-versions-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Enhance your team's knowledge base with the Organization AI ask endpoint, which allows you to query AI models trained on your organization's GitBook content for quick, intelligent responses.
  name: GitBook Organization Ask API
  phrasing_intents:
  - id: askInOrganization
    intent: Ask an AI question across an organization
    question: How do I ask a question to the AI across every space in my organization?
  - id: getRecommendedQuestionsInOrganization
    intent: List recommended questions for an organization
    question: What questions are recommended for my organization?
  - id: streamRecommendedQuestionsInOrganization
    intent: Stream recommended questions for an organization
    question: Can I stream the recommended questions for my organization?
  - id: streamAskInOrganization
    intent: Ask an organization question and stream the answer
    question: Can I ask a question to the organization AI and stream the answer back?
  phrasing_ops: 4
  slug: gitbook-organization-ask-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Use this API to create and revoke invitations for new members. By automating invite flows, you can maintain a cohesive onboarding experience for collaborators and speed up team expansion.
  name: GitBook Organization Invites API
  phrasing_intents:
  - id: inviteUsersToOrganization
    intent: Invite users to an organization
    question: How do I invite several people to my organization by email?
  - id: joinOrganizationWithInvite
    intent: Join an organization with an invite
    question: How do I accept an organization invite?
  - id: listOrganizationInviteLinks
    intent: List organization invite links
    question: What invite links exist for my organization?
  - id: createOrganizationInvite
    intent: Create an organization invite link
    question: How do I generate a shareable invite link for my organization?
  - id: getOrganizationInviteLink
    intent: Get an organization invite link
    question: How do I look up one organization invite link?
  - id: updateOrganizationInviteById
    intent: Update an organization invite link
    question: How do I edit an existing organization invite link?
  phrasing_ops: 6
  slug: gitbook-organization-invites-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Manage the advertisement strategy within your docs. You can specify ad placements, track usage, and adjust settings to best fit your organization's needs.
  name: GitBook Site Ads API
  phrasing_intents:
  - id: updateSiteAdsById
    intent: Update a site's ad settings
    question: How do I change the topic category used to serve ads on my site?
  - id: adsListSites
    intent: List sites with ads configured
    question: Which sites in my organization have ads configured?
  - id: adsUpdateSite
    intent: Update a site's ad configuration
    question: How do I update the ad configuration for a site?
  phrasing_ops: 3
  slug: gitbook-site-ads-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Collect structured feedback from AI agents about the tools, operations, commands and content they worked with, so you can see where agents struggle instead of only how often they call you. Feedback is
  name: GitBook Site Agent Feedback API
  phrasing_intents:
  - id: submitAgentFeedbackToSite
    intent: Submit AI agent feedback about a site
    question: How do I report a bug an AI agent found on my site?
  phrasing_ops: 1
  slug: gitbook-site-agent-feedback-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Configure how site issue remediation should behave and provide site-specific instructions for the editing and topic analyst agents. {% openapi-schemas spec="gitbook" schemas="SiteAgentSettings" groupe
  name: GitBook Site Agent Settings API
  phrasing_intents:
  - id: getSiteAgentSettingsById
    intent: Get a site's AI agent settings
    question: What AI agent settings are configured for my site?
  - id: updateSiteAgentSettingsById
    intent: Update a site's AI agent settings
    question: How do I change how the editing agent works on my site?
  phrasing_ops: 2
  slug: gitbook-site-agent-settings-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Build advanced conversational AI experiences within your docs site that go beyond basic Q&A.
  name: GitBook Site AI API
  phrasing_intents:
  - id: streamAIResponseInSite
    intent: Ask an AI agent a question in a site
    question: How do I ask a follow-up question to the AI agent in my site?
  phrasing_ops: 1
  slug: gitbook-site-ai-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Give your users a way to ask content-aware AI queries that are scoped entirely to the site's published documents.
  name: GitBook Site Ask API
  phrasing_intents:
  - id: streamAskInSite
    intent: Ask a question in a site
    question: How do I ask a question in a GitBook site and get the answer streamed back?
  - id: streamRecommendedQuestionsInSite
    intent: List recommended questions for a site
    question: What questions are people most likely to ask in a site?
  phrasing_ops: 2
  slug: gitbook-site-ask-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: A site change request groups changes to a site's structure and to the content of any number of its spaces into one review, with a single lifecycle and a single merge decision. {% openapi-schemas spec=
  name: GitBook Site Change Requests API
  phrasing_intents:
  - id: listChangeRequestsForSite
    intent: List change requests for a site
    question: Which change requests are open for my site?
  - id: createSiteChangeRequest
    intent: Create a change request for a site
    question: How do I open a change request to review my site changes?
  - id: getSiteChangeRequestById
    intent: Get a site change request
    question: What is the status of a specific change request?
  - id: updateSiteChangeRequestById
    intent: Update a site change request
    question: Can I rename a site change request?
  - id: deleteSiteChangeRequestById
    intent: Delete a change request
    question: Can I permanently delete a change request?
  phrasing_ops: 5
  slug: gitbook-site-change-requests-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Manage the channels used as origins for questions and answers in your site ask data. {% openapi-schemas spec="gitbook" schemas="SiteChannel" grouped="false" %} The SiteChannel object {% endopenapi-sch
  name: GitBook Site Channels API
  phrasing_intents:
  - id: listSiteChannels
    intent: List a site's GitBook Agent channels
    question: Which channels are connected to my site so GitBook Agent can answer questions?
  - id: createSiteChannel
    intent: Connect a GitBook Agent channel to a site
    question: How do I connect a Slack channel so GitBook Agent can answer questions there?
  - id: listSiteChannelScopes
    intent: List teams, repos or projects a site channel can access
    question: Which Slack channels or GitHub repos can a site's Agent channel post in?
  - id: getSiteChannelById
    intent: Get a site channel's configuration
    question: What platform type and role does a specific site channel have?
  - id: updateSiteChannelById
    intent: Change a site channel's role
    question: Can I switch an existing site channel from assistant to collaborator?
  - id: deleteSiteChannelById
    intent: Disconnect a site channel
    question: How do I stop GitBook Agent from answering questions on a connected channel?
  phrasing_ops: 6
  slug: gitbook-site-channels-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Manage the contextual records and topics used by your site to power AI experiences and insights. {% openapi-schemas spec="gitbook" schemas="ContextRecord,ContextConnection,SiteTopic,SiteFinding,SiteFi
  name: GitBook Site Context API
  phrasing_intents:
  - id: listSiteContextRecords
    intent: List context records for a site
    question: Which context records are connected to my site?
  - id: upsertSiteContextRecords
    intent: Create or update a site's context records
    question: How do I add or replace the context records a site pulls from external sources?
  - id: getSiteContextRecordById
    intent: Get one context record
    question: What does a single context record on my site contain?
  - id: listSiteScans
    intent: List a site's content scans
    question: What content scans has GitBook run on my site?
  - id: getSiteScanById
    intent: Get a site scan
    question: What did one content scan find on my site?
  - id: listSiteFindings
    intent: List documentation issues found on a site
    question: What content gaps, outdated info or broken links has GitBook found in my docs?
  - id: getSiteFindingById
    intent: Get a documentation issue
    question: What does a specific documentation issue say about my site?
  - id: updateSiteFindingById
    intent: Resolve, dismiss or reopen a finding
    question: How do I mark a documentation issue as fixed or dismissed?
  phrasing_ops: 26
  slug: gitbook-site-context-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Update your site's branding, styling, and layout to match your organization's identity. This includes theming elements like color palette, logos, and more. {% openapi-schemas spec="gitbook" schemas="S
  name: GitBook Site Customization API
  phrasing_intents:
  - id: getSiteCustomizationById
    intent: Get a site's branding and styling settings
    question: What colors, logo and title are set for my GitBook site?
  - id: updateSiteCustomizationById
    intent: Replace a site's branding and styling settings
    question: How do I change the logo and colors of my whole site at once?
  - id: getSiteSpaceCustomizationById
    intent: Get a site space's branding overrides
    question: What branding is set for a language variant of my site?
  - id: overrideSiteSpaceCustomizationById
    intent: Override branding for a site space
    question: How do I give a language variant its own logo and colors?
  - id: deleteSiteSpaceCustomizationById
    intent: Remove a site space's branding overrides
    question: How do I clear branding overrides on a language variant of my site?
  phrasing_ops: 5
  slug: gitbook-site-customization-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: External links add absolute HTTP or HTTPS destinations alongside sections and groups in a site's navigation. {% openapi-schemas spec="gitbook" schemas="SiteExternalLink" grouped="false" %} The SiteExt
  name: GitBook Site External Links API
  phrasing_intents:
  - id: addExternalLinkToSite
    intent: Add an external link to site navigation
    question: How do I add a link to an external website in my site's navigation?
  - id: updateSiteExternalLinkById
    intent: Update an external link in site navigation
    question: How do I change the URL of an external link in my navigation?
  - id: deleteSiteExternalLinkById
    intent: Delete an external link from site navigation
    question: How do I remove an external link from my site's navigation?
  phrasing_ops: 3
  slug: gitbook-site-external-links-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: This API delivers insights about how visitors interact with your site, including page views and user engagement, helping you measure and optimize your content strategy.
  name: GitBook Site Insights API
  phrasing_intents:
  - id: submitSiteAgentFeedback
    intent: Submit agent feedback about site content
    question: How do I report outdated or incorrect content a site assistant found?
  - id: trackEventsInSiteById
    intent: Track events on a site
    question: How do I send custom events from my site to its insights?
  - id: aggregateSiteEvents
    intent: Query a site's analytics events
    question: How many visitors did my site get last month?
  - id: listSiteVisitorSegments
    intent: List a site's visitor segments
    question: What visitor segments are defined for my site?
  phrasing_ops: 4
  slug: gitbook-site-insights-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Manage Model Context Protocol (Mcp) servers used by your site. {% openapi-schemas spec="gitbook" schemas="SiteMcpServer" grouped="false" %} The SiteMcpServer object {% endopenapi-schemas %}
  name: GitBook Site MCP Servers API
  phrasing_intents:
  - id: listSiteMcpServers
    intent: List a site's MCP servers
    question: Which MCP servers are configured on my site?
  - id: createSiteMcpServer
    intent: Add an MCP server to a site
    question: How do I add a new MCP server so the AI Assistant can call it?
  - id: getSiteMcpServerById
    intent: Get an MCP server on a site
    question: What URL and headers does a specific MCP server on my site use?
  - id: updateSiteMcpServerById
    intent: Update an MCP server on a site
    question: Can I change the URL or headers of an existing MCP server?
  - id: deleteSiteMcpServerById
    intent: Remove an MCP server from a site
    question: How do I stop the AI Assistant from calling an MCP server?
  phrasing_ops: 5
  slug: gitbook-site-mcp-servers-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Invite, remove, or update users and teams permissions for a site. This provides a way to tightly control collaboration and visibility among your teammates.
  name: GitBook Site Permissions API
  phrasing_intents:
  - id: inviteToSite
    intent: Invite a user or team to a site
    question: How do I invite a teammate to edit a site?
  - id: listTeamPermissionsInSite
    intent: List team permissions on a site
    question: Which teams have access to a site and what role do they hold?
  - id: updateTeamPermissionInSite
    intent: Change a team's permission on a site
    question: Can I change a team's role on a site?
  - id: removeTeamFromSite
    intent: Remove a team from a site
    question: How do I revoke a team's access to a site?
  phrasing_ops: 4
  slug: gitbook-site-permissions-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Quickly generate a preview of how your site's content and layout will appear once published, allowing for final checks and refinement prior to going live.
  name: GitBook Site Preview API
  phrasing_intents:
  - id: getSitePublishingPreviewById
    intent: Generate a preview URL for a site
    question: How do I see how my site will look before publishing it?
  phrasing_ops: 1
  slug: gitbook-site-preview-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Configure the credentials or tokens required to publish documentation externally. This helps ensure your site is consistently kept up to date. {% openapi-schemas spec="gitbook" schemas="SitePublishing
  name: GitBook Site Publishing Auth API
  phrasing_intents:
  - id: getSitePublishingAuthById
    intent: Get a site's published content auth settings
    question: What authentication method is protecting my site's published content?
  - id: updateSitePublishingAuthById
    intent: Change a site's published content auth settings
    question: How do I turn on or off authentication for a published site?
  - id: regenerateSitePublishingAuthById
    intent: Rotate a site's publishing auth private key
    question: How do I rotate the JWT signing key used for site SSO?
  phrasing_ops: 3
  slug: gitbook-site-publishing-auth-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Inspect the canonical questions asked on your site, the generated answers linked to each question, and the sources used for each answer. {% openapi-schemas spec="gitbook" schemas="SiteQuestion,SiteQue
  name: GitBook Site Questions API
  phrasing_intents:
  - id: listSiteQuestions
    intent: List questions visitors asked the site's Ask AI
    question: What questions are visitors asking my site's Ask AI assistant?
  - id: getSiteQuestionById
    intent: Get one Ask AI question by ID
    question: What was the original text of a specific question asked to my site's Ask AI?
  - id: listSiteQuestionSources
    intent: List the docs used to answer a question
    question: Which documentation pages did Ask AI use to answer a particular question?
  - id: getSiteQuestionStats
    intent: Get Ask AI usage stats for a site
    question: How many questions has Ask AI answered on my site overall?
  - id: listSiteQuestionAnswers
    intent: List Ask AI answers across the site
    question: What answers has Ask AI generated across my site?
  - id: getSiteQuestionAnswerById
    intent: Get one Ask AI answer by ID
    question: What was Ask AI's answer to a specific question, and what feedback did it get?
  - id: getSiteQuestionAnswerThreadById
    intent: Get the conversation thread for an answer
    question: What follow-up questions did users ask after a given Ask AI answer?
  - id: listSiteQuestionAnswerSources
    intent: List the docs cited in an answer
    question: Which documentation pages did Ask AI cite in a particular answer?
  phrasing_ops: 8
  slug: gitbook-site-questions-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Keep your site's content fresh without breaking old links. This API allows you to create and manage redirection rules. {% openapi-schemas spec="gitbook" schemas="SiteRedirect" grouped="false" %} The S
  name: GitBook Site Redirects API
  phrasing_intents:
  - id: createSiteRedirect
    intent: Create a URL redirect for a site
    question: How do I redirect an old page path to a new destination URL?
  - id: bulkUpsertSiteRedirects
    intent: Create, update or delete many site redirects at once
    question: Can I publish a batch of draft redirects in one request?
  - id: listSiteRedirects
    intent: List URL redirects on a site
    question: Which source-to-destination redirects are configured on my site?
  - id: updateSiteRedirectById
    intent: Update a site redirect
    question: How do I change the destination of an existing redirect?
  - id: deleteSiteRedirectById
    intent: Delete a site redirect
    question: How do I remove a redirect rule from my site?
  - id: getSiteRedirectBySource
    intent: Resolve a site redirect by source path
    question: Where does a given source path on my site currently redirect to?
  phrasing_ops: 6
  slug: gitbook-site-redirects-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Section groups let you bundle multiple top-level sections together, offering additional structuring capabilities and simplifying navigation for your readers. {% openapi-schemas spec="gitbook" schemas=
  name: GitBook Site Section Groups API
  phrasing_intents:
  - id: listSiteSectionGroups
    intent: List section groups in a site
    question: How are sections grouped in my site's navigation?
  - id: addSectionGroupToSite
    intent: Add a section group to a site
    question: How do I group several sections under one navigation label?
  - id: updateSiteSectionGroupById
    intent: Update a section group
    question: How do I rename a section group?
  - id: deleteSiteSectionGroupById
    intent: Delete a section group
    question: How do I remove a section group from my site?
  - id: moveSiteSectionGroup
    intent: Reorder a section group
    question: How do I change the position of a section group?
  phrasing_ops: 5
  slug: gitbook-site-section-groups-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Sections help partition your site's content at the top level. They can be modified, deleted, or reorganized to reflect your site's changing structure. {% openapi-schemas spec="gitbook" schemas="SiteSe
  name: GitBook Site Sections API
  phrasing_intents:
  - id: addSectionToSite
    intent: Add a navigation section backed by a space
    question: How do I add a new top-level tab to my site?
  - id: listSiteSections
    intent: List a site's navigation sections
    question: What top-level navigation sections does my site have?
  - id: updateSiteSectionById
    intent: Change a navigation section's path or condition
    question: How do I rename a section in my site's navigation?
  - id: deleteSiteSectionById
    intent: Delete a site navigation section
    question: How do I remove a top-level section from my site?
  - id: moveSiteSection
    intent: Reorder a site section
    question: How do I reorder a section in my site's navigation?
  phrasing_ops: 5
  slug: gitbook-site-sections-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Manage the lifecycle of share links for your published sites. This includes generating new links for external sharing and revoking or updating existing ones. {% openapi-schemas spec="gitbook" schemas=
  name: GitBook Site Share Links API
  phrasing_intents:
  - id: listSiteShareLinks
    intent: List private share links for a site
    question: Which share links are configured on my private site?
  - id: createSiteShareLink
    intent: Create a private share link for a site
    question: How do I share a private site with reviewers without logging them in?
  - id: updateSiteShareLinkById
    intent: Update a share link
    question: How do I temporarily disable a share link without deleting it?
  - id: deleteSiteShareLinkById
    intent: Delete a share link
    question: How do I revoke a share link to a private site?
  phrasing_ops: 4
  slug: gitbook-site-share-links-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Provides a complete overview of how content is organized on a site. With this API, you can discover page nesting, identify sections, and reorder site elements as needed. {% openapi-schemas spec="gitbo
  name: GitBook Site Structure API
  phrasing_intents:
  - id: getSiteStructure
    intent: Get a site's navigation structure
    question: What sections and spaces make up a site's navigation?
  phrasing_ops: 1
  slug: gitbook-site-structure-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: The site-users API from GitBook — 3 operation(s) for site-users.
  name: GitBook Site Users API
  phrasing_intents:
  - id: listPermissionsAggregateInSite
    intent: Summarize user permissions across a site
    question: What role does each user have across my whole site?
  - id: listUserPermissionsInSite
    intent: List a site's user permissions
    question: Which users have access to my site and what role do they hold?
  - id: updateUserPermissionInSite
    intent: Change a user's role on a site
    question: How do I promote a user to admin on a site?
  - id: removeUserFromSite
    intent: Remove a user from a site
    question: How do I revoke someone's access to a site?
  phrasing_ops: 4
  slug: gitbook-site-users-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: The Docs Sites API lets you programmatically manage published documentation sites within your organization. You can list and update all sites created under a specific organization, making it easy to a
  name: GitBook Sites API
  phrasing_intents:
  - id: listSites
    intent: List documentation sites in an organization
    question: Which documentation sites exist in my organization?
  - id: createSite
    intent: Create a documentation site
    question: How do I create a new documentation site in an organization?
  - id: getSiteById
    intent: Get a documentation site
    question: What are the details of one documentation site?
  - id: updateSiteById
    intent: Update a documentation site's properties
    question: How do I rename a documentation site or change its visibility?
  - id: deleteSiteById
    intent: Delete a documentation site
    question: How do I delete a documentation site?
  - id: getSiteAdaptiveSchema
    intent: Get the visitor attributes schema of an adaptive site
    question: What visitor attributes does an adaptive content site expect?
  - id: updateSiteAdaptiveSchema
    intent: Update a site's visitor attributes schema
    question: How do I change the visitor attributes a site accepts for adaptive content?
  - id: listSiteAdaptiveTemplateConditions
    intent: List adaptive content condition templates
    question: What condition templates are available for adaptive content expressions?
  phrasing_ops: 21
  slug: gitbook-sites-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: The space-comment API from GitBook — 1 operation(s) for space-comment.
  name: GitBook Space Comment API
  phrasing_intents:
  - id: listCommentRepliesInSpace
    intent: List replies to a comment
    question: How do I read the replies to a comment in a space?
  phrasing_ops: 1
  slug: gitbook-space-comment-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Comments are a powerful way to gather feedback on your documentation. Use this API to post, list, update, or delete comments and keep conversations organized. {% openapi-schemas spec="gitbook" schemas
  name: GitBook Space Comments API
  phrasing_intents:
  - id: listCommentsInSpace
    intent: List top-level comments on a space
    question: Which top-level comments have been posted on a space?
  - id: postCommentInSpace
    intent: Comment on a space or page
    question: How do I leave a comment on a page in a space?
  - id: getCommentInSpace
    intent: Get a space comment
    question: How do I read one comment on a space?
  - id: deleteCommentInSpace
    intent: Delete a space comment
    question: How do I delete a comment I posted on a space?
  - id: updateCommentInSpace
    intent: Edit a space comment or mark it resolved
    question: How do I edit the text of a comment on a space?
  - id: postCommentReplyInSpace
    intent: Reply to a thread on a Space comment
    question: How do I continue a discussion on a Space comment?
  - id: getCommentReplyInSpace
    intent: Get one reply to a Space comment
    question: How do I read a single reply on a comment?
  - id: updateCommentReplyInSpace
    intent: Edit a reply to a Space comment
    question: How do I edit a reply I posted on a comment?
  phrasing_ops: 10
  slug: gitbook-space-comments-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Automatically fetch metadata or previews for embedded resources such as videos, images, or external docs, enabling richer content experiences in your space.
  name: GitBook Space Embeds API
  phrasing_intents:
  - id: getEmbedByUrlInSpace
    intent: Get an oEmbed preview for a URL in a space
    question: How do I preview a third-party link referenced in a GitBook space?
  phrasing_ops: 1
  slug: gitbook-space-embeds-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Manage the linkage between your GitBook space and external Git repositories, enabling commits, merges, and pull requests directly tied to your documentation.
  name: GitBook Space Git API
  phrasing_intents:
  - id: importGitRepository
    intent: Pull content from a Git repo into a space
    question: How do I sync a connected Git repository into my space?
  - id: exportToGitRepository
    intent: Push a space's content to a Git repo
    question: How do I push my space's content back to a Git repository?
  - id: getSpaceGitInfo
    intent: Check a space's Git sync status
    question: Is my space connected to a Git repository?
  phrasing_ops: 3
  slug: gitbook-space-git-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: This API handles the registration and removal of integrations, automating how data flows between GitBook and your chosen external services.
  name: GitBook Space Integrations API
  phrasing_intents:
  - id: listSpaceIntegrations
    intent: List integrations enabled on a space
    question: Which third-party integrations are installed and enabled on my space?
  - id: listSpaceIntegrationsBlocks
    intent: List custom blocks from integrations
    question: What custom content blocks do the installed integrations provide?
  phrasing_ops: 2
  slug: gitbook-space-integrations-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Give your collaborators the right level of access for specific spaces, or assign entire teams to your spaces and streamline the process of granting or revoking access at scale, without dealing with in
  name: GitBook Space Permissions API
  phrasing_intents:
  - id: inviteToSpace
    intent: Invite users or teams to a space
    question: How do I invite someone to a private GitBook space?
  - id: updateTeamPermissionInSpace
    intent: Change a team's role in a space
    question: How do I change a team's role in a space?
  - id: removeTeamFromSpace
    intent: Remove a team from a space
    question: How do I revoke a team's access to a space?
  - id: listUserPermissionsInSpace
    intent: List users' permissions in a space
    question: Which users have access to a space and what are their roles?
  - id: updateUserPermissionInSpace
    intent: Change a user's role in a space
    question: How do I change a user's role in a space?
  - id: removeUserFromSpace
    intent: Remove a user from a space
    question: How do I remove a user from a space?
  - id: listTeamPermissionsInSpace
    intent: List teams' permissions in a space
    question: Which teams have access to a space and what are their roles?
  - id: listPermissionsAggregateInSpace
    intent: List all users' permissions in a space
    question: Who has access to a space, regardless of role?
  phrasing_ops: 9
  slug: gitbook-space-permissions-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Tie GitBook into your corporate identity management and authentication providers (like SAML or OAuth). This centralizes user authentication and improves security. {% openapi-schemas spec="gitbook" sch
  name: GitBook SSO API
  phrasing_intents:
  - id: listSAMLProvidersInOrganizationById
    intent: List SAML identity providers for an organization
    question: Which SAML identity providers are configured for my organization?
  - id: createOrganizationSAMLProvider
    intent: Add a SAML identity provider to an organization
    question: How do I set up SSO for my organization with a SAML identity provider?
  - id: getOrganizationSAMLProviderById
    intent: Get one SAML identity provider
    question: What entity ID and certificate does a specific SAML provider have?
  - id: updateOrganizationSAMLProvider
    intent: Update a SAML identity provider
    question: Can I rotate the certificate on an existing SAML provider?
  - id: deleteOrganizationSAMLProvider
    intent: Remove a SAML identity provider
    question: How do I remove a SAML identity provider from my organization?
  - id: listSSOProviderLoginsInOrganization
    intent: List SSO login info for an organization
    question: Which SSO providers have users logged in to my organization?
  phrasing_ops: 6
  slug: gitbook-sso-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Whether you're hosting images, documents, or other assets, Storage endpoints allow you to integrate those files into your documentation and spaces seamlessly.
  name: GitBook Storage API
  phrasing_intents:
  - id: generateStorageUploadURL
    intent: Get a signed URL to upload a file
    question: How do I upload a file to my organization's storage?
  phrasing_ops: 1
  slug: gitbook-storage-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Provide a branded subdomain for each organization to create a consistent user experience. This API supports subdomain creation, DNS checks, and more. {% openapi-schemas spec="gitbook" schemas="Subdoma
  name: GitBook Subdomains API
  phrasing_intents:
  - id: getSubdomain
    intent: Look up a subdomain
    question: Is a subdomain already taken?
  phrasing_ops: 1
  slug: gitbook-subdomains-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  conformant_ops: 1
  description: Use these endpoints to monitor the overall health of GitBook's infrastructure or to retrieve version information for debugging and compliance purposes.
  name: GitBook System API
  phrasing_intents:
  - id: getApiInformation
    intent: Get the GitBook codebase version
    question: Which GitBook release version and build date are we running?
  phrasing_ops: 1
  slug: gitbook-system-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Easily add or remove users from teams, as well as fine-tune their specific roles within a team to ensure secure, well-organized collaboration. {% openapi-schemas spec="gitbook" schemas="TeamMember" gr
  name: GitBook Team Members API
  phrasing_intents:
  - id: updateMembersInOrganizationTeam
    intent: Add or remove several team members at once
    question: How do I bulk add or remove several people from a team?
  - id: listTeamMembersInOrganizationById
    intent: List members of an organization team
    question: Who are the members of a team in my organization?
  - id: addMemberToOrganizationTeamById
    intent: Add a member to an organization team
    question: How do I add a user to a team in my organization?
  - id: deleteMemberFromOrganizationTeamById
    intent: Remove a member from an organization team
    question: How do I remove someone from a team?
  phrasing_ops: 4
  slug: gitbook-team-members-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: Teams offer a convenient way to assign roles and access to multiple users at once. This helps maintain large-scale projects more efficiently by reducing overhead in user-by-user management. {% openapi
  name: GitBook Teams API
  phrasing_intents:
  - id: listTeamsInOrganizationById
    intent: List teams in an organization
    question: Which teams exist in my organization?
  - id: createOrganizationTeam
    intent: Create a team in an organization
    question: How do I create a new team for my organization?
  - id: getTeamInOrganizationById
    intent: Get a team in an organization
    question: What are the details of a specific team?
  - id: updateTeamInOrganizationById
    intent: Rename a team
    question: Can I rename an existing team?
  - id: removeTeamFromOrganizationById
    intent: Delete a team from an organization
    question: How do I delete a team from my organization?
  phrasing_ops: 5
  slug: gitbook-teams-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: The Translations API provides ways to localize your content into various languages. It supports custom strings, default language settings, and more.
  name: GitBook Translations API
  phrasing_intents:
  - id: listTranslations
    intent: List an organization's translations
    question: Which languages has my organization translated into?
  - id: createTranslation
    intent: Create a translation for a language
    question: How do I add a new translation of a book into another language?
  - id: getTranslation
    intent: Get a translation
    question: What language and status does a specific translation have?
  - id: updateTranslation
    intent: Update a translation's instructions
    question: Can I change the instructions on an existing translation?
  - id: deleteTranslation
    intent: Delete a translation
    question: How do I remove a language translation from my docs?
  - id: runTranslation
    intent: Re-run a translation
    question: Can I re-run a translation that already ran?
  phrasing_ops: 6
  slug: gitbook-translations-api
- baseURL_template: '{host}/v1'
  baseurl_source: spec_template
  description: The OpenAPI endpoints let you integrate your existing or newly generated OpenAPI definitions into GitBook. This includes uploading, updating, and retrieving specs. {% openapi-schemas spec="gitbook" sc
  name: GitBook Open API
  phrasing_intents:
  - id: listOpenAPISpecs
    intent: List an organization's OpenAPI specs
    question: Which OpenAPI specs has my organization uploaded?
  - id: createOpenAPISpec
    intent: Add an OpenAPI spec to an organization
    question: How do I import an OpenAPI spec from a URL into my organization?
  - id: getOpenAPISpecBySlug
    intent: Get an OpenAPI spec by slug
    question: What does a particular OpenAPI spec in my organization contain?
  - id: createOrUpdateOpenAPISpecBySlug
    intent: Create or replace an OpenAPI spec
    question: How do I replace an existing OpenAPI spec with a new version?
  - id: updateOpenAPISpecBySlug
    intent: Change an OpenAPI spec's visibility
    question: How do I make an OpenAPI spec public so anyone can see it?
  - id: deleteOpenAPISpecBySlug
    intent: Delete an OpenAPI spec
    question: How do I remove an OpenAPI spec from my organization?
  phrasing_ops: 6
  slug: gitbook-open-api-api
artifact_total: 110
asyncapis:
- description: AsyncAPI specification for GitBook webhook events. GitBook emits webhook notifications when key events occur within organizations, spaces, pages, change requests, docs sites, collections, and user acc
  name: GitBook Webhook Events
  slug: gitbook-gitbook-api-asyncapi
- description: ''
  name: Gitbook Webhooks
  slug: gitbook-webhooks
collections:
- collection_type: open
  name: GitBook Change Request Content API
  slug: open-gitbook-change-request-content-api
- collection_type: open
  name: GitBook Change Request Content Change Requests API
  slug: open-gitbook-change-requests-api
- collection_type: open
  name: GitBook Change Request Content Collections API
  slug: open-gitbook-collections-api
- collection_type: open
  name: GitBook Change Request Content Custom Hostnames API
  slug: open-gitbook-custom-hostnames-api
- collection_type: open
  name: GitBook Change Request Content Docs Sites API
  slug: open-gitbook-docs-sites-api
- collection_type: open
  name: GitBook API
  slug: open-gitbook-gitbook-api
- collection_type: open
  name: GitBook Change Request Content Imports API
  slug: open-gitbook-imports-api
- collection_type: open
  name: GitBook Change Request Content Integrations API
  slug: open-gitbook-integrations-api
- collection_type: open
  name: GitBook Change Request Content OpenAPI Specs API
  slug: open-gitbook-openapi-specs-api
- collection_type: open
  name: GitBook Change Request Content Organization Members API
  slug: open-gitbook-organization-members-api
- collection_type: open
  name: GitBook Change Request Content Organization Teams API
  slug: open-gitbook-organization-teams-api
- collection_type: open
  name: GitBook Change Request Content Organizations API
  slug: open-gitbook-organizations-api
- collection_type: open
  name: GitBook Change Request Content Search API
  slug: open-gitbook-search-api
- collection_type: open
  name: GitBook Change Request Content Site Spaces API
  slug: open-gitbook-site-spaces-api
- collection_type: open
  name: GitBook Change Request Content Space Content API
  slug: open-gitbook-space-content-api
- collection_type: open
  name: GitBook Change Request Content Space Users API
  slug: open-gitbook-space-users-api
- collection_type: open
  name: GitBook Change Request Content Spaces API
  slug: open-gitbook-spaces-api
- collection_type: open
  name: GitBook Change Request Content URLs API
  slug: open-gitbook-urls-api
- collection_type: open
  name: GitBook Change Request Content Users API
  slug: open-gitbook-users-api
common:
- group: other
  href: https://artifacts.apis.io/gitbook/capabilities/gitbook-capability-edges.yml
  title: GitBook Business Capability Map
  type: CapabilityMap
  url: capabilities/gitbook-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/gitbook/changelog/gitbook-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gitbook-changelog.yml
- group: auth
  href: https://artifacts.apis.io/gitbook/scopes/gitbook-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gitbook-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/gitbook/finops/gitbook-finops.yml
  title: ''
  type: FinOps
  url: finops/gitbook-finops.yml
- group: operate
  href: https://artifacts.apis.io/gitbook/rate-limits/gitbook-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gitbook-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gitbook/plans/gitbook-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gitbook-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gitbook/rules/gitbook-rules.yml
  title: ''
  type: Spectral
  url: rules/gitbook-rules.yml
- group: design
  href: https://artifacts.apis.io/gitbook/rules/gitbook-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/gitbook-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/gitbook/rules/gitbook-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/gitbook-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/gitbook/vocabulary/gitbook-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gitbook-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gitbook/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gitbook/asyncapi/gitbook-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gitbook-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gitbook/data-model/gitbook-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gitbook-data-model.yml
- group: build
  href: https://artifacts.apis.io/gitbook/cli/gitbook-cli.yml
  title: ''
  type: CLI
  url: cli/gitbook-cli.yml
- group: design
  href: https://artifacts.apis.io/gitbook/conventions/gitbook-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gitbook-conventions.yml
- group: design
  href: https://artifacts.apis.io/gitbook/errors/gitbook-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gitbook-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gitbook/conformance/gitbook-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gitbook-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gitbook/llms/gitbook-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gitbook-llms.txt
- group: agent
  href: https://artifacts.apis.io/gitbook/mcp/gitbook-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gitbook-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gitbook/well-known/gitbook-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gitbook-well-known.yml
- group: other
  href: https://artifacts.apis.io/gitbook/hosts/gitbook-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gitbook-hosts.yml
- group: other
  href: https://artifacts.apis.io/gitbook/vendors/gitbook-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gitbook-vendors.yml
- group: build
  href: https://artifacts.apis.io/gitbook/packages/gitbook-packages.yml
  title: ''
  type: SDKs
  url: packages/gitbook-packages.yml
- group: build
  href: https://artifacts.apis.io/gitbook/packages/gitbook-packages.yml
  title: ''
  type: Packages
  url: packages/gitbook-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.gitbook.com/integrations/webhook
- group: operate
  title: ''
  type: Support
  url: https://www.gitbook.com/solutions/help-center
- group: auth
  title: ''
  type: Security
  url: https://www.gitbook.com/industries/security
- group: docs
  title: ''
  type: Documentation
  url: https://developer.gitbook.com/
- group: other
  href: https://artifacts.apis.io/gitbook/vendor-facets/gitbook-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/gitbook-vendor-facets.yml
- group: agent
  href: https://artifacts.apis.io/gitbook/agentic-access/gitbook-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gitbook-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gitbook/security/gitbook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gitbook-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gitbook/authentication/gitbook-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gitbook-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gitbookio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gitbook
- group: company
  title: GitBook
  type: Website
  url: https://www.gitbook.com/
- group: commercial
  title: GitBook – Pricing
  type: Pricing
  url: https://www.gitbook.com/pricing
- group: company
  title: GitBook – Blog
  type: Blog
  url: https://www.gitbook.com/blog
- group: docs
  title: GitBook guides | Guides | GitBook Documentation
  type: Guide
  url: https://gitbook.com/docs/guides
- group: build
  title: ''
  type: Integrations
  url: https://www.gitbook.com/integrations
- group: start
  title: ''
  type: SignUp
  url: https://app.gitbook.com/join
- group: start
  title: ''
  type: GettingStarted
  url: https://gitbook.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://gitbook.com/docs/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://www.gitbookstatus.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gitbook.com/docs/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gitbook.com/docs/policies/privacy-and-security/statement
- group: docs
  title: ''
  type: APIReference
  url: https://gitbook.com/docs/developers
- group: build
  title: ''
  type: SDK
  url: https://www.npmjs.com/package/@gitbook/api
- group: commercial
  href: https://artifacts.apis.io/gitbook/terms/gitbook-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gitbook-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gitbook/privacy/gitbook-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gitbook-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gitbook/eligibility/gitbook-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gitbook-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gitbook/ai-preferences/gitbook-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gitbook-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gitbook/data-license/gitbook-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gitbook-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gitbookio/gitbook-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gitbookio/docs-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gitbookio/okc-marketplace
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gitbook.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.gitbook.com/.well-known/agent-skills/index.json
created: '2025-01-08'
description: GitBook is a documentation and knowledge platform, positioned as "the knowledge layer for AI", that connects a company's docs, product and users, answers user questions with AI, and identifies gaps in its knowledge. Teams write and publish product and API documentation with docs-as-code support and AI insights built in.
finops:
- has_sources: true
  method: derived
  name: GitBook Finops
  primary_unit: site/month
  service_category: ''
  slug: gitbook-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gitbook.png
json_schemas:
- name: GitBook Change Request
  property_count: 9
  slug: change-request
- name: GitBook Collection
  property_count: 5
  slug: collection
- name: GitBook Docs Site
  property_count: 6
  slug: docs-site
- name: GitBook Organization
  property_count: 5
  slug: organization
- name: GitBook Page
  property_count: 7
  slug: page
- name: GitBook Space
  property_count: 8
  slug: space
- name: GitBook User
  property_count: 5
  slug: user
jsonld:
- class_count: 0
  name: Gitbook Context
  property_count: 7
  slug: gitbook-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.gitbook.com over HTTP.
  name: GitBook MCP Server
  slug: gitbook
modified: '2026-05-19'
name: GitBook
nav: Providers
network: true
overview: 'GitBook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 65 APIs, including Change Request Content API, Change Request Reviewers API, Change Requests API, and 62 more. Tagged areas include Content, Documentation, Experience, Integration, and Platform.


  The GitBook catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  GitBook''s developer surface includes changelog, CLI, support, documentation, authentication, pricing, engineering blog, and 50 more developer resources.'
plans:
- name: GitBook Plans Pricing
  plan_count: 8
  slug: gitbook-plans-pricing
- name: GitBook Price Estimates
  plan_count: 0
  slug: gitbook-price-estimates
random_paper: 31
rate_limits:
- limit_count: 5
  name: GitBook Rate Limits
  slug: gitbook-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: GitBook — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: gitbook-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: GitBook — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: gitbook-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: GitBook API Rules
  rule_count: 18
  severity_counts:
    error: 15
    hint: 0
    info: 2
    warn: 1
  slug: gitbook-rules
scopes:
- name: GitBook Scopes
  scope_count: 29
  slug: gitbook-scopes
  summary_line: 29 scopes · authorizationCode
score:
  band: exemplar
  composite: 72.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.43
      facet: regulatory
      mean: 15.1
      score: 38.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 66.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.11
  coverage:
    artifact_dirs: 49
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 77.7
    contract_governance: 35.6
    contract_quality: 74.5
    developer_ergonomics: 64.5
    discoverability: 66.7
    operational_transparency: 61.9
  previous_composite: 72.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 65
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/gitbook/gitbook-2026-06-20T181833.png
security:
- kind: authentication
  name: GitBook Authentication
  slug: gitbook-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GitBook Domain Security
  slug: gitbook-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: gitbook-collection-management
  slug: gitbook-collection-management
  url: https://artifacts.apis.io/gitbook/skills/gitbook-collection-management.md
- name: gitbook-create-and-list-spaces
  slug: gitbook-create-and-list-spaces
  url: https://artifacts.apis.io/gitbook/skills/gitbook-create-and-list-spaces.md
- name: gitbook-manage-docs-sites
  slug: gitbook-manage-docs-sites
  url: https://artifacts.apis.io/gitbook/skills/gitbook-manage-docs-sites.md
- name: gitbook-openapi-specs-workflow
  slug: gitbook-openapi-specs-workflow
  url: https://artifacts.apis.io/gitbook/skills/gitbook-openapi-specs-workflow.md
slug: gitbook
tags:
- Content
- Documentation
- Experience
- Integration
- Platform
- SDK
- API Documentation
- Developer Portal
website: https://www.gitbook.com/
---
