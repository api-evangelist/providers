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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 6
  name: Clarifymedical Agentic Access
  operation_count: 91
  slug: clarifymedical-agentic-access
  summary_line: 91 operations · 58 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Activities API from Clarifymedical — 1 operation(s) for activities.
  name: Clarifymedical Activities API
  phrasing_intents:
  - id: getActivities
    intent: Read the activity feed for a record
    question: What changed on a person record over time?
  phrasing_ops: 1
  slug: clarifymedical-activities-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Auth API from Clarifymedical — 1 operation(s) for auth.
  name: Clarifymedical Auth API
  phrasing_intents:
  - id: getCliAuthConfig
    intent: Get settings for CLI sign-in
    question: What OAuth 2.0 device flow settings does the command-line client need to sign in?
  phrasing_ops: 1
  slug: clarifymedical-auth-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Campaigns API from Clarifymedical — 1 operation(s) for campaigns.
  name: Clarifymedical Campaigns API
  phrasing_intents:
  - id: getRecipients
    intent: List a campaign's recipients
    question: Who opened or clicked a campaign email?
  phrasing_ops: 1
  slug: clarifymedical-campaigns-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Comments API from Clarifymedical — 2 operation(s) for comments.
  name: Clarifymedical Comments API
  phrasing_intents:
  - id: createComment
    intent: Comment on a record
    question: How do I comment on a person or deal record?
  - id: getComment
    intent: Get a comment
    question: How do I read a comment by its ID?
  - id: updateComment
    intent: Edit a comment's text
    question: How do I edit the text of a comment?
  - id: deleteComment
    intent: Delete a comment
    question: Can I delete a comment I posted?
  phrasing_ops: 4
  slug: clarifymedical-comments-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Invitations API from Clarifymedical — 3 operation(s) for invitations.
  name: Clarifymedical Invitations API
  phrasing_intents:
  - id: getInvitations
    intent: List pending workspace invitations
    question: Who has been invited to my workspace and are they still pending?
  - id: createInvitation
    intent: Invite a user to a workspace
    question: How do I invite someone to join my workspace by email?
  - id: revokeInvitation
    intent: Revoke a pending workspace invitation
    question: Can I cancel a pending invitation so it can't be accepted?
  - id: resendInvitation
    intent: Resend a pending workspace invitation
    question: Can I send the invitation email again to someone who hasn't accepted?
  phrasing_ops: 4
  slug: clarifymedical-invitations-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Layouts API from Clarifymedical — 2 operation(s) for layouts.
  name: Clarifymedical Layouts API
  phrasing_intents:
  - id: getLayoutById
    intent: Get a workspace layout
    question: How do I see the UI structure of a workspace layout?
  - id: updateLayout
    intent: Replace a layout's UI tree
    question: How do I change the navigation or record page regions of a layout?
  - id: resetLayout
    intent: Restore a layout to its defaults
    question: How do I undo my changes to a layout and restore its default tree?
  phrasing_ops: 3
  slug: clarifymedical-layouts-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The ListRows API from Clarifymedical — 1 operation(s) for listrows.
  name: Clarifymedical List Rows API
  phrasing_intents:
  - id: getListRowsCsv
    intent: Download a list of rows as CSV
    question: Can I export a saved list's rows as a CSV file?
  phrasing_ops: 1
  slug: clarifymedical-listrows-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Lists API from Clarifymedical — 5 operation(s) for lists.
  name: Clarifymedical Lists API
  phrasing_intents:
  - id: getLists
    intent: List the lists on an object type
    question: What static and dynamic lists are defined on a person or company object?
  - id: createList
    intent: Create a list on an object type
    question: How do I create a static list of people or deals?
  - id: getList
    intent: Get a list on an object type
    question: What are the details of one list on an object type?
  - id: updateList
    intent: Update a list on an object type
    question: How do I rename or reorder an existing list?
  - id: deleteList
    intent: Delete a list on an object type
    question: How do I permanently delete a list from an object type?
  - id: publishList
    intent: Publish a draft list
    question: How do I make a draft list visible to its audience?
  - id: unpublishList
    intent: Unpublish a published list
    question: How do I hide a published list and turn it back into a draft?
  - id: getWorkspaceLists
    intent: List all lists in a workspace
    question: What lists exist across every object type in my workspace?
  phrasing_ops: 8
  slug: clarifymedical-lists-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The MeetingRecordings API from Clarifymedical — 6 operation(s) for meetingrecordings.
  name: Clarifymedical Meeting Recordings API
  phrasing_intents:
  - id: enableRecording
    intent: Turn on recording for a meeting
    question: How do I get a notetaker bot to join a meeting?
  - id: disableRecording
    intent: Turn off recording for a meeting
    question: How do I stop the notetaker bot from joining a meeting?
  - id: getRecordingArtifacts
    intent: Get signed URLs for a recording's video and transcript
    question: Where do I download the video and transcript of a recording?
  - id: uploadRecordingTranscript
    intent: Upload a transcript to a meeting's recording
    question: How do I add an external transcript so a meeting can be summarized?
  - id: initMediaUpload
    intent: Start an upload for a recording's audio or video file
    question: How do I upload an audio or video file for a meeting recording?
  - id: confirmMediaUpload
    intent: Finalize a recording media upload
    question: How do I mark an uploaded media file as complete?
  - id: uploadTranscript
    intent: Upload a transcript for a meeting
    question: How do I add a transcript to a meeting that was recorded outside Clarify?
  phrasing_ops: 7
  slug: clarifymedical-meetingrecordings-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The ObjectAccess API from Clarifymedical — 2 operation(s) for objectaccess.
  name: Clarifymedical Object Access API
  phrasing_intents:
  - id: getObjectAccess
    intent: List object access delegations
    question: Who has been granted entity-wide access to all meetings or messages in my workspace?
  - id: giveObjectAccess
    intent: Grant entity-wide access to an object type
    question: How do I let another user see every meeting or message in my workspace?
  - id: revokeObjectAccess
    intent: Revoke an object access delegation
    question: How do I take away someone's entity-wide access to meetings or messages?
  phrasing_ops: 3
  slug: clarifymedical-objectaccess-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The RecordAccess API from Clarifymedical — 3 operation(s) for recordaccess.
  name: Clarifymedical Record Access API
  phrasing_intents:
  - id: getGrants
    intent: List who has access to a record
    question: Who currently has access to a deal or company record?
  - id: createGrant
    intent: Share a record with someone
    question: How do I share a deal or company record with a teammate?
  - id: createGrantsBulk
    intent: Share a record with many people at once
    question: Can I share a record with a whole team in one request?
  - id: updateGrant
    intent: Change an existing record access grant
    question: Can I change an existing grant's access level?
  - id: revokeGrant
    intent: Remove someone's access to a record
    question: How do I take away a teammate's access to a record?
  phrasing_ops: 5
  slug: clarifymedical-recordaccess-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The RecordAttachments API from Clarifymedical — 2 operation(s) for recordattachments.
  name: Clarifymedical Record Attachments API
  phrasing_intents:
  - id: listRecordAttachments
    intent: List attachments on a record
    question: What files are attached to a person or deal record?
  - id: addRecordAttachment
    intent: Attach an uploaded file to a record
    question: How do I link a file I already uploaded to a record?
  - id: getSignedUrlForRecordAttachmentUpload
    intent: Get a signed URL to upload a record attachment
    question: How do I upload a file to attach to a record?
  - id: getRecordAttachment
    intent: Get a download URL for a record attachment
    question: How do I download an attachment on a record?
  - id: deleteRecordAttachment
    intent: Delete an attachment from a record
    question: How do I remove a file from a record?
  phrasing_ops: 5
  slug: clarifymedical-recordattachments-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The RecordRelationships API from Clarifymedical — 1 operation(s) for recordrelationships.
  name: Clarifymedical Record Relationships API
  phrasing_intents:
  - id: getRecordRelationships
    intent: List records linked by a relationship
    question: Which deals are linked to a person?
  - id: updateRecordRelationship
    intent: Replace or add linked records
    question: How do I replace the deals linked to a person?
  - id: deleteRecordRelationship
    intent: Unlink related records
    question: How do I unlink a deal from a person without deleting the deal?
  phrasing_ops: 3
  slug: clarifymedical-recordrelationships-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Records API from Clarifymedical — 4 operation(s) for records.
  name: Clarifymedical Records API
  phrasing_intents:
  - id: getRecord
    intent: Get a record
    question: How do I fetch one person record by ID?
  - id: updateRecord
    intent: Update a single record
    question: How do I change just a few fields on one record?
  - id: deleteRecord
    intent: Delete a record
    question: How do I permanently delete one record?
  - id: createRecord
    intent: Create a record of an object type
    question: How do I add a contact or company record to my Clarify workspace?
  - id: updateRecords
    intent: Update several records at once
    question: How do I change the same field on many records in one request?
  - id: deleteRecords
    intent: Delete several records at once
    question: How do I bulk delete a list of records?
  - id: createBulkRecords
    intent: Create several records of an object type
    question: Can I create many people records in one request?
  - id: mergeRecords
    intent: Merge several records into one
    question: How do I combine duplicate people or companies into one record?
  phrasing_ops: 8
  slug: clarifymedical-records-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Resources API from Clarifymedical — 4 operation(s) for resources.
  name: Clarifymedical Resources API
  phrasing_intents:
  - id: getResource
    intent: Get one record
    question: How do I fetch a single person or company record by ID?
  - id: getResources
    intent: List records of an object
    question: How do I list all people or companies in a workspace?
  - id: createResource
    intent: Create a record
    question: How do I add a new person or company to a workspace?
  - id: getDeletedResources
    intent: List recently deleted records
    question: How do I see records that were deleted from a workspace?
  - id: getListResources
    intent: List records in a list
    question: How do I get the people or companies on a specific list?
  phrasing_ops: 5
  slug: clarifymedical-resources-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Schemas API from Clarifymedical — 9 operation(s) for schemas.
  name: Clarifymedical Schemas API
  phrasing_intents:
  - id: getSchemas
    intent: List the object schemas in a workspace
    question: What object types and their JSON Schemas exist in my workspace?
  - id: patchEnumFieldValues
    intent: Add or remove options on enum fields
    question: How do I add a new option to a single-select field?
  - id: createCustomObject
    intent: Create a custom object type
    question: How do I create a new custom object type like Sales Order?
  - id: updateEntitySchema
    intent: Replace an object type's full schema
    question: How do I change the full JSON Schema of an existing object type?
  - id: deleteCustomObject
    intent: Delete a custom object type and its records
    question: How do I delete a custom object type along with all of its records?
  - id: updateSchemaPropertyOrder
    intent: Reorder the fields of an object type
    question: How do I change the display order of fields on an object type?
  - id: updateSchemaPropertyVisibility
    intent: Show or hide object fields on the detail view
    question: How do I hide a field from the record detail view?
  - id: createSchemaProperties
    intent: Add non-relationship fields to an object type
    question: How do I add a new text or number field to an object type?
  phrasing_ops: 11
  slug: clarifymedical-schemas-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Users API from Clarifymedical — 4 operation(s) for users.
  name: Clarifymedical Users API
  phrasing_intents:
  - id: getUsers
    intent: List the users in a workspace
    question: Who are the users in my workspace and what roles do they hold?
  - id: getCurrentUser
    intent: Get the user behind the current token
    question: Which user is my API key authenticated as?
  - id: getUser
    intent: Get one workspace user
    question: When was a particular user last active?
  - id: removeUser
    intent: Remove a user from a workspace
    question: What happens to a user's campaigns and mailboxes when I remove them?
  - id: updateUserRole
    intent: Change a user's role
    question: How do I make a member an admin?
  phrasing_ops: 5
  slug: clarifymedical-users-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Workflows API from Clarifymedical — 2 operation(s) for workflows.
  name: Clarifymedical Workflows API
  phrasing_intents:
  - id: getWorkflow
    intent: Get a workflow's trigger and blocks
    question: What does a particular workflow's automation graph look like?
  - id: updateWorkflow
    intent: Rename, enable or edit a workflow
    question: Can I rename a workflow without recreating it?
  - id: deleteWorkflow
    intent: Delete a workflow
    question: How do I delete a workflow I no longer use?
  - id: getWorkflows
    intent: List a workspace's workflows
    question: Which workflows exist in my workspace?
  - id: createWorkflow
    intent: Create a workflow from a trigger and blocks
    question: How do I create a new workflow from a trigger and blocks?
  phrasing_ops: 5
  slug: clarifymedical-workflows-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Workspaces API from Clarifymedical — 2 operation(s) for workspaces.
  name: Clarifymedical Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List my workspaces
    question: Which workspaces do I belong to?
  - id: createWorkspace
    intent: Create a workspace
    question: How do I create a new workspace?
  - id: getWorkspace
    intent: Get a workspace
    question: What is the WorkOS organization ID behind a workspace?
  - id: updateWorkspace
    intent: Rename a workspace
    question: Can I change a workspace's display name?
  phrasing_ops: 4
  slug: clarifymedical-workspaces-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The WorkspaceSettings API from Clarifymedical — 2 operation(s) for workspacesettings.
  name: Clarifymedical Workspace Settings API
  phrasing_intents:
  - id: readAllWorkspaceSettings
    intent: List all workspace settings
    question: What settings does my Clarify workspace have, with defaults applied?
  - id: writeWorkspaceSetting
    intent: Set a workspace setting
    question: How do I change a setting in my Clarify workspace?
  - id: deleteWorkspaceSetting
    intent: Reset a workspace setting to default
    question: How do I reset a workspace setting so it uses the default again?
  - id: readWorkspaceSettings
    intent: Get one workspace setting
    question: What is the current value of a single workspace setting?
  phrasing_ops: 4
  slug: clarifymedical-workspacesettings-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The API Keys API from Clarifymedical — 2 operation(s) for api keys.
  name: Clarifymedical API Keys API
  phrasing_intents:
  - id: getApiKeys
    intent: List API keys in a workspace
    question: Which API keys have been issued in my workspace?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for my workspace?
  - id: deleteApiKey
    intent: Revoke an API key
    question: How do I revoke an API key so it stops working?
  phrasing_ops: 3
  slug: clarifymedical-api-keys-api
