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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Airtable Agentic Access
  operation_count: 35
  slug: airtable-agentic-access
  summary_line: 35 operations · 23 acting
api_count: 3
apis:
- baseURL: https://api.airtable.com
  baseurl_source: declared
  description: List and create bases, retrieve base schemas
  name: Airtable Bases API
  phrasing_intents:
  - id: listBases
    intent: List the bases I can access
    question: Which Airtable bases can I access with my API key?
  - id: createBase
    intent: Create a base with tables and fields
    question: How do I create a new base with its first table and fields?
  - id: getBaseSchema
    intent: Get a base's table and field schema
    question: What tables and fields does a base have?
  - id: whoami
    intent: Check my authenticated user and scopes
    question: Which user and scopes does my API key have?
  phrasing_ops: 4
  slug: airtable-bases-api
- baseURL: https://api.airtable.com
  baseurl_source: declared
  description: Manage comments on individual records
  name: Airtable Comments API
  phrasing_intents:
  - id: listComments
    intent: List comments on a record
    question: What comments have been left on a record in Airtable?
  - id: createComment
    intent: Comment on a record
    question: How do I add a comment to a record?
  - id: updateComment
    intent: Edit a comment on a record
    question: How do I edit a comment I already posted on a record?
  - id: deleteComment
    intent: Delete a comment from a record
    question: Can I delete a comment I wrote on a record?
  phrasing_ops: 4
  slug: airtable-comments-api
- baseURL: https://api.airtable.com
  baseurl_source: declared
  description: Create and update field definitions within a table
  name: Airtable Fields API
  phrasing_intents:
  - id: createField
    intent: Create a field in a table
    question: How do I add a new column to a table in Airtable?
  - id: updateField
    intent: Update a field's name or options
    question: How do I rename an existing field?
  phrasing_ops: 2
  slug: airtable-fields-api
- baseURL: https://api.airtable.com
  baseurl_source: declared
  description: Manage user groups within the enterprise
  name: Airtable Groups API
  phrasing_intents:
  - id: listScimGroups
    intent: List SCIM groups
    question: Which groups exist in my Airtable enterprise account?
  - id: createScimGroup
    intent: Create a SCIM group
    question: How do I create a new group for provisioning users?
  - id: getScimGroup
    intent: Get a SCIM group
    question: What members belong to a particular SCIM group?
  - id: replaceScimGroup
    intent: Replace a SCIM group
    question: How do I overwrite a group's members entirely?
  - id: updateScimGroup
    intent: Add or remove members from a SCIM group
    question: How do I add a user to a group without replacing it?
  - id: deleteScimGroup
    intent: Delete a SCIM group
    question: How do I remove a group from my enterprise account?
  phrasing_ops: 6
  slug: airtable-groups-api
- baseURL: https://api.airtable.com
  baseurl_source: declared
  description: Create, read, update, and delete records in a table
  name: Airtable Records API
  phrasing_intents:
  - id: listRecords
    intent: List records in a table
    question: How do I pull all the records from an Airtable table?
  - id: createRecords
    intent: Create records in a table
    question: How do I add new records to an Airtable table?
  - id: getRecord
    intent: Retrieve a record
    question: How do I fetch one record by its ID?
  - id: updateRecord
    intent: Update selected fields of a record
    question: How do I change just some fields of an existing record?
  - id: replaceRecord
    intent: Replace a record's fields
    question: How do I overwrite every field of a record at once?
  - id: deleteRecord
    intent: Delete a record
    question: How do I permanently delete a record from a table?
  phrasing_ops: 6
  slug: airtable-records-api
- baseURL: https://api.airtable.com
  baseurl_source: declared
  description: Create and update table definitions within a base
  name: Airtable Tables API
  phrasing_intents:
  - id: createTable
    intent: Create a table in a base
    question: How do I add a new table to an existing Airtable base?
  - id: updateTable
    intent: Rename or redescribe a table
    question: Can I rename an existing table without touching its fields?
  phrasing_ops: 2
  slug: airtable-tables-api
