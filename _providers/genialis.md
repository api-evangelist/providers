---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: false
    event_surface_described: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 140
  human_in_the_loop: 4
  name: Genialis Agentic Access
  operation_count: 254
  slug: genialis-agentic-access
  summary_line: 254 operations · 140 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.genialis.com
  baseurl_source: declared
  conformant_ops: 2
  description: The about API from Genialis — 3 operation(s) for about.
  name: Genialis About API
  phrasing_intents:
  - id: about_process_resources_retrieve
    intent: List the installed platform resources
    question: Which resources are installed on my Genialis platform?
  - id: about_resdk_minimal_supported_version_retrieve
    intent: Get the minimum resdk version
    question: What is the minimum resdk version my client must use?
  - id: about_versions_retrieve
    intent: List installed package versions
    question: Which versions of the Genialis packages are installed?
  phrasing_ops: 3
  slug: genialis-about-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The health_check API from Genialis — 1 operation(s) for health_check.
  name: Genialis Health Check API
  phrasing_intents:
  - id: health_check_retrieve
    intent: Check database and Redis health
    question: Is the database and Redis up?
  phrasing_ops: 1
  slug: genialis-health-check-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The rest-auth API from Genialis — 6 operation(s) for rest-auth.
  name: Genialis Rest Auth API
  phrasing_intents:
  - id: rest_auth_login_create
    intent: Log in with email and password
    question: How do I log in to the platform with my email and password?
  - id: rest_auth_logout_create
    intent: Log out the current user
    question: How do I log myself out of the platform?
  - id: rest_auth_password_change_create
    intent: Change my password
    question: How do I change my password?
  - id: rest_auth_password_reset_create
    intent: Request a password reset
    question: How do I reset my forgotten password?
  - id: rest_auth_password_reset_confirm_create
    intent: Confirm a password reset link
    question: How do I confirm a password reset link and set the new password?
  - id: rest_auth_user_retrieve
    intent: Get my user profile
    question: What username, email and name are on my account?
  - id: rest_auth_user_update
    intent: Update my user profile
    question: How do I change my username and email on my account?
  - id: rest_auth_user_partial_update
    intent: Edit some user profile fields
    question: Can I change just my first name or last name?
  phrasing_ops: 8
  slug: genialis-rest-auth-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  conformant_ops: 1
  description: The saml-auth API from Genialis — 3 operation(s) for saml-auth.
  name: Genialis Saml Auth API
  phrasing_intents:
  - id: saml_auth_api_login_create
    intent: Start an automatic SAML login
    question: How do I log in to the platform with email and password?
  - id: saml_auth_remote_login_auth_id_retrieve
    intent: Generate a remote login auth_id token
    question: How do I get a secure auth_id token for remote login?
  - id: saml_auth_remote_login_poll_retrieve
    intent: Poll remote login status
    question: How do I check whether a remote SAML login has finished?
  phrasing_ops: 3
  slug: genialis-saml-auth-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Annotation API from Genialis — 1 operation(s) for annotation.
  name: Genialis Annotation API
  phrasing_intents:
  - id: api_annotation_retrieve
    intent: Download an annotation template
    question: How do I download an empty template for a given annotation type?
  - id: api_annotation_create
    intent: Annotate samples with an uploaded file
    question: How do I upload an annotation file to annotate samples?
  phrasing_ops: 2
  slug: genialis-annotation-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Annotation Field API from Genialis — 2 operation(s) for annotation field.
  name: Genialis Annotation Field API
  phrasing_intents:
  - id: api_annotation_field_list
    intent: List annotation fields
    question: Which annotation fields are defined in a collection?
  - id: api_annotation_field_retrieve
    intent: Get an annotation field
    question: What type and label does a specific annotation field have?
  phrasing_ops: 2
  slug: genialis-annotation-field-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Annotation Preset API from Genialis — 3 operation(s) for annotation preset.
  name: Genialis Annotation Preset API
  phrasing_intents:
  - id: api_annotation_preset_list
    intent: List annotation presets
    question: Which annotation presets are available for annotating data?
  - id: api_annotation_preset_create
    intent: Create an annotation preset
    question: How do I create a new annotation preset with a set of fields?
  - id: api_annotation_preset_retrieve
    intent: Get an annotation preset
    question: What fields does a particular annotation preset define?
  - id: api_annotation_preset_update
    intent: Replace an annotation preset
    question: How do I overwrite an existing annotation preset with new fields?
  - id: api_annotation_preset_partial_update
    intent: Change some fields of an annotation preset
    question: Can I rename an annotation preset without resending all its fields?
  - id: api_annotation_preset_permissions_retrieve
    intent: Get an annotation preset's permissions
    question: Who has permission to view or edit an annotation preset?
  - id: api_annotation_preset_permissions_create
    intent: Set permissions on an annotation preset
    question: How do I share an annotation preset with a user or group?
  phrasing_ops: 7
  slug: genialis-annotation-preset-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Annotation Value API from Genialis — 2 operation(s) for annotation value.
  name: Genialis Annotation Value API
  phrasing_intents:
  - id: api_annotation_value_list
    intent: List annotation values
    question: Which annotation values exist?
  - id: api_annotation_value_create
    intent: Create an annotation value
    question: How do I add a value to a field on an entity?
  - id: api_annotation_value_retrieve
    intent: Get an annotation value
    question: How do I read one annotation value by ID?
  - id: api_annotation_value_update
    intent: Replace an annotation value
    question: How do I overwrite an existing annotation value?
  - id: api_annotation_value_partial_update
    intent: Update a label on an annotation value
    question: How do I change the label on an annotation value?
  - id: api_annotation_value_destroy
    intent: Delete an annotation value
    question: How do I delete an annotation value?
  phrasing_ops: 6
  slug: genialis-annotation-value-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The App State API from Genialis — 2 operation(s) for app state.
  name: Genialis App State API
  phrasing_intents:
  - id: api_app_state_create
    intent: Create an app state record
    question: How do I save an app state record with its state and contributor?
  - id: api_app_state_retrieve
    intent: Get an app state record
    question: What state is stored in an app state record?
  phrasing_ops: 2
  slug: genialis-app-state-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Base API from Genialis — 2 operation(s) for base.
  name: Genialis Base API
  phrasing_intents:
  - id: api_base_csrf_retrieve
    intent: Get a CSRF token for the web app
    question: Where do I get a CSRF cookie for the Genialis web interface?
  - id: api_base_data_usage_retrieve
    intent: Get data usage for the web app
    question: How much data is the web app using?
  phrasing_ops: 2
  slug: genialis-base-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Basespace API from Genialis — 12 operation(s) for basespace.
  name: Genialis Basespace API
  phrasing_intents:
  - id: api_basespace_callback_retrieve
    intent: Complete the BaseSpace OAuth callback
    question: How does my app finish the BaseSpace OAuth flow after the user logs in?
  - id: api_basespace_current_user_retrieve
    intent: Get the logged-in BaseSpace user
    question: Which BaseSpace user is my app logged in as?
  - id: api_basespace_files_retrieve
    intent: List files in a BaseSpace sample
    question: What files are in a BaseSpace sample?
  - id: api_basespace_logout_url_retrieve
    intent: Get the BaseSpace logout URL
    question: Where do I send a user to log them out of BaseSpace?
  - id: api_basespace_oauth_browse_url_retrieve
    intent: Get the BaseSpace browse permissions URL
    question: What URL requests BaseSpace browse permissions?
  - id: api_basespace_oauth_read_projects_url_retrieve
    intent: Get the BaseSpace read-projects permissions URL
    question: What URL requests BaseSpace read-projects permissions?
  - id: api_basespace_projects_retrieve
    intent: List my BaseSpace projects
    question: Which BaseSpace projects do I have access to?
  - id: api_basespace_read_projects_handle_retrieve
    intent: Get a handle to read BaseSpace projects
    question: How do I get a secret handle to read BaseSpace projects?
  phrasing_ops: 12
  slug: genialis-basespace-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Basket API from Genialis — 17 operation(s) for basket.
  name: Genialis Basket API
  phrasing_intents:
  - id: api_basket_create
    intent: Create a sample basket
    question: How do I create a new basket to hold samples?
  - id: api_basket_retrieve
    intent: Get a basket
    question: What samples and sources are in a particular basket?
  - id: api_basket_add_samples_create
    intent: Add samples to a basket
    question: How do I add new samples to an existing basket?
  - id: api_basket_breadcrumbs_list
    intent: List breadcrumbs in a basket
    question: What breadcrumbs have been added to a basket?
  - id: api_basket_clone_create
    intent: Clone a basket
    question: How do I make a copy of a basket?
  - id: api_basket_data_types_retrieve
    intent: List data types in a basket
    question: Which data types are in a basket?
  - id: api_basket_deselect_samples_create
    intent: Deselect samples in a basket
    question: How do I deselect samples I selected by mistake?
  - id: api_basket_empty_basket_create
    intent: Empty a basket
    question: How do I clear all samples out of a basket?
  phrasing_ops: 17
  slug: genialis-basket-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Billingaccount API from Genialis — 4 operation(s) for billingaccount.
  name: Genialis Billingaccount API
  phrasing_intents:
  - id: api_billingaccount_list
    intent: List billing accounts
    question: Which billing accounts exist in my Genialis account?
  - id: api_billingaccount_retrieve
    intent: Get a billing account
    question: What are the details of one billing account?
  - id: api_billingaccount_collection_create
    intent: Assign a collection to a billing account
    question: How do I assign a collection to a billing account?
  - id: api_billingaccount_estimated_usage_list
    intent: List estimated usage for a billing account
    question: How much is estimated to cost for a billing account?
  phrasing_ops: 4
  slug: genialis-billingaccount-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Billingstatistics API from Genialis — 3 operation(s) for billingstatistics.
  name: Genialis Billingstatistics API
  phrasing_intents:
  - id: api_billingstatistics_billing_accounts_usage_list
    intent: Get usage statistics for billing accounts
    question: What were the minimum, maximum and average usage numbers for my billing account?
  - id: api_billingstatistics_collections_usage_list
    intent: Get usage statistics for collections
    question: How much storage did each collection use over a date range?
  - id: api_billingstatistics_excel_report_retrieve
    intent: Download a storage usage Excel report
    question: Can I download a monthly storage usage report as an Excel file?
  phrasing_ops: 3
  slug: genialis-billingstatistics-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Collection API from Genialis — 11 operation(s) for collection.
  name: Genialis Collection API
  phrasing_intents:
  - id: api_collection_list
    intent: List collections
    question: Which collections have been created by a particular contributor?
  - id: api_collection_create
    intent: Create a collection
    question: How do I create a new collection with a name and description?
  - id: api_collection_retrieve
    intent: Get a collection
    question: What are the details of one collection?
  - id: api_collection_update
    intent: Replace a collection's details
    question: How do I overwrite a collection's name, description and tags in one call?
  - id: api_collection_partial_update
    intent: Update a collection's fields
    question: Can I change just a collection's name or tags without resending everything?
  - id: api_collection_destroy
    intent: Delete a collection
    question: How do I delete a collection?
  - id: api_collection_permissions_retrieve
    intent: Get a collection's permissions
    question: Who has access to a collection and what permissions do they hold?
  - id: api_collection_permissions_create
    intent: Set permissions on a collection
    question: How do I grant a user or group edit access to a collection?
  phrasing_ops: 16
  slug: genialis-collection-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Community API from Genialis — 1 operation(s) for community.
  name: Genialis Community API
  phrasing_intents:
  - id: api_community_list
    intent: List community objects
    question: Which community objects exist in the platform?
  phrasing_ops: 1
  slug: genialis-community-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Configuration API from Genialis — 2 operation(s) for configuration.
  name: Genialis Configuration API
  phrasing_intents:
  - id: api_configuration_list
    intent: List API configuration objects
    question: Which API configuration objects exist in my community?
  - id: api_configuration_retrieve
    intent: Get API configuration for a community
    question: What API configuration is set up for a community?
  phrasing_ops: 2
  slug: genialis-configuration-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Data API from Genialis — 13 operation(s) for data.
  name: Genialis Data API
  phrasing_intents:
  - id: api_data_list
    intent: List data objects
    question: Which data objects have a given status, like processing or error?
  - id: api_data_create
    intent: Create a data object
    question: How do I create a new data object with its own process and status?
  - id: api_data_retrieve
    intent: Get a data object
    question: What are the details of one data object?
  - id: api_data_update
    intent: Replace a data object
    question: How do I overwrite a data object's full record?
  - id: api_data_partial_update
    intent: Update fields of a data object
    question: Can I change just the status of a data object without resending everything?
  - id: api_data_destroy
    intent: Delete a data object
    question: How do I delete a data object?
  - id: api_data_children_retrieve
    intent: List children of a data object
    question: What child objects belong to a given data object?
  - id: api_data_parents_list
    intent: List parents of a data object
    question: Which parent objects link to a given data object?
  phrasing_ops: 18
  slug: genialis-data-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Descriptorschema API from Genialis — 3 operation(s) for descriptorschema.
  name: Genialis Descriptorschema API
  phrasing_intents:
  - id: api_descriptorschema_list
    intent: List descriptor schemas
    question: Which descriptor schemas exist in Genialis?
  - id: api_descriptorschema_retrieve
    intent: Get a descriptor schema
    question: What does a specific descriptor schema contain?
  - id: api_descriptorschema_permissions_retrieve
    intent: Get a descriptor schema's permissions
    question: Who has access to a descriptor schema?
  - id: api_descriptorschema_permissions_create
    intent: Set permissions on a descriptor schema
    question: How do I share a descriptor schema with a user or group?
  phrasing_ops: 4
  slug: genialis-descriptorschema-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Group API from Genialis — 4 operation(s) for group.
  name: Genialis Group API
  phrasing_intents:
  - id: api_group_list
    intent: List user groups
    question: Which user groups exist in Genialis?
  - id: api_group_create
    intent: Create a user group
    question: How do I create a new group of users?
  - id: api_group_update
    intent: Replace a user group's users
    question: How do I overwrite the users in a group?
  - id: api_group_partial_update
    intent: Add or remove users from a group
    question: How do I add users to an existing group?
  - id: api_group_add_users_create
    intent: Add users to a group by user ID
    question: How do I add several people to a Genialis group using their user IDs in a single call?
  - id: api_group_remove_users_create
    intent: Remove users from a group by user ID
    question: How can I take several members out of a Genialis group by their user IDs at once?
  phrasing_ops: 6
  slug: genialis-group-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Kb API from Genialis — 5 operation(s) for kb.
  name: Genialis Kb API
  phrasing_intents:
  - id: api_kb_feature_list
    intent: Search the knowledge base for features
    question: How do I find a gene or transcript in the knowledge base by name?
  - id: api_kb_feature_create
    intent: Create a feature in the knowledge base
    question: How do I add a new gene to the knowledge base?
  - id: api_kb_feature_paste_create
    intent: Paste genes from aliases to a source
    question: Can I paste a list of gene aliases into the knowledge base for a species?
  - id: api_kb_feature_search_list
    intent: Search knowledge base features
    question: Which genes match a species and source in the knowledge base?
  - id: api_kb_feature_search_create
    intent: Search the knowledge base for features by attributes
    question: Can I search features in the knowledge base by name and species?
  - id: api_kb_feature_search_paste_create
    intent: Paste genes from aliases into the feature search
    question: Can I paste gene aliases into the feature search endpoint?
  - id: api_kb_mapping_search_list
    intent: Search knowledge base mappings by source and target
    question: Which cross-database mappings exist between two species?
  - id: api_kb_mapping_search_create
    intent: Create a knowledge base mapping
    question: How do I record a cross-database mapping between two species?
  phrasing_ops: 8
  slug: genialis-kb-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Modules API from Genialis — 17 operation(s) for modules.
  name: Genialis Modules API
  phrasing_intents:
  - id: api__modules_differential_expression_geneset_search_list
    intent: Search combined differential expression and gene set results
    question: Can I search differential expression results and gene sets together by gene list?
  - id: api__modules_differential_expression_geneset_search_create
    intent: Search differential expression and gene sets by POST
    question: How do I search differential expression results and gene sets together with a POST request?
  - id: api__modules_differential_expression_list_list
    intent: List differential expression results
    question: Which differential expression results exist for a species?
  - id: api__modules_differential_expression_list_create
    intent: Create a differential expression result list
    question: How do I get a list of differential expression results for a basket?
  - id: api__modules_gene_list_list_list
    intent: List a gene list by data object
    question: How do I get the genes in a gene list data object?
  - id: api__modules_gene_list_list_by_ids_list
    intent: Look up genes by ID
    question: How do I fetch gene features by a list of gene IDs?
  - id: api__modules_gene_list_list_by_ids_create
    intent: Look up genes by ID with a POST
    question: How do I fetch gene features by ID using a POST request?
  - id: api__modules_jbrowse_genome_list
    intent: Get JBrowse reference sequence for a sample
    question: How do I get the reference sequence for a sample to load in JBrowse?
  phrasing_ops: 24
  slug: genialis-modules-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Prediction Field API from Genialis — 2 operation(s) for prediction field.
  name: Genialis Prediction Field API
  phrasing_intents:
  - id: api_prediction_field_list
    intent: List prediction fields
    question: How do I list the prediction fields in a collection?
  - id: api_prediction_field_create
    intent: Create a prediction field
    question: How do I add a new prediction field to a group?
  - id: api_prediction_field_retrieve
    intent: Get a prediction field
    question: What inputs and label does a specific prediction field have?
  - id: api_prediction_field_update
    intent: Replace a prediction field
    question: How do I overwrite a prediction field's inputs and label?
  - id: api_prediction_field_partial_update
    intent: Change some fields of a prediction field
    question: Can I make a prediction field optional without recreating it?
  - id: api_prediction_field_destroy
    intent: Delete a prediction field
    question: Can I delete a prediction field I no longer use?
  phrasing_ops: 6
  slug: genialis-prediction-field-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Prediction Group API from Genialis — 2 operation(s) for prediction group.
  name: Genialis Prediction Group API
  phrasing_intents:
  - id: api_prediction_group_list
    intent: List prediction groups
    question: Which prediction groups exist in my Genialis account?
  - id: api_prediction_group_create
    intent: Create a prediction group
    question: How do I create a prediction group with a label and sort order?
  - id: api_prediction_group_retrieve
    intent: Get a prediction group
    question: What label and sort order does a specific prediction group have?
  - id: api_prediction_group_update
    intent: Replace a prediction group
    question: How do I overwrite a prediction group's label and sort order?
  - id: api_prediction_group_partial_update
    intent: Change a prediction group's label or sort order
    question: Can I change just the label of a prediction group?
  - id: api_prediction_group_destroy
    intent: Delete a prediction group
    question: How do I delete a prediction group?
  phrasing_ops: 6
  slug: genialis-prediction-group-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Prediction Preset API from Genialis — 3 operation(s) for prediction preset.
  name: Genialis Prediction Preset API
  phrasing_intents:
  - id: api_prediction_preset_list
    intent: List prediction presets
    question: Which prediction presets are available to me?
  - id: api_prediction_preset_create
    intent: Create a prediction preset
    question: How do I save a new prediction preset?
  - id: api_prediction_preset_retrieve
    intent: Get a prediction preset
    question: How do I view one prediction preset?
  - id: api_prediction_preset_update
    intent: Replace a prediction preset
    question: How do I overwrite a prediction preset's fields?
  - id: api_prediction_preset_partial_update
    intent: Update a prediction preset's fields
    question: Can I change just the fields of a prediction preset?
  - id: api_prediction_preset_destroy
    intent: Delete a prediction preset
    question: How do I delete a prediction preset?
  - id: api_prediction_preset_permissions_retrieve
    intent: Get a preset's permissions
    question: Who has access to a prediction preset?
  - id: api_prediction_preset_permissions_create
    intent: Share a prediction preset
    question: How do I share a prediction preset with a user or group?
  phrasing_ops: 8
  slug: genialis-prediction-preset-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Prediction Value API from Genialis — 2 operation(s) for prediction value.
  name: Genialis Prediction Value API
  phrasing_intents:
  - id: api_prediction_value_list
    intent: List prediction values
    question: Which predictive values were generated for a given field?
  - id: api_prediction_value_create
    intent: Create a prediction value
    question: How do I add a prediction value for a field on an entity?
  - id: api_prediction_value_retrieve
    intent: Get a prediction value
    question: How do I read one prediction value?
  - id: api_prediction_value_update
    intent: Replace a prediction value
    question: How do I overwrite a prediction value completely?
  - id: api_prediction_value_partial_update
    intent: Edit a prediction value
    question: Can I change just the value of a prediction value?
  - id: api_prediction_value_destroy
    intent: Delete a prediction value
    question: How do I delete a prediction value?
  phrasing_ops: 6
  slug: genialis-prediction-value-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Process API from Genialis — 4 operation(s) for process.
  name: Genialis Process API
  phrasing_intents:
  - id: api_process_list
    intent: List process templates
    question: Which process templates are available to me?
  - id: api_process_create
    intent: Create a process template
    question: How do I create a new process template?
  - id: api_process_retrieve
    intent: Get a process template
    question: What are the details of a process template?
  - id: api_process_permissions_retrieve
    intent: Get a process template's permissions
    question: Who has permissions on a process template?
  - id: api_process_permissions_create
    intent: Set permissions on a process template
    question: How do I share a process template with a group?
  - id: api_process_slug_exists_retrieve
    intent: Check if a process template slug is taken
    question: Is a process template slug already in use?
  phrasing_ops: 6
  slug: genialis-process-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Relation API from Genialis — 2 operation(s) for relation.
  name: Genialis Relation API
  phrasing_intents:
  - id: api_relation_list
    intent: List relation objects
    question: Which relations have a given descriptor schema?
  - id: api_relation_create
    intent: Create a relation object
    question: How do I create a relation between a descriptor and a collection?
  - id: api_relation_retrieve
    intent: Get a relation object
    question: How do I look up one relation by ID?
  - id: api_relation_update
    intent: Replace a relation object
    question: How do I overwrite a relation's descriptor and partitions?
  - id: api_relation_partial_update
    intent: Edit some fields of a relation
    question: Can I change just the descriptor of a relation?
  - id: api_relation_destroy
    intent: Delete a relation object
    question: How do I delete a relation?
  phrasing_ops: 6
  slug: genialis-relation-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Resdk Minimal Supported Version API from Genialis — 1 operation(s) for resdk minimal supported version.
  name: Genialis Resdk Minimal Supported Version API
  phrasing_intents:
  - id: api_resdk_minimal_supported_version_retrieve
    intent: Get the minimal resdk version
    question: Which version of the resdk is the minimum supported?
  phrasing_ops: 1
  slug: genialis-resdk-minimal-supported-version-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Sample API from Genialis — 11 operation(s) for sample.
  name: Genialis Sample API
  phrasing_intents:
  - id: api_sample_list
    intent: List sample collections
    question: Which sample collections do I have access to?
  - id: api_sample_create
    intent: Create a sample collection
    question: How do I create a new sample collection?
  - id: api_sample_retrieve
    intent: Get a sample collection
    question: What are the details of one sample collection?
  - id: api_sample_update
    intent: Replace a sample collection
    question: How do I fully replace a sample collection's details?
  - id: api_sample_partial_update
    intent: Update a sample collection
    question: Can I rename a collection without resending everything?
  - id: api_sample_destroy
    intent: Delete a sample collection
    question: How do I delete a sample collection?
  - id: api_sample_permissions_retrieve
    intent: Get a collection's permissions
    question: Who has access to a sample collection?
  - id: api_sample_permissions_create
    intent: Share a collection with users or groups
    question: How do I share a sample collection with a colleague?
  phrasing_ops: 16
  slug: genialis-sample-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Search Table File Columns API from Genialis — 1 operation(s) for search table file columns.
  name: Genialis Search Table File Columns API
  phrasing_intents:
  - id: api_search_table_file_columns_list
    intent: List columns of a search table file
    question: Which columns are in a search table file?
  phrasing_ops: 1
  slug: genialis-search-table-file-columns-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Storage API from Genialis — 1 operation(s) for storage.
  name: Genialis Storage API
  phrasing_intents:
  - id: api_storage_retrieve
    intent: Get a storage object
    question: How do I fetch a storage object by ID?
  phrasing_ops: 1
  slug: genialis-storage-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Task API from Genialis — 4 operation(s) for task.
  name: Genialis Task API
  phrasing_intents:
  - id: api_task_list
    intent: List background tasks
    question: Which background tasks has my user account got running?
  - id: api_task_retrieve
    intent: Get a background task
    question: How do I check the status of one background task?
  - id: api_task_subscribe_create
    intent: Subscribe to background tasks
    question: How do I get notified when background tasks finish?
  - id: api_task_unsubscribe_create
    intent: Unsubscribe from background tasks
    question: How do I stop receiving notifications about background tasks?
  phrasing_ops: 4
  slug: genialis-task-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Upload API from Genialis — 2 operation(s) for upload.
  name: Genialis Upload API
  phrasing_intents:
  - id: api_upload_config_retrieve
    intent: Get the upload configuration
    question: Which upload connector types does the platform support?
  - id: api_upload_credentials_retrieve
    intent: Get the upload credentials
    question: How do I get the credentials needed to upload data?
  phrasing_ops: 2
  slug: genialis-upload-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Upload Config API from Genialis — 1 operation(s) for upload config.
  name: Genialis Upload Config API
  phrasing_intents:
  - id: api_upload_config_retrieve_2
    intent: Get the upload configuration
    question: What type of upload connector is configured and what credentials are used?
  phrasing_ops: 1
  slug: genialis-upload-config-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The User API from Genialis — 2 operation(s) for user.
  name: Genialis User API
  phrasing_intents:
  - id: api_user_list
    intent: List users
    question: Which users belong to a particular company?
  - id: api_user_create
    intent: Create a user
    question: How do I add a new user with a password?
  - id: api_user_update
    intent: Replace a user's record
    question: How do I overwrite a user's full profile?
  - id: api_user_partial_update
    intent: Update a user's fields
    question: Can I change just a user's phone number?
  phrasing_ops: 4
  slug: genialis-user-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The User Settings API from Genialis — 2 operation(s) for user settings.
  name: Genialis User Settings API
  phrasing_intents:
  - id: api_user_settings_parameter_preset_list
    intent: List user parameter presets
    question: Which parameter presets have I saved for my processes?
  - id: api_user_settings_parameter_preset_create
    intent: Create a user parameter preset
    question: How do I save a reusable set of process parameters for myself?
  - id: api_user_settings_parameter_preset_retrieve
    intent: Get a user parameter preset
    question: What input preset does a particular parameter preset use?
  - id: api_user_settings_parameter_preset_update
    intent: Replace a user parameter preset
    question: How do I overwrite an existing parameter preset with new values?
  - id: api_user_settings_parameter_preset_partial_update
    intent: Edit fields of a user parameter preset
    question: Can I change just the name of a parameter preset without resending everything?
  - id: api_user_settings_parameter_preset_destroy
    intent: Delete a user parameter preset
    question: How do I delete a parameter preset I no longer use?
  phrasing_ops: 6
  slug: genialis-user-settings-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Usertag API from Genialis — 2 operation(s) for usertag.
  name: Genialis Usertag API
  phrasing_intents:
  - id: api_usertag_list
    intent: List user tags
    question: Which user tags have been created by a particular contributor?
  - id: api_usertag_create
    intent: Create a user tag
    question: How do I tag a user with a word like 'researcher'?
  - id: api_usertag_retrieve
    intent: Get a user tag
    question: What word and start date does a specific user tag have?
  - id: api_usertag_update
    intent: Replace a user tag
    question: How do I overwrite a user tag's word and start date in full?
  - id: api_usertag_partial_update
    intent: Edit fields of a user tag
    question: Can I change just the start date of a user tag?
  - id: api_usertag_destroy
    intent: Delete a user tag
    question: How do I remove a user tag?
  phrasing_ops: 6
  slug: genialis-usertag-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Variant Annotations API from Genialis — 1 operation(s) for variant annotations.
  name: Genialis Variant Annotations API
  phrasing_intents:
  - id: api_variant_annotations_list
    intent: List variant annotations
    question: Which variants have a given clinical significance?
  phrasing_ops: 1
  slug: genialis-variant-annotations-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Variant API from Genialis — 2 operation(s) for variant.
  name: Genialis Variant API
  phrasing_intents:
  - id: api_variant_list
    intent: List genetic variants
    question: Which variants are annotated with a given clinical significance?
  - id: api_variant_create
    intent: Create a genomic variant
    question: How do I add a new SNP to the database?
  - id: api_variant_update
    intent: Update a genomic variant
    question: How do I change the reference or alternative allele of an existing variant?
  - id: api_variant_partial_update
    intent: Edit a variant's annotation
    question: Can I change just the annotation on a variant?
  - id: api_variant_destroy
    intent: Delete a variant
    question: How do I remove a variant from the database?
  phrasing_ops: 5
  slug: genialis-variant-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Variant Calls API from Genialis — 2 operation(s) for variant calls.
  name: Genialis Variant Calls API
  phrasing_intents:
  - id: api_variant_calls_list
    intent: List variant calls
    question: Which variant calls have a genotype quality below a threshold?
  - id: api_variant_calls_create
    intent: Create a variant call
    question: How do I add a new variant call for a sample?
  - id: api_variant_calls_update
    intent: Replace a variant call
    question: How do I overwrite an existing variant call record?
  - id: api_variant_calls_partial_update
    intent: Update fields of a variant call
    question: Can I change just the genotype of an existing variant call?
  - id: api_variant_calls_destroy
    intent: Delete a variant call
    question: How do I delete a variant call I no longer need?
  phrasing_ops: 5
  slug: genialis-variant-calls-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Variant Experiment API from Genialis — 2 operation(s) for variant experiment.
  name: Genialis Variant Experiment API
  phrasing_intents:
  - id: api_variant_experiment_list
    intent: List variant experiments
    question: Which variant experiments have been run on a particular sample?
  - id: api_variant_experiment_create
    intent: Create a variant experiment
    question: How do I register a new variant experiment with its data source?
  - id: api_variant_experiment_update
    intent: Replace a variant experiment
    question: Can I overwrite a variant experiment's full record in one call?
  - id: api_variant_experiment_partial_update
    intent: Update a variant experiment
    question: Can I change just the data source of an existing variant experiment?
  - id: api_variant_experiment_destroy
    intent: Delete a variant experiment
    question: How do I delete a variant experiment?
  phrasing_ops: 5
  slug: genialis-variant-experiment-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Versions API from Genialis — 1 operation(s) for versions.
  name: Genialis Versions API
  phrasing_intents:
  - id: api_versions_retrieve
    intent: List installed Genialis package versions
    question: Which versions of the Genialis packages are installed?
  phrasing_ops: 1
  slug: genialis-versions-api
