---
access_model:
  confidence: high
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
  - rate-limits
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
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 6
  name: Clarify Agentic Access
  operation_count: 85
  slug: clarify-agentic-access
  summary_line: 85 operations · 56 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Activities API from Clarify — 1 operation(s) for activities.
  name: Clarify Activities API
  phrasing_intents:
  - id: getActivities
    intent: List a record's activity feed
    question: What changed on a person record over time?
  phrasing_ops: 1
  slug: clarify-activities-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Campaigns API from Clarify — 1 operation(s) for campaigns.
  name: Clarify Campaigns API
  phrasing_intents:
  - id: getRecipients
    intent: List a campaign's recipients
    question: Who opened or clicked a campaign's emails?
  phrasing_ops: 1
  slug: clarify-campaigns-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Comments API from Clarify — 2 operation(s) for comments.
  name: Clarify Comments API
  phrasing_intents:
  - id: createComment
    intent: Comment on a record
    question: How do I leave a comment on a deal or task?
  - id: getComment
    intent: Get a comment
    question: What does a specific comment say?
  - id: updateComment
    intent: Edit a comment
    question: Can I edit a comment I already posted?
  - id: deleteComment
    intent: Delete a comment
    question: How do I delete a comment I posted?
  phrasing_ops: 4
  slug: clarify-comments-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Invitations API from Clarify — 3 operation(s) for invitations.
  name: Clarify Invitations API
  phrasing_intents:
  - id: getInvitations
    intent: List pending workspace invitations
    question: Who has been invited to my workspace and what state are their invitations in?
  - id: createInvitation
    intent: Invite a user to a workspace
    question: How do I invite someone to join my workspace by email?
  - id: revokeInvitation
    intent: Revoke a pending workspace invitation
    question: Can I cancel an invitation someone hasn't accepted yet?
  - id: resendInvitation
    intent: Resend a pending workspace invitation
    question: Can I send an invitation email again to someone who hasn't accepted?
  phrasing_ops: 4
  slug: clarify-invitations-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Layouts API from Clarify — 2 operation(s) for layouts.
  name: Clarify Layouts API
  phrasing_intents:
  - id: getLayoutById
    intent: Get a workspace layout
    question: How do I see the UI structure of a workspace layout?
  - id: updateLayout
    intent: Update a workspace layout
    question: How do I change the navigation or record page regions of a layout?
  - id: resetLayout
    intent: Reset a layout to defaults
    question: How do I restore a layout to its default UI structure?
  phrasing_ops: 3
  slug: clarify-layouts-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The ListRows API from Clarify — 1 operation(s) for listrows.
  name: Clarify List Rows API
  phrasing_intents:
  - id: getListRowsCsv
    intent: Export a list's rows as CSV
    question: How do I download the rows of a Clarify list as a CSV file?
  phrasing_ops: 1
  slug: clarify-listrows-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Lists API from Clarify — 5 operation(s) for lists.
  name: Clarify Lists API
  phrasing_intents:
  - id: getLists
    intent: List the lists on an object type
    question: What lists are defined on a person object?
  - id: createList
    intent: Create a list on an object type
    question: How do I create a new list of people?
  - id: getList
    intent: Get a list on an object type
    question: How do I look up one list on an object type?
  - id: updateList
    intent: Update a list on an object type
    question: How do I change the SQL query of a dynamic list?
  - id: deleteList
    intent: Delete a list on an object type
    question: How do I permanently delete a list?
  - id: publishList
    intent: Publish a draft list
    question: How do I make a draft list visible to its audience?
  - id: unpublishList
    intent: Unpublish a published list
    question: How do I hide a published list and turn it back into a draft?
  - id: getWorkspaceLists
    intent: List all lists in a workspace
    question: Which lists exist across every object type in my workspace?
  phrasing_ops: 8
  slug: clarify-lists-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The MeetingRecordings API from Clarify — 6 operation(s) for meetingrecordings.
  name: Clarify Meeting Recordings API
  phrasing_intents:
  - id: enableRecording
    intent: Start a notetaker bot recording
    question: How do I turn on recording for a meeting so a notetaker bot joins?
  - id: disableRecording
    intent: Stop recording for a meeting
    question: How do I stop the notetaker bot from joining a meeting?
  - id: getRecordingArtifacts
    intent: Get signed URLs for a recording
    question: Where do I get download links for a recording's video and transcript?
  - id: uploadRecordingTranscript
    intent: Upload a transcript to a meeting
    question: How do I summarize a meeting recorded outside Clarify?
  - id: initMediaUpload
    intent: Start a media upload for a recording
    question: How do I upload an audio or video file for a meeting recording?
  - id: confirmMediaUpload
    intent: Finalize a media upload
    question: How do I finish a media upload after submitting the file?
  - id: uploadTranscript
    intent: Record a meeting from an external transcript
    question: How do I get a meeting outside Clarify summarized and searchable?
  phrasing_ops: 7
  slug: clarify-meetingrecordings-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The ObjectAccess API from Clarify — 2 operation(s) for objectaccess.
  name: Clarify Object Access API
  phrasing_intents:
  - id: getObjectAccess
    intent: List object access delegations
    question: Who has been granted entity-wide access to meetings or messages in my workspace?
  - id: giveObjectAccess
    intent: Grant entity-wide access to an object type
    question: How do I let another user see every meeting or message in my workspace?
  - id: revokeObjectAccess
    intent: Revoke an object access delegation
    question: How do I take away someone's entity-wide access to meetings or messages?
  phrasing_ops: 3
  slug: clarify-objectaccess-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The RecordAccess API from Clarify — 3 operation(s) for recordaccess.
  name: Clarify Record Access API
  phrasing_intents:
  - id: getGrants
    intent: List who has access to a record
    question: Who has access to a particular deal or company record?
  - id: createGrant
    intent: Share a record with someone
    question: How do I share a deal or company record with a teammate?
  - id: createGrantsBulk
    intent: Share a record with many people at once
    question: Can I share a record with a whole team in one request?
  - id: updateGrant
    intent: Change a record access grant's level
    question: Can I change an existing grant to a different access level?
  - id: revokeGrant
    intent: Revoke someone's access to a record
    question: How do I take away someone's access to a record?
  phrasing_ops: 5
  slug: clarify-recordaccess-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The RecordAttachments API from Clarify — 2 operation(s) for recordattachments.
  name: Clarify Record Attachments API
  phrasing_intents:
  - id: listRecordAttachments
    intent: List a record's attachments
    question: Which files are attached to a contact record?
  - id: addRecordAttachment
    intent: Attach an uploaded file to a record
    question: How do I attach a file I already uploaded to a contact?
  - id: getSignedUrlForRecordAttachmentUpload
    intent: Get a URL to upload a file to a record
    question: How do I upload a file to a contact record?
  - id: getRecordAttachment
    intent: Get a download URL for a record attachment
    question: How do I download a file attached to a contact?
  - id: deleteRecordAttachment
    intent: Delete a file from a record
    question: How do I remove a file from a contact record?
  phrasing_ops: 5
  slug: clarify-recordattachments-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The RecordRelationships API from Clarify — 1 operation(s) for recordrelationships.
  name: Clarify Record Relationships API
  phrasing_intents:
  - id: getRecordRelationships
    intent: List records linked through a relationship
    question: Which deals are linked to a person?
  - id: updateRecordRelationship
    intent: Replace or add records linked through a relationship
    question: How do I replace the deals linked to a person?
  - id: deleteRecordRelationship
    intent: Unlink related records
    question: How do I unlink a deal from a person without deleting either?
  phrasing_ops: 3
  slug: clarify-recordrelationships-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Records API from Clarify — 4 operation(s) for records.
  name: Clarify Records API
  phrasing_intents:
  - id: getRecord
    intent: Get a record
    question: How do I fetch one person record by ID?
  - id: updateRecord
    intent: Update a record
    question: How do I change just a few fields on one record?
  - id: deleteRecord
    intent: Delete a record
    question: How do I permanently delete one record?
  - id: createRecord
    intent: Create a record
    question: How do I add a person or company to a workspace?
  - id: updateRecords
    intent: Update several records at once
    question: How do I change the same field on many records in one request?
  - id: deleteRecords
    intent: Delete several records at once
    question: How do I bulk delete a list of records?
  - id: createBulkRecords
    intent: Create many records at once
    question: How do I import a batch of people or companies in one request?
  - id: mergeRecords
    intent: Merge duplicate records into one
    question: How do I combine duplicate person records into a single one?
  phrasing_ops: 8
  slug: clarify-records-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Resources API from Clarify — 4 operation(s) for resources.
  name: Clarify Resources API
  phrasing_intents:
  - id: getResource
    intent: Get one record
    question: How do I fetch a single person or company record by ID?
  - id: getResources
    intent: List records of an object type
    question: How do I list all people or companies in a workspace?
  - id: createResource
    intent: Create a record
    question: How do I add a new person or company record to a workspace?
  - id: getDeletedResources
    intent: List recently deleted records
    question: How do I see records that were deleted from a workspace recently?
  - id: getListResources
    intent: List the records in a list
    question: How do I get the people or companies that belong to a specific list?
  phrasing_ops: 5
  slug: clarify-resources-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Schemas API from Clarify — 9 operation(s) for schemas.
  name: Clarify Schemas API
  phrasing_intents:
  - id: getSchemas
    intent: List object schemas in a workspace
    question: What JSON Schema does each object type in my workspace have?
  - id: patchEnumFieldValues
    intent: Add or remove options on enum fields
    question: How do I add a new option to a single-select field?
  - id: createCustomObject
    intent: Create a custom object type
    question: How do I create a custom object type like Sales Order?
  - id: updateEntitySchema
    intent: Replace an object type's schema
    question: How do I change the fields of a built-in object type?
  - id: deleteCustomObject
    intent: Delete a custom object type
    question: How do I delete a custom object type and all its records?
  - id: updateSchemaPropertyOrder
    intent: Reorder an object type's fields
    question: How do I change the display order of fields on an object type?
  - id: updateSchemaPropertyVisibility
    intent: Show or hide fields on an object type
    question: How do I hide a field on an object type's record detail view?
  - id: createSchemaProperties
    intent: Add non-relationship fields to an object type
    question: How do I add a new text or number field to an object type?
  phrasing_ops: 11
  slug: clarify-schemas-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Users API from Clarify — 3 operation(s) for users.
  name: Clarify Users API
  phrasing_intents:
  - id: getUsers
    intent: List the users in a workspace
    question: Who are the users in my workspace and what roles do they hold?
  - id: getUser
    intent: Get one workspace user
    question: When was a particular user last active in my workspace?
  - id: removeUser
    intent: Remove a user from a workspace
    question: What happens to a user's campaigns and mailboxes when I remove them?
  - id: updateUserRole
    intent: Change a user's role
    question: Can I make a member an admin or demote an admin?
  phrasing_ops: 4
  slug: clarify-users-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The Workflows API from Clarify — 2 operation(s) for workflows.
  name: Clarify Workflows API
  phrasing_intents:
  - id: getWorkflow
    intent: Get one workflow
    question: How do I see the trigger and blocks of a single workflow?
  - id: updateWorkflow
    intent: Edit a workflow's trigger or blocks
    question: How do I rename a workflow or change its trigger?
  - id: deleteWorkflow
    intent: Delete a workflow
    question: How do I delete a workflow I no longer use?
  - id: getWorkflows
    intent: List a workspace's workflows
    question: Which workflows are in my workspace?
  - id: createWorkflow
    intent: Create a workflow
    question: How do I create a new workflow from a trigger and blocks?
  phrasing_ops: 5
  slug: clarify-workflows-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The WorkspaceSettings API from Clarify — 2 operation(s) for workspacesettings.
  name: Clarify Workspace Settings API
  phrasing_intents:
  - id: readAllWorkspaceSettings
    intent: List all workspace settings
    question: What settings are configured in my workspace, with defaults applied?
  - id: writeWorkspaceSetting
    intent: Set a workspace setting
    question: How do I change a setting in my workspace?
  - id: deleteWorkspaceSetting
    intent: Reset a workspace setting to default
    question: How do I reset a workspace setting so it uses the default again?
  - id: readWorkspaceSettings
    intent: Get one workspace setting
    question: What is the current value of a single workspace setting?
  phrasing_ops: 4
  slug: clarify-workspacesettings-api
