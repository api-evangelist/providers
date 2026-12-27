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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 406
  human_in_the_loop: 15
  name: Delphix Agentic Access
  operation_count: 730
  slug: delphix-agentic-access
  summary_line: 730 operations · 406 acting · 15 human-in-the-loop
api_count: 2
apis:
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Algorithms API from Delphix — 12 operation(s) for algorithms.
  name: Delphix Algorithms API
  phrasing_intents:
  - id: get_algorithms
    intent: List machine learning algorithms
    question: Which machine learning algorithms are available to me?
  - id: create_algorithm
    intent: Create a machine learning algorithm
    question: How do I register a new machine learning algorithm?
  - id: get_algorithm_by_id
    intent: Get a machine learning algorithm
    question: What config does a specific algorithm have?
  - id: update_algorithm
    intent: Update a machine learning algorithm
    question: Can I rename an existing algorithm?
  - id: delete_algorithm
    intent: Delete a machine learning algorithm
    question: How do I remove an algorithm I no longer use?
  - id: import_algorithm_mappings
    intent: Import mappings for a mapping algorithm
    question: How do I load a CSV of column mappings into a mapping algorithm?
  - id: delete_mappings
    intent: Delete all mappings of a mapping algorithm
    question: How do I wipe every column mapping from a mapping algorithm?
  - id: reset_algorithm_mappings
    intent: Reset a mapping algorithm's mappings
    question: How do I reset a mapping algorithm back to its default mappings?
  phrasing_ops: 16
  slug: delphix-algorithms-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Bookmarks API from Delphix — 8 operation(s) for bookmarks.
  name: Delphix Bookmarks API
  phrasing_intents:
  - id: get_bookmarks
    intent: List bookmarks
    question: Which bookmarks have I saved in Delphix?
  - id: create_bookmark
    intent: Create a bookmark
    question: How do I save a point-in-time snapshot as a bookmark?
  - id: search_bookmarks
    intent: Search bookmarks
    question: Can I find bookmarks matching a filter?
  - id: get_bookmark_by_id
    intent: Get a bookmark
    question: What are the details of one bookmark?
  - id: update_bookmark
    intent: Update a bookmark's name or expiration
    question: Can I rename an existing bookmark?
  - id: delete_bookmark
    intent: Delete a bookmark
    question: How do I remove a bookmark I no longer need?
  - id: get_vdb_groups_by_bookmark
    intent: List VDB groups compatible with a bookmark
    question: Which VDB groups can a bookmark be restored to?
  - id: search_vdb_groups_by_bookmark
    intent: Search VDB groups compatible with a bookmark
    question: Can I filter the VDB groups a bookmark can restore to?
  phrasing_ops: 12
  slug: delphix-bookmarks-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The CDB DSources API from Delphix — 11 operation(s) for cdb dsources.
  name: Delphix CDB DSources API
  phrasing_intents:
  - id: get_cdb_dsources
    intent: List Oracle CDB dSources
    question: Which Oracle container databases are registered as dSources?
  - id: get_cdb_dsource_by_id
    intent: Get one Oracle CDB dSource
    question: What are the settings of a single Oracle CDB dSource?
  - id: update_cdb_dsource
    intent: Update an Oracle CDB dSource
    question: How do I change the log sync interval on an Oracle CDB dSource?
  - id: search_cdb_dsources
    intent: Search Oracle CDB dSources
    question: Can I find Oracle CDB dSources matching a filter expression?
  - id: detach_cdb_dsource
    intent: Detach an Oracle CDB from its database
    question: How do I detach an Oracle CDB dSource from its source database?
  - id: attach_cdb_dsource
    intent: Attach an Oracle CDB to a database
    question: How do I attach an Oracle CDB dSource to a target database?
  - id: enable_cdb_dsource
    intent: Enable an Oracle CDB dSource
    question: How do I turn on an Oracle CDB dSource?
  - id: disable_cdb_dsource
    intent: Disable an Oracle CDB dSource
    question: How do I stop an Oracle CDB dSource?
  phrasing_ops: 13
  slug: delphix-cdb-dsources-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The CDBs API from Delphix — 14 operation(s) for cdbs.
  name: Delphix CDBs API
  phrasing_intents:
  - id: get_cdbs
    intent: List Oracle container databases
    question: Which Oracle container databases (CDBs) are available in Delphix?
  - id: search_cdbs
    intent: Search Oracle container databases
    question: How do I find a CDB by a filter expression?
  - id: get_cdb_by_id
    intent: Get an Oracle container database
    question: What are the details of one CDB?
  - id: update_cdb
    intent: Update a CDB's settings
    question: How do I change the LogSync interval on a CDB?
  - id: update_cdb_by_id
    intent: Update a CDB via the /update path
    question: Is there a separate update endpoint for CDBs with a specific path?
  - id: create_cdb_tags
    intent: Tag a CDB
    question: How do I add tags to a CDB?
  - id: get_tags_cdb
    intent: Get tags on a CDB
    question: What tags are applied to a container database?
  - id: delete_cdb_tags
    intent: Remove tags from a CDB
    question: How do I remove a tag from a CDB?
  phrasing_ops: 16
  slug: delphix-cdbs-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Classifiers API from Delphix — 7 operation(s) for classifiers.
  name: Delphix Classifiers API
  phrasing_intents:
  - id: get_classifiers
    intent: List data classification classifiers
    question: Which data classification classifiers exist in Delphix Data Classification Technology?
  - id: create_classifier
    intent: Create a data classification classifier
    question: How do I create a classifier that tags sensitive data?
  - id: search_classifiers
    intent: Search classifiers
    question: Which classifiers match a filter expression?
  - id: get_classifier_by_id
    intent: Get a classifier
    question: What framework and config does a classifier have?
  - id: update_classifier
    intent: Update a classifier
    question: Can I change the framework of an existing classifier?
  - id: delete_classifier
    intent: Delete a classifier
    question: How do I delete a classifier?
  - id: get_classifier_discovery_policies
    intent: List a classifier's discovery policies
    question: Which discovery policies apply to a classifier?
  - id: search_classifier_discovery_policies
    intent: Search a classifier's discovery policies
    question: Which discovery policies on a classifier match a filter?
  phrasing_ops: 11
  slug: delphix-classifiers-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The ComplianceJobCollections API from Delphix — 8 operation(s) for compliancejobcollections.
  name: Delphix ComplianceJobCollections API
  phrasing_intents:
  - id: create_compliance_job_collection
    intent: Create a compliance job collection
    question: How do I group several compliance jobs into a collection?
  - id: get_compliance_job_collections
    intent: List compliance job collections
    question: Which compliance job collections have I defined?
  - id: search_compliance_job_collections
    intent: Search compliance job collections
    question: Can I find compliance job collections by a filter expression?
  - id: get_compliance_job_collection_by_id
    intent: Get a compliance job collection
    question: What are the members of a specific compliance job collection?
  - id: update_compliance_job_collection
    intent: Update a compliance job collection
    question: Can I change the members of an existing compliance job collection?
  - id: delete_compliance_job_collection
    intent: Delete a compliance job collection
    question: How do I remove a compliance job collection I no longer need?
  - id: execute_compliance_job_collection
    intent: Run a compliance job collection
    question: How do I run all the compliance jobs in a collection at once?
  - id: get_compliance_job_collection_jobs
    intent: List jobs in a compliance job collection
    question: Which compliance jobs are in a given collection?
  phrasing_ops: 12
  slug: delphix-compliancejobcollections-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The ComplianceJobs API from Delphix — 7 operation(s) for compliancejobs.
  name: Delphix ComplianceJobs API
  phrasing_intents:
  - id: get_compliance_jobs
    intent: List compliance jobs
    question: Which compliance jobs are set up in Delphix Data Compliance?
  - id: create_compliance_job
    intent: Create a compliance job
    question: How do I create a compliance job that checks my databases against a rule set?
  - id: search_compliance_jobs
    intent: Search compliance jobs
    question: Can I search compliance jobs with a filter expression?
  - id: get_compliance_job_by_id
    intent: Get a compliance job
    question: How do I view the settings of one compliance job?
  - id: update_compliance_job
    intent: Update a compliance job
    question: Can I change the rule set or memory limits on a compliance job?
  - id: delete_compliance_job
    intent: Delete a compliance job
    question: How do I delete a compliance job?
  - id: get_compliance_job_connectors
    intent: List connectors for a compliance job
    question: Which connectors does a compliance job use?
  - id: create_compliance_job_tag
    intent: Tag a compliance job
    question: How do I add a tag to a compliance job?
  phrasing_ops: 11
  slug: delphix-compliancejobs-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The ComplianceNodes API from Delphix — 6 operation(s) for compliancenodes.
  name: Delphix ComplianceNodes API
  phrasing_intents:
  - id: get_compliance_nodes
    intent: List compliance nodes
    question: Which compliance nodes are registered in my Delphix environment?
  - id: register_compliance_node
    intent: Register a compliance node
    question: How do I register a new compliance node for data compliance?
  - id: search_compliance_nodes
    intent: Search compliance nodes
    question: How do I find compliance nodes matching a filter expression?
  - id: get_compliance_node_by_id
    intent: Get a compliance node
    question: What hostname and username are configured on a compliance node?
  - id: update_compliance_node
    intent: Update a compliance node
    question: How do I change the hostname or username of an existing compliance node?
  - id: delete_compliance_node
    intent: Delete a compliance node
    question: How do I remove a compliance node I no longer use?
  - id: refresh_logs
    intent: Refresh a compliance node's logs
    question: How do I force a compliance node to reload its log files?
  - id: get_log_file_details
    intent: Get compliance node log files
    question: Which log files does a compliance node have?
  phrasing_ops: 9
  slug: delphix-compliancenodes-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Connectivity API from Delphix — 4 operation(s) for connectivity.
  name: Delphix Connectivity API
  phrasing_intents:
  - id: connectivity_check
    intent: Check engine-to-host connectivity
    question: Can I test whether my Delphix engine can reach a remote host on a given port?
  - id: database_connectivity_check
    intent: Test database credentials
    question: Can I verify database credentials before using them in a source config?
  - id: netbackup_connectivity_check
    intent: Check NetBackup connectivity
    question: Can I test NetBackup connectivity from an environment to a master server and client?
  - id: commvault_connectivity_check
    intent: Check CommServe connectivity
    question: Can I test connectivity to a CommServe host from an environment?
  phrasing_ops: 4
  slug: delphix-connectivity-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Connectors API from Delphix — 11 operation(s) for connectors.
  name: Delphix Connectors API
  phrasing_intents:
  - id: get_connectors
    intent: List masking connectors
    question: Which connectors are configured for data masking?
  - id: create_connector
    intent: Create a masking connector
    question: How do I create a connector to a database for data masking?
  - id: test_unsaved_connector
    intent: Test a connector before saving it
    question: Can I test a database connection without saving a connector?
  - id: get_connector_by_id
    intent: Get a masking connector
    question: What type and host does a specific connector have?
  - id: update_connector_by_id
    intent: Update a masking connector
    question: Can I change the hostname or port of an existing connector?
  - id: delete_connector
    intent: Delete a masking connector
    question: How do I remove a connector I no longer use?
  - id: get_connector_driver_support_tasks
    intent: List driver support tasks for a connector
    question: What driver support tasks are pending for a connector?
  - id: test_connector
    intent: Test an existing connector's connectivity
    question: Can I verify an existing connector still connects?
  phrasing_ops: 15
  slug: delphix-connectors-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The DatabaseTemplates API from Delphix — 7 operation(s) for databasetemplates.
  name: Delphix DatabaseTemplates API
  phrasing_intents:
  - id: get_database_templates
    intent: List database templates
    question: What database templates are available for cloning?
  - id: create_database_template
    intent: Create a database template
    question: How do I create a database template from a source database?
  - id: get_database_template_by_id
    intent: Get a database template
    question: What source type and parameters does a database template use?
  - id: delete_database_template
    intent: Delete a database template
    question: How do I delete a database template?
  - id: update_database_template
    intent: Update a database template
    question: How do I rename an existing database template?
  - id: create_database_template_tags
    intent: Tag a database template
    question: How do I tag a database template?
  - id: get_database_template_tags
    intent: List tags on a database template
    question: Which tags are applied to a database template?
  - id: delete_database_template_tag
    intent: Untag a database template
    question: How do I remove a tag from a database template?
  phrasing_ops: 11
  slug: delphix-databasetemplates-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The DataLayouts API from Delphix — 7 operation(s) for datalayouts.
  name: Delphix DataLayouts API
  phrasing_intents:
  - id: get_data_layouts
    intent: List self-service data layouts
    question: What self-service container and template layouts exist in Delphix?
  - id: search_data_layouts
    intent: Search self-service data layouts
    question: How do I find a self-service data layout by name?
  - id: get_data_layout_by_id
    intent: Get a self-service data layout
    question: How do I look up one self-service data layout by ID?
  - id: create_data_layout_tags
    intent: Tag a self-service data layout
    question: How do I tag a self-service data layout?
  - id: get_data_layout_tags
    intent: Get tags on a data layout
    question: Which tags are set on a self-service data layout?
  - id: delete_data_layout_tags
    intent: Remove tags from a data layout
    question: How do I remove a tag from a self-service data layout?
  - id: convert_and_drop_bookmarks
    intent: Convert and drop engine bookmarks
    question: How do I convert and drop engine bookmarks for a data layout?
  - id: import_engine_accounts
    intent: Import self-service accounts into DCT
    question: How do I import self-service accounts into DCT?
  phrasing_ops: 8
  slug: delphix-datalayouts-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The DiscoveryExpressions API from Delphix — 5 operation(s) for discoveryexpressions.
  name: Delphix DiscoveryExpressions API
  phrasing_intents:
  - id: get_discovery_expressions
    intent: List discovery expressions
    question: Which discovery expressions are defined in Discovery Expressions?
  - id: search_discovery_expressions
    intent: Search discovery expressions
    question: How do I find discovery expressions matching a filter?
  - id: get_discovery_expression_by_id
    intent: Get a discovery expression
    question: What does a specific discovery expression contain?
  - id: get_discovery_expression_tags
    intent: Get tags on a discovery expression
    question: Which tags are applied to a discovery expression?
  - id: create_discovery_expression_tags
    intent: Tag a discovery expression
    question: How do I tag a discovery expression?
  - id: delete_discovery_expression_tags
    intent: Untag a discovery expression
    question: How do I remove a tag from a discovery expression?
  phrasing_ops: 6
  slug: delphix-discoveryexpressions-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The DiscoveryPolicies API from Delphix — 10 operation(s) for discoverypolicies.
  name: Delphix DiscoveryPolicies API
  phrasing_intents:
  - id: get_discovery_policies
    intent: List discovery policies
    question: Which discovery policies are configured for data classification?
  - id: create_discovery_policy
    intent: Create a discovery policy
    question: How do I create a discovery policy that classifies sensitive data?
  - id: search_discovery_policies
    intent: Search discovery policies
    question: Which discovery policies match a filter expression?
  - id: get_discovery_policy_by_id
    intent: Get a discovery policy
    question: What classifiers and threshold does a discovery policy use?
  - id: delete_discovery_policy
    intent: Delete a discovery policy
    question: How do I delete a discovery policy?
  - id: update_discovery_policy
    intent: Update a discovery policy
    question: How do I change the assignment threshold of a discovery policy?
  - id: get_discovery_policy_classifiers
    intent: List classifiers on a discovery policy
    question: Which classifiers are attached to a discovery policy?
  - id: add_discovery_policy_classifiers
    intent: Add classifiers to a discovery policy
    question: How do I attach more classifiers to a discovery policy?
  phrasing_ops: 15
  slug: delphix-discoverypolicies-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The DSources API from Delphix — 45 operation(s) for dsources.
  name: Delphix DSources API
  phrasing_intents:
  - id: get_dsources
    intent: List dSources
    question: Which dSources are available in my Delphix environment?
  - id: link_oracle_database
    intent: Link an Oracle database as a dSource
    question: How do I link an Oracle database so I can provision virtual databases from it?
  - id: get_oracle_dsource_linking_defaults
    intent: Get Oracle dSource linking defaults
    question: What default settings does linking an Oracle dSource use?
  - id: detach_oracle_dsource
    intent: Detach an Oracle dSource from its database
    question: How do I detach a dSource so it is no longer linked to the Oracle database?
  - id: attach_oracle_dsource
    intent: Attach an Oracle dSource to a database
    question: How do I reattach an Oracle dSource to its database after detaching it?
  - id: link_oracle_staging_push_database
    intent: Link a staging push Oracle database as a dSource
    question: How do I link an Oracle staging push database so I can provision from it?
  - id: get_oracle_staging_push_dsource_linking_defaults
    intent: Get staging push dSource linking defaults
    question: What defaults does linking a staging push Oracle dSource use?
  - id: update_oracle_dsource_by_id
    intent: Update an Oracle dSource
    question: How do I change the password or username of an Oracle dSource?
  phrasing_ops: 47
  slug: delphix-dsources-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Environments API from Delphix — 24 operation(s) for environments.
  name: Delphix Environments API
  phrasing_intents:
  - id: get_environments
    intent: List environments
    question: Which environments are configured in my Delphix setup?
  - id: create_environment
    intent: Create an environment
    question: How do I create a new environment on a Delphix Engine?
  - id: compatible_repositories_by_snapshot
    intent: Find repositories compatible with a snapshot
    question: Which repositories can I use to provision from a given snapshot?
  - id: compatible_repositories_by_timestamp
    intent: Find repositories compatible with a timestamp
    question: Which repositories match a point in time?
  - id: compatible_repositories_from_bookmark
    intent: Find repositories compatible with a bookmark
    question: Which repositories can I use to provision from a bookmark?
  - id: compatible_repositories_by_location
    intent: Find repositories compatible with a location
    question: Which data repositories can be used for a target environment at a given location?
  - id: update_repository
    intent: Update a repository
    question: How do I change the Oracle base or port of an existing repository?
  - id: delete_repository
    intent: Delete a repository
    question: How do I remove a repository from an environment?
  phrasing_ops: 36
  slug: delphix-environments-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Executions API from Delphix — 15 operation(s) for executions.
  name: Delphix Executions API
  phrasing_intents:
  - id: get_executions
    intent: List masking executions
    question: Which data masking jobs have run on my Delphix environment?
  - id: search_executions
    intent: Search masking executions
    question: Which masking jobs match a filter expression?
  - id: get_execution_by_id
    intent: Get a masking execution
    question: What is the status of one masking job?
  - id: cancel_execution
    intent: Cancel a masking execution
    question: How do I stop a masking job that is still running?
  - id: restart_execution
    intent: Restart a masking execution (Hyperscale)
    question: Can I restart a masking job on Hyperscale?
  - id: cleanup_execution
    intent: Cleanup a masking execution (Hyperscale)
    question: How do I clean up a finished masking job on Hyperscale?
  - id: get_execution_events
    intent: List events of a masking execution
    question: What events happened during a masking job?
  - id: search_execution_events
    intent: Search events of a masking execution
    question: Can I filter the events of a masking job?
  phrasing_ops: 15
  slug: delphix-executions-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The File Mapping API from Delphix — 4 operation(s) for file mapping.
  name: Delphix File Mapping API
  phrasing_intents:
  - id: get_file_mapping_by_snapshot
    intent: Validate file mapping from snapshots
    question: Can I check how file mapping rules apply to a set of snapshots?
  - id: get_file_mapping_by_location
    intent: Validate file mapping from source locations
    question: Can I validate file mapping for a source object's mount locations?
  - id: get_file_mapping_by_timestamp
    intent: Validate file mapping from timestamps
    question: Can I validate file mapping for a source object at specific timestamps?
  - id: get_file_mapping_by_bookmark
    intent: Validate file mapping from bookmarks
    question: Can I validate file mapping using bookmark IDs?
  phrasing_ops: 4
  slug: delphix-file-mapping-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Groups API from Delphix — 3 operation(s) for groups.
  name: Delphix Groups API
  phrasing_intents:
  - id: get_dataset_groups
    intent: List dataset groups
    question: Which dataset groups are available in Delphix?
  - id: search_dataset_groups
    intent: Search dataset groups
    question: How do I find dataset groups matching a filter?
  - id: get_dataset_group_by_id
    intent: Get a dataset group
    question: What are the details of one dataset group?
  phrasing_ops: 3
  slug: delphix-groups-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The HeldSpace API from Delphix — 2 operation(s) for heldspace.
  name: Delphix HeldSpace API
  phrasing_intents:
  - id: get_heldspace_deletion_dependencies
    intent: List what depends on a held space
    question: What would be deleted if I remove a held space?
  - id: delete_heldspace_by_id
    intent: Delete a held space
    question: How do I delete a held space?
  phrasing_ops: 2
  slug: delphix-heldspace-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The HookTemplates API from Delphix — 5 operation(s) for hooktemplates.
  name: Delphix HookTemplates API
  phrasing_intents:
  - id: list_hook_templates
    intent: List hook templates
    question: Which hook templates are available for my Delphix environment?
  - id: create_hook_template
    intent: Create a hook template
    question: How do I create a new hook template for running shell commands?
  - id: get_hook_template_by_id
    intent: Get a hook template
    question: What command and description does a given hook template have?
  - id: delete_hook_template
    intent: Delete a hook template
    question: How do I delete a hook template I no longer use?
  - id: update_hook_template
    intent: Update a hook template
    question: Can I change the command of an existing hook template?
  - id: search_hook_templates
    intent: Search hook templates
    question: Can I find hook templates that match a filter expression?
  - id: create_hook_template_tags
    intent: Add tags to a hook template
    question: How do I tag a hook template for organization?
  - id: get_hook_template_tags
    intent: List tags on a hook template
    question: Which tags are attached to a hook template?
  phrasing_ops: 9
  slug: delphix-hooktemplates-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The HyperscaleInstance API from Delphix — 9 operation(s) for hyperscaleinstance.
  name: Delphix HyperscaleInstance API
  phrasing_intents:
  - id: register_hyperscale_instance
    intent: Register a Hyperscale instance
    question: How do I register a new Hyperscale instance with its hostname and API key?
  - id: get_hyperscale_instances
    intent: List Hyperscale instances
    question: Which Hyperscale instances are registered in my Delphix environment?
  - id: search_hyperscale_instances
    intent: Search Hyperscale instances
    question: Can I find Hyperscale instances matching a filter expression?
  - id: get_hyperscale_instance_by_id
    intent: Get a Hyperscale instance
    question: What hostname and API key does a registered Hyperscale instance use?
  - id: update_hyperscale_instance
    intent: Update a Hyperscale instance
    question: Can I change the API key or hostname of an existing Hyperscale instance?
  - id: unregister_hyperscale_instance
    intent: Unregister a Hyperscale instance
    question: How do I unregister a Hyperscale instance I no longer use?
  - id: create_hyperscale_instance_tags
    intent: Tag a Hyperscale instance
    question: How do I add a tag to a Hyperscale instance?
  - id: get_hyperscale_instance_tags
    intent: List tags on a Hyperscale instance
    question: Which tags are applied to a Hyperscale instance?
  phrasing_ops: 13
  slug: delphix-hyperscaleinstance-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The HyperscaleObjects API from Delphix — 17 operation(s) for hyperscaleobjects.
  name: Delphix HyperscaleObjects API
  phrasing_intents:
  - id: get_hyperscale_mount_points
    intent: List Hyperscale mount points
    question: Which Hyperscale mount points are configured on my instance?
  - id: create_hyperscale_mount_point
    intent: Create a Hyperscale mount point
    question: How do I mount an NFS or CIFS share as a Hyperscale mount point?
  - id: get_hyperscale_mount_point_by_id
    intent: Get a Hyperscale mount point
    question: What filesystem type and options does a particular Hyperscale mount point use?
  - id: update_hyperscale_mount_point_by_id
    intent: Update a Hyperscale mount point
    question: Can I change the mount path or options of an existing Hyperscale mount point?
  - id: delete_hyperscale_mount_point
    intent: Delete a Hyperscale mount point
    question: How do I remove a Hyperscale mount point I no longer use?
  - id: validate_hyperscale_mount_point
    intent: Validate a Hyperscale mount point
    question: Do I have the right permissions to access a Hyperscale mount point?
  - id: search_hyperscale_mount_points
    intent: Search Hyperscale mount points
    question: Can I find Hyperscale mount points matching a filter expression?
  - id: get_hyperscale_connectors
    intent: List Hyperscale connectors
    question: What Hyperscale connectors exist on my instance?
  phrasing_ops: 27
  slug: delphix-hyperscaleobjects-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The JobCollectionExecutions API from Delphix — 4 operation(s) for jobcollectionexecutions.
  name: Delphix JobCollectionExecutions API
  phrasing_intents:
  - id: get_job_collection_executions
    intent: List compliance job collection executions
    question: Which compliance job collections have run recently?
  - id: search_job_collection_executions
    intent: Search compliance job collection executions
    question: Can I filter compliance job collection executions by a condition?
  - id: get_job_collection_execution_by_id
    intent: Get a compliance job collection execution
    question: How do I check the status of one compliance job collection execution?
  - id: cancel_job_collection_execution
    intent: Cancel a compliance job collection execution
    question: Can I stop a compliance job collection execution that is still running?
  phrasing_ops: 4
  slug: delphix-jobcollectionexecutions-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The JobOrchestrators API from Delphix — 12 operation(s) for joborchestrators.
  name: Delphix JobOrchestrators API
  phrasing_intents:
  - id: create_job_orchestrator
    intent: Create a job orchestrator
    question: How do I create a new job orchestrator?
  - id: get_job_orchestrators
    intent: List job orchestrators
    question: Which job orchestrators are available in my Delphix environment?
  - id: search_job_orchestrators
    intent: Search job orchestrators
    question: How do I find job orchestrators matching a filter?
  - id: get_job_orchestrator_by_id
    intent: Get a job orchestrator
    question: What are the details of one job orchestrator?
  - id: update_job_orchestrator
    intent: Update a job orchestrator
    question: How do I rename an existing job orchestrator?
  - id: delete_job_orchestrator
    intent: Delete a job orchestrator
    question: How do I delete a job orchestrator?
  - id: get_job_orchestrator_tags
    intent: List tags on a job orchestrator
    question: What tags are applied to a job orchestrator?
  - id: create_job_orchestrator_tags
    intent: Tag a job orchestrator
    question: How do I add tags to a job orchestrator?
  phrasing_ops: 16
  slug: delphix-joborchestrators-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The KerberosConfig API from Delphix — 3 operation(s) for kerberosconfig.
  name: Delphix KerberosConfig API
  phrasing_intents:
  - id: get_kerberos_config_by_id
    intent: Get a Kerberos configuration
    question: How do I look up one Kerberos config by ID?
  - id: list_kerberos_configs
    intent: List Kerberos configurations
    question: Which Kerberos configurations are set up in Delphix?
  - id: search_kerberos_configs
    intent: Search Kerberos configurations
    question: Can I find Kerberos configs matching a filter expression?
  phrasing_ops: 3
  slug: delphix-kerberosconfig-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Management API from Delphix — 1 operation(s) for management.
  name: Delphix Management API
  phrasing_intents:
  - id: validate_java_path
    intent: Validate a Java path on a remote engine host
    question: How do I check that a Java path on a remote host machine is valid?
  phrasing_ops: 1
  slug: delphix-management-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The MaskingEnvironments API from Delphix — 3 operation(s) for maskingenvironments.
  name: Delphix MaskingEnvironments API
  phrasing_intents:
  - id: get_masking_environments
    intent: List data masking environments
    question: Which data masking environments are available for masking data?
  - id: search_masking_environments
    intent: Search data masking environments
    question: How do I find a masking environment that matches a filter?
  - id: get_masking_environment_by_id
    intent: Get a data masking environment
    question: What are the details of one masking environment?
  phrasing_ops: 3
  slug: delphix-maskingenvironments-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The MaskingFiles API from Delphix — 8 operation(s) for maskingfiles.
  name: Delphix MaskingFiles API
  phrasing_intents:
  - id: get_masking_files
    intent: List masking file uploads
    question: Which masking files have I uploaded for data masking?
  - id: upload_masking_file
    intent: Upload a file for data masking
    question: How do I upload a file to use for masking sensitive data?
  - id: update_masking_file_upload_by_id
    intent: Update a masking file's description
    question: Can I change the description of a masking file I already uploaded?
  - id: get_masking_file_by_id
    intent: Get a masking file
    question: What details are stored for one masking file?
  - id: search_masking_files
    intent: Search masking files
    question: Can I find masking files that match a filter expression?
  - id: get_masking_file_tags
    intent: Get tags on a masking file
    question: What tags are attached to a masking file?
  - id: create_masking_file_tags
    intent: Tag a masking file
    question: Can I add new tags to a masking file?
  - id: delete_masking_file_tags
    intent: Remove tags from a masking file
    question: Can I remove a tag from a masking file?
  phrasing_ops: 11
  slug: delphix-maskingfiles-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The MaskingJobs API from Delphix — 14 operation(s) for maskingjobs.
  name: Delphix MaskingJobs API
  phrasing_intents:
  - id: get_masking_jobs
    intent: List masking jobs
    question: Which masking jobs have been run on my engines?
  - id: create_masking_job
    intent: Create a masking job
    question: How do I create a new masking job to anonymize a database?
  - id: search_masking_jobs
    intent: Search masking jobs
    question: Can I find masking jobs matching a filter expression?
  - id: get_masking_job_source_engines
    intent: List masking jobs with their source engines
    question: Which masking jobs are running on which source engines?
  - id: search_masking_job_source_engines
    intent: Search masking jobs with source engines
    question: Can I filter the list of masking jobs and their source engines?
  - id: delete_masking_job
    intent: Delete a masking job
    question: How do I delete a masking job I no longer need?
  - id: get_masking_job_by_id
    intent: Get a masking job
    question: What are the settings of one masking job?
  - id: update_masking_job_by_id
    intent: Update a masking job
    question: Can I change the connector password on an existing masking job?
  phrasing_ops: 18
  slug: delphix-maskingjobs-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The MaskingPlugins API from Delphix — 6 operation(s) for maskingplugins.
  name: Delphix MaskingPlugins API
  phrasing_intents:
  - id: get_masking_plugins
    intent: List data masking plugins
    question: Which data masking plugins are installed in my Delphix environment?
  - id: create_masking_plugin
    intent: Install a data masking plugin
    question: How do I install a new data masking plugin?
  - id: get_masking_plugin_by_id
    intent: Get a data masking plugin
    question: What type and description does a particular masking plugin have?
  - id: update_masking_plugin
    intent: Update a data masking plugin
    question: Can I rename a masking plugin or change its description?
  - id: delete_masking_plugin
    intent: Delete a data masking plugin
    question: How do I remove a masking plugin I no longer use?
  - id: get_masking_plugin_tags
    intent: Get tags on a masking plugin
    question: Which tags are applied to a masking plugin?
  - id: create_masking_plugin_tags
    intent: Tag a masking plugin
    question: How do I tag a masking plugin with key-value pairs?
  - id: delete_masking_plugin_tags
    intent: Untag a masking plugin
    question: How do I remove a tag from a masking plugin?
  phrasing_ops: 10
  slug: delphix-maskingplugins-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The MigrationJobs API from Delphix — 1 operation(s) for migrationjobs.
  name: Delphix MigrationJobs API
  phrasing_intents:
  - id: migrate_rerun
    intent: Re-run a migration job
    question: How do I manually rerun a migration job?
  phrasing_ops: 1
  slug: delphix-migrationjobs-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Namespace API from Delphix — 7 operation(s) for namespace.
  name: Delphix Namespace API
  phrasing_intents:
  - id: list_namespaces
    intent: List namespaces
    question: Which namespaces exist in my Delphix environment?
  - id: search_namespaces
    intent: Search namespaces
    question: How do I find namespaces matching a filter expression?
  - id: get_namespace_by_id
    intent: Get a namespace
    question: What are the details of one namespace?
  - id: update_namespace
    intent: Rename or redescribe a namespace
    question: Can I rename a namespace?
  - id: delete_namespace
    intent: Delete a namespace
    question: How do I delete a namespace?
  - id: failover_namespace
    intent: Fail over a namespace to a target
    question: How do I fail over a namespace to a target?
  - id: commit_failover_namespace
    intent: Commit a namespace failover
    question: How do I commit a namespace failover and discard the failback state?
  - id: failback_namespace
    intent: Fail back a namespace to its source
    question: How do I fail back a namespace to its source?
  phrasing_ops: 9
  slug: delphix-namespace-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Network Performance Tool API from Delphix — 6 operation(s) for network performance tool.
  name: Delphix Network Performance Tool API
  phrasing_intents:
  - id: create_latency_test
    intent: Run a network latency test
    question: How do I measure latency between two hosts over the network?
  - id: get_latency_test_result
    intent: Get a network latency test result
    question: What latency did my network test report?
  - id: create_dsp_test
    intent: Run a DSP test between engines
    question: Can I test network performance between two Delphix Engines using a DSP test?
  - id: get_dsp_test_result
    intent: Get a network DSP test result
    question: What throughput did my DSP test achieve?
  - id: create_throughput_test
    intent: Run a throughput test on an engine
    question: Can I measure how much data my engine can send over TCP?
  - id: get_throughput_test_result
    intent: Get a network throughput test result
    question: What throughput did my network test report?
  phrasing_ops: 6
  slug: delphix-network-performance-tool-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The PaaSDatabases API from Delphix — 15 operation(s) for paasdatabases.
  name: Delphix PaaSDatabases API
  phrasing_intents:
  - id: get_paas_databases
    intent: List provisioned PaaS databases
    question: Which PaaS databases have been provisioned in my Delphix Cloud Tenant?
  - id: provision_paas_database
    intent: Provision a new PaaS database
    question: How do I spin up a new PaaS database from a source database?
  - id: provision_paas_database_from_bookmark
    intent: Provision a PaaS database from a bookmark
    question: Can I create a new PaaS database from an existing bookmark?
  - id: get_bookmarks_by_paas_database
    intent: List bookmarks for a PaaS database
    question: What bookmarks exist for a given PaaS database?
  - id: search_bookmarks_by_paas_database
    intent: Search bookmarks for a PaaS database
    question: Can I filter the bookmarks available for a PaaS database?
  - id: refresh_paas_database_from_bookmark
    intent: Refresh a PaaS database from a bookmark
    question: How do I refresh an existing PaaS database from a bookmark?
  - id: search_paas_databases
    intent: Search provisioned PaaS databases
    question: Can I search provisioned PaaS databases with a filter?
  - id: get_paas_database_by_id
    intent: Get a PaaS database
    question: What are the details of one provisioned PaaS database?
  phrasing_ops: 17
  slug: delphix-paasdatabases-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The PaaSInstances API from Delphix — 15 operation(s) for paasinstances.
  name: Delphix PaaSInstances API
  phrasing_intents:
  - id: get_paas_instances
    intent: List provisioned PaaS instances
    question: Which PaaS instances have been provisioned in my Delphix environment?
  - id: provision_paas_instance
    intent: Provision a new PaaS instance
    question: How do I create a new PaaS instance from a source snapshot?
  - id: search_paas_instances
    intent: Search PaaS instances with a filter
    question: How do I find PaaS instances matching a filter expression?
  - id: get_paas_instance_by_id
    intent: Get a PaaS instance
    question: What are the details of one PaaS instance?
  - id: update_paas_instance
    intent: Update a PaaS instance
    question: How do I change the admin username or password of a PaaS instance?
  - id: delete_paas_instance
    intent: Delete a PaaS instance
    question: How do I delete a PaaS instance I no longer need?
  - id: refresh_paas_instance
    intent: Refresh a PaaS instance from a source
    question: How do I refresh a PaaS instance from a snapshot?
  - id: create_paas_instance_tags
    intent: Tag a PaaS instance
    question: How do I add tags to a PaaS instance?
  phrasing_ops: 18
  slug: delphix-paasinstances-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The PaaSPlugins API from Delphix — 3 operation(s) for paasplugins.
  name: Delphix PaaSPlugins API
  phrasing_intents:
  - id: get_paas_plugins
    intent: List PaaS plugins
    question: Which PaaS plugins are registered in Delphix?
  - id: create_paas_plugin_tags
    intent: Tag a PaaS plugin
    question: How do I add tags to a PaaS plugin?
  - id: get_paas_plugin_tags
    intent: Get tags on a PaaS plugin
    question: What tags are set on a PaaS plugin?
  - id: delete_paas_plugin_tags
    intent: Untag a PaaS plugin
    question: How do I remove tags from a PaaS plugin?
  phrasing_ops: 4
  slug: delphix-paasplugins-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The PaaSSnapshots API from Delphix — 10 operation(s) for paassnapshots.
  name: Delphix PaaSSnapshots API
  phrasing_intents:
  - id: create_paas_instance_snapshot
    intent: Create a snapshot of a PaaS instance
    question: How do I take a snapshot of a PaaS instance?
  - id: get_all_paas_snapshots
    intent: List all PaaS snapshots
    question: Which PaaS snapshots exist across all instances?
  - id: get_paas_snapshot_by_id
    intent: Get a PaaS snapshot
    question: What are the details of one PaaS snapshot?
  - id: create_paas_snapshot_tags
    intent: Tag a PaaS snapshot
    question: How do I tag a PaaS snapshot with key-value pairs?
  - id: get_paas_snapshot_tags
    intent: List tags on a PaaS snapshot
    question: What tags are applied to a PaaS snapshot?
  - id: delete_paas_snapshot_tags
    intent: Remove tags from a PaaS snapshot
    question: How do I delete a tag from a PaaS snapshot?
  - id: search_paas_snapshots
    intent: Search PaaS snapshots
    question: Can I find PaaS snapshots matching a filter expression?
  - id: delete_paas_snapshot_by_id
    intent: Delete a PaaS snapshot
    question: How do I delete a PaaS snapshot?
  phrasing_ops: 11
  slug: delphix-paassnapshots-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The PaaSTimeflows API from Delphix — 7 operation(s) for paastimeflows.
  name: Delphix PaaSTimeflows API
  phrasing_intents:
  - id: list_all_paas_timeflows
    intent: List all PaaS timeflows
    question: Which PaaS timeflows exist across my account?
  - id: search_paas_timeflows
    intent: Search PaaS timeflows
    question: How do I find PaaS timeflows matching a filter?
  - id: get_paas_timeflow_by_id
    intent: Get a PaaS timeflow
    question: What are the details of one PaaS timeflow?
  - id: create_paas_timeflow_tags
    intent: Tag a PaaS timeflow
    question: How do I add tags to a PaaS timeflow?
  - id: get_paas_timeflow_tags
    intent: Get tags on a PaaS timeflow
    question: Which tags are applied to a PaaS timeflow?
  - id: delete_paas_timeflow_tags
    intent: Remove tags from a PaaS timeflow
    question: How do I remove a tag from a PaaS timeflow?
  - id: get_paas_instance_timeflows
    intent: List timeflows for a PaaS instance
    question: Which timeflows belong to a PaaS instance?
  - id: get_paas_database_timeflows
    intent: List timeflows for a PaaS database
    question: Which timeflows are attached to a PaaS database?
  phrasing_ops: 8
  slug: delphix-paastimeflows-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The PasswordVaults API from Delphix — 3 operation(s) for passwordvaults.
  name: Delphix PasswordVaults API
  phrasing_intents:
  - id: get_password_vaults
    intent: List password vaults
    question: Which password vaults exist in my Delphix environment?
  - id: search_password_vaults
    intent: Search password vaults
    question: How do I find password vaults matching a filter?
  - id: get_password_vault_by_id
    intent: Get a password vault
    question: What are the details of one password vault?
  phrasing_ops: 3
  slug: delphix-passwordvaults-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Replication API from Delphix — 8 operation(s) for replication.
  name: Delphix Replication API
  phrasing_intents:
  - id: get_replication_profiles
    intent: List replication profiles
    question: Which replication profiles are configured on my Delphix engines?
  - id: create_replication_profile
    intent: Create a replication profile
    question: How do I set up replication from one engine to another?
  - id: search_replication_profiles
    intent: Search replication profiles
    question: Can I find replication profiles by a filter expression?
  - id: execute_replication_profile
    intent: Run a replication profile
    question: How do I kick off a replication run with a profile?
  - id: get_replication_profile_by_id
    intent: Get a replication profile
    question: What replication mode and schedule does a given profile use?
  - id: delete_replication_profile
    intent: Delete a replication profile
    question: How do I remove a replication profile?
  - id: update_replication_profile
    intent: Update a replication profile
    question: Can I change the schedule of an existing replication profile?
  - id: create_replication_profile_tags
    intent: Tag a replication profile
    question: How do I tag a replication profile for cost tracking?
  phrasing_ops: 12
  slug: delphix-replication-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Reporting API from Delphix — 19 operation(s) for reporting.
  name: Delphix Reporting API
  phrasing_intents:
  - id: get_masking_execution_metrics_report
    intent: Get the masking execution metrics report
    question: What masking executions ran last month?
  - id: search_masking_execution_metrics_report
    intent: Search the masking execution metrics report
    question: Which masking executions failed last week?
  - id: generate_execution_pdf_report
    intent: Generate a PDF report for a masking execution
    question: Can I generate a PDF report for a masking execution?
  - id: download_execution_pdf_report
    intent: Download a masking execution's PDF report
    question: Can I download the PDF report for a masking execution?
  - id: get_engine_global_object_state_report
    intent: Get the masking engine object state report
    question: What is the global state of every object on my masking engines?
  - id: search_engine_global_object_state_report
    intent: Search the masking engine object state report
    question: Which masking objects are in a stale state?
  - id: get_data_risk_report
    intent: Get the data risk report
    question: What data risk report is available?
  - id: search_data_risk_report
    intent: Search the data risk report
    question: Which data risk records match a filter?
  phrasing_ops: 19
  slug: delphix-reporting-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The RuleSets API from Delphix — 14 operation(s) for rulesets.
  name: Delphix RuleSets API
  phrasing_intents:
  - id: create_rule_set
    intent: Create a data classification rule set
    question: How do I create a rule set that classifies data for a specific connector?
  - id: get_rule_sets
    intent: List data classification rule sets
    question: Which data classification rule sets are configured in Delphix Data Classification Tool?
  - id: search_rule_sets
    intent: Search data classification rule sets
    question: Can I find rule sets that match a filter expression?
  - id: get_rule_set_by_id
    intent: Get a data classification rule set
    question: What are the settings of one rule set?
  - id: update_rule_set
    intent: Update a data classification rule set
    question: Can I rename an existing rule set?
  - id: delete_rule_set
    intent: Delete a data classification rule set
    question: How do I delete a rule set I no longer use?
  - id: refresh_rule_set
    intent: Refresh a data classification rule set
    question: How do I reload a rule set's metadata from the source?
  - id: bulk_table_delta_update_rule_set
    intent: Add, update or remove tables in a rule set
    question: Can I add new tables to a rule set in one request?
  phrasing_ops: 19
  slug: delphix-rulesets-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Snapshots API from Delphix — 14 operation(s) for snapshots.
  name: Delphix Snapshots API
  phrasing_intents:
  - id: get_snapshots
    intent: List snapshots
    question: What snapshots exist in my Delphix environment?
  - id: get_snapshot_by_id
    intent: Get a snapshot
    question: How do I look up one snapshot by its ID?
  - id: update_snapshot
    intent: Set a snapshot's expiration
    question: How do I make a snapshot expire automatically?
  - id: delete_snapshot
    intent: Delete a snapshot (legacy)
    question: Can I delete a snapshot through the legacy DELETE endpoint?
  - id: delete_snapshot_by_id
    intent: Delete a snapshot with dependencies
    question: Can I delete a snapshot and everything it depends on?
  - id: unset_snapshot_retention
    intent: Remove a snapshot's expiration
    question: How do I stop a snapshot from expiring and keep it forever?
  - id: create_snapshot_tags
    intent: Tag a snapshot
    question: How do I tag a snapshot with a key and value?
  - id: get_snapshot_tags
    intent: List a snapshot's tags
    question: What tags are attached to a snapshot?
  phrasing_ops: 17
  slug: delphix-snapshots-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Sources API from Delphix — 18 operation(s) for sources.
  name: Delphix Sources API
  phrasing_intents:
  - id: get_sources
    intent: List all data sources
    question: Which databases and app data sources are registered in Delphix?
  - id: create_oracle_source
    intent: Create an Oracle source
    question: How do I register an Oracle database as a source?
  - id: update_oracle_source_by_id
    intent: Update an Oracle source
    question: Can I change the JDBC connection strings on an existing Oracle source?
  - id: verify_source_jdbc_connection_string
    intent: Test a source's JDBC connection
    question: Can I test a database connection string against a source before creating it?
  - id: create_postgres_source
    intent: Create a PostgreSQL source
    question: How do I add a PostgreSQL database as a source?
  - id: create_app_data_source
    intent: Create an application data source
    question: How do I register an application data source like a file path or API endpoint?
  - id: update_appdata_source_by_id
    intent: Update an application data source
    question: Can I change the path or parameters of an existing AppData source?
  - id: update_postgres_source_by_id
    intent: Update a PostgreSQL source
    question: Can I rename an existing PostgreSQL source?
  phrasing_ops: 20
  slug: delphix-sources-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The StagingCdbs API from Delphix — 9 operation(s) for stagingcdbs.
  name: Delphix StagingCdbs API
  phrasing_intents:
  - id: get_staging_cdbs
    intent: List staging CDBs
    question: Which staging CDBs exist in my Delphix environment?
  - id: search_staging_cdbs
    intent: Search staging CDBs
    question: How do I find a staging CDB by a filter expression?
  - id: get_staging_cdb_by_id
    intent: Get a staging CDB
    question: What are the details of one staging CDB?
  - id: update_staging_cdb
    intent: Update a staging CDB
    question: How do I change the Oracle services a staging CDB uses?
  - id: delete_staging_cdb
    intent: Delete a staging CDB
    question: How do I delete a staging CDB?
  - id: get_staging_cdb_tags
    intent: Get tags on a staging CDB
    question: What tags are attached to a staging CDB?
  - id: create_staging_cdb_tags
    intent: Tag a staging CDB
    question: How do I add tags to a staging CDB?
  - id: delete_staging_cdb_tags
    intent: Untag a staging CDB
    question: How do I remove a tag from a staging CDB?
  phrasing_ops: 11
  slug: delphix-stagingcdbs-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The StagingSources API from Delphix — 6 operation(s) for stagingsources.
  name: Delphix StagingSources API
  phrasing_intents:
  - id: get_staging_sources
    intent: List staging sources
    question: Which staging sources are configured in Delphix?
  - id: search_staging_sources
    intent: Search staging sources
    question: How do I find staging sources matching a filter?
  - id: get_staging_source_by_id
    intent: Get a staging source
    question: What are the details of one staging source?
  - id: update_staging_source_by_id
    intent: Update a staging source's JDBC connections
    question: How do I change the JDBC connection strings on a staging source?
  - id: create_staging_source_tags
    intent: Tag a staging source
    question: How do I add tags to a staging source?
  - id: get_staging_source_tags
    intent: Get tags on a staging source
    question: What tags are applied to a staging source?
  - id: delete_staging_source_tags
    intent: Untag a staging source
    question: How do I remove tags from a staging source?
  phrasing_ops: 7
  slug: delphix-stagingsources-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The StorageUsage API from Delphix — 2 operation(s) for storageusage.
  name: Delphix StorageUsage API
  phrasing_intents:
  - id: get_historical_storage_summary_aggregate
    intent: Get aggregated historical storage usage
    question: What is the total historical storage usage across all engines?
  - id: get_historical_storage_summary_by_engine
    intent: Get historical storage usage by engine
    question: How has storage usage trended per engine over time?
  phrasing_ops: 2
  slug: delphix-storageusage-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Timeflows API from Delphix — 8 operation(s) for timeflows.
  name: Delphix Timeflows API
  phrasing_intents:
  - id: get_timeflows
    intent: List timeflows
    question: Which timeflows exist in my Delphix environment?
  - id: get_timeflow_by_id
    intent: Get a timeflow
    question: What are the details of one timeflow?
  - id: update_timeflow
    intent: Rename a timeflow
    question: Can I rename a timeflow?
  - id: delete_timeflow
    intent: Delete a timeflow
    question: How do I delete a timeflow?
  - id: get_timeflow_snapshot_day_range
    intent: Count snapshots per day for a timeflow
    question: How many snapshots does a timeflow have each day?
  - id: create_timeflow_tags
    intent: Add tags to a timeflow
    question: How do I tag a timeflow with key-value pairs?
  - id: get_timeflow_tags
    intent: Get tags on a timeflow
    question: What tags are set on a timeflow?
  - id: delete_timeflow_tags
    intent: Remove tags from a timeflow
    question: How do I remove a tag from a timeflow?
  phrasing_ops: 11
  slug: delphix-timeflows-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Toolkits API from Delphix — 8 operation(s) for toolkits.
  name: Delphix Toolkits API
  phrasing_intents:
  - id: get_toolkits
    intent: List all data toolkit definitions
    question: Which data toolkit definitions are available to upload?
  - id: search_toolkits
    intent: Search data toolkit definitions
    question: How do I find a toolkit definition by name?
  - id: get_toolkit_by_id
    intent: Get a data toolkit definition
    question: What is the definition of a specific toolkit?
  - id: delete_toolkit_by_id
    intent: Delete a data toolkit definition
    question: How do I remove a toolkit definition I no longer need?
  - id: create_toolkit_tags
    intent: Add tags to a data toolkit
    question: How do I tag a toolkit definition?
  - id: get_toolkit_tags
    intent: List tags on a data toolkit
    question: Which tags are set on a toolkit?
  - id: delete_toolkit_tags
    intent: Remove tags from a data toolkit
    question: How do I remove a tag from a toolkit?
  - id: upload_toolkit
    intent: Upload a toolkit to an engine
    question: How do I upload a toolkit file so engines can use it?
  phrasing_ops: 10
  slug: delphix-toolkits-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The VCDBs API from Delphix — 14 operation(s) for vcdbs.
  name: Delphix VCDBs API
  phrasing_intents:
  - id: get_vcdbs
    intent: List virtual CDBs
    question: Which Oracle vCDBs exist in my Delphix environment?
  - id: search_vcdbs
    intent: Search virtual CDBs
    question: How do I find a vCDB by a filter expression?
  - id: get_vcdb_by_id
    intent: Get a virtual CDB
    question: What are the details of one vCDB?
  - id: update_vcdb
    intent: Update a vCDB's JDBC connection strings
    question: How do I change the JDBC connection strings on a vCDB?
  - id: create_vcdb_tags
    intent: Tag a vCDB
    question: How do I add a tag to a vCDB?
  - id: get_tags_vcdb
    intent: Get tags on a vCDB
    question: What tags are applied to a vCDB?
  - id: delete_vcdb_tags
    intent: Untag a vCDB
    question: How do I remove a tag from a vCDB?
  - id: enable_vcdb
    intent: Enable a vCDB
    question: How do I enable a disabled vCDB?
  phrasing_ops: 16
  slug: delphix-vcdbs-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The VDBGroups API from Delphix — 21 operation(s) for vdbgroups.
  name: Delphix VDBGroups API
  phrasing_intents:
  - id: get_vdb_groups
    intent: List VDB groups
    question: Which virtual database groups exist in my Delphix environment?
  - id: create_vdb_group
    intent: Create a VDB group
    question: How do I group several virtual databases into one VDB group?
  - id: provision_vdb_group_from_bookmark
    intent: Provision a VDB group from a bookmark
    question: Can I create a new VDB group by provisioning it from an existing bookmark?
  - id: search_vdb_groups
    intent: Search VDB groups
    question: Can I search VDB groups with a filter expression?
  - id: get_vdb_group
    intent: Get a VDB group
    question: What are the details of one VDB group?
  - id: update_vdb_group_by_id
    intent: Update a VDB group
    question: Can I rename an existing VDB group?
  - id: delete_vdb_group
    intent: Delete a VDB group
    question: How do I delete a VDB group?
  - id: get_vdb_group_vdbs_latest_snapshots
    intent: Get the latest snapshots of a VDB group
    question: What is the most recent snapshot of each VDB in a VDB group?
  phrasing_ops: 25
  slug: delphix-vdbgroups-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The VDBs API from Delphix — 54 operation(s) for vdbs.
  name: Delphix VDBs API
  phrasing_intents:
  - id: get_vdbs
    intent: List all virtual databases
    question: Which virtual databases (VDBs) do I have in Delphix?
  - id: empty_recycle_bin
    intent: Empty the VDB recycle bin
    question: How do I permanently remove every VDB I deleted from the recycle bin?
  - id: search_vdbs
    intent: Search virtual databases
    question: How do I find VDBs by name or other attributes?
  - id: get_vdb_by_id
    intent: Get a virtual database
    question: How do I look up one VDB by its ID?
  - id: update_vdb_by_id
    intent: Update a virtual database
    question: How do I rename a VDB or change its description?
  - id: get_vdb_snapshots
    intent: List snapshots of a VDB
    question: What snapshots exist for a particular virtual database?
  - id: snapshot_vdb
    intent: Take a snapshot of a VDB
    question: How do I capture a point-in-time snapshot of a virtual database?
  - id: get_bookmarks_by_vdb
    intent: List bookmarks for a VDB
    question: Which bookmarks can I restore a VDB to?
  phrasing_ops: 57
  slug: delphix-vdbs-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The VirtualizationActions API from Delphix — 2 operation(s) for virtualizationactions.
  name: Delphix VirtualizationActions API
  phrasing_intents:
  - id: get_virtualization_action_history
    intent: List virtualization actions
    question: What virtualization actions have been run on my engines?
  - id: search_virtualization_action_history
    intent: Search virtualization actions
    question: Can I filter virtualization actions by a condition?
  phrasing_ops: 2
  slug: delphix-virtualizationactions-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The VirtualizationAlerts API from Delphix — 2 operation(s) for virtualizationalerts.
  name: Delphix VirtualizationAlerts API
  phrasing_intents:
  - id: get_virtualization_alerts_history
    intent: List virtualization alerts
    question: What virtualization alerts have been raised?
  - id: search_virtualization_alerts_history
    intent: Search virtualization alerts
    question: Can I filter virtualization alerts by a condition?
  phrasing_ops: 2
  slug: delphix-virtualizationalerts-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The VirtualizationFaults API from Delphix — 5 operation(s) for virtualizationfaults.
  name: Delphix VirtualizationFaults API
  phrasing_intents:
  - id: get_virtualization_faults_history
    intent: List virtualization faults
    question: What virtualization faults have been recorded?
  - id: search_virtualization_faults_history
    intent: Search virtualization faults
    question: Can I filter virtualization faults by expression?
  - id: resolve_or_ignore_virtualization_faults
    intent: Resolve or ignore virtualization faults
    question: Can I ignore virtualization faults so they don't trigger again?
  - id: resolve_all_virtualization_faults
    intent: Resolve all faults on an engine
    question: Can I clear every active virtualization fault on an engine?
  - id: resolve_virtualization_fault
    intent: Resolve one virtualization fault
    question: How do I mark a single virtualization fault as resolved?
  phrasing_ops: 5
  slug: delphix-virtualizationfaults-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The VirtualizationJobs API from Delphix — 2 operation(s) for virtualizationjobs.
  name: Delphix VirtualizationJobs API
  phrasing_intents:
  - id: get_virtualization_job_history
    intent: List virtualization jobs
    question: Which virtualization jobs have run on my data sources?
  - id: search_virtualization_job_history
    intent: Search virtualization jobs
    question: Can I search virtualization jobs with a filter expression?
  phrasing_ops: 2
  slug: delphix-virtualizationjobs-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The VirtualizationPolicies API from Delphix — 9 operation(s) for virtualizationpolicies.
  name: Delphix VirtualizationPolicies API
  phrasing_intents:
  - id: list_virtualization_policies
    intent: List virtualization policies
    question: What virtualization policies are configured for my Delphix environment?
  - id: create_virtualization_policy
    intent: Create a virtualization policy
    question: How do I create a retention policy that keeps daily snapshots for a set time?
  - id: search_virtualization_policies
    intent: Search virtualization policies
    question: Which virtualization policies match a filter expression?
  - id: search_virtualization_policy_targets
    intent: Search objects a virtualization policy can target
    question: What objects can a virtualization policy be applied to?
  - id: get_virtualization_policy_by_id
    intent: Get a virtualization policy
    question: How do I look up one virtualization policy by ID?
  - id: delete_virtualization_policy
    intent: Delete a virtualization policy
    question: How do I delete a virtualization policy?
  - id: update_virtualization_policy
    intent: Update a virtualization policy
    question: How do I change the retention settings of an existing policy?
  - id: convert_virtualization_policy
    intent: Convert a policy to a DCT-managed policy
    question: How do I convert an existing policy into a DCT-managed policy?
  phrasing_ops: 13
  slug: delphix-virtualizationpolicies-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Cloud Accounts API from Delphix — 7 operation(s) for cloud accounts.
  name: Delphix Cloud Accounts API
  phrasing_intents:
  - id: get_cloud_accounts
    intent: List cloud accounts
    question: Which cloud accounts are configured in my Delphix Cloud Tenant?
  - id: create_cloud_account
    intent: Create a cloud account
    question: How do I add a new cloud account for a PaaS region?
  - id: update_cloud_account
    intent: Update a cloud account
    question: Can I change the region or parameters of an existing cloud account?
  - id: get_cloud_account_metadata
    intent: Get metadata for a cloud account
    question: What metadata is available for a cloud account?
  - id: create_cloud_account_tags
    intent: Add tags to a cloud account
    question: How do I tag a cloud account?
  - id: get_cloud_account_tags
    intent: Get tags on a cloud account
    question: Which tags are applied to a cloud account?
  - id: delete_cloud_account_tags
    intent: Remove tags from a cloud account
    question: How do I remove a tag from a cloud account?
  - id: search_cloud_accounts
    intent: Search cloud accounts
    question: Can I find cloud accounts matching a filter expression?
  phrasing_ops: 9
  slug: delphix-cloud-accounts-api
