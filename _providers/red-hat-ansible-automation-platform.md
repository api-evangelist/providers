---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: half
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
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
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 838
  human_in_the_loop: 2
  name: Red Hat Ansible Automation Platform Agentic Access
  operation_count: 1766
  slug: red-hat-ansible-automation-platform-agentic-access
  summary_line: 1766 operations · 838 acting · 2 human-in-the-loop
api_count: 5
apis:
- description: REST API for the Automation Services Catalog providing a self-service portal where users can order and manage pre-approved automation services with governance controls and approval workflows.
  name: Red Hat Automation Services Catalog API
  slug: services-catalog-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Access_Policies API from Red Hat Ansible Automation Platform — 3 operation(s) for access_policies.
  name: Red Hat Ansible Automation Platform Access Policies API
  phrasing_intents:
  - id: access_policies_list
    intent: List access policies
    question: Which access policies control who can read or write collections?
  - id: access_policies_read
    intent: Inspect an access policy
    question: What statements does a given access policy contain?
  - id: access_policies_update
    intent: Replace an access policy
    question: How do I fully replace an access policy's statements?
  - id: access_policies_partial_update
    intent: Change some statements of an access policy
    question: Can I change just one statement of an access policy without resending the rest?
  - id: access_policies_reset
    intent: Reset an access policy to defaults
    question: How do I restore an access policy to its uncustomized default?
  phrasing_ops: 5
  slug: red-hat-ansible-automation-platform-access-policies-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Acs: File API from Red Hat Ansible Automation Platform — 7 operation(s) for acs: file.'
  name: 'Red Hat Ansible Automation Platform Acs: File API'
  phrasing_intents:
  - id: acs_file_file_list
    intent: List file alternate content sources
    question: Which file alternate content sources exist in Automation Hub?
  - id: acs_file_file_create
    intent: Create a file alternate content source
    question: How do I mirror a remote file directory as an alternate content source?
  - id: acs_file_file_read
    intent: Inspect a file alternate content source
    question: What remote and paths does a file ACS use?
  - id: acs_file_file_update
    intent: Replace a file alternate content source
    question: Can I overwrite a file ACS with a new remote and paths?
  - id: acs_file_file_partial_update
    intent: Change paths on a file alternate content source
    question: Can I change only the paths of a file ACS?
  - id: acs_file_file_delete
    intent: Delete a file alternate content source
    question: How do I remove a file alternate content source?
  - id: acs_file_file_add_role
    intent: Grant a role on a file alternate content source
    question: How do I give a user or group read access to a file ACS?
  - id: acs_file_file_list_roles
    intent: List roles on a file alternate content source
    question: Who has which roles on a file alternate content source?
  phrasing_ops: 11
  slug: red-hat-ansible-automation-platform-acs-file-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The activation-instances API from Red Hat Ansible Automation Platform — 3 operation(s) for activation-instances.
  name: Red Hat Ansible Automation Platform Activation Instances API
  phrasing_intents:
  - id: activation_instances_list
    intent: List activation instances
    question: Which activation instances are running in my automation hub?
  - id: activation_instances_logs_list
    intent: List logs for an activation instance
    question: Where can I see the logs from a specific activation instance?
  - id: activation_instances_retrieve
    intent: Get an activation instance
    question: What are the details of one activation instance?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-activation-instances-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The activations API from Red Hat Ansible Automation Platform — 7 operation(s) for activations.
  name: Red Hat Ansible Automation Platform Activations API
  phrasing_intents:
  - id: activations_list
    intent: List EDA activations
    question: Which event-driven automations are running in my organization?
  - id: activations_create
    intent: Create an EDA activation
    question: How do I create an event-driven automation that runs on a rulebook?
  - id: activations_instances_list
    intent: List instances of an EDA activation
    question: What instances exist for a given EDA activation?
  - id: activations_retrieve
    intent: Get an EDA activation
    question: How do I view the configuration of one EDA activation?
  - id: activations_partial_update
    intent: Update an EDA activation
    question: Can I rename an existing EDA activation or change its restart policy?
  - id: activations_destroy
    intent: Delete an EDA activation
    question: How do I permanently remove an EDA activation?
  - id: activations_copy_create
    intent: Copy an EDA activation
    question: How do I duplicate an existing EDA activation?
  - id: activations_disable_create
    intent: Disable an EDA activation
    question: How do I stop an EDA activation from running without deleting it?
  phrasing_ops: 10
  slug: red-hat-ansible-automation-platform-activations-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The activity_stream API from Red Hat Ansible Automation Platform — 2 operation(s) for activity_stream.
  name: Red Hat Ansible Automation Platform Activity Stream API
  phrasing_intents:
  - id: activity_stream_list
    intent: List AWX activity stream entries
    question: Who changed what in AWX, and when?
  - id: activity_stream_retrieve
    intent: Get an AWX activity stream entry
    question: What happened in AWX when a particular event occurred?
  - id: activitystream_list
    intent: List the gateway activity stream
    question: Is there a read-only gateway for the activity stream?
  - id: activitystream_retrieve
    intent: Get a gateway activity stream entry
    question: Can I fetch one entry from the gateway activity stream?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-activity-stream-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The ad_hoc_command_events API from Red Hat Ansible Automation Platform — 1 operation(s) for ad_hoc_command_events.
  name: Red Hat Ansible Automation Platform Ad Hoc Command Events API
  phrasing_intents:
  - id: ad_hoc_command_events_retrieve
    intent: Get an ad hoc command event
    question: What happened in a specific ad hoc command event?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-ad-hoc-command-events-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The ad_hoc_commands API from Red Hat Ansible Automation Platform — 8 operation(s) for ad_hoc_commands.
  name: Red Hat Ansible Automation Platform Ad Hoc Commands API
  phrasing_intents:
  - id: ad_hoc_commands_list
    intent: List ad hoc commands
    question: Which ad hoc commands have been run on my inventory?
  - id: ad_hoc_commands_create
    intent: Run an ad hoc command
    question: How do I run a shell command against a group of hosts?
  - id: ad_hoc_commands_retrieve
    intent: Get an ad hoc command
    question: What module and arguments did a particular ad hoc command use?
  - id: ad_hoc_commands_destroy
    intent: Delete an ad hoc command
    question: Can I delete an ad hoc command that is still running?
  - id: ad_hoc_commands_activity_stream_list
    intent: List an ad hoc command's activity stream
    question: Who ran an ad hoc command and when?
  - id: ad_hoc_commands_cancel_retrieve
    intent: Check cancellation of an ad hoc command
    question: Is there a way to check whether an ad hoc command has been cancelled?
  - id: ad_hoc_commands_cancel_create
    intent: Cancel an ad hoc command
    question: How do I stop an ad hoc command that is still running?
  - id: ad_hoc_commands_events_list
    intent: List events of an ad hoc command
    question: What happened during each step of an ad hoc command?
  phrasing_ops: 12
  slug: red-hat-ansible-automation-platform-ad-hoc-commands-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: AI-related operations
  name: Red Hat Ansible Automation Platform AI API
  phrasing_intents:
  - id: ai_chat_create
    intent: Chat with the AI assistant
    question: How do I ask the AI assistant a question about Ansible?
  - id: ai_completions_create
    intent: Get inline code suggestions
    question: Can the AI suggest edits to my Ansible code as I type?
  - id: ai_contentmatches_create
    intent: Find sources of a code suggestion
    question: Which content sources did the AI use to generate a code suggestion?
  - id: ai_explanations_create
    intent: Explain a playbook
    question: How does the AI explain an Ansible playbook?
  - id: ai_explanations_role_create
    intent: Explain an Ansible role
    question: How do I get the AI to explain a whole role?
  - id: ai_feedback_create
    intent: Send feedback on AI suggestions
    question: How do I rate the quality of an AI suggestion?
  - id: ai_generations_playbook_create
    intent: Generate a playbook from text
    question: Can the AI turn a description into a full Ansible playbook?
  - id: ai_generations_role_create
    intent: Generate an Ansible role from text
    question: How do I generate a new Ansible role from a text description?
  phrasing_ops: 9
  slug: red-hat-ansible-automation-platform-ai-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The analytics API from Red Hat Ansible Automation Platform — 19 operation(s) for analytics.
  name: Red Hat Ansible Automation Platform Analytics API
  phrasing_intents:
  - id: analytics_retrieve
    intent: Get analytics overview
    question: What does the analytics overview page show about my automation usage?
  - id: analytics_adoption_rate_retrieve
    intent: Get the adoption rate report
    question: What is the adoption rate of my automation platform?
  - id: analytics_adoption_rate_create
    intent: Create an adoption rate report
    question: How do I generate a new adoption rate report?
  - id: analytics_adoption_rate_options_retrieve
    intent: Get options for the adoption rate report
    question: What options can I choose when creating an adoption rate report?
  - id: analytics_adoption_rate_options_create
    intent: Create adoption rate report options
    question: How do I add a new option to the adoption rate report?
  - id: analytics_authorized_retrieve
    intent: Get the authorized users report
    question: Who is authorized to use my automation platform?
  - id: analytics_authorized_create
    intent: Create an authorized users report
    question: How do I generate a new authorized users report?
  - id: analytics_event_explorer_retrieve
    intent: Get the event explorer report
    question: What events are recorded in the event explorer?
  phrasing_ops: 37
  slug: red-hat-ansible-automation-platform-analytics-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Ansible: Collections API from Red Hat Ansible Automation Platform — 7 operation(s) for ansible: collections.'
  name: 'Red Hat Ansible Automation Platform Ansible: Collections API'
  phrasing_intents:
  - id: upload_collection
    intent: Upload an Ansible collection
    question: How do I upload a collection to Automation Hub?
  - id: ansible_collections_list
    intent: List Ansible collections
    question: Which Ansible collections are available in Automation Hub?
  - id: ansible_collections_read
    intent: Inspect an Ansible collection
    question: What metadata does Automation Hub have for a collection?
  - id: ansible_collections_add_role
    intent: Grant a role on a collection
    question: How do I give a user or group read access to a collection?
  - id: ansible_collections_list_roles
    intent: List roles on a collection
    question: Who has what roles on a collection?
  - id: ansible_collections_my_permissions
    intent: Check my permissions on a collection
    question: What permissions do I have on a collection?
  - id: ansible_collections_remove_role
    intent: Revoke a role on a collection
    question: How do I take away a user's access to a collection?
  phrasing_ops: 7
  slug: red-hat-ansible-automation-platform-ansible-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Api API from Red Hat Ansible Automation Platform — 1 operation(s) for api: api.'
  name: 'Red Hat Ansible Automation Platform Api: API'
  phrasing_intents:
  - id: api_automation_hub_api_read
    intent: Read the Automation Hub API
    question: What does the Automation Hub API return when I call it?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-api-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Automation-Hub API from Red Hat Ansible Automation Platform — 1 operation(s) for api: automation-hub.'
  name: 'Red Hat Ansible Automation Platform Api: Automation-Hub API'
  phrasing_intents:
  - id: api_automation_hub_read
    intent: Read the Automation Hub API root
    question: What does the Automation Hub API return at its root URL?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-automation-hub-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content Api API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content api.'
  name: 'Red Hat Ansible Automation Platform Api: Content API'
  phrasing_intents:
  - id: api_automation_hub_content_api_read
    intent: Read the content API for a path
    question: What does the content API return for a given path?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-api-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content.'
  name: 'Red Hat Ansible Automation Platform Api: Content API'
  phrasing_intents:
  - id: api_automation_hub_content_read
    intent: Read a file from Automation Hub content
    question: How do I read a file from the content path in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_read
    intent: Read a collection's v3 metadata
    question: What does the v3 metadata of an Ansible collection contain?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-v3-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Artifacts Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3 artifacts collections.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Artifacts Collections API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_artifacts_collections_get
    intent: Download an Ansible collection artifact
    question: How do I download a collection artifact from Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-v3-artifacts-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Collection_Versions All API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3 collection_versions all.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Collection_Versions All API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_collection_versions_all_get
    intent: List all versions of a collection
    question: How do I see every version of an Ansible collection?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-v3-collection-versions-all-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Collections All API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3 collections all.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Collections All API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_collections_all_get
    intent: List all collections in a path
    question: Which Ansible collections are available under a given path?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-v3-collections-all-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Collections API from Red Hat Ansible Automation Platform — 2 operation(s) for api: content v3 collections.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Collections API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_collections_list
    intent: List collections in Automation Hub
    question: Which Ansible collections are in my Automation Hub content path?
  - id: api_automation_hub_content_v3_collections_read
    intent: Get a collection in Automation Hub
    question: What is the current state of a collection in Automation Hub?
  - id: api_automation_hub_content_v3_collections_update
    intent: Mark a collection as deprecated
    question: How do I deprecate a collection in Automation Hub?
  - id: api_automation_hub_content_v3_collections_delete
    intent: Delete a collection from Automation Hub
    question: How do I remove a collection from Automation Hub?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-api-content-v3-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Collections Versions API from Red Hat Ansible Automation Platform — 2 operation(s) for api: content v3 collections versions.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Collections Versions API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_collections_versions_list
    intent: List versions of an Ansible collection
    question: What versions of an Ansible collection are available in Automation Hub?
  - id: api_automation_hub_content_v3_collections_versions_read
    intent: Get one version of a collection
    question: How do I inspect a specific version of an Ansible collection?
  - id: api_automation_hub_content_v3_collections_versions_delete
    intent: Delete a collection version
    question: How do I remove an old version of an Ansible collection?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-api-content-v3-collections-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Collections Versions Copy API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3 collections versions copy.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Collections Versions Copy API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_collections_versions_copy_copy_content
    intent: Copy a collection version between repositories
    question: How do I copy an Ansible collection version from one repository to another?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-v3-collections-versions-copy-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Collections Versions Docs-Blob API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3 collections versions docs-blob.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Collections Versions Docs-Blob API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_collections_versions_docs_blob_read
    intent: Get a collection's docs blob
    question: How do I fetch the documentation blob for an older collection version?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-v3-collections-versions-docs-blob-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Collections Versions Move API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3 collections versions move.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Collections Versions Move API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_collections_versions_move_move_content
    intent: Move collection content between repos
    question: How do I move a collection's content from one repository to another?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-v3-collections-versions-move-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Excludes API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3 excludes.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Excludes API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_excludes_read
    intent: Get the excludes list for a content path
    question: What files are excluded from a content path in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-v3-excludes-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Imports Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3 imports collections.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Imports Collections API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_imports_collections_read
    intent: Inspect a collection import
    question: Has my collection import finished?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-v3-imports-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Namespaces API from Red Hat Ansible Automation Platform — 2 operation(s) for api: content v3 namespaces.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Namespaces API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_namespaces_list
    intent: List content namespaces
    question: Which content namespaces exist in Automation Hub?
  - id: api_automation_hub_content_v3_namespaces_read
    intent: Get a content namespace
    question: What details are stored for one content namespace?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-api-content-v3-namespaces-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Plugin Ansible Client-Configuration API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3 plugin ansible client-configuration.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Plugin Ansible Client-Configuration API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_plugin_ansible_client_configuration_read
    intent: Get Ansible Galaxy client config
    question: Where does Ansible Galaxy get its client configuration?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-v3-plugin-ansible-client-configuration-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Plugin Ansible Content Collections All-Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3 plugin ansible content collections all-collecti'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Plugin Ansible Content Collections All-Collections API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_plugin_ansible_content_collections_all_collections_list
    intent: List all collections in a content path
    question: Which Ansible collections are available in a given content path?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-v3-plugin-ansible-content-collections-all-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Plugin Ansible Content Collections All-Versions API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3 plugin ansible content collections all-versions.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Plugin Ansible Content Collections All-Versions API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_plugin_ansible_content_collections_all_versions_list
    intent: List all versions of an Ansible collection
    question: Which versions of an Ansible collection are available in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-v3-plugin-ansible-content-collections-all-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Plugin Ansible Content Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3 plugin ansible content collections.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Plugin Ansible Content Collections API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_plugin_ansible_content_collections_read
    intent: Read repository metadata for collections
    question: What metadata is stored for an Ansible collection in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-v3-plugin-ansible-content-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Plugin Ansible Content Collections Artifacts API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3 plugin ansible content collections artifacts.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Plugin Ansible Content Collections Artifacts API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_plugin_ansible_content_collections_artifacts_download
    intent: Download an Ansible collection artifact
    question: How do I download a specific collection artifact from Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-v3-plugin-ansible-content-collections-artifacts-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Plugin Ansible Content Collections Index API from Red Hat Ansible Automation Platform — 2 operation(s) for api: content v3 plugin ansible content collections index.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Plugin Ansible Content Collections Index API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_plugin_ansible_content_collections_index_list
    intent: List Ansible collections in an index
    question: Which Ansible collections are in this index?
  - id: api_automation_hub_content_v3_plugin_ansible_content_collections_index_read
    intent: Get a collection's index entry
    question: What does the index entry for one collection in a distribution contain?
  - id: api_automation_hub_content_v3_plugin_ansible_content_collections_index_update
    intent: Mark a collection as deprecated
    question: Can I mark a collection as deprecated in a distribution?
  - id: api_automation_hub_content_v3_plugin_ansible_content_collections_index_delete
    intent: Delete a collection from a distribution
    question: How do I remove a collection from a distribution?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-api-content-v3-plugin-ansible-content-collections-index-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Plugin Ansible Content Collections Index Versions API from Red Hat Ansible Automation Platform — 2 operation(s) for api: content v3 plugin ansible content collections index version'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Plugin Ansible Content Collections Index Versions API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_plugin_ansible_content_collections_index_versions_list
    intent: List versions of an Ansible collection
    question: What versions of an Ansible collection are available in Automation Hub?
  - id: api_automation_hub_content_v3_plugin_ansible_content_collections_index_versions_read
    intent: Get one version of an Ansible collection
    question: How do I inspect a specific version of an Ansible collection?
  - id: api_automation_hub_content_v3_plugin_ansible_content_collections_index_versions_delete
    intent: Delete a collection version
    question: How do I remove an old version of an Ansible collection?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-api-content-v3-plugin-ansible-content-collections-index-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Plugin Ansible Content Collections Index Versions Docs-Blob API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3 plugin ansible content collections ind'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Plugin Ansible Content Collections Index Versions Docs-Blob API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_plugin_ansible_content_collections_index_versions_docs_blob_read
    intent: Get a collection version's docs blob
    question: How do I download the documentation blob for an Ansible collection version?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-v3-plugin-ansible-content-collections-index-versions-docs-blob-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Plugin Ansible Content Namespaces API from Red Hat Ansible Automation Platform — 2 operation(s) for api: content v3 plugin ansible content namespaces.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Plugin Ansible Content Namespaces API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_plugin_ansible_content_namespaces_list
    intent: List namespaces in the Ansible Content namespace
    question: Which namespaces exist in my Automation Hub content?
  - id: api_automation_hub_content_v3_plugin_ansible_content_namespaces_create
    intent: Create a namespace for content
    question: How do I create a namespace for my Ansible content?
  - id: api_automation_hub_content_v3_plugin_ansible_content_namespaces_read
    intent: Get a content namespace
    question: What company and email are set on a content namespace?
  - id: api_automation_hub_content_v3_plugin_ansible_content_namespaces_partial_update
    intent: Update a content namespace
    question: How do I change the description of an existing namespace?
  - id: api_automation_hub_content_v3_plugin_ansible_content_namespaces_delete
    intent: Delete a content namespace
    question: Can I delete a namespace that still has collections under it?
  phrasing_ops: 5
  slug: red-hat-ansible-automation-platform-api-content-v3-plugin-ansible-content-namespaces-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Plugin Ansible Imports Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3 plugin ansible imports collections.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Plugin Ansible Imports Collections API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_plugin_ansible_imports_collections_read
    intent: Inspect an import of an Ansible collection
    question: Has my imported Ansible collection finished processing?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-v3-plugin-ansible-imports-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Plugin Ansible Search Collection-Versions API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3 plugin ansible search collection-versions.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Plugin Ansible Search Collection-Versions API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_plugin_ansible_search_collection_versions_list
    intent: Search collection versions across repositories
    question: How do I find the latest version of an Ansible collection across all repositories?
  - id: api_automation_hub_content_v3_plugin_ansible_search_collection_versions_rebuild
    intent: Rebuild the collection version search index
    question: How do I rebuild the collection version search index after a new collection?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-api-content-v3-plugin-ansible-search-collection-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Sync API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3 sync.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Sync API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_sync_sync
    intent: Trigger an asynchronous sync of content
    question: How do I kick off a sync of content from a path asynchronously?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-content-v3-sync-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Content V3 Sync Config API from Red Hat Ansible Automation Platform — 1 operation(s) for api: content v3 sync config.'
  name: 'Red Hat Ansible Automation Platform Api: Content V3 Sync Config API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_sync_config_read
    intent: Read a content source sync config
    question: What URL and policy does a content source use for sync?
  - id: api_automation_hub_content_v3_sync_config_update
    intent: Update a content source sync config
    question: How do I point a collection source at a new sync URL?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-api-content-v3-sync-config-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Feature_Flags_State API from Red Hat Ansible Automation Platform — 1 operation(s) for api: feature_flags_state.'
  name: 'Red Hat Ansible Automation Platform Api: Feature_Flags_State API'
  phrasing_intents:
  - id: api_automation_hub_feature_flags_state_get
    intent: Get Automation Hub feature flags state
    question: Which feature flags are enabled in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-feature-flags-state-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Service-Index API from Red Hat Ansible Automation Platform — 1 operation(s) for api: service-index.'
  name: 'Red Hat Ansible Automation Platform Api: Service-Index API'
  phrasing_intents:
  - id: api_automation_hub_service_index_get
    intent: Get the service index for Automation Hub
    question: Which endpoints does Automation Hub expose for its registry?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-service-index-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Service-Index Metadata API from Red Hat Ansible Automation Platform — 1 operation(s) for api: service-index metadata.'
  name: 'Red Hat Ansible Automation Platform Api: Service-Index Metadata API'
  phrasing_intents:
  - id: api_automation_hub_service_index_metadata_get
    intent: Get the service index metadata
    question: What base properties does the service index metadata define for Ansible Base views?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-service-index-metadata-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Service-Index Object-Delete API from Red Hat Ansible Automation Platform — 1 operation(s) for api: service-index object-delete.'
  name: 'Red Hat Ansible Automation Platform Api: Service-Index Object-Delete API'
  phrasing_intents:
  - id: api_automation_hub_service_index_object_delete_create
    intent: Remove all role assignments from a resource
    question: How do I strip every user and team role assignment from a single resource in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-service-index-object-delete-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Service-Index Resource-Types API from Red Hat Ansible Automation Platform — 2 operation(s) for api: service-index resource-types.'
  name: 'Red Hat Ansible Automation Platform Api: Service-Index Resource-Types API'
  phrasing_intents:
  - id: api_automation_hub_service_index_resource_types_list
    intent: List resource types in the service index
    question: Which resource types are configured in Automation Hub's service index?
  - id: api_automation_hub_service_index_resource_types_read
    intent: Inspect a service index resource type
    question: What does a specific resource type in the service index contain?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-api-service-index-resource-types-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Service-Index Resource-Types Manifest API from Red Hat Ansible Automation Platform — 1 operation(s) for api: service-index resource-types manifest.'
  name: 'Red Hat Ansible Automation Platform Api: Service-Index Resource-Types Manifest API'
  phrasing_intents:
  - id: api_automation_hub_service_index_resource_types_manifest_manifest
    intent: Get the service index manifest for a resource type
    question: Where can I download the service index manifest for a resource type?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-service-index-resource-types-manifest-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Service-Index Resources API from Red Hat Ansible Automation Platform — 2 operation(s) for api: service-index resources.'
  name: 'Red Hat Ansible Automation Platform Api: Service-Index Resources API'
  phrasing_intents:
  - id: api_automation_hub_service_index_resources_list
    intent: List resources in the service index
    question: Which resources are in the Automation Hub service index?
  - id: api_automation_hub_service_index_resources_create
    intent: Add a resource to the service index
    question: How do I register a new resource in the service index?
  - id: api_automation_hub_service_index_resources_read
    intent: Inspect a resource in the service index
    question: What type and data does a service index resource have?
  - id: api_automation_hub_service_index_resources_update
    intent: Replace a resource in the service index
    question: How do I overwrite a service index resource completely?
  - id: api_automation_hub_service_index_resources_partial_update
    intent: Patch a resource in the service index
    question: Can I change just the service ID of a service index resource?
  - id: api_automation_hub_service_index_resources_delete
    intent: Delete a resource from the service index
    question: How do I remove a resource from the service index?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-api-service-index-resources-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Service-Index Role-Permissions API from Red Hat Ansible Automation Platform — 1 operation(s) for api: service-index role-permissions.'
  name: 'Red Hat Ansible Automation Platform Api: Service-Index Role-Permissions API'
  phrasing_intents:
  - id: api_automation_hub_service_index_role_permissions_list
    intent: List service index role permissions
    question: Which permissions are managed by the service index RBAC system?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-service-index-role-permissions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Service-Index Role-Team-Assignments API from Red Hat Ansible Automation Platform — 1 operation(s) for api: service-index role-team-assignments.'
  name: 'Red Hat Ansible Automation Platform Api: Service-Index Role-Team-Assignments API'
  phrasing_intents:
  - id: api_automation_hub_service_index_role_team_assignments_list
    intent: List team role assignments
    question: Which teams have which roles assigned across service index teams?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-service-index-role-team-assignments-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Service-Index Role-Team-Assignments Assign API from Red Hat Ansible Automation Platform — 1 operation(s) for api: service-index role-team-assignments assign.'
  name: 'Red Hat Ansible Automation Platform Api: Service-Index Role-Team-Assignments Assign API'
  phrasing_intents:
  - id: api_automation_hub_service_index_role_team_assignments_assign_assign
    intent: Assign a team role for cross-service communication
    question: How do I give a team a role so they can talk across Automation Hub services?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-service-index-role-team-assignments-assign-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Service-Index Role-Team-Assignments Unassign API from Red Hat Ansible Automation Platform — 1 operation(s) for api: service-index role-team-assignments unassign.'
  name: 'Red Hat Ansible Automation Platform Api: Service-Index Role-Team-Assignments Unassign API'
  phrasing_intents:
  - id: api_automation_hub_service_index_role_team_assignments_unassign_unassign
    intent: Unassign a team role from a service index object
    question: How do I remove a team's role assignment from an Automation Hub service index object?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-service-index-role-team-assignments-unassign-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Service-Index Role-Types API from Red Hat Ansible Automation Platform — 1 operation(s) for api: service-index role-types.'
  name: 'Red Hat Ansible Automation Platform Api: Service-Index Role-Types API'
  phrasing_intents:
  - id: api_automation_hub_service_index_role_types_list
    intent: List role types in the service index
    question: Which role types are registered in the service index?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-service-index-role-types-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Service-Index Role-User-Assignments API from Red Hat Ansible Automation Platform — 1 operation(s) for api: service-index role-user-assignments.'
  name: 'Red Hat Ansible Automation Platform Api: Service-Index Role-User-Assignments API'
  phrasing_intents:
  - id: api_automation_hub_service_index_role_user_assignments_list
    intent: List service index role assignments
    question: Who holds service index roles across the automation hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-service-index-role-user-assignments-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Service-Index Role-User-Assignments Assign API from Red Hat Ansible Automation Platform — 1 operation(s) for api: service-index role-user-assignments assign.'
  name: 'Red Hat Ansible Automation Platform Api: Service-Index Role-User-Assignments Assign API'
  phrasing_intents:
  - id: api_automation_hub_service_index_role_user_assignments_assign_assign
    intent: Assign a role to a user across services
    question: How do I grant a user a role for cross-service communication?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-service-index-role-user-assignments-assign-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: Service-Index Role-User-Assignments Unassign API from Red Hat Ansible Automation Platform — 1 operation(s) for api: service-index role-user-assignments unassign.'
  name: 'Red Hat Ansible Automation Platform Api: Service-Index Role-User-Assignments Unassign API'
  phrasing_intents:
  - id: api_automation_hub_service_index_role_user_assignments_unassign_unassign
    intent: Revoke a user's role assignment
    question: How do I remove a user's role assignment in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-service-index-role-user-assignments-unassign-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui API from Red Hat Ansible Automation Platform — 1 operation(s) for api: _ui.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui API'
  phrasing_intents:
  - id: api_automation_hub__ui_read
    intent: Open the Automation Hub UI
    question: How do I open the Automation Hub web UI?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-ui-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Auth Login API from Red Hat Ansible Automation Platform — 1 operation(s) for api: _ui v1 auth login.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Auth Login API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_auth_login_get
    intent: Get the login state
    question: Is the user already logged in to Automation Hub?
  - id: api_automation_hub__ui_v1_auth_login_post
    intent: Log in to Automation Hub
    question: How do I sign in to Automation Hub with a username and password?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-api-ui-v1-auth-login-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Auth Logout API from Red Hat Ansible Automation Platform — 1 operation(s) for api: _ui v1 auth logout.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Auth Logout API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_auth_logout_post
    intent: Log out of the Automation Hub UI
    question: How do I sign out of the Automation Hub web UI?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-ui-v1-auth-logout-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Collection_Signing API from Red Hat Ansible Automation Platform — 5 operation(s) for api: _ui v1 collection_signing.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Collection_Signing API'
  phrasing_intents:
  - id: _api_automation-hub__ui_v1_collection_signing_api_automation_hub__ui_v1_collection_signing_sign
    intent: Sign a collection in Automation Hub
    question: How do I sign an Ansible collection so it can be distributed?
  - id: _api_automation-hub__ui_v1_collection_signing_{path}_api_automation_hub__ui_v1_collection_signing_sign
    intent: Sign a collection at a path
    question: Can I sign a collection when I only know its path?
  - id: _api_automation-hub__ui_v1_collection_signing_{path}_{namespace}_api_automation_hub__ui_v1_collection_signing_sign
    intent: Sign a collection namespace
    question: How do I sign a collection namespace in Automation Hub?
  - id: _api_automation-hub__ui_v1_collection_signing_{path}_{namespace}_{collection}_api_automation_hub__ui_v1_collection_signing_sign
    intent: Sign a single collection
    question: How do I sign one specific collection in my namespace?
  - id: _api_automation-hub__ui_v1_collection_signing_{path}_{namespace}_{collection}_{version}_api_automation_hub__ui_v1_collection_signing_sign
    intent: Sign a specific collection version
    question: How do I sign a single released version of an Ansible collection in Automation Hub?
  phrasing_ops: 5
  slug: red-hat-ansible-automation-platform-api-ui-v1-collection-signing-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Collection-Versions API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v1 collection-versions.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Collection-Versions API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_collection_versions_list
    intent: List collection versions
    question: Which versions of an Ansible collection are available in Automation Hub?
  - id: api_automation_hub__ui_v1_collection_versions_read
    intent: Get a collection version
    question: How do I inspect one version of an Ansible collection?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-api-ui-v1-collection-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Controllers API from Red Hat Ansible Automation Platform — 1 operation(s) for api: _ui v1 controllers.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Controllers API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_controllers_get
    intent: List Automation Hub controllers
    question: Which controllers are available in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-ui-v1-controllers-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Distributions API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v1 distributions.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Distributions API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_distributions_list
    intent: List Ansible distributions
    question: Which Ansible distributions are available to pull?
  - id: api_automation_hub__ui_v1_distributions_read
    intent: Inspect an Ansible distribution
    question: How do I see the details of one Ansible distribution?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-api-ui-v1-distributions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Feature-Flags API from Red Hat Ansible Automation Platform — 1 operation(s) for api: _ui v1 feature-flags.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Feature-Flags API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_feature_flags_get
    intent: List UI feature flags
    question: Which feature flags are enabled in the Automation Hub UI?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-ui-v1-feature-flags-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Imports Collections API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v1 imports collections.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Imports Collections API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_imports_collections_list
    intent: List collection import tasks
    question: Which collection imports have failed in Automation Hub?
  - id: api_automation_hub__ui_v1_imports_collections_read
    intent: Check a collection import task
    question: Did a specific collection import succeed?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-api-ui-v1-imports-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Landing-Page API from Red Hat Ansible Automation Platform — 1 operation(s) for api: _ui v1 landing-page.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Landing-Page API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_landing_page_read
    intent: Read the Automation Hub landing page
    question: What does the Automation Hub landing page show?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-ui-v1-landing-page-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Me API from Red Hat Ansible Automation Platform — 1 operation(s) for api: _ui v1 me.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Me API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_me_read
    intent: Get my Automation Hub user profile
    question: What username and email are on my Automation Hub account?
  - id: api_automation_hub__ui_v1_me_update
    intent: Update my Automation Hub user profile
    question: How do I change the password on my Automation Hub account?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-api-ui-v1-me-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 My-Distributions API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v1 my-distributions.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 My-Distributions API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_my_distributions_list
    intent: List my Ansible distributions
    question: Which Ansible distributions have I uploaded to Automation Hub?
  - id: api_automation_hub__ui_v1_my_distributions_read
    intent: Inspect an Ansible distribution
    question: What is the status of one of my Ansible distributions?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-api-ui-v1-my-distributions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 My-Namespaces API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v1 my-namespaces.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 My-Namespaces API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_my_namespaces_list
    intent: List my namespaces
    question: Which namespaces have I created in Automation Hub?
  - id: api_automation_hub__ui_v1_my_namespaces_create
    intent: Create a namespace
    question: How do I create a namespace for my organization?
  - id: api_automation_hub__ui_v1_my_namespaces_read
    intent: Inspect a namespace
    question: What company and email are on a namespace?
  - id: api_automation_hub__ui_v1_my_namespaces_update
    intent: Replace a namespace
    question: How do I overwrite a namespace's company and email?
  - id: api_automation_hub__ui_v1_my_namespaces_partial_update
    intent: Update a namespace
    question: Can I change just a namespace's email or avatar?
  - id: api_automation_hub__ui_v1_my_namespaces_delete
    intent: Delete a namespace
    question: Can I delete a namespace that still has collections in it?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-api-ui-v1-my-namespaces-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 My-Synclists API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v1 my-synclists.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 My-Synclists API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_my_synclists_list
    intent: List my sync lists
    question: Which sync lists have I created in Automation Hub?
  - id: api_automation_hub__ui_v1_my_synclists_create
    intent: Create a sync list
    question: How do I sync specific collections into my own distribution?
  - id: api_automation_hub__ui_v1_my_synclists_read
    intent: Inspect a sync list
    question: What collections and namespaces does a particular sync list include?
  - id: api_automation_hub__ui_v1_my_synclists_update
    intent: Replace a sync list
    question: How do I overwrite a sync list's collections and namespaces entirely?
  - id: api_automation_hub__ui_v1_my_synclists_partial_update
    intent: Change some fields on a sync list
    question: Can I change just the name of a sync list without resending everything?
  - id: api_automation_hub__ui_v1_my_synclists_delete
    intent: Delete a sync list
    question: How do I delete a sync list I no longer need?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-api-ui-v1-my-synclists-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 My-Synclists Curate API from Red Hat Ansible Automation Platform — 1 operation(s) for api: _ui v1 my-synclists curate.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 My-Synclists Curate API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_my_synclists_curate_curate
    intent: Curate a sync list of collections
    question: How do I curate a sync list with specific collections and namespaces?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-ui-v1-my-synclists-curate-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Namespaces API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v1 namespaces.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Namespaces API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_namespaces_list
    intent: List namespaces in Automation Hub
    question: Which namespaces exist in Automation Hub?
  - id: api_automation_hub__ui_v1_namespaces_create
    intent: Create a namespace
    question: How do I create a new namespace for my company?
  - id: api_automation_hub__ui_v1_namespaces_read
    intent: Inspect a namespace
    question: What details are stored for a namespace?
  - id: api_automation_hub__ui_v1_namespaces_update
    intent: Replace a namespace's details
    question: How do I overwrite all the fields of a namespace?
  - id: api_automation_hub__ui_v1_namespaces_partial_update
    intent: Update a namespace's fields
    question: Can I change just a namespace's email or description?
  - id: api_automation_hub__ui_v1_namespaces_delete
    intent: Delete a namespace
    question: Can I delete a namespace that still holds collections?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-api-ui-v1-namespaces-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Remotes API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v1 remotes.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Remotes API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_remotes_list
    intent: List collection remotes
    question: Which external content sources are configured as collection remotes?
  - id: api_automation_hub__ui_v1_remotes_create
    intent: Add a collection remote
    question: How do I sync collections from an external content source into Automation Hub?
  - id: api_automation_hub__ui_v1_remotes_read
    intent: Inspect a collection remote
    question: What URL and policy does a specific collection remote use?
  - id: api_automation_hub__ui_v1_remotes_update
    intent: Replace a collection remote
    question: How do I overwrite a collection remote's settings entirely?
  - id: api_automation_hub__ui_v1_remotes_partial_update
    intent: Change some fields of a collection remote
    question: Can I change just the proxy on an existing collection remote?
  - id: api_automation_hub__ui_v1_remotes_delete
    intent: Delete a collection remote
    question: How do I remove a collection remote I no longer sync?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-api-ui-v1-remotes-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Repo API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v1 repo.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Repo API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_repo_list
    intent: List collections in a distribution
    question: Which Ansible collections are in a given distribution?
  - id: api_automation_hub__ui_v1_repo_read
    intent: Get a collection's details from a distribution
    question: What metadata does a specific collection have in a distribution?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-api-ui-v1-repo-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Search API from Red Hat Ansible Automation Platform — 1 operation(s) for api: _ui v1 search.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Search API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_search_list
    intent: Search collections and roles
    question: How do I find an Ansible collection by name or namespace?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-ui-v1-search-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Settings API from Red Hat Ansible Automation Platform — 1 operation(s) for api: _ui v1 settings.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Settings API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_settings_get
    intent: Get Automation Hub UI settings
    question: What settings does the Automation Hub UI use?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-ui-v1-settings-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Synclists API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v1 synclists.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Synclists API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_synclists_list
    intent: List sync lists
    question: Which sync lists exist in Automation Hub?
  - id: api_automation_hub__ui_v1_synclists_create
    intent: Create a sync list
    question: How do I sync only certain collections into a distribution?
  - id: api_automation_hub__ui_v1_synclists_read
    intent: Inspect a sync list
    question: What collections and namespaces does a sync list include?
  - id: api_automation_hub__ui_v1_synclists_update
    intent: Replace a sync list
    question: How do I overwrite a sync list's collections and namespaces?
  - id: api_automation_hub__ui_v1_synclists_partial_update
    intent: Edit a sync list
    question: Can I change just the policy of a sync list?
  - id: api_automation_hub__ui_v1_synclists_delete
    intent: Delete a sync list
    question: How do I remove a sync list?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-api-ui-v1-synclists-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Tags API from Red Hat Ansible Automation Platform — 1 operation(s) for api: _ui v1 tags.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Tags API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_tags_list
    intent: List tags in Automation Hub
    question: What tags are available in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-ui-v1-tags-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Tags Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for api: _ui v1 tags collections.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Tags Collections API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_tags_collections_list
    intent: List collection tags
    question: Which tags are used on collections in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-ui-v1-tags-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Tags Roles API from Red Hat Ansible Automation Platform — 1 operation(s) for api: _ui v1 tags roles.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Tags Roles API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_tags_roles_list
    intent: List tags used on roles
    question: Which tags are used on roles in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-ui-v1-tags-roles-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V1 Users API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v1 users.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V1 Users API'
  phrasing_intents:
  - id: api_automation_hub__ui_v1_users_list
    intent: List users in Automation Hub
    question: Who are the users in Automation Hub?
  - id: api_automation_hub__ui_v1_users_create
    intent: Create a user in Automation Hub
    question: How do I add a new user to Automation Hub?
  - id: api_automation_hub__ui_v1_users_read
    intent: Inspect a user in Automation Hub
    question: What are the details of a specific user?
  - id: api_automation_hub__ui_v1_users_update
    intent: Replace a user's details
    question: How do I overwrite a user's full profile?
  - id: api_automation_hub__ui_v1_users_partial_update
    intent: Update an Automation Hub user
    question: How do I change a user's name or email in Automation Hub?
  - id: api_automation_hub__ui_v1_users_delete
    intent: Delete a user
    question: How do I remove a user from Automation Hub?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-api-ui-v1-users-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V2 Groups API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v2 groups.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V2 Groups API'
  phrasing_intents:
  - id: api_automation_hub__ui_v2_groups_list
    intent: List Automation Hub groups
    question: Which user groups exist in Automation Hub?
  - id: api_automation_hub__ui_v2_groups_create
    intent: Create an Automation Hub group
    question: How do I create a new group for my users?
  - id: api_automation_hub__ui_v2_groups_read
    intent: Inspect an Automation Hub group
    question: What are the details of a particular group?
  - id: api_automation_hub__ui_v2_groups_update
    intent: Replace an Automation Hub group
    question: How do I rename an existing group?
  - id: api_automation_hub__ui_v2_groups_partial_update
    intent: Partially update a group's name
    question: How do I change just the name of an existing Automation Hub group with a partial update?
  - id: api_automation_hub__ui_v2_groups_delete
    intent: Delete an Automation Hub group
    question: How do I remove a group?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-api-ui-v2-groups-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V2 Me API from Red Hat Ansible Automation Platform — 1 operation(s) for api: _ui v2 me.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V2 Me API'
  phrasing_intents:
  - id: api_automation_hub__ui_v2_me_read
    intent: Get my Automation Hub user profile
    question: Which Automation Hub user am I signed in as?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-ui-v2-me-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V2 Organizations API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v2 organizations.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V2 Organizations API'
  phrasing_intents:
  - id: api_automation_hub__ui_v2_organizations_list
    intent: List Automation Hub organizations
    question: Which organizations exist in Automation Hub?
  - id: api_automation_hub__ui_v2_organizations_create
    intent: Create an organization
    question: How do I create a new organization in Automation Hub?
  - id: api_automation_hub__ui_v2_organizations_read
    intent: Inspect an organization
    question: What details are stored for one organization?
  - id: api_automation_hub__ui_v2_organizations_update
    intent: Rename an organization
    question: How do I rename an existing organization?
  - id: api_automation_hub__ui_v2_organizations_partial_update
    intent: Rename an organization (patch)
    question: Can I rename an organization with a partial update?
  - id: api_automation_hub__ui_v2_organizations_delete
    intent: Delete an organization
    question: How do I delete an organization?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-api-ui-v2-organizations-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V2 Role_Definitions API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v2 role_definitions.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V2 Role_Definitions API'
  phrasing_intents:
  - id: api_automation_hub__ui_v2_role_definitions_list
    intent: List roles and permissions
    question: Which roles and permissions are defined in Automation Hub?
  - id: api_automation_hub__ui_v2_role_definitions_create
    intent: Create a custom role
    question: How do I create a custom role with specific permissions?
  - id: api_automation_hub__ui_v2_role_definitions_read
    intent: Inspect a role definition
    question: What permissions does a particular role grant?
  - id: api_automation_hub__ui_v2_role_definitions_update
    intent: Replace a role's permissions
    question: How do I overwrite a role's permissions entirely?
  - id: api_automation_hub__ui_v2_role_definitions_partial_update
    intent: Rename or describe a role
    question: Can I rename a role without touching its permissions?
  - id: api_automation_hub__ui_v2_role_definitions_delete
    intent: Delete a custom role
    question: How do I delete a custom role I no longer need?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-api-ui-v2-role-definitions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V2 Role_Definitions Team_Assignments API from Red Hat Ansible Automation Platform — 1 operation(s) for api: _ui v2 role_definitions team_assignments.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V2 Role_Definitions Team_Assignments API'
  phrasing_intents:
  - id: api_automation_hub__ui_v2_role_definitions_team_assignments_list
    intent: List the teams assigned to a role definition
    question: Which teams are assigned to a given role definition?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-ui-v2-role-definitions-team-assignments-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V2 Role_Definitions User_Assignments API from Red Hat Ansible Automation Platform — 1 operation(s) for api: _ui v2 role_definitions user_assignments.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V2 Role_Definitions User_Assignments API'
  phrasing_intents:
  - id: api_automation_hub__ui_v2_role_definitions_user_assignments_list
    intent: List users assigned to a role
    question: Who has been assigned to a particular role definition?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-ui-v2-role-definitions-user-assignments-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V2 Role_Metadata API from Red Hat Ansible Automation Platform — 1 operation(s) for api: _ui v2 role_metadata.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V2 Role_Metadata API'
  phrasing_intents:
  - id: api_automation_hub__ui_v2_role_metadata_get
    intent: Get role metadata for RBAC models
    question: Which permissions can a role have for each content type?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-ui-v2-role-metadata-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V2 Role_Team_Access API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v2 role_team_access.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V2 Role_Team_Access API'
  phrasing_intents:
  - id: _api_automation-hub__ui_v2_role_team_access_{model_name}_{id}_api_automation_hub__ui_v2_role_team_access_list
    intent: List users with access to a resource
    question: Who has access to a given collection or role?
  - id: _api_automation-hub__ui_v2_role_team_access_{model_name}_{id}_{actor_pk}_api_automation_hub__ui_v2_role_team_access_list
    intent: Show inheritance of a user's access
    question: How did a particular user end up with access to a resource?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-api-ui-v2-role-team-access-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V2 Role_Team_Assignments API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v2 role_team_assignments.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V2 Role_Team_Assignments API'
  phrasing_intents:
  - id: api_automation_hub__ui_v2_role_team_assignments_list
    intent: List team role assignments
    question: Which teams have what roles on my organizations and resources?
  - id: api_automation_hub__ui_v2_role_team_assignments_create
    intent: Give a team a role on an object
    question: How do I give a team read access to an organization?
  - id: api_automation_hub__ui_v2_role_team_assignments_read
    intent: Get a role team assignment
    question: What role and team does a specific assignment give?
  - id: api_automation_hub__ui_v2_role_team_assignments_delete
    intent: Revoke a team's role assignment
    question: How do I take away a team's access to an organization?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-api-ui-v2-role-team-assignments-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V2 Role_User_Access API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v2 role_user_access.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V2 Role_User_Access API'
  phrasing_intents:
  - id: _api_automation-hub__ui_v2_role_user_access_{model_name}_{id}_api_automation_hub__ui_v2_role_user_access_list
    intent: List users who have access to a resource
    question: Who has access to a particular resource in Automation Hub?
  - id: _api_automation-hub__ui_v2_role_user_access_{model_name}_{id}_{actor_pk}_api_automation_hub__ui_v2_role_user_access_list
    intent: Show how a user inherits access to a resource
    question: How does a specific user end up with their permissions on a resource?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-api-ui-v2-role-user-access-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V2 Role_User_Assignments API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v2 role_user_assignments.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V2 Role_User_Assignments API'
  phrasing_intents:
  - id: api_automation_hub__ui_v2_role_user_assignments_list
    intent: List user role assignments
    question: Which users have which roles on Automation Hub resources?
  - id: api_automation_hub__ui_v2_role_user_assignments_create
    intent: Assign a role to a user
    question: How do I give a user a role on an organization or resource?
  - id: api_automation_hub__ui_v2_role_user_assignments_read
    intent: Get a user role assignment
    question: What role and object does a specific assignment cover?
  - id: api_automation_hub__ui_v2_role_user_assignments_delete
    intent: Revoke a user role assignment
    question: How do I remove a user's role from an organization?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-api-ui-v2-role-user-assignments-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V2 Teams API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v2 teams.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V2 Teams API'
  phrasing_intents:
  - id: api_automation_hub__ui_v2_teams_list
    intent: List teams
    question: Which teams exist in Automation Hub?
  - id: api_automation_hub__ui_v2_teams_create
    intent: Create a team
    question: How do I create a new team?
  - id: api_automation_hub__ui_v2_teams_read
    intent: Inspect a team
    question: What details are stored for a team?
  - id: api_automation_hub__ui_v2_teams_update
    intent: Replace a team's name
    question: How do I rename a team?
  - id: api_automation_hub__ui_v2_teams_partial_update
    intent: Rename a team partially
    question: Can I rename a team without resending its other fields?
  - id: api_automation_hub__ui_v2_teams_delete
    intent: Delete a team
    question: How do I delete a team?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-api-ui-v2-teams-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: _Ui V2 Users API from Red Hat Ansible Automation Platform — 2 operation(s) for api: _ui v2 users.'
  name: 'Red Hat Ansible Automation Platform Api: _Ui V2 Users API'
  phrasing_intents:
  - id: api_automation_hub__ui_v2_users_list
    intent: List users in Automation Hub
    question: Which users are registered in Automation Hub?
  - id: api_automation_hub__ui_v2_users_create
    intent: Create a user
    question: How do I add a new user to Automation Hub?
  - id: api_automation_hub__ui_v2_users_read
    intent: Inspect a user
    question: What are the details of a specific user?
  - id: api_automation_hub__ui_v2_users_update
    intent: Replace a user's details
    question: How do I overwrite a user's full profile?
  - id: api_automation_hub__ui_v2_users_partial_update
    intent: Change a user's details
    question: Can I change just a user's email or password?
  - id: api_automation_hub__ui_v2_users_delete
    intent: Delete a user
    question: How do I remove a user from Automation Hub?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-api-ui-v2-users-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3.'
  name: 'Red Hat Ansible Automation Platform Api: V3 API'
  phrasing_intents:
  - id: api_automation_hub_v3_read
    intent: Read the Automation Hub v3 API
    question: Is there a legacy v3 endpoint for Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-v3-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Artifacts Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 artifacts collections.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Artifacts Collections API'
  phrasing_intents:
  - id: api_automation_hub_v3_artifacts_collections_get
    intent: Download an Ansible collection
    question: How do I download an Ansible collection from Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-v3-artifacts-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Auth Token API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 auth token.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Auth Token API'
  phrasing_intents:
  - id: api_automation_hub_v3_auth_token_post
    intent: Create or refresh an Automation Hub token
    question: How do I get a token to push collections to Automation Hub?
  - id: api_automation_hub_v3_auth_token_delete
    intent: Invalidate an Automation Hub token
    question: How do I revoke my Automation Hub token?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-api-v3-auth-token-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Collection_Versions All API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 collection_versions all.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Collection_Versions All API'
  phrasing_intents:
  - id: api_automation_hub_v3_collection_versions_all_get
    intent: List all collection versions
    question: Which versions of every collection are available in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-v3-collection-versions-all-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Collections All API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 collections all.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Collections All API'
  phrasing_intents:
  - id: api_automation_hub_v3_collections_all_get
    intent: List all collections
    question: Which Ansible collections are available in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-v3-collections-all-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Collections API from Red Hat Ansible Automation Platform — 2 operation(s) for api: v3 collections.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Collections API'
  phrasing_intents:
  - id: api_automation_hub_v3_collections_list
    intent: List collections in Automation Hub
    question: Which Ansible collections are available in Automation Hub?
  - id: api_automation_hub_v3_collections_read
    intent: Get a collection's details
    question: What are the details of a specific collection?
  - id: api_automation_hub_v3_collections_update
    intent: Set a collection's deprecation status
    question: How do I mark a collection as deprecated?
  - id: api_automation_hub_v3_collections_delete
    intent: Delete a collection
    question: How do I remove a collection from Automation Hub?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-api-v3-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Collections Versions API from Red Hat Ansible Automation Platform — 2 operation(s) for api: v3 collections versions.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Collections Versions API'
  phrasing_intents:
  - id: api_automation_hub_v3_collections_versions_list
    intent: List versions of an Ansible collection
    question: What versions of an Ansible collection are available in Automation Hub?
  - id: api_automation_hub_v3_collections_versions_read
    intent: Get one version of a collection
    question: How do I inspect a specific version of an Ansible collection?
  - id: api_automation_hub_v3_collections_versions_delete
    intent: Delete a collection version
    question: How do I remove an old version of an Ansible collection?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-api-v3-collections-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Collections Versions Copy API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 collections versions copy.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Collections Versions Copy API'
  phrasing_intents:
  - id: api_automation_hub_v3_collections_versions_copy_copy_content
    intent: Copy a collection version to another repository
    question: How do I copy an Ansible collection version from one repository to another?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-v3-collections-versions-copy-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Collections Versions Docs-Blob API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 collections versions docs-blob.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Collections Versions Docs-Blob API'
  phrasing_intents:
  - id: api_automation_hub_v3_collections_versions_docs_blob_read
    intent: Get a collection's docs blob
    question: How do I fetch the docs blob for an older collection version?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-v3-collections-versions-docs-blob-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Collections Versions Move API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 collections versions move.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Collections Versions Move API'
  phrasing_intents:
  - id: api_automation_hub_v3_collections_versions_move_move_content
    intent: Move content between collection repositories
    question: How do I move a file from one collection repository to another?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-v3-collections-versions-move-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Excludes API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 excludes.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Excludes API'
  phrasing_intents:
  - id: api_automation_hub_v3_excludes_read
    intent: List excluded items
    question: Which items are excluded from Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-v3-excludes-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Imports Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 imports collections.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Imports Collections API'
  phrasing_intents:
  - id: api_automation_hub_v3_imports_collections_read
    intent: Inspect a collection import
    question: Has my collection import finished?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-v3-imports-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Namespaces API from Red Hat Ansible Automation Platform — 2 operation(s) for api: v3 namespaces.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Namespaces API'
  phrasing_intents:
  - id: api_automation_hub_v3_namespaces_list
    intent: List Automation Hub namespaces
    question: Which namespaces exist in Automation Hub?
  - id: api_automation_hub_v3_namespaces_create
    intent: Create a namespace
    question: How do I create a new namespace for my company?
  - id: api_automation_hub_v3_namespaces_read
    intent: Inspect a namespace
    question: What company and email are on a namespace?
  - id: api_automation_hub_v3_namespaces_update
    intent: Replace a namespace's details
    question: How do I fully replace a namespace's company and email?
  - id: api_automation_hub_v3_namespaces_partial_update
    intent: Update a namespace
    question: Can I change just a namespace's description without resending everything?
  - id: api_automation_hub_v3_namespaces_delete
    intent: Delete a namespace
    question: How do I delete a namespace?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-api-v3-namespaces-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Openapi.Json API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 openapi.json.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Openapi.Json API'
  phrasing_intents:
  - id: api_automation_hub_v3_openapi.json_get
    intent: Get the Automation Hub OpenAPI spec
    question: Where is the OpenAPI spec for Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-v3-openapi-json-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Openapi.Yaml API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 openapi.yaml.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Openapi.Yaml API'
  phrasing_intents:
  - id: api_automation_hub_v3_openapi.yaml_get
    intent: Get the Automation Hub OpenAPI spec
    question: Where is the OpenAPI spec for Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-v3-openapi-yaml-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Plugin Ansible Client-Configuration API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 plugin ansible client-configuration.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Plugin Ansible Client-Configuration API'
  phrasing_intents:
  - id: api_automation_hub_v3_plugin_ansible_client_configuration_read
    intent: Get the Ansible Galaxy client configuration
    question: What settings does the ansible-galaxy client use?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-v3-plugin-ansible-client-configuration-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Plugin Ansible Content Collections All-Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 plugin ansible content collections all-collections.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Plugin Ansible Content Collections All-Collections API'
  phrasing_intents:
  - id: api_automation_hub_v3_plugin_ansible_content_collections_all_collections_list
    intent: List all collections in a distribution
    question: Which Ansible collections are available in a distribution?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-v3-plugin-ansible-content-collections-all-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Plugin Ansible Content Collections All-Versions API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 plugin ansible content collections all-versions.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Plugin Ansible Content Collections All-Versions API'
  phrasing_intents:
  - id: api_automation_hub_v3_plugin_ansible_content_collections_all_versions_list
    intent: List all versions of an Ansible collection
    question: Which versions of an Ansible collection are available for a given distribution base path?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-v3-plugin-ansible-content-collections-all-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Plugin Ansible Content Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 plugin ansible content collections.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Plugin Ansible Content Collections API'
  phrasing_intents:
  - id: api_automation_hub_v3_plugin_ansible_content_collections_read
    intent: List collections in an Ansible content repository
    question: Which Ansible collections are available in a given content repository?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-v3-plugin-ansible-content-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Plugin Ansible Content Collections Artifacts API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 plugin ansible content collections artifacts.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Plugin Ansible Content Collections Artifacts API'
  phrasing_intents:
  - id: api_automation_hub_v3_plugin_ansible_content_collections_artifacts_download
    intent: Download an Ansible collection artifact
    question: How do I download a specific collection artifact from Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-v3-plugin-ansible-content-collections-artifacts-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Plugin Ansible Content Collections Index API from Red Hat Ansible Automation Platform — 2 operation(s) for api: v3 plugin ansible content collections index.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Plugin Ansible Content Collections Index API'
  phrasing_intents:
  - id: api_automation_hub_v3_plugin_ansible_content_collections_index_list
    intent: List collections in an index
    question: Which Ansible collections are in the Automation Hub index for a distribution?
  - id: api_automation_hub_v3_plugin_ansible_content_collections_index_read
    intent: Get a collection in an index
    question: What is the latest version of a collection in an index?
  - id: api_automation_hub_v3_plugin_ansible_content_collections_index_update
    intent: Mark a collection deprecated in an index
    question: How do I mark a collection as deprecated in an index?
  - id: api_automation_hub_v3_plugin_ansible_content_collections_index_delete
    intent: Delete a collection from an index
    question: How do I remove a collection from an index?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-api-v3-plugin-ansible-content-collections-index-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Plugin Ansible Content Collections Index Versions API from Red Hat Ansible Automation Platform — 2 operation(s) for api: v3 plugin ansible content collections index versions.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Plugin Ansible Content Collections Index Versions API'
  phrasing_intents:
  - id: api_automation_hub_v3_plugin_ansible_content_collections_index_versions_list
    intent: List versions of an Ansible collection
    question: What versions of an Ansible collection are available in Automation Hub?
  - id: api_automation_hub_v3_plugin_ansible_content_collections_index_versions_read
    intent: Get one version of an Ansible collection
    question: How do I see the details of a specific collection version?
  - id: api_automation_hub_v3_plugin_ansible_content_collections_index_versions_delete
    intent: Delete a collection version
    question: How do I remove an old collection version from Automation Hub?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-api-v3-plugin-ansible-content-collections-index-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Plugin Ansible Content Collections Index Versions Docs-Blob API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 plugin ansible content collections index versions docs'
  name: 'Red Hat Ansible Automation Platform Api: V3 Plugin Ansible Content Collections Index Versions Docs-Blob API'
  phrasing_intents:
  - id: api_automation_hub_v3_plugin_ansible_content_collections_index_versions_docs_blob_read
    intent: Get a collection's documentation blob
    question: Where is the rendered documentation for an Ansible collection version?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-v3-plugin-ansible-content-collections-index-versions-docs-blob-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Plugin Ansible Content Namespaces API from Red Hat Ansible Automation Platform — 2 operation(s) for api: v3 plugin ansible content namespaces.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Plugin Ansible Content Namespaces API'
  phrasing_intents:
  - id: api_automation_hub_v3_plugin_ansible_content_namespaces_list
    intent: List content namespaces in a distribution
    question: Which content namespaces exist under a given distribution base path?
  - id: api_automation_hub_v3_plugin_ansible_content_namespaces_create
    intent: Create a content namespace
    question: How do I create a new content namespace for my collections?
  - id: api_automation_hub_v3_plugin_ansible_content_namespaces_read
    intent: Get a content namespace
    question: What company and email are set on a content namespace?
  - id: api_automation_hub_v3_plugin_ansible_content_namespaces_partial_update
    intent: Update a content namespace
    question: How do I change the description or email on an existing namespace?
  - id: api_automation_hub_v3_plugin_ansible_content_namespaces_delete
    intent: Delete a content namespace
    question: Can I delete a content namespace that still has collections under it?
  phrasing_ops: 5
  slug: red-hat-ansible-automation-platform-api-v3-plugin-ansible-content-namespaces-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Plugin Ansible Imports Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 plugin ansible imports collections.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Plugin Ansible Imports Collections API'
  phrasing_intents:
  - id: api_automation_hub_v3_plugin_ansible_imports_collections_read
    intent: Inspect an imported collection import
    question: Has my imported collection finished processing?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-api-v3-plugin-ansible-imports-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Api: V3 Plugin Ansible Search Collection-Versions API from Red Hat Ansible Automation Platform — 1 operation(s) for api: v3 plugin ansible search collection-versions.'
  name: 'Red Hat Ansible Automation Platform Api: V3 Plugin Ansible Search Collection-Versions API'
  phrasing_intents:
  - id: api_automation_hub_v3_plugin_ansible_search_collection_versions_list
    intent: Search collection versions across repositories
    question: How do I find a signed collection version across all my repositories?
  - id: api_automation_hub_v3_plugin_ansible_search_collection_versions_rebuild
    intent: Rebuild the collection version search index
    question: How do I rebuild the cross-repository collection version search index?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-api-v3-plugin-ansible-search-collection-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The app_urls API from Red Hat Ansible Automation Platform — 1 operation(s) for app_urls.
  name: Red Hat Ansible Automation Platform App URLS API
  phrasing_intents:
  - id: app_urls_list
    intent: List OAuth app URLs
    question: Which OAuth apps are registered and what are their URLs?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-app-urls-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The applications API from Red Hat Ansible Automation Platform — 3 operation(s) for applications.
  name: Red Hat Ansible Automation Platform Applications API
  phrasing_intents:
  - id: applications_list
    intent: List OAuth applications
    question: Which OAuth applications are registered in my organization?
  - id: applications_create
    intent: Register an OAuth application
    question: How do I register a new OAuth application for my organization?
  - id: applications_retrieve
    intent: Get an OAuth application
    question: What redirect URIs and grant type does a specific application have?
  - id: applications_update
    intent: Replace an OAuth application
    question: How do I overwrite an OAuth application's redirect URIs and grant type?
  - id: applications_partial_update
    intent: Update fields of an OAuth application
    question: Can I change just the redirect URIs of an application without resending everything?
  - id: applications_destroy
    intent: Delete an OAuth application
    question: How do I delete an OAuth application?
  - id: applications_tokens_list
    intent: List access tokens for an application
    question: Which access tokens have been issued to a particular application?
  phrasing_ops: 7
  slug: red-hat-ansible-automation-platform-applications-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Artifacts API from Red Hat Ansible Automation Platform — 2 operation(s) for artifacts.
  name: Red Hat Ansible Automation Platform Artifacts API
  phrasing_intents:
  - id: artifacts_list
    intent: List uploaded artifacts
    question: Which files have been uploaded to Automation Hub?
  - id: artifacts_create
    intent: Upload an artifact
    question: How do I upload a file to Automation Hub?
  - id: artifacts_read
    intent: Inspect an uploaded artifact
    question: What checksums are recorded for an uploaded artifact?
  - id: artifacts_delete
    intent: Delete an orphaned artifact
    question: How do I remove an artifact that is no longer used?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-artifacts-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The audit-rules API from Red Hat Ansible Automation Platform — 4 operation(s) for audit-rules.
  name: Red Hat Ansible Automation Platform Audit Rules API
  phrasing_intents:
  - id: audit_rules_list
    intent: List fired audit rules
    question: Which audit rules have fired in my organization?
  - id: audit_rules_actions_list
    intent: List actions taken by a fired rule
    question: What actions did a fired audit rule take?
  - id: audit_rules_events_list
    intent: List events that triggered a fired rule
    question: Which events triggered a fired audit rule?
  - id: audit_rules_retrieve
    intent: Get a fired audit rule
    question: What details are recorded for a fired audit rule?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-audit-rules-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The auth API from Red Hat Ansible Automation Platform — 3 operation(s) for auth.
  name: Red Hat Ansible Automation Platform Auth API
  phrasing_intents:
  - id: auth_session_preflight
    intent: Set a CSRF cookie for login
    question: How do I get a CSRF token before logging in to the web UI?
  - id: auth_session_login
    intent: Log in with username and password
    question: How do I log in to the web UI with a username and password?
  - id: auth_session_logout
    intent: Log out of the web session
    question: How do I log out of the web UI session?
  - id: token_refresh
    intent: Refresh a websocket access token
    question: How do I get a new websocket access token from a refresh token?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-auth-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The authenticator_maps API from Red Hat Ansible Automation Platform — 5 operation(s) for authenticator_maps.
  name: Red Hat Ansible Automation Platform Authenticator Maps API
  phrasing_intents:
  - id: authenticator_maps_list
    intent: List authenticator maps
    question: Which authenticator maps are configured for a given authenticator?
  - id: authenticator_maps_create
    intent: Create an authenticator map
    question: How do I map a user's authenticator to a role in an organization?
  - id: authenticator_maps_retrieve
    intent: Get an authenticator map
    question: What triggers and role does a particular authenticator map use?
  - id: authenticator_maps_update
    intent: Replace an authenticator map
    question: How do I change the triggers on an existing authenticator map?
  - id: authenticator_maps_partial_update
    intent: Edit an authenticator mapping
    question: How do I change the role or team a user gets from an SSO authenticator map?
  - id: authenticator_maps_destroy
    intent: Delete an authenticator map
    question: How do I delete an authenticator map?
  - id: authenticator_maps_authenticators_list
    intent: List authenticators in an authenticator map
    question: Which authenticator objects are linked to a given authenticator map?
  - id: authenticator_maps_authenticators_associate_create
    intent: Add authenticators to an authenticator map
    question: How do I add more authenticator objects to an existing authenticator map?
  phrasing_ops: 9
  slug: red-hat-ansible-automation-platform-authenticator-maps-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The authenticator_plugins API from Red Hat Ansible Automation Platform — 1 operation(s) for authenticator_plugins.
  name: Red Hat Ansible Automation Platform Authenticator Plugins API
  phrasing_intents:
  - id: authenticator_plugins_retrieve
    intent: List authentication plugins
    question: Which authentication plugins are available for my AAP instance?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-authenticator-plugins-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The authenticator_users API from Red Hat Ansible Automation Platform — 3 operation(s) for authenticator_users.
  name: Red Hat Ansible Automation Platform Authenticator Users API
  phrasing_intents:
  - id: authenticator_users_list
    intent: List users authenticated by an external authenticator
    question: Which users in AAP are authenticated by a particular external authenticator?
  - id: authenticator_users_retrieve
    intent: Get one authenticator user
    question: How do I look up a single user authenticated by an external authenticator?
  - id: authenticator_users_move_create
    intent: Move an authenticator user to another authenticator
    question: How do I move a user from one external authenticator to another?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-authenticator-users-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The authenticators API from Red Hat Ansible Automation Platform — 4 operation(s) for authenticators.
  name: Red Hat Ansible Automation Platform Authenticators API
  phrasing_intents:
  - id: authenticators_list
    intent: List authentication sources
    question: Which authentication sources are configured in Ansible Automation Platform?
  - id: authenticators_create
    intent: Create an authentication source
    question: How do I add a new SSO or GitHub Enterprise authenticator?
  - id: authenticators_retrieve
    intent: Get an authentication source
    question: How do I view one authenticator's settings?
  - id: authenticators_update
    intent: Replace an authentication source
    question: How do I overwrite an existing authenticator's configuration?
  - id: authenticators_partial_update
    intent: Update an authentication source
    question: How do I disable an authenticator without replacing it?
  - id: authenticators_destroy
    intent: Delete an authentication source
    question: How do I remove an authentication source?
  - id: authenticators_authenticator_maps_list
    intent: List authenticator maps
    question: Which user and team maps exist for an authenticator?
  - id: authenticators_users_list
    intent: List users authenticated by an authenticator
    question: Which users are authenticated through a given source?
  phrasing_ops: 8
  slug: red-hat-ansible-automation-platform-authenticators-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The AWX API API from Red Hat Ansible Automation Platform — 1 operation(s) for awx api.
  name: Red Hat Ansible Automation Platform AWX API
  phrasing_intents:
  - id: api_retrieve
    intent: List supported API versions
    question: Which versions of the AWX API are supported?
  - id: root_retrieve
    intent: List top-level API resources
    question: What top-level resources does the AWX API expose?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-awx-api-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The bulk API from Red Hat Ansible Automation Platform — 4 operation(s) for bulk.
  name: Red Hat Ansible Automation Platform Bulk API
  phrasing_intents:
  - id: bulk_retrieve
    intent: List top-level bulk resources
    question: Which top-level resources can I bulk retrieve?
  - id: bulk_host_create_retrieve
    intent: List hosts to be bulk created
    question: Which hosts are queued to be created in bulk?
  - id: bulk_host_create_create
    intent: Bulk create hosts in an inventory
    question: How do I add many hosts to an inventory in one request?
  - id: bulk_host_delete_retrieve
    intent: List hosts to be bulk deleted
    question: Which hosts are queued to be deleted in bulk?
  - id: bulk_host_delete_create
    intent: Bulk delete hosts
    question: How do I remove many hosts from an inventory at once?
  - id: bulk_job_launch_retrieve
    intent: List jobs to be bulk launched
    question: Which jobs are queued to be launched in bulk?
  - id: bulk_job_launch_create
    intent: Bulk launch jobs
    question: How do I launch many jobs in one request?
  phrasing_ops: 7
  slug: red-hat-ansible-automation-platform-bulk-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The constructed_inventories API from Red Hat Ansible Automation Platform — 2 operation(s) for constructed_inventories.
  name: Red Hat Ansible Automation Platform Constructed Inventories API
  phrasing_intents:
  - id: constructed_inventories_list
    intent: List constructed inventories
    question: What constructed inventories exist in my organization?
  - id: constructed_inventories_create
    intent: Create a constructed inventory
    question: How do I build an inventory from a constructed source?
  - id: constructed_inventories_retrieve
    intent: Get a constructed inventory
    question: What variables and source settings does a constructed inventory have?
  - id: constructed_inventories_update
    intent: Replace a constructed inventory
    question: How do I overwrite all fields of a constructed inventory?
  - id: constructed_inventories_partial_update
    intent: Update fields of a constructed inventory
    question: Can I change just the description of a constructed inventory?
  - id: constructed_inventories_destroy
    intent: Delete a constructed inventory
    question: Can I remove a constructed inventory I set up?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-constructed-inventories-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Content API from Red Hat Ansible Automation Platform — 1 operation(s) for content.
  name: Red Hat Ansible Automation Platform Content API
  phrasing_intents:
  - id: content_list
    intent: List content in Automation Hub
    question: What content is available in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-content-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Content: Blobs API from Red Hat Ansible Automation Platform — 2 operation(s) for content: blobs.'
  name: 'Red Hat Ansible Automation Platform Content: Blobs API'
  phrasing_intents:
  - id: content_container_blobs_list
    intent: List container image blobs
    question: Which container image blobs are stored in Automation Hub?
  - id: content_container_blobs_read
    intent: Inspect a container image blob
    question: What are the details of a container image blob?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-content-blobs-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Content: Collection_Deprecations API from Red Hat Ansible Automation Platform — 2 operation(s) for content: collection_deprecations.'
  name: 'Red Hat Ansible Automation Platform Content: Collection_Deprecations API'
  phrasing_intents:
  - id: content_ansible_collection_deprecations_list
    intent: List Ansible collection deprecations
    question: Which Ansible collections have been deprecated in Automation Hub?
  - id: content_ansible_collection_deprecations_create
    intent: Deprecate an Ansible collection
    question: How do I deprecate an Ansible collection in Automation Hub?
  - id: content_ansible_collection_deprecations_read
    intent: Inspect an Ansible collection deprecation
    question: What does a specific Ansible collection deprecation contain?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-content-collection-deprecations-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Content: Collection_Marks API from Red Hat Ansible Automation Platform — 2 operation(s) for content: collection_marks.'
  name: 'Red Hat Ansible Automation Platform Content: Collection_Marks API'
  phrasing_intents:
  - id: content_ansible_collection_marks_list
    intent: List marks on collection versions
    question: Which collections are marked with a particular value?
  - id: content_ansible_collection_marks_create
    intent: Mark a collection version
    question: How do I tag a collection version with a mark?
  - id: content_ansible_collection_marks_read
    intent: Inspect a collection version mark
    question: What value is set on a specific collection mark?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-content-collection-marks-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Content: Collection_Signatures API from Red Hat Ansible Automation Platform — 2 operation(s) for content: collection_signatures.'
  name: 'Red Hat Ansible Automation Platform Content: Collection_Signatures API'
  phrasing_intents:
  - id: content_ansible_collection_signatures_list
    intent: List signatures for collection versions
    question: Which GPG signatures exist for my Ansible collection versions?
  - id: content_ansible_collection_signatures_create
    intent: Create a signature for a collection version
    question: How do I sign an Ansible collection version so it can be verified?
  - id: content_ansible_collection_signatures_read
    intent: Inspect one collection version signature
    question: What public key fingerprint and signing service were used on a specific collection signature?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-content-collection-signatures-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Content: Collection_Versions API from Red Hat Ansible Automation Platform — 2 operation(s) for content: collection_versions.'
  name: 'Red Hat Ansible Automation Platform Content: Collection_Versions API'
  phrasing_intents:
  - id: content_ansible_collection_versions_list
    intent: List Ansible collection versions
    question: Which versions of an Ansible collection are available in Automation Hub?
  - id: content_ansible_collection_versions_create
    intent: Upload an Ansible collection version
    question: How do I upload a new version of an Ansible collection?
  - id: content_ansible_collection_versions_read
    intent: Inspect an Ansible collection version
    question: What is in a specific version of an Ansible collection?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-content-collection-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Content: Files API from Red Hat Ansible Automation Platform — 2 operation(s) for content: files.'
  name: 'Red Hat Ansible Automation Platform Content: Files API'
  phrasing_intents:
  - id: content_file_files_list
    intent: List file content units
    question: Which files are stored in my Automation Hub content?
  - id: content_file_files_create
    intent: Upload a file to content
    question: How do I add a file to Automation Hub content?
  - id: content_file_files_read
    intent: Inspect a file content unit
    question: What metadata does a file content unit have?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-content-files-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Content: Manifests API from Red Hat Ansible Automation Platform — 2 operation(s) for content: manifests.'
  name: 'Red Hat Ansible Automation Platform Content: Manifests API'
  phrasing_intents:
  - id: content_container_manifests_list
    intent: List container image manifests
    question: Which container image manifests are in my repository?
  - id: content_container_manifests_read
    intent: Inspect a container image manifest
    question: What details are in a specific container image manifest?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-content-manifests-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Content: Namespaces API from Red Hat Ansible Automation Platform — 3 operation(s) for content: namespaces.'
  name: 'Red Hat Ansible Automation Platform Content: Namespaces API'
  phrasing_intents:
  - id: content_ansible_namespaces_list
    intent: List Ansible namespace metadatas
    question: Which Ansible namespaces exist in Automation Hub?
  - id: content_ansible_namespaces_read
    intent: Inspect an Ansible namespace
    question: What metadata is stored for an Ansible namespace?
  - id: content_ansible_namespaces_avatar
    intent: Get an Ansible namespace's logo
    question: Where can I download the logo for an Ansible namespace?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-content-namespaces-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Content: Roles API from Red Hat Ansible Automation Platform — 2 operation(s) for content: roles.'
  name: 'Red Hat Ansible Automation Platform Content: Roles API'
  phrasing_intents:
  - id: content_ansible_roles_list
    intent: List Ansible roles
    question: Which Ansible roles are available in Automation Hub?
  - id: content_ansible_roles_create
    intent: Upload an Ansible role
    question: How do I upload a role to Automation Hub?
  - id: content_ansible_roles_read
    intent: Inspect an Ansible role
    question: What does a specific role contain?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-content-roles-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Content: Signatures API from Red Hat Ansible Automation Platform — 2 operation(s) for content: signatures.'
  name: 'Red Hat Ansible Automation Platform Content: Signatures API'
  phrasing_intents:
  - id: content_container_signatures_list
    intent: List image manifest signatures
    question: Which container image signatures are stored in Automation Hub?
  - id: content_container_signatures_read
    intent: Inspect a container manifest signature
    question: How do I inspect one container image signature?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-content-signatures-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Content: Tags API from Red Hat Ansible Automation Platform — 2 operation(s) for content: tags.'
  name: 'Red Hat Ansible Automation Platform Content: Tags API'
  phrasing_intents:
  - id: content_container_tags_list
    intent: List container image tags
    question: Which tags point to a given container image digest?
  - id: content_container_tags_read
    intent: Inspect a container image tag
    question: What does a specific container image tag point to?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-content-tags-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Contentguards API from Red Hat Ansible Automation Platform — 1 operation(s) for contentguards.
  name: Red Hat Ansible Automation Platform Contentguards API
  phrasing_intents:
  - id: contentguards_list
    intent: List content guards
    question: Which content guards are configured in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-contentguards-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Contentguards: Composite API from Red Hat Ansible Automation Platform — 6 operation(s) for contentguards: composite.'
  name: 'Red Hat Ansible Automation Platform Contentguards: Composite API'
  phrasing_intents:
  - id: contentguards_core_composite_list
    intent: List composite content guards
    question: Which composite content guards exist in Automation Hub?
  - id: contentguards_core_composite_create
    intent: Create a composite content guard
    question: How do I create a composite guard that checks several content guards?
  - id: contentguards_core_composite_read
    intent: Inspect a composite content guard
    question: What guards does a composite guard check?
  - id: contentguards_core_composite_update
    intent: Replace a composite content guard
    question: How do I overwrite a composite guard's guards list?
  - id: contentguards_core_composite_partial_update
    intent: Change a composite guard's guards
    question: Can I change just the guards on a composite guard?
  - id: contentguards_core_composite_delete
    intent: Delete a composite content guard
    question: How do I delete a composite guard?
  - id: contentguards_core_composite_add_role
    intent: Grant a role on a composite guard
    question: How do I give a user or group a role on a composite guard?
  - id: contentguards_core_composite_list_roles
    intent: List roles on a composite guard
    question: Which roles are assigned to a composite guard?
  phrasing_ops: 10
  slug: red-hat-ansible-automation-platform-contentguards-composite-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Contentguards: Content_Redirect API from Red Hat Ansible Automation Platform — 6 operation(s) for contentguards: content_redirect.'
  name: 'Red Hat Ansible Automation Platform Contentguards: Content_Redirect API'
  phrasing_intents:
  - id: contentguards_core_content_redirect_list
    intent: List content redirect content guards
    question: Which content redirect guards protect preauthenticated redirects to the content app?
  - id: contentguards_core_content_redirect_create
    intent: Create a content redirect content guard
    question: How do I protect preauthenticated content app redirects with a content guard?
  - id: contentguards_core_content_redirect_read
    intent: Inspect a content redirect content guard
    question: What does a particular content redirect guard protect?
  - id: contentguards_core_content_redirect_update
    intent: Replace a content redirect content guard
    question: How do I rename an existing content redirect guard?
  - id: contentguards_core_content_redirect_partial_update
    intent: Rename or redescribe a content redirect guard
    question: Can I rename a content redirect guard without resending everything?
  - id: contentguards_core_content_redirect_delete
    intent: Delete a content redirect content guard
    question: How do I remove a content redirect guard protecting content app redirects?
  - id: contentguards_core_content_redirect_add_role
    intent: Grant a role on a content redirect guard
    question: How do I give a user or group access to a content redirect guard?
  - id: contentguards_core_content_redirect_list_roles
    intent: List roles on a content redirect guard
    question: Who has which roles on a content redirect guard?
  phrasing_ops: 10
  slug: red-hat-ansible-automation-platform-contentguards-content-redirect-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Contentguards: Header API from Red Hat Ansible Automation Platform — 6 operation(s) for contentguards: header.'
  name: 'Red Hat Ansible Automation Platform Contentguards: Header API'
  phrasing_intents:
  - id: contentguards_core_header_list
    intent: List header content guards
    question: Which header content guards protect the Automation Hub content app?
  - id: contentguards_core_header_create
    intent: Create a header content guard
    question: How do I protect the content app with a custom header value?
  - id: contentguards_core_header_read
    intent: Inspect a header content guard
    question: What header name and value does a given header guard check?
  - id: contentguards_core_header_update
    intent: Replace a header content guard
    question: How do I overwrite a header guard's name, header and value in one request?
  - id: contentguards_core_header_partial_update
    intent: Change some fields of a header guard
    question: Can I change just the description of a header guard?
  - id: contentguards_core_header_delete
    intent: Delete a header content guard
    question: How do I remove a header guard protecting the content app?
  - id: contentguards_core_header_add_role
    intent: Grant a role on a header guard
    question: How do I give a user or group read access to a header guard?
  - id: contentguards_core_header_list_roles
    intent: List roles on a header guard
    question: Who has which roles on a header guard?
  phrasing_ops: 10
  slug: red-hat-ansible-automation-platform-contentguards-header-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Contentguards: Rbac API from Red Hat Ansible Automation Platform — 6 operation(s) for contentguards: rbac.'
  name: 'Red Hat Ansible Automation Platform Contentguards: Rbac API'
  phrasing_intents:
  - id: contentguards_core_rbac_list
    intent: List RBAC content guards
    question: Which RBAC content guards protect my collections?
  - id: contentguards_core_rbac_create
    intent: Create an RBAC content guard
    question: How do I protect collections with role-based access?
  - id: contentguards_core_rbac_read
    intent: Inspect an RBAC content guard
    question: Who has access to a particular content guard?
  - id: contentguards_core_rbac_update
    intent: Replace an RBAC content guard
    question: Can I rename an existing content guard?
  - id: contentguards_core_rbac_partial_update
    intent: Rename or redescribe a content guard
    question: Can I change just the description of a content guard?
  - id: contentguards_core_rbac_delete
    intent: Delete an RBAC content guard
    question: How do I remove a content guard protecting my collections?
  - id: contentguards_core_rbac_add_role
    intent: Grant a role on a content guard
    question: How do I let a user or group download a protected collection?
  - id: contentguards_core_rbac_list_roles
    intent: List roles assigned to an RBAC content guard
    question: Which roles have been assigned to an RBAC content guard?
  phrasing_ops: 10
  slug: red-hat-ansible-automation-platform-contentguards-rbac-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Contentguards: Rhsm API from Red Hat Ansible Automation Platform — 2 operation(s) for contentguards: rhsm.'
  name: 'Red Hat Ansible Automation Platform Contentguards: Rhsm API'
  phrasing_intents:
  - id: contentguards_certguard_rhsm_list
    intent: List RHSM content guards
    question: Which content guards are configured for Red Hat Satellite client certificates?
  - id: contentguards_certguard_rhsm_create
    intent: Create an RHSM cert guard
    question: How do I require client certificates signed by a Red Hat Satellite CA?
  - id: contentguards_certguard_rhsm_read
    intent: Inspect an RHSM cert guard
    question: What CA certificate does an RHSM cert guard use?
  - id: contentguards_certguard_rhsm_update
    intent: Replace an RHSM cert guard
    question: How do I overwrite an RHSM cert guard's CA certificate?
  - id: contentguards_certguard_rhsm_partial_update
    intent: Rename or redescribe an RHSM cert guard
    question: Can I rename an RHSM cert guard without resending its CA certificate?
  - id: contentguards_certguard_rhsm_delete
    intent: Delete an RHSM cert guard
    question: How do I remove an RHSM cert guard?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-contentguards-rhsm-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Contentguards: X509 API from Red Hat Ansible Automation Platform — 2 operation(s) for contentguards: x509.'
  name: 'Red Hat Ansible Automation Platform Contentguards: X509 API'
  phrasing_intents:
  - id: contentguards_certguard_x509_list
    intent: List X.509 certificate guards
    question: Which certificate guards are configured for client certificate verification?
  - id: contentguards_certguard_x509_create
    intent: Create an X.509 certificate guard
    question: How do I require client certificates signed by a specific CA?
  - id: contentguards_certguard_x509_read
    intent: Inspect an X.509 certificate guard
    question: What CA certificate does a given X.509 guard use?
  - id: contentguards_certguard_x509_update
    intent: Replace an X.509 certificate guard
    question: How do I replace the CA certificate on an existing X.509 guard?
  - id: contentguards_certguard_x509_partial_update
    intent: Rename or relabel an X.509 guard
    question: Can I rename an existing X.509 guard without touching its CA certificate?
  - id: contentguards_certguard_x509_delete
    intent: Delete an X.509 certificate guard
    question: How do I remove a client certificate guard?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-contentguards-x509-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The credentials API from Red Hat Ansible Automation Platform — 10 operation(s) for credentials.
  name: Red Hat Ansible Automation Platform Credentials API
  phrasing_intents:
  - id: credentials_list
    intent: List credentials
    question: Which credentials are stored in AWX?
  - id: credentials_create
    intent: Create a credential
    question: How do I add a new credential to AWX?
  - id: credentials_retrieve
    intent: Get a credential
    question: How do I view the inputs of one credential?
  - id: credentials_update
    intent: Replace a credential
    question: How do I overwrite a credential's inputs and type?
  - id: credentials_partial_update
    intent: Update a credential's inputs
    question: How do I change just the inputs of a credential without replacing it?
  - id: credentials_destroy
    intent: Delete a credential
    question: How do I delete a credential?
  - id: credentials_access_list_list
    intent: List who can access a credential
    question: Who has access to a given credential?
  - id: credentials_activity_stream_list
    intent: List the activity stream of a credential
    question: What has changed on a credential over time?
  phrasing_ops: 17
  slug: red-hat-ansible-automation-platform-credentials-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The dashboard API from Red Hat Ansible Automation Platform — 2 operation(s) for dashboard.
  name: Red Hat Ansible Automation Platform Dashboard API
  phrasing_intents:
  - id: dashboard_retrieve
    intent: Get the AWX dashboard overview
    question: What does the AWX dashboard show at a glance?
  - id: dashboard_graphs_jobs_retrieve
    intent: Get the jobs graph for the dashboard
    question: How many jobs have run on my platform?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-dashboard-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The decision-environments API from Red Hat Ansible Automation Platform — 2 operation(s) for decision-environments.
  name: Red Hat Ansible Automation Platform Decision Environments API
  phrasing_intents:
  - id: decision_environments_list
    intent: List decision environments
    question: Which decision environments exist in my organization?
  - id: decision_environments_create
    intent: Create a decision environment
    question: How do I create a decision environment for my event-driven automation?
  - id: decision_environments_retrieve
    intent: Get a decision environment
    question: What image and credential does a decision environment use?
  - id: decision_environments_partial_update
    intent: Update a decision environment
    question: Can I change the image URL of an existing decision environment?
  - id: decision_environments_destroy
    intent: Delete a decision environment
    question: How do I delete a decision environment?
  phrasing_ops: 5
  slug: red-hat-ansible-automation-platform-decision-environments-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Distributions: Ansible API from Red Hat Ansible Automation Platform — 8 operation(s) for distributions: ansible.'
  name: 'Red Hat Ansible Automation Platform Distributions: Ansible API'
  phrasing_intents:
  - id: distributions_ansible_ansible_list
    intent: List Ansible distributions
    question: Which Ansible distributions are published on Automation Hub?
  - id: distributions_ansible_ansible_create
    intent: Publish an Ansible distribution
    question: How do I publish an Ansible collection over HTTP so it can be installed?
  - id: distributions_ansible_ansible_read
    intent: Inspect an Ansible distribution
    question: What base path and content guard does a published Ansible distribution use?
  - id: distributions_ansible_ansible_update
    intent: Replace an Ansible distribution
    question: How do I change the base path or content guard of an existing Ansible distribution?
  - id: distributions_ansible_ansible_partial_update
    intent: Change an Ansible distribution
    question: Can I rename an Ansible distribution without replacing it?
  - id: distributions_ansible_ansible_delete
    intent: Delete an Ansible distribution
    question: How do I stop serving an Ansible collection by removing its distribution?
  - id: distributions_ansible_ansible_add_role
    intent: Grant a role on an Ansible distribution
    question: How do I give a user or group read access to an Ansible distribution?
  - id: distributions_ansible_ansible_list_roles
    intent: List roles on an Ansible distribution
    question: Which users and groups have roles on an Ansible distribution?
  phrasing_ops: 12
  slug: red-hat-ansible-automation-platform-distributions-ansible-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Distributions API from Red Hat Ansible Automation Platform — 1 operation(s) for distributions.
  name: Red Hat Ansible Automation Platform Distributions API
  phrasing_intents:
  - id: distributions_list
    intent: List Ansible distributions
    question: Which Ansible distributions are available for my collections?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-distributions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Distributions: Artifacts API from Red Hat Ansible Automation Platform — 2 operation(s) for distributions: artifacts.'
  name: 'Red Hat Ansible Automation Platform Distributions: Artifacts API'
  phrasing_intents:
  - id: distributions_core_artifacts_list
    intent: List artifact distributions
    question: Which artifact distributions serve collections in Automation Hub?
  - id: distributions_core_artifacts_read
    intent: Inspect an artifact distribution
    question: What does a particular artifact distribution serve?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-distributions-artifacts-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Distributions: Container API from Red Hat Ansible Automation Platform — 8 operation(s) for distributions: container.'
  name: 'Red Hat Ansible Automation Platform Distributions: Container API'
  phrasing_intents:
  - id: distributions_container_container_list
    intent: List container distributions
    question: Which container distributions serve my Ansible content?
  - id: distributions_container_container_create
    intent: Create a container distribution
    question: How do I serve a container image from a repository over a base path?
  - id: distributions_container_container_read
    intent: Inspect a container distribution
    question: What base path and repository does a container distribution serve?
  - id: distributions_container_container_update
    intent: Replace a container distribution
    question: How do I fully replace a container distribution's base path and name?
  - id: distributions_container_container_partial_update
    intent: Change a container distribution's base path or name
    question: Can I rename a container distribution without replacing it?
  - id: distributions_container_container_delete
    intent: Delete a container distribution
    question: How do I remove a container distribution I no longer serve?
  - id: distributions_container_container_add_role
    intent: Grant a role on a container distribution
    question: How do I give a user or group read access to a container distribution?
  - id: distributions_container_container_list_roles
    intent: List roles on a container distribution
    question: Which users and groups have roles on a container distribution?
  phrasing_ops: 12
  slug: red-hat-ansible-automation-platform-distributions-container-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Distributions: File API from Red Hat Ansible Automation Platform — 8 operation(s) for distributions: file.'
  name: 'Red Hat Ansible Automation Platform Distributions: File API'
  phrasing_intents:
  - id: distributions_file_file_list
    intent: List file distributions
    question: Which base paths host file distributions of my collections?
  - id: distributions_file_file_create
    intent: Create a file distribution
    question: How do I publish a repository's files at a custom base path?
  - id: distributions_file_file_read
    intent: Inspect a file distribution
    question: What base path and publication does a given file distribution use?
  - id: distributions_file_file_update
    intent: Replace a file distribution
    question: How do I overwrite a file distribution's base path and name in one call?
  - id: distributions_file_file_partial_update
    intent: Change a file distribution's base path or labels
    question: Can I change just the base path of an existing file distribution?
  - id: distributions_file_file_delete
    intent: Delete a file distribution
    question: How do I remove a file distribution so clients stop serving its files?
  - id: distributions_file_file_add_role
    intent: Grant a role on a file distribution
    question: How do I give a user or group read access to a file distribution?
  - id: distributions_file_file_list_roles
    intent: List roles on a file distribution
    question: Which users and groups have roles on a file distribution?
  phrasing_ops: 12
  slug: red-hat-ansible-automation-platform-distributions-file-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Distributions: Pull-Through API from Red Hat Ansible Automation Platform — 8 operation(s) for distributions: pull-through.'
  name: 'Red Hat Ansible Automation Platform Distributions: Pull-Through API'
  phrasing_intents:
  - id: distributions_container_pull_through_list
    intent: List container pull-through distributions
    question: Which container pull-through distributions serve content from my remotes?
  - id: distributions_container_pull_through_create
    intent: Create a container pull-through distribution
    question: How do I serve a remote container registry through a pull-through distribution?
  - id: distributions_container_pull_through_read
    intent: Inspect a container pull-through distribution
    question: What remote and base path does a container pull-through distribution use?
  - id: distributions_container_pull_through_update
    intent: Replace a container pull-through distribution
    question: How do I fully replace a container pull-through distribution's remote and base path?
  - id: distributions_container_pull_through_partial_update
    intent: Change a container pull-through distribution
    question: How do I rename a container pull-through distribution?
  - id: distributions_container_pull_through_delete
    intent: Delete a container pull-through distribution
    question: How do I remove a container pull-through distribution?
  - id: distributions_container_pull_through_add_role
    intent: Grant a role on a container pull-through distribution
    question: How do I give a user or group read access to a container pull-through distribution?
  - id: distributions_container_pull_through_list_roles
    intent: List roles on a container pull-through distribution
    question: Who has which roles on a container pull-through distribution?
  phrasing_ops: 12
  slug: red-hat-ansible-automation-platform-distributions-pull-through-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Docs: Api.Json API from Red Hat Ansible Automation Platform — 1 operation(s) for docs: api.json.'
  name: 'Red Hat Ansible Automation Platform Docs: Api.Json API'
  phrasing_intents:
  - id: docs_api.json_get
    intent: Get the API documentation JSON
    question: Where can I download the full OpenAPI JSON for Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-docs-api-json-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The docs API from Red Hat Ansible Automation Platform — 1 operation(s) for docs.
  name: Red Hat Ansible Automation Platform Docs API
  phrasing_intents:
  - id: docs_schema_retrieve
    intent: Get the API docs schema
    question: Where is the OpenAPI schema for the AAP gateway API?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-docs-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Docs: Api.Yaml API from Red Hat Ansible Automation Platform — 1 operation(s) for docs: api.yaml.'
  name: 'Red Hat Ansible Automation Platform Docs: Api.Yaml API'
  phrasing_intents:
  - id: docs_api.yaml_get
    intent: Download the API specification
    question: Where can I download the full API specification for Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-docs-api-yaml-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Domains API from Red Hat Ansible Automation Platform — 2 operation(s) for domains.
  name: Red Hat Ansible Automation Platform Domains API
  phrasing_intents:
  - id: domains_list
    intent: List content domains
    question: Which content domains exist in Automation Hub?
  - id: domains_create
    intent: Create a content domain
    question: How do I create a new domain for storing collections?
  - id: domains_read
    intent: Inspect a content domain
    question: What storage class and settings does a domain use?
  - id: domains_update
    intent: Replace a content domain
    question: How do I fully replace a domain's storage class and settings?
  - id: domains_partial_update
    intent: Rename or change a domain's settings
    question: Can I rename a domain without touching its storage settings?
  - id: domains_delete
    intent: Delete a content domain
    question: How do I delete a domain I no longer need?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-domains-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The eda-credentials API from Red Hat Ansible Automation Platform — 5 operation(s) for eda-credentials.
  name: Red Hat Ansible Automation Platform Eda Credentials API
  phrasing_intents:
  - id: eda_credentials_list
    intent: List EDA credentials
    question: Which EDA credentials are stored in my organization?
  - id: eda_credentials_create
    intent: Create an EDA credential
    question: How do I store a new API key as an EDA credential?
  - id: eda_credentials_input_sources_list
    intent: List input sources of an EDA credential
    question: Where does a given EDA credential get its inputs from?
  - id: eda_credentials_retrieve
    intent: Get an EDA credential
    question: What inputs are stored in a specific EDA credential?
  - id: eda_credentials_partial_update
    intent: Update an EDA credential
    question: Can I change the inputs on an existing EDA credential?
  - id: eda_credentials_destroy
    intent: Delete an EDA credential
    question: How do I remove an EDA credential?
  - id: eda_credentials_copy_create
    intent: Copy an EDA credential
    question: Can I duplicate an existing EDA credential?
  - id: eda_credentials_test_create
    intent: Test an EDA credential
    question: Can I test an external credential before using it?
  phrasing_ops: 8
  slug: red-hat-ansible-automation-platform-eda-credentials-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The event-streams API from Red Hat Ansible Automation Platform — 3 operation(s) for event-streams.
  name: Red Hat Ansible Automation Platform Event Streams API
  phrasing_intents:
  - id: event_streams_list
    intent: List event streams
    question: Which event streams are configured in my organization?
  - id: event_streams_create
    intent: Create an event stream
    question: How do I create an event stream that sends events to an external service?
  - id: event_streams_activations_list
    intent: List activations of an event stream
    question: Which activations are running for a given event stream?
  - id: event_streams_retrieve
    intent: Get an event stream
    question: What credential and headers does a specific event stream use?
  - id: event_streams_partial_update
    intent: Update an event stream
    question: Can I rename an existing event stream?
  - id: event_streams_destroy
    intent: Delete an event stream
    question: How do I delete an event stream I no longer need?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-event-streams-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The execution_environments API from Red Hat Ansible Automation Platform — 5 operation(s) for execution_environments.
  name: Red Hat Ansible Automation Platform Execution Environments API
  phrasing_intents:
  - id: execution_environments_list
    intent: List execution environments
    question: Which execution environments are available for running jobs?
  - id: execution_environments_create
    intent: Create an execution environment
    question: How do I create a new execution environment for running jobs?
  - id: execution_environments_retrieve
    intent: Get an execution environment
    question: What image and pull policy does a specific execution environment use?
  - id: execution_environments_update
    intent: Replace an execution environment
    question: How do I overwrite an execution environment's image and name in one call?
  - id: execution_environments_partial_update
    intent: Rename or change an execution environment
    question: Can I rename an execution environment without resending its image?
  - id: execution_environments_destroy
    intent: Delete an execution environment
    question: How do I delete an execution environment I no longer use?
  - id: execution_environments_activity_stream_list
    intent: List an execution environment's activity stream
    question: What changes have been made to an execution environment over time?
  - id: execution_environments_copy_retrieve
    intent: Get an execution environment's copy details
    question: What does a copy of an execution environment look like before I create it?
  phrasing_ops: 10
  slug: red-hat-ansible-automation-platform-execution-environments-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Exporters: Filesystem API from Red Hat Ansible Automation Platform — 2 operation(s) for exporters: filesystem.'
  name: 'Red Hat Ansible Automation Platform Exporters: Filesystem API'
  phrasing_intents:
  - id: exporters_core_filesystem_list
    intent: List filesystem exporters
    question: Which filesystem exporters are configured to export collections to a directory?
  - id: exporters_core_filesystem_create
    intent: Create a filesystem exporter
    question: How do I export collections to a directory on the filesystem?
  - id: exporters_core_filesystem_read
    intent: Inspect a filesystem exporter
    question: Where does a particular filesystem exporter export collections to?
  - id: exporters_core_filesystem_update
    intent: Replace a filesystem exporter
    question: How do I overwrite a filesystem exporter's path and method in one request?
  - id: exporters_core_filesystem_partial_update
    intent: Rename or move a filesystem exporter
    question: Can I change just the path of an existing filesystem exporter?
  - id: exporters_core_filesystem_delete
    intent: Delete a filesystem exporter
    question: How do I remove a filesystem exporter?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-exporters-filesystem-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Exporters: Filesystem Exports API from Red Hat Ansible Automation Platform — 2 operation(s) for exporters: filesystem exports.'
  name: 'Red Hat Ansible Automation Platform Exporters: Filesystem Exports API'
  phrasing_intents:
  - id: exporters_core_filesystem_exports_list
    intent: List exports from a filesystem exporter
    question: Which exports has my filesystem exporter created?
  - id: exporters_core_filesystem_exports_create
    intent: Export a publication to a filesystem exporter
    question: How do I export a publication to a filesystem exporter?
  - id: exporters_core_filesystem_exports_read
    intent: Inspect a filesystem export
    question: What state is a particular filesystem export in?
  - id: exporters_core_filesystem_exports_delete
    intent: Delete a filesystem export
    question: How do I remove an old export from a filesystem exporter?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-exporters-filesystem-exports-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Exporters: Pulp API from Red Hat Ansible Automation Platform — 2 operation(s) for exporters: pulp.'
  name: 'Red Hat Ansible Automation Platform Exporters: Pulp API'
  phrasing_intents:
  - id: exporters_core_pulp_list
    intent: List Pulp exporters
    question: Which Pulp exporters are configured to export collections?
  - id: exporters_core_pulp_create
    intent: Create a Pulp exporter
    question: How do I export collections to a file system directory?
  - id: exporters_core_pulp_read
    intent: Inspect a Pulp exporter
    question: What repositories and path does a Pulp exporter use?
  - id: exporters_core_pulp_update
    intent: Replace a Pulp exporter
    question: How do I overwrite a Pulp exporter's name, path and repositories?
  - id: exporters_core_pulp_partial_update
    intent: Change a Pulp exporter's path or repositories
    question: Can I change just the path of a Pulp exporter?
  - id: exporters_core_pulp_delete
    intent: Delete a Pulp exporter
    question: How do I remove a Pulp exporter?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-exporters-pulp-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Exporters: Pulp Exports API from Red Hat Ansible Automation Platform — 2 operation(s) for exporters: pulp exports.'
  name: 'Red Hat Ansible Automation Platform Exporters: Pulp Exports API'
  phrasing_intents:
  - id: exporters_core_pulp_exports_list
    intent: List exports from a Pulp exporter
    question: Which exports have been run on a Pulp exporter?
  - id: exporters_core_pulp_exports_create
    intent: Export repositories from a Pulp exporter
    question: How do I export a set of repositories from a Pulp exporter?
  - id: exporters_core_pulp_exports_read
    intent: Inspect a Pulp export
    question: What is the status of a Pulp export?
  - id: exporters_core_pulp_exports_delete
    intent: Delete a Pulp export
    question: How do I delete a Pulp export?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-exporters-pulp-exports-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Galaxy_Ng: Container-Distribution-Proxy API from Red Hat Ansible Automation Platform — 1 operation(s) for galaxy_ng: container-distribution-proxy.'
  name: 'Red Hat Ansible Automation Platform Galaxy_Ng: Container-Distribution-Proxy API'
  phrasing_intents:
  - id: galaxy_ng_container_distribution_proxy_read
    intent: Inspect a container distribution
    question: How do I look up a container distribution by its ID?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-galaxy-ng-container-distribution-proxy-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Galaxy_Ng: Registry-Remote API from Red Hat Ansible Automation Platform — 1 operation(s) for galaxy_ng: registry-remote.'
  name: 'Red Hat Ansible Automation Platform Galaxy_Ng: Registry-Remote API'
  phrasing_intents:
  - id: galaxy_ng_registry_remote_read
    intent: Inspect a container registry remote
    question: How do I look up a container registry remote by its ID?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-galaxy-ng-registry-remote-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Gateway API from Red Hat Ansible Automation Platform — 1 operation(s) for gateway.
  name: Red Hat Ansible Automation Platform Gateway API
  phrasing_intents:
  - id: api_gateway_retrieve
    intent: Get the API gateway root
    question: What does the API gateway root return?
  - id: root_retrieve
    intent: List the gateway's API endpoints
    question: Which API endpoints does the gateway expose?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-gateway-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Groups: Roles API from Red Hat Ansible Automation Platform — 2 operation(s) for groups: roles.'
  name: 'Red Hat Ansible Automation Platform Groups: Roles API'
  phrasing_intents:
  - id: groups_roles_list
    intent: List roles granted to a group
    question: Which roles are granted to a particular user group?
  - id: groups_roles_create
    intent: Grant a role to a group
    question: How do I give a group a role on a content object?
  - id: groups_roles_read
    intent: Inspect a group role
    question: What does a specific group role grant?
  - id: groups_roles_delete
    intent: Revoke a role from a group
    question: How do I take a role away from a group?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-groups-roles-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Groups: Users API from Red Hat Ansible Automation Platform — 4 operation(s) for groups: users.'
  name: 'Red Hat Ansible Automation Platform Groups: Users API'
  phrasing_intents:
  - id: _api_automation-hub__ui_v1_groups_{group_pk}_users_groups_users_list
    intent: List users in a UI group
    question: Who are the members of a group in the UI?
  - id: _api_automation-hub__ui_v1_groups_{group_pk}_users_groups_users_create
    intent: Add a user to a UI group
    question: How do I add a user to a group in the UI?
  - id: _api_automation-hub__ui_v1_groups_{group_pk}_users_{id}_groups_users_delete
    intent: Remove a user from a UI group
    question: How do I remove a user from a group in the UI?
  - id: _api_automation-hub_pulp_api_v3_groups_{group_pk}_users_groups_users_list
    intent: List users in a Pulp group
    question: Who belongs to a group in the Pulp API?
  - id: _api_automation-hub_pulp_api_v3_groups_{group_pk}_users_groups_users_create
    intent: Add a user to an Automation Hub group
    question: How do I add a user to a group in Automation Hub?
  - id: _api_automation-hub_pulp_api_v3_groups_{group_pk}_users_{id}_groups_users_delete
    intent: Remove a user from a group
    question: How do I take a user out of a group?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-groups-users-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The health API from Red Hat Ansible Automation Platform — 3 operation(s) for health.
  name: Red Hat Ansible Automation Platform Health API
  phrasing_intents:
  - id: health_retrieve
    intent: Check that the service is alive
    question: Is the Ansible AI Connect service up and running?
  - id: health_status_retrieve
    intent: Check service health with backend status
    question: Is the service healthy and are its backend servers responding?
  - id: health_status_chatbot_retrieve
    intent: Check the chatbot health
    question: Is the chatbot service up and responding?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-health-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The host_metric_summary_monthly API from Red Hat Ansible Automation Platform — 1 operation(s) for host_metric_summary_monthly.
  name: Red Hat Ansible Automation Platform Host Metric Summary Monthly API
  phrasing_intents:
  - id: host_metric_summary_monthly_list
    intent: List monthly host metric summaries
    question: How many hosts did each role level manage each month?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-host-metric-summary-monthly-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The host_metrics API from Red Hat Ansible Automation Platform — 2 operation(s) for host_metrics.
  name: Red Hat Ansible Automation Platform Host Metrics API
  phrasing_intents:
  - id: host_metrics_list
    intent: List host metrics
    question: Which hosts have the highest CPU or memory usage?
  - id: host_metrics_retrieve
    intent: Get a host metrics record
    question: What CPU and memory metrics were recorded for one host?
  - id: host_metrics_destroy
    intent: Delete a host metrics record
    question: Can I remove old host metrics data?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-host-metrics-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The hosts API from Red Hat Ansible Automation Platform — 13 operation(s) for hosts.
  name: Red Hat Ansible Automation Platform Hosts API
  phrasing_intents:
  - id: hosts_list
    intent: List hosts in an inventory
    question: Which hosts are in my inventory?
  - id: hosts_create
    intent: Add a host to an inventory
    question: How do I add a new host to an inventory?
  - id: hosts_retrieve
    intent: Get a host's details
    question: What variables and details are set on a host?
  - id: hosts_update
    intent: Replace a host's details
    question: How do I overwrite a host's variables in full?
  - id: hosts_partial_update
    intent: Change some host variables
    question: Can I change only a host's variables without resending everything?
  - id: hosts_destroy
    intent: Remove a host from an inventory
    question: How do I remove a host from an inventory?
  - id: hosts_activity_stream_list
    intent: List a host's activity stream
    question: What has happened to a host over time?
  - id: hosts_ad_hoc_command_events_list
    intent: List events of an ad hoc command on a host
    question: What did an ad hoc command on a host actually output?
  phrasing_ops: 21
  slug: red-hat-ansible-automation-platform-hosts-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The http_ports API from Red Hat Ansible Automation Platform — 5 operation(s) for http_ports.
  name: Red Hat Ansible Automation Platform HTTP Ports API
  phrasing_intents:
  - id: http_ports_list
    intent: List HTTP ports on the gateway
    question: Which ports does the AAP gateway listen on?
  - id: http_ports_create
    intent: Create an HTTP port on the gateway
    question: How do I add a new port for my own service to the AAP gateway?
  - id: http_ports_retrieve
    intent: Get a gateway HTTP port
    question: What port number and name does a specific gateway port have?
  - id: http_ports_update
    intent: Replace a gateway HTTP port
    question: How do I change the port number of an existing gateway port?
  - id: http_ports_partial_update
    intent: Change a gateway HTTP port
    question: Can I change just the name of a gateway port without resending everything?
  - id: http_ports_destroy
    intent: Delete a gateway HTTP port
    question: How do I remove a gateway port I no longer use?
  - id: http_ports_routes_list
    intent: List routes on a gateway port
    question: Which routes are attached to a particular gateway port?
  - id: http_ports_routes_associate_create
    intent: Add routes to a gateway port
    question: How do I attach additional routes to a gateway port?
  phrasing_ops: 9
  slug: red-hat-ansible-automation-platform-http-ports-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Importers: Pulp API from Red Hat Ansible Automation Platform — 2 operation(s) for importers: pulp.'
  name: 'Red Hat Ansible Automation Platform Importers: Pulp API'
  phrasing_intents:
  - id: importers_core_pulp_list
    intent: List Pulp importers
    question: Which Pulp importers are configured in Automation Hub?
  - id: importers_core_pulp_create
    intent: Create a Pulp importer
    question: How do I import a Pulp export into a Pulp importer?
  - id: importers_core_pulp_read
    intent: Inspect a Pulp importer
    question: What repo mapping does a Pulp importer use?
  - id: importers_core_pulp_update
    intent: Replace a Pulp importer
    question: How do I overwrite a Pulp importer's name and mapping?
  - id: importers_core_pulp_partial_update
    intent: Rename or remap a Pulp importer
    question: Can I change just a Pulp importer's name?
  - id: importers_core_pulp_delete
    intent: Delete a Pulp importer
    question: How do I remove a Pulp importer I no longer use?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-importers-pulp-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Importers: Pulp Import-Check API from Red Hat Ansible Automation Platform — 1 operation(s) for importers: pulp import-check.'
  name: 'Red Hat Ansible Automation Platform Importers: Pulp Import-Check API'
  phrasing_intents:
  - id: pulp_import_check_post
    intent: Validate Pulp import parameters
    question: Is the table-of-contents file I plan to use for a Pulp import valid?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-importers-pulp-import-check-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Importers: Pulp Imports API from Red Hat Ansible Automation Platform — 2 operation(s) for importers: pulp imports.'
  name: 'Red Hat Ansible Automation Platform Importers: Pulp Imports API'
  phrasing_intents:
  - id: importers_core_pulp_imports_list
    intent: List Pulp imports on a core importer
    question: Which Pulp exports have been imported on a core importer?
  - id: importers_core_pulp_imports_create
    intent: Import a Pulp export into a core importer
    question: How do I import a Pulp export into a core importer?
  - id: importers_core_pulp_imports_read
    intent: Inspect a Pulp import
    question: What state is a Pulp import in?
  - id: importers_core_pulp_imports_delete
    intent: Delete a Pulp import
    question: Can I remove a Pulp import from a core importer?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-importers-pulp-imports-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The instance_groups API from Red Hat Ansible Automation Platform — 6 operation(s) for instance_groups.
  name: Red Hat Ansible Automation Platform Instance Groups API
  phrasing_intents:
  - id: instance_groups_list
    intent: List instance groups
    question: Which instance groups exist in my AWX setup?
  - id: instance_groups_create
    intent: Create an instance group
    question: How do I create a new group of execution instances?
  - id: instance_groups_retrieve
    intent: Get an instance group
    question: What are the settings of one instance group?
  - id: instance_groups_update
    intent: Replace an instance group's settings
    question: How do I overwrite all settings of an instance group at once?
  - id: instance_groups_partial_update
    intent: Update an instance group
    question: Can I change the maximum concurrent jobs on an instance group?
  - id: instance_groups_destroy
    intent: Delete an instance group
    question: How do I delete an instance group?
  - id: instance_groups_access_list_list
    intent: List users and teams that can access an instance group
    question: Who has access to a particular instance group?
  - id: instance_groups_instances_list
    intent: List instances in an instance group
    question: Which instances belong to a given instance group?
  phrasing_ops: 11
  slug: red-hat-ansible-automation-platform-instance-groups-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The instances API from Red Hat Ansible Automation Platform — 8 operation(s) for instances.
  name: Red Hat Ansible Automation Platform Instances API
  phrasing_intents:
  - id: instances_list
    intent: List controller instances
    question: Which controller instances are running in my Ansible Automation Platform deployment?
  - id: instances_create
    intent: Create a controller instance
    question: How do I add a new controller instance to my deployment?
  - id: instances_retrieve
    intent: Get a controller instance
    question: What hostname and state does a specific controller instance have?
  - id: instances_update
    intent: Replace a controller instance
    question: How do I fully replace a controller instance's settings?
  - id: instances_partial_update
    intent: Change some fields of a controller instance
    question: Can I disable an instance without replacing it?
  - id: instances_health_check_retrieve
    intent: Check a controller instance's health
    question: Is a particular controller instance healthy?
  - id: instances_health_check_create
    intent: Trigger a health check on an instance
    question: Can I force a health check on a controller instance?
  - id: instances_install_bundle_retrieve
    intent: Get an instance's install bundle
    question: What install bundle does a controller instance need?
  phrasing_ops: 13
  slug: red-hat-ansible-automation-platform-instances-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The inventories API from Red Hat Ansible Automation Platform — 19 operation(s) for inventories.
  name: Red Hat Ansible Automation Platform Inventories API
  phrasing_intents:
  - id: inventories_list
    intent: List inventories
    question: Which inventories exist in my organization?
  - id: inventories_create
    intent: Create an inventory
    question: How do I create a new inventory for my hosts?
  - id: inventories_retrieve
    intent: Get an inventory
    question: What are the details of one inventory?
  - id: inventories_update
    intent: Replace an inventory
    question: How do I overwrite an inventory's variables and host filter?
  - id: inventories_partial_update
    intent: Change an inventory's variables
    question: Can I change just an inventory's variables without resending everything?
  - id: inventories_destroy
    intent: Delete an inventory
    question: Can I delete an inventory that is still in use?
  - id: inventories_access_list_list
    intent: List users with access to an inventory
    question: Who has access to a given inventory?
  - id: inventories_activity_stream_list
    intent: List the activity stream of an inventory
    question: What has happened to an inventory recently?
  phrasing_ops: 35
  slug: red-hat-ansible-automation-platform-inventories-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The inventory_sources API from Red Hat Ansible Automation Platform — 12 operation(s) for inventory_sources.
  name: Red Hat Ansible Automation Platform Inventory Sources API
  phrasing_intents:
  - id: inventory_sources_list
    intent: List inventory sources
    question: Which inventory sources are configured in AWX?
  - id: inventory_sources_create
    intent: Create an inventory source
    question: How do I import hosts from Azure into AWX?
  - id: inventory_sources_retrieve
    intent: Get an inventory source
    question: What source type and variables does a given inventory source use?
  - id: inventory_sources_update
    intent: Replace an inventory source
    question: How do I change the source type of an existing inventory source?
  - id: inventory_sources_partial_update
    intent: Update fields of an inventory source
    question: Can I change just the description of an inventory source?
  - id: inventory_sources_destroy
    intent: Delete an inventory source
    question: How do I remove an inventory source?
  - id: inventory_sources_activity_stream_list
    intent: List an inventory source's activity stream
    question: What has happened to an inventory source recently?
  - id: inventory_sources_credentials_list
    intent: List credentials attached to an inventory source
    question: Which credentials are attached to an inventory source?
  phrasing_ops: 24
  slug: red-hat-ansible-automation-platform-inventory-sources-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The inventory_updates API from Red Hat Ansible Automation Platform — 7 operation(s) for inventory_updates.
  name: Red Hat Ansible Automation Platform Inventory Updates API
  phrasing_intents:
  - id: inventory_updates_list
    intent: List inventory update runs
    question: Which inventory updates have run on my inventories?
  - id: inventory_updates_retrieve
    intent: Get an inventory update run
    question: What was the result of a specific inventory update?
  - id: inventory_updates_destroy
    intent: Delete an inventory update run
    question: Can I delete an inventory update run?
  - id: inventory_updates_cancel_retrieve
    intent: Cancel an inventory update
    question: How do I stop an inventory update that is still running?
  - id: inventory_updates_cancel_create
    intent: Cancel a running inventory update
    question: How do I halt an inventory update job that is currently in progress?
  - id: inventory_updates_credentials_list
    intent: List credentials used by an inventory update
    question: Which credentials did an inventory update use?
  - id: inventory_updates_events_list
    intent: List events from an inventory update
    question: What events happened during an inventory update?
  - id: inventory_updates_notifications_list
    intent: List notifications from an inventory update
    question: Did an inventory update send notifications?
  phrasing_ops: 9
  slug: red-hat-ansible-automation-platform-inventory-updates-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The job_events API from Red Hat Ansible Automation Platform — 2 operation(s) for job_events.
  name: Red Hat Ansible Automation Platform Job Events API
  phrasing_intents:
  - id: job_events_retrieve
    intent: Get one job event
    question: How do I read a single job event by its ID?
  - id: job_events_children_list
    intent: List child events of a job event
    question: How do I see the child events of a job event?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-job-events-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The job_host_summaries API from Red Hat Ansible Automation Platform — 1 operation(s) for job_host_summaries.
  name: Red Hat Ansible Automation Platform Job Host Summaries API
  phrasing_intents:
  - id: job_host_summaries_retrieve
    intent: Get a job host summary
    question: How do I see the summary of a single job host?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-job-host-summaries-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The job_templates API from Red Hat Ansible Automation Platform — 22 operation(s) for job_templates.
  name: Red Hat Ansible Automation Platform Job Templates API
  phrasing_intents:
  - id: job_templates_list
    intent: List job templates
    question: Which job templates are available to run on AWX?
  - id: job_templates_create
    intent: Create a job template
    question: How do I create a job template that runs a playbook on a project?
  - id: job_templates_retrieve
    intent: Get a job template
    question: What playbook and inventory does a given job template use?
  - id: job_templates_update
    intent: Replace a job template's settings
    question: How do I overwrite a job template's playbook and inventory in one request?
  - id: job_templates_partial_update
    intent: Update fields of a job template
    question: Can I change just a job template's description without resending everything?
  - id: job_templates_destroy
    intent: Delete a job template
    question: How do I delete a job template I no longer use?
  - id: job_templates_access_list_list
    intent: List who has access to a job template
    question: Which users and teams can run a particular job template?
  - id: job_templates_activity_stream_list
    intent: List the activity stream of a job template
    question: What has changed on a job template over time?
  phrasing_ops: 40
  slug: red-hat-ansible-automation-platform-job-templates-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The jobs API from Red Hat Ansible Automation Platform — 13 operation(s) for jobs.
  name: Red Hat Ansible Automation Platform Jobs API
  phrasing_intents:
  - id: jobs_list
    intent: List jobs
    question: Which jobs have run on my automation controller?
  - id: jobs_retrieve
    intent: Get a job
    question: What is the status of a specific job?
  - id: jobs_destroy
    intent: Delete a job
    question: How do I delete a job that is still running?
  - id: jobs_activity_stream_list
    intent: List a job's activity stream
    question: Who changed a job and when?
  - id: jobs_cancel_retrieve
    intent: Check whether a job can be cancelled
    question: Is a running job still eligible to be cancelled?
  - id: jobs_cancel_create
    intent: Cancel a running job
    question: How do I stop a job that is still running?
  - id: jobs_create_schedule_retrieve
    intent: Get the schedule form for a job
    question: What schedule settings does a job accept before scheduling it?
  - id: jobs_create_schedule_create
    intent: Schedule a job
    question: How do I schedule a job to run at a later time?
  phrasing_ops: 17
  slug: red-hat-ansible-automation-platform-jobs-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The jwt_claims API from Red Hat Ansible Automation Platform — 1 operation(s) for jwt_claims.
  name: Red Hat Ansible Automation Platform JWT Claims API
  phrasing_intents:
  - id: jwt_claims_retrieve
    intent: Get a user's JWT claims by Ansible ID
    question: What claims does a user have in the Ansible Automation Platform?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-jwt-claims-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The jwt_key API from Red Hat Ansible Automation Platform — 1 operation(s) for jwt_key.
  name: Red Hat Ansible Automation Platform JWT Key API
  phrasing_intents:
  - id: jwt_key_retrieve
    intent: Get the JWT public key
    question: Where do I get the public key to verify JWT tokens against?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-jwt-key-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The labels API from Red Hat Ansible Automation Platform — 2 operation(s) for labels.
  name: Red Hat Ansible Automation Platform Labels API
  phrasing_intents:
  - id: labels_list
    intent: List labels
    question: Which labels are defined in AWX?
  - id: labels_create
    intent: Create a label
    question: How do I create a label to tag hosts or projects?
  - id: labels_retrieve
    intent: Get a label
    question: What name and organization does a given label have?
  - id: labels_update
    intent: Replace a label
    question: How do I rename a label or move it to another organization?
  - id: labels_partial_update
    intent: Rename a label
    question: Can I change just a label's name without resending its organization?
  phrasing_ops: 5
  slug: red-hat-ansible-automation-platform-labels-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The mesh_visualizer API from Red Hat Ansible Automation Platform — 1 operation(s) for mesh_visualizer.
  name: Red Hat Ansible Automation Platform Mesh Visualizer API
  phrasing_intents:
  - id: mesh_visualizer_retrieve
    intent: Get the mesh visualizer configuration
    question: What does the mesh visualizer currently show?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-mesh-visualizer-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The metrics API from Red Hat Ansible Automation Platform — 1 operation(s) for metrics.
  name: Red Hat Ansible Automation Platform Metrics API
  phrasing_intents:
  - id: metrics_retrieve
    intent: Get AWX metrics
    question: What metrics does AWX expose about its performance?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-metrics-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The notification_templates API from Red Hat Ansible Automation Platform — 5 operation(s) for notification_templates.
  name: Red Hat Ansible Automation Platform Notification Templates API
  phrasing_intents:
  - id: notification_templates_list
    intent: List notification templates
    question: Which notification templates are configured in AWX?
  - id: notification_templates_create
    intent: Create a notification template
    question: How do I send email notifications from AWX?
  - id: notification_templates_retrieve
    intent: Get a notification template
    question: What type and configuration does one notification template have?
  - id: notification_templates_update
    intent: Replace a notification template
    question: How do I overwrite a notification template's type and configuration?
  - id: notification_templates_partial_update
    intent: Update fields on a notification template
    question: Can I change just the description of a notification template?
  - id: notification_templates_destroy
    intent: Delete a notification template
    question: How do I delete a notification template I no longer use?
  - id: notification_templates_copy_retrieve
    intent: Get a copy of a notification template
    question: What would a copy of a notification template look like before I create it?
  - id: notification_templates_copy_create
    intent: Copy a notification template
    question: Can I duplicate an existing notification template with a new name?
  phrasing_ops: 10
  slug: red-hat-ansible-automation-platform-notification-templates-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The notifications API from Red Hat Ansible Automation Platform — 2 operation(s) for notifications.
  name: Red Hat Ansible Automation Platform Notifications API
  phrasing_intents:
  - id: notifications_list
    intent: List notifications
    question: How do I see all the notifications sent to me?
  - id: notifications_retrieve
    intent: Get a notification
    question: How do I read one specific notification?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-notifications-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Orphans API from Red Hat Ansible Automation Platform — 1 operation(s) for orphans.
  name: Red Hat Ansible Automation Platform Orphans API
  phrasing_intents:
  - id: orphans_delete
    intent: Delete orphaned content and artifacts (deprecated)
    question: Is there still a deprecated call to delete all orphaned content and artifacts?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-orphans-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Orphans: Cleanup API from Red Hat Ansible Automation Platform — 1 operation(s) for orphans: cleanup.'
  name: 'Red Hat Ansible Automation Platform Orphans: Cleanup API'
  phrasing_intents:
  - id: orphans_cleanup_cleanup
    intent: Clean up orphaned content and artifacts
    question: How do I remove orphaned content and artifacts from Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-orphans-cleanup-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The project_updates API from Red Hat Ansible Automation Platform — 7 operation(s) for project_updates.
  name: Red Hat Ansible Automation Platform Project Updates API
  phrasing_intents:
  - id: project_updates_list
    intent: List project update runs
    question: Which project update runs have failed recently?
  - id: project_updates_retrieve
    intent: Get a project update run
    question: What was the outcome of one project update run?
  - id: project_updates_destroy
    intent: Delete a project update run
    question: How do I delete a project update run that is still running?
  - id: project_updates_cancel_retrieve
    intent: Check cancellation of a project update
    question: Has the cancellation of a project update run been processed?
  - id: project_updates_cancel_create
    intent: Cancel a running project update
    question: How do I stop a project update that is still running?
  - id: project_updates_events_list
    intent: List events of a project update
    question: What events happened during a project update run?
  - id: project_updates_notifications_list
    intent: List notifications from a project update
    question: Which notifications were sent from a project update run?
  - id: project_updates_scm_inventory_updates_list
    intent: List SCM inventory updates from a project update
    question: Which SCM inventory updates came from a project update run?
  phrasing_ops: 9
  slug: red-hat-ansible-automation-platform-project-updates-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Publications API from Red Hat Ansible Automation Platform — 1 operation(s) for publications.
  name: Red Hat Ansible Automation Platform Publications API
  phrasing_intents:
  - id: publications_list
    intent: List publications
    question: Which publications have been created in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-publications-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Publications: File API from Red Hat Ansible Automation Platform — 6 operation(s) for publications: file.'
  name: 'Red Hat Ansible Automation Platform Publications: File API'
  phrasing_intents:
  - id: publications_file_file_list
    intent: List file publications
    question: Which file publications have been created for my file repositories?
  - id: publications_file_file_create
    intent: Publish file content to a publication
    question: How do I publish a file repository version so it can be hosted?
  - id: publications_file_file_read
    intent: Inspect a file publication
    question: What metadata does a file publication contain?
  - id: publications_file_file_delete
    intent: Delete a file publication
    question: Can I delete a file publication I no longer need?
  - id: publications_file_file_add_role
    intent: Grant a role on a file publication
    question: How do I give a user or group read access to a file publication?
  - id: publications_file_file_list_roles
    intent: List roles on a file publication
    question: Who has which roles on a given file publication?
  - id: publications_file_file_my_permissions
    intent: Check my permissions on a file publication
    question: What permissions do I have on a file publication?
  - id: publications_file_file_remove_role
    intent: Revoke a role from a file publication
    question: How do I revoke a user's role on a file publication?
  phrasing_ops: 8
  slug: red-hat-ansible-automation-platform-publications-file-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: api.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_get
    intent: Get the Ansible Galaxy API
    question: What does the Ansible Galaxy API return for a given path?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V1 Roles API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: api v1 roles.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V1 Roles API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v1_roles_get
    intent: List roles in an Ansible Galaxy path
    question: Which roles are available in an Ansible Galaxy path?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v1-roles-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V1 Roles Versions API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: api v1 roles versions.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V1 Roles Versions API'
  phrasing_intents:
  - id: api_v1_roles_versions_list
    intent: List versions of an Ansible role
    question: What versions of an Ansible role are available in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v1-roles-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: api v3.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_read
    intent: Read the Galaxy v3 API root
    question: What does the Galaxy v3 API root return?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Artifacts Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: api v3 artifacts collections.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Artifacts Collections API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_artifacts_collections_get
    intent: Download an Ansible collection artifact
    question: How do I download a collection artifact from Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-artifacts-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Collection_Versions All API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: api v3 collection_versions all.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Collection_Versions All API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_collection_versions_all_list
    intent: List all collection versions in a galaxy path
    question: How do I get every collection version in an Ansible Galaxy path?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-collection-versions-all-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Collections All API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: api v3 collections all.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Collections All API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_collections_all_list
    intent: List all Ansible collections
    question: Which Ansible collections are available in the Galaxy API?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-collections-all-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Collections API from Red Hat Ansible Automation Platform — 2 operation(s) for pulp_ansible: api v3 collections.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Collections API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_collections_list
    intent: List Ansible collections in a Galaxy path
    question: Which Ansible collections are available in a given Galaxy path?
  - id: pulp_ansible_galaxy_api_v3_collections_read
    intent: Get an Ansible collection
    question: How do I view the details of one Ansible collection?
  - id: pulp_ansible_galaxy_api_v3_collections_update
    intent: Mark an Ansible collection as deprecated
    question: How do I deprecate an Ansible collection?
  - id: pulp_ansible_galaxy_api_v3_collections_delete
    intent: Delete an Ansible collection
    question: How do I remove an Ansible collection from a Galaxy path?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Collections Versions API from Red Hat Ansible Automation Platform — 2 operation(s) for pulp_ansible: api v3 collections versions.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Collections Versions API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_collections_versions_list
    intent: List versions of an Ansible collection
    question: What versions of an Ansible collection are available in Automation Hub?
  - id: pulp_ansible_galaxy_api_v3_collections_versions_read
    intent: Get one version of an Ansible collection
    question: How do I read the details of a specific collection version?
  - id: pulp_ansible_galaxy_api_v3_collections_versions_delete
    intent: Delete a collection version
    question: How do I remove an old version of an Ansible collection?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-collections-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Collections Versions Docs-Blob API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: api v3 collections versions docs-blob.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Collections Versions Docs-Blob API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_collections_versions_docs_blob_read
    intent: Get a collection's documentation blob
    question: How do I download the documentation blob for an Ansible collection version?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-collections-versions-docs-blob-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Imports Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: api v3 imports collections.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Imports Collections API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_imports_collections_read
    intent: Inspect an Ansible collection import
    question: Has my uploaded Ansible collection finished importing?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-imports-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Namespaces API from Red Hat Ansible Automation Platform — 2 operation(s) for pulp_ansible: api v3 namespaces.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Namespaces API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_namespaces_list
    intent: List Ansible Galaxy namespaces
    question: Which Ansible Galaxy namespaces exist for a given path?
  - id: pulp_ansible_galaxy_api_v3_namespaces_read
    intent: Get an Ansible Galaxy namespace
    question: What details are stored for one Ansible Galaxy namespace?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-namespaces-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Plugin Ansible Client-Configuration API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: api v3 plugin ansible client-configuration.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Plugin Ansible Client-Configuration API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_client_configuration_read
    intent: Get the ansible-galaxy client configuration
    question: What client configuration does ansible-galaxy use for a given path?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-plugin-ansible-client-configuration-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Plugin Ansible Content Collections All-Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: api v3 plugin ansible content collections al'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Plugin Ansible Content Collections All-Collections API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_content_collections_all_collections_list
    intent: List all collections in an Ansible Galaxy path
    question: Which Ansible collections are available in a Galaxy path?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-plugin-ansible-content-collections-all-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Plugin Ansible Content Collections All-Versions API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: api v3 plugin ansible content collections all-v'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Plugin Ansible Content Collections All-Versions API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_content_collections_all_versions_list
    intent: List all versions of an Ansible collection
    question: How do I see every version of an Ansible collection in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-plugin-ansible-content-collections-all-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Plugin Ansible Content Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: api v3 plugin ansible content collections.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Plugin Ansible Content Collections API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_content_collections_read
    intent: List collections in an Ansible Galaxy path
    question: Which Ansible collections are available in a Galaxy path?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-plugin-ansible-content-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Plugin Ansible Content Collections Artifacts API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: api v3 plugin ansible content collections artifact'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Plugin Ansible Content Collections Artifacts API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_content_collections_artifacts_download
    intent: Download an Ansible collection artifact
    question: How do I download a specific collection artifact from Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-plugin-ansible-content-collections-artifacts-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Plugin Ansible Content Collections Index API from Red Hat Ansible Automation Platform — 2 operation(s) for pulp_ansible: api v3 plugin ansible content collections index.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Plugin Ansible Content Collections Index API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_content_collections_index_list
    intent: List collections in the Ansible Galaxy index
    question: Which Ansible collections are available in my Galaxy index?
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_content_collections_index_read
    intent: Get a collection's index entry
    question: What does the index entry for one of my collections say?
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_content_collections_index_update
    intent: Mark a collection as deprecated in the index
    question: Can I mark a collection as deprecated in the Galaxy index?
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_content_collections_index_delete
    intent: Delete a collection from the index
    question: How do I remove a collection from the Galaxy index?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-plugin-ansible-content-collections-index-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Plugin Ansible Content Collections Index Versions API from Red Hat Ansible Automation Platform — 2 operation(s) for pulp_ansible: api v3 plugin ansible content collections ind'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Plugin Ansible Content Collections Index Versions API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_content_collections_index_versions_list
    intent: List versions of an Ansible collection
    question: What versions of an Ansible collection are published to my Galaxy?
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_content_collections_index_versions_read
    intent: Get one version of an Ansible collection
    question: How do I see the details of a specific collection version?
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_content_collections_index_versions_delete
    intent: Delete a collection version
    question: How do I remove an old version of an Ansible collection from Galaxy?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-plugin-ansible-content-collections-index-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Plugin Ansible Content Collections Index Versions Docs-Blob API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: api v3 plugin ansible content colle'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Plugin Ansible Content Collections Index Versions Docs-Blob API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_content_collections_index_versions_docs_blob_read
    intent: Get a collection version's docs blob
    question: How do I fetch the documentation blob for an Ansible collection version?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-plugin-ansible-content-collections-index-versions-docs-blob-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Plugin Ansible Content Namespaces API from Red Hat Ansible Automation Platform — 2 operation(s) for pulp_ansible: api v3 plugin ansible content namespaces.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Plugin Ansible Content Namespaces API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_content_namespaces_list
    intent: List namespaces on an Ansible Galaxy path
    question: Which namespace owners publish collections on my Galaxy path?
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_content_namespaces_create
    intent: Create a namespace on an Ansible Galaxy path
    question: How do I add a new namespace to my Galaxy path?
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_content_namespaces_read
    intent: Get a namespace on an Ansible Galaxy path
    question: What company and email are on file for a namespace?
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_content_namespaces_partial_update
    intent: Update a namespace on an Ansible Galaxy path
    question: How do I change the contact email on an existing namespace?
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_content_namespaces_delete
    intent: Delete a namespace from an Ansible Galaxy path
    question: Can I delete a namespace that has no collections under it?
  phrasing_ops: 5
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-plugin-ansible-content-namespaces-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Plugin Ansible Imports Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: api v3 plugin ansible imports collections.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Plugin Ansible Imports Collections API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_imports_collections_read
    intent: Inspect an Ansible collection import
    question: What is the status of an Ansible collection import?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-plugin-ansible-imports-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Api V3 Plugin Ansible Search Collection-Versions API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: api v3 plugin ansible search collection-versions.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Api V3 Plugin Ansible Search Collection-Versions API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_search_collection_versions_list
    intent: Search collection versions across repositories
    question: Which Ansible collection versions match a keyword across all repositories?
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_search_collection_versions_rebuild
    intent: Rebuild the collection version index
    question: How do I rebuild the cross-repository collection version index?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-pulp-ansible-api-v3-plugin-ansible-search-collection-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Artifacts Collections V3 API from Red Hat Ansible Automation Platform — 8 operation(s) for pulp_ansible: artifacts collections v3.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Artifacts Collections V3 API'
  phrasing_intents:
  - id: api_automation_hub_content_v3_artifacts_collections_create
    intent: Upload a collection under a content path
    question: How do I upload a collection archive to Automation Hub under a content path?
  - id: api_automation_hub_content_v3_plugin_ansible_content_collections_artifacts_create
    intent: Upload a collection to a distribution via plugin path
    question: Can I upload a collection to a specific distribution base path under a content path?
  - id: api_automation_hub_v3_artifacts_collections_create
    intent: Upload a collection to Automation Hub
    question: Where do I upload a collection archive to the main Automation Hub endpoint?
  - id: api_automation_hub_v3_plugin_ansible_content_collections_artifacts_create
    intent: Upload a collection to a distribution base path
    question: How do I upload a collection to a distribution base path without a content path prefix?
  - id: pulp_ansible_galaxy_api_v3_artifacts_collections_create
    intent: Upload a collection to pulp-ansible-galaxy
    question: How do I upload a collection to pulp-ansible-galaxy?
  - id: pulp_ansible_galaxy_api_v3_plugin_ansible_content_collections_artifacts_create
    intent: Upload a collection to a Galaxy API path
    question: Can I upload a collection to the Galaxy API path with a namespace check?
  - id: pulp_ansible_galaxy_default_api_v3_artifacts_collections_create
    intent: Upload a collection to pulp-ansible-galaxy default path
    question: How do I upload a collection to pulp-ansible-galaxy default path?
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_content_collections_artifacts_create
    intent: Upload a collection to the default Galaxy path
    question: How do I upload a collection to the default Galaxy path?
  phrasing_ops: 8
  slug: red-hat-ansible-automation-platform-pulp-ansible-artifacts-collections-v3-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: default api.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_get
    intent: Get the default Galaxy API
    question: What does the default Galaxy API endpoint return?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: default api v3.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_read
    intent: Read the default Galaxy v3 API
    question: Is there a legacy v3 API for the default Ansible Galaxy endpoint?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Artifacts Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: default api v3 artifacts collections.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Artifacts Collections API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_artifacts_collections_get
    intent: Download an Ansible collection artifact
    question: How do I download a collection artifact from Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-artifacts-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Collection_Versions All API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: default api v3 collection_versions all.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Collection_Versions All API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_collection_versions_all_list
    intent: List all collection versions (legacy)
    question: Is there a legacy v3 endpoint that lists every collection version?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-collection-versions-all-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Collections All API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: default api v3 collections all.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Collections All API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_collections_all_list
    intent: List all Ansible collections
    question: Which Ansible collections are available in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-collections-all-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Collections API from Red Hat Ansible Automation Platform — 2 operation(s) for pulp_ansible: default api v3 collections.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Collections API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_collections_list
    intent: List Ansible collections
    question: Which Ansible collections are available in Automation Hub?
  - id: pulp_ansible_galaxy_default_api_v3_collections_read
    intent: Get an Ansible collection
    question: What is in a particular Ansible collection?
  - id: pulp_ansible_galaxy_default_api_v3_collections_update
    intent: Mark an Ansible collection as deprecated
    question: How do I mark an Ansible collection as deprecated?
  - id: pulp_ansible_galaxy_default_api_v3_collections_delete
    intent: Delete an Ansible collection
    question: Can I remove an Ansible collection from the default Galaxy?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Collections Versions API from Red Hat Ansible Automation Platform — 2 operation(s) for pulp_ansible: default api v3 collections versions.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Collections Versions API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_collections_versions_list
    intent: List versions of an Ansible collection
    question: Which versions of an Ansible collection are available in Automation Hub?
  - id: pulp_ansible_galaxy_default_api_v3_collections_versions_read
    intent: Get one version of an Ansible collection
    question: What does a specific version of an Ansible collection contain?
  - id: pulp_ansible_galaxy_default_api_v3_collections_versions_delete
    intent: Delete a version of an Ansible collection
    question: How do I remove an old version of an Ansible collection?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-collections-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Collections Versions Docs-Blob API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: default api v3 collections versions docs-blob.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Collections Versions Docs-Blob API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_collections_versions_docs_blob_read
    intent: Read a collection's docs blob (legacy)
    question: How do I fetch the docs blob for an Ansible collection version using the legacy v3 endpoint?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-collections-versions-docs-blob-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Imports Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: default api v3 imports collections.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Imports Collections API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_imports_collections_read
    intent: Inspect a collection import
    question: Has my imported Ansible collection finished processing?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-imports-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Namespaces API from Red Hat Ansible Automation Platform — 2 operation(s) for pulp_ansible: default api v3 namespaces.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Namespaces API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_namespaces_list
    intent: List Ansible Galaxy namespaces
    question: Which Ansible Galaxy namespaces exist?
  - id: pulp_ansible_galaxy_default_api_v3_namespaces_read
    intent: Get an Ansible Galaxy namespace
    question: What does one Ansible Galaxy namespace contain?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-namespaces-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Plugin Ansible Client-Configuration API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: default api v3 plugin ansible client-configuration.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Plugin Ansible Client-Configuration API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_client_configuration_read
    intent: Get the ansible-galaxy client configuration
    question: What settings does the ansible-galaxy client use for the default Galaxy?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-plugin-ansible-client-configuration-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Plugin Ansible Content Collections All-Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: default api v3 plugin ansible conten'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Plugin Ansible Content Collections All-Collections API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_content_collections_all_collections_list
    intent: List all collections in a Galaxy distribution
    question: Which Ansible collections are available in a Galaxy distribution?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-plugin-ansible-content-collections-all-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Plugin Ansible Content Collections All-Versions API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: default api v3 plugin ansible content c'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Plugin Ansible Content Collections All-Versions API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_content_collections_all_versions_list
    intent: List all versions of an Ansible collection
    question: What versions of an Ansible collection are available?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-plugin-ansible-content-collections-all-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Plugin Ansible Content Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: default api v3 plugin ansible content collections.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Plugin Ansible Content Collections API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_content_collections_read
    intent: List collections in an Ansible Galaxy distribution
    question: Which Ansible collections are available in a Galaxy distribution?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-plugin-ansible-content-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Plugin Ansible Content Collections Artifacts API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: default api v3 plugin ansible content coll'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Plugin Ansible Content Collections Artifacts API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_content_collections_artifacts_download
    intent: Download an Ansible collection artifact
    question: How do I download a specific collection artifact from the Ansible Galaxy mirror?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-plugin-ansible-content-collections-artifacts-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Plugin Ansible Content Collections Index API from Red Hat Ansible Automation Platform — 2 operation(s) for pulp_ansible: default api v3 plugin ansible content collecti'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Plugin Ansible Content Collections Index API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_content_collections_index_list
    intent: List collections in the Galaxy index
    question: Which Ansible collections are available in my Galaxy index?
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_content_collections_index_read
    intent: Get a collection from the Galaxy index
    question: What version and metadata does a particular collection have in the index?
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_content_collections_index_update
    intent: Mark a collection as deprecated in the index
    question: Can I mark a collection as deprecated in the Galaxy index?
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_content_collections_index_delete
    intent: Remove a collection from the Galaxy index
    question: How do I remove a collection from the Galaxy index?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-plugin-ansible-content-collections-index-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Plugin Ansible Content Collections Index Versions API from Red Hat Ansible Automation Platform — 2 operation(s) for pulp_ansible: default api v3 plugin ansible content'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Plugin Ansible Content Collections Index Versions API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_content_collections_index_versions_list
    intent: List versions of an Ansible collection
    question: What versions of an Ansible collection are available in the Galaxy index?
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_content_collections_index_versions_read
    intent: Get one version of an Ansible collection
    question: What metadata does a specific version of an Ansible collection have?
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_content_collections_index_versions_delete
    intent: Delete a version of an Ansible collection
    question: How do I remove an old version of an Ansible collection from the index?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-plugin-ansible-content-collections-index-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Plugin Ansible Content Collections Index Versions Docs-Blob API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: default api v3 plugin ansib'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Plugin Ansible Content Collections Index Versions Docs-Blob API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_content_collections_index_versions_docs_blob_read
    intent: Get a collection's docs blob
    question: Where can I download the docs blob for an Ansible collection version?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-plugin-ansible-content-collections-index-versions-docs-blob-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Plugin Ansible Content Namespaces API from Red Hat Ansible Automation Platform — 2 operation(s) for pulp_ansible: default api v3 plugin ansible content namespaces.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Plugin Ansible Content Namespaces API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_content_namespaces_list
    intent: List content namespaces in a Galaxy distribution
    question: Which content namespaces exist in my Galaxy distribution?
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_content_namespaces_create
    intent: Create a content namespace
    question: How do I create a new namespace for my content?
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_content_namespaces_read
    intent: Get a content namespace
    question: What company and email are set on a namespace?
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_content_namespaces_partial_update
    intent: Update a content namespace
    question: How do I change the company or email on an existing namespace?
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_content_namespaces_delete
    intent: Delete a content namespace
    question: Can I delete a namespace that still has collections under it?
  phrasing_ops: 5
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-plugin-ansible-content-namespaces-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Plugin Ansible Imports Collections API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: default api v3 plugin ansible imports collections.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Plugin Ansible Imports Collections API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_imports_collections_read
    intent: Inspect an imported Ansible collection
    question: Did my imported Ansible collection finish?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-plugin-ansible-imports-collections-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Default Api V3 Plugin Ansible Search Collection-Versions API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: default api v3 plugin ansible search collecti'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Default Api V3 Plugin Ansible Search Collection-Versions API'
  phrasing_intents:
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_search_collection_versions_list
    intent: Search collection versions across repos
    question: How do I find the latest version of an Ansible collection across all repositories?
  - id: pulp_ansible_galaxy_default_api_v3_plugin_ansible_search_collection_versions_rebuild
    intent: Rebuild the collection version index
    question: How do I rebuild the cross-repository collection version index?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-pulp-ansible-default-api-v3-plugin-ansible-search-collection-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Namespaces API from Red Hat Ansible Automation Platform — 2 operation(s) for pulp_ansible: namespaces.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Namespaces API'
  phrasing_intents:
  - id: pulp_ansible_namespaces_list
    intent: List Ansible collection namespaces
    question: Which namespaces host Ansible collections on Automation Hub?
  - id: pulp_ansible_namespaces_read
    intent: Inspect an Ansible collection namespace
    question: What details are stored for one collection namespace?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-pulp-ansible-namespaces-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Ansible: Tags API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp_ansible: tags.'
  name: 'Red Hat Ansible Automation Platform Pulp_Ansible: Tags API'
  phrasing_intents:
  - id: pulp_ansible_tags_list
    intent: List tags in the Ansible Galaxy API
    question: Which tags are available in the Ansible Galaxy API?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-ansible-tags-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp: Api API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp: api.'
  name: 'Red Hat Ansible Automation Platform Pulp: API'
  phrasing_intents:
  - id: pulp_api_get
    intent: Get a Pulp API resource
    question: How do I read a Pulp resource by its path?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-api-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp_Container: Namespaces API from Red Hat Ansible Automation Platform — 6 operation(s) for pulp_container: namespaces.'
  name: 'Red Hat Ansible Automation Platform Pulp_Container: Namespaces API'
  phrasing_intents:
  - id: pulp_container_namespaces_list
    intent: List container namespaces
    question: Which container namespaces exist in Automation Hub?
  - id: pulp_container_namespaces_create
    intent: Create a container namespace
    question: How do I create a new container namespace for my collections?
  - id: pulp_container_namespaces_read
    intent: Inspect a container namespace
    question: What are the details of a container namespace?
  - id: pulp_container_namespaces_delete
    intent: Delete a container namespace
    question: How do I delete a container namespace?
  - id: pulp_container_namespaces_add_role
    intent: Add a role to a container namespace
    question: How do I give a user or group a role on a container namespace?
  - id: pulp_container_namespaces_list_roles
    intent: List roles on a container namespace
    question: Which roles are assigned to a container namespace?
  - id: pulp_container_namespaces_my_permissions
    intent: List my permissions on a container namespace
    question: What permissions do I have on a container namespace?
  - id: pulp_container_namespaces_remove_role
    intent: Remove a role from a container namespace
    question: How do I revoke a role from users or groups on a container namespace?
  phrasing_ops: 8
  slug: red-hat-ansible-automation-platform-pulp-container-namespaces-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Pulp: V3 Ansible Copy API from Red Hat Ansible Automation Platform — 1 operation(s) for pulp: v3 ansible copy.'
  name: 'Red Hat Ansible Automation Platform Pulp: V3 Ansible Copy API'
  phrasing_intents:
  - id: copy_content
    intent: Copy Ansible content between repositories
    question: How do I copy a collection from one Ansible repository to another?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-pulp-v3-ansible-copy-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The receptor_addresses API from Red Hat Ansible Automation Platform — 2 operation(s) for receptor_addresses.
  name: Red Hat Ansible Automation Platform Receptor Addresses API
  phrasing_intents:
  - id: receptor_addresses_list
    intent: List receptor addresses
    question: Which receptor addresses are registered in AWX?
  - id: receptor_addresses_retrieve
    intent: Get a receptor address
    question: What are the details of one receptor address?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-receptor-addresses-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Remotes API from Red Hat Ansible Automation Platform — 1 operation(s) for remotes.
  name: Red Hat Ansible Automation Platform Remotes API
  phrasing_intents:
  - id: remotes_list
    intent: List remotes
    question: Which remotes are configured in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-remotes-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Remotes: Collection API from Red Hat Ansible Automation Platform — 8 operation(s) for remotes: collection.'
  name: 'Red Hat Ansible Automation Platform Remotes: Collection API'
  phrasing_intents:
  - id: remotes_ansible_collection_list
    intent: List collection remotes
    question: Which remotes pull Ansible collections from external sources?
  - id: remotes_ansible_collection_create
    intent: Create a collection remote
    question: How do I pull Ansible collections from a private Galaxy source?
  - id: remotes_ansible_collection_read
    intent: Inspect a collection remote
    question: What URL and policy does a collection remote use?
  - id: remotes_ansible_collection_update
    intent: Replace a collection remote
    question: How do I change the URL of a collection remote?
  - id: remotes_ansible_collection_partial_update
    intent: Change some settings of a collection remote
    question: Can I change just the username and password of a collection remote?
  - id: remotes_ansible_collection_delete
    intent: Delete a collection remote
    question: How do I remove a collection remote?
  - id: remotes_ansible_collection_add_role
    intent: Grant a role on a collection remote
    question: How do I give a user read access to a collection remote?
  - id: remotes_ansible_collection_list_roles
    intent: List roles on a collection remote
    question: Who has what role on a collection remote?
  phrasing_ops: 12
  slug: red-hat-ansible-automation-platform-remotes-collection-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Remotes: Container API from Red Hat Ansible Automation Platform — 8 operation(s) for remotes: container.'
  name: 'Red Hat Ansible Automation Platform Remotes: Container API'
  phrasing_intents:
  - id: remotes_container_container_list
    intent: List container remotes
    question: Which external container repositories are configured in Automation Hub?
  - id: remotes_container_container_create
    intent: Create a container remote
    question: How do I mirror an external container registry as a container remote?
  - id: remotes_container_container_read
    intent: Inspect a container remote
    question: What upstream URL and policy does a container remote use?
  - id: remotes_container_container_update
    intent: Replace a container remote's settings
    question: How do I change the upstream repository a container remote points to?
  - id: remotes_container_container_partial_update
    intent: Change a container remote's settings
    question: Can I change just the upstream name of a container remote?
  - id: remotes_container_container_delete
    intent: Delete a container remote
    question: How do I remove a container remote I no longer mirror?
  - id: remotes_container_container_add_role
    intent: Grant a role on a container remote
    question: How do I give a user or group read access to a container remote?
  - id: remotes_container_container_list_roles
    intent: List roles on a container remote
    question: Who has which roles on a given container remote?
  phrasing_ops: 12
  slug: red-hat-ansible-automation-platform-remotes-container-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Remotes: File API from Red Hat Ansible Automation Platform — 8 operation(s) for remotes: file.'
  name: 'Red Hat Ansible Automation Platform Remotes: File API'
  phrasing_intents:
  - id: remotes_file_file_list
    intent: List file remotes
    question: Which external file sources are configured in Automation Hub?
  - id: remotes_file_file_create
    intent: Create a file remote
    question: How do I mirror an external file server so collections can be synced from it?
  - id: remotes_file_file_read
    intent: Inspect a file remote
    question: What URL and policy does a particular file remote use?
  - id: remotes_file_file_update
    intent: Replace a file remote's settings
    question: How do I overwrite all settings of an existing file remote?
  - id: remotes_file_file_partial_update
    intent: Change some settings of a file remote
    question: Can I change just the URL of a file remote without resending everything?
  - id: remotes_file_file_delete
    intent: Delete a file remote
    question: How do I remove a file remote so it stops syncing?
  - id: remotes_file_file_add_role
    intent: Grant a role on a file remote
    question: How do I give a user or group read access to a file remote?
  - id: remotes_file_file_list_roles
    intent: List roles on a file remote
    question: Who has which roles on a given file remote?
  phrasing_ops: 12
  slug: red-hat-ansible-automation-platform-remotes-file-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Remotes: Git API from Red Hat Ansible Automation Platform — 8 operation(s) for remotes: git.'
  name: 'Red Hat Ansible Automation Platform Remotes: Git API'
  phrasing_intents:
  - id: remotes_ansible_git_list
    intent: List git remotes
    question: Which git remotes are configured for syncing Ansible collections?
  - id: remotes_ansible_git_create
    intent: Create a git remote
    question: How do I add a git remote so Ansible collections can sync from it?
  - id: remotes_ansible_git_read
    intent: Inspect a git remote
    question: What URL and settings does a particular git remote use?
  - id: remotes_ansible_git_update
    intent: Replace a git remote's settings
    question: How do I change the URL or ref of an existing git remote?
  - id: remotes_ansible_git_partial_update
    intent: Update an Ansible Git remote
    question: Can I change the Git ref a Git remote syncs from?
  - id: remotes_ansible_git_delete
    intent: Delete a git remote
    question: How do I remove a git remote I no longer sync collections from?
  - id: remotes_ansible_git_add_role
    intent: Grant a role on a git remote
    question: How do I give a user or group read access to a git remote?
  - id: remotes_ansible_git_list_roles
    intent: List roles on a git remote
    question: Who has which roles on a git remote?
  phrasing_ops: 12
  slug: red-hat-ansible-automation-platform-remotes-git-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Remotes: Pull-Through API from Red Hat Ansible Automation Platform — 8 operation(s) for remotes: pull-through.'
  name: 'Red Hat Ansible Automation Platform Remotes: Pull-Through API'
  phrasing_intents:
  - id: remotes_container_pull_through_list
    intent: List container pull-through remotes
    question: Which container pull-through remotes cache images from external registries?
  - id: remotes_container_pull_through_create
    intent: Create a container pull-through remote
    question: How do I cache images from a remote container registry through Automation Hub?
  - id: remotes_container_pull_through_read
    intent: Inspect a container pull-through remote
    question: What URL and policy does a container pull-through remote use?
  - id: remotes_container_pull_through_update
    intent: Replace a container pull-through remote
    question: How do I overwrite a container pull-through remote's URL and policy?
  - id: remotes_container_pull_through_partial_update
    intent: Change fields on a container pull-through remote
    question: Can I change just the URL of a container pull-through remote?
  - id: remotes_container_pull_through_delete
    intent: Delete a container pull-through remote
    question: How do I remove a container pull-through remote?
  - id: remotes_container_pull_through_add_role
    intent: Grant a role on a container pull-through remote
    question: How do I give a user read access to a container pull-through remote?
  - id: remotes_container_pull_through_list_roles
    intent: List roles on a container pull-through remote
    question: Which users and groups have roles on a container pull-through remote?
  phrasing_ops: 12
  slug: red-hat-ansible-automation-platform-remotes-pull-through-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Remotes: Role API from Red Hat Ansible Automation Platform — 8 operation(s) for remotes: role.'
  name: 'Red Hat Ansible Automation Platform Remotes: Role API'
  phrasing_intents:
  - id: remotes_ansible_role_list
    intent: List Ansible role remotes
    question: Which Ansible role remotes are configured in Automation Hub?
  - id: remotes_ansible_role_create
    intent: Create an Ansible role remote
    question: How do I sync an external Ansible Galaxy role repository into Automation Hub?
  - id: remotes_ansible_role_read
    intent: Inspect an Ansible role remote
    question: What URL and policy does a particular role remote use?
  - id: remotes_ansible_role_update
    intent: Replace an Ansible role remote
    question: How do I overwrite all settings of an existing role remote?
  - id: remotes_ansible_role_partial_update
    intent: Change some settings of a role remote
    question: Can I change just the rate limit on a role remote without resending everything?
  - id: remotes_ansible_role_delete
    intent: Delete an Ansible role remote
    question: How do I remove an Ansible role remote I no longer sync?
  - id: remotes_ansible_role_add_role
    intent: Assign a role to users or groups on a remote
    question: How do I give a user or group read access to an Ansible role remote?
  - id: remotes_ansible_role_list_roles
    intent: List roles assigned to a remote
    question: Which users and groups have roles on a particular role remote?
  phrasing_ops: 12
  slug: red-hat-ansible-automation-platform-remotes-role-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Repair API from Red Hat Ansible Automation Platform — 1 operation(s) for repair.
  name: Red Hat Ansible Automation Platform Repair API
  phrasing_intents:
  - id: repair_post
    intent: Repair missing or corrupted artifacts
    question: How do I fix missing or corrupted artifacts in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-repair-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Repositories: Ansible API from Red Hat Ansible Automation Platform — 16 operation(s) for repositories: ansible.'
  name: 'Red Hat Ansible Automation Platform Repositories: Ansible API'
  phrasing_intents:
  - id: repositories_ansible_ansible_list
    intent: List Ansible repositories
    question: Which Ansible repositories exist in Automation Hub?
  - id: repositories_ansible_ansible_create
    intent: Create an Ansible repository
    question: How do I create a new repository to hold Ansible collections?
  - id: repositories_ansible_ansible_read
    intent: Inspect an Ansible repository
    question: How can I see the details of an Ansible repository by its ID?
  - id: repositories_ansible_ansible_update
    intent: Replace an Ansible repository
    question: How do I overwrite an Ansible repository's settings in full?
  - id: repositories_ansible_ansible_partial_update
    intent: Change some settings of an Ansible repository
    question: Can I change only the description of an Ansible repository?
  - id: repositories_ansible_ansible_delete
    intent: Delete an Ansible repository
    question: How do I delete an Ansible repository?
  - id: repositories_ansible_ansible_add_role
    intent: Grant a role on an Ansible repository
    question: How do I give a user or group read access to an Ansible repository?
  - id: repositories_ansible_ansible_copy_collection_version
    intent: Copy collection versions into other repositories
    question: How do I copy collection versions from one Ansible repository into others?
  phrasing_ops: 20
  slug: red-hat-ansible-automation-platform-repositories-ansible-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Repositories: Ansible Versions API from Red Hat Ansible Automation Platform — 4 operation(s) for repositories: ansible versions.'
  name: 'Red Hat Ansible Automation Platform Repositories: Ansible Versions API'
  phrasing_intents:
  - id: repositories_ansible_ansible_versions_list
    intent: List versions of an Ansible repository
    question: Which versions exist in my Ansible repository?
  - id: repositories_ansible_ansible_versions_read
    intent: Inspect an Ansible repository version
    question: What does a specific version of my Ansible repository contain?
  - id: repositories_ansible_ansible_versions_delete
    intent: Delete an Ansible repository version
    question: How do I remove an old version from my Ansible repository?
  - id: repositories_ansible_ansible_versions_rebuild_metadata
    intent: Rebuild metadata for an Ansible version
    question: Can I regenerate the metadata for an Ansible repository version?
  - id: repositories_ansible_ansible_versions_repair
    intent: Repair an Ansible repository version
    question: Can I repair a broken Ansible repository version?
  phrasing_ops: 5
  slug: red-hat-ansible-automation-platform-repositories-ansible-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Repositories API from Red Hat Ansible Automation Platform — 1 operation(s) for repositories.
  name: Red Hat Ansible Automation Platform Repositories API
  phrasing_intents:
  - id: repositories_list
    intent: List repositories
    question: Which repositories are available in Automation Hub?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-repositories-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Repositories: Container API from Red Hat Ansible Automation Platform — 17 operation(s) for repositories: container.'
  name: 'Red Hat Ansible Automation Platform Repositories: Container API'
  phrasing_intents:
  - id: repositories_container_container_list
    intent: List container repositories
    question: Which container repositories exist in Automation Hub?
  - id: repositories_container_container_create
    intent: Create a container repository
    question: How do I create a new container repository for my images?
  - id: repositories_container_container_read
    intent: Inspect a container repository
    question: What remote and signing service does a container repo use?
  - id: repositories_container_container_update
    intent: Replace a container repository
    question: Can I overwrite a container repository's remote and signing service in one call?
  - id: repositories_container_container_partial_update
    intent: Change a container repository
    question: Can I change only the description of a container repository?
  - id: repositories_container_container_delete
    intent: Delete a container repository
    question: How do I delete a container repository?
  - id: repositories_container_container_add
    intent: Add content to a container repo
    question: How do I add images to a container repository?
  - id: repositories_container_container_add_role
    intent: Give users or groups a role on a container repo
    question: How do I grant a user read access to a container repository?
  phrasing_ops: 21
  slug: red-hat-ansible-automation-platform-repositories-container-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Repositories: Container-Push API from Red Hat Ansible Automation Platform — 11 operation(s) for repositories: container-push.'
  name: 'Red Hat Ansible Automation Platform Repositories: Container-Push API'
  phrasing_intents:
  - id: repositories_container_container_push_list
    intent: List container push repositories
    question: Which container push repositories exist in Automation Hub?
  - id: repositories_container_container_push_read
    intent: Inspect a container push repository
    question: How do I see the details of one container push repository?
  - id: repositories_container_container_push_update
    intent: Replace a container push repository
    question: How do I rename a container push repository?
  - id: repositories_container_container_push_partial_update
    intent: Change a container push repository's labels or description
    question: Can I change just the description of a container push repository?
  - id: repositories_container_container_push_add_role
    intent: Grant a role on a container push repository
    question: How do I give a user or group read access to a container push repository?
  - id: repositories_container_container_push_list_roles
    intent: List roles on a container push repository
    question: Who has which roles on a container push repository?
  - id: repositories_container_container_push_my_permissions
    intent: Check my permissions on a container push repository
    question: What can I do with a container push repository I own?
  - id: repositories_container_container_push_remove_image
    intent: Delete an image from a container push repository
    question: How do I remove a container image from a push repository by digest?
  phrasing_ops: 13
  slug: red-hat-ansible-automation-platform-repositories-container-push-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Repositories: Container-Push Versions API from Red Hat Ansible Automation Platform — 3 operation(s) for repositories: container-push versions.'
  name: 'Red Hat Ansible Automation Platform Repositories: Container-Push Versions API'
  phrasing_intents:
  - id: repositories_container_container_push_versions_list
    intent: List versions of a container push repository
    question: What versions exist in my container push repository?
  - id: repositories_container_container_push_versions_read
    intent: Inspect a container push repository version
    question: How do I see the contents of one version of a container push repository?
  - id: repositories_container_container_push_versions_delete
    intent: Delete a container push repository version
    question: Can I delete an old version from a container push repository?
  - id: repositories_container_container_push_versions_repair
    intent: Repair a container push repository version
    question: How do I fix a corrupted version in a container push repository?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-repositories-container-push-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Repositories: Container Versions API from Red Hat Ansible Automation Platform — 3 operation(s) for repositories: container versions.'
  name: 'Red Hat Ansible Automation Platform Repositories: Container Versions API'
  phrasing_intents:
  - id: repositories_container_container_versions_list
    intent: List versions of a container repository
    question: Which container image versions exist in my container repository?
  - id: repositories_container_container_versions_read
    intent: Inspect one container repository version
    question: What does a specific container version contain?
  - id: repositories_container_container_versions_delete
    intent: Delete a container repository version
    question: How do I remove an old container version from a repository?
  - id: repositories_container_container_versions_repair
    intent: Repair a container repository version
    question: Can I fix a container version that is missing checksums?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-repositories-container-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Repositories: File API from Red Hat Ansible Automation Platform — 10 operation(s) for repositories: file.'
  name: 'Red Hat Ansible Automation Platform Repositories: File API'
  phrasing_intents:
  - id: repositories_file_file_list
    intent: List file repositories
    question: Which file repositories hold my Ansible content?
  - id: repositories_file_file_create
    intent: Create a file repository
    question: How do I create a file repository to hold my Ansible content?
  - id: repositories_file_file_read
    intent: Inspect a file repository
    question: What remote and settings does a file repository have?
  - id: repositories_file_file_update
    intent: Replace a file repository's settings
    question: How do I overwrite all settings of a file repository at once?
  - id: repositories_file_file_partial_update
    intent: Change some settings of a file repository
    question: Can I change just the description of a file repository?
  - id: repositories_file_file_delete
    intent: Delete a file repository
    question: How do I delete a file repository?
  - id: repositories_file_file_add_role
    intent: Grant a role on a file repository
    question: How do I give a user or group read access to a file repository?
  - id: repositories_file_file_list_roles
    intent: List roles on a file repository
    question: Which users and groups have roles on a file repository?
  phrasing_ops: 14
  slug: red-hat-ansible-automation-platform-repositories-file-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Repositories: File Versions API from Red Hat Ansible Automation Platform — 3 operation(s) for repositories: file versions.'
  name: 'Red Hat Ansible Automation Platform Repositories: File Versions API'
  phrasing_intents:
  - id: repositories_file_file_versions_list
    intent: List versions of a file repository
    question: What versions of a file repository have been created?
  - id: repositories_file_file_versions_read
    intent: Inspect a file repository version
    question: What content is in a specific version of a file repository?
  - id: repositories_file_file_versions_delete
    intent: Delete a file repository version
    question: How do I remove an old version from a file repository?
  - id: repositories_file_file_versions_repair
    intent: Repair a file repository version
    question: How do I fix a corrupted file repository version?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-repositories-file-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Repositories: Reclaim_Space API from Red Hat Ansible Automation Platform — 1 operation(s) for repositories: reclaim_space.'
  name: 'Red Hat Ansible Automation Platform Repositories: Reclaim_Space API'
  phrasing_intents:
  - id: repositories_reclaim_space_reclaim
    intent: Reclaim storage space from repositories
    question: How do I free up disk space used by old repository versions?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-repositories-reclaim-space-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Repository_Versions API from Red Hat Ansible Automation Platform — 1 operation(s) for repository_versions.
  name: Red Hat Ansible Automation Platform Repository Versions API
  phrasing_intents:
  - id: repository_versions_list
    intent: List repository versions
    question: Which versions of an Ansible Galaxy repository exist?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-repository-versions-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The routes API from Red Hat Ansible Automation Platform — 2 operation(s) for routes.
  name: Red Hat Ansible Automation Platform Routes API
  phrasing_intents:
  - id: routes_list
    intent: List gateway routes
    question: Which routes are exposed on the AAP gateway?
  - id: routes_create
    intent: Create a gateway route
    question: How do I expose an AAP service behind the gateway?
  - id: routes_retrieve
    intent: Get a gateway route
    question: What service and path does a given route expose?
  - id: routes_update
    intent: Replace a gateway route
    question: How do I fully replace an existing route's settings?
  - id: routes_partial_update
    intent: Change some fields of a route
    question: Can I change just a route's description or timeout without resending everything?
  - id: routes_destroy
    intent: Delete a gateway route
    question: How do I remove a route from the gateway?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-routes-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The rulebooks API from Red Hat Ansible Automation Platform — 4 operation(s) for rulebooks.
  name: Red Hat Ansible Automation Platform Rulebooks API
  phrasing_intents:
  - id: rulebooks_list
    intent: List rulebooks
    question: Which rulebooks are available in my automation hub?
  - id: rulebooks_sources_list
    intent: List the sources of a rulebook
    question: What files make up a particular rulebook?
  - id: rulebooks_retrieve
    intent: Get a rulebook
    question: How do I look up a rulebook by its ID?
  - id: rulebooks_json_retrieve
    intent: Get a rulebook as JSON
    question: Can I get a rulebook's JSON definition?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-rulebooks-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The schedules API from Red Hat Ansible Automation Platform — 8 operation(s) for schedules.
  name: Red Hat Ansible Automation Platform Schedules API
  phrasing_intents:
  - id: schedules_list
    intent: List schedules
    question: Which schedules are set up to run my job templates?
  - id: schedules_create
    intent: Schedule a job template to run on a recurrence
    question: How do I schedule a job template to run every day at a set time?
  - id: schedules_retrieve
    intent: Get a schedule
    question: What recurrence rule and job template does a given schedule use?
  - id: schedules_update
    intent: Replace a schedule's settings
    question: How do I fully replace a schedule's recurrence rule and job template?
  - id: schedules_partial_update
    intent: Turn on or off a schedule
    question: How do I pause a schedule without deleting it?
  - id: schedules_destroy
    intent: Delete a schedule
    question: How do I stop a schedule from running by deleting it?
  - id: schedules_credentials_list
    intent: List credentials attached to a schedule
    question: Which credentials does a schedule use?
  - id: schedules_credentials_create
    intent: Attach a credential to a schedule
    question: How do I attach a credential to a schedule?
  phrasing_ops: 15
  slug: red-hat-ansible-automation-platform-schedules-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The service_clusters API from Red Hat Ansible Automation Platform — 10 operation(s) for service_clusters.
  name: Red Hat Ansible Automation Platform Service Clusters API
  phrasing_intents:
  - id: service_clusters_list
    intent: List service clusters
    question: Which service clusters are registered in the gateway?
  - id: service_clusters_create
    intent: Create a service cluster
    question: How do I register a new service cluster with the gateway?
  - id: service_clusters_retrieve
    intent: Get a service cluster
    question: What are the settings of one service cluster?
  - id: service_clusters_update
    intent: Replace a service cluster
    question: How do I overwrite a service cluster's settings entirely?
  - id: service_clusters_partial_update
    intent: Update a service cluster's settings
    question: Can I change just the health check timeout of a service cluster?
  - id: service_clusters_destroy
    intent: Delete a service cluster
    question: How do I remove a service cluster from the gateway?
  - id: service_clusters_nodes_list
    intent: List nodes in a service cluster
    question: Which nodes belong to a particular service cluster?
  - id: service_clusters_routes_list
    intent: List routes on a service cluster
    question: Which routes are attached to a service cluster?
  phrasing_ops: 14
  slug: red-hat-ansible-automation-platform-service-clusters-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The service_keys API from Red Hat Ansible Automation Platform — 2 operation(s) for service_keys.
  name: Red Hat Ansible Automation Platform Service Keys API
  phrasing_intents:
  - id: service_keys_list
    intent: List service authentication keys
    question: Which service authentication keys are configured for my clusters?
  - id: service_keys_create
    intent: Create a service authentication key
    question: How do I generate a new service key for a cluster?
  - id: service_keys_retrieve
    intent: Get a service key
    question: What algorithm and cluster does a particular service key use?
  - id: service_keys_update
    intent: Replace a service key
    question: How do I fully replace an existing service key's secret?
  - id: service_keys_partial_update
    intent: Deactivate or rename a service key
    question: Can I deactivate a service key without replacing its secret?
  - id: service_keys_destroy
    intent: Delete a service key
    question: How do I delete a service authentication key?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-service-keys-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The service_nodes API from Red Hat Ansible Automation Platform — 2 operation(s) for service_nodes.
  name: Red Hat Ansible Automation Platform Service Nodes API
  phrasing_intents:
  - id: service_nodes_list
    intent: List service nodes
    question: Which service nodes are registered in my AAP service cluster?
  - id: service_nodes_create
    intent: Register a service node
    question: How do I register a new service node for my service cluster?
  - id: service_nodes_retrieve
    intent: Get a service node
    question: What address and service cluster does a given service node have?
  - id: service_nodes_update
    intent: Replace a service node
    question: How do I fully replace a service node's address and service cluster?
  - id: service_nodes_partial_update
    intent: Change a service node's address
    question: Can I change just the address of a service node?
  - id: service_nodes_destroy
    intent: Delete a service node
    question: How do I remove a service node from my service cluster?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-service-nodes-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The service_types API from Red Hat Ansible Automation Platform — 3 operation(s) for service_types.
  name: Red Hat Ansible Automation Platform Service Types API
  phrasing_intents:
  - id: service_types_list
    intent: List service types
    question: Which service types are available in the automation gateway?
  - id: service_types_create
    intent: Create a service type
    question: How do I register a new service type with a login path?
  - id: service_types_retrieve
    intent: Get a service type
    question: What login and logout paths does a given service type use?
  - id: service_types_update
    intent: Replace a service type
    question: How do I overwrite a service type's login path and ping URL?
  - id: service_types_partial_update
    intent: Update fields of a service type
    question: Can I change just the logout path of a service type?
  - id: service_types_destroy
    intent: Delete a service type
    question: How do I remove a service type I no longer use?
  - id: service_types_clusters_list
    intent: List clusters for a service type
    question: Which clusters are registered to a given service type?
  phrasing_ops: 7
  slug: red-hat-ansible-automation-platform-service-types-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The services API from Red Hat Ansible Automation Platform — 2 operation(s) for services.
  name: Red Hat Ansible Automation Platform Services API
  phrasing_intents:
  - id: services_list
    intent: List gateway API routes
    question: Which API routes are exposed through the AAP gateway?
  - id: services_create
    intent: Create a gateway API route
    question: How do I route AAP gateway traffic to a service cluster?
  - id: services_retrieve
    intent: Get a gateway API route
    question: What service cluster and port does a specific gateway route point to?
  - id: services_update
    intent: Replace a gateway API route
    question: How do I fully replace an existing gateway route's settings?
  - id: services_partial_update
    intent: Update fields on a gateway route
    question: Can I change just the request timeout on an existing gateway route?
  - id: services_destroy
    intent: Delete a gateway API route
    question: How do I remove a gateway API route?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-services-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The session API from Red Hat Ansible Automation Platform — 1 operation(s) for session.
  name: Red Hat Ansible Automation Platform Session API
  phrasing_intents:
  - id: session_retrieve
    intent: Get the current session
    question: How do I check which user is logged in to the AAP gateway?
  - id: session_create
    intent: Create a session
    question: How do I log in to the AAP gateway through the API?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-session-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Signing-Services API from Red Hat Ansible Automation Platform — 2 operation(s) for signing-services.
  name: Red Hat Ansible Automation Platform Signing Services API
  phrasing_intents:
  - id: signing_services_list
    intent: List signing services
    question: Which signing services are configured for signing Ansible collections?
  - id: signing_services_read
    intent: Inspect a signing service
    question: What details are stored for one signing service?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-signing-services-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The system_job_templates API from Red Hat Ansible Automation Platform — 8 operation(s) for system_job_templates.
  name: Red Hat Ansible Automation Platform System Job Templates API
  phrasing_intents:
  - id: system_job_templates_list
    intent: List system job templates
    question: Which system job templates exist in AWX?
  - id: system_job_templates_retrieve
    intent: Get a system job template
    question: What does a particular system job template do?
  - id: system_job_templates_jobs_list
    intent: List jobs run by a system job template
    question: Which jobs have been run by a system job template?
  - id: system_job_templates_launch_retrieve
    intent: Get launch options for a system job template
    question: What variables and options does a system job template expect when launched?
  - id: system_job_templates_launch_create
    intent: Launch a system job template
    question: How do I run a system job template through the API?
  - id: system_job_templates_notification_templates_error_list
    intent: List error notification templates on a system job template
    question: Which error notifications are attached to a system job template?
  - id: system_job_templates_notification_templates_error_create
    intent: Add an error notification template to a system job template
    question: How do I get notified by email when a system job template fails?
  - id: system_job_templates_notification_templates_started_list
    intent: List started notification templates on a system job template
    question: Which notifications fire when a system job template starts?
  phrasing_ops: 13
  slug: red-hat-ansible-automation-platform-system-job-templates-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The system_jobs API from Red Hat Ansible Automation Platform — 5 operation(s) for system_jobs.
  name: Red Hat Ansible Automation Platform System Jobs API
  phrasing_intents:
  - id: system_jobs_list
    intent: List system jobs
    question: Which system jobs have run on my AWX instance?
  - id: system_jobs_retrieve
    intent: Get a system job
    question: What is the status of a particular system job?
  - id: system_jobs_destroy
    intent: Delete a system job
    question: How do I delete a system job?
  - id: system_jobs_cancel_retrieve
    intent: Check whether a system job is cancelable
    question: Is a given system job currently cancelable?
  - id: system_jobs_cancel_create
    intent: Cancel a system job
    question: How do I cancel a running system job?
  - id: system_jobs_events_list
    intent: List events of a system job
    question: What events happened during a system job?
  - id: system_jobs_notifications_list
    intent: List notifications of a system job
    question: Which notifications were sent for a system job?
  phrasing_ops: 7
  slug: red-hat-ansible-automation-platform-system-jobs-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Task-Groups API from Red Hat Ansible Automation Platform — 2 operation(s) for task-groups.
  name: Red Hat Ansible Automation Platform Task Groups API
  phrasing_intents:
  - id: task_groups_list
    intent: List task groups
    question: Which long-running tasks have run on my Automation Hub instance?
  - id: task_groups_read
    intent: Inspect a task group
    question: What did a particular task group do and how did it end?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-task-groups-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Task-Schedules API from Red Hat Ansible Automation Platform — 6 operation(s) for task-schedules.
  name: Red Hat Ansible Automation Platform Task Schedules API
  phrasing_intents:
  - id: task_schedules_list
    intent: List scheduled tasks
    question: Which scheduled tasks are running in Automation Hub?
  - id: task_schedules_read
    intent: Inspect a scheduled task
    question: What are the details of one scheduled task?
  - id: task_schedules_add_role
    intent: Grant a role on a scheduled task
    question: How do I give a user or group permission on a scheduled task?
  - id: task_schedules_list_roles
    intent: List roles on a scheduled task
    question: Who has roles assigned to a scheduled task?
  - id: task_schedules_my_permissions
    intent: Check my permissions on a scheduled task
    question: What permissions do I have on a scheduled task?
  - id: task_schedules_remove_role
    intent: Revoke a role on a scheduled task
    question: How do I revoke a user's role on a scheduled task?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-task-schedules-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Tasks API from Red Hat Ansible Automation Platform — 11 operation(s) for tasks.
  name: Red Hat Ansible Automation Platform Tasks API
  phrasing_intents:
  - id: _api_automation-hub_content_{path}_v3_tasks_tasks_list
    intent: List tasks for an Automation Hub content path
    question: Which tasks have run on a specific Automation Hub content path?
  - id: _api_automation-hub_content_{path}_v3_tasks_{pulp_id}_tasks_read
    intent: Inspect a task on an Automation Hub content path
    question: What state is a task on a content path in?
  - id: _api_automation-hub_pulp_api_v3_tasks_tasks_list
    intent: List all tasks
    question: What tasks are running across all of Automation Hub?
  - id: _api_automation-hub_pulp_api_v3_tasks_{pulp_id}_tasks_read
    intent: Inspect a task by pulp_id
    question: What state is a particular task in?
  - id: tasks_cancel
    intent: Cancel a running task
    question: Can I stop a task that is still running?
  - id: tasks_delete
    intent: Delete a task
    question: Can I delete a task that is still running?
  - id: tasks_add_role
    intent: Grant a role on a task
    question: How do I give a user or group permission on a task?
  - id: tasks_list_roles
    intent: List roles assigned to a task
    question: Which users and groups have roles on a task?
  phrasing_ops: 13
  slug: red-hat-ansible-automation-platform-tasks-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The telemetry API from Red Hat Ansible Automation Platform — 1 operation(s) for telemetry.
  name: Red Hat Ansible Automation Platform Telemetry API
  phrasing_intents:
  - id: telemetry_settings_get
    intent: Get telemetry settings for an organisation
    question: Is telemetry collection turned on for my organisation?
  - id: telemetry_settings_set
    intent: Opt an organisation out of telemetry
    question: How do I stop my organisation from sending telemetry data?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-telemetry-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Token API from Red Hat Ansible Automation Platform — 1 operation(s) for token.
  name: Red Hat Ansible Automation Platform Token API
  phrasing_intents:
  - id: token_get
    intent: Get an Automation Hub token
    question: How do I fetch my current Automation Hub token?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-token-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The tokens API from Red Hat Ansible Automation Platform — 2 operation(s) for tokens.
  name: Red Hat Ansible Automation Platform Tokens API
  phrasing_intents:
  - id: tokens_list
    intent: List access tokens
    question: Which API tokens have been issued in my Ansible Automation Platform gateway?
  - id: tokens_create
    intent: Create an access token
    question: How do I generate a new API token for a user or application?
  - id: tokens_retrieve
    intent: Get an access token
    question: What scopes and expiry does a specific token have?
  - id: tokens_update
    intent: Replace an access token
    question: How do I overwrite a token's scope and expiry in one call?
  - id: tokens_partial_update
    intent: Change a token's expiry or scope
    question: Can I extend a token's expiry without regenerating it?
  - id: tokens_destroy
    intent: Revoke an access token
    question: How do I revoke a leaked API token?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-tokens-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The trigger_definition API from Red Hat Ansible Automation Platform — 1 operation(s) for trigger_definition.
  name: Red Hat Ansible Automation Platform Trigger Definition API
  phrasing_intents:
  - id: trigger_definition_retrieve
    intent: List trigger definitions
    question: Which trigger definitions are configured in the automation gateway?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-trigger-definition-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The ui_auth API from Red Hat Ansible Automation Platform — 1 operation(s) for ui_auth.
  name: Red Hat Ansible Automation Platform UI Auth API
  phrasing_intents:
  - id: ui_auth_retrieve
    intent: Get the UI authentication configuration
    question: Which authenticators are available for the web UI?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-ui-auth-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The ui_plugin_routes API from Red Hat Ansible Automation Platform — 2 operation(s) for ui_plugin_routes.
  name: Red Hat Ansible Automation Platform UI Plugin Routes API
  phrasing_intents:
  - id: ui_plugin_routes_list
    intent: List UI plugin routes
    question: Which UI plugin routes are configured in the AAP gateway?
  - id: ui_plugin_routes_create
    intent: Create a UI plugin route
    question: How do I expose a UI plugin through the AAP gateway?
  - id: ui_plugin_routes_retrieve
    intent: Get a UI plugin route
    question: What gateway port and service path does one UI route use?
  - id: ui_plugin_routes_update
    intent: Replace a UI plugin route
    question: How do I fully replace an existing UI plugin route?
  - id: ui_plugin_routes_partial_update
    intent: Update fields of a UI plugin route
    question: Can I change just the idle timeout on an existing UI route?
  - id: ui_plugin_routes_destroy
    intent: Delete a UI plugin route
    question: How do I remove a UI plugin route from the gateway?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-ui-plugin-routes-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The unified_job_templates API from Red Hat Ansible Automation Platform — 1 operation(s) for unified_job_templates.
  name: Red Hat Ansible Automation Platform Unified Job Templates API
  phrasing_intents:
  - id: unified_job_templates_list
    intent: List unified job templates
    question: Which job templates are available to me?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-unified-job-templates-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The unified_jobs API from Red Hat Ansible Automation Platform — 1 operation(s) for unified_jobs.
  name: Red Hat Ansible Automation Platform Unified Jobs API
  phrasing_intents:
  - id: unified_jobs_list
    intent: List all jobs across types
    question: How do I see all jobs of any type in AWX?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-unified-jobs-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Uploads API from Red Hat Ansible Automation Platform — 7 operation(s) for uploads.
  name: Red Hat Ansible Automation Platform Uploads API
  phrasing_intents:
  - id: uploads_list
    intent: List chunked uploads
    question: Which chunked uploads have I started for my Ansible collections?
  - id: uploads_create
    intent: Start a chunked upload
    question: How do I start a chunked upload for a large file?
  - id: uploads_read
    intent: Inspect a chunked upload
    question: What state is a chunked upload in?
  - id: uploads_update
    intent: Upload a chunk of a file
    question: How do I upload a chunk of a large file?
  - id: uploads_delete
    intent: Delete a chunked upload
    question: Can I cancel a chunked upload I started?
  - id: uploads_add_role
    intent: Grant a role on an upload
    question: How do I give a user or group permission on an upload?
  - id: uploads_commit
    intent: Finish and commit an upload
    question: How do I turn a chunked upload into an artifact?
  - id: uploads_list_roles
    intent: List roles on an upload
    question: Who has roles assigned to a chunked upload?
  phrasing_ops: 10
  slug: red-hat-ansible-automation-platform-uploads-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Upstream-Pulps API from Red Hat Ansible Automation Platform — 7 operation(s) for upstream-pulps.
  name: Red Hat Ansible Automation Platform Upstream Pulps API
  phrasing_intents:
  - id: upstream_pulps_list
    intent: List upstream Pulp servers
    question: Which upstream Pulp servers have I configured for replication?
  - id: upstream_pulps_create
    intent: Create an upstream Pulp server
    question: How do I configure a Pulp server as an upstream source for replication?
  - id: upstream_pulps_read
    intent: Inspect an upstream Pulp server
    question: What base URL and API root does a particular upstream Pulp use?
  - id: upstream_pulps_update
    intent: Replace an upstream Pulp server
    question: How do I fully replace an upstream Pulp server's configuration?
  - id: upstream_pulps_partial_update
    intent: Change some fields of an upstream Pulp
    question: Can I change just the base URL of an upstream Pulp without resending everything?
  - id: upstream_pulps_delete
    intent: Delete an upstream Pulp server
    question: How do I remove an upstream Pulp server I no longer replicate from?
  - id: upstream_pulps_add_role
    intent: Grant a role on an upstream Pulp
    question: How do I give a user or group read access to an upstream Pulp server?
  - id: upstream_pulps_list_roles
    intent: List roles on an upstream Pulp
    question: Which users and groups have roles on a given upstream Pulp?
  phrasing_ops: 11
  slug: red-hat-ansible-automation-platform-upstream-pulps-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: 'The Users: Roles API from Red Hat Ansible Automation Platform — 2 operation(s) for users: roles.'
  name: 'Red Hat Ansible Automation Platform Users: Roles API'
  phrasing_intents:
  - id: users_roles_list
    intent: List a user's roles
    question: What roles does a particular user have in Automation Hub?
  - id: users_roles_create
    intent: Grant a role to a user
    question: How do I give a user a role on a collection or group?
  - id: users_roles_read
    intent: Inspect a user role
    question: What does a specific user role grant?
  - id: users_roles_delete
    intent: Revoke a user role
    question: How do I take a role away from a user?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-users-roles-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: watsonx Code Assistant
  name: Red Hat Ansible Automation Platform Wca API
  phrasing_intents:
  - id: wca_api_key_get
    intent: Get the WCA API key for my org
    question: What WCA API key is set for my organization?
  - id: wca_api_key_set
    intent: Set the WCA API key for my org
    question: How do I store a new WCA API key for my organization?
  - id: wca_api_key_delete
    intent: Delete the WCA API key for my org
    question: How do I remove the WCA API key from my organization?
  - id: wca_api_key_validator_get
    intent: Validate the WCA API key for my org
    question: Is the WCA API key my organization uses valid?
  - id: wca_model_id_get
    intent: Get the WCA model ID for my org
    question: Which WCA model ID is my organization using?
  - id: wca_model_id_set
    intent: Set the WCA model ID for my org
    question: How do I choose which WCA model my organization uses?
  - id: wca_model_id_validator_get
    intent: Validate the WCA model ID for my org
    question: Is the WCA model ID my organization uses valid?
  phrasing_ops: 7
  slug: red-hat-ansible-automation-platform-wca-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The Workers API from Red Hat Ansible Automation Platform — 2 operation(s) for workers.
  name: Red Hat Ansible Automation Platform Workers API
  phrasing_intents:
  - id: workers_list
    intent: List workers
    question: Which workers are registered in Automation Hub?
  - id: workers_read
    intent: Inspect a worker
    question: What is the status of a specific worker?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-workers-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The workflow_approval_templates API from Red Hat Ansible Automation Platform — 2 operation(s) for workflow_approval_templates.
  name: Red Hat Ansible Automation Platform Workflow Approval Templates API
  phrasing_intents:
  - id: workflow_approval_templates_retrieve
    intent: Get a workflow approval template
    question: What role levels and timeout does a workflow approval template have?
  - id: workflow_approval_templates_update
    intent: Replace a workflow approval template
    question: How do I change the execution environment or timeout on a workflow approval template?
  - id: workflow_approval_templates_partial_update
    intent: Change a workflow approval template's timeout
    question: Can I shorten the timeout on a workflow approval template without resending it?
  - id: workflow_approval_templates_destroy
    intent: Delete a workflow approval template
    question: How do I delete a workflow approval template?
  - id: workflow_approval_templates_approvals_list
    intent: List approvals on a workflow template
    question: Which users have approved a workflow approval template?
  phrasing_ops: 5
  slug: red-hat-ansible-automation-platform-workflow-approval-templates-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The workflow_approvals API from Red Hat Ansible Automation Platform — 4 operation(s) for workflow_approvals.
  name: Red Hat Ansible Automation Platform Workflow Approvals API
  phrasing_intents:
  - id: workflow_approvals_list
    intent: List workflow approvals
    question: Which workflow approvals are waiting for my review?
  - id: workflow_approvals_retrieve
    intent: Get a workflow approval
    question: What is the status of a specific workflow approval?
  - id: workflow_approvals_destroy
    intent: Delete a workflow approval
    question: How do I delete a workflow approval I no longer need?
  - id: workflow_approvals_approve_retrieve
    intent: Get the approval form for a workflow approval
    question: What does the approval form look like for a workflow approval?
  - id: workflow_approvals_approve_create
    intent: Approve a workflow approval
    question: How do I approve a workflow approval?
  - id: workflow_approvals_deny_retrieve
    intent: Get a denied workflow approval
    question: How do I see the details of a workflow approval I already denied?
  - id: workflow_approvals_deny_create
    intent: Deny a workflow approval
    question: How do I deny a workflow approval?
  phrasing_ops: 7
  slug: red-hat-ansible-automation-platform-workflow-approvals-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The workflow_job_nodes API from Red Hat Ansible Automation Platform — 8 operation(s) for workflow_job_nodes.
  name: Red Hat Ansible Automation Platform Workflow Job Nodes API
  phrasing_intents:
  - id: workflow_job_nodes_list
    intent: List workflow job nodes
    question: Which workflow job nodes are in my automation hub?
  - id: workflow_job_nodes_retrieve
    intent: Get a workflow job node
    question: What type and settings does one workflow job node have?
  - id: workflow_job_nodes_always_nodes_list
    intent: List nodes that run regardless of outcome
    question: Which workflow job nodes run no matter whether the parent node succeeds or fails?
  - id: workflow_job_nodes_credentials_list
    intent: List credentials used by a node
    question: Which credentials does a workflow job node use?
  - id: workflow_job_nodes_failure_nodes_list
    intent: List nodes that run on failure
    question: Which workflow job nodes run when the parent node fails?
  - id: workflow_job_nodes_instance_groups_list
    intent: List instance groups a node runs on
    question: Which instance groups does a workflow job node run on?
  - id: workflow_job_nodes_instance_groups_create
    intent: Add an instance group to a node
    question: How do I attach a new instance group to a workflow job node?
  - id: workflow_job_nodes_labels_list
    intent: List labels on a node
    question: Which labels are attached to a workflow job node?
  phrasing_ops: 9
  slug: red-hat-ansible-automation-platform-workflow-job-nodes-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The workflow_job_template_nodes API from Red Hat Ansible Automation Platform — 9 operation(s) for workflow_job_template_nodes.
  name: Red Hat Ansible Automation Platform Workflow Job Template Nodes API
  phrasing_intents:
  - id: workflow_job_template_nodes_list
    intent: List workflow job template nodes
    question: Which workflow job nodes exist on a job template?
  - id: workflow_job_template_nodes_create
    intent: Add a node to a workflow job template
    question: How do I add a playbook run step to a workflow?
  - id: workflow_job_template_nodes_retrieve
    intent: Get a workflow job template node
    question: What type and state is one workflow node on my template?
  - id: workflow_job_template_nodes_update
    intent: Replace a workflow job template node
    question: How do I overwrite a workflow node's inventory and tags?
  - id: workflow_job_template_nodes_partial_update
    intent: Change a workflow job template node
    question: Can I change just the tags on a workflow node?
  - id: workflow_job_template_nodes_destroy
    intent: Delete a workflow job template node
    question: How do I remove a node from a workflow job template?
  - id: workflow_job_template_nodes_always_nodes_list
    intent: List nodes that always run after a workflow node
    question: What nodes run no matter what after a workflow job template node?
  - id: workflow_job_template_nodes_always_nodes_create
    intent: Add a node to the always branch of a step
    question: How do I add a node that always runs after a step?
  phrasing_ops: 20
  slug: red-hat-ansible-automation-platform-workflow-job-template-nodes-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The workflow_job_templates API from Red Hat Ansible Automation Platform — 20 operation(s) for workflow_job_templates.
  name: Red Hat Ansible Automation Platform Workflow Job Templates API
  phrasing_intents:
  - id: workflow_job_templates_list
    intent: List workflow job templates
    question: Which workflow job templates exist in my AWX instance?
  - id: workflow_job_templates_create
    intent: Create a workflow job template
    question: How do I create a workflow job template that runs on a Git branch?
  - id: workflow_job_templates_retrieve
    intent: Get a workflow job template
    question: What inventory and limit does a specific workflow job template use?
  - id: workflow_job_templates_update
    intent: Replace a workflow job template
    question: How do I overwrite a workflow job template's inventory and limit in one request?
  - id: workflow_job_templates_partial_update
    intent: Update fields of a workflow job template
    question: Can I change just the description of a workflow job template?
  - id: workflow_job_templates_destroy
    intent: Delete a workflow job template
    question: How do I delete a workflow job template I no longer use?
  - id: workflow_job_templates_access_list_list
    intent: List users and teams that can access a template
    question: Who has access to a particular workflow job template?
  - id: workflow_job_templates_activity_stream_list
    intent: View the activity stream of a template
    question: What changes have been made to a workflow job template over time?
  phrasing_ops: 36
  slug: red-hat-ansible-automation-platform-workflow-job-templates-api