- baseURL: https://api.clarify.ai/v1
  baseurl_source: declared
  description: The API Keys API from Clarify — 2 operation(s) for api keys.
  name: Clarify API Keys API
  phrasing_intents:
  - id: getApiKeys
    intent: List API keys
    question: Which API keys exist in my workspace?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for my workspace?
  - id: deleteApiKey
    intent: Revoke an API key
    question: How do I revoke an API key so it stops working?
  phrasing_ops: 3
  slug: clarify-api-keys-api
artifact_total: 88
common:
- group: other
  href: https://artifacts.apis.io/clarify/capabilities/clarify-capability-edges.yml
  title: Clarify Business Capability Map
  type: CapabilityMap
  url: capabilities/clarify-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/clarify/well-known/clarify-clarify-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clarify-clarify-security.txt
- group: start
  title: ''
  type: SignUp
  url: https://auth1.clarify.ai/sign-up
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.clarify.ai/docs/getting-started/authentication
- group: agent
  href: https://artifacts.apis.io/clarify/agentic-access/clarify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clarify-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/clarify/rate-limits/clarify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clarify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clarify/plans/clarify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clarify-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clarify/rules/clarify-rules.yml
  title: ''
  type: Spectral
  url: rules/clarify-rules.yml
- group: design
  href: https://artifacts.apis.io/clarify/json-ld/clarify-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clarify-context.jsonld