- baseURL: https://help-api.delphix.com/dct/v3
  baseurl_source: declared
  description: The Data Classes API from Delphix — 8 operation(s) for data classes.
  name: Delphix Data Classes API
  phrasing_intents:
  - id: get_data_classes
    intent: List data classes
    question: What data classes are defined in Delphix Data Classes?
  - id: create_data_class
    intent: Create a data class
    question: How do I define a new data class with a default masking algorithm?
  - id: search_data_classes
    intent: Search data classes
    question: Which data classes match a filter expression?
  - id: get_data_class_by_id
    intent: Get a data class
    question: How do I look up one data class by its ID?
  - id: update_data_class
    intent: Update a data class
    question: How do I rename an existing data class?
  - id: delete_data_class
    intent: Delete a data class
    question: How do I delete a data class?
  - id: get_data_class_algorithms
    intent: List algorithms available to a data class
    question: Which masking algorithms can be used on a data class?
  - id: add_data_class_algorithms
    intent: Add algorithms to a data class
    question: How do I add new algorithms to a data class?
  phrasing_ops: 13
  slug: delphix-data-classes-api
artifact_total: 127
collections:
- collection_type: open
  name: Delphix DCT Algorithms API
  slug: open-delphix-algorithms-api
- collection_type: open
  name: Delphix DCT Algorithms Bookmarks API
  slug: open-delphix-bookmarks-api