- baseURL: https://controller-host/api/v2/
  baseurl_source: declared
  description: The workflow_jobs API from Red Hat Ansible Automation Platform — 8 operation(s) for workflow_jobs.
  name: Red Hat Ansible Automation Platform Workflow Jobs API
  phrasing_intents:
  - id: workflow_jobs_list
    intent: List workflow jobs
    question: Which workflow jobs have run in my automation platform?
  - id: workflow_jobs_retrieve
    intent: Get a workflow job
    question: What are the details of one workflow job?
  - id: workflow_jobs_destroy
    intent: Delete a workflow job
    question: How do I delete a finished workflow job?
  - id: workflow_jobs_activity_stream_list
    intent: List a workflow job's activity stream
    question: What events happened during a workflow job?
  - id: workflow_jobs_cancel_retrieve
    intent: Check whether a workflow job can be cancelled
    question: Is it possible to cancel a running workflow job?
  - id: workflow_jobs_cancel_create
    intent: Cancel a running workflow job
    question: How do I stop a workflow job that is still running?
  - id: workflow_jobs_labels_list
    intent: List labels on a workflow job
    question: Which labels are attached to a workflow job?
  - id: workflow_jobs_notifications_list
    intent: List notifications for a workflow job
    question: What notifications were sent for a workflow job?
  phrasing_ops: 11
  slug: red-hat-ansible-automation-platform-workflow-jobs-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The AAP Gateway API API from Red Hat Ansible Automation Platform — 1 operation(s) for aap gateway api.
  name: Red Hat Ansible Automation Platform AAP Gateway API
  phrasing_intents:
  - id: api_retrieve
    intent: Get the API root
    question: What does the AAP API root return?
  phrasing_ops: 1
  slug: red-hat-ansible-automation-platform-aap-gateway-api-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The Debug API from Red Hat Ansible Automation Platform — 4 operation(s) for debug.
  name: Red Hat Ansible Automation Platform Debug API
  phrasing_intents:
  - id: api_debug_retrieve
    intent: List debug URLs
    question: Which debug endpoints are available in AWX?
  - id: api_debug_dependency_manager_retrieve
    intent: Inspect the dependency manager
    question: How do I debug the dependency manager?
  - id: api_debug_task_manager_retrieve
    intent: Inspect the task manager
    question: How do I debug the task manager?
  - id: api_debug_workflow_manager_retrieve
    intent: Inspect the workflow manager
    question: How do I debug the workflow manager?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-debug-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The Cacertificates API from Red Hat Ansible Automation Platform — 2 operation(s) for cacertificates.
  name: Red Hat Ansible Automation Platform Cacertificates API
  phrasing_intents:
  - id: ca_certificates_list
    intent: List CA certificates
    question: Which CA certificates are installed on the gateway?
  - id: ca_certificates_create
    intent: Install a CA certificate
    question: How do I install a new CA certificate into the gateway?
  - id: ca_certificates_retrieve
    intent: Get a CA certificate
    question: What PEM data and SHA-256 hash does a specific CA certificate have?
  - id: ca_certificates_update
    intent: Replace a CA certificate
    question: How do I replace an existing CA certificate with new PEM data?
  - id: ca_certificates_partial_update
    intent: Rename or relabel a CA certificate
    question: Can I change only the name of a CA certificate?
  - id: ca_certificates_destroy
    intent: Remove a CA certificate
    question: How do I remove a CA certificate from the gateway?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-cacertificates-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The Config API from Red Hat Ansible Automation Platform — 4 operation(s) for config.
  name: Red Hat Ansible Automation Platform Config API
  phrasing_intents:
  - id: config_retrieve
    intent: Get AWX sitewide settings
    question: What sitewide settings does AWX use?
  - id: config_create
    intent: Create a sitewide configuration
    question: How do I set sitewide configuration values?
  - id: config_destroy
    intent: Reset sitewide configuration
    question: Can I reset AWX sitewide settings to defaults?
  - id: config_attach_create
    intent: Attach a configuration file
    question: How do I attach a configuration file to AWX?
  - id: config_subscriptions_create
    intent: Create an EDA subscription
    question: How do I create an EDA subscription?
  - id: config_retrieve
    intent: Get EDA configuration
    question: What is the current EDA configuration?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-config-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The credential_input_sources API from Red Hat Ansible Automation Platform — 4 operation(s) for credential_input_sources.
  name: Red Hat Ansible Automation Platform Credential Input Sources API
  phrasing_intents:
  - id: credential_input_sources_list
    intent: List credential input sources (v2)
    question: Which fields on a credential are mapped to external credentials?
  - id: credential_input_sources_create
    intent: Map a credential field to an external credential
    question: How do I map an external credential field to a target credential?
  - id: credential_input_sources_retrieve
    intent: Get a credential input source (v2)
    question: Which source and target credentials does a given credential input source link?
  - id: credential_input_sources_update
    intent: Replace a credential input source (v2)
    question: How do I overwrite a credential input source's field mapping?
  - id: credential_input_sources_partial_update
    intent: Update a credential input source (v2)
    question: Can I change only the description of an existing credential input source?
  - id: credential_input_sources_destroy
    intent: Delete a credential input source (v2)
    question: How do I unlink a credential field from an external credential?
  - id: credential_input_sources_list
    intent: List credential input sources (legacy)
    question: Which credential input sources exist in the legacy endpoint?
  - id: credential_input_sources_create
    intent: Create a credential input source (legacy)
    question: How do I create a credential input source in the legacy endpoint?
  phrasing_ops: 11
  slug: red-hat-ansible-automation-platform-credential-input-sources-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The Credential Types API from Red Hat Ansible Automation Platform — 8 operation(s) for credential types.
  name: Red Hat Ansible Automation Platform Credential Types API
  phrasing_intents:
  - id: credential_types_list
    intent: List credential types (v2)
    question: What credential types are available in the v2 API?
  - id: credential_types_create
    intent: Create a credential type (v2)
    question: How do I create a new credential type in the v2 API?
  - id: credential_types_retrieve
    intent: Get a credential type (v2)
    question: What inputs and injectors does a v2 credential type have?
  - id: credential_types_update
    intent: Replace a credential type (v2)
    question: How do I fully replace a credential type in the v2 API?
  - id: credential_types_partial_update
    intent: Update a credential type (v2)
    question: How do I change just the description of a credential type in the v2 API?
  - id: credential_types_destroy
    intent: Delete a credential type (v2)
    question: How do I delete a credential type in the v2 API?
  - id: credential_types_activity_stream_list
    intent: List activity for a credential type (v2)
    question: Who changed a credential type and when, in the v2 API?
  - id: credential_types_credentials_list
    intent: List credentials of a type (v2)
    question: Which credentials are of a given type in the v2 API?
  phrasing_ops: 17
  slug: red-hat-ansible-automation-platform-credential-types-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The Feature Flags API from Red Hat Ansible Automation Platform — 8 operation(s) for feature flags.
  name: Red Hat Ansible Automation Platform Feature Flags API
  phrasing_intents:
  - id: feature_flags_list
    intent: List feature flags
    question: Which feature flags are enabled in my Ansible Automation Platform?
  - id: feature_flags_retrieve
    intent: Get a feature flag
    question: What is the current value of a specific feature flag?
  - id: feature_flags_partial_update
    intent: Change a feature flag's value
    question: How do I turn a feature flag on or off?
  - id: feature_flags_states_list
    intent: List feature flag states (v1)
    question: What are the current states of all feature flags in the v1 API?
  - id: feature_flags_states_retrieve
    intent: Get a feature flag state (v1)
    question: What is the current state of one feature flag in the v1 API?
  - id: feature_flags_states_list
    intent: List feature flag states (v2)
    question: What are the current states of feature flags in the v2 API?
  - id: feature_flags_states_retrieve
    intent: Get a feature flag state (v2)
    question: What is the current state of one feature flag in the v2 API?
  - id: feature_flags_states_list
    intent: List feature flag states (legacy)
    question: What are the current states of feature flags in the legacy endpoint?
  phrasing_ops: 9
  slug: red-hat-ansible-automation-platform-feature-flags-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The feature_flags_state API from Red Hat Ansible Automation Platform — 3 operation(s) for feature_flags_state.
  name: Red Hat Ansible Automation Platform Feature Flags State API
  phrasing_intents:
  - id: feature_flags_state_retrieve
    intent: Get feature flag state via v1 gateway
    question: Which feature flags are enabled in the v1 gateway?
  - id: feature_flags_state_retrieve
    intent: Get feature flag state via v2 API
    question: What feature flags are enabled on the v2 API?
  - id: feature_flags_state_retrieve
    intent: Get feature flag state (legacy path)
    question: Which feature flags are enabled on the legacy feature_flags_state path?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-feature-flags-state-api
