---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 1
  name: Atomicwork Agentic Access
  operation_count: 152
  slug: atomicwork-agentic-access
  summary_line: 152 operations · 65 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://{tenant}.atomicwork.com/api/v1
  baseurl_source: declared
  description: The assets API from Atomicwork — 7 operation(s) for assets.
  name: Atomicwork Assets API
  phrasing_intents:
  - id: assets_postapi_v1_assets
    intent: Create an asset
    question: How do I add a new asset to my workspace?
  - id: assets_getapi_v1_assets_attributes
    intent: List asset attributes
    question: What attributes can I filter assets by?
  - id: assets_postapi_v1_assets_list
    intent: List assets with filters and sorting
    question: How do I list assets in my workspace filtered by status like in use or retired?
  - id: assets_getapi_v1_assets_users__user_id__list
    intent: List assets assigned to a user
    question: Which assets are assigned to a particular user?
  - id: assets_getapi_v1_assets_types__asset_type_id__form_fields
    intent: Get an asset type's form fields
    question: What form fields does an asset type have?
  - id: assets_getapi_v1_assets__asset_id
    intent: Get an asset's details
    question: How do I view one asset's details?
  - id: assets_putapi_v1_assets__asset_id
    intent: Replace an asset's form fields
    question: How do I fully replace an asset's form fields?
  - id: assets_deleteapi_v1_assets__asset_id
    intent: Delete a knowledge asset
    question: Can I remove a retired knowledge article from a workspace?
  phrasing_ops: 10
  slug: atomicwork-assets-api
- baseURL: https://{tenant}.atomicwork.com/api/v1
  baseurl_source: declared
  description: The businessHourConfig API from Atomicwork — 2 operation(s) for businesshourconfig.
  name: Atomicwork Business Hour Config API
  phrasing_intents:
  - id: businessHourConfig_getapi_v1_workspaces__workspace_id__business_hour_config
    intent: List a workspace's business hour configurations
    question: What business hours are set up for my workspace?
  - id: businessHourConfig_getapi_v1_workspaces__workspace_id__business_hour_config__id
    intent: Get one business hour configuration
    question: How do I read a single business hour config?
  phrasing_ops: 2
  slug: atomicwork-businesshourconfig-api
- baseURL: https://{tenant}.atomicwork.com/api/v1
  baseurl_source: declared
  description: The entities API from Atomicwork — 1 operation(s) for entities.
  name: Atomicwork Entities API
  phrasing_intents:
  - id: entities_getapi_v1_entities__entity_type___display_id__links
    intent: List linked entities with relationship info
    question: Which entities are linked to a change request, and how?
  - id: entities_postapi_v1_entities__entity_type___display_id__links
    intent: Link multiple entities at once
    question: How do I relate several entities to a change request in one call?
  phrasing_ops: 2
  slug: atomicwork-entities-api
- baseURL: https://{tenant}.atomicwork.com/api/v1
  baseurl_source: declared
  description: The forms API from Atomicwork — 5 operation(s) for forms.
  name: Atomicwork Forms API
  phrasing_intents:
  - id: forms_getapi_v1_forms_changes
    intent: Get change fields visible to me
    question: Which fields are visible on a change form for me?
  - id: forms_getapi_v1_forms_requests
    intent: Get request fields visible to me
    question: Which fields are visible on a request form for me?
  - id: forms_getapi_v1_forms_custom_form_template__form_id
    intent: Get a custom form's fields
    question: What fields does a custom form template have?
  - id: forms_getapi_v1_forms__entity_type___reference_key__options
    intent: Get options for a dropdown field
    question: What options are available for a dropdown field on a form?
  - id: forms_getapi_v1_forms__entity_type___reference_key__entities
    intent: Get entity references for a field
    question: Which entities can I pick from a reference field on a form?
  phrasing_ops: 5
  slug: atomicwork-forms-api
- baseURL: https://{tenant}.atomicwork.com/api/v1
  baseurl_source: declared
  description: The problems API from Atomicwork — 4 operation(s) for problems.
  name: Atomicwork Problems API
  phrasing_intents:
  - id: problems_postapi_v1_problems
    intent: Create a problem request
    question: How do I log a new problem request from an email or form?
  - id: problems_getapi_v1_problems__display_id__assessment_form
    intent: Get a problem request's assessment form
    question: What assessment fields does a problem request have?
  - id: problems_postapi_v1_problems__display_id__assessment_form
    intent: Update a problem request's assessment form
    question: How do I fill in the assessment fields on a problem request?
  - id: problems_getapi_v1_problems__display_id__tasks
    intent: List tasks on a problem request
    question: What tasks are attached to a problem request?
  - id: problems_postapi_v1_problems__display_id__tasks
    intent: Add a task to a problem request
    question: How do I add a follow-up task to a problem request?
  - id: problems_getapi_v1_problems__display_id__tasks__task_id
    intent: Get one task on a problem request
    question: What are the details of a single task on a problem request?
  - id: problems_putapi_v1_problems__display_id__tasks__task_id
    intent: Update a problem request task
    question: How do I mark a task on a problem request as done?
  phrasing_ops: 7
  slug: atomicwork-problems-api
- baseURL: https://{tenant}.atomicwork.com/api/v1
  baseurl_source: declared
  description: The requests API from Atomicwork — 19 operation(s) for requests.
  name: Atomicwork Requests API
  phrasing_intents:
  - id: requests_postapi_v1_requests
    intent: Create a service request
    question: How do I create a new service request for an item?
  - id: requests_postapi_v1_requests_bulk_actions__bulk_action_type
    intent: Apply a bulk action to requests
    question: Can I change the assignee or tags on many requests at once?
  - id: requests_postapi_v1_requests_list
    intent: List requests in a workspace
    question: How do I list all requests in a workspace?
  - id: requests_postapi_v1_workspaces__workspace_id__requests_list
    intent: List requests in a workspace
    question: How do I list requests in a specific workspace?
  - id: requests_getapi_v1_requests__requestId
    intent: Get a service request
    question: How do I look up one service request by ID?
  - id: requests_patchapi_v1_requests__requestId
    intent: Patch a request with the older v1 endpoint
    question: Can I change the assignee or agent group on a request with the older v1 patch endpoint?
  - id: requests_postapi_v1_requests__requestId__move
    intent: Move a request to another workspace
    question: How do I move a request to a different workspace?
  - id: requests_putapi_v1_requests__requestId__modify_followers
    intent: Set the followers of a request
    question: How do I replace the followers on a request?
  phrasing_ops: 27
  slug: atomicwork-requests-api
