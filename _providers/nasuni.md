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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 39.5
  scored_at: '2026-12-26'
api_count: 7
apis:
- baseURL: https://hostname/mobileapi/1
  baseurl_source: declared
  description: HTTP API providing programmatic access to the filesystem of a Nasuni Edge Appliance — create, read, update and delete files and folders, list shares, and read previous versions. Requires Mobile Access
  name: Nasuni Data API
  phrasing_intents:
  - id: getTelemetry
    intent: Get Global File Acceleration telemetry
    question: How fast is my NAS file acceleration network performing?
  phrasing_ops: 1
  slug: nasuni-data-api
- description: Hosted, OAuth 2.0-authenticated Model Context Protocol server that exposes the Nasuni Portal to AI clients (Claude, ChatGPT, Microsoft Copilot Studio) as roughly 40 tools spanning appliance and volume
  name: Nasuni Portal MCP Server
  slug: nasuni-portal-mcp-server
- baseURL: https://hostname/api/v1.2
  baseurl_source: declared
  description: The Account API from Nasuni — 4 operation(s) for account.
  name: Nasuni Account API
  phrasing_intents:
  - id: getAccountCloudCredentials
    intent: List cloud credentials
    question: Which cloud credentials are configured for my account?
  - id: getAccountCloudCredentialsByCredId
    intent: Get a cloud credential
    question: What are the details of one cloud credential?
  - id: getAccountCloudCredentialsByCredUuid
    intent: List cloud credentials by UUID
    question: Can I find cloud credentials using a credential UUID?
  - id: getAccountCloudCredentialsByCredUuidFilersByFilerSerial
    intent: Get a cloud credential on a filer
    question: Which cloud credential is attached to a specific filer?
  - id: patchAccountCloudCredentialsByCredUuidFilersByFilerSerial
    intent: Update a cloud credential on a filer
    question: Can I rotate the access key of a credential used by a filer?
  phrasing_ops: 5
  slug: nasuni-account-api
- baseURL: https://am1.portal.api.nasuni.com
  baseurl_source: declared
  description: The Account Management API from Nasuni — 3 operation(s) for account management.
  name: Nasuni Account Management API
  phrasing_intents:
  - id: get_account_information_account_get
    intent: Get my account profile
    question: What company name and phone number are on my NASuni account?
  - id: update_account_information_account_patch
    intent: Update my account profile
    question: How do I change the company name on my NASuni account?
  - id: get_account_license_account_license_get
    intent: Get my account license details
    question: What license type is my account on?
  - id: get_account_ai_activate_info_account_ai_activate_get
    intent: Get AI Activate limits and usage
    question: What are my AI Activate subscription limits?
  phrasing_ops: 4
  slug: nasuni-account-management-api
- baseURL: https://am1.portal.api.nasuni.com
  baseurl_source: declared
  description: The Activity Logs API from Nasuni — 2 operation(s) for activity logs.
  name: Nasuni Activity Logs API
  phrasing_intents:
  - id: get_records_activity_logs_records_get
    intent: List NASuni activity log records
    question: Which file system actions have been logged across my NASuni account?
  - id: get_record_activity_logs_records__record_id__get
    intent: Get one activity log record
    question: Can I look up a single activity log entry by its ID?
  phrasing_ops: 2
  slug: nasuni-activity-logs-api
- baseURL: https://am1.portal.api.nasuni.com
  baseurl_source: declared
  description: The AI Activate API from Nasuni — 5 operation(s) for ai activate.
  name: Nasuni AI Activate API
  phrasing_intents:
  - id: get_ai_activate_inventory_ai_activate_inventories__volume_id__get
    intent: Get one AI Activate inventory
    question: What is the status of AI Activate indexing for one volume?
  - id: get_ai_activate_inventories_ai_activate_inventories_get
    intent: List AI Activate inventories
    question: Which volumes in my account have AI Activate indexing?
  - id: create_ai_activate_inventory_ai_activate_inventories_post
    intent: Start AI Activate indexing for a volume
    question: How do I kick off AI Activate indexing for a volume?
  - id: get_ai_activate_indexes_ai_activate_indexes_get
    intent: List AI Activate content indexes
    question: What content indexes exist for my account?
  - id: create_ai_activate_index_ai_activate_indexes_post
    intent: Create an AI Activate content index
    question: How do I create a content index for a volume?
  - id: get_ai_activate_index_config_ai_activate_indexes__volume_id__get
    intent: Get an AI Activate index config
    question: What search configuration is set on an indexed volume?
  - id: create_ai_activate_index_config_ai_activate_indexes__volume_id__post
    intent: Set an AI Activate index config
    question: How do I set the search configuration for a volume?
  - id: update_ai_activate_index_config_ai_activate_indexes__volume_id__patch
    intent: Update an AI Activate index config
    question: Can I change the include and exclude paths on an existing index?
  phrasing_ops: 10
  slug: nasuni-ai-activate-api