- baseURL: https://api.airtable.com
  baseurl_source: declared
  description: Manage enterprise users, permissions, and access
  name: Airtable Users API
  phrasing_intents:
  - id: listScimUsers
    intent: List SCIM users
    question: Which users are provisioned in Airtable through SCIM?
  - id: createScimUser
    intent: Provision a SCIM user
    question: How do I add a new user to Airtable through SCIM?
  - id: getScimUser
    intent: Get a SCIM user
    question: What is the status of a provisioned SCIM user?
  - id: replaceScimUser
    intent: Replace a SCIM user
    question: How do I overwrite a SCIM user's profile entirely?
  - id: updateScimUser
    intent: Patch a SCIM user
    question: How do I deactivate a provisioned user without deleting them?
  - id: deleteScimUser
    intent: Delete a SCIM user
    question: How do I remove a user from my Airtable enterprise?
  phrasing_ops: 6
  slug: airtable-users-api
- baseURL: https://api.airtable.com
  baseurl_source: declared
  description: Subscribe to real-time change notifications on bases
  name: Airtable Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks on a base
    question: Which webhooks are registered on my Airtable base?
  - id: createWebhook
    intent: Subscribe a URL to base changes
    question: How do I get notified when records change in my base?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: Can I stop a webhook from sending notifications?
  - id: refreshWebhook
    intent: Extend a webhook's expiration
    question: How do I keep an existing webhook active?
  - id: listWebhookPayloads
    intent: List payloads a webhook has generated
    question: What payloads has a webhook already generated?
  phrasing_ops: 5
  slug: airtable-webhooks-api
arazzos:
- description: Add a new table to an existing base and then add a field to that table.
  name: Airtable Add a Table with Fields
  slug: airtable-add-table-with-fields-workflow
- description: Find records matching a staleness formula and delete them.
  name: Airtable Archive Stale Records
  slug: airtable-archive-stale-records-workflow
- description: Enumerate accessible bases and inspect the schema of one of them.
  name: Airtable Audit Base Schemas
  slug: airtable-audit-base-schemas-workflow
- description: Create a batch of records in a table and verify the import landed.
  name: Airtable Bulk Import Records
  slug: airtable-bulk-import-records-workflow
- description: Confirm a record exists, then add a comment to it.
  name: Airtable Comment on Record
  slug: airtable-comment-on-record-workflow
- description: Discover a webhook and drain its payloads using cursor pagination.
  name: Airtable Consume Webhook Payloads
  slug: airtable-consume-webhook-payloads-workflow
- description: Find a SCIM user by username and then delete the resource.
  name: Airtable Deprovision a SCIM User
  slug: airtable-deprovision-scim-user-workflow
- description: Find records missing data and patch the empty fields.
  name: Airtable Enrich Records
  slug: airtable-enrich-records-workflow
- description: Rename a table and update one of its fields within an existing base.
  name: Airtable Evolve a Table Schema
  slug: airtable-evolve-table-schema-workflow
- description: Request an audit log export, poll until it is ready, then read the events.
  name: Airtable Export Audit Logs
  slug: airtable-export-audit-logs-workflow
- description: List a record's comments, edit one, then delete one.
  name: Airtable Manage Comment Thread
  slug: airtable-manage-comment-thread-workflow
- description: List a base's share links, then enable or disable a specific share.
  name: Airtable Manage Share Links
  slug: airtable-manage-share-links-workflow
- description: Page through every record in a table using the offset cursor.
  name: Airtable Paginate All Records
  slug: airtable-paginate-all-records-workflow
- description: Create a new base with its initial tables and read back the resulting schema.
  name: Airtable Provision a Base
  slug: airtable-provision-base-workflow
- description: Create a SCIM 2.0 user and read it back by its resource id.
  name: Airtable Provision a SCIM User
  slug: airtable-provision-scim-user-workflow