- collection_type: open
  name: Delphix DCT Algorithms CDB DSources API
  slug: open-delphix-cdb-dsources-api
- collection_type: open
  name: Delphix DCT Algorithms CDBs API
  slug: open-delphix-cdbs-api
- collection_type: open
  name: Delphix DCT Algorithms Classifiers API
  slug: open-delphix-classifiers-api
- collection_type: open
  name: Delphix DCT Algorithms CloudAccounts API
  slug: open-delphix-cloudaccounts-api
- collection_type: open
  name: Delphix DCT Algorithms ComplianceJobCollections API
  slug: open-delphix-compliancejobcollections-api
- collection_type: open
  name: Delphix DCT Algorithms ComplianceJobs API
  slug: open-delphix-compliancejobs-api
- collection_type: open
  name: Delphix DCT Algorithms ComplianceNodes API
  slug: open-delphix-compliancenodes-api
- collection_type: open
  name: Delphix DCT Algorithms Connectivity API
  slug: open-delphix-connectivity-api
- collection_type: open
  name: Delphix DCT Algorithms Connectors API
  slug: open-delphix-connectors-api
- collection_type: open
  name: Delphix DCT Algorithms DatabaseTemplates API
  slug: open-delphix-databasetemplates-api
- collection_type: open
  name: Delphix DCT Algorithms DataClasses API
  slug: open-delphix-dataclasses-api