artifact_total: 94
common:
- group: other
  href: https://artifacts.apis.io/clarifymedical/capabilities/clarifymedical-capability-edges.yml
  title: Clarifymedical Business Capability Map
  type: CapabilityMap
  url: capabilities/clarifymedical-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clarifymedical/agentic-access/clarifymedical-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clarifymedical-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/clarifymedical/plans/clarifymedical-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clarifymedical-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clarifymedical/rules/clarifymedical-rules.yml
  title: ''
  type: Spectral
  url: rules/clarifymedical-rules.yml
- group: design
  href: https://artifacts.apis.io/clarifymedical/json-ld/clarifymedical-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clarifymedical-context.jsonld
- group: design
  href: https://artifacts.apis.io/clarifymedical/vocabulary/clarifymedical-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clarifymedical-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clarifymedical/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clarifymedical/data-model/clarifymedical-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clarifymedical-data-model.yml
- group: operate
  href: https://artifacts.apis.io/clarifymedical/changelog/clarifymedical-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clarifymedical-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.clarify.ai/
- group: auth
  href: https://artifacts.apis.io/clarifymedical/authentication/clarifymedical-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clarifymedical-authentication.yml
- group: design
  href: https://artifacts.apis.io/clarifymedical/errors/clarifymedical-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clarifymedical-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clarifymedical/conformance/clarifymedical-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clarifymedical-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clarifymedical/llms/clarifymedical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clarifymedical-llms.txt