- baseURL: https://hostname/api/v1.2
  baseurl_source: declared
  description: The Auth API from Nasuni — 5 operation(s) for auth.
  name: Nasuni Auth API
  phrasing_intents:
  - id: postAuthLogin
    intent: Log in with username and password
    question: How do I get an access token by logging in with my username and password?
  - id: postAuthLogout
    intent: Log out the current user
    question: How do I log out the user whose token I hold?
  - id: authorize_auth_token_post
    intent: Authenticate with a service key
    question: How do I get an access token using a service key and secret?
  - id: revoke_auth_token_delete
    intent: Revoke the current access token
    question: How do I invalidate the current access token and its refresh tokens?
  - id: refresh_auth_token_refresh_post
    intent: Refresh an expired access token
    question: How do I get a new access token when the old one expired?
  - id: mcp_authorize_auth_mcp_post
    intent: Issue an MCP-scoped token
    question: How do I mint a token scoped to the MCP service?
  phrasing_ops: 6
  slug: nasuni-auth-api
- baseURL: https://am1.portal.api.nasuni.com
  baseurl_source: declared
  description: The Cloud Credentials API from Nasuni — 5 operation(s) for cloud credentials.
  name: Nasuni Cloud Credentials API
  phrasing_intents:
  - id: get_cloud_credentials_cloud_credentials_get
    intent: List cloud credentials
    question: Which cloud credentials are configured for my appliances?
  - id: create_credential_cloud_credentials_post
    intent: Create a cloud credential
    question: How do I add a new cloud credential for an appliance?
  - id: get_cloud_credentials_credential_cloud_credentials__credential_id__get
    intent: Get a cloud credential
    question: What are the details of one cloud credential?
  - id: delete_cloud_credential_cloud_credentials__credential_id__delete
    intent: Delete a cloud credential
    question: How do I remove a cloud credential from an appliance?
  - id: update_credential_cloud_credentials__credential_id__patch
    intent: Update a cloud credential
    question: Can I change an existing cloud credential?
  - id: create_export_cloud_credentials_exports_post
    intent: Export cloud credentials
    question: How do I export all my cloud credentials to a file?
  - id: get_export_status_cloud_credentials_exports__request_id__get
    intent: Check a cloud credential export
    question: Has my cloud credential export finished?
  - id: download_file_cloud_credentials_files__file_id__get
    intent: Download a cloud credential export
    question: How do I download the exported cloud credentials file?
  phrasing_ops: 8
  slug: nasuni-cloud-credentials-api
- baseURL: https://am1.portal.api.nasuni.com
  baseurl_source: declared
  description: The Configuration API from Nasuni — 5 operation(s) for configuration.
  name: Nasuni Configuration API
  phrasing_intents:
  - id: get_sso_config_configuration_sso_get
    intent: Get the SSO configuration
    question: What SSO provider and keys are configured for my portal?
  - id: set_sso_config_configuration_sso_put
    intent: Set the SSO configuration
    question: How do I configure single sign-on for my portal?
  - id: get_web_access_sso_config_configuration_web_access_sso_get
    intent: Get the web access SSO configuration
    question: What SSO settings are used for web access?
  - id: set_web_access_sso_config_configuration_web_access_sso_put
    intent: Set the web access SSO configuration
    question: How do I configure single sign-on for web access?
  - id: delete_web_access_sso_config_configuration_web_access_sso_delete
    intent: Delete the web access SSO configuration
    question: How do I remove single sign-on from web access?
  - id: get_s3_edge_config_configuration_s3_edge_get
    intent: Get the S3 Edge configuration
    question: Which S3 buckets and keys are configured for S3 Edge?
  - id: set_s3_edge_config_configuration_s3_edge_post
    intent: Set the S3 Edge configuration
    question: How do I configure S3 Edge for my buckets?
  - id: delete_s3_edge_config_configuration_s3_edge_delete
    intent: Delete the S3 Edge configuration
    question: How do I remove the S3 Edge configuration?
  phrasing_ops: 12
  slug: nasuni-configuration-api
