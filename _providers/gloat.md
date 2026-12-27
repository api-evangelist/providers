---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 2
  name: Gloat Agentic Access
  operation_count: 131
  slug: gloat-agentic-access
  summary_line: 131 operations · 63 acting · 2 human-in-the-loop
api_count: 8
apis:
- description: Tenant-scoped REST API to sync users, jobs, candidacies, projects, learning items, and the Skills Foundation job architecture into Gloat, plus RBAC authorization and company settings.
  name: Gloat Customer API
  slug: gloat-customer-api-2
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Access Rules API from Gloat — 2 operation(s) for access rules.
  name: Gloat Access Rules API
  phrasing_intents:
  - id: get_access_rules_api_authorization_v1_access_rules_get
    intent: List access rules
    question: Which access rules are configured for my company?
  - id: get_access_rule_api_authorization_v1_access_rules__access_rule_id__get
    intent: Get one access rule
    question: What does a single access rule contain?
  phrasing_ops: 2
  slug: gloat-access-rules-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Admin console access API from Gloat — 1 operation(s) for admin console access.
  name: Gloat Admin console access API
  phrasing_intents:
  - id: get_admin_console_access_api_authorization_v1_admin_console_access_get
    intent: Get admin console access for the current user
    question: Which admin console permissions does the current user have?
  phrasing_ops: 1
  slug: gloat-admin-console-access-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Analytics API from Gloat — 2 operation(s) for analytics.
  name: Gloat Analytics API
  phrasing_intents:
  - id: get_analytics_config_api_company_v1_analytics_config_get
    intent: Get the analytics configuration
    question: What analytics settings are configured for my company?
  - id: get_embed_url_api_company_v1_analytics_embed_url_get
    intent: Get an embed URL for a dashboard
    question: How do I embed a dashboard in my app?
  phrasing_ops: 2
  slug: gloat-analytics-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: API keys management endpoints for creating, updating, and managing API keys. These endpoints require the external_api_token_management permission.
  name: Gloat API keys API
  phrasing_intents:
  - id: list_keys_api_company_v1_settings_api_keys_get
    intent: List API keys
    question: Which API keys have been issued to my company?
  - id: create_key_api_company_v1_settings_api_keys_post
    intent: Create an API key
    question: How do I generate a new API key with a secret name?
  - id: rotate_key_api_company_v1_settings_api_keys_rotate_post
    intent: Rotate an API key
    question: How do I rotate an API key to get a new secret?
  - id: get_key_api_company_v1_settings_api_keys__client_id__get
    intent: Get an API key
    question: What permissions does a specific API key have?
  - id: update_key_api_company_v1_settings_api_keys__client_id__patch
    intent: Update an API key
    question: Can I rename an existing API key?
  - id: delete_key_api_company_v1_settings_api_keys__client_id__delete
    intent: Delete an API key
    question: How do I revoke an API key?
  phrasing_ops: 6
  slug: gloat-api-keys-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Applications API from Gloat — 5 operation(s) for applications.
  name: Gloat Applications API
  phrasing_intents:
  - id: list_company_applications_api_company_v1_applications_get
    intent: List applications
    question: Which applications has my company submitted?
  - id: process_application_file_api_company_v1_applications_post
    intent: Process an application file
    question: How do I upload a file to process an application?
  - id: download_all_applications_api_company_v1_applications_download_get
    intent: Download all applications with their user assignments
    question: How do I export every application in my company with the users assigned to each?
  - id: get_processing_status_by_id_api_company_v1_applications_status__processing_id__get
    intent: Get the processing status of an application
    question: Has my application upload finished processing?
  - id: get_application_details_api_company_v1_applications__application_id__get
    intent: Get an application's details
    question: What are the details of a specific application?
  - id: get_users_with_application_api_company_v1_applications__application_id__users_get
    intent: List users assigned to an application
    question: Which users have been assigned to an application?
  phrasing_ops: 6
  slug: gloat-applications-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The auth-settings API from Gloat — 3 operation(s) for auth-settings.
  name: Gloat Auth Settings API
  phrasing_intents:
  - id: get_company_general_auth_settings_api_company_v1_settings_auth_settings_general_get
    intent: Get the company's general auth settings
    question: What single sign-on and cookie settings are configured for my company?
  - id: update_company_general_auth_settings_api_company_v1_settings_auth_settings_general_put
    intent: Update the company's general auth settings
    question: How do I change the logout URL or cookie settings for my company?
  - id: get_company_idps_api_company_v1_settings_auth_settings_idps_get
    intent: List the company's identity providers
    question: Which SSO identity providers are configured for my company?
  - id: create_company_idp_api_company_v1_settings_auth_settings_idps_post
    intent: Add an identity provider
    question: How do I add a new SSO identity provider to my company?
  - id: update_company_idp_api_company_v1_settings_auth_settings_idps__idp_id__put
    intent: Update an identity provider
    question: How do I change the metadata URL of an existing identity provider?
  - id: delete_company_idp_api_company_v1_settings_auth_settings_idps__idp_id__delete
    intent: Remove an identity provider
    question: How do I remove an SSO identity provider from my company?
  phrasing_ops: 6
  slug: gloat-auth-settings-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: Candidacies operations
  name: Gloat Candidacy API
  phrasing_intents:
  - id: candidacyUpsert
    intent: Create or update a candidacy
    question: How do I add a candidate to a job using an external ID?
  - id: candidacyPatch
    intent: Update candidacy data in bulk
    question: Can I update several candidacies at once?
  - id: candidacyGet
    intent: Get a candidate's candidacy
    question: How do I look up a candidate's candidacy by id?
  - id: getCandidacyIDsByStatus
    intent: List candidacies by status
    question: Which candidacies are in a given status?
  phrasing_ops: 4
  slug: gloat-candidacy-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Certifications API from Gloat — 3 operation(s) for certifications.
  name: Gloat Certifications API
  phrasing_intents:
  - id: get_certification_by_ids_api_company_v1_certifications_get
    intent: Look up certifications by ID
    question: How do I fetch several certifications at once by their IDs?
  - id: upsert_api_company_v1_certifications_post
    intent: Create or update certifications
    question: How do I add a new certification to a company?
  - id: certifications_autocomplete_api_company_v1_certifications_autocomplete_get
    intent: Autocomplete certifications
    question: What certifications match a search term?
  - id: delete_certification_api_company_v1_certifications__certification_id__delete
    intent: Delete a certification
    question: How do I remove a certification from a company?
  phrasing_ops: 4
  slug: gloat-certifications-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Core Entities API from Gloat — 3 operation(s) for core entities.
  name: Gloat Core Entities API
  phrasing_intents:
  - id: departmentBulkDelete
    intent: Delete departments
    question: How do I delete a department by its name?
  - id: functionBulkInsert
    intent: Create functions and sub-functions
    question: How do I create a hierarchy of functions and sub-functions?
  - id: locationBulkInsert
    intent: Create or update locations
    question: How do I create new locations?
  phrasing_ops: 3
  slug: gloat-core-entities-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Data Sharing API provides endpoints for accessing and downloading your Gloat data. The API enables to retrieve lists of available file types and generate pre-signed URLs for downloading specific d
  name: Gloat Data direct API
  phrasing_intents:
  - id: get_file_types_api_company_v1_data_direct_file_types_get
    intent: List data file types available for download
    question: Which data file types can I download from Gloat?
  - id: get_file_name_presigned_urls_api_company_v1_data_direct_presigned_urls_get
    intent: Get a download URL for one data file
    question: How do I get a pre-signed URL to download a single data file?
  - id: get_all_file_names_presigned_urls_api_company_v1_data_direct_presigned_urls_all_get
    intent: Get download URLs for all data files
    question: Can I get download links for every data file in a date range at once?
  - id: trigger_dag_flow_api_company_v1_data_direct_trigger__flow__post
    intent: Run a data export DAG
    question: How do I kick off a data export workflow?
  phrasing_ops: 4
  slug: gloat-data-direct-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Groups API from Gloat — 3 operation(s) for groups.
  name: Gloat Groups API
  phrasing_intents:
  - id: get_all_groups_api_authorization_v1_groups_get
    intent: List authorization groups
    question: Which authorization groups exist in my company?
  - id: get_group_api_authorization_v1_groups__group_id__get
    intent: Get an authorization group
    question: What are the details of one authorization group?
  - id: get_group_users_api_authorization_v1_groups__group_id__users_get
    intent: List users in an authorization group
    question: Who belongs to a given authorization group?
  phrasing_ops: 3
  slug: gloat-groups-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: Presigned HTTPS PUT URLs for uploading files to the integration (e.g. Boomi) S3 bucket under your company prefix. Requires the upload_users permission. Configure INTEGRATION_UPLOADS_BUCKET and IRSA s3
  name: Gloat Integration uploads API
  phrasing_intents:
  - id: create_presigned_integration_upload_url_api_company_v1_integration_uploads_presigned_upload_url_post
    intent: Get a presigned URL to upload an integration file
    question: How do I upload a file to the integration bucket for my company?
  phrasing_ops: 1
  slug: gloat-integration-uploads-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The integrations API from Gloat — 1 operation(s) for integrations.
  name: Gloat Integrations API
  phrasing_intents:
  - id: learning_action_api_candidacy_v1_xapi_action_post
    intent: Record a learning action on a candidacy
    question: How do I record a learning event on a candidacy from another system?
  phrasing_ops: 1
  slug: gloat-integrations-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: Positions/requisitions operations
  name: Gloat Job API
  phrasing_intents:
  - id: jobUpsert
    intent: Create or update jobs
    question: How do I add a new job or update an existing one in Gloat?
  - id: jobPatch
    intent: Set job statuses by ID
    question: How do I close or delete jobs by their IDs?
  - id: getJobsDesired
    intent: List users' desired roles
    question: Which roles does a user want to move into?
  - id: getJobByStatus
    intent: List job IDs by status
    question: Which jobs are still open or closed?
  phrasing_ops: 4
  slug: gloat-job-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Job Architecture > Job Code API from Gloat — 6 operation(s) for job architecture > job code.
  name: Gloat Job Architecture > Job Code API
  phrasing_intents:
  - id: list_job_codes_api_v2__company__job_architecture_job_codes_get
    intent: List job codes
    question: Which job codes exist in our skills foundation?
  - id: create_job_code_api_v2__company__job_architecture_job_codes_post
    intent: Create a job code
    question: How do I add a new job code like Data Engineer?
  - id: bulk_patch_job_code_skills_api_v2__company__job_architecture_job_codes_skills_bulk_patch
    intent: Bulk update skill proficiency levels
    question: Can I raise the proficiency level of Python across many job codes at once?
  - id: bulk_update_task_automation_status_api_v2__company__job_architecture_job_codes_tasks_automation_status_bulk_patch
    intent: Bulk update task automation status
    question: How do I mark many tasks as automated across job codes?
  - id: get_job_code_api_v2__company__job_architecture_job_codes__job_code_id__get
    intent: Get a job code
    question: What skills and tasks are in a particular job code?
  - id: update_job_code_api_v2__company__job_architecture_job_codes__job_code_id__patch
    intent: Update a job code
    question: How do I change the skills or tasks in an existing job code?
  - id: delete_job_code_api_v2__company__job_architecture_job_codes__job_code_id__delete
    intent: Delete a job code
    question: How do I remove a job code we no longer use?
  - id: get_job_code_description_api_v2__company__job_architecture_job_codes__job_code_id__description_get
    intent: Get a job code's description
    question: What does the description of a job code say?
  phrasing_ops: 10
  slug: gloat-job-architecture-job-code-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Job Architecture > Job Code > Insights API from Gloat — 1 operation(s) for job architecture > job code > insights.
  name: Gloat Job Architecture > Job Code > Insights API
  phrasing_intents:
  - id: suggest_job_codes_from_description_api_v2__company__job_architecture_insights_suggest_post
    intent: Suggest job codes for a job description
    question: Can I get suggested job codes from a job title and description?
  phrasing_ops: 1
  slug: gloat-job-architecture-job-code-insights-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Job Architecture > Job Code > Tasks API from Gloat — 1 operation(s) for job architecture > job code > tasks.
  name: Gloat Job Architecture > Job Code > Tasks API
  phrasing_intents:
  - id: bulk_update_task_automation_status_api_v2__company__job_architecture_job_codes_tasks_automation_status_bulk_patch
    intent: Bulk update task automation status
    question: Can I change the automation status of many tasks across several job codes at once?
  phrasing_ops: 1
  slug: gloat-job-architecture-job-code-tasks-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Job Architecture > Job Family API from Gloat — 3 operation(s) for job architecture > job family.
  name: Gloat Job Architecture > Job Family API
  phrasing_intents:
  - id: list_job_families_api_v2__company__job_architecture_job_families_get
    intent: List job families
    question: Which job families exist in our skills foundation?
  - id: create_job_family_api_v2__company__job_architecture_job_families_post
    intent: Create a job family
    question: How do I create a new job family with its skills and tasks?
  - id: get_job_family_api_v2__company__job_architecture_job_families__job_family_id__get
    intent: Get a job family
    question: What skills and tasks are in a given job family?
  - id: update_job_family_api_v2__company__job_architecture_job_families__job_family_id__patch
    intent: Update a job family
    question: How do I rename an existing job family?
  - id: delete_job_family_api_v2__company__job_architecture_job_families__job_family_id__delete
    intent: Delete a job family
    question: How do I delete a job family?
  - id: get_job_family_description_api_v2__company__job_architecture_job_families__job_family_id__description_get
    intent: Get a job family's description
    question: What is the description of a job family?
  - id: update_job_family_description_api_v2__company__job_architecture_job_families__job_family_id__description_put
    intent: Update a job family's description
    question: How do I change the long-form description of a job family?
  phrasing_ops: 7
  slug: gloat-job-architecture-job-family-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Job Architecture > Job Function API from Gloat — 1 operation(s) for job architecture > job function.
  name: Gloat Job Architecture > Job Function API
  phrasing_intents:
  - id: get_job_functions_autocomplete_api_v2__company__job_architecture_job_functions_autocomplete_get
    intent: Autocomplete job function names
    question: How do I suggest job function names as a user types?
  phrasing_ops: 1
  slug: gloat-job-architecture-job-function-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Job Architecture > Position Title API from Gloat — 4 operation(s) for job architecture > position title.
  name: Gloat Job Architecture > Position Title API
  phrasing_intents:
  - id: get_job_titles_api_v2__company__job_architecture_job_titles_get
    intent: List position titles
    question: What job titles exist in our skills foundation job architecture?
  - id: create_job_title_api_v2__company__job_architecture_job_titles_post
    intent: Create a position title
    question: How do I add a new job title to the skills foundation?
  - id: get_job_title_api_v2__company__job_architecture_job_titles__job_title_id__get
    intent: Get a position title
    question: What grade level and family does a particular job title have?
  - id: update_job_title_api_v2__company__job_architecture_job_titles__job_title_id__patch
    intent: Update a position title
    question: How do I change the skills or tasks on an existing job title?
  - id: delete_job_title_api_v2__company__job_architecture_job_titles__job_title_id__delete
    intent: Delete a position title
    question: How do I remove a job title from the skills foundation?
  - id: get_job_title_description_api_v2__company__job_architecture_job_titles__job_title_id__description_get
    intent: Get a job title's description
    question: What does a specific position title's description say?
  - id: update_job_title_description_api_v2__company__job_architecture_job_titles__job_title_id__description_put
    intent: Update a job title's description
    question: How do I edit the description of an existing job title?
  - id: get_similar_job_codes_api_v2__company__job_architecture_job_titles__job_title_id__similar_get
    intent: Find similar job titles in the same family
    question: Which other job titles belong to the same family as a given title?
  phrasing_ops: 8
  slug: gloat-job-architecture-position-title-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Learning API from Gloat — 1 operation(s) for learning.
  name: Gloat Learning API
  phrasing_intents:
  - id: opportunities-post
    intent: Upsert learning opportunities
    question: How do I add courses or curriculums as learning opportunities?
  - id: learning-get
    intent: List learning items by status
    question: Which learning items are still in progress?
  - id: learning-patch
    intent: Change learning item statuses
    question: How do I mark several learning items as completed?
  phrasing_ops: 3
  slug: gloat-learning-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Management Console > Ontologies API from Gloat — 3 operation(s) for management console > ontologies.
  name: Gloat Management Console > Ontologies API
  phrasing_intents:
  - id: create_ontology_api_v2__company__management_console_ontologies_post
    intent: Create a skills ontology
    question: How do I add a new skills ontology to the management console?
  - id: get_ontologies_list_api_v2__company__management_console_ontologies_list_get
    intent: List preferred ontologies
    question: In what order are my ontologies ranked by preference?
  - id: update_preferred_ontologies_api_v2__company__management_console_ontologies_preferred_put
    intent: Reorder the preferred ontologies
    question: How do I change which ontology is the most preferred?
  phrasing_ops: 3
  slug: gloat-management-console-ontologies-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: Endpoints related to service, authentication and connectivity
  name: Gloat Meta API
  phrasing_intents:
  - id: getPing
    intent: Check service availability and authorization
    question: Is the Gloat service up and reachable?
  phrasing_ops: 1
  slug: gloat-meta-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: Hooks to be implemented, which Gloat can be configured to call on certain events. The payloads are defined here; the URLs are to be defined with the implementation specialist or customer success repre
  name: Gloat Outbound API
  phrasing_intents:
  - id: postOutboundPostCandidate
    intent: Record a job candidacy
    question: How do I send a new job candidacy for a user?
  - id: getUserSkillsOutbound
    intent: Get a user's skills
    question: What skills has a user listed on the other platform?
  - id: postUserSkillsOutbound
    intent: Update a user's skills
    question: How do I sync a user's top skills from another platform?
  phrasing_ops: 3
  slug: gloat-outbound-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Permissions API from Gloat — 2 operation(s) for permissions.
  name: Gloat Permissions API
  phrasing_intents:
  - id: get_all_available_permissions_api_authorization_v1_permissions_get
    intent: List all permissions a company can assign
    question: Which permissions can I assign to users in my company?
  - id: get_permission_users_api_authorization_v1_permissions__permission__users_get
    intent: List users who have a permission
    question: Who has a particular permission assigned?
  phrasing_ops: 2
  slug: gloat-permissions-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Projects & Projects Roles API from Gloat — 2 operation(s) for projects & projects roles.
  name: Gloat Projects & Projects Roles API
  phrasing_intents:
  - id: getProjects
    intent: List projects
    question: Which projects are available in Gloat?
  - id: projectUpdateOrCreate
    intent: Create or update projects in bulk
    question: How do I bulk create or update projects?
  - id: projectUpdateStatus
    intent: Bulk update project statuses
    question: Can I change the status of many projects at once?
  - id: getProjectsRoles
    intent: List project roles
    question: Which roles are attached to projects?
  - id: projectRoleUpdateOrCreate
    intent: Create or update project roles in bulk
    question: How do I bulk create or update project roles?
  - id: projectRoleUpdateStatus
    intent: Bulk update project role statuses
    question: Can I change the status of many project roles at once?
  phrasing_ops: 6
  slug: gloat-projects-projects-roles-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The RBAC Groups & Roles API from Gloat — 7 operation(s) for rbac groups & roles.
  name: Gloat RBAC Groups & Roles API
  phrasing_intents:
  - id: listCompanyRoles
    intent: List RBAC roles with pagination
    question: Which roles exist in our company's RBAC system?
  - id: listAllCompanyRoles
    intent: List every RBAC role
    question: Can I get all roles in one response?
  - id: listRolesAssignments
    intent: List RBAC role assignments
    question: Who has which roles assigned?
  - id: grantRolesToUsers
    intent: Grant roles to users
    question: How do I give a user a new role?
  - id: listAllCompanyGroups
    intent: List all RBAC groups
    question: What groups exist in our company's RBAC?
  - id: revokeRolesFromUsers
    intent: Revoke roles from users
    question: How do I take a role away from a user?
  - id: listUsersGroups
    intent: List the RBAC groups a user belongs to
    question: Which RBAC groups is a given user a member of?
  phrasing_ops: 7
  slug: gloat-rbac-groups-roles-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Retrieval API from Gloat — 3 operation(s) for retrieval.
  name: Gloat Retrieval API
  phrasing_intents:
  - id: simple_retrieval_api_v2__company__retrieval_post
    intent: Search job codes
    question: How do I find job codes matching a text search?
  - id: get_unique_values_api_v2__company__retrieval_entity_types__entity_type__fields__field__values_get
    intent: List unique values of a field
    question: What values exist for a field in a given entity type?
  - id: get_entity_schema_api_v2__company__retrieval_entity_types__entity_type__schema_get
    intent: Get an entity type's schema
    question: What fields does a given entity type have?
  phrasing_ops: 3
  slug: gloat-retrieval-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Roles API from Gloat — 4 operation(s) for roles.
  name: Gloat Roles API
  phrasing_intents:
  - id: get_all_roles_api_authorization_v1_roles_get
    intent: List all roles
    question: What roles exist in my company's authorization system?
  - id: create_role_api_authorization_v1_roles_post
    intent: Create a role
    question: How do I create a new role with a set of permissions?
  - id: get_role_api_authorization_v1_roles__role_id__get
    intent: Get a role
    question: What permissions does a specific role have?
  - id: update_role_api_authorization_v1_roles__role_id__patch
    intent: Update a role
    question: Can I rename a role or change its permissions?
  - id: delete_role_api_authorization_v1_roles__role_id__delete
    intent: Delete a role
    question: How do I delete a role I no longer need?
  - id: get_role_users_api_authorization_v1_roles__role_id__users_get
    intent: List users with a role
    question: Which users hold a particular role?
  - id: assign_role_to_multiple_users_api_authorization_v1_roles__role_id__users_post
    intent: Assign a role to several users
    question: How do I give a role to many users at once?
  - id: assign_role_to_user_api_authorization_v1_roles__role_id__users__user_id__post
    intent: Assign a role to one user
    question: How do I give a role to a single user?
  phrasing_ops: 9
  slug: gloat-roles-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Search API from Gloat — 2 operation(s) for search.
  name: Gloat Search API
  phrasing_intents:
  - id: opportunities-personalized
    intent: Get matching opportunity recommendations
    question: Which roles and jobs match a user's profile best?
  - id: searchByKeyword
    intent: Search jobs, roles and people by keyword
    question: How do I find people, jobs or roles by keyword?
  phrasing_ops: 2
  slug: gloat-search-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Skills API from Gloat — 1 operation(s) for skills.
  name: Gloat Skills API
  phrasing_intents:
  - id: postSkills
    intent: Post skills for users
    question: How do I add skills to a list of users?
  phrasing_ops: 1
  slug: gloat-skills-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Skills foundation > File Download API from Gloat — 4 operation(s) for skills foundation > file download.
  name: Gloat Skills foundation > File Download API
  phrasing_intents:
  - id: list_downloadable_files_api_v2__company__file_download_files_get
    intent: List downloadable files
    question: Which files are available to download for a given file type?
  - id: get_last_file_download_url_api_v2__company__file_download_files_latest_download_url_get
    intent: Get the download URL of the latest file
    question: Where do I get a link to download the most recent file of a given type?
  - id: get_file_download_url_api_v2__company__file_download_files__task_id__download_url_get
    intent: Get a file download task's URL
    question: How do I get the download link for a file download task I started?
  - id: trigger_file_download_api_v2__company__file_download_trigger_post
    intent: Start a file download task
    question: How do I kick off a file download that takes a while to generate?
  phrasing_ops: 4
  slug: gloat-skills-foundation-file-download-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Skills Inventory > Users API from Gloat — 1 operation(s) for skills inventory > users.
  name: Gloat Skills Inventory > Users API
  phrasing_intents:
  - id: get_users_list_api_v2__company__skills_inventory_users_post
    intent: List users in the skills inventory
    question: Which users have skills inventory records?
  phrasing_ops: 1
  slug: gloat-skills-inventory-users-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Stats API from Gloat — 1 operation(s) for stats.
  name: Gloat Stats API
  phrasing_intents:
  - id: get_tag_usage_api_v2__company__v1_stats_tag_usage_post
    intent: Count how often skills are used
    question: How many times is each skill used across job families, codes and titles?
  phrasing_ops: 1
  slug: gloat-stats-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: Employee operations
  name: Gloat User API
  phrasing_intents:
  - id: listUsers
    intent: List user IDs
    question: How do I get the IDs of users with a certain status?
  - id: userUpsert
    intent: Create or update users
    question: How do I add new users to Gloat?
  - id: patchUsers
    intent: Update user statuses or custom fields in bulk
    question: Can I change the status or custom fields of several existing users in one request?
  - id: userActivate
    intent: Activate a user
    question: How do I activate a user who hasn't onboarded yet?
  - id: getGloatCVByUserAndJob
    intent: Get a user's CV for a job
    question: How do I get a candidate's CV for a specific requisition?
  phrasing_ops: 5
  slug: gloat-user-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The User Profile API from Gloat — 1 operation(s) for user profile.
  name: Gloat User Profile API
  phrasing_intents:
  - id: postUserProfileTraining
    intent: Upload a user's training records
    question: How do I record a new training session for a user?
  phrasing_ops: 1
  slug: gloat-user-profile-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The User Skills API from Gloat — 1 operation(s) for user skills.
  name: Gloat User Skills API
  phrasing_intents:
  - id: getUserSkills
    intent: Get skills for users
    question: What skills do a list of users have?
  - id: postUserSkills
    intent: Upsert user skills and evaluations
    question: How do I set or update skills and evaluations for users?
  phrasing_ops: 2
  slug: gloat-user-skills-api