- baseURL: http://automation-hub-backend-cwa.automation-hub-prod.svc.cluster.local:8000/
  baseurl_source: declared
  description: The Groups API from Red Hat Ansible Automation Platform — 20 operation(s) for groups.
  name: Red Hat Ansible Automation Platform Groups API
  phrasing_intents:
  - id: _api_automation-hub__ui_v1_groups_groups_list
    intent: List UI groups
    question: Which groups exist in the UI API for Automation Hub?
  - id: _api_automation-hub__ui_v1_groups_groups_create
    intent: Create a UI group
    question: How do I create a new group through the UI API?
  - id: _api_automation-hub__ui_v1_groups_{id}_groups_read
    intent: Inspect a UI group
    question: What does a particular group in the UI API contain?
  - id: _api_automation-hub__ui_v1_groups_{id}_groups_delete
    intent: Delete a UI group
    question: How do I delete a group from the UI API?
  - id: _api_automation-hub_pulp_api_v3_groups_groups_list
    intent: List groups
    question: Which groups are defined in Automation Hub?
  - id: _api_automation-hub_pulp_api_v3_groups_groups_create
    intent: Create a group
    question: How do I create a group in Automation Hub?
  - id: _api_automation-hub_pulp_api_v3_groups_{id}_groups_read
    intent: Inspect a group
    question: What are the details of a group in Automation Hub?
  - id: groups_update
    intent: Rename a group
    question: How do I rename an existing group?
  phrasing_ops: 35
  slug: red-hat-ansible-automation-platform-groups-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: Authenticated user information
  name: Red Hat Ansible Automation Platform Me API
  phrasing_intents:
  - id: me_list
    intent: List my user profile and roles (v1)
    question: Which roles and permissions does my user have in the older v1 API?
  - id: me_retrieve
    intent: Get my user profile (v1)
    question: What user profile does the v1 API return for me?
  - id: me_summary_retrieve
    intent: Get a summary of my user (v1)
    question: Can I get a quick summary of my user profile in the v1 API?
  - id: me_list
    intent: List my user profile and roles (v2)
    question: Which roles and permissions does my user have in the v2 API?
  phrasing_ops: 4
  slug: red-hat-ansible-automation-platform-me-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The Organizations API from Red Hat Ansible Automation Platform — 33 operation(s) for organizations.
  name: Red Hat Ansible Automation Platform Organizations API
  phrasing_intents:
  - id: organizations_list
    intent: List organizations
    question: Which organizations exist in the gateway API?
  - id: organizations_create
    intent: Create an organization
    question: How do I create a new organization in the gateway API?
  - id: organizations_retrieve
    intent: Get a gateway organization
    question: What details are stored for one organization in the gateway API?
  - id: organizations_update
    intent: Replace a gateway organization
    question: How do I overwrite an organization's name and description in the gateway API?
  - id: organizations_partial_update
    intent: Update fields of a gateway organization
    question: Can I change just the description of an organization without resending everything?
  - id: organizations_destroy
    intent: Delete a gateway organization
    question: How do I delete an organization from the gateway API?
  - id: organizations_admins_list
    intent: List admins of a gateway organization
    question: Who are the administrators of an organization in the gateway API?
  - id: organizations_admins_associate_create
    intent: Add admins to a gateway organization
    question: How do I add users as administrators of an organization in the gateway API?
  phrasing_ops: 56
  slug: red-hat-ansible-automation-platform-organizations-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The Ping API from Red Hat Ansible Automation Platform — 2 operation(s) for ping.
  name: Red Hat Ansible Automation Platform Ping API
  phrasing_intents:
  - id: ping_retrieve
    intent: Ping the AAP gateway
    question: Is the AAP gateway up?
  - id: ping_retrieve
    intent: Ping the AAP API v2
    question: Is the AAP API v2 responding?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-ping-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The Projects API from Red Hat Ansible Automation Platform — 19 operation(s) for projects.
  name: Red Hat Ansible Automation Platform Projects API
  phrasing_intents:
  - id: projects_list
    intent: List source control projects
    question: Which source control projects are configured in AWX?
  - id: projects_create
    intent: Create a source control project
    question: How do I import a playbook from a Git repository into AWX?
  - id: projects_retrieve
    intent: Get a source control project
    question: What SCM type and branch does a particular project use?
  - id: projects_update
    intent: Replace a source control project
    question: How do I overwrite a project's SCM URL and branch in one call?
  - id: projects_partial_update
    intent: Change some fields of a project
    question: Can I change just the branch of a project without resending everything?
  - id: projects_destroy
    intent: Delete a source control project
    question: How do I remove a source control project?
  - id: projects_access_list_list
    intent: List a project's access control entries
    question: Who has access to a particular project?
  - id: projects_activity_stream_list
    intent: List a project's activity stream
    question: What has happened to a project recently?
  phrasing_ops: 32
  slug: red-hat-ansible-automation-platform-projects-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The role_definitions API from Red Hat Ansible Automation Platform — 12 operation(s) for role_definitions.
  name: Red Hat Ansible Automation Platform Role Definitions API
  phrasing_intents:
  - id: role_definitions_list
    intent: List role definitions (v1 gateway)
    question: Which roles can be assigned to users or teams in the v1 gateway?
  - id: role_definitions_create
    intent: Create a role definition (v1 gateway)
    question: How do I create a custom role with specific permissions in the v1 gateway?
  - id: role_definitions_retrieve
    intent: Get a role definition (v1 gateway)
    question: What permissions does a specific v1 role definition grant?
  - id: role_definitions_update
    intent: Replace a role definition (v1 gateway)
    question: How do I overwrite a v1 role definition's permissions?
  - id: role_definitions_partial_update
    intent: Edit a role definition (v1 gateway)
    question: Can I change just the description of a v1 role definition?
  - id: role_definitions_destroy
    intent: Delete a role definition (v1 gateway)
    question: How do I delete a role definition from the v1 gateway?
  - id: role_definitions_team_assignments_list
    intent: List team assignments of a role (v1 gateway)
    question: Which teams hold a given role definition in the v1 gateway?
  - id: role_definitions_user_assignments_list
    intent: List user assignments of a role (v1 gateway)
    question: Which users have a given role definition in the v1 gateway?
  phrasing_ops: 24
  slug: red-hat-ansible-automation-platform-role-definitions-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The role_metadata API from Red Hat Ansible Automation Platform — 2 operation(s) for role_metadata.
  name: Red Hat Ansible Automation Platform Role Metadata API
  phrasing_intents:
  - id: role_metadata_retrieve
    intent: Get model and permission metadata
    question: Which models and permissions does AAP track for RBAC?
  - id: role_metadata_retrieve
    intent: Get RBAC model and permission metadata
    question: Which content types and permissions does the AAA server track for roles?
  phrasing_ops: 2
  slug: red-hat-ansible-automation-platform-role-metadata-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The role_team_access API from Red Hat Ansible Automation Platform — 6 operation(s) for role_team_access.
  name: Red Hat Ansible Automation Platform Role Team Access API
  phrasing_intents:
  - id: role_team_access_list
    intent: List users with access to a resource (v1)
    question: Who has access to a given resource in the v1 API?
  - id: role_team_access_list_2
    intent: Drill down on one user's access inheritance (v1)
    question: How did a specific user end up with access to a resource in the v1 API?
  - id: role_team_access_list
    intent: List users with access to a resource (v2)
    question: Who has access to a given resource in the v2 API?
  - id: role_team_access_list_2
    intent: See why a user has a role (v2)
    question: Why does a particular user hold a role on this object according to the v2 endpoint?
  - id: role_team_access_list
    intent: List users with access to a resource (legacy)
    question: Who has access to a given resource in the legacy endpoint?
  - id: role_team_access_list_2
    intent: See why a user has a role (legacy)
    question: Why does a user hold a role on this object in the older role team access view?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-role-team-access-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The role_team_assignments API from Red Hat Ansible Automation Platform — 6 operation(s) for role_team_assignments.
  name: Red Hat Ansible Automation Platform Role Team Assignments API
  phrasing_intents:
  - id: role_team_assignments_list
    intent: List role team assignments (v1)
    question: Which teams have what roles on a given object?
  - id: role_team_assignments_create
    intent: Assign a team a role on an object (v1)
    question: How do I give a team permission on a specific object using the v1 API?
  - id: role_team_assignments_retrieve
    intent: Get a role team assignment (v1)
    question: What role and team does a specific v1 role team assignment have?
  - id: role_team_assignments_destroy
    intent: Revoke a role team assignment (v1)
    question: How do I remove a team's permissions on an object with the v1 API?
  - id: role_team_assignments_list
    intent: List role team assignments (v2)
    question: Which teams have what roles on a given object in the v2 API?
  - id: role_team_assignments_create
    intent: Assign a team a role on a resource (new endpoint)
    question: Which version of the role team assignment endpoint takes object_id and team as request body?
  - id: role_team_assignments_retrieve
    intent: Get a role team assignment (v2)
    question: What role and team does a specific v2 role team assignment have?
  - id: role_team_assignments_destroy
    intent: Revoke a team's role assignment (v2 endpoint)
    question: Which v2 endpoint removes a team's role assignment?
  phrasing_ops: 12
  slug: red-hat-ansible-automation-platform-role-team-assignments-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The role_user_access API from Red Hat Ansible Automation Platform — 6 operation(s) for role_user_access.
  name: Red Hat Ansible Automation Platform Role User Access API
  phrasing_intents:
  - id: role_user_access_list
    intent: List users with access to a resource (v1)
    question: Who has access to a given resource in the v1 API?
  - id: role_user_access_list_2
    intent: Drill down on one user's access (v1)
    question: How does a specific user inherit permissions on a resource in the v1 API?
  - id: role_user_access_list
    intent: List users with access to a resource (v2)
    question: Who has access to a given resource in the v2 API?
  - id: role_user_access_list_2
    intent: List inheritance paths of a user's role access
    question: How is a user's role on an object inherited from other roles?
  - id: role_user_access_list
    intent: List users with access to a resource (legacy)
    question: Who has access to a given resource in the legacy endpoint?
  - id: role_user_access_list_2
    intent: List user access for a role
    question: Which users have what access to a role?
  phrasing_ops: 6
  slug: red-hat-ansible-automation-platform-role-user-access-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The role_user_assignments API from Red Hat Ansible Automation Platform — 6 operation(s) for role_user_assignments.
  name: Red Hat Ansible Automation Platform Role User Assignments API
  phrasing_intents:
  - id: role_user_assignments_list
    intent: List role assignments in the v1 gateway API
    question: Who has which role assignments in the v1 gateway API?
  - id: role_user_assignments_create
    intent: Assign a role to a user via the v1 gateway API
    question: How do I give a user a role on a resource through the v1 gateway API?
  - id: role_user_assignments_retrieve
    intent: Get a role assignment via the v1 gateway API
    question: What role does a specific assignment give in the v1 gateway API?
  - id: role_user_assignments_destroy
    intent: Revoke a role assignment via the v1 gateway API
    question: How do I remove a role assignment through the v1 gateway API?
  - id: role_user_assignments_list
    intent: List role assignments in the v2 API
    question: Who has which role assignments in the v2 API?
  - id: role_user_assignments_create
    intent: Assign a user a role on an object
    question: How do I give a user permission on a specific object?
  - id: role_user_assignments_retrieve
    intent: Get a role assignment via the v2 API
    question: What role does a specific assignment give in the v2 API?
  - id: role_user_assignments_destroy
    intent: Revoke a role assignment via the v2 API
    question: How do I remove a role assignment through the v2 API?
  phrasing_ops: 12
  slug: red-hat-ansible-automation-platform-role-user-assignments-api
