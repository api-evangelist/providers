---
access_model:
  confidence: high
  label: Commercial, per managed device per month, with a 14-day trial
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://sciencelogic.com/why-sciencelogic/pricing
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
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
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 191
  human_in_the_loop: 10
  name: ScienceLogic Agentic Access
  operation_count: 321
  slug: sciencelogic-agentic-access
  summary_line: 321 operations · 191 acting · 10 human-in-the-loop
api_count: 1
apis:
- description: The ScienceLogic AI Platform (Skylar) — AIOps, IT infrastructure and application observability, service management, network configuration compliance, and automated remediation.
  name: ScienceLogic
  slug: sciencelogic
- description: 'The GraphQL API for Skylar One (formerly SL1). ScienceLogic''s forward-looking interface — the default AP2 user interface uses it exclusively and makes no REST calls, and performance and log data held '
  name: Skylar One GraphQL API
  slug: skylar-one-graphql-api
- description: The REST API for Skylar One (formerly SL1), giving external systems programmatic access to tickets, devices, organizations, events, monitoring policies, dynamic applications, schedules, thresholds and
  name: Skylar One REST API
  slug: skylar-one-rest-api
- description: 'A FastMCP server published by the ScienceLogic GitHub organization exposing 22 read-only tools across two sub-servers — Skylar One (backed by the SL1 GraphQL API) and Skylar Compliance (backed by the '
  name: ScienceLogic MCP Server
  slug: sciencelogic-mcp
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Agents allow a Skylar Compliance appliance to manage devices located on a remote or otherwise disjointed network, not directly routable by Skylar Compliance, without the need of complex firewall chang
  name: ScienceLogic Agent API
  phrasing_intents:
  - id: list_agents
    intent: List all agents
    question: Which agents are connected to the platform right now?
  - id: create_agent
    intent: Create an agent
    question: How do I register a new agent to monitor devices?
  - id: get_agent
    intent: Retrieve an agent
    question: What is the current status and location of a specific agent?
  - id: update_agent
    intent: Update an agent
    question: How do I change an existing agent's name or location?
  - id: delete_agent
    intent: Delete an agent
    question: How do I remove an agent from the platform?
  - id: get_agent_info
    intent: Get an agent's system info
    question: What system information is available for a given agent?
  phrasing_ops: 6
  slug: sciencelogic-agent-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Endpoints that can aid in debugging agent problems.
  name: ScienceLogic Agent/Debug API
  phrasing_intents:
  - id: start_agent_debug
    intent: Start debug logging on an agent
    question: How do I turn on debug logging for an agent?
  - id: stop_agent_debug
    intent: Stop debug logging on an agent
    question: How do I turn off debug logging on an agent?
  - id: get_agent_debug_state
    intent: Check an agent's debug state
    question: Is debug logging currently enabled on an agent?
  - id: get_agent_debug_log
    intent: Download an agent's debug log
    question: Where do I download the debug log from an agent?
  phrasing_ops: 4
  slug: sciencelogic-agent-debug-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Start and stop remote support access on agents.
  name: ScienceLogic Agent/Remote API
  phrasing_intents:
  - id: start_agent_remote
    intent: Enable remote access on an agent
    question: How do I turn on remote access for an agent?
  - id: stop_agent_remote
    intent: Stop remote access on an agent
    question: How do I disable remote access to an agent?
  phrasing_ops: 2
  slug: sciencelogic-agent-remote-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: A device backup can encapsulates one or more device configurations. Depending on the type of device, a device backup might be a simple text file or a multi-gigabyte TGZ.
  name: ScienceLogic Backup API
  phrasing_intents:
  - id: list_backups
    intent: List device backups
    question: Which backups exist for a device?
  phrasing_ops: 1
  slug: sciencelogic-backup-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Skylar Compliance allows you to send a CLI command to a device or group of devices and capture the output of the command. This is a very convenient tool to perform a task concurrently on a group of de
  name: ScienceLogic Command API
  phrasing_intents:
  - id: list_commands
    intent: List saved device commands
    question: What commands are saved in Skylar Compliance for running on devices?
  - id: create_command
    intent: Save a new device command
    question: How do I save a new command so I can run it later on devices?
  - id: perform_adhoc_command
    intent: Run a command on devices without saving it
    question: Can I run a command on devices right now without saving it as a command?
  - id: get_command
    intent: Retrieve a saved command
    question: What command text and settings does a saved command have?
  - id: update_command
    intent: Update a saved command
    question: How do I change the command text of a saved command?
  - id: delete_command
    intent: Delete a saved command
    question: How do I remove a command I no longer need?
  - id: perform_command
    intent: Run a saved command on devices
    question: How do I run a saved command on specific devices?
  phrasing_ops: 7
  slug: sciencelogic-command-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Logs from running [scheduled commands](#tag/CommandSchedule) with `StoreLog` enabled can be retrieved here.
  name: ScienceLogic Command/Output API
  phrasing_intents:
  - id: list_outputs
    intent: List command outputs
    question: Which devices and commands produced command outputs?
  - id: get_output
    intent: Retrieve a command output
    question: How do I fetch one command output by its ID?
  - id: delete_output
    intent: Delete a command output
    question: Can I delete a single command output?
  - id: get_output_content
    intent: Read a command output's text lines
    question: How do I read the actual text of a command output line by line?
  - id: download_output
    intent: Download a command output as text
    question: Can I download a command output as a text file?
  - id: export_output
    intent: Export a command output as CSV or text
    question: Can I export one command output as CSV or plain text?
  - id: diff_output
    intent: Compare two command outputs
    question: How do I compare the results of two commands?
  - id: get_command_output_settings
    intent: Get command output retention settings
    question: How long are command outputs and transcripts retained?
  phrasing_ops: 13
  slug: sciencelogic-command-output-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Commands can be scheduled to run automatically at defined intervals or once.
  name: ScienceLogic Command/Schedule API
  phrasing_intents:
  - id: list_command_schedules
    intent: List all command schedules
    question: Which commands are scheduled to run across my devices?
  - id: list_command_schedules_by_command_id
    intent: List schedules for one command
    question: What schedules are set up for a specific command?
  - id: create_command_schedule
    intent: Schedule a command to run on devices
    question: How do I run a command on a group of devices on a recurring basis?
  - id: get_command_schedule
    intent: Retrieve one command schedule
    question: What are the settings of a specific command schedule?
  - id: update_command_schedule
    intent: Update a command schedule
    question: Can I change the schedule of a command that is already set up?
  - id: delete_command_schedule
    intent: Delete a command schedule
    question: How do I stop a scheduled command from running?
  phrasing_ops: 6
  slug: sciencelogic-command-schedule-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Commands can have one or multiple variables. The user can upload a csv file with a list of variables and they will be parsed and used when running the command.
  name: ScienceLogic Command/Variables API
  phrasing_intents:
  - id: parse_command_variables_from_csv
    intent: Parse a CSV into command variables
    question: How do I turn a CSV of variable names and values into command variables?
  phrasing_ops: 1
  slug: sciencelogic-command-variables-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Set of username and up to two passwords that can be used across multiple devices.
  name: ScienceLogic Credential API
  phrasing_intents:
  - id: list_credentials
    intent: List credential sets
    question: Which credential sets are configured in Skylar?
  - id: create_credential
    intent: Create a credential set
    question: How do I save a username and password for a device?
  - id: get_credential
    intent: Retrieve a credential set
    question: What username and password are stored in a credential set?
  - id: update_credential
    intent: Update a credential set
    question: How do I change the password in an existing credential set?
  - id: delete_credential
    intent: Delete a credential set
    question: How do I remove a credential set?
  phrasing_ops: 5
  slug: sciencelogic-credential-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Allows creating or updating multiple credentials at once. It will create a scheduled task with the given credentials and create a log entry for the beginning and end of the credentials creation/modifi
  name: ScienceLogic Credential/Bulk API
  phrasing_intents:
  - id: bulk_create_credentials
    intent: Create credentials in bulk
    question: Can I create many credentials in one request?
  - id: bulk_update_credentials
    intent: Update credentials in bulk
    question: Can I update several credentials at once?
  phrasing_ops: 2
  slug: sciencelogic-credential-bulk-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Allows retrieving credentials from the external vault.
  name: ScienceLogic Credential/Provider/Cyber Ark API
  phrasing_intents:
  - id: list_cyberark_providers
    intent: List CyberArk credential providers
    question: Which CyberArk credential providers are configured?
  - id: create_cyberark_provider
    intent: Create a CyberArk credential provider
    question: How do I connect a CyberArk vault as a credential provider?
  - id: get_cyberark_provider
    intent: Get a CyberArk credential provider
    question: What base URL and application ID does a CyberArk provider use?
  - id: update_cyberark_provider
    intent: Update a CyberArk credential provider
    question: Can I change the base URL of an existing CyberArk provider?
  - id: delete_cyberark_provider
    intent: Delete a CyberArk credential provider
    question: How do I remove a CyberArk credential provider?
  phrasing_ops: 5
  slug: sciencelogic-credential-provider-cyberark-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Devices are Skylar Compliance's representation of physical or virtual network devices.
  name: ScienceLogic Device API
  phrasing_intents:
  - id: list_devices
    intent: List devices
    question: Which devices are configured in my domain?
  - id: create_device
    intent: Create a device
    question: How do I add a new device to a domain?
  - id: patch_devices
    intent: Patch many devices at once
    question: Can I disable a batch of devices in one call?
  - id: get_device
    intent: Get a device
    question: What are the details of one device?
  - id: update_device
    intent: Update a device
    question: How do I change an existing device's address or plugin?
  - id: delete_device
    intent: Delete a device
    question: How do I remove a device from the domain?
  - id: monitor_device
    intent: Get a device's monitor measurements
    question: What are the most recent monitor responses for a device?
  - id: clear_known_hosts
    intent: Clear a device's SSH known hosts
    question: How do I clear the SSH known hosts stored for a device?
  phrasing_ops: 17
  slug: sciencelogic-device-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: A device backup can encapsulates one or more device configurations. Depending on the type of device, a device backup might be a simple text file or a multi-gigabyte TGZ.
  name: ScienceLogic Device/Backup API
  phrasing_intents:
  - id: diff_backup
    intent: Compare two device backups
    question: How do I compare two configuration backups to find differences?
  - id: list_device_backups
    intent: List a device's backups
    question: What configuration backups exist for a device?
  - id: create_backup
    intent: Trigger a manual backup
    question: How do I trigger a manual backup of a device?
  - id: import_backup
    intent: Import a configuration backup
    question: How do I import a saved configuration file back onto a device?
  - id: export_backup
    intent: Export device backups
    question: How do I export a device's configuration backups?
  - id: get_backup
    intent: Get a backup's metadata
    question: What metadata is stored with a device backup?
  - id: update_backup
    intent: Set flags and comments on a backup
    question: How do I mark a backup as a baseline or milestone?
  - id: delete_backup
    intent: Delete a device backup
    question: How do I delete a device backup?
  phrasing_ops: 10
  slug: sciencelogic-device-backup-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Allows creating multiple devices at once. It will create a scheduled task with the given devices and create a log entry for each device creation and one when all the devices are created.
  name: ScienceLogic Device/Bulk Create API
  phrasing_intents:
  - id: bulk_create_devices
    intent: Create devices in bulk
    question: How do I add many devices to the inventory at once?
  phrasing_ops: 1
  slug: sciencelogic-device-bulkcreate-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Allows editing multiple devices at once. This losely follows the structure of the [Device](#tag/Device) model. Skylar Compliance will aggregate values for individual settings. **String** values that a
  name: ScienceLogic Device/Bulk Edit API
  phrasing_intents:
  - id: retrieve_bulk_device
    intent: Load several devices for bulk editing
    question: How do I load multiple devices together so I can edit them in one go?
  - id: save_bulk_device
    intent: Update several devices at once
    question: How do I change the backup prefix and notification emails on many devices in one request?
  - id: schedule_devices
    intent: Spread device backup schedules evenly
    question: How do I spread the backup schedules of several devices over a week or month?
  phrasing_ops: 3
  slug: sciencelogic-device-bulkedit-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Dictionaries for various auto-complete and search filter settings.
  name: ScienceLogic Dictionary API
  phrasing_intents:
  - id: list_dictionary
    intent: Get a dictionary by type
    question: What values does a given dictionary type contain?
  phrasing_ops: 1
  slug: sciencelogic-dictionary-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: The Skylar Compliance device discovery engine uses a variety of methods to discover hosts on your network that can be imported into the main device list. You can also be notified by email of new devic
  name: ScienceLogic Discovery API
  phrasing_intents:
  - id: run_discovery
    intent: Start a manual device discovery run
    question: How do I kick off a device discovery run right now?
  - id: import_discovery
    intent: Import previously discovered devices
    question: How do I bring previously discovered devices into the inventory?
  - id: rescan_discovery
    intent: Rescan already discovered devices
    question: How do I re-scan devices I already discovered?
  phrasing_ops: 3
  slug: sciencelogic-discovery-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: New devices as discovered by a manual or scheduled device discovery run will appear here.
  name: ScienceLogic Discovery/Device API
  phrasing_intents:
  - id: list_discovered_devices
    intent: List discovered devices
    question: Which devices were discovered by the discovery process?
  - id: update_discovered_devices
    intent: Ignore discovered devices
    question: How do I tell the discovery process to ignore devices it found?
  phrasing_ops: 2
  slug: sciencelogic-discovery-device-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Domains allow you to organise devices into separate domains, and delegate their management to Domain Administrators. A typical use is for Service Providers managing multiple customers, or large enterp
  name: ScienceLogic Domain API
  phrasing_intents:
  - id: list_domains
    intent: List domains
    question: Which domains are registered in the compliance system?
  - id: create_domain
    intent: Create a domain
    question: How do I create a new domain for a customer?
  - id: get_domain
    intent: Retrieve a domain
    question: What are the details of a specific domain?
  - id: update_domain
    intent: Update a domain
    question: How do I change the contact email on an existing domain?
  - id: delete_domain
    intent: Delete a domain
    question: How do I delete a domain?
  - id: export_domain_relationships
    intent: Export a domain's relationships
    question: How do I export the relationships of one domain?
  - id: list_domains_public
    intent: List public domains
    question: Which domains are available to the public?
  - id: get_domain_public
    intent: Retrieve a public domain
    question: How do I look up a public domain by ID?
  phrasing_ops: 8
  slug: sciencelogic-domain-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: An endpoint to download files from.
  name: ScienceLogic Download API
  phrasing_intents:
  - id: download
    intent: Download a file by ID
    question: How do I download a file using its download ID?
  phrasing_ops: 1
  slug: sciencelogic-download-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Allows you to export device configurations, logs and settings for multiple devices or domains.
  name: ScienceLogic Export API
  phrasing_intents:
  - id: create_export
    intent: Export device configurations
    question: How do I export the configurations of several devices?
  phrasing_ops: 1
  slug: sciencelogic-export-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Automatically export device configurations to a specified file server. Please do not mistake this for the [device policy export](#operation/export_device_policies) endpoint.
  name: ScienceLogic Export/Policy API
  phrasing_intents:
  - id: list_export_policies
    intent: List export policies
    question: Which export policies are configured for my file servers?
  - id: create_export_policy
    intent: Create an export policy
    question: How do I export device configurations to an external file server automatically?
  - id: get_export_policy
    intent: Retrieve an export policy
    question: What devices and mode does a particular export policy use?
  - id: update_export_policy
    intent: Update an export policy
    question: How do I change the file server an export policy uses?
  - id: delete_export_policy
    intent: Delete an export policy
    question: How do I remove an export policy?
  phrasing_ops: 5
  slug: sciencelogic-export-policy-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Skylar Compliance can act as a repository for device firmware/software, allowing you to upload files like firmware images and ISO images to the appliance. Software images can also be pushed to support
  name: ScienceLogic Firmware API
  phrasing_intents:
  - id: list_firmwares
    intent: List firmware images
    question: Which firmware images have been uploaded to the firmware repository?
  - id: upload_firmware
    intent: Upload a firmware image
    question: How do I upload a new firmware image to the repository?
  - id: get_firmware
    intent: Get firmware metadata
    question: What metadata is stored for a firmware image?
  - id: update_firmware
    intent: Update firmware metadata
    question: How do I change the description or plugin restriction on an existing firmware image?
  - id: delete_firmware
    intent: Delete a firmware image
    question: How do I remove a firmware image from the repository?
  - id: push_firmware
    intent: Push firmware to devices
    question: How do I push a firmware image to specific devices?
  - id: export_firmware
    intent: Export firmware images
    question: How do I export firmware images to a file server or email?
  phrasing_ops: 7
  slug: sciencelogic-firmware-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: 'Jobs represent a running task in Skylar Compliance, such as a running device backup, command or creating an archive of Skylar Compliance. Normally, a job transitions from: `Pending` -> `Running` -> `D'
  name: ScienceLogic Job API
  phrasing_intents:
  - id: list_jobs
    intent: List currently running jobs
    question: Which jobs are currently running in my account?
  - id: cancel_all_jobs
    intent: Abort all running jobs
    question: How do I stop every running job at once?
  - id: get_job
    intent: Get a running job
    question: What are the details of one running job?
  - id: cancel_job
    intent: Cancel a running job
    question: How do I stop one running job?
  - id: list_historic_jobs
    intent: List historic completed jobs
    question: Which jobs have already finished running?
  - id: delete_historic_job
    intent: Delete a completed job
    question: How do I remove a completed job from the database?
  phrasing_ops: 6
  slug: sciencelogic-job-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Labels are a way of attaching meta information to devices. They allow for arbitrary grouping and selection of devices that can go beyond the use of device specific information fields. They help you or
  name: ScienceLogic Label API
  phrasing_intents:
  - id: list_labels
    intent: List all labels
    question: What labels exist in my compliance domain?
  - id: create_label
    intent: Create a label
    question: How do I create a new label with a colour?
  - id: get_label
    intent: Get a label
    question: What colour and description does a label have?
  - id: update_label
    intent: Update a label
    question: Can I change a label's colour or description?
  - id: delete_label
    intent: Delete a label
    question: How do I delete a label?
  phrasing_ops: 5
  slug: sciencelogic-label-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Almost every system activity will be logged and can be retrieved
  name: ScienceLogic Log API
  phrasing_intents:
  - id: list_logs
    intent: List compliance log entries
    question: What compliance log entries were created on a device?
  - id: get_log
    intent: Retrieve a compliance log entry
    question: What happened in a specific compliance log entry?
  - id: export_logs
    intent: Export all compliance logs as CSV
    question: Can I download all compliance logs as a CSV file?
  phrasing_ops: 3
  slug: sciencelogic-log-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: The login endpoint is used by the UI to authenticate a user. On successful login, it will set a session cookie that will further authenticate API requests coming from the web interface.
  name: ScienceLogic Login API
  phrasing_intents:
  - id: check_login
    intent: Check whether the current session is still valid
    question: Is my current session still valid?
  - id: authenticate
    intent: Log in to the application
    question: How do I log in to Skylar Compliance?
  - id: logout
    intent: Log out of the application
    question: How do I log out of the application?
  - id: update_login
    intent: Update my account details
    question: How do I change my full name and email address?
  - id: saml_redirect
    intent: Get the SAML IdP login URL
    question: Where do I send users to log in with SAML?
  - id: complete_activation
    intent: Activate an account from an activation link
    question: How do I activate my account using the activation link?
  - id: set_recovery_details
    intent: Set a password recovery question and answer
    question: How do I set a recovery question and answer for password recovery?
  phrasing_ops: 7
  slug: sciencelogic-login-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Network utility endpoints.
  name: ScienceLogic Network API
  phrasing_intents:
  - id: fingerprint
    intent: Fingerprint a network device
    question: How do I get the MAC address and protocol banners of a device on the network?
  - id: ping
    intent: Ping a network address
    question: Can I ping a device on the network from a particular agent?
  - id: resolve
    intent: Resolve a hostname to an IP
    question: How do I find the IP address of a hostname?
  - id: test_proxy
    intent: Test HTTP connectivity through a proxy
    question: Can I test that HTTP traffic goes through a proxy?
  phrasing_ops: 4
  slug: sciencelogic-network-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Permissions are the building blocks of what a user's role is entitled to perform. Permissions are read-only.
  name: ScienceLogic Permission API
  phrasing_intents:
  - id: list_permissions
    intent: List all permissions
    question: What permissions exist in the compliance system?
  phrasing_ops: 1
  slug: sciencelogic-permission-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: The Permissions/ValidateRequest API from ScienceLogic — 1 operation(s) for permissions/validaterequest.
  name: ScienceLogic Permissions/Validate Request API
  phrasing_intents:
  - id: validate_request
    intent: Check if a user has required permissions
    question: Does the current user have permission to perform a given action?
  phrasing_ops: 1
  slug: sciencelogic-permissions-validaterequest-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Plugins have a number of device specific settings that are required for creating a functional device configurations for backup, restore or running commands.
  name: ScienceLogic Plugin API
  phrasing_intents:
  - id: list_plugins
    intent: List all plugins
    question: Which plugins are available for compliance scanning?
  - id: get_plugin
    intent: Get a plugin's details
    question: What does a specific plugin do and which devices does it cover?
  - id: get_plugin_default_values
    intent: Get a plugin's default values
    question: What default values does a plugin use?
  - id: update_plugin_default_values
    intent: Update a plugin's default values
    question: How do I change the default protocol a plugin uses?
  - id: get_plugin_redact_rules
    intent: Get a plugin's redact rules
    question: Which fields does a plugin redact in its output?
  - id: create_plugin_redact_rule
    intent: Create a redact rule for a plugin
    question: How do I redact a password pattern in a plugin's output?
  - id: update_plugin_redact_rule
    intent: Update a plugin's redact rule
    question: Can I change the regex of an existing redact rule?
  - id: delete_plugin_redact_rule
    intent: Delete a plugin's redact rule
    question: How do I remove a redact rule from a plugin?
  phrasing_ops: 8
  slug: sciencelogic-plugin-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: The Plugin default values API from ScienceLogic — 1 operation(s) for plugin default values.
  name: ScienceLogic Plugin default values API
  phrasing_intents:
  - id: get_plugin_default_values
    intent: Get a plugin's default values
    question: What default values are set for a device plugin?
  - id: update_plugin_default_values
    intent: Update a plugin's default values
    question: How do I change the default protocol a plugin uses?
  phrasing_ops: 2
  slug: sciencelogic-plugin-default-values-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: The Plugin redact rule API from ScienceLogic — 2 operation(s) for plugin redact rule.
  name: ScienceLogic Plugin redact rule API
  phrasing_intents:
  - id: get_plugin_redact_rules
    intent: List a plugin's redaction rules
    question: Which regex rules are set up to redact sensitive data in a plugin?
  - id: create_plugin_redact_rule
    intent: Add a redaction rule to a plugin
    question: How do I redact passwords or API keys from a plugin's logs?
  - id: update_plugin_redact_rule
    intent: Update a plugin redaction rule
    question: Can I change the regex of an existing redaction rule?
  - id: delete_plugin_redact_rule
    intent: Delete a plugin redaction rule
    question: How do I remove a redaction rule from a plugin?
  phrasing_ops: 4
  slug: sciencelogic-plugin-redact-rule-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Skylar Compliance enables you to create policies that can be used to verify that your devices comply with corporate or regulatory guidelines. Policies are groups of one or more rules; a rule is a patt
  name: ScienceLogic Policy API
  phrasing_intents:
  - id: list_policies
    intent: List compliance policies
    question: Which compliance policies exist in my domains?
  - id: create_policy
    intent: Create a compliance policy
    question: How do I create a new compliance policy for a domain?
  - id: get_policy
    intent: Get a compliance policy
    question: What does one compliance policy contain?
  - id: update_policy
    intent: Update a compliance policy
    question: How do I change an existing compliance policy?
  - id: delete_policy
    intent: Delete a compliance policy
    question: How do I delete a compliance policy?
  - id: test_policy
    intent: Test a policy against a backup
    question: How do I test a policy against a device backup?
  - id: update_policy_devices_scores
    intent: Update a policy's device compliance scores
    question: How do I refresh the compliance scores for devices under a policy?
  - id: import_device_policies
    intent: Import device policies
    question: How do I import device policies from a file?
  phrasing_ops: 11
  slug: sciencelogic-policy-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: 'Rules are the individual parts of a device policy. ## Regular Expressions A regular expression specifies a set of strings as a pattern, rather than a list. For example, the pattern `C(o|as?)t` matches'
  name: ScienceLogic Policy/Rule API
  phrasing_intents:
  - id: test_rule
    intent: Test a compliance rule against a backup
    question: Can I test a compliance rule against a device backup without changing its score?
  - id: list_rules
    intent: List the rules of a policy
    question: What rules are defined in a compliance policy?
  - id: create_rule
    intent: Create a compliance rule
    question: How do I add a new rule to a compliance policy?
  - id: get_rule
    intent: Retrieve a compliance rule
    question: What does a specific rule in a policy check?
  - id: update_rule
    intent: Update a compliance rule
    question: Can I change an existing rule in a policy?
  - id: delete_rule
    intent: Delete a compliance rule
    question: How do I remove a rule from a policy?
  phrasing_ops: 6
  slug: sciencelogic-policy-rule-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Policy variables can be used in compliance rules as variable replacements, referenced with the `$replace$` format, where `replace` is the variable name you have defined. This enables you to use a vari
  name: ScienceLogic Policy/Variable API
  phrasing_intents:
  - id: list_variables
    intent: List policy variables
    question: What variables are defined in my compliance policies?
  - id: create_variable
    intent: Create a policy variable
    question: How do I define a new variable for compliance policies?
  - id: get_variable
    intent: Retrieve a policy variable
    question: What value does a particular policy variable hold?
  - id: update_variable
    intent: Update a policy variable
    question: How do I change the value of an existing policy variable?
  - id: delete_variable
    intent: Delete a policy variable
    question: How do I remove a policy variable?
  - id: import_policy_variables
    intent: Import policy variables
    question: How do I bulk import policy variables from a CSV?
  - id: export_policy_variables
    intent: Export policy variables to CSV
    question: How do I export policy variables as a CSV?
  phrasing_ops: 7
  slug: sciencelogic-policy-variable-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: The Recovery API from ScienceLogic — 2 operation(s) for recovery.
  name: ScienceLogic Recovery API
  phrasing_intents:
  - id: recovery_password_reset
    intent: Reset a password with a recovery token
    question: How do I reset a user's password after they forgot it?
  - id: get_recovery_question
    intent: Get a user's security recovery question
    question: What security question is set for a user who forgot their password?
  phrasing_ops: 2
  slug: sciencelogic-recovery-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: The Report API from ScienceLogic — 4 operation(s) for report.
  name: ScienceLogic Report API
  phrasing_intents:
  - id: list_reports
    intent: List compliance reports
    question: Which compliance reports are available?
  - id: create_report
    intent: Create a compliance report
    question: How do I create a new compliance report?
  - id: get_report_assettypes
    intent: List asset types for reports
    question: What asset types can a compliance report be built from?
  - id: generate_adhoc_report
    intent: Generate an ad-hoc report
    question: Can I generate a one-off report on demand?
  - id: get_report
    intent: Get a compliance report
    question: How do I view one compliance report?
  - id: update_report
    intent: Update a compliance report
    question: Can I change the filters on an existing compliance report?
  - id: delete_report
    intent: Delete a compliance report
    question: How do I delete a compliance report?
  phrasing_ops: 7
  slug: sciencelogic-report-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: The Report schedule API from ScienceLogic — 2 operation(s) for report schedule.
  name: ScienceLogic Report schedule API
  phrasing_intents:
  - id: list_report_schedules
    intent: List report schedules
    question: Which report schedules are configured for my reports?
  - id: create_report_schedule
    intent: Schedule a recurring report
    question: How do I email a report to a list of recipients on a recurring schedule?
  - id: get_report_schedule
    intent: Get a report schedule
    question: What cron and recipients does a particular report schedule use?
  - id: update_report_schedule
    intent: Change a report schedule
    question: Can I change the cron expression of an existing report schedule?
  - id: delete_report_schedule
    intent: Delete a report schedule
    question: How do I stop a recurring report schedule?
  phrasing_ops: 5
  slug: sciencelogic-report-schedule-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: In addition to the standard built-in roles (`Admin`, `Backup`, and `View Only`), which cannot be edited, it is possible to define granular, custom roles, which specify in detail which product elements
  name: ScienceLogic Role API
  phrasing_intents:
  - id: list_roles
    intent: List roles
    question: Which roles are defined in Skylar Compliance?
  - id: create_role
    intent: Create a role
    question: How do I create a role with specific permissions?
  - id: get_role
    intent: Get a role
    question: What permissions does a particular role have?
  - id: update_role
    intent: Update a role
    question: How do I change the permissions on an existing role?
  - id: delete_role
    intent: Delete a role
    question: How do I delete a role?
  phrasing_ops: 5
  slug: sciencelogic-role-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: The SAML API from ScienceLogic — 2 operation(s) for saml.
  name: ScienceLogic SAML API
  phrasing_intents:
  - id: list_saml_groups
    intent: List SAML groups
    question: Which SAML groups are configured for single sign-on?
  - id: create_saml_group
    intent: Create a SAML group
    question: How do I map a group from my identity provider into a SAML group?
  - id: update_saml_group
    intent: Update a SAML group
    question: Can I change the name or roles of an existing SAML group?
  - id: delete_saml_group
    intent: Delete a SAML group
    question: How do I remove a SAML group?
  phrasing_ops: 4
  slug: sciencelogic-saml-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Allows a view of the next occurence of all scheduled events including device backups, Skylar Compliance archival, device discovery as well as reporting.
  name: ScienceLogic Schedule API
  phrasing_intents:
  - id: list_all_schedules
    intent: List all schedules
    question: Which schedules are configured in Skylar?
  - id: next_due
    intent: Calculate when a cron schedule runs next
    question: When will a cron-like schedule run next?
  - id: check_schedule_status
    intent: Check overall schedule status
    question: Is the schedule service running?
  - id: pause_schedule
    intent: Pause all schedules
    question: How do I pause every schedule at once?
  - id: resume_schedule
    intent: Resume all schedules
    question: How do I turn schedules back on?
  - id: postpone_schedule
    intent: Postpone a list of schedules
    question: Can I delay a list of schedules by a set time?
  phrasing_ops: 6
  slug: sciencelogic-schedule-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: The Settings/Advanced API from ScienceLogic — 1 operation(s) for settings/advanced.
  name: ScienceLogic Settings/Advanced API
  phrasing_intents:
  - id: get_advanced_settings
    intent: Get advanced settings
    question: What advanced settings are currently configured?
  - id: update_advanced_settings
    intent: Update advanced settings
    question: How do I change the maximum number of concurrent jobs?
  phrasing_ops: 2
  slug: sciencelogic-settings-advanced-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Configure system email alert settings.
  name: ScienceLogic Settings/Alerts API
  phrasing_intents:
  - id: get_alert_settings
    intent: Get email alert settings
    question: Are email alerts enabled for compliance notifications?
  - id: update_alert_settings
    intent: Update email alert settings
    question: How do I turn on email alerts for compliance notifications?
  - id: test_alert_settings
    intent: Send a test alert email
    question: Can I send a test email to check my alert settings?
  phrasing_ops: 3
  slug: sciencelogic-settings-alerts-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Trigger global appliance actions.
  name: ScienceLogic Settings/Appliance/Actions API
  phrasing_intents:
  - id: restart_restorepoint
    intent: Restart the Skylar Compliance daemon
    question: How do I restart the Skylar Compliance service?
  - id: reboot_appliance
    intent: Reboot the appliance
    question: How do I reboot the appliance?
  - id: shutdown_appliance
    intent: Shut down the appliance
    question: How do I shut down the appliance?
  phrasing_ops: 3
  slug: sciencelogic-settings-appliance-actions-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Allows you to set general appliance settings as well as triggering global appliance actions.
  name: ScienceLogic Settings/Appliance API
  phrasing_intents:
  - id: get_appliance_settings
    intent: Get the appliance's settings
    question: What settings are configured on my appliance?
  - id: update_appliance_settings
    intent: Update appliance settings
    question: How do I set the appliance's timezone and NTP servers?
  - id: clear_cache
    intent: Clear the appliance cache
    question: How do I clear the appliance's cached data?
  - id: install_appliance
    intent: Install an appliance and return an offline key
    question: How do I install an appliance and get an offline registration key?
  - id: check_install_status
    intent: Check the appliance installation status
    question: Has the appliance finished installing?
  phrasing_ops: 5
  slug: sciencelogic-settings-appliance-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Endpoints that can aid in debugging appliance problems.
  name: ScienceLogic Settings/Appliance/Debug API
  phrasing_intents:
  - id: start_debug
    intent: Start debug logging
    question: How do I enable debug logging for troubleshooting?
  - id: stop_debug
    intent: Stop debug logging
    question: How do I turn off debug logging on the appliance?
  - id: get_debug
    intent: Check whether debug logging is on
    question: Is debug logging currently enabled on the appliance?
  - id: download_debug_log
    intent: Download the debug log
    question: Where can I download the appliance debug log?
  - id: delete_debug_log
    intent: Delete the debug log
    question: How do I clear the debug log from the appliance?
  - id: download_debug_details
    intent: Download debug details
    question: Can I download the debug details for analysis?
  - id: stack_trace
    intent: Download a stack trace
    question: How do I get a stack trace of the running process?
  phrasing_ops: 7
  slug: sciencelogic-settings-appliance-debug-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Add, update or reset a custom logo for the appliance UI.
  name: ScienceLogic Settings/Appliance/Logo API
  phrasing_intents:
  - id: upload_logo
    intent: Upload a new appliance logo
    question: How do I upload a custom logo for my appliance?
  - id: reset_logo
    intent: Reset the appliance logo to default
    question: How do I restore the default Skylar Compliance logo?
  phrasing_ops: 2
  slug: sciencelogic-settings-appliance-logo-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Start and stop remote support sessions.
  name: ScienceLogic Settings/Appliance/Support API
  phrasing_intents:
  - id: start_remote_support
    intent: Start remote support
    question: How do I turn on remote support for a support session?
  - id: stop_remote_support
    intent: Stop remote support
    question: How do I disable remote support?
  - id: get_remote_support
    intent: Check whether remote support is active
    question: Is remote support currently turned on?
  phrasing_ops: 3
  slug: sciencelogic-settings-appliance-support-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Check, retrieve and update the appliance.
  name: ScienceLogic Settings/Appliance/Updates API
  phrasing_intents:
  - id: check_update
    intent: Check the appliance update status
    question: Is there a new appliance update available?
  - id: run_update
    intent: Apply the pending appliance update
    question: How do I install the update that is waiting on the appliance?
  - id: force_check_update
    intent: Force an online update check
    question: How do I force the appliance to check for updates online?
  - id: upload_update
    intent: Upload a manual appliance update file
    question: How do I upload a custom update file to the appliance?
  phrasing_ops: 4
  slug: sciencelogic-settings-appliance-updates-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: You can prepare for disaster recovery scenarios by archiving the Skylar Compliance configuration. This allows you to back up the Skylar Compliance appliance automatically, to up to two remote servers,
  name: ScienceLogic Settings/Archive API
  phrasing_intents:
  - id: get_archive_settings
    intent: Get appliance archive settings
    question: What archive server and schedule are configured for appliance backups?
  - id: update_archive_settings
    intent: Set appliance archive settings
    question: How do I change the archive schedule or retry settings?
  - id: backup_restorepoint
    intent: Start a manual appliance backup
    question: How do I trigger a manual backup of the appliance right now?
  - id: list_restorepoint_backups
    intent: List appliance backups
    question: Which appliance backups exist on the primary and secondary archive servers?
  - id: restore_restorepoint
    intent: Restore the appliance from an archive
    question: How do I restore the appliance from a backup on a file server?
  phrasing_ops: 5
  slug: sciencelogic-settings-archive-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Configure device asset information fields including location, asset tag, and serial number.
  name: ScienceLogic Settings/Assetfield API
  phrasing_intents:
  - id: list_assetfields
    intent: List asset fields
    question: Which custom asset fields exist in my settings?
  - id: create_assetfield
    intent: Create an asset field
    question: How do I add a custom field to asset records?
  - id: get_assetfield
    intent: Get an asset field
    question: What type and name does a particular asset field have?
  - id: update_assetfield
    intent: Update an asset field
    question: How do I rename an existing asset field?
  - id: delete_assetfield
    intent: Delete an asset field
    question: How do I remove a custom asset field?
  phrasing_ops: 5
  slug: sciencelogic-settings-assetfield-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Configure device asset notify address.
  name: ScienceLogic Settings/Assetfield/Notifications API
  phrasing_intents:
  - id: get_asset_notification_settings
    intent: Get asset notification settings
    question: How do I see who gets notified when an asset changes?
  - id: update_asset_notification_settings
    intent: Set who gets notified of asset changes
    question: Can I notify the device owner when an asset changes?
  - id: disable_asset_notifications
    intent: Turn off asset change notifications
    question: How do I stop asset change notifications entirely?
  phrasing_ops: 3
  slug: sciencelogic-settings-assetfield-notifications-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: 'Allows you to configure additional authentication methods for Skylar Compliance. Supported methods are: * RADIUS * SAML * LDAP'
  name: ScienceLogic Settings/Authentication API
  phrasing_intents:
  - id: get_authentication_settings
    intent: Get the authentication settings
    question: What authentication settings are configured for my account?
  - id: update_authentication_settings
    intent: Set the authentication settings
    question: How do I change the authentication settings?
  - id: test_ldap
    intent: Test LDAP server connectivity
    question: Can I test the LDAP server before saving the settings?
  phrasing_ops: 3
  slug: sciencelogic-settings-authentication-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Allows you to set default device settings that are inherited whenever a new device is added but can be overriden.
  name: ScienceLogic Settings/Device API
  phrasing_intents:
  - id: get_device_settings
    intent: Get default device settings
    question: What default retention policy do new devices get?
  - id: update_device_settings
    intent: Set default device settings
    question: How do I change the default retention policy for all new devices?
  phrasing_ops: 2
  slug: sciencelogic-settings-device-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Allows you to set device discovery settings for manual or scheduled device discovery runs.
  name: ScienceLogic Settings/Discovery API
  phrasing_intents:
  - id: get_discovery_settings
    intent: Get device discovery settings
    question: What network ranges and SNMP communities are set for device discovery?
  - id: update_discovery_settings
    intent: Set device discovery settings
    question: How do I schedule device discovery to run periodically?
  phrasing_ops: 2
  slug: sciencelogic-settings-discovery-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: 'High Availability (HA) provides a way to minimise the effects of hardware failure, by configuring two Skylar Compliance appliances in a cluster. Under normal operating conditions, the primary cluster '
  name: ScienceLogic Settings/HA API
  phrasing_intents:
  - id: get_ha_settings
    intent: Get high availability settings
    question: What high availability settings are configured on my appliance?
  - id: update_ha_settings
    intent: Update high availability settings
    question: How do I change the primary and secondary addresses of the cluster?
  - id: get_high_availability_status
    intent: Get high availability cluster status
    question: Is the high availability cluster healthy?
  - id: get_high_availability_active
    intent: Check if this node is the active node
    question: Is this node currently the active node in the HA pair?
  phrasing_ops: 4
  slug: sciencelogic-settings-ha-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Allows you to configure default log rentention and other logging related settings.
  name: ScienceLogic Settings/Logs API
  phrasing_intents:
  - id: get_log_settings
    intent: Get log retention settings
    question: How long are log entries kept before deletion?
  - id: update_log_settings
    intent: Set log retention and syslog settings
    question: How do I change how long logs are kept?
  phrasing_ops: 2
  slug: sciencelogic-settings-logs-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: 'Allows you to set network settings such as the IP address and static routes. ### Network Address Translation (NAT) Skylar Compliance may use back-connections (typically TFTP or FTP) to backup certain '
  name: ScienceLogic Settings/Network API
  phrasing_intents:
  - id: get_network_settings
    intent: Get the system network settings
    question: What gateway, DNS and proxy settings does the system use?
  - id: update_network_settings
    intent: Set the system network settings
    question: How do I change the system's gateway and DNS servers?
  - id: get_routes
    intent: List static network routes
    question: What static routes are configured on the system?
  - id: add_route
    intent: Add a static network route
    question: How do I route traffic to a new network through a gateway?
  - id: delete_route
    intent: Delete a static network route
    question: How do I remove a static route?
  phrasing_ops: 5
  slug: sciencelogic-settings-network-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: 'Password policies allow you to configure various rules for enforcing password strength, for both devices and users. These settings are used in the strength meter displayed in all password fields: the '
  name: ScienceLogic Settings/Passwords API
  phrasing_intents:
  - id: get_password_settings
    intent: Get password settings
    question: What password policy settings are configured for users and devices?
  - id: update_password_settings
    intent: Set password settings
    question: How do I change the password policy for users and devices?
  phrasing_ops: 2
  slug: sciencelogic-settings-passwords-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Returns the default public keys for your appliance that can be used for public key authentication with devices that support it.
  name: ScienceLogic Settings/Public Key API
  phrasing_intents:
  - id: list_publickeys
    intent: List public keys
    question: Which public keys are configured for compliance settings?
  phrasing_ops: 1
  slug: sciencelogic-settings-publickey-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: 'Configure various global settings to mandate a higher level of network security for the Skylar Compliance appliance. Setting some of these options may cause compatibility problems with legacy devices '
  name: ScienceLogic Settings/Security API
  phrasing_intents:
  - id: get_security_settings
    intent: Get the security settings
    question: What TLS, SSH and timeout settings are configured on the server?
  - id: update_security_settings
    intent: Update the security settings
    question: How do I change the SSH ciphers, MACs and key exchange algorithms?
  - id: reset_ssh_keys
    intent: Reset the SSH keys
    question: How do I rotate the SSH keys on the server?
  phrasing_ops: 3
  slug: sciencelogic-settings-security-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Manage TLS CSRs
  name: ScienceLogic Settings/Security/CSR API
  phrasing_intents:
  - id: get_tls_csr
    intent: Get the TLS certificate signing request
    question: What does the current TLS CSR look like?
  - id: post_tls_csr
    intent: Generate a TLS certificate signing request
    question: How do I generate a CSR for a new certificate?
  phrasing_ops: 2
  slug: sciencelogic-settings-security-csr-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Manage SSH settings
  name: ScienceLogic Settings/Security/SSH API
  phrasing_intents:
  - id: clear_appliance_ssh_known_hosts
    intent: Clear the appliance's SSH known hosts file
    question: How do I wipe the appliance's known SSH hosts?
  phrasing_ops: 1
  slug: sciencelogic-settings-security-ssh-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Configure TLS certificate and key
  name: ScienceLogic Settings/Security/TLS API
  phrasing_intents:
  - id: get_tls_certificate
    intent: Get the TLS certificate
    question: What certificate and key are currently installed for TLS?
  - id: post_tls_certificate
    intent: Generate a self-signed TLS certificate
    question: Can I generate a self-signed certificate and key for TLS?
  - id: put_tls_certificate
    intent: Replace the TLS certificate and key
    question: How do I upload a new certificate and key for TLS?
  - id: put_tls_standalone_certificate
    intent: Replace only the TLS certificate
    question: Can I replace just the certificate without touching the key?
  - id: post_tls_new_key
    intent: Generate a new RSA key for TLS
    question: How do I generate a new RSA key for TLS?
  phrasing_ops: 5
  slug: sciencelogic-settings-security-tls-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: If your network has a Network Management System, you can use SNMP to perform some basic monitoring of the Skylar Compliance appliance. Skylar Compliance supports SNMP v1, v2c, and v3.
  name: ScienceLogic Settings/SNMP API
  phrasing_intents:
  - id: get_snmp_settings
    intent: Get SNMP settings
    question: What SNMP settings are configured on my system?
  - id: update_snmp_settings
    intent: Set SNMP settings
    question: How do I set the SNMP contact and location?
  phrasing_ops: 2
  slug: sciencelogic-settings-snmp-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Retrieve status information for the appliance.
  name: ScienceLogic Status API
  phrasing_intents:
  - id: system_status
    intent: Check the system status
    question: Is the system up and responding right now?
  phrasing_ops: 1
  slug: sciencelogic-status-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Check if appliance is ready to accept requests
  name: ScienceLogic Status/Ping API
  phrasing_intents:
  - id: system_status_ping
    intent: Check the backend server status
    question: Is the backend server up and ready to accept requests?
  phrasing_ops: 1
  slug: sciencelogic-status-ping-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: These are the messages logged to the Skylar Compliance syslog service, by both the appliance itself and any devices configured to log to it.
  name: ScienceLogic Syslog API
  phrasing_intents:
  - id: list_syslogs
    intent: List syslog entries
    question: Can I see only the syslog entries from certain sources?
  phrasing_ops: 1
  slug: sciencelogic-syslog-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: The Table view API from ScienceLogic — 2 operation(s) for table view.
  name: ScienceLogic Table view API
  phrasing_intents:
  - id: list_table_views
    intent: List table views
    question: What table views are saved for a table?
  - id: create_table_view
    intent: Create a table view
    question: How do I save a custom view of a table?
  - id: get_table_view
    intent: Get a table view
    question: What columns and sort order does a saved table view use?
  - id: update_table_view
    intent: Update a table view
    question: How do I change the columns shown in an existing table view?
  - id: delete_table_view
    intent: Delete a table view
    question: How do I remove a saved table view?
  phrasing_ops: 5
  slug: sciencelogic-table-view-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Templates are specially marked-up configurations that can be pushed to multiple devices, for instance during a large deployment of similarly configured devices. Each template can contain parameters, w
  name: ScienceLogic Template API
  phrasing_intents:
  - id: list_templates
    intent: List device backup templates
    question: Which device backup templates are available?
  - id: create_template
    intent: Create a template from a backup
    question: How do I create a template from a device backup?
  - id: get_template
    intent: Retrieve a template
    question: What variables does a specific template define?
  - id: update_template
    intent: Update a template
    question: Can I change the variables on an existing template?
  - id: delete_template
    intent: Delete a template
    question: How do I delete a template?
  - id: download_template
    intent: Download a template with variable values
    question: Can I download a template with variable values filled in?
  - id: push_template
    intent: Push a template to devices
    question: How do I push a template to a device?
  phrasing_ops: 7
  slug: sciencelogic-template-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Personal access tokens are used to authenticate requests to the API. Tokens are tied to the user that created them. All API operations undertaken via a personal access token are linked to the user acc
  name: ScienceLogic Token API
  phrasing_intents:
  - id: list_tokens
    intent: List compliance tokens
    question: Which compliance tokens have been issued?
  - id: create_token
    intent: Create a compliance token
    question: How do I create a new compliance token?
  - id: get_token
    intent: Retrieve a compliance token
    question: What is the value of a specific token?
  - id: update_token
    intent: Update a compliance token
    question: Can I change the description of an existing token?
  - id: delete_token
    intent: Delete a compliance token
    question: How do I revoke a compliance token?
  phrasing_ops: 5
  slug: sciencelogic-token-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: Device command and backup transcripts can be retrieved here.
  name: ScienceLogic Transcript API
  phrasing_intents:
  - id: list_transcripts
    intent: List compliance transcripts
    question: Which transcripts have been recorded for compliance review?
  - id: get_transcript
    intent: Retrieve a compliance transcript
    question: How do I read one transcript?
  phrasing_ops: 2
  slug: sciencelogic-transcript-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: 'Skylar Compliance supports three levels of user access: - **Admin:** Super User; has full control (can create/modify/delete devices and users, initiate backups/restores and change the appliance config'
  name: ScienceLogic User API
  phrasing_intents:
  - id: list_users
    intent: List users
    question: Which users are active in Skylar Compliance?
  - id: create_user
    intent: Create a user
    question: How do I create a new user with a password?
  - id: user_broadcast
    intent: Email a message to users
    question: Can I email a message to a list of users?
  - id: get_user
    intent: Get a user
    question: What role and permissions does a specific user have?
  - id: update_user
    intent: Update a user
    question: How do I change a user's password?
  - id: delete_user
    intent: Delete a user
    question: How do I remove a user account?
  - id: log_action
    intent: Log an action for a user
    question: Can I record an action taken by a user?
  - id: email_activation_link
    intent: Email a user their activation link
    question: How do I resend a new user's activation email?
  phrasing_ops: 8
  slug: sciencelogic-user-api
- baseURL: https://{appliance}/api/v2
  baseurl_source: declared
  description: For LDAP users to be able to login to Skylar Compliance, they need to be a member of a group and the group has to be added to Skylar Compliance (with domains and roles assigned). LDAP users inherit th
  name: ScienceLogic User/LDAP API
  phrasing_intents:
  - id: list_ldap_groups
    intent: List LDAP groups
    question: Which LDAP groups exist in the user directory?
  - id: create_ldap_group
    intent: Create an LDAP group
    question: How do I add a new group to the directory?
  - id: update_ldap_group
    intent: Update an LDAP group
    question: How do I change the roles assigned to an LDAP group?
  - id: delete_ldap_group
    intent: Delete an LDAP group
    question: How do I remove a group from the directory?
  phrasing_ops: 4
  slug: sciencelogic-user-ldap-api
- baseURL: https://{appliance}/gql
  baseurl_source: declared
  description: A file server represents a remote storage location that can be used for archiving Skylar Compliance, exporting backups and automated exports.
  name: ScienceLogic File Server API
  phrasing_intents:
  - id: list_fileservers
    intent: List file servers
    question: Which file servers are configured in my compliance file server?
  - id: create_fileserver
    intent: Create a file server
    question: How do I add a new file server for compliance file transfers?
  - id: get_fileserver
    intent: Retrieve a file server
    question: What connection method and location does a specific file server use?
  - id: update_fileserver
    intent: Update a file server
    question: Can I change the path or username on an existing file server?
  - id: delete_fileserver
    intent: Delete a file server
    question: How do I remove a file server I no longer use?
  - id: test_fileserver
    intent: Test a file server connection
    question: Can I check that a file server is reachable and can accept files before saving it?
  phrasing_ops: 6
  slug: sciencelogic-file-server-api
artifact_total: 94
asyncapis:
- description: ''
  name: Sciencelogic Webhooks
  slug: sciencelogic-webhooks
common:
- group: other
  href: https://artifacts.apis.io/sciencelogic/capabilities/sciencelogic-capability-edges.yml
  title: ScienceLogic Business Capability Map
  type: CapabilityMap
  url: capabilities/sciencelogic-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://sciencelogic.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sciencelogic.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sciencelogic.com/dev-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sciencelogic.com/skylar_compliance/api/5-6/api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sciencelogic.com/latest/Content/Web_Content_Dev_and_Integration/ScienceLogic_API/api_intro.htm
- group: company
  title: ''
  type: Blog
  url: https://sciencelogic.com/feed
- group: operate
  title: ''
  type: Support
  url: https://support.sciencelogic.com/s/
- group: operate
  title: ''
  type: Community
  url: https://community.sciencelogic.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ScienceLogic
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sciencelogic
- group: commercial
  title: ''
  type: Pricing
  url: https://sciencelogic.com/why-sciencelogic/pricing
- group: start
  title: ''
  type: SignUp
  url: https://sciencelogic.com/get-free-trial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sciencelogic.com/company/standard-terms-and-conditions-v20260116
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sciencelogic.com/company/legal
- group: auth
  href: https://artifacts.apis.io/sciencelogic/authentication/sciencelogic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sciencelogic-authentication.yml
- group: design
  href: https://artifacts.apis.io/sciencelogic/conventions/sciencelogic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sciencelogic-conventions.yml
- group: design
  href: https://artifacts.apis.io/sciencelogic/errors/sciencelogic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sciencelogic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sciencelogic/lifecycle/sciencelogic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sciencelogic-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sciencelogic/lifecycle/sciencelogic-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sciencelogic-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sciencelogic/changelog/sciencelogic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sciencelogic-changelog.yml
- group: design
  href: https://artifacts.apis.io/sciencelogic/data-model/sciencelogic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sciencelogic-data-model.yml
- group: design
  href: https://artifacts.apis.io/sciencelogic/conformance/sciencelogic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sciencelogic-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sciencelogic/conformance/sciencelogic-conformance.yml
  title: ''
  type: Compliance
  url: conformance/sciencelogic-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sciencelogic/security/sciencelogic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sciencelogic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sciencelogic/security/sciencelogic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sciencelogic-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sciencelogic/well-known/sciencelogic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sciencelogic-well-known.yml
- group: build
  href: https://artifacts.apis.io/sciencelogic/packages/sciencelogic-packages.yml
  title: ''
  type: Packages
  url: packages/sciencelogic-packages.yml
- group: agent
  href: https://artifacts.apis.io/sciencelogic/mcp/sciencelogic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sciencelogic-mcp.yml
- group: build
  href: https://artifacts.apis.io/sciencelogic/mcp/sciencelogic-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sciencelogic-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/sciencelogic/overlays/sciencelogic-skylar-compliance-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sciencelogic-skylar-compliance-overlay.yaml
- group: design
  href: https://artifacts.apis.io/sciencelogic/asyncapi/sciencelogic-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sciencelogic-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/sciencelogic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/sciencelogic/plans/sciencelogic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sciencelogic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sciencelogic/rate-limits/sciencelogic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sciencelogic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sciencelogic/finops/sciencelogic-finops.yml
  title: ''
  type: FinOps
  url: finops/sciencelogic-finops.yml
- group: agent
  href: https://artifacts.apis.io/sciencelogic/llms/sciencelogic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sciencelogic-llms.txt
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.sciencelogic.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/sciencelogic/terms/sciencelogic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sciencelogic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sciencelogic/privacy/sciencelogic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sciencelogic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sciencelogic/eligibility/sciencelogic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sciencelogic-eligibility.yml
created: '2026-03-27'
description: ScienceLogic is an AIOps and IT operations company whose ScienceLogic AI Platform — rebranded in 2026 as the Skylar family — covers infrastructure and application observability, network configuration and compliance, and workflow automation. Skylar One (formerly SL1) is the observability platform, with a REST API and a GraphQL API served from the customer's own Administration Portal, All-In-One Appliance or Database Server; ScienceLogic states that GraphQL is the forward path and that the REST API is now limited to bug fixes. Skylar Compliance (formerly Restorepoint, acquired by ScienceLogic) publishes a 314-operation OpenAPI 3.0 contract for configuration backup, change detection, compliance policy testing and device restore. Skylar Automation (formerly PowerFlow) handles ITSM and CMDB integration, and Skylar AI adds Advisor and Analytics on top. The ScienceLogic GitHub organization also publishes an MCP server that exposes read-only Skylar One and Skylar Compliance tools to
  AI agents. Products are deployed on customer appliances, SaaS, or private/public cloud, and are licensed per managed device per month.
finops:
- has_sources: true
  method: derived
  name: ScienceLogic Finops
  primary_unit: device/month*
  service_category: ''
  slug: sciencelogic-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sciencelogic.png
layout: provider
mcp_servers:
- description: 'A FastMCP server published by the ScienceLogic GitHub organization that gives AI agents access to ScienceLogic products through their existing APIs. It mounts two sub-servers in one process: Skylar Co'
  name: ScienceLogic MCP (mcp-sl)
  slug: sciencelogic-mcp-mcp-sl
modified: '2026-08-29'
name: ScienceLogic
nav: Providers
network: true
overview: 'ScienceLogic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 80 APIs, including Agent API, Agent/Debug API, Agent/Remote API, and 77 more. Tagged areas include AIOps, IT Operations, Observability, Monitoring, and Network Configuration Management.


  The ScienceLogic catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ScienceLogic''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 34 more developer resources.'
plans:
- name: ScienceLogic Plans Pricing
  plan_count: 6
  slug: sciencelogic-plans-pricing
- name: ScienceLogic Price Estimates
  plan_count: 0
  slug: sciencelogic-price-estimates
random_paper: 16
rate_limits:
- limit_count: 0
  name: ScienceLogic Rate Limits
  slug: sciencelogic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: ScienceLogic API Rules
  rule_count: 12
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 3
  slug: sciencelogic-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 54.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.77
  coverage:
    artifact_dirs: 40
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 13.6
    contract_quality: 55.2
    developer_ergonomics: 52.9
    discoverability: 63.3
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 56.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 76
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/sciencelogic/sciencelogic-2026-06-20T193537.png
security:
- kind: authentication
  name: ScienceLogic Authentication
  slug: sciencelogic-authentication
  summary_line: apiKey/openIdConnect · 3 schemes
- kind: domain-security
  name: ScienceLogic Domain Security
  slug: sciencelogic-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: ScienceLogic Trust Center
  slug: sciencelogic-trust-center
  summary_line: SOC 2, ISO 27001, CSA STAR
skill_count: 3
skills:
- name: sciencelogic-appliance-health-triage
  slug: sciencelogic-appliance-health-triage
  url: https://artifacts.apis.io/sciencelogic/skills/sciencelogic-appliance-health-triage.md
- name: sciencelogic-backup-diff-and-restore
  slug: sciencelogic-backup-diff-and-restore
  url: https://artifacts.apis.io/sciencelogic/skills/sciencelogic-backup-diff-and-restore.md
- name: sciencelogic-device-compliance-audit
  slug: sciencelogic-device-compliance-audit
  url: https://artifacts.apis.io/sciencelogic/skills/sciencelogic-device-compliance-audit.md
slug: sciencelogic
tags:
- AIOps
- IT Operations
- Observability
- Monitoring
- Network Configuration Management
- Compliance
- Automation
- Incident Management
website: https://sciencelogic.com
---