- description: Create a webhook on a base and confirm it was registered.
  name: Airtable Provision a Webhook
  slug: airtable-provision-webhook-workflow
- description: Create a new enterprise workspace and read back its collaborators.
  name: Airtable Provision a Workspace
  slug: airtable-provision-workspace-workflow
- description: Find a webhook on a base and extend its expiration time.
  name: Airtable Refresh a Webhook
  slug: airtable-refresh-webhook-workflow
- description: Find a webhook on a base and delete it.
  name: Airtable Teardown a Webhook
  slug: airtable-teardown-webhook-workflow
- description: Find a record by a key field and update it if it exists, otherwise create it.
  name: Airtable Upsert a Record
  slug: airtable-upsert-record-workflow
- description: Confirm the token's identity and scopes, then list the bases it can reach.
  name: Airtable Verify Token Access
  slug: airtable-verify-token-access-workflow
artifact_total: 170
asyncapis:
- description: The Airtable Webhooks API delivers lightweight change notifications to a subscriber's notification URL whenever data within a base or table changes. Airtable sends a small "ping" via HTTP POST identif
  name: Airtable Webhooks API
  slug: airtable-webhooks-asyncapi
collections:
- collection_type: postman
  name: Airtable API
  slug: postman-airtable-airtable-api
- collection_type: postman
  name: Airtable Audit Logs API
  slug: postman-airtable-audit-logs-api
- collection_type: postman
  name: Airtable Enterprise API
  slug: postman-airtable-enterprise-api
- collection_type: postman
  name: Airtable Metadata API
  slug: postman-airtable-metadata-api
- collection_type: postman
  name: Airtable SCIM API
  slug: postman-airtable-scim-api
- collection_type: postman
  name: Airtable Shares API
  slug: postman-airtable-shares-api
- collection_type: open
  name: Airtable API
  slug: open-airtable-airtable-api
- collection_type: open
  name: Airtable Audit Logs API
  slug: open-airtable-audit-logs-api
- collection_type: open
  name: Airtable Audit Logs Bases API
  slug: open-airtable-bases-api
- collection_type: open
  name: Airtable Audit Logs Comments API
  slug: open-airtable-comments-api
- collection_type: open
  name: Airtable Audit Logs Enterprise API
  slug: open-airtable-enterprise-api
- collection_type: open
  name: Airtable Audit Logs Fields API
  slug: open-airtable-fields-api
- collection_type: open
  name: Airtable Audit Logs Groups API
  slug: open-airtable-groups-api
- collection_type: open
  name: Airtable Metadata API
  slug: open-airtable-metadata-api
- collection_type: open
  name: Airtable Audit Logs Records API
  slug: open-airtable-records-api
- collection_type: open
  name: Airtable SCIM API
  slug: open-airtable-scim-api
- collection_type: open
  name: Airtable Audit Logs Shares API
  slug: open-airtable-shares-api
- collection_type: open
  name: Airtable Audit Logs Tables API
  slug: open-airtable-tables-api
- collection_type: open
  name: Airtable Audit Logs Users API
  slug: open-airtable-users-api
- collection_type: open
  name: Airtable Audit Logs Webhooks API
  slug: open-airtable-webhooks-api
- collection_type: open
  name: Airtable Audit Logs Workspaces API
  slug: open-airtable-workspaces-api
common:
- group: operate
  href: https://artifacts.apis.io/airtable/rate-limits/airtable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airtable-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/airtable/rules/airtable-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/airtable-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/airtable/rules/airtable-rules.yml
  title: ''
  type: Spectral
  url: rules/airtable-rules.yml
- group: design
  href: https://artifacts.apis.io/airtable/rules/airtable-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/airtable-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/airtable/rules/airtable-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/airtable-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/airtable/vocabulary/airtable-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/airtable-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/airtable/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/airtable/asyncapi/airtable-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/airtable-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/airtable/data-model/airtable-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airtable-data-model.yml
- group: build
  href: https://artifacts.apis.io/airtable/cli/airtable-cli.yml
  title: ''
  type: CLI
  url: cli/airtable-cli.yml