- baseURL: https://app.genialis.com
  baseurl_source: declared
  description: The Access Token API from Genialis — 2 operation(s) for access token.
  name: Genialis Access Token API
  phrasing_intents:
  - id: api_accesstoken_data_list
    intent: List data access tokens
    question: Which data access tokens have been revoked?
  - id: api_accesstoken_data_create
    intent: Create a data access token
    question: How do I create a data access token for a user with specific permissions?
  - id: api_accesstoken_data_retrieve
    intent: Get a data access token
    question: What permissions and expiry does a specific data access token have?
  - id: api_accesstoken_data_update
    intent: Replace a data access token
    question: How do I fully replace an existing data access token's permissions and expiry?
  - id: api_accesstoken_data_partial_update
    intent: Update a data access token's expiry or description
    question: Can I extend the expiry of an existing data access token without resending everything?
  - id: api_accesstoken_data_destroy
    intent: Revoke a data access token
    question: How do I revoke a data access token so it can no longer be used?
  phrasing_ops: 6
  slug: genialis-access-token-api
artifact_total: 175
common:
- group: operate
  href: https://artifacts.apis.io/genialis/lifecycle/genialis-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/genialis-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/genialis/agentic-access/genialis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/genialis-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/genialis/rules/genialis-rules.yml
  title: ''
  type: Spectral
  url: rules/genialis-rules.yml