- group: auth
  href: https://artifacts.apis.io/clarifymedical/well-known/clarifymedical-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clarifymedical-www-security.txt
- group: auth
  href: https://artifacts.apis.io/clarifymedical/well-known/clarifymedical-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clarifymedical-status-security.txt
- group: auth
  href: https://artifacts.apis.io/clarifymedical/well-known/clarifymedical-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clarifymedical-security.txt
- group: auth
  href: https://artifacts.apis.io/clarifymedical/well-known/clarifymedical-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clarifymedical-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/clarifymedical/well-known/clarifymedical-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clarifymedical-well-known.yml
- group: other
  href: https://artifacts.apis.io/clarifymedical/hosts/clarifymedical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clarifymedical-hosts.yml
- group: other
  href: https://artifacts.apis.io/clarifymedical/vendors/clarifymedical-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clarifymedical-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.clarify.ai/integrations/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clarify.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://www.clarify.ai/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clarify.ai
- group: start
  title: ''
  type: SignUp
  url: https://auth1.clarify.ai/sign-up
- group: auth
  title: ''
  type: Security
  url: https://www.clarify.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clarify.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clarify.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clarifyhq
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.clarify.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.clarify.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.clarify.ai/docs/getting-started/authentication
- group: docs
  title: ''
  type: Documentation
  url: https://developer.clarify.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://www.clarify.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/clarifymedical/security/clarifymedical-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clarifymedical-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clarifymedical/security/clarifymedical-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clarifymedical-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clarifymedical/security/clarifymedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clarifymedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clarify.ai