- baseURL: https://gfa-telemetry-us1.api.nasuni.com/v1
  baseurl_source: declared
  description: The Data API from Nasuni — 1 operation(s) for data.
  name: Nasuni Data API
  phrasing_intents:
  - id: getTelemetry
    intent: Get Global File Acceleration telemetry
    question: How fast is my NAS file acceleration network performing?
  phrasing_ops: 1
  slug: nasuni-data-api
- baseURL: https://am1.portal.api.nasuni.com
  baseurl_source: declared
  description: The Edge Appliances (Edge) API from Nasuni — 4 operation(s) for edge appliances (edge).
  name: Nasuni Edge Appliances (Edge) API
  phrasing_intents:
  - id: get_edges_edges_get
    intent: List Edge appliances
    question: Which Edge appliances are running in my account?
  - id: get_edges_edge_edges__edge_id__get
    intent: Get an Edge appliance
    question: What is the status of a specific Edge appliance?
  - id: get_edges_edge_fiq_edges__edge_id__services_fiq_get
    intent: Get an Edge's FIQ service config
    question: Is event forwarding enabled on an Edge's FIQ service?
  - id: update_edges_edge_fiq_edges__edge_id__services_fiq_patch
    intent: Enable or disable an Edge's FIQ service
    question: Can I turn off event forwarding from an Edge to File IQ?
  - id: get_edge_s3_edge_status_edges__edge_id__services_s3_edge_get
    intent: Get an Edge's S3 Edge status
    question: Is S3 Edge enabled on a particular Edge appliance?
  - id: update_edge_s3_edge_status_edges__edge_id__services_s3_edge_patch
    intent: Enable or disable an Edge's S3 Edge service
    question: Can I turn off S3 Edge access on an Edge appliance?
  phrasing_ops: 6
  slug: nasuni-edge-appliances-edge-api
- baseURL: https://am1.portal.api.nasuni.com
  baseurl_source: declared
  description: The File IQ Appliances (File IQ) API from Nasuni — 2 operation(s) for file iq appliances (file iq).
  name: Nasuni File IQ Appliances (File IQ) API
  phrasing_intents:
  - id: get_fiq_appliances_fiq_fiq_appliances__file_iq_serial__get
    intent: Get a File IQ appliance
    question: What is the status of a specific File IQ appliance?
  - id: update_fiq_appliances_fiq_fiq_appliances__file_iq_serial__patch
    intent: Enable or disable a File IQ appliance
    question: Can I turn a File IQ appliance on or off?
  - id: get_fiq_appliances_fiq_appliances_get
    intent: List File IQ appliances
    question: Which File IQ appliances are deployed?
  phrasing_ops: 3
  slug: nasuni-file-iq-appliances-file-iq-api
- baseURL: https://hostname/api/v1.2
  baseurl_source: declared
  description: The Filers API from Nasuni — 30 operation(s) for filers.
  name: Nasuni Filers API
  phrasing_intents:
  - id: getFilers
    intent: List all filers
    question: Which NAS filers are registered in my account?
  - id: getFilersByFilerSerial
    intent: Get a filer
    question: What are the settings of one specific filer?
  - id: patchFilersByFilerSerial
    intent: Update a filer's settings
    question: How do I change the description or status of a filer?
  - id: getFilersCifsclients
    intent: List filers with CIFS clients
    question: Which filers have CIFS clients connected to them?
  - id: getFilersByFilerSerialCifsclients
    intent: List CIFS clients on a filer
    question: Who is connected to a filer over CIFS?
  - id: getFilersCifslocks
    intent: List filers with CIFS file locks
    question: Which filers have CIFS file locks, and how many?
  - id: getFilersByFilerSerialCifslocks
    intent: List CIFS file locks on a filer
    question: Which files are locked on a filer by CIFS clients?
  - id: getFilersFtpclients
    intent: List filers with FTP clients
    question: Which filers have FTP clients connected to them?
  phrasing_ops: 41
  slug: nasuni-filers-api