- baseURL: http://automation-hub-backend-cwa.automation-hub-prod.svc.cluster.local:8000/
  baseurl_source: declared
  description: The Roles API from Red Hat Ansible Automation Platform — 6 operation(s) for roles.
  name: Red Hat Ansible Automation Platform Roles API
  phrasing_intents:
  - id: roles_list
    intent: List roles in Automation Hub
    question: Which roles are defined in Automation Hub?
  - id: roles_create
    intent: Create a role
    question: How do I create a new role with a set of permissions?
  - id: roles_read
    intent: Inspect a role
    question: What permissions does a specific role grant?
  - id: roles_update
    intent: Replace a role's permissions
    question: How do I overwrite a role's permissions entirely?
  - id: roles_partial_update
    intent: Change a role's name or permissions
    question: Can I rename a role without touching its permissions?
  - id: roles_delete
    intent: Delete a role
    question: How do I delete a role I no longer need?
  - id: roles_list
    intent: List roles (v2 API)
    question: Which roles exist in the older v2 API?
  - id: roles_retrieve
    intent: Inspect a role (v2 API)
    question: What does a v2 role contain?
  phrasing_ops: 12
  slug: red-hat-ansible-automation-platform-roles-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The Service Index API from Red Hat Ansible Automation Platform — 49 operation(s) for service index.
  name: Red Hat Ansible Automation Platform Service Index API
  phrasing_intents:
  - id: service_index_retrieve
    intent: Open the gateway service index root
    question: Which linked registry endpoints does the gateway service index landing page point to?
  - id: service_index_metadata_retrieve
    intent: Get gateway service index metadata
    question: What descriptive details does the gateway service-index metadata endpoint return?
  - id: service_index_object_delete_create
    intent: Clear all role assignments for a resource
    question: How can I remove every user and team role assignment for a resource that is being deleted?
  - id: service_index_resource_types_list
    intent: List configured resource types
    question: Which resource types are managed outside the gateway?
  - id: service_index_resource_types_retrieve
    intent: Get one resource type by name
    question: What are the details of a single resource type in the gateway index?
  - id: service_index_resource_types_manifest_retrieve
    intent: Download a resource type manifest CSV
    question: Can I get a CSV of resource_id and hash pairs for one resource type?
  - id: service_index_resources_list
    intent: List indexed resources with filters
    question: Which indexed resources belong to a particular service?
  - id: service_index_resources_create
    intent: Create a service index resource
    question: What do I have to send to create a new entry in the resource index?
  phrasing_ops: 61
  slug: red-hat-ansible-automation-platform-service-index-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The Settings API from Red Hat Ansible Automation Platform — 6 operation(s) for settings.
  name: Red Hat Ansible Automation Platform Settings API
  phrasing_intents:
  - id: settings_list
    intent: List gateway settings sections
    question: Which sections of gateway settings can I browse?
  - id: settings_getter
    intent: Get one gateway settings section
    question: What settings are in the proxy or configuration section of the gateway?
  - id: settings_update
    intent: Update a gateway settings section
    question: How do I change the gateway proxy URL or basic auth settings?
  - id: settings_destroyer
    intent: Reset a gateway settings section to defaults
    question: Can I reset all gateway settings in a section back to their defaults?
  - id: settings_retrieve
    intent: Get one gateway setting
    question: What is the current value of a single gateway setting?
  - id: settings_destroy
    intent: Reset one gateway setting to default
    question: Can I reset a single gateway setting back to its default value?
  - id: settings_list
    intent: List settings in the v2 API
    question: Which settings can I list through the v2 API?
  - id: settings_retrieve
    intent: Get one v2 settings section
    question: What settings are in a v2 settings section?
  phrasing_ops: 12
  slug: red-hat-ansible-automation-platform-settings-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The Status API from Red Hat Ansible Automation Platform — 3 operation(s) for status.
  name: Red Hat Ansible Automation Platform Status API
  phrasing_intents:
  - id: status_retrieve
    intent: Check the status of platform services
    question: Are all the platform services up and responding?
  - id: status_read
    intent: Check the status of Pulp
    question: Is Pulp up and healthy?
  - id: status_retrieve
    intent: Check the status of EDA
    question: Is the event-driven automation (EDA) service running?
  phrasing_ops: 3
  slug: red-hat-ansible-automation-platform-status-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The Teams API from Red Hat Ansible Automation Platform — 19 operation(s) for teams.
  name: Red Hat Ansible Automation Platform Teams API
  phrasing_intents:
  - id: teams_list
    intent: List teams in the gateway API
    question: Which teams exist in the AAP gateway API?
  - id: teams_create
    intent: Create a team in the gateway API
    question: How do I create a team through the AAP gateway API?
  - id: teams_retrieve
    intent: Get a team in the gateway API
    question: What organization and description does a gateway team have?
  - id: teams_update
    intent: Replace a team in the gateway API
    question: How do I overwrite a team's name and organization in the gateway API?
  - id: teams_partial_update
    intent: Rename or redescribe a team in the gateway API
    question: Can I rename a gateway team without resending its organization?
  - id: teams_destroy
    intent: Delete a team in the gateway API
    question: How do I delete a team from the AAP gateway API?
  - id: teams_admins_list
    intent: List a team's admins in the gateway API
    question: Who are the administrators of a team in the AAP gateway API?
  - id: teams_admins_associate_create
    intent: Add admins to a team in the gateway API
    question: How do I add users as admins of a team in the gateway API?
  phrasing_ops: 30
  slug: red-hat-ansible-automation-platform-teams-api