- baseURL: https://{company_slug}.gloat.com/api
  baseurl_source: declared
  description: The Users API from Gloat — 2 operation(s) for users.
  name: Gloat Users API
  phrasing_intents:
  - id: get_user_api_authorization_v1_users__user_id__get
    intent: Get a user's permissions and roles
    question: What roles and group ids does a user have?
  - id: get_applications_for_users_api_company_v1_users_applications_post
    intent: Get applications assigned to users
    question: Which applications are assigned to a list of users?
  phrasing_ops: 2
  slug: gloat-users-api
artifact_total: 125
asyncapis:
- description: ''
  name: Gloat Webhooks
  slug: gloat-webhooks
common:
- group: other
  href: https://artifacts.apis.io/gloat/capabilities/gloat-capability-edges.yml
  title: Gloat Business Capability Map
  type: CapabilityMap
  url: capabilities/gloat-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gloat/agentic-access/gloat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gloat-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gloat/rules/gloat-rules.yml
  title: ''
  type: Spectral
  url: rules/gloat-rules.yml
- group: design
  href: https://artifacts.apis.io/gloat/json-ld/gloat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gloat-context.jsonld
- group: design
  href: https://artifacts.apis.io/gloat/vocabulary/gloat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gloat-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gloat/errors/gloat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gloat-problem-types.yml