- baseURL: https://am1.portal.api.nasuni.com
  baseurl_source: declared
  description: The Global File Accelerator (GFA) API from Nasuni — 2 operation(s) for global file accelerator (gfa).
  name: Nasuni Global File Accelerator (GFA) API
  phrasing_intents:
  - id: get_gfa_api_keys_gfa_api_keys_get
    intent: List GFA API keys
    question: Which API keys are registered for Global File Accelerator?
  - id: generate_gfa_api_key_gfa_api_keys_post
    intent: Generate a GFA API key
    question: How do I create a new API key for Global File Accelerator?
  - id: delete_gfa_api_key_gfa_api_keys__api_key__delete
    intent: Delete a GFA API key
    question: How do I revoke an old GFA API key?
  phrasing_ops: 3
  slug: nasuni-global-file-accelerator-gfa-api
- baseURL: https://am1.portal.api.nasuni.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Nasuni — 1 operation(s) for health.
  name: Nasuni Health API
  phrasing_intents:
  - id: get_health_get
    intent: Check the API health endpoint
    question: Is the NASuni API up and responding right now?
  phrasing_ops: 1
  slug: nasuni-health-api
- baseURL: https://am1.portal.api.nasuni.com
  baseurl_source: declared
  description: The IAM API from Nasuni — 13 operation(s) for iam.
  name: Nasuni IAM API
  phrasing_intents:
  - id: get_users_iam_users_get
    intent: List IAM users
    question: Who are the users in my NASuni IAM system?
  - id: get_user_iam_users__user_id__get
    intent: Get an IAM user
    question: What are the details of one IAM user?
  - id: get_user_roles_iam_users__user_id__roles_get
    intent: List a user's IAM roles
    question: Which roles does a user have?
  - id: get_roles_iam_roles_get
    intent: List IAM roles
    question: What roles exist in IAM?
  - id: create_role_iam_roles_post
    intent: Create an IAM role
    question: How do I create a new role with specific permissions?
  - id: duplicate_role_iam_roles_duplicate_post
    intent: Duplicate an IAM role
    question: Can I copy an existing role with a new name?
  - id: update_role_iam_roles__role_id__patch
    intent: Update an IAM role
    question: Can I rename an existing role?
  - id: delete_role_iam_roles__role_id__delete
    intent: Delete an IAM role
    question: How do I remove a role I no longer use?
  phrasing_ops: 21
  slug: nasuni-iam-api
- baseURL: https://hostname/api/v1.2
  baseurl_source: declared
  description: The Index API from Nasuni — 1 operation(s) for index.
  name: Nasuni Index API
  phrasing_intents:
  - id: getRoot
    intent: List top-level index endpoints
    question: What endpoints does the Nasuni index service expose at the root?
  phrasing_ops: 1
  slug: nasuni-index-api
- baseURL: https://am1.portal.api.nasuni.com
  baseurl_source: declared
  description: The Jobs API from Nasuni — 3 operation(s) for jobs.
  name: Nasuni Jobs API
  phrasing_intents:
  - id: get_jobs_jobs_get
    intent: List failed jobs
    question: Which failed jobs are still showing up on my NAS portal?
  - id: get_job_jobs__job_id__get
    intent: Get a job's state
    question: Has a particular job finished yet?
  - id: acknowledge_failed_job_jobs__job_id__acknowledge_post
    intent: Acknowledge a failed job
    question: How do I dismiss a failed job so it stops showing up?
  phrasing_ops: 3
  slug: nasuni-jobs-api
- baseURL: https://hostname/api/v1.2
  baseurl_source: declared
  description: The Messages API from Nasuni — 2 operation(s) for messages.
  name: Nasuni Messages API
  phrasing_intents:
  - id: getMessages
    intent: List sync messages
    question: What sync messages have been sent to the NAS?
  - id: getMessagesByMessageId
    intent: Get a sync message
    question: How do I read one sync message?
  - id: deleteMessagesByMessageId
    intent: Clear a sync message
    question: How do I clear a failed sync message?
  phrasing_ops: 3
  slug: nasuni-messages-api