- baseURL: https://catalog-host/api/v1/
  baseurl_source: declared
  description: The Users API from Red Hat Ansible Automation Platform — 25 operation(s) for users.
  name: Red Hat Ansible Automation Platform Users API
  phrasing_intents:
  - id: users_list
    intent: List users in the AAP gateway API
    question: Who are the users in the AAP gateway API?
  - id: users_create
    intent: Create a user in the AAP gateway API
    question: How do I add a user to the AAP gateway API?
  - id: users_retrieve
    intent: Get a user in the AAP gateway API
    question: What are the details of one gateway user?
  - id: users_update
    intent: Replace a user in the AAP gateway API
    question: How do I fully replace a gateway user's details?
  - id: users_partial_update
    intent: Partially update an AAP user
    question: Can I rename or change a user's email in the AAP gateway?
  - id: users_destroy
    intent: Delete a user in the AAP gateway API
    question: How do I remove a user from the AAP gateway API?
  - id: users_authenticators_retrieve
    intent: List a user's authenticators in AAP
    question: Which multi-factor authenticators are set up for a user?
  - id: users_authorized_tokens_retrieve
    intent: List a user's authorized tokens in AAP
    question: What tokens has a user authorized in AAP?
  phrasing_ops: 42
  slug: red-hat-ansible-automation-platform-users-api