- collection_type: open
  name: Delphix DCT Algorithms DataLayouts API
  slug: open-delphix-datalayouts-api
- collection_type: open
  name: Delphix DCT Algorithms DiscoveryExpressions API
  slug: open-delphix-discoveryexpressions-api
- collection_type: open
  name: Delphix DCT Algorithms DiscoveryPolicies API
  slug: open-delphix-discoverypolicies-api
- collection_type: open
  name: Delphix DCT Algorithms DSources API
  slug: open-delphix-dsources-api
- collection_type: open
  name: Delphix DCT Algorithms Environments API
  slug: open-delphix-environments-api
- collection_type: open
  name: Delphix DCT Algorithms Executions API
  slug: open-delphix-executions-api
- collection_type: open
  name: Delphix DCT Algorithms File Mapping API
  slug: open-delphix-file-mapping-api
- collection_type: open
  name: Delphix DCT Algorithms Groups API
  slug: open-delphix-groups-api
- collection_type: open
  name: Delphix DCT Algorithms HeldSpace API
  slug: open-delphix-heldspace-api
- collection_type: open
  name: Delphix DCT Algorithms HookTemplates API
  slug: open-delphix-hooktemplates-api
- collection_type: open
  name: Delphix DCT Algorithms HyperscaleInstance API
  slug: open-delphix-hyperscaleinstance-api