- group: design
  href: https://artifacts.apis.io/clarify/vocabulary/clarify-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clarify-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clarify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clarify/data-model/clarify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clarify-data-model.yml
- group: operate
  href: https://artifacts.apis.io/clarify/changelog/clarify-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clarify-changelog.yml
- group: design
  href: https://artifacts.apis.io/clarify/conventions/clarify-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clarify-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.clarify.ai/
- group: auth
  href: https://artifacts.apis.io/clarify/authentication/clarify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clarify-authentication.yml
- group: design
  href: https://artifacts.apis.io/clarify/errors/clarify-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clarify-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clarify/conformance/clarify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clarify-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clarify/llms/clarify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clarify-llms.txt
- group: auth
  href: https://artifacts.apis.io/clarify/well-known/clarify-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clarify-www-security.txt
- group: auth
  href: https://artifacts.apis.io/clarify/well-known/clarify-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clarify-status-security.txt
- group: auth
  href: https://artifacts.apis.io/clarify/well-known/clarify-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clarify-security.txt
- group: auth
  href: https://artifacts.apis.io/clarify/well-known/clarify-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clarify-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/clarify/well-known/clarify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clarify-well-known.yml
- group: other
  href: https://artifacts.apis.io/clarify/hosts/clarify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clarify-hosts.yml