- group: operate
  href: https://artifacts.apis.io/airtable/changelog/airtable-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/airtable-changelog.yml
- group: auth
  href: https://artifacts.apis.io/airtable/scopes/airtable-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/airtable-scopes.yml
- group: design
  href: https://artifacts.apis.io/airtable/errors/airtable-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airtable-problem-types.yml
- group: design
  href: https://artifacts.apis.io/airtable/conformance/airtable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airtable-conformance.yml
- group: other
  href: https://artifacts.apis.io/airtable/overlays/airtable-bases-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airtable-bases-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/airtable/llms/airtable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airtable-llms.txt
- group: agent
  href: https://artifacts.apis.io/airtable/well-known/airtable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airtable-well-known.yml
- group: other
  href: https://artifacts.apis.io/airtable/hosts/airtable-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airtable-hosts.yml
- group: build
  href: https://artifacts.apis.io/airtable/integrations/airtable-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/airtable-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/airtable/vendors/airtable-vendors.yml
  title: ''
  type: Vendors
  url: vendors/airtable-vendors.yml
- group: build
  href: https://artifacts.apis.io/airtable/packages/airtable-packages.yml
  title: ''
  type: Packages
  url: packages/airtable-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.airtable.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.airtable.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://airtable.com/login
- group: commercial
  href: https://artifacts.apis.io/airtable/plans/airtable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airtable-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/airtable/finops/airtable-finops.yml
  title: ''
  type: FinOps
  url: finops/airtable-finops.yml
- group: other
  href: https://artifacts.apis.io/airtable/capabilities/airtable-capability-edges.yml
  title: Airtable Business Capability Map
  type: CapabilityMap
  url: capabilities/airtable-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.airtable.com/
- group: agent
  href: https://artifacts.apis.io/airtable/agentic-access/airtable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/airtable-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/airtable/security/airtable-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/airtable-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/airtable/security/airtable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airtable-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/airtable/authentication/airtable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airtable-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/airtable/overview
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-add-table-with-fields-workflow.yml
  title: Add a Table with Fields
  type: Arazzo
  url: arazzo/airtable-add-table-with-fields-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-archive-stale-records-workflow.yml
  title: Archive Stale Records
  type: Arazzo
  url: arazzo/airtable-archive-stale-records-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-audit-base-schemas-workflow.yml
  title: Audit Enterprise Users
  type: Arazzo
  url: arazzo/airtable-audit-base-schemas-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-bulk-import-records-workflow.yml
  title: Bulk Import Records
  type: Arazzo
  url: arazzo/airtable-bulk-import-records-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-comment-on-record-workflow.yml
  title: Comment on Record
  type: Arazzo
  url: arazzo/airtable-comment-on-record-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-consume-webhook-payloads-workflow.yml
  title: Consume Webhook Payloads
  type: Arazzo
  url: arazzo/airtable-consume-webhook-payloads-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-deprovision-scim-user-workflow.yml
  title: Deprovision a SCIM User
  type: Arazzo
  url: arazzo/airtable-deprovision-scim-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-enrich-records-workflow.yml
  title: Enrich Records
  type: Arazzo
  url: arazzo/airtable-enrich-records-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-evolve-table-schema-workflow.yml
  title: Evolve a Table Schema
  type: Arazzo
  url: arazzo/airtable-evolve-table-schema-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-export-audit-logs-workflow.yml
  title: Export Audit Logs
  type: Arazzo
  url: arazzo/airtable-export-audit-logs-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-manage-comment-thread-workflow.yml
  title: Manage Comment Thread
  type: Arazzo
  url: arazzo/airtable-manage-comment-thread-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-manage-share-links-workflow.yml
  title: Onboard an Enterprise User
  type: Arazzo
  url: arazzo/airtable-manage-share-links-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-paginate-all-records-workflow.yml
  title: Paginate All Records
  type: Arazzo
  url: arazzo/airtable-paginate-all-records-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-provision-base-workflow.yml
  title: Provision a Base
  type: Arazzo
  url: arazzo/airtable-provision-base-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-provision-scim-user-workflow.yml
  title: Provision a SCIM User
  type: Arazzo
  url: arazzo/airtable-provision-scim-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-provision-webhook-workflow.yml
  title: Provision a Webhook
  type: Arazzo
  url: arazzo/airtable-provision-webhook-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-provision-workspace-workflow.yml
  title: Provision a Workspace
  type: Arazzo
  url: arazzo/airtable-provision-workspace-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-refresh-webhook-workflow.yml
  title: Refresh a Webhook
  type: Arazzo
  url: arazzo/airtable-refresh-webhook-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-teardown-webhook-workflow.yml
  title: Teardown a Webhook
  type: Arazzo
  url: arazzo/airtable-teardown-webhook-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-upsert-record-workflow.yml
  title: Upsert a Record
  type: Arazzo
  url: arazzo/airtable-upsert-record-workflow.yml