- group: commercial
  href: https://artifacts.apis.io/clarifymedical/terms/clarifymedical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clarifymedical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clarifymedical/eligibility/clarifymedical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clarifymedical-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clarifymedical/ai-preferences/clarifymedical-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clarifymedical-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clarifymedical/data-license/clarifymedical-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clarifymedical-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://clarify.ai/openapi.json
  - status: 401
    url: https://api.clarify.ai/mcp
  - status: 200
    url: https://clarify.ai
  reason: partner-login
  state: gated
created: '2026-10-08'
description: Clarifymedical is a healthcare data analytics company that provides APIs for patient activation, growth intelligence, and health system orchestration. It offers services such as Meridian and Arrival to help health systems understand and improve care delivery, leveraging comprehensive health economics data. The company focuses on integrating patient data, provider contracts, and network analytics to drive better health outcomes and operational efficiency.
finops:
- has_sources: true
  method: derived
  name: Clarifymedical Finops
  primary_unit: subscription
  service_category: ''
  slug: clarifymedical-finops
  template: false
image: https://cdn.sanity.io/images/aa2wo756/production/0407fea58502918f464731d985ee3dec3a0007cc-1200x630.jpg?w=1200&h=630&auto=format
json_schemas:
- name: AddFileToRecordDto
  property_count: 3
  slug: clarifymedical-add-file-to-record-dto