- baseURL: https://{tenant}.atomicwork.com/api/v1
  baseurl_source: declared
  description: The tags API from Atomicwork — 2 operation(s) for tags.
  name: Atomicwork Tags API
  phrasing_intents:
  - id: tags_getapi_v1_tags
    intent: List tag options
    question: What tag options are available in my workspace?
  - id: tags_postapi_v1_tags
    intent: Create a tag option
    question: How do I add a new tag option to a workspace?
  - id: tags_getapi_v1_tags__id
    intent: Get a tag option
    question: What name and color does a specific tag option have?
  - id: tags_putapi_v1_tags__id
    intent: Update a tag option
    question: How do I rename an existing tag option?
  - id: tags_deleteapi_v1_tags__id
    intent: Delete a tag option
    question: How do I remove a tag option from a workspace?
  phrasing_ops: 5
  slug: atomicwork-tags-api
- baseURL: https://{tenant}.atomicwork.com/api/v1
  baseurl_source: declared
  description: The users API from Atomicwork — 10 operation(s) for users.
  name: Atomicwork Users API
  phrasing_intents:
  - id: users_postapi_v1_users_invite
    intent: Invite users to the organization
    question: How do I invite a batch of people to my workspace?
  - id: users_postapi_v1_users_workspaces_invite
    intent: Invite users to a workspace
    question: Can I add invited users to a specific workspace?
  - id: users_getapi_v1_users
    intent: List organization users
    question: Who are the people in my organization?
  - id: users_postapi_v1_users
    intent: Create a user
    question: How do I add a new employee to the organization?
  - id: users_getapi_v1_users_list
    intent: List users with pagination
    question: How do I page through all the users in my organization?
  - id: users_getapi_v1_users__segment_id__list
    intent: List users in a segment
    question: How do I list the users in a particular segment?
  - id: users_getapi_v1_users__user_id
    intent: Get a user
    question: What are the details of one user?
  - id: users_putapi_v1_users__user_id
    intent: Replace a user's profile
    question: How do I overwrite a user's profile with a full record?
  phrasing_ops: 14
  slug: atomicwork-users-api
- baseURL: https://{tenant}.atomicwork.com/api/v1
  baseurl_source: declared
  description: The workflows API from Atomicwork — 14 operation(s) for workflows.
  name: Atomicwork Workflows API
  phrasing_intents:
  - id: workflows_getapi_v1_workspaces__id__request_automations__type
    intent: List request automations of a type
    question: Which approval workflows are defined for a given request type?
  - id: workflows_getapi_v1_workspaces__id__request_automations__type___request_key
    intent: Get a request automation definition
    question: What conditions and actions make up a specific request automation?
  - id: workflows_postapi_v1_workspaces__id__request_automations__request_key__clone
    intent: Clone a request automation
    question: How do I duplicate an existing approval workflow?
  - id: workflows_getapi_v1_workspaces__id__request_automations__type__actions
    intent: List actions available for request automations
    question: Which actions can I choose from for a request automation like a change or service catalog item?
  - id: workflows_getapi_v1_workspaces__id__request_automations__type__query_conditions
    intent: List ad hoc query conditions for request automations
    question: What conditions can I use in ad hoc queries for a request automation?
  - id: workflows_getapi_v1_workspaces__workspaceId__request_automations__request_entity_type__placeholders
    intent: List automation placeholder fields
    question: What placeholders can I use in a request automation?
  - id: workflows_getapi_v1_workspaces__workspaceId__request_automations__request_entity_type__previous_actions_with_output_fields
    intent: List previous actions with output fields
    question: Which earlier actions produce output fields I can reference in a request automation?
  - id: workflows_getapi_v1_workspaces__workspaceId__request_automations__request_entity_type__actions__action_type__output_fields
    intent: Get output fields of an action
    question: What output fields does a given action type return?
  phrasing_ops: 14
  slug: atomicwork-workflows-api
- baseURL: https://{tenant}.atomicwork.com/api/v1
  baseurl_source: declared
  description: The workspaces API from Atomicwork — 3 operation(s) for workspaces.
  name: Atomicwork Workspaces API
  phrasing_intents:
  - id: workspaces_getapi_v1_workspaces
    intent: List workspaces
    question: Which workspaces do I have access to?
  - id: workspaces_getapi_v1_workspaces__id
    intent: Get a workspace
    question: What are the details of one workspace?
  - id: workspaces_getapi_v1_workspaces__id__members
    intent: List members of a workspace
    question: Who are the members of my workspace?
  phrasing_ops: 3
  slug: atomicwork-workspaces-api
- baseURL: https://{tenant}.atomicwork.com/api/v1
  baseurl_source: declared
  description: The assignees API from Atomicwork — 1 operation(s) for assignees.
  name: Atomicwork Assignees API
  phrasing_intents:
  - id: assignees_getapi_v1_assignees
    intent: Search assignee candidates
    question: Who can be assigned to a note in a workspace?
  phrasing_ops: 1
  slug: atomicwork-assignees-api
- baseURL: https://{tenant}.atomicwork.com/api/v1
  baseurl_source: declared
  description: The importJobs API from Atomicwork — 15 operation(s) for importjobs.
  name: Atomicwork Import Jobs API
  phrasing_intents:
  - id: importJobs_getapi_v1_import_jobs
    intent: List import jobs
    question: Which import jobs have I run in Atomicwork?
  - id: importJobs_postapi_v1_import_jobs
    intent: Create an import job and start validation
    question: How do I start validating a CSV file for a bulk import?
  - id: importJobs_getapi_v1_import_jobs_importable_fields
    intent: List fields an import can map to
    question: What fields can I map my CSV columns to when importing contacts?
  - id: importJobs_getapi_v1_import_jobs_sample_template
    intent: Download an import CSV template
    question: Can I download a sample CSV template for importing contacts?
  - id: importJobs_postapi_v1_import_jobs_validate_mapping
    intent: Validate a CSV mapping without uploading
    question: Can I check whether my CSV headers match the import mapping before uploading?
  - id: importJobs_getapi_v1_import_jobs__id
    intent: Get an import job
    question: What status is a particular import job in?
  - id: importJobs_getapi_v1_import_jobs__id__validation
    intent: Check an import job's validation status
    question: Has my uploaded CSV passed validation?
  - id: importJobs_getapi_v1_import_jobs__id__validation_error_file
    intent: Download an import job's validation error file
    question: Where can I download the CSV with rows that failed validation?
  phrasing_ops: 16
  slug: atomicwork-importjobs-api