- group: other
  href: https://artifacts.apis.io/clarify/vendors/clarify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clarify-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.clarify.ai/integrations/webhook
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clarify.ai
- group: auth
  title: ''
  type: Security
  url: https://www.clarify.ai/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clarifyhq
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.clarify.ai/changelog
- group: auth
  href: https://artifacts.apis.io/clarify/security/clarify-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clarify-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clarify/security/clarify-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clarify-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clarify/security/clarify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clarify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clarify.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.clarify.ai
- group: docs
  title: ''
  type: Documentation
  url: https://developer.clarify.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.clarify.ai/docs/api-reference
- group: operate
  title: ''
  type: Support
  url: https://developer.clarify.ai/docs/resources/support
- group: company
  title: ''
  type: Blog
  url: https://blog.clarify.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://clarify.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clarify.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clarify.ai/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/clarifyhq/workspace
- group: commercial
  href: https://artifacts.apis.io/clarify/terms/clarify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clarify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clarify/privacy/clarify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clarify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clarify/eligibility/clarify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clarify-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clarify/ai-preferences/clarify-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clarify-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clarify/data-license/clarify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clarify-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/clarifyhq/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/clarifyhq/agent-plugin
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://clarify.ai/openapi.json
  - status: null
    url: https://www.clarify.ai/openapi.json
  - status: 401
    url: https://api.clarify.ai/mcp
  - status: 200
    url: https://www.clarify.ai
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: partner-login
  state: gated