artifact_total: 520
asyncapis:
- description: ''
  name: Red Hat Ansible Automation Platform Webhooks
  slug: red-hat-ansible-automation-platform-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/agentic-access/red-hat-ansible-automation-platform-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/red-hat-ansible-automation-platform-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/rules/red-hat-ansible-automation-platform-rules.yml
  title: ''
  type: Spectral
  url: rules/red-hat-ansible-automation-platform-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/json-ld/red-hat-ansible-automation-platform-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/red-hat-ansible-automation-platform-context.jsonld
- group: design
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/vocabulary/red-hat-ansible-automation-platform-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/red-hat-ansible-automation-platform-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/llms/red-hat-ansible-automation-platform-redhat-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/red-hat-ansible-automation-platform-redhat-com-llms.txt
- group: other
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/hosts/red-hat-ansible-automation-platform-hosts.yml
  title: ''
  type: Hosts
  url: hosts/red-hat-ansible-automation-platform-hosts.yml
- group: build
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/integrations/red-hat-ansible-automation-platform-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/red-hat-ansible-automation-platform-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/vendors/red-hat-ansible-automation-platform-vendors.yml
  title: ''
  type: Vendors
  url: vendors/red-hat-ansible-automation-platform-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.redhat.com/en/about/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://access.redhat.com/management