- baseURL: https://{tenant}.atomicwork.com/api/v1
  baseurl_source: declared
  description: The Access Management API from Atomicwork, for access management.
  name: Atomicwork Access Management API
  phrasing_intents:
  - id: accessManagement_postapi_v1_iga_grants
    intent: Grant an entitlement to a user
    question: How do I give a user direct access to an app without an IGA workflow?
  - id: accessManagement_postapi_v1_iga_grants_list
    intent: Search and list identity grants with filters
    question: Which users have been granted access to a particular app?
  - id: accessManagement_putapi_v1_iga_grants__grant_id
    intent: Update a grant's status or policy
    question: How do I change the policy on an existing grant?
  - id: accessManagement_postapi_v1_iga_grants__grant_id__revoke
    intent: Revoke a grant
    question: How do I revoke a user's access to an app?
  - id: accessManagement_getapi_v1_iga_grants__grant_id__history
    intent: Get a grant's event history
    question: What has happened to a grant over time?
  - id: accessManagement_getapi_v1_iga_apps
    intent: List identity resource apps
    question: Which apps can I grant access to?
  - id: accessManagement_getapi_v1_iga_entitlements
    intent: List entitlements available for granting
    question: What entitlements can I grant to users?
  - id: accessManagement_postapi_v1_iga_entitlements
    intent: Create an entitlement
    question: How do I define a new entitlement for an app?
  phrasing_ops: 9
  slug: atomicwork-access-management-api
- baseURL: https://{tenant}.atomicwork.com/api/v1
  baseurl_source: declared
  description: The Agent Groups API from Atomicwork, for agent groups.
  name: Atomicwork Agent Groups API
  phrasing_intents:
  - id: agentGroups_getapi_v1_workspaces__workspace_id__agent_groups
    intent: List agent groups in a workspace
    question: Which agent groups exist in my workspace?
  - id: agentGroups_getapi_v1_workspaces__workspace_id__agent_groups__agent_group_id__members
    intent: List members of an agent group
    question: Who are the members of a particular agent group?
  - id: agentGroups_postapi_v1_workspaces__workspace_id__agent_groups__agent_group_id__members
    intent: Add members to an agent group
    question: How do I add people to an agent group?
  - id: agentGroups_deleteapi_v1_workspaces__workspace_id__agent_groups__agent_group_id__members__member_id
    intent: Remove a member from an agent group
    question: How do I take someone out of an agent group?
  phrasing_ops: 4
  slug: atomicwork-agent-groups-api
- baseURL: https://{tenant}.atomicwork.com/api/v1
  baseurl_source: declared
  description: The Audit Logs API from Atomicwork, for audit logs.
  name: Atomicwork Audit Logs API
  phrasing_intents:
  - id: auditLogs_getapi_v1_audit_logs
    intent: List audit logs
    question: Who changed what in my workspace over time?
  - id: auditLogs_postapi_v1_audit_logs_list
    intent: Filter audit logs with structured filters
    question: Can I filter audit logs by actor, module or event type?
  phrasing_ops: 2
  slug: atomicwork-audit-logs-api
- baseURL: https://{tenant}.atomicwork.com/api/v1
  baseurl_source: declared
  description: The Change Management API from Atomicwork, for change management.
  name: Atomicwork Change Management API
  phrasing_intents:
  - id: changeManagement_getapi_v1_agent_change_management_change_templates
    intent: List change templates a user can raise
    question: Which change templates can I raise a change from?
  - id: changeManagement_postapi_v1_change_management_changes
    intent: Raise a change from a template
    question: How do I raise a change from a template?
  - id: changeManagement_postapi_v1_change_management_changes_create_with_files
    intent: Raise a change with file uploads
    question: Can I upload files when raising a change?
  - id: changeManagement_getapi_v1_change_management_changes__display_id
    intent: Get a change by display ID
    question: How do I look up a change by its display ID?
  - id: changeManagement_patchapi_v1_change_management_changes__display_id
    intent: Update a change by display ID
    question: Can I edit a change using its display ID instead of its internal ID?
  - id: changeManagement_getapi_v1_change_management_changes__display_id__notes
    intent: List notes on a change
    question: What notes have been added to a change?
  - id: changeManagement_postapi_v1_change_management_changes__display_id__notes
    intent: Add a note to a change
    question: How do I add a note to a change?
  - id: changeManagement_getapi_v1_change_management_changes__display_id__activity_notes
    intent: List change notes and activities
    question: What notes and activities have happened on a change?
  phrasing_ops: 9
  slug: atomicwork-change-management-api
- baseURL: https://{tenant}.atomicwork.com/api/v1
  baseurl_source: declared
  description: The Custom Objects API from Atomicwork, for custom objects.
  name: Atomicwork Custom Objects API
  phrasing_intents:
  - id: customObjects_getapi_v1_custom_objects_view_fields
    intent: Get filter fields for a custom object type
    question: What filter fields are available for a custom object type?
  - id: customObjects_getapi_v1_custom_objects
    intent: List custom objects of a type
    question: How do I list all custom objects of a given type?
  - id: customObjects_postapi_v1_custom_objects
    intent: Create a custom object instance
    question: How do I create a new custom object instance?
  - id: customObjects_postapi_v1_custom_objects__objectTypeId__list
    intent: List custom objects with filters and sorting
    question: Can I filter and sort custom objects in a list view?
  - id: customObjects_getapi_v1_custom_objects__objectTypeId__fields
    intent: Get options for a custom object field
    question: What values can a dropdown or multi-select field on a custom object take?
  - id: customObjects_getapi_v1_custom_objects_by_id__id
    intent: Get a custom object by numeric ID
    question: How do I fetch a custom object when I only have its numeric workspace ID?
  - id: customObjects_putapi_v1_custom_objects_by_id__id
    intent: Replace a custom object's fields
    question: How do I overwrite all fields of a custom object at once?
  - id: customObjects_deleteapi_v1_custom_objects_by_id__id
    intent: Soft delete a custom object
    question: How do I soft delete a custom object?
  phrasing_ops: 11
  slug: atomicwork-custom-objects-api