- group: design
  href: https://artifacts.apis.io/genialis/json-ld/genialis-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/genialis-context.jsonld
- group: design
  href: https://artifacts.apis.io/genialis/vocabulary/genialis-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/genialis-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/genialis/well-known/genialis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genialis-well-known.yml
- group: other
  href: https://artifacts.apis.io/genialis/hosts/genialis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genialis-hosts.yml
- group: build
  href: https://artifacts.apis.io/genialis/integrations/genialis-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/genialis-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/genialis/vendors/genialis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genialis-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.genialis.com/team/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.genialis.com/feed/
- group: other
  href: https://artifacts.apis.io/genialis/capabilities/genialis-capability-edges.yml
  title: Genialis Business Capability Map
  type: CapabilityMap
  url: capabilities/genialis-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/genialis/overlays/genialis-base-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/genialis-base-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.genialis.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.genialis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.genialis.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.genialis.com/resdk/start.html
- group: docs
  title: ''
  type: APIReference
  url: https://app.genialis.com/api/schema
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/genialis
- group: start
  title: ''
  type: SignUp
  url: https://app.genialis.com/
- group: operate
  title: ''
  type: Support
  url: https://genialis.atlassian.net/servicedesk/customer/portal/3
- group: company
  title: ''
  type: Blog
  url: https://www.genialis.com/category/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.genialis.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.genialis.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.genialis.com/compliance/