- group: other
  href: https://artifacts.apis.io/gloat/hosts/gloat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gloat-hosts.yml
- group: other
  href: https://artifacts.apis.io/gloat/vendors/gloat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gloat-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://gloat.com/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://gloat.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.gloat.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.gloat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.gloat.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.gloat.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.gloat.com/docs/using-gloat-apis
- group: auth
  href: https://artifacts.apis.io/gloat/authentication/gloat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gloat-authentication.yml
- group: agent
  href: https://artifacts.apis.io/gloat/llms/gloat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gloat-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://gloat.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gloat.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gloat.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gloat.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://compliance.gloat.com/
- group: auth
  title: ''
  type: Compliance
  url: https://gloat.com/security-and-compliance/
- group: design
  href: https://artifacts.apis.io/gloat/conformance/gloat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gloat-conformance.yml
- group: design
  href: https://artifacts.apis.io/gloat/lifecycle/gloat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gloat-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gloat/conventions/gloat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gloat-conventions.yml
- group: design
  href: https://artifacts.apis.io/gloat/data-model/gloat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gloat-data-model.yml
- group: start
  href: https://artifacts.apis.io/gloat/sandbox/gloat-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gloat-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/gloat/mcp/gloat-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gloat-mcp.yml
- group: design
  href: https://artifacts.apis.io/gloat/asyncapi/gloat-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gloat-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/gloat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/gloat/security/gloat-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gloat-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gloat/security/gloat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gloat-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gloat/terms/gloat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gloat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gloat/privacy/gloat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gloat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gloat/compliance/gloat-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gloat-compliance.yml