- baseURL: https://{tenant}.atomicwork.com/api/v1
  baseurl_source: declared
  description: The Service Catalog API from Atomicwork, for service catalog.
  name: Atomicwork Service Catalog API
  phrasing_intents:
  - id: serviceCatalog_getapi_v1_catalogue_items__item_id__fields
    intent: Get the fields of a catalogue item
    question: What fields does a catalogue item expose?
  - id: serviceCatalog_postapi_v1_catalogue_items__item_id__fields_bulk
    intent: Bulk create fields on a catalogue item
    question: How do I add many fields to a catalogue item at once?
  - id: serviceCatalog_getapi_v1_workspaces__workspaceId__catalogue_categories
    intent: List catalogue categories
    question: What catalogue categories exist in my workspace?
  - id: serviceCatalog_postapi_v1_workspaces__workspaceId__catalogue_categories
    intent: Create a catalogue category
    question: How do I create a new catalogue category?
  - id: serviceCatalog_patchapi_v1_workspaces__workspaceId__catalogue_categories__categoryId
    intent: Update a catalogue category
    question: How do I rename or reorder an existing catalogue category?
  - id: serviceCatalog_getapi_v1_workspaces__workspaceId__service_catalog__categoryId__items
    intent: List catalogue items in a category
    question: Which catalogue items belong to a category?
  - id: serviceCatalog_getapi_v1_workspaces__workspaceId__service_catalog__categoryId__items__serviceItemId
    intent: Get one catalogue item
    question: What are the details of a single catalogue item?
  - id: serviceCatalog_getapi_v1_workspaces__workspaceId__catalogue_items
    intent: List catalogue items
    question: Which catalogue items exist in my workspace?
  phrasing_ops: 11
  slug: atomicwork-service-catalog-api
artifact_total: 136
collections:
- collection_type: open
  name: Atomicwork Public accessManagement API
  slug: open-atomicwork-accessmanagement-api
- collection_type: open
  name: Atomicwork Public accessManagement agentGroups API
  slug: open-atomicwork-agentgroups-api
- collection_type: open
  name: Atomicwork Public accessManagement assets API
  slug: open-atomicwork-assets-api
- collection_type: open
  name: Atomicwork Public accessManagement auditLogs API
  slug: open-atomicwork-auditlogs-api
- collection_type: open
  name: Atomicwork Public accessManagement businessHourConfig API
  slug: open-atomicwork-businesshourconfig-api
- collection_type: open
  name: Atomicwork Public accessManagement changeManagement API
  slug: open-atomicwork-changemanagement-api
- collection_type: open
  name: Atomicwork Public accessManagement customObjects API
  slug: open-atomicwork-customobjects-api
- collection_type: open
  name: Atomicwork Public accessManagement entities API
  slug: open-atomicwork-entities-api
- collection_type: open
  name: Atomicwork Public accessManagement forms API
  slug: open-atomicwork-forms-api
- collection_type: open
  name: Atomicwork Public accessManagement problems API
  slug: open-atomicwork-problems-api
- collection_type: open
  name: Atomicwork Public accessManagement requests API
  slug: open-atomicwork-requests-api
- collection_type: open
  name: Atomicwork Public accessManagement serviceCatalog API
  slug: open-atomicwork-servicecatalog-api
- collection_type: open
  name: Atomicwork Public accessManagement tags API
  slug: open-atomicwork-tags-api
- collection_type: open
  name: Atomicwork Public accessManagement users API
  slug: open-atomicwork-users-api
- collection_type: open
  name: Atomicwork Public accessManagement workflows API
  slug: open-atomicwork-workflows-api
- collection_type: open
  name: Atomicwork Public accessManagement workspaces API
  slug: open-atomicwork-workspaces-api
common:
- group: agent
  href: https://artifacts.apis.io/atomicwork/agentic-access/atomicwork-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/atomicwork-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/atomicwork/finops/atomicwork-finops.yml
  title: ''
  type: FinOps
  url: finops/atomicwork-finops.yml
- group: design
  href: https://artifacts.apis.io/atomicwork/rules/atomicwork-rules.yml
  title: ''
  type: Spectral
  url: rules/atomicwork-rules.yml
- group: design
  href: https://artifacts.apis.io/atomicwork/json-ld/atomicwork-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/atomicwork-context.jsonld
- group: design
  href: https://artifacts.apis.io/atomicwork/vocabulary/atomicwork-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/atomicwork-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/atomicwork/mcp/atomicwork-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atomicwork-mcp.yml
- group: other
  href: https://artifacts.apis.io/atomicwork/hosts/atomicwork-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/atomicwork-hosts.yml
- group: build
  href: https://artifacts.apis.io/atomicwork/integrations/atomicwork-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/atomicwork-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/atomicwork/vendors/atomicwork-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/atomicwork-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.atomicwork.com/company/newsroom
- group: commercial
  href: https://artifacts.apis.io/atomicwork/plans/atomicwork-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atomicwork-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/atomicwork/capabilities/atomicwork-capability-edges.yml
  title: Atomicwork Business Capability Map
  type: X-CapabilityMap
  url: capabilities/atomicwork-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.atomicwork.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.atomicwork.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.atomicwork.com
- group: docs
  title: ''
  type: APIReference
  url: https://developers.atomicwork.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.atomicwork.com/api-reference/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.atomicwork.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.atomicwork.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.atomicwork.com
- group: start
  title: ''
  type: Login
  url: https://app.atomicwork.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.atomicwork.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atomicwork.com/privacy
- group: build
  title: ''
  type: Integrations
  url: https://www.atomicwork.com/integrations
- group: operate
  title: ''
  type: StatusPage
  url: https://status.atomicwork.com
- group: auth
  title: ''
  type: Security
  url: https://www.atomicwork.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://trust.atomicwork.com/
- group: other
  href: https://artifacts.apis.io/atomicwork/overlays/atomicwork-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/atomicwork-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/atomicwork/llms/atomicwork-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atomicwork-llms.txt
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.atomicwork.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/atomicwork/well-known/atomicwork-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atomicwork-well-known.yml
- group: auth
  href: https://artifacts.apis.io/atomicwork/authentication/atomicwork-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atomicwork-authentication.yml