- group: auth
  href: https://artifacts.apis.io/genialis/security/genialis-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/genialis-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/genialis/security/genialis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genialis-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/genialis/authentication/genialis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/genialis-authentication.yml
- group: build
  href: https://artifacts.apis.io/genialis/packages/genialis-packages.yml
  title: ''
  type: Packages
  url: packages/genialis-packages.yml
- group: build
  href: https://artifacts.apis.io/genialis/packages/genialis-packages.yml
  title: ''
  type: SDKs
  url: packages/genialis-packages.yml
- group: design
  href: https://artifacts.apis.io/genialis/conformance/genialis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genialis-conformance.yml
- group: design
  href: https://artifacts.apis.io/genialis/conventions/genialis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/genialis-conventions.yml
- group: design
  href: https://artifacts.apis.io/genialis/lifecycle/genialis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/genialis-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/genialis/changelog/genialis-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/genialis-changelog.yml
- group: design
  href: https://artifacts.apis.io/genialis/data-model/genialis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/genialis-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/genialis/plans/genialis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genialis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/genialis/rate-limits/genialis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/genialis-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/genialis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/genialis/terms/genialis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/genialis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/genialis/privacy/genialis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/genialis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/genialis/compliance/genialis-compliance.yml
  title: ''
  type: Attestations
  url: compliance/genialis-compliance.yml