- group: design
  href: https://artifacts.apis.io/airtable/arazzo/airtable-verify-token-access-workflow.yml
  title: Verify Token Access
  type: Arazzo
  url: arazzo/airtable-verify-token-access-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://airtable.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://airtable.com/developers/web/api/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://www.airtable.com/guides/scale/using-airtable-api
- group: auth
  title: ''
  type: Authentication
  url: https://airtable.com/developers/web/api/oauth-reference
- group: auth
  title: ''
  type: Authentication
  url: https://airtable.com/developers/web/api/scopes
- group: auth
  title: ''
  type: Authentication
  url: https://support.airtable.com/docs/creating-personal-access-tokens
- group: design
  title: ''
  type: ErrorCodes
  url: https://airtable.com/developers/web/api/errors
- group: operate
  title: ''
  type: RateLimits
  url: https://airtable.com/developers/web/api/rate-limits
- group: operate
  title: ''
  type: RateLimits
  url: https://support.airtable.com/docs/managing-api-call-limits-in-airtable
- group: operate
  title: ''
  type: ChangeLog
  url: https://airtable.com/developers/web/api/changelog
- group: other
  title: ''
  type: Policies
  url: https://support.airtable.com/docs/airtable-api-deprecation-guidelines
- group: docs
  title: ''
  type: Documentation
  url: https://airtable.com/developers/web/api/cursor-pagination
- group: docs
  title: ''
  type: Documentation
  url: https://airtable.com/developers/web/api/field-model
- group: docs
  title: ''
  type: Documentation
  url: https://airtable.com/developers/web/api/change-events
- group: company
  title: ''
  type: Blog
  url: https://blog.airtable.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.airtable.com
- group: operate
  title: ''
  type: Support
  url: https://support.airtable.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://airtable.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://airtable.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://airtable.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/airtable
- group: operate
  title: ''
  type: Community
  url: https://community.airtable.com
- group: operate
  title: ''
  type: Forums
  url: https://community.airtable.com/c/developers/55
- group: start
  title: ''
  type: Portal
  url: https://www.airtable.com
- group: start
  title: ''
  type: Portal
  url: https://airtable.com/login
- group: start
  title: ''
  type: Signup
  url: https://airtable.com/signup
- group: company
  title: ''
  type: Newsletter
  url: http://eepurl.com/gVD-df
- group: docs
  title: ''
  type: Documentation
  url: https://airtable.com/developers/extensions
- group: docs
  title: ''
  type: Documentation
  url: https://airtable.com/developers/scripting/api
- group: docs
  title: ''
  type: Documentation
  url: https://support.airtable.com/docs/airtable-enterprise-api
- group: docs
  title: ''
  type: AsyncAPI
  url: https://support.airtable.com/docs/airtable-webhooks-api-overview
- group: docs
  title: ''
  type: Documentation
  url: https://airtable.com/developers/web/guides/webhooks-api