- group: design
  href: https://artifacts.apis.io/atomicwork/conventions/atomicwork-conventions.yml
  title: ''
  type: Conventions
  url: conventions/atomicwork-conventions.yml
- group: design
  href: https://artifacts.apis.io/atomicwork/errors/atomicwork-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/atomicwork-problem-types.yml
- group: design
  href: https://artifacts.apis.io/atomicwork/lifecycle/atomicwork-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/atomicwork-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/atomicwork/conformance/atomicwork-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atomicwork-conformance.yml
- group: design
  href: https://artifacts.apis.io/atomicwork/data-model/atomicwork-data-model.yml
  title: ''
  type: DataModel
  url: data-model/atomicwork-data-model.yml
- group: auth
  href: https://artifacts.apis.io/atomicwork/security/atomicwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomicwork-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/atomicwork/security/atomicwork-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/atomicwork-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/atomicwork/security/atomicwork-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/atomicwork-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/atomicwork/terms/atomicwork-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atomicwork-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atomicwork/privacy/atomicwork-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atomicwork-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atomicwork/compliance/atomicwork-compliance.yml
  title: ''
  type: Attestations
  url: compliance/atomicwork-compliance.yml
- group: other
  href: https://artifacts.apis.io/atomicwork/eligibility/atomicwork-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atomicwork-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atomicwork/ai-preferences/atomicwork-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atomicwork-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atomicwork/data-license/atomicwork-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atomicwork-data-license.yml
created: '2026-07-17'
description: Atomicwork is an agentic service management (ITSM/ESM) platform that pairs an AI "coworker" (Atom) with a modern service desk for IT, HR, and other enterprise teams. The Atomicwork Public API gives programmatic, workspace-scoped access to the core platform — requests and tickets (incidents, service requests, problems, changes, major incidents), assets and a CMDB, users and workspaces, service catalog, automation workflows, custom objects, audit logs, and identity governance (IGA) grants and entitlements. Authentication is via a workspace-scoped API key (X-Api-Key) with an X-Workspace-Id scoping header. Atomicwork also ships an official hosted MCP server so AI clients (Claude, Cursor, Copilot, Codex) can drive the same operations as tools. The API is documented as OpenAPI 3.1 with 102 paths across 16 tags, offset and cursor pagination, and a structured filter model.
finops:
- has_sources: true
  method: derived
  name: Atomicwork Finops
  primary_unit: outcome
  service_category: ''
  slug: atomicwork-finops
  template: false
image: https://cdn.prod.website-files.com/64f08da4e7effe6dcb06d456/6a101caaa06c458154ef693c_Logomark.png
json_schemas:
- name: Agent Groups_deleteapi_v1_workspaces__workspace_id__agent_groups__agent_group_id__members__member_id_Response_200
  property_count: 0
  slug: atomicwork-agent-groups-deleteapi-v1-workspaces-workspace-id-agent-groups-agent-group-id-members-member-id-response-200
- name: Agent Groups_getapi_v1_workspaces__workspace_id__agent_groups__agent_group_id__members_Response_200
  property_count: 0
  slug: atomicwork-agent-groups-getapi-v1-workspaces-workspace-id-agent-groups-agent-group-id-members-response-200
- name: Agent Groups_getapi_v1_workspaces__workspace_id__agent_groups_Response_200
  property_count: 0
  slug: atomicwork-agent-groups-getapi-v1-workspaces-workspace-id-agent-groups-response-200
- name: Agent Groups_postapi_v1_workspaces__workspace_id__agent_groups__agent_group_id__members_Response_200
  property_count: 0
  slug: atomicwork-agent-groups-postapi-v1-workspaces-workspace-id-agent-groups-agent-group-id-members-response-200
- name: ApiV1AssetsListPostRequestBodyContentApplicationJsonSchemaItems
  property_count: 3
  slug: atomicwork-api-v1-assets-list-post-request-body-content-application-json-schema-items
- name: ApiV1AuditLogsListPostRequestBodyContentApplicationJsonSchemaFiltersItems
  property_count: 3
  slug: atomicwork-api-v1-audit-logs-list-post-request-body-content-application-json-schema-filters-items
- name: ApiV1AuditLogsListPostRequestBodyContentApplicationJsonSchemaSortOrder
  property_count: 0
  slug: atomicwork-api-v1-audit-logs-list-post-request-body-content-application-json-schema-sort-order
- name: ApiV1CatalogueItemsItemIdFieldsBulkPostRequestBodyContentApplicationJsonSchemaItems
  property_count: 0
  slug: atomicwork-api-v1-catalogue-items-item-id-fields-bulk-post-request-body-content-application-json-schema-items
- name: ApiV1ChangeManagementChangesDisplayIdNotesPostRequestBodyContentApplicationJsonSchemaSource
  property_count: 0
  slug: atomicwork-api-v1-change-management-changes-display-id-notes-post-request-body-content-application-json-schema-source
- name: ApiV1ChangeManagementChangesDisplayIdNotesPostRequestBodyContentApplicationJsonSchemaTransition
  property_count: 0
  slug: atomicwork-api-v1-change-management-changes-display-id-notes-post-request-body-content-application-json-schema-transition
- name: ApiV1ChangeManagementChangesPostRequestBodyContentApplicationJsonSchemaConversationInfo
  property_count: 3
  slug: atomicwork-api-v1-change-management-changes-post-request-body-content-application-json-schema-conversation-info
- name: ApiV1ChangeManagementChangesPostRequestBodyContentApplicationJsonSchemaExternalSystemEntityReference
  property_count: 0
  slug: atomicwork-api-v1-change-management-changes-post-request-body-content-application-json-schema-external-system-entity-reference
- name: ApiV1ChangeManagementChangesPostRequestBodyContentApplicationJsonSchemaNotesItems
  property_count: 8
  slug: atomicwork-api-v1-change-management-changes-post-request-body-content-application-json-schema-notes-items
- name: ApiV1CustomObjectsByIdIdPatchRequestBodyContentApplicationJsonSchemaFormFields
  property_count: 0
  slug: atomicwork-api-v1-custom-objects-by-id-id-patch-request-body-content-application-json-schema-form-fields
- name: ApiV1CustomObjectsByIdIdPutRequestBodyContentApplicationJsonSchemaFormFields
  property_count: 0
  slug: atomicwork-api-v1-custom-objects-by-id-id-put-request-body-content-application-json-schema-form-fields