- group: other
  href: https://artifacts.apis.io/genialis/eligibility/genialis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/genialis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/genialis/ai-preferences/genialis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/genialis-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/genialis/data-license/genialis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/genialis-data-license.yml
created: '2026-08-21'
description: Genialis is a precision oncology company that builds AI models of cancer biology to find and validate biomarkers for drug developers. Its commercial platform, Genialis Expressions, is a multiomics and clinical data infrastructure for RNA-seq and related assays, and its Genialis Supermodel is a foundation model of cancer biology used for response prediction (krasID, adcID, DDR). The Expressions platform exposes a public Django REST Framework API at app.genialis.com covering data objects, samples, collections, processes, annotations, predictions and variants, published as a live OpenAPI 3.0.3 document, and is consumed programmatically through the open-source ReSDK Python client. Genialis also maintains the open-source Resolwe dataflow engine and Resolwe Bioinformatics pipelines that the platform is built on. Founded in Slovenia with offices in Boston, Houston and Ljubljana.
finops:
- has_sources: true
  method: derived
  name: Genialis Finops
  primary_unit: ''
  service_category: ''
  slug: genialis-finops
  template: true
image: https://www.genialis.com/wp-content/uploads/2023/12/Genialis-large-logo.png
json_schemas:
- name: AddOrRemoveUsers
  property_count: 1
  slug: genialis-add-or-remove-users