- group: other
  href: https://artifacts.apis.io/gloat/eligibility/gloat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gloat-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gloat/ai-preferences/gloat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gloat-ai-preferences.yml
created: '2026-07-17'
description: 'Gloat is an AI-native workforce orchestration and talent-marketplace platform. Its developer APIs let enterprises connect HR, learning, and skills data to Gloat: syncing users, jobs, projects, candidacies, and learning items, and maintaining a skills-and-job-architecture ontology (the Skills Foundation) of job families, job codes, and position titles. The platform also exposes RBAC authorization (roles, groups, permissions, access rules), certifications, applications, analytics embeds, and outbound sync webhooks. Customer APIs authenticate with a client-credentials JWT; Talent Marketplace APIs use an X-Gloat-API-Key header. All hosts are per-tenant at https://{company_slug}.gloat.com/api.'
image: https://www.gloat.com/favicon.ico
json_schemas:
- name: AccessRuleResponse
  property_count: 5
  slug: gloat-access-rule-response
- name: AnalyticsConfig
  property_count: 1
  slug: gloat-analytics-config
- name: AnalyticsEmbedUrl
  property_count: 2
  slug: gloat-analytics-embed-url
- name: ApiKeyGetResponse
  property_count: 7
  slug: gloat-api-key-get-response