- name: ApiV1CustomObjectsObjectTypeIdListPostRequestBodyContentApplicationJsonSchemaFiltersItems
  property_count: 3
  slug: atomicwork-api-v1-custom-objects-object-type-id-list-post-request-body-content-application-json-schema-filters-items
- name: ApiV1CustomObjectsObjectTypeIdListPostRequestBodyContentApplicationJsonSchemaScope
  property_count: 0
  slug: atomicwork-api-v1-custom-objects-object-type-id-list-post-request-body-content-application-json-schema-scope
- name: ApiV1CustomObjectsObjectTypeIdListPostRequestBodyContentApplicationJsonSchemaSort
  property_count: 0
  slug: atomicwork-api-v1-custom-objects-object-type-id-list-post-request-body-content-application-json-schema-sort
- name: ApiV1CustomObjectsPostRequestBodyContentApplicationJsonSchemaFormFields
  property_count: 0
  slug: atomicwork-api-v1-custom-objects-post-request-body-content-application-json-schema-form-fields
- name: ApiV1EntitiesEntityTypeDisplayIdLinksPostRequestBodyContentApplicationJsonSchemaEntitiesItems
  property_count: 2
  slug: atomicwork-api-v1-entities-entity-type-display-id-links-post-request-body-content-application-json-schema-entities-items
- name: ApiV1IgaEntitlementsPostRequestBodyContentApplicationJsonSchemaDeprovisioningConfig
  property_count: 3
  slug: atomicwork-api-v1-iga-entitlements-post-request-body-content-application-json-schema-deprovisioning-config
- name: ApiV1IgaEntitlementsPostRequestBodyContentApplicationJsonSchemaProvisioningConfig
  property_count: 3
  slug: atomicwork-api-v1-iga-entitlements-post-request-body-content-application-json-schema-provisioning-config
- name: ApiV1IgaGrantsListPostRequestBodyContentApplicationJsonSchemaItems
  property_count: 3
  slug: atomicwork-api-v1-iga-grants-list-post-request-body-content-application-json-schema-items
- name: ApiV1IgaPoliciesPostRequestBodyContentApplicationJsonSchemaApprovals
  property_count: 0
  slug: atomicwork-api-v1-iga-policies-post-request-body-content-application-json-schema-approvals
- name: ApiV1ImportJobsValidateMappingPostRequestBodyContentApplicationJsonSchemaAdapterConfig
  property_count: 0
  slug: atomicwork-api-v1-import-jobs-validate-mapping-post-request-body-content-application-json-schema-adapter-config
- name: ApiV1ImportJobsValidateMappingPostRequestBodyContentApplicationJsonSchemaValidation
  property_count: 0
  slug: atomicwork-api-v1-import-jobs-validate-mapping-post-request-body-content-application-json-schema-validation
- name: ApiV1ProblemsDisplayIdTasksTaskIdPutRequestBodyContentApplicationJsonSchemaStatus
  property_count: 0
  slug: atomicwork-api-v1-problems-display-id-tasks-task-id-put-request-body-content-application-json-schema-status
- name: ApiV1ProblemsPostRequestBodyContentApplicationJsonSchemaConversationInfo
  property_count: 3
  slug: atomicwork-api-v1-problems-post-request-body-content-application-json-schema-conversation-info
- name: ApiV1ProblemsPostRequestBodyContentApplicationJsonSchemaNotesItems
  property_count: 17
  slug: atomicwork-api-v1-problems-post-request-body-content-application-json-schema-notes-items
- name: ApiV1ProblemsPostRequestBodyContentApplicationJsonSchemaRequestCreatedFrom
  property_count: 2
  slug: atomicwork-api-v1-problems-post-request-body-content-application-json-schema-request-created-from
- name: ApiV1ProblemsPostRequestBodyContentApplicationJsonSchemaRequestSource
  property_count: 0
  slug: atomicwork-api-v1-problems-post-request-body-content-application-json-schema-request-source
- name: ApiV1RequestsItemsItemIdPostRequestBodyContentApplicationJsonSchemaNotesItems
  property_count: 17
  slug: atomicwork-api-v1-requests-items-item-id-post-request-body-content-application-json-schema-notes-items
- name: ApiV1RequestsPostRequestBodyContentApplicationJsonSchemaNotesItems
  property_count: 17
  slug: atomicwork-api-v1-requests-post-request-body-content-application-json-schema-notes-items
- name: ApiV1RequestsRequestIdMovePostRequestBodyContentApplicationJsonSchemaData
  property_count: 0
  slug: atomicwork-api-v1-requests-request-id-move-post-request-body-content-application-json-schema-data
- name: ApiV1RequestsRequestIdMovePostRequestBodyContentApplicationJsonSchemaWorkflowRequestNote
  property_count: 17
  slug: atomicwork-api-v1-requests-request-id-move-post-request-body-content-application-json-schema-workflow-request-note
- name: ApiV1RequestsV2RequestIdPatchRequestBodyContentMultipartFormDataSchemaDataJson
  property_count: 2
  slug: atomicwork-api-v1-requests-v2-request-id-patch-request-body-content-multipart-form-data-schema-data-json
- name: ApiV1TagsIdPutRequestBodyContentApplicationJsonSchemaContextType
  property_count: 0
  slug: atomicwork-api-v1-tags-id-put-request-body-content-application-json-schema-context-type
- name: ApiV1TagsPostRequestBodyContentApplicationJsonSchemaContextType
  property_count: 0
  slug: atomicwork-api-v1-tags-post-request-body-content-application-json-schema-context-type
- name: ApiV1UsersInvitePostRequestBodyContentApplicationJsonSchemaWorkspacesItems
  property_count: 2
  slug: atomicwork-api-v1-users-invite-post-request-body-content-application-json-schema-workspaces-items
- name: ApiV1UsersPostRequestBodyContentApplicationJsonSchemaExternalAppType
  property_count: 0
  slug: atomicwork-api-v1-users-post-request-body-content-application-json-schema-external-app-type
- name: ApiV1UsersPostRequestBodyContentApplicationJsonSchemaWorkspacesItems
  property_count: 2
  slug: atomicwork-api-v1-users-post-request-body-content-application-json-schema-workspaces-items
- name: ApiV1UsersUserIdPutRequestBodyContentApplicationJsonSchemaExternalAppType
  property_count: 0
  slug: atomicwork-api-v1-users-user-id-put-request-body-content-application-json-schema-external-app-type