- name: AnnotationField
  property_count: 11
  slug: genialis-annotation-field
- name: AnnotationPresetSerializerWithPermissions
  property_count: 5
  slug: genialis-annotation-preset-serializer-with-permissions
- name: AnnotationUploadDeserializer
  property_count: 2
  slug: genialis-annotation-upload-deserializer
- name: AnnotationUpload
  property_count: 1
  slug: genialis-annotation-upload
- name: AnnotationValue
  property_count: 8
  slug: genialis-annotation-value
- name: ApiLogin
  property_count: 2
  slug: genialis-api-login
- name: AppState
  property_count: 3
  slug: genialis-app-state
- name: BackgroundTask
  property_count: 6
  slug: genialis-background-task
- name: BaseSpaceSamples
  property_count: 3
  slug: genialis-base-space-samples
- name: BasketAddSamples
  property_count: 8
  slug: genialis-basket-add-samples
- name: Basket
  property_count: 6
  slug: genialis-basket
- name: BillingAccount
  property_count: 3
  slug: genialis-billing-account
- name: BillingAccountToCollection
  property_count: 1
  slug: genialis-billing-account-to-collection
- name: BillingStatisticsCollection
  property_count: 5
  slug: genialis-billing-statistics-collection
- name: BillingStatisticsCost
  property_count: 6
  slug: genialis-billing-statistics-cost