- collection_type: open
  name: Delphix DCT Algorithms HyperscaleObjects API
  slug: open-delphix-hyperscaleobjects-api
- collection_type: open
  name: Delphix DCT Algorithms JobCollectionExecutions API
  slug: open-delphix-jobcollectionexecutions-api
- collection_type: open
  name: Delphix DCT Algorithms JobOrchestrators API
  slug: open-delphix-joborchestrators-api
- collection_type: open
  name: Delphix DCT Algorithms KerberosConfig API
  slug: open-delphix-kerberosconfig-api
- collection_type: open
  name: Delphix DCT Algorithms Management API
  slug: open-delphix-management-api
- collection_type: open
  name: Delphix DCT Algorithms MaskingEnvironments API
  slug: open-delphix-maskingenvironments-api
- collection_type: open
  name: Delphix DCT Algorithms MaskingFiles API
  slug: open-delphix-maskingfiles-api
- collection_type: open
  name: Delphix DCT Algorithms MaskingJobs API
  slug: open-delphix-maskingjobs-api
- collection_type: open
  name: Delphix DCT Algorithms MaskingPlugins API
  slug: open-delphix-maskingplugins-api
- collection_type: open
  name: Delphix DCT Algorithms MigrationJobs API
  slug: open-delphix-migrationjobs-api
