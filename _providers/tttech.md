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
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 116
  human_in_the_loop: 11
  name: TTTech Agentic Access
  operation_count: 228
  slug: tttech-agentic-access
  summary_line: 228 operations · 116 acting · 11 human-in-the-loop
api_count: 2
apis:
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  conformant_ops: 1
  description: The operations to manage authentication and authorization of MS users
  name: TTTech AUTH API
  phrasing_intents:
  - id: log_agents
    intent: Verify a log agent's access to logs
    question: Is there an internal endpoint that checks whether a log agent like Filebeat or Fluent Bit is authorized to read logs?
  - id: login
    intent: Log in a user and create a session
    question: How do I authenticate a user and create a session with their username and password?
  - id: logout
    intent: Log out the current user
    question: How do I invalidate the current user's session?
  - id: mfa_activate
    intent: Activate a user's multi-factor authentication
    question: How do I turn on multi-factor authentication for a user with an activation token?
  - id: mfa_generate
    intent: Generate an MFA secret and QR code URL
    question: How do I generate a multi-factor authentication secret and QR code for a user?
  - id: mfa_is_enabled
    intent: Check whether MFA is enabled globally
    question: Is multi-factor authentication enabled on this Management System instance?
  - id: mfa_reset
    intent: Reset a user's MFA secret
    question: How do I reset a user's multi-factor authentication secret with a reset token?
  - id: mfa_validate
    intent: Validate an MFA code and log in
    question: How do I validate a six-digit multi-factor authentication code and log the user in?
  phrasing_ops: 20
  slug: tttech-auth-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage node capabilities
  name: TTTech CAPABILITIES API
  phrasing_intents:
  - id: find_capability_by_name
    intent: Get a capability by name
    question: How do I look up a capability's details by its name?
  phrasing_ops: 1
  slug: tttech-capabilities-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The CODESYS PROCESS API from TTTech — 1 operation(s) for codesys process.
  name: TTTech CODESYS PROCESS API
  phrasing_intents:
  - id: restart_codesys
    intent: Restart the CODESYS application
    question: How do I restart the CODESYS application after activating the license?
  phrasing_ops: 1
  slug: tttech-codesys-process-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: Node configuration operations (onboarding, retrieving the Management system version, retrieving the node's secure ID, etc.)
  name: TTTech CONFIGURATION API
  phrasing_intents:
  - id: get_node_configuration
    intent: Get the node's current configuration
    question: What is the node currently configured to connect to?
  - id: set_node_configuration
    intent: Connect the node to a management system
    question: How do I onboard a node to a management system?
  - id: get_cloud_version
    intent: Get the management system version
    question: Which version of the management system is running?
  - id: get_node_secure_id
    intent: Get the node's secure ID
    question: What is the node's secure ID?
  - id: get_node_secure_id_deprecated
    intent: Get the node's secure ID (deprecated)
    question: Is the old secureId endpoint still supported?
  phrasing_ops: 5
  slug: tttech-configuration-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage node data exchange.
  name: TTTech DATA EXCHANGE API
  phrasing_intents:
  - id: get_cached_data
    intent: Read cached data for a node
    question: How do I get a node's cached data when the Cloud server has it?
  - id: get_node_data
    intent: Fetch node data from the Cloud server
    question: How do I read the workloads deployed on a node from the Cloud server?
  - id: set_node_data
    intent: Update node data and logging
    question: How do I push new data to a node and change its logging level?
  - id: keep_emitting_updates
    intent: Resume a node's data emission
    question: How do I get a node to resume sending updates after it stopped?
  - id: start_emitting_updates
    intent: Start a node emitting updates
    question: How do I begin a node sending updates for a data ID?
  phrasing_ops: 5
  slug: tttech-data-exchange-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The DATAPATH API from TTTech — 1 operation(s) for datapath.
  name: TTTech DATAPATH API
  phrasing_intents:
  - id: authenticate_data_path_user
    intent: Authenticate a Data Path user
    question: How do I authenticate a user for the Data Path API?
  phrasing_ops: 1
  slug: tttech-datapath-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage workload DNA configuration
  name: TTTech DNA API
  phrasing_intents:
  - id: dna_target_configuration
    intent: Get a node's DNA target configuration
    question: What configuration is set as the DNA target for a node?
  - id: apply_dna_configuration
    intent: Apply a DNA configuration file to a node
    question: How do I upload a configuration file to a node's DNA target?
  - id: dna_configuration_status
    intent: Check a node's DNA configuration status
    question: Is the DNA configuration on a node still in progress?
  - id: cancel_dna_configuration
    intent: Cancel DNA configuration in progress
    question: How do I stop DNA configuration that is still running on a node?
  - id: dna_current_configuration
    intent: Get a node's current configuration
    question: What configuration is currently running on a node?
  - id: re_apply_dna_configuration
    intent: Re-apply a node's target configuration
    question: How do I re-apply the target configuration I uploaded earlier?
  - id: get_dna_target_configuration
    intent: Get the target configuration for a node
    question: What target configuration is set for a node through the older API?
  - id: putApiDnaTarget
    intent: Apply a DNA configuration file to a node (legacy)
    question: How do I apply a configuration file to a node with the legacy API?
  phrasing_ops: 12
  slug: tttech-dna-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage docker compose file
  name: TTTech DOCKER COMPOSE FILE API
  phrasing_intents:
  - id: v3_process_docker_compose_file
    intent: Validate a Docker Compose file
    question: How do I check a Docker Compose file against the schema before uploading it?
  - id: v3_docker_compose_file_content
    intent: Get a Docker Compose file as text
    question: Can I read the raw content of a Docker Compose file for a workload version?
  phrasing_ops: 2
  slug: tttech-docker-compose-file-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The DOCKER_RESOURCES_IMAGES API from TTTech — 1 operation(s) for docker_resources_images.
  name: TTTech DOCKER RESOURCES IMAGES API
  phrasing_intents:
  - id: remove_unused_docker_images
    intent: Remove unused Docker images
    question: How do I clean up Docker images that no container is using?
  phrasing_ops: 1
  slug: tttech-docker-resources-images-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The DOCKER_RESOURCES_VOLUMES API from TTTech — 4 operation(s) for docker_resources_volumes.
  name: TTTech DOCKER RESOURCES VOLUMES API
  phrasing_intents:
  - id: list_volumes
    intent: List the node's Docker volumes
    question: Which Docker volumes exist on my node?
  - id: delete_volume
    intent: Delete an unused Docker volume
    question: How do I remove a Docker volume that no container uses?
  - id: import_data_to_volume
    intent: Import data into a Docker volume
    question: Can I load a zip archive of data into an existing Docker volume?
  - id: export_volume
    intent: Export a Docker volume
    question: How do I export a Docker volume to a file?
  phrasing_ops: 4
  slug: tttech-docker-resources-volumes-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage authentication and authorization of MQTT clients
  name: TTTech EMQX API
  phrasing_intents:
  - id: mqtt_auth
    intent: Authenticate an MQTT client
    question: How does EMQX verify the identity of an MQTT client when it connects?
  - id: mqtt_acl
    intent: Check an MQTT client's topic permissions
    question: Can I check whether an MQTT client is allowed to publish or subscribe to a topic?
  - id: mqtt_actions
    intent: Notify the management system of MQTT client events
    question: How does the MQTT broker notify the management system when a client subscribes to a topic?
  phrasing_ops: 3
  slug: tttech-emqx-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The INITIALIZATION API from TTTech — 1 operation(s) for initialization.
  name: TTTech INITIALIZATION API
  phrasing_intents:
  - id: set_configuration
    intent: Connect a node to the cloud
    question: How do I connect my node to the cloud platform?
  phrasing_ops: 1
  slug: tttech-initialization-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: Operations intended solely for testing, used to validate system behavior under invalid or edge-case data scenarios. Not for production use.
  name: TTTech INTERNAL TEST API
  phrasing_intents:
  - id: config_reload
    intent: Reload a configuration parameter
    question: How do I reload the password policy without restarting the nerve management system?
  - id: config_modify
    intent: Modify a configuration parameter
    question: How do I change the password policy in configuration.yaml without editing the file?
  - id: get_config
    intent: Read a configuration parameter
    question: What value is currently set for a configuration parameter in configuration.yaml?
  - id: publish_mqtt_message
    intent: Publish an MQTT message for testing
    question: Can I publish a custom MQTT message to a topic for test verification?
  phrasing_ops: 4
  slug: tttech-internal-test-api-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage labels
  name: TTTech LABEL API
  phrasing_intents:
  - id: create_label
    intent: Create a label to organize nodes and workloads
    question: How do I create a label to group my nodes and workloads?
  - id: delete_label
    intent: Delete a label
    question: How do I delete a label I no longer use?
  - id: get_label
    intent: Get a label's key and value
    question: What key and value does a specific label have?
  - id: update_label
    intent: Update a label's key and value
    question: Can I change the key or value of an existing label?
  - id: get_labels
    intent: List all labels
    question: What labels exist across my nodes and workloads?
  - id: get_label_group
    intent: List labels grouped by key
    question: Can I see all labels grouped by their key?
  phrasing_ops: 6
  slug: tttech-label-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  conformant_ops: 1
  description: The operations to manage LDAP users
  name: TTTech LDAP API
  phrasing_intents:
  - id: get_ldap_status
    intent: Check whether LDAP is connected
    question: Is LDAP currently connected to the Management System?
  - id: test_ldap_connection
    intent: Test a connection to an LDAP server
    question: Can I verify that my LDAP server settings are valid before saving them?
  - id: get_default_ldap
    intent: Get the default LDAP configuration
    question: Which LDAP configuration is set as the default?
  - id: get_ldap_config_details
    intent: List LDAP configurations and their filenames
    question: Which LDAP configurations exist and what filenames do they use?
  - id: create_ldap_connections
    intent: Create an LDAP connection
    question: How do I add a new LDAP connection for user and group sync?
  - id: ldap_groups
    intent: Set up LDAP group configuration
    question: How do I configure LDAP groups for a given LDAP server?
  - id: ldap_users
    intent: Set up LDAP user configuration
    question: How do I configure LDAP users for a given LDAP server?
  - id: activate_deactivate_ldap
    intent: Activate or deactivate an LDAP connection
    question: How do I turn an LDAP connection on or off?
  phrasing_ops: 10
  slug: tttech-ldap-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage Docker registry
  name: TTTech NERVE DOCKER REGISTRY API
  phrasing_intents:
  - id: nerve_registry_image_list
    intent: List images in the nerve registry
    question: Which images are available in the nerve registry?
  - id: nerve_registry_image_tags
    intent: List tags for an image
    question: What tags exist for a given image in the registry?
  - id: nerve_registry_notify
    intent: Receive Docker registry notifications
    question: How does the nerve registry send notifications to my service?
  - id: nerve_registry_auth
    intent: Get credentials for the Docker registry
    question: How do I get credentials to pull images from the nerve registry?
  - id: nerve_registry_image_list_with_status
    intent: Check image availability status
    question: Are the images I need available in the registry?
  - id: nerve_registry_delete_image_tag
    intent: Delete an image tag
    question: How do I remove an old tag from an image?
  phrasing_ops: 6
  slug: tttech-nerve-docker-registry-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  conformant_ops: 1
  description: The operations to manage Nerve updates
  name: TTTech NERVE UPDATE API
  phrasing_intents:
  - id: current_cloud_version
    intent: Get the current cloud version
    question: What version of the cloud is my Management System on?
  - id: incompatible_nodes
    intent: List nodes incompatible with a cloud version
    question: Which nodes are incompatible with the version I'm updating to?
  - id: local_node_update_versions
    intent: List node update versions
    question: Which node update versions are available?
  - id: node_update_details
    intent: Get details of a node update version
    question: What does a specific node update version include?
  - id: fetch_node_updates
    intent: Fetch node updates from the Software Center
    question: How do I pull the latest node updates from the Software Center?
  - id: fetch_available_versions
    intent: Fetch cloud update versions from the Software Center
    question: How do I get the latest cloud update versions from the Software Center?
  - id: available_cloud_update_versions
    intent: List cloud update versions for the current cloud
    question: What cloud updates are available for my current version?
  phrasing_ops: 7
  slug: tttech-nerve-update-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage nodes v1.
  name: TTTech NODE API
  phrasing_intents:
  - id: list_deployed_workloads
    intent: List devices deployed on a node
    question: Which devices are deployed on a particular Nerve node?
  - id: create_node
    intent: Create a node in the Nerve Management System
    question: How do I onboard a new node into the Nerve Management System?
  - id: get_node_by_serial_number
    intent: Get a node by serial number
    question: How do I look up a node's details from its serial number?
  - id: get_node
    intent: Get a node by its node ID
    question: How do I fetch a node's data using the node ID from the Management System?
  - id: delete_node
    intent: Delete a node by serial number
    question: How do I delete a node from the Nerve Management System?
  - id: reboot_node
    intent: Reboot a node
    question: How do I reboot a Nerve node?
  - id: get_nodes_filtered
    intent: List nodes filtered and sorted
    question: How do I list nodes sorted by name or firmware version?
  - id: get_nodes_for_deploy
    intent: Find nodes that can run a workload version
    question: Which nodes can run a particular workload version?
  phrasing_ops: 16
  slug: tttech-node-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage nodes v2.
  name: TTTech NODE V2 API
  phrasing_intents:
  - id: get_nerve_v2_node_logging_monitoring_serial_number
    intent: Get a node's logging and monitoring config
    question: What logging and monitoring settings are applied to my node?
  - id: put_nerve_node_logging_monitoring_serial_number
    intent: Set a node's logging and monitoring config
    question: How do I change the log level on a node?
  - id: import_rc_on_node
    intent: Import remote connections to a node
    question: How do I load remote connection details onto a node?
  - id: export_rc_on_node
    intent: Export a node's remote connections
    question: Can I download the remote connections of a node?
  - id: get_users_from_node
    intent: List users on a node
    question: Which user accounts exist on my node?
  - id: delete_users_from_node
    intent: Delete user accounts from a node
    question: How do I remove a user from a node?
  - id: remove_unused_docker_images
    intent: Remove unused Docker images from a node
    question: Can I clean up Docker images I'm not using on a node?
  - id: get_volume_list_from_node
    intent: List Docker volumes on a node
    question: What Docker volumes exist on my node?
  phrasing_ops: 15
  slug: tttech-node-v2-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage notifications.
  name: TTTech NOTIFICATION API
  phrasing_intents:
  - id: notification_before_login
    intent: Get the active notification before login
    question: What does the active notification say before I log in?
  - id: notification_after_login
    intent: Get the active notification after login
    question: What notification appears after I log in?
  - id: notification_list
    intent: List all notifications
    question: Which notifications are set up in the system?
  - id: create_notification
    intent: Create a new notification
    question: How do I add a new banner notification?
  - id: get_specific_notification
    intent: Get one notification
    question: What does a specific notification say?
  - id: delete_specific_notification
    intent: Delete a notification
    question: How do I remove a notification?
  - id: update_specific_notification
    intent: Update a notification
    question: How do I change the text of an existing notification?
  phrasing_ops: 7
  slug: tttech-notification-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The PROXY SETTINGS API from TTTech — 1 operation(s) for proxy settings.
  name: TTTech PROXY SETTINGS API
  phrasing_intents:
  - id: get_proxy_configuration
    intent: Get the system proxy settings
    question: What HTTP and HTTPS proxy settings are configured on this system?
  - id: set_proxy_configuration
    intent: Set the system proxy settings
    question: How do I configure the system to use an HTTP and HTTPS proxy?
  phrasing_ops: 2
  slug: tttech-proxy-settings-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage remote connections.
  name: TTTech REMOTE CONNECTIONS API
  phrasing_intents:
  - id: connect_remote_connections
    intent: Connect a remote screen or tunnel
    question: How do I establish a remote connection to a node's port?
  - id: get_list_of_active_remote_connections
    intent: List active remote connections
    question: Which remote connections are currently active?
  - id: terminate_remote_connections
    intent: Terminate active remote connections
    question: How do I close several active remote connections at once?
  - id: cancel_rc_approval
    intent: Cancel a pending remote connection approval
    question: How do I withdraw a remote connection request that is still pending approval?
  - id: guacamole_tab_status
    intent: Check a Guacamole tab's active state
    question: Is a Guacamole tab currently open?
  - id: get_active_rc
    intent: Get an active remote connection
    question: How do I fetch an active remote connection by its ID?
  - id: validate_remote_connection_file
    intent: Validate a remote connection YAML file
    question: How do I check a remote connection YAML file before importing it?
  - id: get_remote_connections_waiting_approval
    intent: List remote connection requests awaiting approval
    question: Which remote connection requests are still waiting for approval?
  phrasing_ops: 13
  slug: tttech-remote-connections-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The REPOSITORIES API from TTTech — 4 operation(s) for repositories.
  name: TTTech REPOSITORIES API
  phrasing_intents:
  - id: create_local_repository
    intent: Create a local repository
    question: How do I create a local repository for storing backups?
  - id: get_repository_list
    intent: List local repositories
    question: Which local repositories are configured on the node?
  - id: get_local_repository
    intent: Get a local repository
    question: What are the settings of one local repository?
  - id: update_local_repository
    intent: Update a local repository
    question: Can I change the settings of an existing local repository?
  - id: delete_local_repository
    intent: Delete a local repository
    question: How do I remove a local repository?
  - id: get_backup_repository_list
    intent: List VM backups on the local repository
    question: Which VM backups are stored on this node's repository?
  - id: mount_repository_to_nfs_server
    intent: Mount a local repository as NFS
    question: How do I mount a local repository as an NFS file system?
  phrasing_ops: 7
  slug: tttech-repositories-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage Service OS DNA configuration
  name: TTTech SERVICE OS DNA API
  phrasing_intents:
  - id: apply_service_os_dna_configuration
    intent: Apply a Service OS DNA configuration file to a node
    question: How do I upload a Service OS DNA configuration file to a node?
  - id: dna_service_os_target_configuration
    intent: Get a node's target Service OS DNA config
    question: What target Service OS DNA configuration is set on a node?
  - id: service_os_dna_configuration_status
    intent: Get a node's Service OS DNA configuration status
    question: Is the Service OS DNA configuration on a node still in progress?
  - id: cancel_service_os_dna_configuration
    intent: Cancel a Service OS DNA configuration in progress
    question: How do I stop a Service OS DNA configuration that is still running?
  - id: dna_service_os_current_configuration
    intent: Get a node's current Service OS DNA configuration
    question: What Service OS DNA configuration is actually running on a node?
  - id: re_apply_service_os_dna_configuration
    intent: Re-apply a node's target Service OS DNA configuration
    question: How do I re-apply a Service OS DNA configuration I already uploaded?
  phrasing_ops: 6
  slug: tttech-service-os-dna-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The SETUP NETWORK API from TTTech — 3 operation(s) for setup network.
  name: TTTech SETUP NETWORK API
  phrasing_intents:
  - id: get_network_configuration
    intent: Get the network interface setup
    question: What network interfaces are configured on my node?
  - id: get_network_update_status
    intent: Check the network update status
    question: Is a network configuration update in progress?
  - id: initiating_network_update
    intent: Apply a network interface update
    question: How do I push new network interface configurations to the node?
  phrasing_ops: 3
  slug: tttech-setup-network-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The SYSTEM API from TTTech — 7 operation(s) for system.
  name: TTTech SYSTEM API
  phrasing_intents:
  - id: get_system_status
    intent: Get CPU, memory and disk usage
    question: What is the current CPU, memory and disk usage of my node?
  - id: node_system_reboot
    intent: Reboot the node
    question: How do I reboot the node remotely?
  - id: get_system_info
    intent: List the node's capabilities
    question: Which capabilities does my node report?
  - id: get_network_state
    intent: Check the node's network state
    question: Is the node's network currently on or off?
  - id: set_network_state
    intent: Turn the node's network on or off
    question: How do I turn the node's network off?
  - id: node_offboarding
    intent: Remove the node from the management system
    question: How do I offboard a node from the management system?
  - id: download_audit_logs
    intent: Download audit logs as a zip
    question: Can I download the audit logs as a zip archive?
  - id: download_debug_logs
    intent: Download debug logs as a zip
    question: Can I download the debug logs as a zip archive?
  phrasing_ops: 8
  slug: tttech-system-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage usage reports
  name: TTTech USAGE REPORTS API
  phrasing_intents:
  - id: get_single_usage_report
    intent: Get a single month's usage report
    question: How do I get the usage report for one specific month and year?
  - id: get_usage_reports
    intent: List usage reports
    question: Which usage reports are available for my nerve nodes?
  - id: get_configuration
    intent: Get the usage reports configuration
    question: What is the current configuration of the usage reports feature?
  - id: update_configuration
    intent: Update the usage reports configuration
    question: How do I turn on notifications for usage reports?
  phrasing_ops: 4
  slug: tttech-usage-reports-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The USERS API from TTTech — 2 operation(s) for users.
  name: TTTech USERS API
  phrasing_intents:
  - id: get_users
    intent: List all users in the database
    question: Who are all the users in the database?
  - id: delete_user
    intent: Delete a user or all users
    question: How do I delete a single user from the database?
  - id: change_password
    intent: Change a user's password
    question: Can I change a user's password through the API?
  phrasing_ops: 3
  slug: tttech-users-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage workload files of specific versions v3
  name: TTTech WL VERSION FILE API
  phrasing_intents:
  - id: add_file_v3
    intent: Add a file to a workload version
    question: How do I add a new file to a workload version?
  - id: get_files_v3
    intent: List files in a workload version
    question: Which files are included in a particular version of my workload?
  - id: get_file_v3
    intent: Get a file in a workload version
    question: What are the details of one file in a workload version?
  - id: edit_file_v3
    intent: Edit a file in a workload version
    question: Can I change the source of a file already in a workload version?
  - id: delete_file_v3
    intent: Delete a file from a workload version
    question: How do I remove a file from a workload version?
  - id: cancel_file_v3
    intent: Cancel a file download
    question: How do I stop a single file download that's in progress?
  - id: cancel_all_files_v3
    intent: Cancel all file downloads in a version
    question: Can I cancel every file download in progress for a workload version at once?
  - id: define_all_files_v3
    intent: Define all files for a workload version
    question: How do I set up every file for a workload version in one call?
  phrasing_ops: 8
  slug: tttech-wl-version-file-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage specific versions of workloads v2
  name: TTTech WL VERSION V2 API
  phrasing_intents:
  - id: delete_workload_version
    intent: Delete a workload version
    question: How do I remove an old version of a workload?
  phrasing_ops: 1
  slug: tttech-wl-version-v2-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage specific versions of workloads v3
  name: TTTech WL VERSION V3 API
  phrasing_intents:
  - id: create_version_v3
    intent: Add a version to a workload
    question: How do I add a new version to a workload?
  - id: list_versions_v3
    intent: List versions of a workload
    question: Which versions of a workload are in the database?
  - id: delete_version_v3
    intent: Delete a workload version
    question: How do I delete an old version of a workload?
  - id: get_version_v3
    intent: Get a workload version's data
    question: What are the details of a specific version of a workload?
  - id: edit_version_v3
    intent: Update a workload version
    question: Can I change the name or selectors of an existing workload version?
  - id: init_export_version_v3
    intent: Start exporting a workload version to the registry
    question: How do I export a Docker workload version to the Management System Registry?
  - id: status_export_version_v3
    intent: Check a workload version export to the registry
    question: Has the registry export of my workload version finished?
  - id: get_specific_version_info_v3
    intent: Get unique identifying info for a workload version
    question: What uniquely identifies a workload version?
  phrasing_ops: 10
  slug: tttech-wl-version-v3-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage workloads v1.
  name: TTTech WORKLOAD API
  phrasing_intents:
  - id: managing_deployed_workload
    intent: Control a deployed workload's lifecycle
    question: How do I start or stop a deployed workload on a node?
  - id: delete_workload
    intent: Delete a deployed workload
    question: How do I delete a workload I no longer need?
  phrasing_ops: 2
  slug: tttech-workload-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The WORKLOAD CODESYS API from TTTech — 2 operation(s) for workload codesys.
  name: TTTech WORKLOAD CODESYS API
  phrasing_intents:
  - id: codesys_download
    intent: Download a CODESYS application as a zip
    question: How do I download the CODESYS application as a zip archive?
  - id: upload_codesys
    intent: Upload a CODESYS zip archive
    question: How do I upload a CODESYS zip archive for a workload?
  phrasing_ops: 2
  slug: tttech-workload-codesys-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage workload configurations
  name: TTTech WORKLOAD CONFIGURATION API
  phrasing_intents:
  - id: apply_docker_workload_configuration
    intent: Apply a configuration to a Docker workload
    question: How do I push a new config to a Docker workload on a node?
  phrasing_ops: 1
  slug: tttech-workload-configuration-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage workloads v2.
  name: TTTech WORKLOAD V2 API
  phrasing_intents:
  - id: create_workload_v2
    intent: Create a workload
    question: How do I register a new workload with its version?
  - id: update_workload_version_v2
    intent: Update a workload's version data
    question: Can I change the version data of an existing workload?
  - id: get_workloads_filtered
    intent: List workloads
    question: Which workloads exist in the Nerve Management System?
  - id: get_specific_workload
    intent: Get one workload by ID
    question: What are the details of a specific workload?
  - id: update_workload_general_data
    intent: Rename, disable or delete a workload
    question: How do I rename a workload or change its description?
  phrasing_ops: 5
  slug: tttech-workload-v2-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The operations to manage workloads v3.
  name: TTTech WORKLOAD V3 API
  phrasing_intents:
  - id: create_workload_v3
    intent: Create a workload
    question: How do I register a new Docker or VM workload?
  - id: get_workloads_filtered_v3
    intent: List workloads
    question: Which workloads are running on my nodes?
  - id: get_specific_workload_v3
    intent: Get a workload
    question: What type and status is a particular workload?
  - id: update_workload_general_data_v3
    intent: Rename or disable a workload
    question: How do I rename a workload or mark it disabled?
  - id: delete_workload_v3
    intent: Delete a workload
    question: How do I delete a workload from Nerve?
  phrasing_ops: 5
  slug: tttech-workload-v3-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The WORKLOADS API from TTTech — 6 operation(s) for workloads.
  name: TTTech WORKLOADS API
  phrasing_intents:
  - id: deploy_workload
    intent: Deploy a workload archive
    question: How do I deploy a Codesys workload archive to a device?
  - id: list_deployed_workloads
    intent: List installed workloads
    question: Which workloads are installed on my system?
  - id: deployed_workload_details
    intent: Get details of a deployed workload
    question: What details are available for a workload installed on a device?
  - id: control_workload
    intent: Start, stop or undeploy a workload
    question: How do I stop a Codesys workload on a device?
  - id: update_workload_resources
    intent: Change CPU and memory of a VM workload
    question: How do I give a VM workload more CPU or RAM?
  - id: apply_workload_configuration
    intent: Apply configuration to a Docker workload
    question: How do I apply a new configuration to a Docker workload?
  phrasing_ops: 6
  slug: tttech-workloads-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The WORKLOADS BACKUPS API from TTTech — 3 operation(s) for workloads backups.
  name: TTTech WORKLOADS BACKUPS API
  phrasing_intents:
  - id: get_vm_backups_history
    intent: List backups of a VM workload
    question: What backups exist for a VM workload?
  - id: create_vm_backup
    intent: Create a backup of a VM workload
    question: How do I back up a VM workload?
  - id: restart_vm_backup_creation
    intent: Restart a failed VM backup
    question: Can I restart a VM backup that failed?
  - id: deploy_vm_backups
    intent: Deploy a backup from the local repository
    question: How do I deploy a backup from the local repository?
  phrasing_ops: 4
  slug: tttech-workloads-backups-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The WORKLOADS COMPOSE API from TTTech — 2 operation(s) for workloads compose.
  name: TTTech WORKLOADS COMPOSE API
  phrasing_intents:
  - id: get_compose_services_details
    intent: Get docker-compose services of a device
    question: What image, ports and restart policy do the docker-compose services on my device have?
  - id: compose_service_inspect
    intent: Inspect a docker-compose service container
    question: Can I get the raw docker inspect output for one container of a device's compose workload?
  phrasing_ops: 2
  slug: tttech-workloads-compose-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The WORKLOADS LOGS API from TTTech — 2 operation(s) for workloads logs.
  name: TTTech WORKLOADS LOGS API
  phrasing_intents:
  - id: get_workload_log_event
    intent: Stream a container's logs as events
    question: How do I watch a Docker container's logs in real time?
  - id: get_workload_logs
    intent: Download a container's logs as text or zip
    question: Can I download a Docker container's logs as a file?
  phrasing_ops: 2
  slug: tttech-workloads-logs-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The WORKLOADS NETWORKS API from TTTech — 1 operation(s) for workloads networks.
  name: TTTech WORKLOADS NETWORKS API
  phrasing_intents:
  - id: get_workload_network_details
    intent: Get network interface info of a VM workload
    question: What IP and subnet does a deployed VM workload have?
  phrasing_ops: 1
  slug: tttech-workloads-networks-api
- baseURL: https://trynerve1.nerve.cloud
  baseurl_source: declared
  description: The WORKLOADS SNAPSHOTS API from TTTech — 2 operation(s) for workloads snapshots.
  name: TTTech WORKLOADS SNAPSHOTS API
  phrasing_intents:
  - id: create_vm_snapshot
    intent: Take a snapshot of a VM workload
    question: How do I capture a point-in-time snapshot of a VM workload?
  - id: delete_vm_snapshot
    intent: Delete a VM workload snapshot
    question: How do I delete an old snapshot from a VM workload?
  - id: revert_vm_snapshot
    intent: Restore a VM workload to a snapshot
    question: How do I roll back a VM workload to an earlier snapshot?
  - id: get_vm_snapshots
    intent: List snapshots of a VM workload
    question: What snapshots exist for my deployed VM workload?
  - id: delete_vm_schedule_snapshot_config
    intent: Delete a VM workload's snapshot schedule
    question: How do I stop automatic snapshots on a VM workload?
  - id: create_vm_schedule_snapshot_config
    intent: Schedule regular snapshots of a VM workload
    question: How do I schedule automatic snapshots of a VM workload?
  phrasing_ops: 6
  slug: tttech-workloads-snapshots-api
artifact_total: 55
common:
- group: other
  href: https://artifacts.apis.io/tttech/capabilities/tttech-capability-edges.yml
  title: TTTech Business Capability Map
  type: CapabilityMap
  url: capabilities/tttech-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/tttech/overlays/tttech-nerve-management-system-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tttech-nerve-management-system-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tttech/overlays/tttech-nerve-node-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tttech-nerve-node-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tttech/agentic-access/tttech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tttech-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tttech/security/tttech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tttech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tttech/security/tttech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tttech-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tttech/authentication/tttech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tttech-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tttech.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nerve.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nerve.cloud/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nerve.cloud/developer_guide/ms-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nerve.cloud/getting_started/
- group: operate
  title: ''
  type: Support
  url: https://tttech-industrial.xurrent.com/
- group: company
  title: ''
  type: Blog
  url: https://nerve.cloud/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tttech-nerve
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tttech.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tttech.com/privacy-notice
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.nerve.cloud/changelog/
- group: build
  href: https://artifacts.apis.io/tttech/packages/tttech-packages.yml
  title: ''
  type: Packages
  url: packages/tttech-packages.yml
- group: build
  href: https://artifacts.apis.io/tttech/packages/tttech-packages.yml
  title: ''
  type: SDKs
  url: packages/tttech-packages.yml
- group: build
  href: https://artifacts.apis.io/tttech/cli/tttech-cli.yml
  title: ''
  type: CLI
  url: cli/tttech-cli.yml
- group: start
  href: https://artifacts.apis.io/tttech/sandbox/tttech-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tttech-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tttech/conventions/tttech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tttech-conventions.yml
- group: design
  href: https://artifacts.apis.io/tttech/errors/tttech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tttech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tttech/data-model/tttech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tttech-data-model.yml
- group: design
  href: https://artifacts.apis.io/tttech/lifecycle/tttech-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tttech-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tttech/changelog/tttech-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tttech-changelog.yml
- group: operate
  href: https://artifacts.apis.io/tttech/rate-limits/tttech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tttech-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tttech/plans/tttech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tttech-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tttech/conformance/tttech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tttech-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.tttech.com/company/quality-and-standards
- group: auth
  title: ''
  type: Security
  url: https://www.tttech.com/responsible-disclosure
- group: agent
  href: https://artifacts.apis.io/tttech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tttech/llms/tttech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tttech-llms.txt
- group: other
  href: https://artifacts.apis.io/tttech/privacy/tttech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tttech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tttech/compliance/tttech-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tttech-compliance.yml
created: '2026-09-01'
description: 'TTTech Computertechnik AG is a Vienna-based supplier of deterministic networking and safety-critical embedded platforms — TTP, TTEthernet and IEEE 802.1 Time-Sensitive Networking — for aerospace, space, automotive, energy and industrial automation. Its public developer surface is Nerve, the industrial edge computing and device-management platform built by TTTech Industrial Automation AG: a hosted Management System plus on-device node software that deploys and controls Docker, docker-compose, CODESYS and virtual machine workloads on certified edge hardware. Nerve publishes two OpenAPI 3 contracts — the Nerve Management System API (151 operations across nodes, workloads, labels, LDAP, DNA, remote connections, notifications and the Docker registry) and the Nerve Node API (77 operations for on-device configuration, networking, workloads and users) — together with a first-party Python library and CLI on GitHub. The platform is certified to IEC 62443-4-2 and ships a documented product-security
  reporting channel.'
finops:
- has_sources: true
  method: derived
  name: TTTech Finops
  primary_unit: ''
  service_category: ''
  slug: tttech-finops
  template: true
image: https://nerve.cloud/sites/default/files/vision.jpg
layout: provider
modified: '2026-09-01'
name: TTTech
nav: Providers
network: true
overview: 'TTTech publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including AUTH API, CAPABILITIES API, CODESYS PROCESS API, and 39 more. Tagged areas include Company, Industrial IoT, Edge Computing, Device Management, and Deterministic Networking.


  The TTTech catalog on APIs.io includes 1 Spectral governance ruleset.


  TTTech''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, changelog, and 29 more developer resources.'
plans:
- name: TTTech Plans Pricing
  plan_count: 0
  slug: tttech-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: TTTech Rate Limits
  slug: tttech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: TTTech API Rules
  rule_count: 58
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 17
  slug: tttech-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.76
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 56.0
    developer_ergonomics: 80.8
    discoverability: 66.1
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 56.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 57.1
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tttech/tttech-2026-09-02T164452.png
security:
- kind: authentication
  name: TTTech Authentication
  slug: tttech-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: TTTech Domain Security
  slug: tttech-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TTTech Vulnerability Disclosure
  slug: tttech-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 5
skills:
- name: Apply a declarative node configuration with Nerve DNA
  slug: tttech-apply-node-dna-configuration
  url: https://artifacts.apis.io/tttech/skills/tttech-apply-node-dna-configuration.md
- name: Authenticate to a Nerve Management System and inventory the node estate
  slug: tttech-authenticate-and-inventory-nodes
  url: https://artifacts.apis.io/tttech/skills/tttech-authenticate-and-inventory-nodes.md
- name: Open, audit and terminate Nerve remote connections
  slug: tttech-manage-remote-connections
  url: https://artifacts.apis.io/tttech/skills/tttech-manage-remote-connections.md
- name: Provision a Nerve workload and deploy it to nodes
  slug: tttech-provision-and-deploy-a-workload
  url: https://artifacts.apis.io/tttech/skills/tttech-provision-and-deploy-a-workload.md
- name: Snapshot, back up and restore a Nerve VM workload
  slug: tttech-snapshot-backup-and-restore-a-vm-workload
  url: https://artifacts.apis.io/tttech/skills/tttech-snapshot-backup-and-restore-a-vm-workload.md
slug: tttech
tags:
- Company
- Industrial IoT
- Edge Computing
- Device Management
- Deterministic Networking
- Time-Sensitive Networking
- Industrial Automation
- Workload Orchestration
- Embedded Systems
- Safety Critical
- OPC UA
- MQTT
- CODESYS
- IEC 62443
website: https://www.tttech.com/
---