- name: CollectionSerializerWithPermissions
  property_count: 17
  slug: genialis-collection-serializer-with-permissions
- name: Configuration
  property_count: 19
  slug: genialis-configuration
- name: CredentialsPoll
  property_count: 2
  slug: genialis-credentials-poll
- name: CurrentUserPermissions
  property_count: 5
  slug: genialis-current-user-permissions
- name: DataAccessTokenCreate
  property_count: 8
  slug: genialis-data-access-token-create
- name: DataAccessToken
  property_count: 7
  slug: genialis-data-access-token
- name: DataSerializerWithPermissions
  property_count: 31
  slug: genialis-data-serializer-with-permissions
- name: DescriptorSchemaSerializerWithPermissions
  property_count: 10
  slug: genialis-descriptor-schema-serializer-with-permissions
- name: DifferentialExpressionsSerializerWithPermissions
  property_count: 36
  slug: genialis-differential-expressions-serializer-with-permissions
- name: EntitySerializerWithPermissions
  property_count: 15
  slug: genialis-entity-serializer-with-permissions
- name: ExpressionBoxPlotDeserializer
  property_count: 6
  slug: genialis-expression-box-plot-deserializer
- name: ExpressionsDeserializer
  property_count: 7
  slug: genialis-expressions-deserializer
- name: Feature
  property_count: 10
  slug: genialis-feature
- name: Files
  property_count: 3
  slug: genialis-files
- name: GenesetSearchSerializerWithPermissions
  property_count: 38
  slug: genialis-geneset-search-serializer-with-permissions
- name: Group
  property_count: 3
  slug: genialis-group
- name: IdGenerator
  property_count: 1
  slug: genialis-id-generator
- name: Mapping
  property_count: 8
  slug: genialis-mapping
- name: ObserverSubscribeRequest
  property_count: 2
  slug: genialis-observer-subscribe-request
- name: ObserverSubscription
  property_count: 1
  slug: genialis-observer-subscription
- name: PaginatedAnnotationFieldList
  property_count: 4
  slug: genialis-paginated-annotation-field-list
- name: PaginatedAnnotationPresetSerializerWithPermissionsList
  property_count: 4
  slug: genialis-paginated-annotation-preset-serializer-with-permissions-list
- name: PaginatedAnnotationValueList
  property_count: 4
  slug: genialis-paginated-annotation-value-list
- name: PaginatedBackgroundTaskList
  property_count: 4
  slug: genialis-paginated-background-task-list
- name: PaginatedBasketBreadcrumbList
  property_count: 4
  slug: genialis-paginated-basket-breadcrumb-list
- name: PaginatedBasketOrganismList
  property_count: 4
  slug: genialis-paginated-basket-organism-list
- name: PaginatedBasketSourceList
  property_count: 4
  slug: genialis-paginated-basket-source-list
- name: PaginatedBillingAccountList
  property_count: 4
  slug: genialis-paginated-billing-account-list
- name: PaginatedCollectionSerializerWithPermissionsList
  property_count: 4
  slug: genialis-paginated-collection-serializer-with-permissions-list
- name: PaginatedCommunityList
  property_count: 4
  slug: genialis-paginated-community-list
- name: PaginatedConfigurationList
  property_count: 4
  slug: genialis-paginated-configuration-list
- name: PaginatedDataAccessTokenList
  property_count: 4
  slug: genialis-paginated-data-access-token-list
- name: PaginatedDataList
  property_count: 4
  slug: genialis-paginated-data-list
- name: PaginatedDataSerializerWithPermissionsList
  property_count: 4
  slug: genialis-paginated-data-serializer-with-permissions-list
- name: PaginatedDescriptorSchemaSerializerWithPermissionsList
  property_count: 4
  slug: genialis-paginated-descriptor-schema-serializer-with-permissions-list
- name: PaginatedDifferentialExpressionsSerializerWithPermissionsList
  property_count: 4
  slug: genialis-paginated-differential-expressions-serializer-with-permissions-list
- name: PaginatedEntitySerializerWithPermissionsList
  property_count: 4
  slug: genialis-paginated-entity-serializer-with-permissions-list
- name: PaginatedEstimatedCostPerBillingAccountList
  property_count: 4
  slug: genialis-paginated-estimated-cost-per-billing-account-list
- name: PaginatedFeatureList
  property_count: 4
  slug: genialis-paginated-feature-list
- name: PaginatedGenesetSearchSerializerWithPermissionsList
  property_count: 4
  slug: genialis-paginated-geneset-search-serializer-with-permissions-list
- name: PaginatedGroupList
  property_count: 4
  slug: genialis-paginated-group-list
- name: PaginatedMappingList
  property_count: 4
  slug: genialis-paginated-mapping-list
- name: PaginatedParameterPresetList
  property_count: 4
  slug: genialis-paginated-parameter-preset-list
- name: PaginatedPredictionFieldList
  property_count: 4
  slug: genialis-paginated-prediction-field-list
- name: PaginatedPredictionGroupList
  property_count: 4
  slug: genialis-paginated-prediction-group-list
- name: PaginatedPredictionPresetSerializerWithPermissionsList
  property_count: 4
  slug: genialis-paginated-prediction-preset-serializer-with-permissions-list
- name: PaginatedPredictionValueList
  property_count: 4
  slug: genialis-paginated-prediction-value-list
- name: PaginatedProcessSerializerWithPermissionsList
  property_count: 4
  slug: genialis-paginated-process-serializer-with-permissions-list
- name: PaginatedRelationList
  property_count: 4
  slug: genialis-paginated-relation-list
- name: PaginatedSampleInBasketList
  property_count: 4
  slug: genialis-paginated-sample-in-basket-list
- name: PaginatedSearchTableFileColumnList
  property_count: 4
  slug: genialis-paginated-search-table-file-column-list
- name: PaginatedUserList
  property_count: 4
  slug: genialis-paginated-user-list
- name: PaginatedUserTagList
  property_count: 4
  slug: genialis-paginated-user-tag-list
- name: PaginatedVariantAnnotationList
  property_count: 4
  slug: genialis-paginated-variant-annotation-list
- name: PaginatedVariantCallList
  property_count: 4
  slug: genialis-paginated-variant-call-list
- name: PaginatedVariantExperimentList
  property_count: 4
  slug: genialis-paginated-variant-experiment-list