- name: ApiKeyRead
  property_count: 7
  slug: gloat-api-key-read
- name: ApplicationFileStatusResponse
  property_count: 12
  slug: gloat-application-file-status-response
- name: ApplicationGetSchema
  property_count: 11
  slug: gloat-application-get-schema
- name: Body_create_ontology_api_v2__company__management_console_ontologies_post
  property_count: 1
  slug: gloat-body-create-ontology-api-v2-company-management-console-ontologies-post
- name: Body_get_users_list_api_v2__company__skills_inventory_users_post
  property_count: 5
  slug: gloat-body-get-users-list-api-v2-company-skills-inventory-users-post
- name: Body_trigger_file_download_api_v2__company__file_download_trigger_post
  property_count: 1
  slug: gloat-body-trigger-file-download-api-v2-company-file-download-trigger-post
- name: Body_update_job_family_description_api_v2__company__job_architecture_job_families__job_family_id__description_put
  property_count: 1
  slug: gloat-body-update-job-family-description-api-v2-company-job-architecture-job-families-job-family-id-description-put
- name: Body_update_preferred_ontologies_api_v2__company__management_console_ontologies_preferred_put
  property_count: 1
  slug: gloat-body-update-preferred-ontologies-api-v2-company-management-console-ontologies-preferred-put