created: '2026-10-08'
description: Clarify is an AI-native CRM platform that automates sales workflows, integrates with email, calendar, and various tools, and provides a conversational AI assistant to manage contacts, deals, and pipelines. It offers a JSON:API‑compliant API for programmatic access to CRM data, enabling custom integrations, automation, and AI‑driven insights for sales teams.
finops:
- has_sources: true
  method: derived
  name: Clarify Finops
  primary_unit: billed annually
  service_category: ''
  slug: clarify-finops
  template: false
image: https://cdn.sanity.io/images/aa2wo756/production/0407fea58502918f464731d985ee3dec3a0007cc-1200x630.jpg?w=1200&h=630&auto=format
json_schemas:
- name: AddFileToRecordDto
  property_count: 3
  slug: clarify-add-file-to-record-dto
- name: CommentRow
  property_count: 8
  slug: clarify-comment-row
- name: CreateApiKeysRequestDto
  property_count: 1
  slug: clarify-create-api-keys-request-dto
- name: CreateApiKeysResponseDto
  property_count: 1
  slug: clarify-create-api-keys-response-dto
- name: CreateBulkObjectRecordAccessRequestDto
  property_count: 1
  slug: clarify-create-bulk-object-record-access-request-dto
- name: CreateBulkRecordDto
  property_count: 2
  slug: clarify-create-bulk-record-dto
- name: CreateBulkRecordResponse
  property_count: 3
  slug: clarify-create-bulk-record-response
- name: CreateCommentDto
  property_count: 5
  slug: clarify-create-comment-dto
- name: CreateInvitationDto
  property_count: 1
  slug: clarify-create-invitation-dto
- name: CreateInvitationResponse
  property_count: 1
  slug: clarify-create-invitation-response
- name: CreateListDto
  property_count: 9
  slug: clarify-create-list-dto
- name: CreateObjectAccessRequestDto
  property_count: 1
  slug: clarify-create-object-access-request-dto
- name: CreateObjectRecordAccessRequestDto
  property_count: 1
  slug: clarify-create-object-record-access-request-dto
- name: CreateRecordDto
  property_count: 2
  slug: clarify-create-record-dto
- name: CreateRecordFileDto
  property_count: 1
  slug: clarify-create-record-file-dto
- name: CreateRelationshipDto
  property_count: 1
  slug: clarify-create-relationship-dto
- name: CreateResourceDto
  property_count: 1
  slug: clarify-create-resource-dto
- name: GetRecordAttachmentResponse
  property_count: 1
  slug: clarify-get-record-attachment-response
- name: GetRecordAttachmentsListResponse
  property_count: 3
  slug: clarify-get-record-attachments-list-response
- name: GetSignedUrlForRecordAttachmentUploadResponse
  property_count: 1
  slug: clarify-get-signed-url-for-record-attachment-upload-response
- name: InitRecordingMediaDto
  property_count: 3
  slug: clarify-init-recording-media-dto
- name: InitRecordingMediaResponse
  property_count: 1
  slug: clarify-init-recording-media-response
- name: InvitationsResponse
  property_count: 3
  slug: clarify-invitations-response
- name: ListOfActivitiesResponse
  property_count: 3
  slug: clarify-list-of-activities-response
- name: ListOfApiKeysResponseDto
  property_count: 3
  slug: clarify-list-of-api-keys-response-dto
- name: ListOfCampaignRecipientsResponse
  property_count: 3
  slug: clarify-list-of-campaign-recipients-response
- name: ListOfListsResponse
  property_count: 3
  slug: clarify-list-of-lists-response
- name: ListOfRecordsResponse
  property_count: 3
  slug: clarify-list-of-records-response
- name: ListOfRowsRequestDto
  property_count: 2
  slug: clarify-list-of-rows-request-dto
- name: ListOfUsersResponse
  property_count: 3
  slug: clarify-list-of-users-response
- name: ListOfWorkflowsResponse
  property_count: 3
  slug: clarify-list-of-workflows-response
- name: ListResponse
  property_count: 1
  slug: clarify-list-response
- name: ObjectAccessListResponse
  property_count: 1
  slug: clarify-object-access-list-response
- name: ObjectAccessResponse
  property_count: 1
  slug: clarify-object-access-response
- name: ObjectRecordAccessListResponse
  property_count: 2
  slug: clarify-object-record-access-list-response