- name: PaginatedVariantList
  property_count: 4
  slug: genialis-paginated-variant-list
- name: ParameterPreset
  property_count: 7
  slug: genialis-parameter-preset
- name: PasswordChange
  property_count: 2
  slug: genialis-password-change
- name: PasswordResetConfirm
  property_count: 4
  slug: genialis-password-reset-confirm
- name: PasswordReset
  property_count: 1
  slug: genialis-password-reset
- name: PatchedAnnotationPresetSerializerWithPermissions
  property_count: 5
  slug: genialis-patched-annotation-preset-serializer-with-permissions
- name: PatchedAnnotationValue
  property_count: 8
  slug: genialis-patched-annotation-value
- name: PatchedCollectionSerializerWithPermissions
  property_count: 17
  slug: genialis-patched-collection-serializer-with-permissions
- name: PatchedDataAccessToken
  property_count: 7
  slug: genialis-patched-data-access-token
- name: PatchedDataSerializerWithPermissions
  property_count: 31
  slug: genialis-patched-data-serializer-with-permissions
- name: PatchedEntitySerializerWithPermissions
  property_count: 15
  slug: genialis-patched-entity-serializer-with-permissions
- name: PatchedGroup
  property_count: 3
  slug: genialis-patched-group
- name: PatchedParameterPreset
  property_count: 7
  slug: genialis-patched-parameter-preset
- name: PatchedPredictionField
  property_count: 10
  slug: genialis-patched-prediction-field
- name: PatchedPredictionGroup
  property_count: 4
  slug: genialis-patched-prediction-group
- name: PatchedPredictionPresetSerializerWithPermissions
  property_count: 5
  slug: genialis-patched-prediction-preset-serializer-with-permissions
- name: PatchedPredictionValue
  property_count: 7
  slug: genialis-patched-prediction-value
- name: PatchedRelation
  property_count: 13
  slug: genialis-patched-relation
- name: PatchedUserDetails
  property_count: 5
  slug: genialis-patched-user-details
- name: PatchedUser
  property_count: 15
  slug: genialis-patched-user
- name: PatchedUserTag
  property_count: 6
  slug: genialis-patched-user-tag
- name: PatchedVariantCall
  property_count: 12
  slug: genialis-patched-variant-call
- name: PatchedVariantExperiment
  property_count: 4
  slug: genialis-patched-variant-experiment
- name: PatchedVariant
  property_count: 8
  slug: genialis-patched-variant
- name: Permission
  property_count: 3
  slug: genialis-permission
- name: PredictionField
  property_count: 10
  slug: genialis-prediction-field
- name: PredictionGroup
  property_count: 4
  slug: genialis-prediction-group
- name: PredictionPresetSerializerWithPermissions
  property_count: 5
  slug: genialis-prediction-preset-serializer-with-permissions
- name: PredictionValue
  property_count: 7
  slug: genialis-prediction-value
- name: ProcessSerializerWithPermissions
  property_count: 22
  slug: genialis-process-serializer-with-permissions
- name: Projects
  property_count: 3
  slug: genialis-projects
- name: ReSDKMinimalSupportedVersion
  property_count: 1
  slug: genialis-re-sdkminimal-supported-version
- name: Relation
  property_count: 13
  slug: genialis-relation
- name: Resources
  property_count: 6
  slug: genialis-resources
- name: Storage
  property_count: 8
  slug: genialis-storage
- name: UploadConfig
  property_count: 2
  slug: genialis-upload-config
- name: UploadCredentials
  property_count: 4
  slug: genialis-upload-credentials
- name: Url
  property_count: 1
  slug: genialis-url
- name: UserDataUsagePolymorphic
  property_count: 0
  slug: genialis-user-data-usage-polymorphic
- name: UserDetails
  property_count: 5
  slug: genialis-user-details
- name: User
  property_count: 15
  slug: genialis-user
- name: UserTag
  property_count: 6
  slug: genialis-user-tag
- name: VariantCall
  property_count: 12
  slug: genialis-variant-call
- name: VariantExperiment
  property_count: 4
  slug: genialis-variant-experiment
- name: Variant
  property_count: 8
  slug: genialis-variant
- name: Versions
  property_count: 3
  slug: genialis-versions
jsonld:
- class_count: 120
  name: Genialis Context
  property_count: 199
  slug: genialis-context
layout: provider
modified: '2026-10-06'
name: Genialis
nav: Providers
network: true
overview: 'Genialis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including About API, Health Check API, Rest Auth API, and 41 more. Tagged areas include Company, Bioinformatics, Precision Medicine, Genomics, and Life Sciences.


  The Genialis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Genialis'' developer surface includes documentation, getting-started guide, API reference, signup flow, support, engineering blog, authentication, and 37 more developer resources.'
plans:
- name: Genialis Plans Pricing
  plan_count: 0
  slug: genialis-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Genialis Rate Limits
  slug: genialis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Genialis API Rules
  rule_count: 13
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 3
  slug: genialis-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 12.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.49
  coverage:
    artifact_dirs: 42
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 68.3
    developer_ergonomics: 64.5
    discoverability: 67.9
    operational_transparency: 26.2
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 44
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/genialis/genialis-2026-09-02T145552.png
security:
- kind: authentication
  name: Genialis Authentication
  slug: genialis-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Genialis Domain Security
  slug: genialis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Genialis Trust Center
  slug: genialis-trust-center
  summary_line: ISO 27001, HIPAA, GDPR
skill_count: 4
skills:
- name: genialis-authenticate
  slug: genialis-authenticate
  url: https://artifacts.apis.io/genialis/skills/genialis-authenticate.md
- name: genialis-explore-collections
  slug: genialis-explore-collections
  url: https://artifacts.apis.io/genialis/skills/genialis-explore-collections.md
- name: genialis-expression-analysis
  slug: genialis-expression-analysis
  url: https://artifacts.apis.io/genialis/skills/genialis-expression-analysis.md
- name: genialis-variant-lookup
  slug: genialis-variant-lookup
  url: https://artifacts.apis.io/genialis/skills/genialis-variant-lookup.md
slug: genialis
tags:
- Company
- Bioinformatics
- Precision Medicine
- Genomics
- Life Sciences
- Healthcare
- Machine Learning
- Artificial Intelligence
- Multiomics
- Oncology
- Data Platform
- Open Source
website: https://www.genialis.com/
---