- collection_type: open
  name: Delphix DCT Algorithms Namespace API
  slug: open-delphix-namespace-api
- collection_type: open
  name: Delphix DCT Algorithms Network Performance Tool API
  slug: open-delphix-network-performance-tool-api
- collection_type: open
  name: Delphix DCT Algorithms PaaSDatabases API
  slug: open-delphix-paasdatabases-api
- collection_type: open
  name: Delphix DCT Algorithms PaaSInstances API
  slug: open-delphix-paasinstances-api
- collection_type: open
  name: Delphix DCT Algorithms PaaSPlugins API
  slug: open-delphix-paasplugins-api
- collection_type: open
  name: Delphix DCT Algorithms PaaSSnapshots API
  slug: open-delphix-paassnapshots-api
- collection_type: open
  name: Delphix DCT Algorithms PaaSTimeflows API
  slug: open-delphix-paastimeflows-api
- collection_type: open
  name: Delphix DCT Algorithms PasswordVaults API
  slug: open-delphix-passwordvaults-api
- collection_type: open
  name: Delphix DCT Algorithms Replication API
  slug: open-delphix-replication-api
- collection_type: open
  name: Delphix DCT Algorithms Reporting API
  slug: open-delphix-reporting-api
- collection_type: open
  name: Delphix DCT Algorithms RuleSets API
  slug: open-delphix-rulesets-api