- name: ObjectRecordAccessResponse
  property_count: 1
  slug: clarify-object-record-access-response
- name: PublicUserResponse
  property_count: 1
  slug: clarify-public-user-response
- name: RecordResponse
  property_count: 1
  slug: clarify-record-response
- name: RecordingArtifactResponse
  property_count: 1
  slug: clarify-recording-artifact-response
- name: ResourceResponse
  property_count: 3
  slug: clarify-resource-response
- name: ResourcesResponse
  property_count: 3
  slug: clarify-resources-response
- name: UpdateCommentDto
  property_count: 1
  slug: clarify-update-comment-dto
- name: UpdateLayoutBodyDto
  property_count: 2
  slug: clarify-update-layout-body-dto
- name: UpdateListDto
  property_count: 7
  slug: clarify-update-list-dto
- name: UpdateObjectRecordAccessRequestDto
  property_count: 1
  slug: clarify-update-object-record-access-request-dto
- name: UpdateRecordDto
  property_count: 2
  slug: clarify-update-record-dto
- name: UpdateRecordsDto
  property_count: 2
  slug: clarify-update-records-dto
- name: UpdateRelationshipDto
  property_count: 1
  slug: clarify-update-relationship-dto
- name: UpdateUserRoleDto
  property_count: 1
  slug: clarify-update-user-role-dto
- name: UploadRecordingTranscriptDto
  property_count: 2
  slug: clarify-upload-recording-transcript-dto
- name: UploadTranscriptDto
  property_count: 1
  slug: clarify-upload-transcript-dto
- name: WorkflowResponse
  property_count: 1
  slug: clarify-workflow-response
- name: WorkspaceSettingsDto
  property_count: 46
  slug: clarify-workspace-settings-dto
jsonld:
- class_count: 71
  name: Clarify Context
  property_count: 85
  slug: clarify-context
layout: provider
modified: '2026-10-08'
name: Clarify
nav: Providers
network: true
overview: 'Clarify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Activities API, Campaigns API, Comments API, and 16 more. Tagged areas include Company, CRM, Artificial Intelligence, Automation, and Sales.


  The Clarify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clarify''s developer surface includes signup flow, getting-started guide, changelog, authentication, documentation, API reference, support, and 44 more developer resources.'
plans:
- name: Clarify Plans Pricing
  plan_count: 4
  slug: clarify-plans-pricing
- name: Clarify Price Estimates
  plan_count: 0
  slug: clarify-price-estimates
random_paper: 26
rate_limits:
- limit_count: 1
  name: Clarify Rate Limits
  slug: clarify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Clarify API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 2
  slug: clarify-rules
score:
  band: exemplar
  composite: 72.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 66.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.86
  coverage:
    artifact_dirs: 37
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 58.7
    discoverability: 83.9
    operational_transparency: 69.0
  previous_composite: 72.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/clarify/clarify-2026-11-03T124303.png
security:
- kind: authentication
  name: Clarify Authentication
  slug: clarify-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Clarify Domain Security
  slug: clarify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clarify Vulnerability Disclosure
  slug: clarify-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Clarify Trust Center
  slug: clarify-trust-center
  summary_line: SOC 2, GDPR
skill_count: 5
skills:
- name: clarify-create-object-with-fields
  slug: clarify-create-object-with-fields
  url: https://artifacts.apis.io/clarify/skills/clarify-create-object-with-fields.md
- name: clarify-create-record
  slug: clarify-create-record
  url: https://artifacts.apis.io/clarify/skills/clarify-create-record.md
- name: clarify-manage-record-access-grants
  slug: clarify-manage-record-access-grants
  url: https://artifacts.apis.io/clarify/skills/clarify-manage-record-access-grants.md
- name: clarify-manage-workflow
  slug: clarify-manage-workflow
  url: https://artifacts.apis.io/clarify/skills/clarify-manage-workflow.md
- name: clarify-record-attachments-management
  slug: clarify-record-attachments-management
  url: https://artifacts.apis.io/clarify/skills/clarify-record-attachments-management.md
slug: clarify
tags:
- Company
- CRM
- Artificial Intelligence
- Automation
- Sales
website: https://www.clarify.ai
---