- group: docs
  title: ''
  type: Documentation
  url: https://support.airtable.com/docs/airtable-resources-for-developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.airtable.com/whatsnew
- group: company
  title: ''
  type: Twitter
  url: https://x.com/airtable
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airtable
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@AirtableApp
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/airtable
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Airtable/airtable.js
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/airtable
- group: design
  title: Airtable Spectral Rules
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/airtable/refs/heads/main/rules/airtable-spectral-rules.yml
- group: design
  title: Airtable Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/airtable/refs/heads/main/vocabulary/airtable-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://www.airtable.com/integrations
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/Airtable/airtable-mcp-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/Airtable/skills
- group: other
  href: https://artifacts.apis.io/airtable/ai-catalog/airtable-ai-catalog.yml
  title: ''
  type: AICatalog
  url: ai-catalog/airtable-ai-catalog.yml
- group: commercial
  href: https://artifacts.apis.io/airtable/terms/airtable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airtable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airtable/privacy/airtable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airtable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airtable/eligibility/airtable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/airtable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/airtable/ai-preferences/airtable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/airtable-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/airtable/data-license/airtable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/airtable-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/airtable/gemini-airtable-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/airtable/airtable-mcp-cli
created: '2023-11-21T00:00:00.000Z'
description: Airtable provides a no‑code app‑building platform that enables teams to create AI‑powered workflows, automations, and agents using their data. The service includes databases, interfaces, reporting, and governance tools for enterprises and other organizations seeking to integrate data, tools, and AI without programming.
examples:
- key_count: 9
  name: Airtable Audit Log Event Example
  slug: airtable-audit-log-event-example
- key_count: 4
  name: Airtable Base Example
  slug: airtable-base-example
- key_count: 5
  name: Airtable Comment Example
  slug: airtable-comment-example
- key_count: 5
  name: Airtable Field Example
  slug: airtable-field-example
- key_count: 3
  name: Airtable Record Example
  slug: airtable-record-example
- key_count: 9
  name: Airtable Share Example
  slug: airtable-share-example
- key_count: 6
  name: Airtable Table Example
  slug: airtable-table-example
- key_count: 8
  name: Airtable User Example
  slug: airtable-user-example
- key_count: 5
  name: Airtable View Example
  slug: airtable-view-example
- key_count: 9
  name: Airtable Webhook Example
  slug: airtable-webhook-example
- key_count: 4
  name: Airtable Workspace Example
  slug: airtable-workspace-example
features:
- 'Free plan: small-team building blocks'
- Team at $20/user/mo annual with enhanced capacity
- Business at $45/user/mo with advanced customization
- Enterprise Scale with up to 100M records and unlimited workspaces
- REST API with 5 req/sec per base hard cap
- 10 records per write, 100 per read
- Webhooks for record/cell changes
- Airtable Sync for cross-base data flow
- Interface Designer for custom apps
- Automations with multi-step workflows
- Extensions marketplace for embedded apps
- OAuth 2.0 and personal access tokens
- Metadata API for schema discovery
- Attachments via S3-backed file uploads
- Linked records and lookups across bases
- AI features (Cobuilder, Field AI) on paid plans
finops:
- has_sources: true
  method: derived
  name: Airtable Finops
  primary_unit: user
  service_category: ''
  slug: airtable-finops
  template: false
image: https://www.airtable.com/images/logo.png
integrations:
- description: Connect Airtable to 5000+ apps via Zapier automations.
  name: Zapier
- description: Visual automation builder for complex Airtable workflows.
  name: Make (Integromat)
- description: Send Airtable notifications and updates to Slack channels.
  name: Slack
- description: Sync Airtable data with Salesforce CRM.
  name: Salesforce
- description: Link Airtable records to GitHub issues and pull requests.
  name: GitHub
- description: Enterprise SSO and SCIM provisioning via Okta.
  name: Okta
- description: Import from Google Sheets and sync with Google Drive.
  name: Google Workspace
json_schemas:
- name: Airtable Audit Log Event
  property_count: 9
  slug: airtable-audit-log-event