- name: CliAuthConfigResponseDto
  property_count: 3
  slug: clarifymedical-cli-auth-config-response-dto
- name: CommentRow
  property_count: 8
  slug: clarifymedical-comment-row
- name: CreateApiKeysRequestDto
  property_count: 1
  slug: clarifymedical-create-api-keys-request-dto
- name: CreateApiKeysResponseDto
  property_count: 1
  slug: clarifymedical-create-api-keys-response-dto
- name: CreateBulkObjectRecordAccessRequestDto
  property_count: 1
  slug: clarifymedical-create-bulk-object-record-access-request-dto
- name: CreateBulkRecordDto
  property_count: 2
  slug: clarifymedical-create-bulk-record-dto
- name: CreateBulkRecordResponse
  property_count: 3
  slug: clarifymedical-create-bulk-record-response
- name: CreateCommentDto
  property_count: 5
  slug: clarifymedical-create-comment-dto
- name: CreateInvitationDto
  property_count: 1
  slug: clarifymedical-create-invitation-dto
- name: CreateInvitationResponse
  property_count: 1
  slug: clarifymedical-create-invitation-response
- name: CreateListDto
  property_count: 9
  slug: clarifymedical-create-list-dto
- name: CreateObjectAccessRequestDto
  property_count: 1
  slug: clarifymedical-create-object-access-request-dto