- baseURL: https://hostname/api/v1.2
  baseurl_source: declared
  description: The Nasuni Data Service (NDS) API API from Nasuni — 3 operation(s) for nasuni data service (nds) api.
  name: Nasuni Data Service (NDS) API
  phrasing_intents:
  - id: list_containers__get
    intent: List Nasuni containers
    question: Which Nasuni Volumes are attached to my Data Service?
  - id: list_blobs___container___get
    intent: List blobs in a container
    question: What files are in a particular Nasuni Volume?
  - id: get_blob__container___blob__get
    intent: Download a blob
    question: How do I download a file from a Nasuni Volume?
  - id: get_blob__container___blob__head
    intent: Get blob properties
    question: What are the properties of a file in a Nasuni Volume?
  phrasing_ops: 4
  slug: nasuni-nasuni-data-service-nds-api-api
- baseURL: https://hostname/api/v1.2
  baseurl_source: declared
  description: The Nasuni Data Service (NDS) AWS API API from Nasuni — 2 operation(s) for nasuni data service (nds) aws api.
  name: Nasuni Data Service (NDS) AWS API
  phrasing_intents:
  - id: listObjectsV2
    intent: List objects in a bucket (V2)
    question: How do I list all files in a Nasuni volume using the V2 ListObjects call?
  - id: listObjects
    intent: List objects in a bucket (legacy V1)
    question: Is there an older ListObjects call that uses a marker instead of a continuation token?
  - id: headObject
    intent: Get an object's metadata
    question: What metadata is stored on a file in my volume?
  - id: getObject
    intent: Download an object's content
    question: How do I download the actual content of a file in a volume?
  phrasing_ops: 4
  slug: nasuni-nasuni-data-service-nds-aws-api-api
- baseURL: https://hostname/api/v1.2
  baseurl_source: declared
  description: The Notifications API from Nasuni — 3 operation(s) for notifications.
  name: Nasuni Notifications API
  phrasing_intents:
  - id: getNotifications
    intent: List admin notifications
    question: What system notifications have been sent to admins?
  - id: getNotificationsByNotificationId
    intent: Get one notification
    question: What does a single notification say?
  - id: get_notifications_notifications_get
    intent: List notifications with filters
    question: How do I see notifications for a specific date range?
  phrasing_ops: 3
  slug: nasuni-notifications-api
- baseURL: https://am1.portal.api.nasuni.com
  baseurl_source: declared
  description: '**Requires Premium Ops IQ license** (`ops-iq-premium`). The Ops IQ Telemetry API is available only to accounts with the Premium Ops IQ license bit enabled. Reach out to your Nasuni account team or Sup'
  name: Nasuni Ops IQ API
  phrasing_intents:
  - id: get_appliance_load_avg_telemetry_appliances__serial_number__load_average_post
    intent: Get an appliance's load average
    question: What is the load average on my appliance over the last hour?
  - id: get_appliance_cache_disk_io_time_telemetry_appliances__serial_number__cache_disk_io_time_post
    intent: Get cache disk I/O time for an appliance
    question: How long does cached data take to read on my appliance?
  - id: get_appliance_cache_disk_io_latency_telemetry_appliances__serial_number__cache_disk_io_latency_post
    intent: Get cache disk I/O latency for an appliance
    question: What is the average latency of cached disk reads on my appliance?
  - id: get_appliance_cache_disk_iops_telemetry_appliances__serial_number__cache_disk_iops_post
    intent: Get appliance cache disk IOPS telemetry
    question: How many IOPS is my appliance's cache disk writing?
  - id: get_appliance_cache_hits_misses_telemetry_appliances__serial_number__cache_hits_misses_post
    intent: Get cache hits and misses for an appliance
    question: What percentage of my appliance's reads hit the cache versus missed?
  - id: get_appliance_cache_utilization_telemetry_appliances__serial_number__cache_utilization_post
    intent: Get cache utilization for an appliance
    question: How full is the cache on my appliance?
  - id: get_appliance_cow_disk_iops_telemetry_appliances__serial_number__cow_disk_iops_post
    intent: Get CoW disk IOPS for an appliance
    question: How many IOPS are my CoW disks doing?
  - id: get_appliance_cow_disk_io_time_telemetry_appliances__serial_number__cow_disk_io_time_post
    intent: Get CoW disk I/O time for an appliance
    question: How long are CoW disk operations taking on my appliance?
  phrasing_ops: 27
  slug: nasuni-ops-iq-api