- name: BulkTaskAutomationStatusRequest
  property_count: 1
  slug: gloat-bulk-task-automation-status-request
- name: BulkTaskAutomationStatusResponse
  property_count: 3
  slug: gloat-bulk-task-automation-status-response
- name: Candidacy
  property_count: 3
  slug: gloat-candidacy-data-object
- name: candidacy_id_data
  property_count: 0
  slug: gloat-candidacy-id-data
- name: Candidacy
  property_count: 6
  slug: gloat-candidacy-outbound-object-get
- name: Candidacy
  property_count: 7
  slug: gloat-candidacy-outbound-object-post
- name: candidacy_response
  property_count: 1
  slug: gloat-candidacy-response
- name: Candidacy Status Object
  property_count: 6
  slug: gloat-candidacy-status-object
- name: candidacy_status_response
  property_count: 3
  slug: gloat-candidacy-status-response
- name: CertificationGetData
  property_count: 8
  slug: gloat-certification-get-data
- name: DagTriggerResponseModel
  property_count: 2
  slug: gloat-dag-trigger-response-model
- name: DescriptionResponse
  property_count: 2
  slug: gloat-description-response
- name: DownloadURLRead
  property_count: 1
  slug: gloat-download-urlread
- name: FileDownloadRead
  property_count: 5
  slug: gloat-file-download-read