- collection_type: open
  name: Delphix DCT Algorithms Snapshots API
  slug: open-delphix-snapshots-api
- collection_type: open
  name: Delphix DCT Algorithms Sources API
  slug: open-delphix-sources-api
- collection_type: open
  name: Delphix DCT Algorithms StagingCdbs API
  slug: open-delphix-stagingcdbs-api
- collection_type: open
  name: Delphix DCT Algorithms StagingSources API
  slug: open-delphix-stagingsources-api
- collection_type: open
  name: Delphix DCT Algorithms StorageUsage API
  slug: open-delphix-storageusage-api
- collection_type: open
  name: Delphix DCT Algorithms Timeflows API
  slug: open-delphix-timeflows-api
- collection_type: open
  name: Delphix DCT Algorithms Toolkits API
  slug: open-delphix-toolkits-api
- collection_type: open
  name: Delphix DCT Algorithms VCDBs API
  slug: open-delphix-vcdbs-api
- collection_type: open
  name: Delphix DCT Algorithms VDBGroups API
  slug: open-delphix-vdbgroups-api
- collection_type: open
  name: Delphix DCT Algorithms VDBs API
  slug: open-delphix-vdbs-api
- collection_type: open
  name: Delphix DCT Algorithms VirtualizationActions API
  slug: open-delphix-virtualizationactions-api