- name: AuditLogEvent
  property_count: 9
  slug: airtable-auditlogevent
- name: AuditLogEventList
  property_count: 2
  slug: airtable-auditlogeventlist
- name: AuditLogRequest
  property_count: 6
  slug: airtable-auditlogrequest
- name: Airtable Base
  property_count: 4
  slug: airtable-base
- name: BaseList
  property_count: 2
  slug: airtable-baselist
- name: BaseSchema
  property_count: 3
  slug: airtable-baseschema
- name: BaseSummary
  property_count: 3
  slug: airtable-basesummary
- name: Airtable Comment
  property_count: 5
  slug: airtable-comment
- name: CommentList
  property_count: 2
  slug: airtable-commentlist
- name: CreateAuditLogRequestBody
  property_count: 1
  slug: airtable-createauditlogrequestbody
- name: CreateBaseRequest
  property_count: 3
  slug: airtable-createbaserequest
- name: CreateFieldRequest
  property_count: 4
  slug: airtable-createfieldrequest
- name: CreateTableRequest
  property_count: 3
  slug: airtable-createtablerequest
- name: EnterpriseAccount
  property_count: 6
  slug: airtable-enterpriseaccount
- name: EnterpriseUser
  property_count: 8
  slug: airtable-enterpriseuser
- name: Error
  property_count: 1
  slug: airtable-error
- name: Airtable Field
  property_count: 5
  slug: airtable-field
- name: FieldSchema
  property_count: 5
  slug: airtable-fieldschema
- name: FieldValues
  property_count: 0
  slug: airtable-fieldvalues
- name: ManageUsersResponse
  property_count: 1
  slug: airtable-manageusersresponse
- name: Airtable Record
  property_count: 3
  slug: airtable-record
- name: RecordDeleted
  property_count: 2
  slug: airtable-recorddeleted
- name: RecordList
  property_count: 2
  slug: airtable-recordlist
- name: ScimError
  property_count: 4
  slug: airtable-scimerror
- name: ScimGroup
  property_count: 5
  slug: airtable-scimgroup
- name: ScimGroupCreateRequest
  property_count: 3
  slug: airtable-scimgroupcreaterequest
- name: ScimGroupListResponse
  property_count: 5
  slug: airtable-scimgrouplistresponse
- name: ScimMeta
  property_count: 3
  slug: airtable-scimmeta
- name: ScimPatchRequest
  property_count: 2
  slug: airtable-scimpatchrequest
- name: ScimUser
  property_count: 8
  slug: airtable-scimuser
- name: ScimUserCreateRequest
  property_count: 6
  slug: airtable-scimusercreaterequest
- name: ScimUserListResponse
  property_count: 5
  slug: airtable-scimuserlistresponse
- name: Airtable Share
  property_count: 9
  slug: airtable-share
- name: Airtable Table
  property_count: 6
  slug: airtable-table
- name: TableSchema
  property_count: 6
  slug: airtable-tableschema
- name: Airtable User
  property_count: 8
  slug: airtable-user
- name: UserGroup
  property_count: 5
  slug: airtable-usergroup
- name: UserRemoved
  property_count: 3
  slug: airtable-userremoved
- name: Airtable View
  property_count: 5
  slug: airtable-view
- name: ViewSchema
  property_count: 5
  slug: airtable-viewschema
- name: Airtable Webhook
  property_count: 9
  slug: airtable-webhook
- name: WebhookCreateRequest
  property_count: 2
  slug: airtable-webhookcreaterequest
- name: WebhookCreateResponse
  property_count: 3
  slug: airtable-webhookcreateresponse
- name: WebhookPayload
  property_count: 5
  slug: airtable-webhookpayload
- name: WebhookPayloadList
  property_count: 3
  slug: airtable-webhookpayloadlist
- name: WebhookSpecification
  property_count: 1
  slug: airtable-webhookspecification
- name: Airtable Workspace
  property_count: 4
  slug: airtable-workspace