- name: CreateObjectRecordAccessRequestDto
  property_count: 1
  slug: clarifymedical-create-object-record-access-request-dto
- name: CreateRecordDto
  property_count: 2
  slug: clarifymedical-create-record-dto
- name: CreateRecordFileDto
  property_count: 1
  slug: clarifymedical-create-record-file-dto
- name: CreateRelationshipDto
  property_count: 1
  slug: clarifymedical-create-relationship-dto
- name: CreateResourceDto
  property_count: 1
  slug: clarifymedical-create-resource-dto
- name: CreateWorkspaceRequestDto
  property_count: 1
  slug: clarifymedical-create-workspace-request-dto
- name: CreateWorkspaceResponseDto
  property_count: 2
  slug: clarifymedical-create-workspace-response-dto
- name: GetRecordAttachmentResponse
  property_count: 1
  slug: clarifymedical-get-record-attachment-response
- name: GetRecordAttachmentsListResponse
  property_count: 3
  slug: clarifymedical-get-record-attachments-list-response
- name: GetSignedUrlForRecordAttachmentUploadResponse
  property_count: 1
  slug: clarifymedical-get-signed-url-for-record-attachment-upload-response
- name: InitRecordingMediaDto
  property_count: 3
  slug: clarifymedical-init-recording-media-dto
- name: InitRecordingMediaResponse
  property_count: 1
  slug: clarifymedical-init-recording-media-response
- name: InvitationsResponse
  property_count: 3
  slug: clarifymedical-invitations-response
- name: ListOfActivitiesResponse
  property_count: 3
  slug: clarifymedical-list-of-activities-response
- name: ListOfApiKeysResponseDto
  property_count: 3
  slug: clarifymedical-list-of-api-keys-response-dto
- name: ListOfCampaignRecipientsResponse
  property_count: 3
  slug: clarifymedical-list-of-campaign-recipients-response
- name: ListOfListsResponse
  property_count: 3
  slug: clarifymedical-list-of-lists-response
- name: ListOfRecordsResponse
  property_count: 3
  slug: clarifymedical-list-of-records-response
- name: ListOfRowsRequestDto
  property_count: 2
  slug: clarifymedical-list-of-rows-request-dto
- name: ListOfUsersResponse
  property_count: 3
  slug: clarifymedical-list-of-users-response
- name: ListOfWorkflowsResponse
  property_count: 3
  slug: clarifymedical-list-of-workflows-response
- name: ListOfWorkspacesResponseDto
  property_count: 3
  slug: clarifymedical-list-of-workspaces-response-dto
- name: ListResponse
  property_count: 1
  slug: clarifymedical-list-response
- name: ObjectAccessListResponse
  property_count: 1
  slug: clarifymedical-object-access-list-response
- name: ObjectAccessResponse
  property_count: 1
  slug: clarifymedical-object-access-response
- name: ObjectRecordAccessListResponse
  property_count: 2
  slug: clarifymedical-object-record-access-list-response
- name: ObjectRecordAccessResponse
  property_count: 1
  slug: clarifymedical-object-record-access-response
- name: PublicUserResponse
  property_count: 1
  slug: clarifymedical-public-user-response
- name: RecordResponse
  property_count: 1
  slug: clarifymedical-record-response
- name: RecordingArtifactResponse
  property_count: 1
  slug: clarifymedical-recording-artifact-response
- name: ResourceResponse
  property_count: 3
  slug: clarifymedical-resource-response