- collection_type: open
  name: Delphix DCT Algorithms VirtualizationAlerts API
  slug: open-delphix-virtualizationalerts-api
- collection_type: open
  name: Delphix DCT Algorithms VirtualizationFaults API
  slug: open-delphix-virtualizationfaults-api
- collection_type: open
  name: Delphix DCT Algorithms VirtualizationJobs API
  slug: open-delphix-virtualizationjobs-api
- collection_type: open
  name: Delphix DCT Algorithms VirtualizationPolicies API
  slug: open-delphix-virtualizationpolicies-api
common:
- group: other
  href: https://artifacts.apis.io/delphix/capabilities/delphix-capability-edges.yml
  title: Delphix Business Capability Map
  type: CapabilityMap
  url: capabilities/delphix-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.perforce.com/rss.xml
- group: other
  href: https://artifacts.apis.io/delphix/overlays/delphix-continuous-compliance-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/delphix-continuous-compliance-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/delphix/security/delphix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delphix-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/delphix/agentic-access/delphix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/delphix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/delphix/authentication/delphix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/delphix-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.perforce.com/products/delphix
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help-api.delphix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.delphix.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dct.delphix.com/docs/latest/api-references
- group: start
  title: ''
  type: GettingStarted
  url: https://dct.delphix.com/docs/latest/getting-started
- group: operate
  title: ''
  type: Support
  url: https://portal.perforce.com/s/
- group: company
  title: ''
  type: Blog
  url: https://www.perforce.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/delphix
- group: start
  title: ''
  type: Login
  url: https://portal.perforce.com/s/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.perforce.com/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.perforce.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.perforce.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.perforce.com/company/security-compliance-policies
- group: operate
  title: ''
  type: StatusPage
  url: https://status.delphix.com
- group: agent
  href: https://artifacts.apis.io/delphix/mcp/delphix-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/delphix-mcp.yml
- group: build
  href: https://artifacts.apis.io/delphix/packages/delphix-packages.yml
  title: ''
  type: Packages
  url: packages/delphix-packages.yml
- group: build
  href: https://artifacts.apis.io/delphix/packages/delphix-packages.yml
  title: ''
  type: SDKs
  url: packages/delphix-packages.yml
- group: build
  href: https://artifacts.apis.io/delphix/cli/delphix-cli.yml
  title: ''
  type: CLI
  url: cli/delphix-cli.yml
- group: agent
  href: https://artifacts.apis.io/delphix/llms/delphix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/delphix-llms.txt
- group: design
  href: https://artifacts.apis.io/delphix/conventions/delphix-conventions.yml
  title: ''
  type: Conventions
  url: conventions/delphix-conventions.yml
- group: design
  href: https://artifacts.apis.io/delphix/errors/delphix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/delphix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/delphix/lifecycle/delphix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/delphix-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://dct.delphix.com/docs/latest/api-references
- group: design
  href: https://artifacts.apis.io/delphix/conformance/delphix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/delphix-conformance.yml
- group: operate
  href: https://artifacts.apis.io/delphix/changelog/delphix-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/delphix-changelog.yml
- group: design
  href: https://artifacts.apis.io/delphix/data-model/delphix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/delphix-data-model.yml
- group: agent
  href: https://artifacts.apis.io/delphix/well-known/delphix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/delphix-well-known.yml
- group: agent
  href: https://artifacts.apis.io/delphix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/delphix/skills/delphix-provision-vdb.md
  title: ''
  type: AgentSkill
  url: skills/delphix-provision-vdb.md
- group: agent
  href: https://artifacts.apis.io/delphix/skills/delphix-run-masking-job.md
  title: ''
  type: AgentSkill
  url: skills/delphix-run-masking-job.md
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.perforce.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/perforce
created: '2026-07-17'
description: 'Delphix, now part of Perforce Software, is a DevOps data platform for test data management, data virtualization, and data compliance. Its core products are Continuous Data (fast, space-efficient virtual database provisioning, refresh, bookmarking, and time-travel across Oracle, SQL Server, SAP ASE, PostgreSQL, and AppData sources) and Continuous Compliance (automated data masking and synthetic data generation to protect sensitive information in non-production environments). Delphix is API-first: every function is available through the Data Control Tower (DCT) REST API, the dct-toolkit CLI, the delphixpy Python bindings, and an official Model Context Protocol (MCP) server, so teams can embed compliant data delivery into CI/CD, DevOps, and AI model-training pipelines.'
image: https://www.perforce.com/sites/default/files/image/2024-02/logo-delphix-perforce.png
layout: provider
mcp_servers:
- description: 'Official Delphix DCT MCP Server. Exposes the Data Control Tower (DCT) API to AI assistants and MCP clients for test data management: provisioning virtual databases, managing environments, engines, com'
  name: Delphix MCP Server
  slug: dct-mcp-server
modified: '2026-10-06'
name: Delphix
nav: Providers
network: true
overview: 'Delphix publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 60 APIs, including Algorithms API, Bookmarks API, CDB DSources API, and 57 more. Tagged areas include Company, Data Management, Test Data Management, Data Virtualization, and Data Masking.


  The Delphix catalog on APIs.io includes 1 Spectral governance ruleset.


  Delphix''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, CLI, and 31 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Delphix API Rules
  rule_count: 52
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 9
  slug: delphix-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.02
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 48.0
    developer_ergonomics: 73.8
    discoverability: 71.7
    operational_transparency: 38.1
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 60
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
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/delphix/delphix-2026-07-25T211658.png
security:
- kind: authentication
  name: Delphix Authentication
  slug: delphix-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Delphix Domain Security
  slug: delphix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Provision a virtual database (VDB) with Delphix DCT
  slug: delphix-provision-vdb
  url: https://artifacts.apis.io/delphix/skills/delphix-provision-vdb.md
- name: Mask sensitive data with a Delphix Continuous Compliance job
  slug: delphix-run-masking-job
  url: https://artifacts.apis.io/delphix/skills/delphix-run-masking-job.md
slug: delphix
tags:
- Company
- Data Management
- Test Data Management
- Data Virtualization
- Data Masking
- Data Compliance
- Database
- DevOps
- Synthetic Data
- Data Control Tower
website: https://www.perforce.com/products/delphix
---