- name: ApiV1UsersWorkspacesInvitePostRequestBodyContentApplicationJsonSchemaType
  property_count: 0
  slug: atomicwork-api-v1-users-workspaces-invite-post-request-body-content-application-json-schema-type
- name: ApiV1UsersWorkspacesInvitePostRequestBodyContentApplicationJsonSchemaWorkspacesItems
  property_count: 2
  slug: atomicwork-api-v1-users-workspaces-invite-post-request-body-content-application-json-schema-workspaces-items
- name: ApiV1WorkspacesWorkspaceIdAgentGroupsAgentGroupIdMembersPostRequestBodyContentApplicationJsonSchemaType
  property_count: 0
  slug: atomicwork-api-v1-workspaces-workspace-id-agent-groups-agent-group-id-members-post-request-body-content-application-json-schema-type
- name: ApiV1WorkspacesWorkspaceIdAgentGroupsAgentGroupIdMembersPostRequestBodyContentApplicationJsonSchemaWorkspacesItems
  property_count: 2
  slug: atomicwork-api-v1-workspaces-workspace-id-agent-groups-agent-group-id-members-post-request-body-content-application-json-schema-workspaces-items
- name: ApiV1WorkspacesWorkspaceIdChangeManagementChangesListPostRequestBodyContentApplicationJsonSchemaItems
  property_count: 3
  slug: atomicwork-api-v1-workspaces-workspace-id-change-management-changes-list-post-request-body-content-application-json-schema-items
- name: ApiV1WorkspacesWorkspaceIdRequestsListPostRequestBodyContentApplicationJsonSchemaItems
  property_count: 3
  slug: atomicwork-api-v1-workspaces-workspace-id-requests-list-post-request-body-content-application-json-schema-items
- name: Assets_deleteapi_v1_assets__asset_id_Response_200
  property_count: 0
  slug: atomicwork-assets-deleteapi-v1-assets-asset-id-response-200
- name: Assets_getapi_v1_assets__asset_id__activities_Response_200
  property_count: 0
  slug: atomicwork-assets-getapi-v1-assets-asset-id-activities-response-200
- name: Assets_getapi_v1_assets_types__asset_type_id__form_fields_Response_200
  property_count: 0
  slug: atomicwork-assets-getapi-v1-assets-types-asset-type-id-form-fields-response-200
- name: Assets_getapi_v1_assets_users__user_id__list_Response_200
  property_count: 0
  slug: atomicwork-assets-getapi-v1-assets-users-user-id-list-response-200
- name: Assets_patchapi_v1_assets__asset_id_Response_200
  property_count: 0
  slug: atomicwork-assets-patchapi-v1-assets-asset-id-response-200
- name: Assignees_getapi_v1_assignees_Response_200
  property_count: 0
  slug: atomicwork-assignees-getapi-v1-assignees-response-200
- name: Audit Logs_getapi_v1_audit_logs_Response_200
  property_count: 0
  slug: atomicwork-audit-logs-getapi-v1-audit-logs-response-200
- name: Audit Logs_postapi_v1_audit_logs_list_Response_200
  property_count: 0
  slug: atomicwork-audit-logs-postapi-v1-audit-logs-list-response-200
- name: Business Hour Config_getapi_v1_workspaces__workspace_id__business_hour_config__id_Response_200
  property_count: 0
  slug: atomicwork-business-hour-config-getapi-v1-workspaces-workspace-id-business-hour-config-id-response-200
- name: Business Hour Config_getapi_v1_workspaces__workspace_id__business_hour_config_Response_200
  property_count: 0
  slug: atomicwork-business-hour-config-getapi-v1-workspaces-workspace-id-business-hour-config-response-200
- name: Entities_getapi_v1_entities__entity_type___display_id__links_Response_200
  property_count: 0
  slug: atomicwork-entities-getapi-v1-entities-entity-type-display-id-links-response-200
- name: Entities_postapi_v1_entities__entity_type___display_id__links_Response_200
  property_count: 0
  slug: atomicwork-entities-postapi-v1-entities-entity-type-display-id-links-response-200
- name: Forms_getapi_v1_forms_changes_Response_200
  property_count: 0
  slug: atomicwork-forms-getapi-v1-forms-changes-response-200
- name: Forms_getapi_v1_forms_custom_form_template__form_id_Response_200
  property_count: 0
  slug: atomicwork-forms-getapi-v1-forms-custom-form-template-form-id-response-200
- name: Forms_getapi_v1_forms__entity_type___reference_key__entities_Response_200
  property_count: 0
  slug: atomicwork-forms-getapi-v1-forms-entity-type-reference-key-entities-response-200
- name: Forms_getapi_v1_forms__entity_type___reference_key__options_Response_200
  property_count: 0
  slug: atomicwork-forms-getapi-v1-forms-entity-type-reference-key-options-response-200
- name: Forms_getapi_v1_forms_requests_Response_200
  property_count: 0
  slug: atomicwork-forms-getapi-v1-forms-requests-response-200
- name: Import Jobs_getapi_v1_import_jobs__id__dry_run_result_file_Response_200
  property_count: 0
  slug: atomicwork-import-jobs-getapi-v1-import-jobs-id-dry-run-result-file-response-200
- name: Import Jobs_getapi_v1_import_jobs__id__execution_error_file_Response_200
  property_count: 0
  slug: atomicwork-import-jobs-getapi-v1-import-jobs-id-execution-error-file-response-200
- name: Import Jobs_getapi_v1_import_jobs__id__execution_result_file_Response_200
  property_count: 0
  slug: atomicwork-import-jobs-getapi-v1-import-jobs-id-execution-result-file-response-200
- name: Import Jobs_getapi_v1_import_jobs__id__validation_error_file_Response_200
  property_count: 0
  slug: atomicwork-import-jobs-getapi-v1-import-jobs-id-validation-error-file-response-200
- name: Problems_postapi_v1_problems__display_id__assessment_form_Response_200
  property_count: 0
  slug: atomicwork-problems-postapi-v1-problems-display-id-assessment-form-response-200
- name: Service Catalog_getapi_v1_workspaces__workspaceId__service_catalog__categoryId__items_Response_200
  property_count: 0
  slug: atomicwork-service-catalog-getapi-v1-workspaces-workspace-id-service-catalog-category-id-items-response-200