- name: ResourcesResponse
  property_count: 3
  slug: clarifymedical-resources-response
- name: UpdateCommentDto
  property_count: 1
  slug: clarifymedical-update-comment-dto
- name: UpdateLayoutBodyDto
  property_count: 2
  slug: clarifymedical-update-layout-body-dto
- name: UpdateListDto
  property_count: 7
  slug: clarifymedical-update-list-dto
- name: UpdateObjectRecordAccessRequestDto
  property_count: 1
  slug: clarifymedical-update-object-record-access-request-dto
- name: UpdateRecordDto
  property_count: 2
  slug: clarifymedical-update-record-dto
- name: UpdateRecordsDto
  property_count: 2
  slug: clarifymedical-update-records-dto
- name: UpdateRelationshipDto
  property_count: 1
  slug: clarifymedical-update-relationship-dto
- name: UpdateUserRoleDto
  property_count: 1
  slug: clarifymedical-update-user-role-dto
- name: UpdateWorkspaceRequestDto
  property_count: 1
  slug: clarifymedical-update-workspace-request-dto
- name: UploadRecordingTranscriptDto
  property_count: 2
  slug: clarifymedical-upload-recording-transcript-dto
- name: UploadTranscriptDto
  property_count: 1
  slug: clarifymedical-upload-transcript-dto
- name: WorkflowResponse
  property_count: 1
  slug: clarifymedical-workflow-response
- name: WorkspaceResponseDto
  property_count: 1
  slug: clarifymedical-workspace-response-dto
- name: WorkspaceSettingsDto
  property_count: 46
  slug: clarifymedical-workspace-settings-dto
jsonld:
- class_count: 77
  name: Clarifymedical Context
  property_count: 88
  slug: clarifymedical-context
layout: provider
modified: '2026-10-08'
name: Clarifymedical
nav: Providers
network: true
overview: 'Clarifymedical publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Activities API, Auth API, Campaigns API, and 18 more. Tagged areas include Company, Healthcare, Data Analytics, and Health Tech.


  The Clarifymedical catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clarifymedical''s developer surface includes changelog, authentication, support, signup flow, pricing, engineering blog, getting-started guide, and 36 more developer resources.'
plans:
- name: Clarifymedical Plans Pricing
  plan_count: 4
  slug: clarifymedical-plans-pricing
- name: Clarifymedical Price Estimates
  plan_count: 0
  slug: clarifymedical-price-estimates
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Clarifymedical API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 2
  slug: clarifymedical-rules
score:
  band: strong
  composite: 66.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 12.1
      score: 28.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 60.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.4
  coverage:
    artifact_dirs: 36
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 22.0
    contract_quality: 64.5
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 66.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/clarifymedical/clarifymedical-2026-11-03T124313.png
security:
- kind: authentication
  name: Clarifymedical Authentication
  slug: clarifymedical-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Clarifymedical Domain Security
  slug: clarifymedical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clarifymedical Vulnerability Disclosure
  slug: clarifymedical-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Clarifymedical Trust Center
  slug: clarifymedical-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: clarifymedical-create-custom-object-with-fields
  slug: clarifymedical-create-custom-object-with-fields
  url: https://artifacts.apis.io/clarifymedical/skills/clarifymedical-create-custom-object-with-fields.md
- name: clarifymedical-get-resource
  slug: clarifymedical-get-resource
  url: https://artifacts.apis.io/clarifymedical/skills/clarifymedical-get-resource.md
- name: clarifymedical-grant-record-access
  slug: clarifymedical-grant-record-access
  url: https://artifacts.apis.io/clarifymedical/skills/clarifymedical-grant-record-access.md
- name: clarifymedical-records-create-and-retrieve
  slug: clarifymedical-records-create-and-retrieve
  url: https://artifacts.apis.io/clarifymedical/skills/clarifymedical-records-create-and-retrieve.md
slug: clarifymedical
tags:
- Company
- Healthcare
- Data Analytics
- Health Tech
website: https://clarify.ai
---