- group: commercial
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/finops/red-hat-ansible-automation-platform-finops.yml
  title: ''
  type: FinOps
  url: finops/red-hat-ansible-automation-platform-finops.yml
- group: other
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/capabilities/red-hat-ansible-automation-platform-capability-edges.yml
  title: Red Hat Ansible Automation Platform Business Capability Map
  type: CapabilityMap
  url: capabilities/red-hat-ansible-automation-platform-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/overlays/red-hat-ansible-automation-platform-automation-controller-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/red-hat-ansible-automation-platform-automation-controller-overlay.yaml
- group: other
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/overlays/red-hat-ansible-automation-platform-automation-hub-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/red-hat-ansible-automation-platform-automation-hub-overlay.yaml
- group: other
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/overlays/red-hat-ansible-automation-platform-event-driven-ansible-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/red-hat-ansible-automation-platform-event-driven-ansible-overlay.yaml
- group: other
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/overlays/red-hat-ansible-automation-platform-platform-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/red-hat-ansible-automation-platform-platform-gateway-overlay.yaml
- group: other
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/overlays/red-hat-ansible-automation-platform-ansible-lightspeed-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/red-hat-ansible-automation-platform-ansible-lightspeed-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.redhat.com/en/technologies/management/ansible
- group: build
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/packages/red-hat-ansible-automation-platform-packages.yml
  title: ''
  type: SDKs
  url: packages/red-hat-ansible-automation-platform-packages.yml