- baseURL: https://am1.portal.api.nasuni.com
  baseurl_source: declared
  description: The Portal API API from Nasuni — 1 operation(s) for portal api.
  name: Nasuni Portal API
  phrasing_intents:
  - id: ___options
    intent: Send a CORS preflight to the portal API
    question: What does a CORS preflight to the NASuni portal API return?
  phrasing_ops: 1
  slug: nasuni-portal-api-api
- baseURL: https://am1.portal.api.nasuni.com
  baseurl_source: declared
  description: The Serials API from Nasuni — 3 operation(s) for serials.
  name: Nasuni Serials API
  phrasing_intents:
  - id: get_serials_serials_get
    intent: List device serials
    question: Which NAS devices have a serial number in my account?
  - id: get_serial_serials__serial_id__get
    intent: Get a device serial
    question: What details are stored for a particular device serial?
  - id: update_serial_serials__serial_id__patch
    intent: Decommission a device serial
    question: How do I retire a NAS device by deactivating its serial?
  - id: update_serials_serial_auth_serials__serial_id__auth_code_patch
    intent: Generate a device serial's auth code
    question: How do I generate a new authorization code for a NAS device?
  - id: get_serials_serial_auth_serials__serial_id__auth_code_get
    intent: Get a device serial's auth code
    question: Where do I find the authorization code for a device serial?
  phrasing_ops: 5
  slug: nasuni-serials-api
- baseURL: https://am1.portal.api.nasuni.com
  baseurl_source: declared
  description: The Software API from Nasuni — 2 operation(s) for software.
  name: Nasuni Software API
  phrasing_intents:
  - id: get_downloads_software_downloads_get
    intent: List software downloads
    question: Where can I download the NASuni software for a given platform?
  - id: get_download_url_software_downloads__id__get
    intent: Get a software download URL
    question: How do I get the download link for a specific software release?
  phrasing_ops: 2
  slug: nasuni-software-api
- baseURL: https://am1.portal.api.nasuni.com
  baseurl_source: declared
  description: The UniFS As A Service (UaaS) API from Nasuni — 10 operation(s) for unifs as a service (uaas).
  name: Nasuni UniFS As A Service (UaaS) API
  phrasing_intents:
  - id: get_stacks_uaas_stacks_get
    intent: List UaaS stacks
    question: Which UaaS stacks exist in my account?
  - id: get_stack_uaas_stacks__stack_id__get
    intent: Get a UaaS stack
    question: What are the details of one UaaS stack?
  - id: update_stack_uaas_stacks__stack_id__patch
    intent: Update a UaaS stack
    question: Can I change the log level or retention on a UaaS stack?
  - id: get_stack_nds_uaas_stacks__stack_id__nds_get
    intent: Get NDS settings of a UaaS stack
    question: What Azure or AWS settings are configured for a UaaS stack's NDS?
  - id: update_nds_config_uaas_stacks__stack_id__nds_patch
    intent: Update NDS settings of a UaaS stack
    question: Can I enable NDS on a UaaS stack or change its Azure keys?
  - id: get_stack_volumes_uaas_stacks__stack_id__volumes_get
    intent: List volumes on a UaaS stack
    question: Which NDS-connected volumes are on a UaaS stack?
  - id: get_stack_volume_uaas_stacks__stack_id__volumes__volume_id__get
    intent: Get a volume on a UaaS stack
    question: What are the details of one volume on a UaaS stack?
  - id: add_stack_volume_uaas_stacks__stack_id__volumes__volume_id__post
    intent: Add a volume to a UaaS stack
    question: How do I register a new volume on a UaaS stack?
  phrasing_ops: 18
  slug: nasuni-unifs-as-a-service-uaas-api
- baseURL: https://am1.portal.api.nasuni.com
  baseurl_source: declared
  description: The Volume Connections API from Nasuni — 1 operation(s) for volume connections.
  name: Nasuni Volume Connections API
  phrasing_intents:
  - id: get_volume_connections_volume_connections_get
    intent: List volume connections
    question: Which NAS appliances are connected to my cloud volumes?
  phrasing_ops: 1
  slug: nasuni-volume-connections-api