- name: function_object
  property_count: 3
  slug: gloat-function-object
- name: GroupResponse
  property_count: 7
  slug: gloat-group-response
- name: IdentityProviderData
  property_count: 6
  slug: gloat-identity-provider-data
- name: JobBuilderSuggestions
  property_count: 2
  slug: gloat-job-builder-suggestions
- name: JobCodeCreate
  property_count: 19
  slug: gloat-job-code-create
- name: JobCodeRead
  property_count: 27
  slug: gloat-job-code-read
- name: JobCodeWrite
  property_count: 19
  slug: gloat-job-code-write
- name: job_detail_object
  property_count: 1
  slug: gloat-job-detail-object
- name: JobFamiliesPaginationResponse
  property_count: 4
  slug: gloat-job-families-pagination-response
- name: JobFamilyRead
  property_count: 11
  slug: gloat-job-family-read
- name: JobFamilyWrite
  property_count: 7
  slug: gloat-job-family-write
- name: job_object
  property_count: 26
  slug: gloat-job-object
- name: JobTitleRead
  property_count: 16
  slug: gloat-job-title-read
- name: JobTitleWrite
  property_count: 13
  slug: gloat-job-title-write
- name: learning_item
  property_count: 25
  slug: gloat-learning-item
- name: ListOntologiesResponse
  property_count: 1
  slug: gloat-list-ontologies-response
- name: location_object
  property_count: 11
  slug: gloat-location-object
- name: PaginatedAPIResponse[AccessRuleResponse]
  property_count: 4
  slug: gloat-paginated-apiresponse-access-rule-response