- name: Service Catalog_getapi_v1_workspaces__workspaceId__service_catalog__categoryId__items__serviceItemId_Response_200
  property_count: 0
  slug: atomicwork-service-catalog-getapi-v1-workspaces-workspace-id-service-catalog-category-id-items-service-item-id-response-200
- name: Service Catalog_patchapi_v1_workspaces__workspaceId__catalogue_categories__categoryId_Response_200
  property_count: 0
  slug: atomicwork-service-catalog-patchapi-v1-workspaces-workspace-id-catalogue-categories-category-id-response-200
- name: Service Catalog_patchapi_v1_workspaces__workspaceId__catalogue_items__itemId_Response_200
  property_count: 0
  slug: atomicwork-service-catalog-patchapi-v1-workspaces-workspace-id-catalogue-items-item-id-response-200
- name: Service Catalog_postapi_v1_workspaces__workspaceId__catalogue_categories_Request
  property_count: 7
  slug: atomicwork-service-catalog-postapi-v1-workspaces-workspace-id-catalogue-categories-request
- name: Tags_deleteapi_v1_tags__id_Response_200
  property_count: 0
  slug: atomicwork-tags-deleteapi-v1-tags-id-response-200
- name: Tags_getapi_v1_tags__id_Response_200
  property_count: 0
  slug: atomicwork-tags-getapi-v1-tags-id-response-200
- name: Tags_postapi_v1_tags_Response_200
  property_count: 0
  slug: atomicwork-tags-postapi-v1-tags-response-200
- name: Tags_putapi_v1_tags__id_Response_200
  property_count: 0
  slug: atomicwork-tags-putapi-v1-tags-id-response-200
- name: Workflows_getapi_v1_workspaces__workspaceId__request_automations__request_entity_type__actions__action_type__output_fields__field_name__options_Response_200
  property_count: 0
  slug: atomicwork-workflows-getapi-v1-workspaces-workspace-id-request-automations-request-entity-type-actions-action-type-output-fields-field-name-options-response-200
- name: Workflows_getapi_v1_workspaces__workspaceId__request_automations__request_entity_type__actions__action_type__output_fields_Response_200
  property_count: 0
  slug: atomicwork-workflows-getapi-v1-workspaces-workspace-id-request-automations-request-entity-type-actions-action-type-output-fields-response-200
- name: Workflows_getapi_v1_workspaces__workspaceId__request_automations__request_entity_type__placeholders_Response_200
  property_count: 0
  slug: atomicwork-workflows-getapi-v1-workspaces-workspace-id-request-automations-request-entity-type-placeholders-response-200
- name: Workflows_getapi_v1_workspaces__workspaceId__request_automations__request_entity_type__previous_actions_with_output_fields_Response_200
  property_count: 0
  slug: atomicwork-workflows-getapi-v1-workspaces-workspace-id-request-automations-request-entity-type-previous-actions-with-output-fields-response-200
- name: Workflows_getapi_v1_workspaces__workspace_id__request_automations__type___automation_key__versions__current_version_id__diff_of_workflows_version_Response_200
  property_count: 0
  slug: atomicwork-workflows-getapi-v1-workspaces-workspace-id-request-automations-type-automation-key-versions-current-version-id-diff-of-workflows-version-response-200
- name: Workflows_getapi_v1_workspaces__workspace_id__request_automations__type___automation_key__versions__version_id_Response_200
  property_count: 0
  slug: atomicwork-workflows-getapi-v1-workspaces-workspace-id-request-automations-type-automation-key-versions-version-id-response-200
- name: Workspaces_getapi_v1_workspaces__id__members_Response_200
  property_count: 0
  slug: atomicwork-workspaces-getapi-v1-workspaces-id-members-response-200
- name: Workspaces_getapi_v1_workspaces__id_Response_200
  property_count: 0
  slug: atomicwork-workspaces-getapi-v1-workspaces-id-response-200
- name: Workspaces_getapi_v1_workspaces_Response_200
  property_count: 0
  slug: atomicwork-workspaces-getapi-v1-workspaces-response-200
jsonld:
- class_count: 120
  name: Atomicwork Context
  property_count: 82
  slug: atomicwork-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.atomicwork.com over HTTP.
  name: Atomicwork MCP Server
  slug: atomicwork
modified: '2026-07-18'
name: Atomicwork
nav: Providers
network: true
overview: 'Atomicwork publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Assets API, Business Hour Config API, Entities API, and 15 more. Tagged areas include Company, Service Management, ITSM, ESM, and IT Service Desk.


  The Atomicwork catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Atomicwork''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, authentication, and 39 more developer resources.'
plans:
- name: Atomicwork Plans Pricing
  plan_count: 3
  slug: atomicwork-plans-pricing
- name: Atomicwork Price Estimates
  plan_count: 0
  slug: atomicwork-price-estimates
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Atomicwork API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 3
  slug: atomicwork-rules
score:
  band: strong
  composite: 64.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.97
  coverage:
    artifact_dirs: 42
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.3
  facets:
    access_clarity: 91.5
    contract_governance: 35.6
    contract_quality: 72.7
    developer_ergonomics: 51.2
    discoverability: 76.7
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/atomicwork/atomicwork-2026-07-25T201615.png
security:
- kind: authentication
  name: Atomicwork Authentication
  slug: atomicwork-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Atomicwork Domain Security
  slug: atomicwork-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Atomicwork Vulnerability Disclosure
  slug: atomicwork-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Atomicwork Trust Center
  slug: atomicwork-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, GDPR, CSA STAR
skill_count: 3
skills:
- name: create-and-track-an-incident
  slug: atomicwork-create-and-track-incident
  url: https://artifacts.apis.io/atomicwork/skills/atomicwork-create-and-track-incident.md
- name: create-and-update-an-asset
  slug: atomicwork-manage-asset
  url: https://artifacts.apis.io/atomicwork/skills/atomicwork-manage-asset.md
- name: provision-an-identity-access-grant-iga
  slug: atomicwork-provision-access-grant
  url: https://artifacts.apis.io/atomicwork/skills/atomicwork-provision-access-grant.md
slug: atomicwork
tags:
- Company
- Service Management
- ITSM
- ESM
- IT Service Desk
- Identity Governance
- Asset Management
- AI Agents
- MCP
- Enterprise
website: https://www.atomicwork.com
---