- baseURL: https://hostname/api/v1.2
  baseurl_source: declared
  description: The Volumes API from Nasuni — 52 operation(s) for volumes.
  name: Nasuni Volumes API
  phrasing_intents:
  - id: getVolumes
    intent: List all volumes
    question: Which volumes exist in my Nasuni account?
  - id: postVolumes
    intent: Create a volume
    question: How do I create a new volume on a specific filer?
  - id: getVolumesByVolumeGuid
    intent: Get a volume
    question: What are the settings of one volume?
  - id: patchVolumesByVolumeGuid
    intent: Update a volume
    question: How do I rename a volume or change its quota?
  - id: getVolumesByVolumeGuidFilers
    intent: List a volume's filer settings
    question: What settings does a volume have on each of its filers?
  - id: getVolumesByVolumeGuidFilersByFilerSerial
    intent: Get a volume's settings on one filer
    question: What are the settings of a volume on a specific filer?
  - id: patchVolumesByVolumeGuidFilersByFilerSerial
    intent: Update a volume's settings on one filer
    question: How do I change the sync schedule of a volume on a single filer?
  - id: getVolumesFilersShares
    intent: List all shares across volumes and filers
    question: Which CIFS shares exist across all my volumes and filers?
  phrasing_ops: 76
  slug: nasuni-volumes-api
artifact_total: 46
asyncapis:
- description: ''
  name: Nasuni File Iq Alerts Webhooks
  slug: nasuni-file-iq-alerts-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.nasuni.com/feed/
- group: other
  href: https://artifacts.apis.io/nasuni/capabilities/nasuni-capability-edges.yml
  title: Nasuni Business Capability Map
  type: CapabilityMap
  url: capabilities/nasuni-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/nasuni/security/nasuni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nasuni-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nasuni/scopes/nasuni-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nasuni-scopes.yml
- group: auth
  href: https://artifacts.apis.io/nasuni/authentication/nasuni-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nasuni-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasuni.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.api.nasuni.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nasuni.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.api.nasuni.com/api/nmc/v120/reference/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nasuni.com/docs/nasuni-quick-start-guide
- group: operate
  title: ''
  type: Support
  url: https://www.nasuni.com/customers/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.nasuni.com/s/
- group: company
  title: ''
  type: Blog
  url: https://www.nasuni.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nasuni-labs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nasuni.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://portal.nasuni.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nasuni.com/legal/master-subscription-and-services-agreement-2026/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nasuni.com/legal/privacy-notice-2026/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.nasuni.com/
- group: auth
  href: https://artifacts.apis.io/nasuni/conformance/nasuni-conformance.yml
  title: ''
  type: Compliance
  url: conformance/nasuni-conformance.yml
- group: build
  href: https://artifacts.apis.io/nasuni/packages/nasuni-packages.yml
  title: ''
  type: Packages
  url: packages/nasuni-packages.yml
- group: build
  href: https://artifacts.apis.io/nasuni/packages/nasuni-packages.yml
  title: ''
  type: SDKs
  url: packages/nasuni-packages.yml
- group: agent
  href: https://artifacts.apis.io/nasuni/llms/nasuni-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nasuni-llms.txt
- group: other
  href: https://artifacts.apis.io/nasuni/overlays/nasuni-nmc-v1-2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nasuni-nmc-v1-2-overlay.yaml
- group: design
  href: https://artifacts.apis.io/nasuni/conformance/nasuni-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nasuni-conformance.yml
- group: design
  href: https://artifacts.apis.io/nasuni/errors/nasuni-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nasuni-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nasuni/lifecycle/nasuni-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nasuni-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nasuni/changelog/nasuni-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nasuni-changelog.yml
- group: design
  href: https://artifacts.apis.io/nasuni/conventions/nasuni-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nasuni-conventions.yml
- group: design
  href: https://artifacts.apis.io/nasuni/data-model/nasuni-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nasuni-data-model.yml
- group: design
  href: https://artifacts.apis.io/nasuni/asyncapi/nasuni-file-iq-alerts-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nasuni-file-iq-alerts-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/nasuni/json-schema/nasuni-file-iq-alert-webhook-payload.schema.json
  title: ''
  type: JSONSchema
  url: json-schema/nasuni-file-iq-alert-webhook-payload.schema.json
- group: agent
  href: https://artifacts.apis.io/nasuni/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/nasuni/plans/nasuni-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nasuni-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nasuni/rate-limits/nasuni-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nasuni-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/nasuni/security/nasuni-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nasuni-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/nasuni/mcp/nasuni-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nasuni-mcp.yml
- group: build
  href: https://artifacts.apis.io/nasuni/mcp/nasuni-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nasuni-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/nasuni/compliance/nasuni-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nasuni-compliance.yml