- name: PaginatedAPIResponse[dict]
  property_count: 4
  slug: gloat-paginated-apiresponse-dict
- name: PermissionsListResponse
  property_count: 0
  slug: gloat-permissions-list-response
- name: post_skill
  property_count: 2
  slug: gloat-post-skill
- name: PresignedIntegrationUploadRequest
  property_count: 1
  slug: gloat-presigned-integration-upload-request
- name: PresignedIntegrationUploadResponse
  property_count: 6
  slug: gloat-presigned-integration-upload-response
- name: PresignedUrlsAllResponseModel
  property_count: 3
  slug: gloat-presigned-urls-all-response-model
- name: PresignedUrlsResponseModel
  property_count: 1
  slug: gloat-presigned-urls-response-model
- name: Project
  property_count: 15
  slug: gloat-project-object
- name: project_role_object
  property_count: 21
  slug: gloat-project-role-object
- name: rbac_role
  property_count: 5
  slug: gloat-rbac-role
- name: RoleGetResponse
  property_count: 8
  slug: gloat-role-get-response
- name: RoleRequestBody
  property_count: 4
  slug: gloat-role-request-body
- name: RoleResponse
  property_count: 8
  slug: gloat-role-response
- name: search_response
  property_count: 1
  slug: gloat-search-response
- name: SimpleRetrievalRequest
  property_count: 6
  slug: gloat-simple-retrieval-request
- name: skill_for_all_ontologies
  property_count: 0
  slug: gloat-skill-for-all-ontologies
- name: skill
  property_count: 5
  slug: gloat-skill
- name: SuggestJobCodeRequest
  property_count: 4
  slug: gloat-suggest-job-code-request
- name: TagUsageCountRequest
  property_count: 1
  slug: gloat-tag-usage-count-request
- name: TagUsageCountResponse
  property_count: 1
  slug: gloat-tag-usage-count-response
- name: training
  property_count: 5
  slug: gloat-training
- name: UserApplicationsListSchema
  property_count: 6
  slug: gloat-user-applications-list-schema
- name: user_object
  property_count: 31
  slug: gloat-user-object
- name: UserResponse
  property_count: 4
  slug: gloat-user-response
- name: user_role_assignment
  property_count: 4
  slug: gloat-user-role-assignment
- name: user_roles_and_groups
  property_count: 2
  slug: gloat-user-roles-and-groups
- name: user_skills_list
  property_count: 0
  slug: gloat-user-skills-list
- name: user_skills
  property_count: 1
  slug: gloat-user-skills
- name: UsersApplicationsRequestBody
  property_count: 1
  slug: gloat-users-applications-request-body
- name: UsersPaginationResponse
  property_count: 4
  slug: gloat-users-pagination-response
- name: XApiActionResult
  property_count: 5
  slug: gloat-xapi-action-result
- name: XApiStatement
  property_count: 5
  slug: gloat-xapi-statement
jsonld:
- class_count: 120
  name: Gloat Context
  property_count: 239
  slug: gloat-context
layout: provider
modified: '2026-10-06'
name: Gloat
nav: Providers
network: true
overview: 'Gloat publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Access Rules API, Admin console access API, Analytics API, and 36 more. Tagged areas include Company, Artificial Intelligence, Human Resources, Talent Marketplace, and Skills.


  The Gloat catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Gloat''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, sandbox, and 32 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Gloat API Rules
  rule_count: 11
  severity_counts:
    error: 6
    hint: 0
    info: 2
    warn: 3
  slug: gloat-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 18.8
      score: 20.3
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 52.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.65
  coverage:
    artifact_dirs: 37
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 75.2
    developer_ergonomics: 52.9
    discoverability: 80.4
    operational_transparency: 21.4
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 38
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/gloat/gloat-2026-07-25T215912.png
security:
- kind: authentication
  name: Gloat Authentication
  slug: gloat-authentication
  summary_line: oauth2/apiKey/http · 2 schemes
- kind: domain-security
  name: Gloat Domain Security
  slug: gloat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Gloat Trust Center
  slug: gloat-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001, ISO/IEC 27017, ISO/IEC 27018, GDPR, CSA / Cloud Controls Matrix (CCM)
skill_count: 3
skills:
- name: Discover opportunities and recommendations
  slug: gloat-discover-opportunities
  url: https://artifacts.apis.io/gloat/skills/gloat-discover-opportunities.md
- name: Manage the Skills Foundation job architecture
  slug: gloat-manage-job-architecture
  url: https://artifacts.apis.io/gloat/skills/gloat-manage-job-architecture.md
- name: Sync workforce data into Gloat
  slug: gloat-sync-workforce-data
  url: https://artifacts.apis.io/gloat/skills/gloat-sync-workforce-data.md
slug: gloat
tags:
- Company
- Artificial Intelligence
- Human Resources
- Talent Marketplace
- Skills
- Workforce
- Internal Mobility
website: https://www.gloat.com/
---