- group: operate
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/lifecycle/red-hat-ansible-automation-platform-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/red-hat-ansible-automation-platform-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/security/red-hat-ansible-automation-platform-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/red-hat-ansible-automation-platform-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Compliance
  url: https://access.redhat.com/compliance
- group: start
  title: ''
  type: Console
  url: https://www.redhat.com/en/interactive-labs/ansible
- group: commercial
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/plans/red-hat-ansible-automation-platform-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/red-hat-ansible-automation-platform-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/sandbox/red-hat-ansible-automation-platform-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/red-hat-ansible-automation-platform-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/asyncapi/red-hat-ansible-automation-platform-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/red-hat-ansible-automation-platform-webhooks.yml
- group: design
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/data-model/red-hat-ansible-automation-platform-data-model.yml
  title: ''
  type: DataModel
  url: data-model/red-hat-ansible-automation-platform-data-model.yml
- group: build
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/cli/red-hat-ansible-automation-platform-cli.yml
  title: ''
  type: CLI
  url: cli/red-hat-ansible-automation-platform-cli.yml
- group: operate
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/changelog/red-hat-ansible-automation-platform-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/red-hat-ansible-automation-platform-changelog.yml
- group: design
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/conventions/red-hat-ansible-automation-platform-conventions.yml
  title: ''
  type: Conventions
  url: conventions/red-hat-ansible-automation-platform-conventions.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/security/red-hat-ansible-automation-platform-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/red-hat-ansible-automation-platform-trust-center.yml
- group: design
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/lifecycle/red-hat-ansible-automation-platform-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/red-hat-ansible-automation-platform-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/errors/red-hat-ansible-automation-platform-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/red-hat-ansible-automation-platform-problem-types.yml
- group: design
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/conformance/red-hat-ansible-automation-platform-conformance.yml
  title: ''
  type: Conformance
  url: conformance/red-hat-ansible-automation-platform-conformance.yml
- group: agent
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/llms/red-hat-ansible-automation-platform-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/red-hat-ansible-automation-platform-llms.txt
- group: build
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/mcp/red-hat-ansible-automation-platform-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/red-hat-ansible-automation-platform-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/mcp/red-hat-ansible-automation-platform-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/red-hat-ansible-automation-platform-mcp.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/well-known/red-hat-ansible-automation-platform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/red-hat-ansible-automation-platform-security.txt
- group: agent
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/well-known/red-hat-ansible-automation-platform-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/red-hat-ansible-automation-platform-well-known.yml
- group: build
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/packages/red-hat-ansible-automation-platform-packages.yml
  title: ''
  type: Packages
  url: packages/red-hat-ansible-automation-platform-packages.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/authentication/red-hat-ansible-automation-platform-authentication.yml
  title: ''
  type: Authentication
  url: authentication/red-hat-ansible-automation-platform-authentication.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/scopes/red-hat-ansible-automation-platform-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/red-hat-ansible-automation-platform-scopes.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/security/red-hat-ansible-automation-platform-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/red-hat-ansible-automation-platform-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/security/red-hat-ansible-automation-platform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/red-hat-ansible-automation-platform-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ansible
- group: start
  title: ''
  type: Portal
  url: https://www.redhat.com/en/technologies/management/ansible
- group: docs
  title: ''
  type: Documentation
  url: https://access.redhat.com/documentation/en-us/red_hat_ansible_automation_platform/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.redhat.com/en/technologies/management/ansible/trial
- group: company
  title: ''
  type: Blog
  url: https://www.redhat.com/en/blog/channel/red-hat-ansible-automation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ansible
- group: operate
  title: ''
  type: Support
  url: https://access.redhat.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redhat.com/en/about/agreements
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redhat.com/en/about/privacy-policy
- group: learn
  title: ''
  type: Training
  url: https://www.redhat.com/en/services/training/do007-ansible-essentials-simplicity-automation-technical-overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.redhat.com/en/technologies/management/ansible/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.redhat.com/
- group: other
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/privacy/red-hat-ansible-automation-platform-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/red-hat-ansible-automation-platform-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/red-hat-ansible-automation-platform/compliance/red-hat-ansible-automation-platform-compliance.yml
  title: ''
  type: Attestations
  url: compliance/red-hat-ansible-automation-platform-compliance.yml
created: '2024-01-01'
description: Red Hat Ansible Automation Platform is an enterprise automation solution that provides a framework for building and operating IT automation at scale. It includes the Automation Controller, Automation Hub, Event-Driven Ansible, and Ansible Lightspeed with IBM watsonx Code Assistant, providing REST APIs for managing automation across hybrid cloud infrastructure.
features:
- description: Centralized management of automation with RBAC, audit logging, and credential management.
  name: Enterprise Automation Controller
- description: Curate and distribute certified and custom Ansible content collections within the enterprise.
  name: Private Automation Hub
- description: Automated response to infrastructure events using rulebook activations and event sources.
  name: Event-Driven Automation
- description: AI-powered automation content generation with IBM watsonx Code Assistant.
  name: Ansible Lightspeed
- description: Containerized automation runtime environments for consistent and portable execution.
  name: Execution Environments
- description: Distributed automation execution architecture for scaling across global infrastructure.
  name: Automation Mesh
finops:
- has_sources: true
  method: derived
  name: Red Hat Ansible Automation Platform Finops
  primary_unit: ''
  service_category: ''
  slug: red-hat-ansible-automation-platform-finops
  template: true
image: /assets/icons/red-hat-ansible-automation-platform.png
integrations:
- description: Container platform integration for deploying and managing Ansible on Kubernetes.
  name: Red Hat OpenShift
- description: Content management and patching integration for RHEL infrastructure automation.
  name: Red Hat Satellite
- description: ITSM integration for change management and incident remediation workflows.
  name: ServiceNow
- description: Cloud automation for AWS services with certified content collections.
  name: AWS
- description: Cloud automation for Azure services with certified content collections.
  name: Microsoft Azure
- description: Cloud automation for GCP services with certified content collections.
  name: Google Cloud
json_schemas:
- name: AccessPolicyResponse
  property_count: 9
  slug: red-hat-ansible-automation-platform-access-policy-response
- name: AccessPolicy
  property_count: 4
  slug: red-hat-ansible-automation-platform-access-policy
- name: ActivationCopy
  property_count: 1
  slug: red-hat-ansible-automation-platform-activation-copy
- name: ActivationCreate
  property_count: 22
  slug: red-hat-ansible-automation-platform-activation-create
- name: ActivationInstance
  property_count: 10
  slug: red-hat-ansible-automation-platform-activation-instance
- name: ActivationRead
  property_count: 44
  slug: red-hat-ansible-automation-platform-activation-read
- name: ActivityStream
  property_count: 13
  slug: red-hat-ansible-automation-platform-activity-stream
- name: AdHocCommandDetail
  property_count: 38
  slug: red-hat-ansible-automation-platform-ad-hoc-command-detail
- name: AdHocCommandEvent
  property_count: 21
  slug: red-hat-ansible-automation-platform-ad-hoc-command-event
- name: AdHocCommandListRequest
  property_count: 12
  slug: red-hat-ansible-automation-platform-ad-hoc-command-list-request
- name: AdHocCommandList
  property_count: 32
  slug: red-hat-ansible-automation-platform-ad-hoc-command-list
- name: ansible.AnsibleNamespaceMetadataResponse
  property_count: 10
  slug: red-hat-ansible-automation-platform-ansible-ansible-namespace-metadata-response
- name: ansible.AnsibleNamespaceMetadata
  property_count: 7
  slug: red-hat-ansible-automation-platform-ansible-ansible-namespace-metadata
- name: ansible.CollectionRemoteResponse
  property_count: 21
  slug: red-hat-ansible-automation-platform-ansible-collection-remote-response
- name: ansible.CollectionRemote
  property_count: 19
  slug: red-hat-ansible-automation-platform-ansible-collection-remote
- name: ansible.CollectionResponse
  property_count: 2
  slug: red-hat-ansible-automation-platform-ansible-collection-response
- name: ArtifactResponse
  property_count: 11
  slug: red-hat-ansible-automation-platform-artifact-response
- name: Artifact
  property_count: 8
  slug: red-hat-ansible-automation-platform-artifact
- name: AsyncOperationResponse
  property_count: 1
  slug: red-hat-ansible-automation-platform-async-operation-response
- name: AuditRuleDetail
  property_count: 8
  slug: red-hat-ansible-automation-platform-audit-rule-detail
- name: AuthenticatorAssociate
  property_count: 1
  slug: red-hat-ansible-automation-platform-authenticator-associate
- name: AuthenticatorDisassociate
  property_count: 1
  slug: red-hat-ansible-automation-platform-authenticator-disassociate
- name: AuthenticatorMap
  property_count: 17
  slug: red-hat-ansible-automation-platform-authenticator-map
- name: ClientConfigurationResponse
  property_count: 1
  slug: red-hat-ansible-automation-platform-client-configuration-response
- name: CollectionImportDetailResponse
  property_count: 8
  slug: red-hat-ansible-automation-platform-collection-import-detail-response
- name: CollectionOneShot
  property_count: 5
  slug: red-hat-ansible-automation-platform-collection-one-shot
- name: CollectionResponse
  property_count: 9
  slug: red-hat-ansible-automation-platform-collection-response
- name: CollectionVersionDocsResponse
  property_count: 1
  slug: red-hat-ansible-automation-platform-collection-version-docs-response
- name: CollectionVersionResponse
  property_count: 17
  slug: red-hat-ansible-automation-platform-collection-version-response
- name: CollectionVersionSearchListResponse
  property_count: 7
  slug: red-hat-ansible-automation-platform-collection-version-search-list-response
- name: CollectionVersionSearchList
  property_count: 6
  slug: red-hat-ansible-automation-platform-collection-version-search-list
- name: CurrentUserResponse
  property_count: 11
  slug: red-hat-ansible-automation-platform-current-user-response
- name: CurrentUser
  property_count: 6
  slug: red-hat-ansible-automation-platform-current-user
- name: DistributionResponse
  property_count: 4
  slug: red-hat-ansible-automation-platform-distribution-response
- name: Entry
  property_count: 14
  slug: red-hat-ansible-automation-platform-entry
- name: ExplanationRequest
  property_count: 6
  slug: red-hat-ansible-automation-platform-explanation-request
- name: ExplanationRoleRequest
  property_count: 6
  slug: red-hat-ansible-automation-platform-explanation-role-request
- name: FeatureFlagResponse
  property_count: 0
  slug: red-hat-ansible-automation-platform-feature-flag-response
- name: FeedbackRequest
  property_count: 12
  slug: red-hat-ansible-automation-platform-feedback-request
- name: file.FileAlternateContentSourceResponse
  property_count: 7
  slug: red-hat-ansible-automation-platform-file-file-alternate-content-source-response
- name: file.FileAlternateContentSource
  property_count: 4
  slug: red-hat-ansible-automation-platform-file-file-alternate-content-source
- name: galaxy.LoginResponse
  property_count: 2
  slug: red-hat-ansible-automation-platform-galaxy-login-response
- name: galaxy.Login
  property_count: 2
  slug: red-hat-ansible-automation-platform-galaxy-login
- name: galaxy.NamespaceResponse
  property_count: 12
  slug: red-hat-ansible-automation-platform-galaxy-namespace-response
- name: galaxy.Namespace
  property_count: 9
  slug: red-hat-ansible-automation-platform-galaxy-namespace
- name: GenerationPlaybookRequest
  property_count: 8
  slug: red-hat-ansible-automation-platform-generation-playbook-request
- name: GenerationRoleRequest
  property_count: 10
  slug: red-hat-ansible-automation-platform-generation-role-request
- name: GroupResponse
  property_count: 3
  slug: red-hat-ansible-automation-platform-group-response
- name: Group
  property_count: 1
  slug: red-hat-ansible-automation-platform-group
- name: ImportTaskDetailResponse
  property_count: 11
  slug: red-hat-ansible-automation-platform-import-task-detail-response
- name: JWTToken
  property_count: 1
  slug: red-hat-ansible-automation-platform-jwttoken
- name: Login
  property_count: 2
  slug: red-hat-ansible-automation-platform-login
- name: NestedRoleResponse
  property_count: 3
  slug: red-hat-ansible-automation-platform-nested-role-response
- name: NestedRole
  property_count: 3
  slug: red-hat-ansible-automation-platform-nested-role
- name: OAuth2Application
  property_count: 21
  slug: red-hat-ansible-automation-platform-oauth2-application
- name: OrganizationResponse
  property_count: 3
  slug: red-hat-ansible-automation-platform-organization-response
- name: Organization
  property_count: 1
  slug: red-hat-ansible-automation-platform-organization
- name: PaginatedAccessPolicyResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-access-policy-response-list
- name: PaginatedActivationInstanceList
  property_count: 6
  slug: red-hat-ansible-automation-platform-paginated-activation-instance-list
- name: PaginatedActivationInstanceLogList
  property_count: 6
  slug: red-hat-ansible-automation-platform-paginated-activation-instance-log-list
- name: PaginatedActivationListList
  property_count: 6
  slug: red-hat-ansible-automation-platform-paginated-activation-list-list
- name: PaginatedActivityStreamList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-activity-stream-list
- name: PaginatedAdHocCommandEventList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-ad-hoc-command-event-list
- name: PaginatedAdHocCommandListList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-ad-hoc-command-list-list
- name: PaginatedAppUrlList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-app-url-list
- name: PaginatedArtifactResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-artifact-response-list
- name: PaginatedAuditActionList
  property_count: 6
  slug: red-hat-ansible-automation-platform-paginated-audit-action-list
- name: PaginatedAuditEventList
  property_count: 6
  slug: red-hat-ansible-automation-platform-paginated-audit-event-list
- name: PaginatedAuditRuleListList
  property_count: 6
  slug: red-hat-ansible-automation-platform-paginated-audit-rule-list-list
- name: PaginatedAuthenticatorList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-authenticator-list
- name: PaginatedAuthenticatorMapList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-authenticator-map-list
- name: PaginatedCollectionResponseList
  property_count: 3
  slug: red-hat-ansible-automation-platform-paginated-collection-response-list
- name: PaginatedCollectionVersionListResponseList
  property_count: 3
  slug: red-hat-ansible-automation-platform-paginated-collection-version-list-response-list
- name: PaginatedCollectionVersionSearchListResponseList
  property_count: 3
  slug: red-hat-ansible-automation-platform-paginated-collection-version-search-list-response-list
- name: PaginatedDABContentTypeResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-dabcontent-type-response-list
- name: PaginatedDABPermissionResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-dabpermission-response-list
- name: PaginatedDistributionResponseList
  property_count: 3
  slug: red-hat-ansible-automation-platform-paginated-distribution-response-list
- name: PaginatedEntryList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-entry-list
- name: PaginatedGroupResponseList
  property_count: 3
  slug: red-hat-ansible-automation-platform-paginated-group-response-list
- name: PaginatedImportTaskListResponseList
  property_count: 3
  slug: red-hat-ansible-automation-platform-paginated-import-task-list-response-list
- name: PaginatedLegacyRoleTagResponseList
  property_count: 3
  slug: red-hat-ansible-automation-platform-paginated-legacy-role-tag-response-list
- name: PaginatedOAuth2ApplicationList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-oauth2-application-list
- name: PaginatedOAuth2TokenList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-oauth2-token-list
- name: PaginatedOrganizationResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-organization-response-list
- name: PaginatedResourceListResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-resource-list-response-list
- name: PaginatedResourceTypeResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-resource-type-response-list
- name: PaginatedRoleDefinitionResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-role-definition-response-list
- name: PaginatedRoleTeamAssignmentResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-role-team-assignment-response-list
- name: PaginatedRoleUserAssignmentResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-role-user-assignment-response-list
- name: PaginatedSearchResultsResponseList
  property_count: 3
  slug: red-hat-ansible-automation-platform-paginated-search-results-response-list
- name: PaginatedServiceRoleTeamAssignmentResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-service-role-team-assignment-response-list
- name: PaginatedServiceRoleUserAssignmentResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-service-role-user-assignment-response-list
- name: PaginatedSyncListResponseList
  property_count: 3
  slug: red-hat-ansible-automation-platform-paginated-sync-list-response-list
- name: PaginatedTagResponseList
  property_count: 3
  slug: red-hat-ansible-automation-platform-paginated-tag-response-list
- name: PaginatedTeamAccessViewSet_Team_ResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-team-access-view-set-team-response-list
- name: PaginatedTeamResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-team-response-list
- name: PaginatedUserAccessAssignmentResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-user-access-assignment-response-list
- name: PaginatedUserAccessViewSet_User_ResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-user-access-view-set-user-response-list
- name: PaginatedUserDetailResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginated-user-detail-response-list
- name: PaginatedUserResponseList
  property_count: 3
  slug: red-hat-ansible-automation-platform-paginated-user-response-list
- name: Paginatedansible.AnsibleNamespaceMetadataResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginatedansible-ansible-namespace-metadata-response-list
- name: Paginatedansible.CollectionRemoteResponseList
  property_count: 3
  slug: red-hat-ansible-automation-platform-paginatedansible-collection-remote-response-list
- name: Paginatedansible.CollectionResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginatedansible-collection-response-list
- name: Paginatedfile.FileAlternateContentSourceResponseList
  property_count: 4
  slug: red-hat-ansible-automation-platform-paginatedfile-file-alternate-content-source-response-list
- name: Paginatedgalaxy.LoginResponseList
  property_count: 3
  slug: red-hat-ansible-automation-platform-paginatedgalaxy-login-response-list
- name: Paginatedgalaxy.NamespaceResponseList
  property_count: 3
  slug: red-hat-ansible-automation-platform-paginatedgalaxy-namespace-response-list
- name: PatchedAccessPolicy
  property_count: 4
  slug: red-hat-ansible-automation-platform-patched-access-policy
- name: PatchedActivationUpdate
  property_count: 23
  slug: red-hat-ansible-automation-platform-patched-activation-update
- name: PatchedAuthenticatorMap
  property_count: 17
  slug: red-hat-ansible-automation-platform-patched-authenticator-map
- name: PatchedCollection
  property_count: 1
  slug: red-hat-ansible-automation-platform-patched-collection
- name: PatchedGroup
  property_count: 1
  slug: red-hat-ansible-automation-platform-patched-group
- name: PatchedOAuth2Application
  property_count: 21
  slug: red-hat-ansible-automation-platform-patched-oauth2-application
- name: PatchedOrganization
  property_count: 1
  slug: red-hat-ansible-automation-platform-patched-organization
- name: PatchedResource
  property_count: 5
  slug: red-hat-ansible-automation-platform-patched-resource
- name: PatchedRoleDefinition
  property_count: 4
  slug: red-hat-ansible-automation-platform-patched-role-definition
- name: PatchedSyncList
  property_count: 7
  slug: red-hat-ansible-automation-platform-patched-sync-list
- name: PatchedTeam
  property_count: 1
  slug: red-hat-ansible-automation-platform-patched-team
- name: PatchedUserCreateUpdateDelete
  property_count: 9
  slug: red-hat-ansible-automation-platform-patched-user-create-update-delete
- name: PatchedUser
  property_count: 7
  slug: red-hat-ansible-automation-platform-patched-user
- name: Patchedansible.AnsibleNamespaceMetadata
  property_count: 7
  slug: red-hat-ansible-automation-platform-patchedansible-ansible-namespace-metadata
- name: Patchedansible.CollectionRemote
  property_count: 19
  slug: red-hat-ansible-automation-platform-patchedansible-collection-remote
- name: Patchedfile.FileAlternateContentSource
  property_count: 4
  slug: red-hat-ansible-automation-platform-patchedfile-file-alternate-content-source
- name: Patchedgalaxy.Namespace
  property_count: 9
  slug: red-hat-ansible-automation-platform-patchedgalaxy-namespace
- name: RefreshToken
  property_count: 1
  slug: red-hat-ansible-automation-platform-refresh-token
- name: RepoMetadataResponse
  property_count: 1
  slug: red-hat-ansible-automation-platform-repo-metadata-response
- name: ResourceResponse
  property_count: 10
  slug: red-hat-ansible-automation-platform-resource-response
- name: Resource
  property_count: 5
  slug: red-hat-ansible-automation-platform-resource
- name: ResourceTypeResponse
  property_count: 5
  slug: red-hat-ansible-automation-platform-resource-type-response
- name: RoleDefinitionDetailResponse
  property_count: 13
  slug: red-hat-ansible-automation-platform-role-definition-detail-response
- name: RoleDefinitionDetail
  property_count: 3
  slug: red-hat-ansible-automation-platform-role-definition-detail
- name: RoleDefinitionResponse
  property_count: 13
  slug: red-hat-ansible-automation-platform-role-definition-response
- name: RoleDefinition
  property_count: 4
  slug: red-hat-ansible-automation-platform-role-definition
- name: RoleMetadataResponse
  property_count: 1
  slug: red-hat-ansible-automation-platform-role-metadata-response
- name: RoleTeamAssignmentResponse
  property_count: 12
  slug: red-hat-ansible-automation-platform-role-team-assignment-response
- name: RoleTeamAssignment
  property_count: 5
  slug: red-hat-ansible-automation-platform-role-team-assignment
- name: RoleUserAssignmentResponse
  property_count: 12
  slug: red-hat-ansible-automation-platform-role-user-assignment-response
- name: RoleUserAssignment
  property_count: 5
  slug: red-hat-ansible-automation-platform-role-user-assignment
- name: ServiceRoleTeamAssignmentResponse
  property_count: 7
  slug: red-hat-ansible-automation-platform-service-role-team-assignment-response
- name: ServiceRoleTeamAssignment
  property_count: 5
  slug: red-hat-ansible-automation-platform-service-role-team-assignment
- name: ServiceRoleUserAssignmentResponse
  property_count: 7
  slug: red-hat-ansible-automation-platform-service-role-user-assignment-response
- name: ServiceRoleUserAssignment
  property_count: 5
  slug: red-hat-ansible-automation-platform-service-role-user-assignment
- name: StreamingChatRequest
  property_count: 6
  slug: red-hat-ansible-automation-platform-streaming-chat-request
- name: SyncListResponse
  property_count: 9
  slug: red-hat-ansible-automation-platform-sync-list-response
- name: SyncList
  property_count: 7
  slug: red-hat-ansible-automation-platform-sync-list
- name: TeamResponse
  property_count: 5
  slug: red-hat-ansible-automation-platform-team-response
- name: Team
  property_count: 1
  slug: red-hat-ansible-automation-platform-team
- name: UnpaginatedCollectionVersionResponse
  property_count: 15
  slug: red-hat-ansible-automation-platform-unpaginated-collection-version-response
- name: UserCreateUpdateDeleteResponse
  property_count: 8
  slug: red-hat-ansible-automation-platform-user-create-update-delete-response
- name: UserCreateUpdateDelete
  property_count: 9
  slug: red-hat-ansible-automation-platform-user-create-update-delete
- name: UserDetailResponse
  property_count: 11
  slug: red-hat-ansible-automation-platform-user-detail-response
- name: UserResponse
  property_count: 9
  slug: red-hat-ansible-automation-platform-user-response
- name: User
  property_count: 7
  slug: red-hat-ansible-automation-platform-user
jsonld:
- class_count: 120
  name: Red Hat Ansible Automation Platform Context
  property_count: 326
  slug: red-hat-ansible-automation-platform-context
layout: provider
mcp_servers:
- description: 'Red Hat ships a first-party Model Context Protocol server for Ansible Automation Platform. It is a Node.js service (Apache-2.0, github.com/ansible/aap-mcp-server) that reads the AAP component OpenAPI '
  name: AAP MCP Service
  slug: aap-mcp-service
modified: '2026-08-29'
name: Red Hat Ansible Automation Platform
nav: Providers
network: true
overview: 'Red Hat Ansible Automation Platform publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 333 APIs, including Access Policies API, Acs: File API, Activation Instances API, and 330 more. Tagged areas include Automation, Configuration Management, DevOps, Enterprise, and Red Hat.


  The Red Hat Ansible Automation Platform catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Red Hat Ansible Automation Platform''s developer surface includes developer console, sandbox, CLI, changelog, authentication, developer portal, documentation, and 52 more developer resources.'
plans:
- name: Red Hat Ansible Automation Platform Plans Pricing
  plan_count: 2
  slug: red-hat-ansible-automation-platform-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Red Hat Ansible Automation Platform Rate Limits
  slug: red-hat-ansible-automation-platform-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Red Hat Ansible Automation Platform API Rules
  rule_count: 59
  severity_counts:
    error: 35
    hint: 0
    info: 13
    warn: 11
  slug: red-hat-ansible-automation-platform-rules
scopes:
- name: Red Hat Ansible Automation Platform Scopes
  scope_count: 3
  slug: red-hat-ansible-automation-platform-scopes
  summary_line: 3 scopes · authorizationCode/password
score:
  band: exemplar
  composite: 69.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 63.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.1
  coverage:
    artifact_dirs: 43
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 64.0
    developer_ergonomics: 80.8
    discoverability: 90.0
    operational_transparency: 57.1
  previous_composite: 69.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.3
      total: 333
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/red-hat-ansible-automation-platform/red-hat-ansible-automation-platform-2026-06-20T192716.png
security:
- kind: authentication
  name: Red Hat Ansible Automation Platform Authentication
  slug: red-hat-ansible-automation-platform-authentication
  summary_line: apiKey/http/oauth2 · 6 schemes
- kind: domain-security
  name: Red Hat Ansible Automation Platform Domain Security
  slug: red-hat-ansible-automation-platform-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Red Hat Ansible Automation Platform Vulnerability Disclosure
  slug: red-hat-ansible-automation-platform-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Red Hat Ansible Automation Platform Trust Center
  slug: red-hat-ansible-automation-platform-trust-center
  summary_line: Common Criteria, FIPS 140, ISO/IEC 27001, ISO/IEC 27018, ISO 42001, ISO/SAE 21434, DISA STIG, HIPAA, HDS, CIS Benchmarks, BSI, CCN-STIC / ENS, EU Cyber Resilience Act, EU AI Act, Accessibility Conformance Reports (VPAT)
skill_count: 5
skills:
- name: audit-aap-platform-access
  slug: red-hat-ansible-automation-platform-audit-platform-access
  url: https://artifacts.apis.io/red-hat-ansible-automation-platform/skills/red-hat-ansible-automation-platform-audit-platform-access.md
- name: launch-and-monitor-an-ansible-job
  slug: red-hat-ansible-automation-platform-launch-and-monitor-a-job
  url: https://artifacts.apis.io/red-hat-ansible-automation-platform/skills/red-hat-ansible-automation-platform-launch-and-monitor-a-job.md
- name: manage-ansible-inventory-and-hosts
  slug: red-hat-ansible-automation-platform-manage-inventory-and-hosts
  url: https://artifacts.apis.io/red-hat-ansible-automation-platform/skills/red-hat-ansible-automation-platform-manage-inventory-and-hosts.md
- name: operate-event-driven-ansible-activations
  slug: red-hat-ansible-automation-platform-operate-event-driven-activations
  url: https://artifacts.apis.io/red-hat-ansible-automation-platform/skills/red-hat-ansible-automation-platform-operate-event-driven-activations.md
- name: publish-and-certify-ansible-collections
  slug: red-hat-ansible-automation-platform-publish-and-certify-collections
  url: https://artifacts.apis.io/red-hat-ansible-automation-platform/skills/red-hat-ansible-automation-platform-publish-and-certify-collections.md
slug: red-hat-ansible-automation-platform
tags:
- Automation
- Configuration Management
- DevOps
- Enterprise
- Red Hat
- Ansible
- IT Operations
- Event-Driven Architecture
- Infrastructure as Code
- MCP
use_cases:
- description: Standardize and scale IT automation across the enterprise with governance and compliance controls.
  name: Enterprise IT Automation
- description: Automate infrastructure provisioning and management across on-premises and multi-cloud environments.
  name: Hybrid Cloud Management
- description: Automated security response and compliance enforcement with event-driven remediation.
  name: Security Automation
- description: Manage and automate edge infrastructure at scale with automation mesh and execution environments.
  name: Edge Computing
- description: Enable self-service automation ordering through the services catalog with approval workflows.
  name: Self-Service IT
website: https://www.redhat.com/en/technologies/management/ansible
---