created: '2026-08-26'
description: 'Nasuni is an enterprise hybrid-cloud file data platform that consolidates distributed NAS and file servers into UniFS, a cloud-native global file system backed by customer-owned object storage (Azure Blob, Amazon S3, Google Cloud Storage and S3-compatible on-prem targets). Edge appliances cache hot data at each site while every version is written immutably to the cloud, delivering multi-site collaboration with Global File Lock and Global File Acceleration, continuous versioning, rapid ransomware recovery, and file data services for analytics and AI. Nasuni exposes a substantial programmable surface: the REST Nasuni Management Console (NMC) API for fleet, volume, share, snapshot and appliance management; the multi-region Nasuni Portal API for account, IAM, Ops IQ telemetry, UaaS and job orchestration; the Global File Acceleration Telemetry API; Nasuni Data Service (NDS) endpoints that present Nasuni volumes through Azure Blob- and Amazon S3-compatible interfaces; the Nasuni
  Data API for appliance filesystem access; and a hosted, OAuth 2.0 Portal MCP Server plus open-source local MCP servers that make the platform callable by AI agents.'
finops:
- has_sources: true
  method: derived
  name: Nasuni Finops
  primary_unit: ''
  service_category: ''
  slug: nasuni-finops
  template: true
image: https://www.nasuni.com/wp-content/uploads/2026/04/nasuni-featured-image-logo-540x283.png
json_schemas:
- name: Nasuni File IQ Alert Webhook Payload
  property_count: 6
  slug: nasuni-file-iq-alert-webhook-payload.schema
layout: provider
mcp_servers:
- description: ''
  name: Nasuni MCP servers
  slug: nasuni-mcp-servers
modified: '2026-10-06'
name: Nasuni
nav: Providers
network: true
overview: 'Nasuni publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Data API, Account API, Account Management API, and 26 more. Tagged areas include Company, File Storage, Hybrid Cloud, Object Storage, and Enterprise Storage.


  The Nasuni catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Nasuni''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: Nasuni Plans Pricing
  plan_count: 5
  slug: nasuni-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Nasuni Rate Limits
  slug: nasuni-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Nasuni API Rules
  rule_count: 66
  severity_counts:
    error: 42
    hint: 0
    info: 6
    warn: 18
  slug: nasuni-rules
scopes:
- name: Nasuni Scopes
  scope_count: 0
  slug: nasuni-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 58.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.44
  coverage:
    artifact_dirs: 36
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 58.0
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 61.4
  provenance:
    conformance: first-party
    contracts:
      callable: 77.8
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/nasuni/nasuni-2026-09-02T150723.png
security:
- kind: authentication
  name: Nasuni Authentication
  slug: nasuni-authentication
  summary_line: apiKey/http/oauth2 · 24 schemes
- kind: domain-security
  name: Nasuni Domain Security
  slug: nasuni-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nasuni Vulnerability Disclosure
  slug: nasuni-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Nasuni Trust Center
  slug: nasuni-trust-center
  summary_line: SOC 2 Type II, SOC 2 Type I, ISO 27001, HIPAA, CSA STAR
skill_count: 5
skills:
- name: nasuni-fleet-health-review
  slug: nasuni-fleet-health-review
  url: https://artifacts.apis.io/nasuni/skills/nasuni-fleet-health-review.md
- name: nasuni-nds-data-access
  slug: nasuni-nds-data-access
  url: https://artifacts.apis.io/nasuni/skills/nasuni-nds-data-access.md
- name: nasuni-ransomware-block-response
  slug: nasuni-ransomware-block-response
  url: https://artifacts.apis.io/nasuni/skills/nasuni-ransomware-block-response.md
- name: nasuni-share-provisioning
  slug: nasuni-share-provisioning
  url: https://artifacts.apis.io/nasuni/skills/nasuni-share-provisioning.md
- name: nasuni-volume-protection-audit
  slug: nasuni-volume-protection-audit
  url: https://artifacts.apis.io/nasuni/skills/nasuni-volume-protection-audit.md
slug: nasuni
tags:
- Company
- File Storage
- Hybrid Cloud
- Object Storage
- Enterprise Storage
- Data Management
- Backup and Recovery
- Ransomware Protection
- Infrastructure
- Observability
- MCP
- Agent-Native
website: https://www.nasuni.com/
---