- name: WorkspaceCollaborators
  property_count: 2
  slug: airtable-workspacecollaborators
json_structures:
- name: Airtable Audit Log Event Structure
  property_count: 9
  slug: airtable-audit-log-event-structure
- name: Airtable Base Structure
  property_count: 4
  slug: airtable-base-structure
- name: Airtable Comment Structure
  property_count: 5
  slug: airtable-comment-structure
- name: Airtable Field Structure
  property_count: 5
  slug: airtable-field-structure
- name: Airtable Record Structure
  property_count: 3
  slug: airtable-record-structure
- name: Airtable Share Structure
  property_count: 9
  slug: airtable-share-structure
- name: Airtable Structure
  property_count: 0
  slug: airtable-structure
- name: Airtable Table Structure
  property_count: 6
  slug: airtable-table-structure
- name: Airtable User Structure
  property_count: 8
  slug: airtable-user-structure
- name: Airtable View Structure
  property_count: 5
  slug: airtable-view-structure
- name: Airtable Webhook Structure
  property_count: 9
  slug: airtable-webhook-structure
- name: Airtable Workspace Structure
  property_count: 4
  slug: airtable-workspace-structure
jsonld:
- class_count: 1
  name: Airtable Context
  property_count: 14
  slug: airtable-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.airtable.com over HTTP.
  name: Airtable MCP Server
  slug: airtable
modified: '2026-05-19'
name: Airtable
nav: Providers
network: true
overview: 'Airtable publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Bases API, Comments API, Fields API, and 5 more. Tagged areas include Application, Collaboration, Data, Database, and Low-Code.


  The Airtable catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Airtable''s developer surface includes CLI, changelog, authentication, developer portal, documentation, getting-started guide, engineering blog, and 100 more developer resources.'
plans:
- name: Airtable Plans Pricing
  plan_count: 4
  slug: airtable-plans-pricing
- name: Airtable Price Estimates
  plan_count: 0
  slug: airtable-price-estimates
random_paper: 36
rate_limits:
- limit_count: 2
  name: Airtable Rate Limits
  slug: airtable-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Airtable — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 3
  slug: airtable-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Airtable — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: airtable-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 118
  extends:
  - spectral:oas
  name: Airtable API Rules
  rule_count: 77
  severity_counts:
    error: 69
    hint: 0
    info: 1
    warn: 7
  slug: airtable-rules
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Airtable API Rules
  rule_count: 38
  severity_counts:
    error: 9
    hint: 0
    info: 13
    warn: 16
  slug: airtable-spectral-rules
score:
  band: exemplar
  composite: 75.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 72.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.91
  coverage:
    artifact_dirs: 51
    catalog_earned: 89.0
    catalog_earned_first_party: 20.0
    catalog_gap: 26.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 80.5
    developer_ergonomics: 75.0
    discoverability: 81.7
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 75.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/airtable/airtable-2026-06-20T171430.png
security:
- kind: authentication
  name: Airtable Authentication
  slug: airtable-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Airtable Domain Security
  slug: airtable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Airtable Vulnerability Disclosure
  slug: airtable-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: airtable-cli
  slug: airtable-cli
- name: airtable-filters
  slug: airtable-filters
- name: airtable-overview
  slug: airtable-overview
slug: airtable
tags:
- Application
- Collaboration
- Data
- Database
- Low-Code
- Productivity
- Spreadsheets
use_cases:
- description: Track tasks, milestones, and team assignments in structured databases.
  name: Project Management
- description: Build custom CRM systems for tracking contacts, deals, and pipelines.
  name: CRM
- description: Manage editorial calendars, content assets, and publishing workflows.
  name: Content Management
- description: Track inventory, orders, and supply chain data.
  name: Inventory Management
- description: Coordinate event logistics, attendees, and schedules.
  name: Event Planning
- description: Manage job applicants, employee records, and onboarding processes.
  name: HR & Recruiting
website: https://www.airtable.com/
---
