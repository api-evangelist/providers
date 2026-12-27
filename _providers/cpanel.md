---
access_model:
  confidence: high
  label: Paid licence · Self-serve signup · 15-day free trial
  onboarding: self-serve
  pricing: paid
  public: true
  source:
  - plans
  - pricing
  - authentication
  - sandbox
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
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: cPanel Agentic Access
  operation_count: 1282
  slug: cpanel-agentic-access
  summary_line: 1282 operations · 37 acting
api_count: 2
apis:
- description: cPanel API 2 is the legacy XML/JSON API for cPanel-user operations. cPanel marks the whole system deprecated on every function page and directs new development to UAPI, but it remains supported for ba
  name: cPanel API 2 (Legacy)
  slug: cpanel-api-2
- description: The Manage2 API automates cPanel LICENCE management for cPanel partners and direct licence holders — activating, reactivating, transferring and cancelling licences, changing a licence's IP address, ma
  name: Manage2 API
  slug: manage2
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The 360 Monitoring module for WHM API 1.
  name: cPanel 360 Monitoring API
  phrasing_intents:
  - id: register_server_with_360_monitoring
    intent: Register the server with 360 Monitoring
    question: How do I connect my server to 360 Monitoring?
  - id: set_360_agent_polling
    intent: Change 360 Monitoring agent polling
    question: How do I make the 360 Monitoring agent poll more often?
  phrasing_ops: 2
  slug: cpanel-360-monitoring-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: Accounts Creation / Accounts
  name: cPanel Account Creation API
  phrasing_intents:
  - id: Accounts-createacct
    intent: Create a cPanel account
    question: How do I create a new cPanel account with a custom domain and password?
  - id: Accounts-get_current_users_count
    intent: Count cPanel accounts on the server
    question: How many cPanel accounts are on my server right now?
  - id: Accounts-get_maximum_users
    intent: Get the server's account license limit
    question: What is the maximum number of cPanel accounts my license allows?
  - id: NameConflict-verify_new_username
    intent: Check a username for conflicts
    question: Is a username already taken before I create an account?
  phrasing_ops: 4
  slug: cpanel-account-creation-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Account Enhancement module for UAPI.
  name: cPanel Account Enhancements API
  phrasing_intents:
  - id: AccountEnhancements-has_enhancement
    intent: Check whether an account has an enhancement
    question: Does a cPanel account currently have a specific account enhancement assigned?
  - id: AccountEnhancements-list
    intent: List an account's assigned enhancements
    question: Which account enhancements are assigned to my cPanel account?
  - id: AccountEnhancements-assign_account_enhancement
    intent: Assign an enhancement to an account
    question: How do I assign an account enhancement to a cPanel account?
  - id: AccountEnhancements-create_account_enhancement
    intent: Create an account enhancement
    question: How do I create a new account enhancement?
  - id: AccountEnhancements-delete_account_enhancement
    intent: Remove an account enhancement
    question: How do I remove an account enhancement from the server?
  - id: AccountEnhancements-list_account_enhancements
    intent: List all account enhancements on the server
    question: What account enhancements exist on the server?
  - id: AccountEnhancements-modify_account_enhancement
    intent: Rename or re-ID an account enhancement
    question: Can I rename an account enhancement?
  - id: AccountEnhancements-unassign_account_enhancement
    intent: Remove an enhancement from an account
    question: How do I take an account enhancement away from a cPanel account?
  phrasing_ops: 8
  slug: cpanel-account-enhancements-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: Accounts / Account Management
  name: cPanel Account Management API
  phrasing_intents:
  - id: Accounts-get_homedir_roots
    intent: List home directory roots by free space
    question: Which home directory roots have the most free disk space?
  - id: Accounts-list_users
    intent: List root and cPanel accounts
    question: Which cPanel accounts and the root user are on the server?
  - id: Accounts-removeacct
    intent: Delete a cPanel or WHM account
    question: How do I delete a cPanel account?
  - id: Accounts-set_primary_domain_docroot
    intent: Change a cPanel account's primary domain document root
    question: How do I move a cPanel account's primary domain to a new document root?
  phrasing_ops: 4
  slug: cpanel-account-management-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Account Restoration module for WHM API 1.
  name: cPanel Account Restoration API
  phrasing_intents:
  - id: Transfers-restore_modules_summary
    intent: List backup modules available for restore
    question: Which backup modules can I restore from?
  - id: Backup-restore_queue_activate
    intent: Start the account restoration queue
    question: How do I kick off the queued account restorations?
  - id: Backup-restore_queue_add_task
    intent: Restore a user account from a backup
    question: How do I restore a cPanel account from a backup file?
  - id: Backup-restore_queue_clear_all_completed_tasks
    intent: Clear all completed restore tasks
    question: How do I remove every account that restored successfully from the queue?
  - id: Backup-restore_queue_clear_all_failed_tasks
    intent: Clear all failed restore tasks
    question: How do I clear every account that failed to restore from the queue?
  - id: Backup-restore_queue_clear_all_pending_tasks
    intent: Clear all pending restore tasks
    question: How do I remove every account still waiting to be restored?
  - id: Backup-restore_queue_clear_all_tasks
    intent: Clear every restore task from the queue
    question: How do I clear the entire restoration queue of all tasks?
  - id: Backup-restore_queue_clear_completed_task
    intent: Remove one completed restore task
    question: How do I remove a single account that restored successfully from the queue?
  phrasing_ops: 16
  slug: cpanel-account-restoration-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Accounts module for WHM API 1.
  name: cPanel Accounts API
  phrasing_intents:
  - id: Accounts-accountsummary
    intent: Get a summary of a cPanel account
    question: How much disk and bandwidth is a cPanel account using?
  - id: Accounts-get_upgrade_opportunities
    intent: List accounts nearing their resource limits
    question: Which accounts are close to running out of disk space?
  - id: Sys-has_digest_auth
    intent: Check whether Digest Authentication is enabled
    question: Is Digest Authentication turned on for a cPanel account?
  - id: Sys-has_mycnf_for_cpuser
    intent: Check whether a .my.cnf file exists
    question: Does a cPanel user have a MySQL configuration file in their home directory?
  - id: Accounts-listaccts
    intent: List cPanel accounts on the server
    question: What cPanel accounts exist on my server?
  - id: Accounts-massmodifyacct
    intent: Modify several cPanel accounts at once
    question: Can I change the disk quota on many accounts in one request?
  - id: Accounts-modifyacct
    intent: Update a single cPanel account
    question: How do I change the contact email on one cPanel account?
  - id: ACLS-myprivs
    intent: Show my cPanel account's system privileges
    question: What system privileges does my cPanel account have?
  phrasing_ops: 10
  slug: cpanel-accounts-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The AddonDomain module for UAPI.
  name: cPanel Addon Domain API
  phrasing_intents:
  - id: AddonDomain-addaddondomain
    intent: Create an addon domain
    question: How do I add a parked domain as an addon domain on my cPanel account?
  - id: AddonDomain-deladdondomain
    intent: Remove an addon domain
    question: How do I remove an addon domain from my account?
  - id: AddonDomain-listaddondomains
    intent: List addon domains
    question: Which domains on my account are addon domains?
  phrasing_ops: 3
  slug: cpanel-addondomain-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Server Administration module for WHM API 1.
  name: cPanel API Execution API
  phrasing_intents:
  - id: Other-batch
    intent: Run several WHM API 1 functions in one request
    question: How do I run multiple WHM API 1 functions in a single batch call?
  - id: CORSProxy-cors_proxy_get
    intent: Fetch a remote URL through a CORS proxy
    question: How do I fetch a website through a CORS proxy to avoid cross-origin errors?
  - id: Other-cpanel
    intent: Call a cPanel API or UAPI function
    question: How do I call a cPanel API function from WHM?
  - id: Cpanel-execute_remote_whmapi1_with_password
    intent: Run a WHM API 1 function on a remote server
    question: How do I run a WHM API 1 function on a remote server?
  - id: Cpanel-uapi_cpanel
    intent: Call a UAPI function through WHM
    question: How do I call a UAPI function through WHM instead of cPanel?
  phrasing_ops: 5
  slug: cpanel-api-execution-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: API Development Tools / Applications
  name: cPanel Applications API
  phrasing_intents:
  - id: Other-applist
    intent: List WHM API 1 functions
    question: Which WHM API 1 functions are available?
  phrasing_ops: 1
  slug: cpanel-applications-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Authentication module for WHM API 1.
  name: cPanel Authentication API
  phrasing_intents:
  - id: Tokens-api_token_create
    intent: Create a WHM API token
    question: How do I generate an API token for WHM so I can call WHM API 1 functions without a password?
  - id: Tokens-api_token_get_details
    intent: Look up an API token's details
    question: What privileges and expiration does a given API token have?
  - id: Tokens-api_token_list
    intent: List an account's API tokens
    question: Which API tokens exist on my WHM account?
  - id: Tokens-api_token_revoke
    intent: Revoke an API token
    question: How do I disable an API token so it can no longer be used?
  - id: Tokens-api_token_update
    intent: Update an API token's settings
    question: Can I rename an existing API token or change its privileges?
  - id: Authentication-disable_authentication_provider
    intent: Disable an identity provider for a service
    question: How do I turn off an external identity provider for cPanel or WHM?
  - id: Authentication-disable_failing_authentication_providers
    intent: Disable identity providers that failed to load
    question: How do I automatically disable identity providers that failed to load?
  - id: Authentication-enable_authentication_provider
    intent: Enable an identity provider for a service
    question: How do I turn on an external identity provider for WHM?
  phrasing_ops: 31
  slug: cpanel-authentication-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Backup module for UAPI.
  name: cPanel Backup API
  phrasing_intents:
  - id: Backup-fullbackup_to_ftp
    intent: Back up my account to an FTP server
    question: How do I back up my cPanel account to a remote FTP server?
  - id: Backup-fullbackup_to_homedir
    intent: Back up my account to my home directory
    question: Can I back up my account to my own home directory?
  - id: Backup-fullbackup_to_scp_with_key
    intent: Back up my account via SCP with an SSH key
    question: How do I back up my account to a remote server using an SSH private key?
  - id: Backup-fullbackup_to_scp_with_password
    intent: Back up my account via SCP with a password
    question: Can I back up my account to a remote server with a password instead of an SSH key?
  - id: Backup-list_backups
    intent: List my account's backup files
    question: Which backup files exist for my account?
  phrasing_ops: 5
  slug: cpanel-backup-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Backups module for WHM API 1.
  name: cPanel Backups API
  phrasing_intents:
  - id: Backup-backup_config_get
    intent: Get the backup configuration
    question: What backup destinations and retention settings are configured on my server?
  - id: Backup-backup_config_set
    intent: Update the backup configuration
    question: How do I change the daily backup retention from 3 to 7 days?
  - id: Backup-backup_date_list
    intent: List dates with backup files
    question: On which dates do backup files exist?
  - id: Backup-backup_destination_add
    intent: Add a backup destination
    question: How do I add a new backup destination for my server?
  - id: Backup-backup_destination_delete
    intent: Delete a backup destination
    question: How do I remove a backup destination I no longer use?
  - id: Backup-backup_destination_get
    intent: Get a backup destination's settings
    question: What settings does a specific backup destination have?
  - id: Backup-backup_destination_list
    intent: List backup destinations
    question: Which backup destinations are configured on my server?
  - id: Backup-backup_destination_set
    intent: Update a backup destination
    question: How do I change my backup destination settings?
  phrasing_ops: 27
  slug: cpanel-backups-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: Accounts / Bandwidth and Disk Quotas
  name: cPanel Bandwidth and Disk Quotas API
  phrasing_intents:
  - id: Accounts-editquota
    intent: Change a cPanel account's disk quota
    question: How do I give a cPanel account more disk space?
  - id: DiskUsage-get_disk_usage
    intent: Show disk usage for all cPanel accounts
    question: How much disk space are all my cPanel accounts using?
  - id: Bandwidth-limitbw
    intent: Change a cPanel account's bandwidth quota
    question: How do I cap a cPanel account's monthly bandwidth?
  - id: Quota-quota_enabled
    intent: Check whether disk quotas are enabled
    question: Are disk quotas turned on for any of my user accounts?
  - id: Bandwidth-showbw
    intent: Show a cPanel account's bandwidth usage
    question: How much bandwidth has a cPanel account used this month?
  phrasing_ops: 5
  slug: cpanel-bandwidth-and-disk-quotas-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Bandwidth module for UAPI.
  name: cPanel Bandwidth API
  phrasing_intents:
  - id: Bandwidth-get_enabled_protocols
    intent: List bandwidth protocols enabled on the server
    question: Which protocols does the server monitor for bandwidth usage?
  - id: Bandwidth-get_retention_periods
    intent: Get bandwidth data retention periods
    question: How long does the server keep bandwidth data?
  - id: Bandwidth-query
    intent: Get a cPanel account's bandwidth usage report
    question: How much bandwidth has a cPanel account used?
  phrasing_ops: 3
  slug: cpanel-bandwidth-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Batch module for UAPI.
  name: cPanel Batch API
  phrasing_intents:
  - id: Batch-strict
    intent: Run several UAPI calls in order
    question: Can I run multiple UAPI functions in one call?
  phrasing_ops: 1
  slug: cpanel-batch-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The BlockIP module for UAPI.
  name: cPanel Block IP API
  phrasing_intents:
  - id: BlockIP-add_ip
    intent: Block an IP address from my account
    question: How do I block a suspicious IP address from accessing my cPanel account?
  - id: BlockIP-remove_ip
    intent: Unblock an IP address
    question: How do I unblock an IP address I blocked by mistake?
  phrasing_ops: 2
  slug: cpanel-blockip-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The BoxTrapper module for UAPI.
  name: cPanel Box Trapper API
  phrasing_intents:
  - id: BoxTrapper-blacklist_messages
    intent: Block messages from a sender
    question: How do I stop BoxTrapper from delivering mail from a specific sender?
  - id: BoxTrapper-delete_messages
    intent: Delete messages from the BoxTrapper queue
    question: How do I permanently remove spam messages from BoxTrapper?
  - id: BoxTrapper-deliver_messages
    intent: Deliver messages from the BoxTrapper queue
    question: How do I release BoxTrapper-queued messages to the inbox?
  - id: BoxTrapper-get_allowlist
    intent: List BoxTrapper allowlist rules
    question: Which senders does BoxTrapper automatically deliver mail from?
  - id: BoxTrapper-get_blocklist
    intent: List BoxTrapper blocklist rules
    question: Which senders does BoxTrapper delete and notify?
  - id: BoxTrapper-get_configuration
    intent: Get BoxTrapper configuration
    question: What BoxTrapper settings are enabled on my email account?
  - id: BoxTrapper-get_email_template
    intent: Get a BoxTrapper email template
    question: What does BoxTrapper say when it blocks a sender?
  - id: BoxTrapper-get_forwarders
    intent: List BoxTrapper forwarders
    question: Which addresses does BoxTrapper forward messages to?
  phrasing_ops: 25
  slug: cpanel-boxtrapper-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Branding module for UAPI.
  name: cPanel Branding API
  phrasing_intents:
  - id: Branding-get_application_information
    intent: Get one app's branding info from dynamicui.conf
    question: How do I read the branding configuration for a single application?
  - id: Branding-get_applications
    intent: Get several apps' branding info from dynamicui.conf
    question: Can I fetch branding info for multiple applications at once?
  - id: Branding-get_available_applications
    intent: List the apps in the user's cPanel interface
    question: What applications and groups are available in my cPanel interface?
  - id: Branding-get_information_for_applications
    intent: Get app branding info from sitemap.json
    question: How do I read an application's branding info from sitemap.json?
  - id: Branding-include
    intent: Render a branding file from the active theme
    question: How do I render a branding file from the active theme?
  phrasing_ops: 5
  slug: cpanel-branding-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The CacheBuster module for UAPI.
  name: cPanel Cache Buster API
  phrasing_intents:
  - id: CacheBuster-read
    intent: Get the current cache buster ID
    question: What cache buster ID should I append to URLs to bust the browser cache?
  - id: CacheBuster-update
    intent: Generate a new cache buster ID
    question: How do I generate a new cache buster ID to force browsers to reload cached files?
  phrasing_ops: 2
  slug: cpanel-cachebuster-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Chkservd module for UAPI.
  name: cPanel Chkservd API
  phrasing_intents:
  - id: Chkservd-get_exim_ports
    intent: List ports Exim listens on
    question: Which ports does Exim listen on for outgoing mail?
  - id: Chkservd-get_exim_ports_ssl
    intent: Get Exim's SSL mail port
    question: Which port does Exim use for SSL-secured mail?
  phrasing_ops: 2
  slug: cpanel-chkservd-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Chrome module for UAPI.
  name: cPanel Chrome API
  phrasing_intents:
  - id: Chrome-get_dom
    intent: Get cPanel theme header and footer HTML
    question: How do I wrap my own page in the cPanel theme's header and footer?
  phrasing_ops: 1
  slug: cpanel-chrome-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The ClamScanner module provides methods for ClamAV® virus scans and disinfection.
  name: cPanel Clam Scanner API
  phrasing_intents:
  - id: ClamScanner-check_disinfection_status
    intent: Check disinfection progress
    question: Has the disinfection of my infected files finished?
  - id: ClamScanner-disinfect_files
    intent: Disinfect infected files
    question: How do I clean infected files found by a ClamAV scan?
  - id: ClamScanner-get_scan_paths
    intent: List directories a ClamAV scan can scan
    question: Which directories can I scan for viruses?
  - id: ClamScanner-get_scan_status
    intent: Check a ClamAV scan's progress
    question: Is my ClamAV scan still running?
  - id: ClamScanner-list_infected_files
    intent: List files found infected by ClamAV
    question: Which files did the ClamAV scan find infected?
  - id: ClamScanner-start_scan
    intent: Start a ClamAV virus scan
    question: How do I start a virus scan of my home directory?
  phrasing_ops: 6
  slug: cpanel-clamscanner-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: Server Administration / Configurations
  name: cPanel Configurations API
  phrasing_intents:
  - id: Cpanel-get_tweaksetting
    intent: Read a WHM tweak setting
    question: How do I read a single setting from WHM's Tweak Settings?
  - id: Cpanel-set_tweaksetting
    intent: Update a WHM tweak setting
    question: How do I change a setting in WHM's Tweak Settings?
  phrasing_ops: 2
  slug: cpanel-configurations-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The cPanel Analytics module for WHM API 1.
  name: cPanel cPanel Analytics API
  phrasing_intents:
  - id: Analytics-participate_in_analytics
    intent: Turn interface analytics on or off
    question: How do I send analytics data from the cPanel interface?
  phrasing_ops: 1
  slug: cpanel-cpanel-analytics-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: Server Information / cPanel Server Information
  name: cPanel cPanel Server Information API
  phrasing_intents:
  - id: Variables-get_server_information
    intent: Get server configuration settings
    question: Which applications and functionality are available on my server?
  phrasing_ops: 1
  slug: cpanel-cpanel-server-information-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The cPGreyList module for UAPI.
  name: cPanel C P Grey List API
  phrasing_intents:
  - id: cPGreyList-disable_all_domains
    intent: Disable greylisting for all domains
    question: How do I turn off greylisting for every domain on my account?
  - id: cPGreyList-disable_domains
    intent: Disable greylisting for selected domains
    question: How do I stop greylisting for just a few of my domains?
  - id: cPGreyList-enable_all_domains
    intent: Enable greylisting on all domains
    question: Can I switch greylisting on for every domain on my account at once?
  - id: cPGreyList-enable_domains
    intent: Enable greylisting for selected domains
    question: How do I turn on greylisting for just a few of my domains?
  - id: cPGreyList-has_greylisting_enabled
    intent: Check whether greylisting is enabled
    question: Is greylisting currently enabled on my account?
  - id: cPGreyList-list_domains
    intent: List greylisting status for domains
    question: Which of my domains have greylisting enabled?
  phrasing_ops: 6
  slug: cpanel-cpgreylist-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The cPHulk module for WHM API 1.
  name: cPanel C P Hulk API
  phrasing_intents:
  - id: cPHulk-batch_create_cphulk_records
    intent: Add many IPs to the cPHulk whitelist or blacklist
    question: How do I add a batch of IP addresses to the cPHulk blacklist?
  - id: cPHulk-cphulk_status
    intent: Check whether cPHulk is enabled
    question: Is the cPHulk login security service currently enabled?
  - id: cPHulk-create_cphulk_record
    intent: Add one IP to the cPHulk whitelist or blacklist
    question: How do I add a single IP address to the cPHulk whitelist?
  - id: cPHulk-delete_cphulk_record
    intent: Remove one IP from the cPHulk whitelist or blacklist
    question: How do I remove a single IP address from the cPHulk blacklist?
  - id: cPHulk-disable_cphulk
    intent: Disable cPHulk login security
    question: How do I turn off cPHulk login protection entirely?
  - id: cPHulk-enable_cphulk
    intent: Enable cPHulk login security
    question: How do I turn cPHulk login protection back on?
  - id: cPHulk-flush_cphulk_login_history
    intent: Clear all cPHulk login history
    question: How do I wipe every failed login record from cPHulk?
  - id: cPHulk-flush_cphulk_login_history_for_ips
    intent: Unblock specific IP addresses
    question: How do I unblock one IP address that cPHulk locked out?
  phrasing_ops: 17
  slug: cpanel-cphulk-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The CSVImport module for UAPI.
  name: cPanel CSV Import API
  phrasing_intents:
  - id: CSVImport-doimport
    intent: Import email accounts from a CSV file
    question: How do I import a batch of email accounts from a CSV file I already uploaded?
  phrasing_ops: 1
  slug: cpanel-csvimport-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Customizations module for WHM API 1.
  name: cPanel Customizations API
  phrasing_intents:
  - id: Customizations-delete_customizations
    intent: Delete Jupiter theme customization data
    question: How do I remove the Jupiter theme's logo or colors?
  - id: Customizations-retrieve_customizations
    intent: Get Jupiter theme customization data
    question: What logo and colors are set for the Jupiter theme?
  - id: Customizations-update_customizations
    intent: Set Jupiter theme customization data
    question: How do I set the Jupiter theme's logo and colors?
  phrasing_ops: 3
  slug: cpanel-customizations-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Databases module for WHM API 1.
  name: cPanel Databases API
  phrasing_intents:
  - id: Mysql-background_mysql_upgrade_checker_run
    intent: Check MySQL before upgrading to 8.0
    question: Can I check my MySQL configuration for compatibility before upgrading to 8.0?
  - id: Mysql-background_mysql_upgrade_status
    intent: Check a MySQL upgrade's status
    question: Has my background MySQL upgrade finished?
  - id: Mysql-current_mysql_version
    intent: Get the MySQL version
    question: Which version of MySQL or MariaDB is installed on my server?
  - id: DB-get_database_optimizations
    intent: List MySQL database optimizations
    question: What database optimizations are available for my MySQL server?
  - id: Mysql-installable_mysql_versions
    intent: List available MySQL versions
    question: Which MySQL and MariaDB versions can I install?
  - id: Mysql-latest_available_mysql_version
    intent: Get the latest MySQL version
    question: What is the newest MySQL or MariaDB version available?
  - id: DB-list_database_users
    intent: List MySQL database users
    question: Who are the MySQL users on my server?
  - id: DB-list_databases
    intent: List MySQL and PostgreSQL databases
    question: Which MySQL and PostgreSQL databases exist on my server?
  phrasing_ops: 27
  slug: cpanel-databases-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The DAV module for UAPI.
  name: cPanel DAV API
  phrasing_intents:
  - id: CPDAVD-add_delegate
    intent: Share a calendar with someone
    question: How do I let a colleague view my calendar?
  - id: CPDAVD-list_delegates
    intent: List calendar sharing
    question: Which calendars am I sharing with delegates?
  - id: CPDAVD-list_users
    intent: List CalDAV and CardDAV users
    question: Which users can use CalDAV and CardDAV?
  - id: CPDAVD-manage_collection
    intent: Create, update or delete a calendar or address book
    question: How do I create a new calendar for my team?
  - id: CPDAVD-remove_delegate
    intent: Remove someone's access to a calendar
    question: How do I stop someone from viewing my calendar?
  - id: CPDAVD-update_delegate
    intent: Change who a calendar is shared with
    question: How do I change the access level of a calendar share?
  - id: DAV-disable_shared_global_addressbook
    intent: Disable the shared global address book
    question: How do I turn off the shared global address book?
  - id: DAV-enable_shared_global_addressbook
    intent: Enable the shared global address book
    question: How do I turn on the shared global address book?
  phrasing_ops: 12
  slug: cpanel-dav-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The DCV module for UAPI.
  name: cPanel DCV API
  phrasing_intents:
  - id: DCV-check_domains_via_dns
    intent: Check DNS domain control validation
    question: Can I verify domain ownership by DNS TXT record?
  - id: DCV-check_domains_via_http
    intent: Check HTTP domain control validation
    question: Can I verify domain ownership by HTTP file?
  - id: DCV-ensure_domains_can_pass_dcv
    intent: Check if domains can pass DCV (deprecated)
    question: Is the older ensure_domains_can_pass_dcv function still supported?
  phrasing_ops: 3
  slug: cpanel-dcv-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The DirectoryIndexes module for UAPI.
  name: cPanel Directory Indexes API
  phrasing_intents:
  - id: DirectoryIndexes-get_indexing
    intent: Get directory indexing settings
    question: Is directory indexing on for a given directory?
  - id: DirectoryIndexes-list_directories
    intent: List indexing settings of subdirectories
    question: Which subdirectories of a directory have indexing enabled?
  - id: DirectoryIndexes-set_indexing
    intent: Set directory indexing settings
    question: How do I turn directory indexing on for a directory?
  phrasing_ops: 3
  slug: cpanel-directoryindexes-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The DirectoryPrivacy module for UAPI.
  name: cPanel Directory Privacy API
  phrasing_intents:
  - id: DirectoryPrivacy-add_user
    intent: Add a user to a password-protected directory
    question: How do I let a new person access a password-protected directory?
  - id: DirectoryPrivacy-configure_directory_protection
    intent: Turn password protection on or off for a directory
    question: How do I password-protect a directory on my account?
  - id: DirectoryPrivacy-delete_user
    intent: Remove a user from a protected directory
    question: How do I revoke someone's access to a protected directory?
  - id: DirectoryPrivacy-is_directory_protected
    intent: Check whether a directory is password protected
    question: Is a given directory on my account password protected?
  - id: DirectoryPrivacy-list_directories
    intent: List the privacy status of subdirectories
    question: Which subdirectories of a directory are password protected?
  - id: DirectoryPrivacy-list_users
    intent: List users authorized to access a protected directory
    question: Who has access to a password-protected directory?
  phrasing_ops: 6
  slug: cpanel-directoryprivacy-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The DirectoryProtection module for UAPI.
  name: cPanel Directory Protection API
  phrasing_intents:
  - id: DirectoryProtection-list_directories
    intent: List leech protection settings of directories
    question: Which subdirectories in my home directory have leech protection enabled?
  phrasing_ops: 1
  slug: cpanel-directoryprotection-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The DNS module for UAPI.
  name: cPanel DNS API
  phrasing_intents:
  - id: DNS-ensure_domains_reside_only_locally
    intent: Check if domains resolve only on this server
    question: Do my domains resolve exclusively to the server they're hosted on?
  - id: DNS-fetch_cpanel_generated_domains
    intent: List cPanel-generated subdomains
    question: Which proxy subdomains like webmail and mail does cPanel generate for a domain?
  - id: DNS-has_local_authority
    intent: Check whether local DNS is authoritative
    question: Is my local DNS server authoritative for a domain's records?
  - id: DNS-is_alias_available
    intent: Check ALIAS and ANAME record support
    question: Are ALIAS and ANAME DNS records supported on my server?
  - id: DNS-is_https_available
    intent: Check HTTPS record support
    question: Does my DNS support HTTPS records as defined in RFC 9460?
  - id: DNS-is_svcb_available
    intent: Check SVCB record support
    question: Is my DNS server set up to support SVCB records?
  - id: DNS-lookup
    intent: Look up DNS zone information for a domain
    question: What DNS zone information does a domain have?
  - id: DNS-mass_edit_zone
    intent: Edit a DNS zone with add, edit and remove
    question: Can I add, edit and remove several DNS records in one zone edit?
  phrasing_ops: 54
  slug: cpanel-dns-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The DNSSEC module for UAPI.
  name: cPanel DNSSEC API
  phrasing_intents:
  - id: DNSSEC-activate_zone_key
    intent: Activate a DNSSEC key
    question: How do I turn on a DNSSEC security key I already created?
  - id: DNSSEC-add_zone_key
    intent: Create a DNSSEC zone key
    question: How do I generate a DNSSEC key for a domain?
  - id: DNSSEC-deactivate_zone_key
    intent: Deactivate a DNSSEC key
    question: How do I turn off a DNSSEC key without deleting it?
  - id: DNSSEC-disable_dnssec
    intent: Disable DNSSEC on a domain
    question: How do I turn off DNSSEC for a domain?
  - id: DNSSEC-enable_dnssec
    intent: Enable DNSSEC on a domain
    question: How do I turn on DNSSEC for a domain?
  - id: DNSSEC-export_zone_dnskey
    intent: Export a domain's DNSKEY record
    question: How do I get the DNSKEY record value for a domain?
  - id: DNSSEC-export_zone_key
    intent: Export a DNSSEC security key
    question: How do I download a DNSSEC security key?
  - id: DNSSEC-fetch_ds_records
    intent: Get a domain's DS records
    question: How do I get the DS records for a domain to add at my registrar?
  phrasing_ops: 12
  slug: cpanel-dnssec-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Domain module for UAPI.
  name: cPanel Domain API
  phrasing_intents:
  - id: Domain-convert_temporary_to_registered
    intent: Convert a temporary domain to a registered domain
    question: How do I turn a temporary domain into a registered domain?
  - id: Domain-is_temporary_domain
    intent: Check whether a domain is temporary
    question: Is a given domain on my account a temporary domain?
  - id: Domain-rename_domain
    intent: Rename a primary, addon or alias domain
    question: How do I rename an addon or alias domain?
  - id: Domain-temporary_domain_is_disabled
    intent: Check whether temporary domains are disabled
    question: Are temporary domains disabled on this server?
  phrasing_ops: 4
  slug: cpanel-domain-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: Accounts / Domain Domain Information
  name: cPanel Domain Information API
  phrasing_intents:
  - id: ConvertAddon-convert_addon_fetch_conversion_details
    intent: Get details of an addon domain conversion job
    question: What are the details of a specific addon domain conversion job?
  - id: ConvertAddon-convert_addon_fetch_domain_details
    intent: Get additional data for an addon domain
    question: What additional data is available for an addon domain?
  - id: ConvertAddon-convert_addon_get_conversion_status
    intent: Check the status of an addon domain conversion
    question: Has my addon domain conversion finished?
  - id: ConvertAddon-convert_addon_initiate_conversion
    intent: Convert an addon domain into a cPanel account
    question: How do I turn an addon domain into a cPanel account?
  - id: ConvertAddon-convert_addon_list_addon_domains
    intent: List my addon domains
    question: Which addon domains do I have?
  - id: ConvertAddon-convert_addon_list_conversions
    intent: List addon domain conversions in progress
    question: Which addon domains are currently being converted?
  - id: Accounts-domainuserdata
    intent: Get user data for a domain
    question: What user data is stored for a domain?
  - id: Accounts-get_domain_info
    intent: Get information about all domains on the server
    question: What information is available for every domain on the server?
  phrasing_ops: 9
  slug: cpanel-domain-information-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The DomainInfo module for UAPI.
  name: cPanel Domain Info API
  phrasing_intents:
  - id: DomainInfo-domains_data
    intent: List all domains' hosting configuration
    question: What is the hosting configuration for every domain on my account?
  - id: DomainInfo-list_domains
    intent: List the account's domains
    question: Which domains does my cPanel account own?
  - id: DomainInfo-main_domain_builtin_subdomain_aliases
    intent: List built-in subdomain aliases
    question: What built-in subdomain aliases does my main domain have?
  - id: DomainInfo-primary_domain
    intent: Get the account's primary domain
    question: What is my cPanel account's primary domain?
  - id: DomainInfo-single_domain_data
    intent: Get one domain's hosting configuration
    question: What is the hosting configuration for a specific domain?
  phrasing_ops: 5
  slug: cpanel-domaininfo-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The DomainRecommendations module for UAPI.
  name: cPanel Domain Recommendations API
  phrasing_intents:
  - id: DomainRecommendations-domain_availability
    intent: Check if a domain is available
    question: Is the domain mybusiness.com still available for registration?
  - id: DomainRecommendations-domain_suggestions
    intent: Get domain name suggestions
    question: What domain names are available for my brand?
  - id: DomainRecommendations-get_store_config
    intent: Get the domain store configuration
    question: Which domain store is configured for domain recommendations?
  - id: DomainRecommendations-is_enabled
    intent: Check if domain recommendations are enabled
    question: Is the domain recommendations feature turned on?
  - id: DomainRecommendations-purchase_domain
    intent: Get a link to buy a domain
    question: Where do I buy a domain name that domain recommendations found?
  - id: DomainRecommendations-supported_tlds
    intent: List supported domain TLDs
    question: Which top-level domains can I register through the domain store?
  phrasing_ops: 6
  slug: cpanel-domainrecommendations-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The DynamicDNS module for UAPI.
  name: cPanel Dynamic DNS API
  phrasing_intents:
  - id: DynamicDNS-create
    intent: Create a Dynamic DNS domain
    question: How do I create a Dynamic DNS domain for my hostname?
  - id: DynamicDNS-delete
    intent: Delete a Dynamic DNS domain
    question: How do I remove a Dynamic DNS domain?
  - id: DynamicDNS-list
    intent: List Dynamic DNS domains
    question: Which Dynamic DNS domains do I have?
  - id: DynamicDNS-recreate
    intent: Rotate a Dynamic DNS domain's ID
    question: How do I get a new random ID for an existing Dynamic DNS domain?
  - id: DynamicDNS-set_description
    intent: Set a description on a Dynamic DNS domain
    question: How do I label a Dynamic DNS domain with a description?
  phrasing_ops: 5
  slug: cpanel-dynamicdns-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The EA4 module for UAPI.
  name: cPanel EA4 API
  phrasing_intents:
  - id: EA4-get_recommendations
    intent: Get EasyApache 4 configuration recommendations
    question: What EasyApache 4 configuration changes does cPanel recommend?
  phrasing_ops: 1
  slug: cpanel-ea4-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The EasyApache module for WHM API 1.
  name: cPanel Easy Apache API
  phrasing_intents:
  - id: EA4-ea4_get_additional_pkg_prefixes
    intent: List extra EasyApache 4 package prefixes
    question: Are there any package prefixes besides ea4?
  - id: EA4-ea4_get_currently_installed_packages
    intent: List installed EasyApache 4 packages
    question: Which EasyApache 4 packages are installed on this server?
  - id: EA4-ea4_list_profiles
    intent: List EasyApache 4 profiles
    question: What EasyApache 4 profiles are available?
  - id: EA4-ea4_metainfo
    intent: Read the EasyApache 4 meta info file
    question: What does the ea4-metainfo.json file contain?
  - id: EA4-ea4_recommendations
    intent: Get EasyApache 4 recommendations
    question: Are there any EasyApache 4 recommendations for my installed packages?
  - id: EA4-ea4_save_profile
    intent: Create an EasyApache 4 profile
    question: How do I create a custom EasyApache 4 profile?
  - id: EolPHPSites-eol_php_sites
    intent: Count domains on end-of-life PHP
    question: How many domains are still using end-of-life PHP versions?
  phrasing_ops: 7
  slug: cpanel-easyapache-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Email module for UAPI.
  name: cPanel Email API
  phrasing_intents:
  - id: Email-account_name
    intent: Get the current user's email account name
    question: What is my cPanel account's email address?
  - id: Email-add_auto_responder
    intent: Create an autoresponder for an email account
    question: How do I set up an autoresponder for a user's email?
  - id: Email-add_domain_forwarder
    intent: Forward all mail for a domain
    question: How do I forward every email address on a domain to another domain?
  - id: Email-add_forwarder
    intent: Forward an email address
    question: How do I forward a single email address to another address?
  - id: Email-add_list
    intent: Create a mailing list
    question: How do I create a Mailman mailing list?
  - id: Email-add_mailman_delegates
    intent: Add administrators to a mailing list
    question: How do I give mailing list admin privileges to users?
  - id: Email-add_pop
    intent: Create an email account
    question: How do I create a new email address?
  - id: Email-add_spam_filter
    intent: Set the spam score threshold for an account
    question: How do I change the spam score threshold for an email account?
  phrasing_ops: 92
  slug: cpanel-email-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: DNS / Email DNS Settings
  name: cPanel Email DNS Settings API
  phrasing_intents:
  - id: Email-add_mx
    intent: Create an MX record for a domain
    question: How do I point my domain's mail to a new mail server by adding an MX record?
  - id: Email-change_mx
    intent: Change an existing MX record
    question: How do I change the mail server an MX record points to?
  - id: Email-delete_mx
    intent: Delete an MX record
    question: How do I stop routing mail for a domain by deleting its MX record?
  - id: Email-list_mxs
    intent: List MX records for a domain
    question: What MX records are set up for my domain?
  phrasing_ops: 4
  slug: cpanel-email-dns-settings-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The EmailAuth module for UAPI.
  name: cPanel Email Auth API
  phrasing_intents:
  - id: EmailAuth-apply_dmarc
    intent: Apply a DMARC record to domains
    question: How do I publish a DMARC record for my domains?
  - id: EmailAuth-disable_dkim
    intent: Remove DKIM records from domains
    question: How do I stop DKIM signing for a domain?
  - id: EmailAuth-enable_dkim
    intent: Enable DKIM signing for domains
    question: How do I turn on DKIM signing for my domains?
  - id: EmailAuth-ensure_dkim_keys_exist
    intent: Ensure valid DKIM private keys exist
    question: How do I make sure each domain has a valid DKIM key?
  - id: EmailAuth-fetch_dkim_private_keys
    intent: Get a domain's DKIM private key
    question: Where do I get the private key used for DKIM signing?
  - id: EmailAuth-install_dkim_private_keys
    intent: Install existing DKIM private keys
    question: How do I install my own DKIM private key instead of generating one?
  - id: EmailAuth-install_spf_records
    intent: Install SPF records for domains
    question: How do I add a Sender Policy Framework record to a domain?
  - id: EmailAuth-remove_dmarc
    intent: Remove DMARC records from domains
    question: How do I remove the DMARC record from a domain?
  phrasing_ops: 12
  slug: cpanel-emailauth-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The ExternalAuthentication module for UAPI.
  name: cPanel External Authentication API
  phrasing_intents:
  - id: ExternalAuthentication-add_authn_link
    intent: Link an external identity provider to an account
    question: How do I connect a user's identity provider account to their cPanel login?
  - id: ExternalAuthentication-configured_modules
    intent: List configured external authentication providers
    question: Which external identity providers are configured on my server?
  - id: ExternalAuthentication-get_authn_links
    intent: List external authentication links on the account
    question: Which external identity provider links are attached to my account?
  - id: ExternalAuthentication-has_external_auth_modules_configured
    intent: Check whether external auth is enabled
    question: Is external authentication enabled for this user?
  - id: ExternalAuthentication-remove_authn_link
    intent: Unlink an external identity provider
    question: How do I unlink a user's identity provider account from cPanel?
  phrasing_ops: 5
  slug: cpanel-externalauthentication-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The ExtractInfo module for UAPI.
  name: cPanel Extract Info API
  phrasing_intents:
  - id: finish
    intent: Clear the extract run-state marker
    question: How do I clear the progress marker after an archive extract finishes?
  - id: progress
    intent: Track an archive extraction's progress
    question: How far along is my archive extraction?
  - id: start
    intent: Begin tracking an archive extract
    question: How do I start tracking progress for an archive extract?
  phrasing_ops: 3
  slug: cpanel-extractinfo-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Features module for UAPI.
  name: cPanel Features API
  phrasing_intents:
  - id: Features-get_feature_metadata
    intent: Get metadata about cPanel feature lists
    question: What details are available for each cPanel feature list?
  - id: Features-has_feature
    intent: Check whether a feature is available
    question: Does my cPanel account have access to a particular feature?
  - id: Features-has_features_like
    intent: Check whether features matching a pattern are enabled
    question: Are any features matching a pattern currently enabled?
  - id: Features-list_features
    intent: List all cPanel account features
    question: Which features are available on my cPanel account?
  - id: Features-list_features_like
    intent: Search enabled features by name
    question: Which enabled features match a given name pattern?
  phrasing_ops: 5
  slug: cpanel-features-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: cPanel Account Backups / File Restoration
  name: cPanel File Restoration API
  phrasing_intents:
  - id: Backup-restore_databases
    intent: Restore a database backup
    question: How do I restore a MySQL database from a backup file?
  - id: Backup-restore_email_filters
    intent: Restore email filters
    question: How do I restore my email filters from a backup?
  - id: Backup-restore_email_forwarders
    intent: Restore email forwarders
    question: How do I restore my email forwarders from a backup?
  - id: Backup-restore_files
    intent: Restore account files from a backup
    question: How do I restore my account's files from a backup?
  - id: Restore-directory_listing
    intent: List backup files in the home directory
    question: What backups are in my home directory?
  - id: Restore-get_users
    intent: List users with backup metadata
    question: Which of my reseller's users have backup metadata?
  - id: Restore-query_file_info
    intent: Find where a file or directory is backed up
    question: Where is a particular file stored in my backups?
  - id: Restore-restore_file
    intent: Restore a file or directory from a backup
    question: How do I restore a file from a daily backup?
  phrasing_ops: 8
  slug: cpanel-file-restoration-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Fileman module for UAPI.
  name: cPanel Fileman API
  phrasing_intents:
  - id: Fileman-autocompletedir
    intent: Autocomplete file and directory names
    question: What files and directories start with a given prefix in cPanel File Manager?
  - id: Fileman-copy_file
    intent: Copy a file or directory
    question: How do I duplicate a file or directory in cPanel File Manager?
  - id: Fileman-delete_file
    intent: Permanently delete a file or directory
    question: How do I permanently remove a file or directory from my account?
  - id: Fileman-empty_trash
    intent: Empty the account trash folder
    question: How do I clear out everything in my account's trash folder?
  - id: Fileman-get_file_content
    intent: Get a file's content
    question: How do I read the contents of a file in cPanel File Manager?
  - id: Fileman-get_file_information
    intent: Get information about a file or directory
    question: What are the permissions and MIME type of a file or directory?
  - id: Fileman-list_files
    intent: List files and directories in a folder
    question: What files and directories are in a given folder?
  - id: Fileman-move_file
    intent: Move a file or directory
    question: How do I move a file or directory to a different location?
  phrasing_ops: 14
  slug: cpanel-fileman-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The FTP module for UAPI.
  name: cPanel Ftp API
  phrasing_intents:
  - id: Ftp-add_ftp
    intent: Create an FTP account
    question: How do I create a new FTP account for a subdomain?
  - id: Ftp-allows_anonymous_ftp
    intent: Check whether anonymous FTP logins are allowed
    question: Is anonymous FTP login enabled on my account?
  - id: Ftp-allows_anonymous_ftp_incoming
    intent: Check whether anonymous uploads are allowed
    question: Can anonymous users upload files to my FTP?
  - id: Ftp-delete_ftp
    intent: Delete an FTP account
    question: How do I remove an FTP account?
  - id: Ftp-ftp_exists
    intent: Check whether an FTP account exists
    question: Does a particular FTP account already exist?
  - id: Ftp-get_ftp_daemon_info
    intent: Get extended FTP daemon information
    question: What extended information does the FTP daemon report?
  - id: Ftp-get_port
    intent: Get the FTP server port
    question: Which port does the FTP server use?
  - id: Ftp-get_quota
    intent: Get an FTP account's disk quota
    question: What disk quota is set on an FTP account?
  phrasing_ops: 20
  slug: cpanel-ftp-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The GPG module for UAPI.
  name: cPanel GPG API
  phrasing_intents:
  - id: GPG-delete_keypair
    intent: Delete a GPG key pair
    question: How do I remove a GPG key pair from my account?
  - id: GPG-export_public_key
    intent: Export a GPG public key
    question: Can I download the public part of a GPG key?
  - id: GPG-export_secret_key
    intent: Export a GPG secret key
    question: How do I export my GPG secret key?
  - id: GPG-generate_key
    intent: Generate a GPG key
    question: How do I create a new GPG key for my email?
  - id: GPG-import_key
    intent: Import a GPG key
    question: How do I import a GPG key from key data?
  - id: GPG-list_public_keys
    intent: List my GPG public keys
    question: Which GPG public keys do I have?
  - id: GPG-list_secret_keys
    intent: List my GPG secret keys
    question: Which GPG secret keys are stored on my account?
  phrasing_ops: 7
  slug: cpanel-gpg-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Greylisting module for WHM API 1.
  name: cPanel Greylisting API
  phrasing_intents:
  - id: cPGreyList-cpgreylist_is_server_netblock_trusted
    intent: Check whether the server's netblock is greylisted
    question: Is the server's own IP range trusted by greylisting?
  - id: cPGreyList-cpgreylist_list_entries_for_common_mail_provider
    intent: List greylisted IPs for a mail provider
    question: Which IP addresses does greylisting defer for a particular mail provider?
  - id: cPGreyList-cpgreylist_load_common_mail_providers_config
    intent: List greylisting's common mail providers
    question: Which email providers are on the greylisting common mail providers list?
  - id: cPGreyList-cpgreylist_save_common_mail_providers_config
    intent: Set greylisting trust for new mail providers
    question: Should greylisting automatically trust new mail providers added to the common list?
  - id: cPGreyList-cpgreylist_status
    intent: Get the greylisting status
    question: Is greylisting enabled on my server?
  - id: cPGreyList-cpgreylist_trust_entries_for_common_mail_provider
    intent: Trust a mail provider's IPs in greylisting
    question: How do I stop greylisting from deferring emails from a mail provider?
  - id: cPGreyList-cpgreylist_untrust_entries_for_common_mail_provider
    intent: Add a mail provider to greylisting non-trusted hosts
    question: How do I mark an email provider's IPs as not trusted so they are greylisted?
  - id: cPGreyList-create_cpgreylist_trusted_host
    intent: Add an IP to greylisting trusted hosts
    question: How do I stop greylisting from deferring emails from a specific IP?
  phrasing_ops: 15
  slug: cpanel-greylisting-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The ImageManager module for UAPI.
  name: cPanel Image Manager API
  phrasing_intents:
  - id: ImageManager-convert_file
    intent: Convert an image to another format
    question: How do I turn a JPEG into a PNG with Image Manager?
  - id: ImageManager-create_thumbnails
    intent: Create thumbnails of images
    question: How do I generate thumbnails of my images at a set percentage?
  - id: ImageManager-get_dimensions
    intent: Get an image's dimensions
    question: What are the width and height of an image?
  - id: ImageManager-resize_image
    intent: Resize an image to exact dimensions
    question: How do I resize an image to a specific width and height?
  phrasing_ops: 4
  slug: cpanel-imagemanager-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The InProductSurvey module for cPanel UAPI.
  name: cPanel In Product Survey API
  phrasing_intents:
  - id: InProductSurvey-get_in_product_survey_url
    intent: Get the in-product survey banner data
    question: Should the in-product survey banner show for the current user?
  - id: getGetInProductSurveyUrl
    intent: Get the in-product survey URL
    question: What is the link for the in-product survey banner?
  phrasing_ops: 2
  slug: cpanel-inproductsurvey-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Integration module for UAPI.
  name: cPanel Integration API
  phrasing_intents:
  - id: Integration-fetch_url
    intent: Get the URL of an integrated app
    question: Where do I get the login link for an integrated application?
  - id: Integration-create_integration_group
    intent: Create a group for integration links
    question: How do I group integration links in a cPanel interface?
  - id: Integration-create_integration_link
    intent: Add an integration link to cPanel
    question: How do I add a login link for a connected service in cPanel?
  - id: Integration-get_integration_link_user_config
    intent: Get a user's integration link config
    question: What URL and token does a user's integration link use?
  - id: Integration-list_integration_groups
    intent: List integration link groups
    question: Which groups hold integration links in a cPanel interface?
  - id: Integration-list_integration_links
    intent: List integration links
    question: Which integration links are in a cPanel interface?
  - id: Integration-remove_integration_group
    intent: Remove an integration link group
    question: How do I delete a group of integration links?
  - id: Integration-remove_integration_link
    intent: Remove an integration link
    question: How do I remove a login link from cPanel?
  phrasing_ops: 9
  slug: cpanel-integration-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The IP Addresses module for WHM API 1.
  name: cPanel IP Addresses API
  phrasing_intents:
  - id: Ips-addips
    intent: Add an IPv4 address to the server
    question: How do I add a new public IPv4 address to my server?
  - id: Ips-delip
    intent: Remove an IPv4 address from the server
    question: How do I remove an IP address from my server?
  - id: Ips-get_public_ip
    intent: Find the public IP for a private IP
    question: What public IP corresponds to a private IP on my NAT server?
  - id: Ips-get_shared_ip
    intent: Get the shared IP address of an account
    question: Which IP address does an account share with its sub-accounts?
  - id: IPv6-ipv6_disable_account
    intent: Disable IPv6 on an account
    question: How do I turn off IPv6 for an account?
  - id: IPv6-ipv6_enable_account
    intent: Assign an IPv6 address to accounts
    question: How do I give an account a dedicated IPv6 address?
  - id: IPv6-ipv6_range_add
    intent: Add an IPv6 address range to the server
    question: How do I add a new range of IPv6 addresses to the server?
  - id: IPv6-ipv6_range_edit
    intent: Rename or re-note an IPv6 range
    question: How do I rename an existing IPv6 address range?
  phrasing_ops: 16
  slug: cpanel-ip-addresses-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The LangPHP module for UAPI.
  name: cPanel Lang PHP API
  phrasing_intents:
  - id: LangPHP-php_get_domain_handler
    intent: Get a domain's PHP handler
    question: Which PHP handler is a domain using?
  - id: LangPHP-php_get_impacted_domains
    intent: List domains sharing a PHP config
    question: Which domains use the same PHP version as a given domain?
  - id: LangPHP-php_get_installed_versions
    intent: List installed PHP versions
    question: What PHP versions are installed on the server?
  - id: LangPHP-php_get_system_default_version
    intent: Get the system default PHP version
    question: What PHP version does the server default to?
  - id: LangPHP-php_get_vhost_versions
    intent: Get a virtual host's PHP version
    question: What PHP version is a virtual host running?
  - id: LangPHP-php_ini_get_user_basic_directives
    intent: Get a virtual host's basic PHP directives
    question: Which basic PHP directives are set for a virtual host?
  - id: LangPHP-php_ini_get_user_content
    intent: Get a virtual host's php.ini content
    question: What is in a virtual host's php.ini file?
  - id: LangPHP-php_ini_get_user_paths
    intent: Get php.ini file paths
    question: Where are the php.ini files for my domains located?
  phrasing_ops: 11
  slug: cpanel-langphp-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The LastLogin module for UAPI.
  name: cPanel Last Login API
  phrasing_intents:
  - id: LastLogin-get_last_or_current_logged_in_ip
    intent: Get the last login IP address
    question: Which IP address did the user last log in from?
  phrasing_ops: 1
  slug: cpanel-lastlogin-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Locale module for UAPI.
  name: cPanel Locale API
  phrasing_intents:
  - id: Locale-get_attributes
    intent: Get the current locale setting
    question: What locale is my cPanel account currently set to?
  - id: Locale-list_locales
    intent: List available interface languages
    question: Which interface languages can I choose for my cPanel account?
  - id: Locale-set_locale
    intent: Change the cPanel account locale
    question: How do I switch my cPanel interface to another language?
  phrasing_ops: 3
  slug: cpanel-locale-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The LogManager module for UAPI.
  name: cPanel Log Manager API
  phrasing_intents:
  - id: LogManager-delete_archive
    intent: Delete a log archive file
    question: How do I remove an old log archive file from my logs directory?
  - id: LogManager-get_settings
    intent: Get log archival settings
    question: What log archiving settings does my account use?
  - id: LogManager-list_archives
    intent: List archived log files
    question: Which log archive files do I have in my logs directory?
  - id: LogManager-list_error_logs
    intent: List a domain's PHP error logs
    question: Which PHP error log files exist for one of my domains?
  - id: LogManager-set_settings
    intent: Set log archival settings
    question: How do I turn on log archiving and set how many days to keep logs?
  - id: LogManager-view_error_log
    intent: Read a domain's PHP error log
    question: How do I read the last few lines of a PHP error log?
  phrasing_ops: 6
  slug: cpanel-logmanager-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Mail module for WHM API 1.
  name: cPanel Mail API
  phrasing_intents:
  - id: EmailAuth-apply_dmarc
    intent: Apply a DMARC record to a domain
    question: How do I put a DMARC record on my domain?
  - id: Exim-block_incoming_email_from_country
    intent: Block emails from a country
    question: How do I stop mail from a particular country?
  - id: Exim-block_incoming_email_from_domain
    intent: Block emails from a domain
    question: How do I stop mail from a specific sender domain?
  - id: EmailAuth-disable_dkim
    intent: Remove a domain's DKIM records
    question: How do I remove DKIM from a domain?
  - id: SSL-disable_mail_sni
    intent: Disable mail SNI (deprecated)
    question: Can I disable SNI mail services for my domains?
  - id: Exim-emailtrack_search
    intent: Search email delivery records
    question: How do I find email delivery failures on my server?
  - id: Exim-emailtrack_stats
    intent: Get email delivery statistics for an account
    question: How many emails has a cPanel account sent?
  - id: Exim-emailtrack_user_stats
    intent: Get email delivery stats for all users
    question: Can I see email delivery statistics for every user on the server?
  phrasing_ops: 51
  slug: cpanel-mail-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Mailboxes module for UAPI.
  name: cPanel Mailboxes API
  phrasing_intents:
  - id: Mailboxes-expunge_mailbox_messages
    intent: Mark messages in a mailbox as deleted
    question: How do I delete messages matching a Dovecot query in a mailbox?
  - id: Mailboxes-expunge_messages_for_mailbox_guid
    intent: Mark messages as deleted in a mailbox
    question: How do I permanently remove selected messages from a Roundcube mailbox?
  - id: Mailboxes-get_mailbox_status_list
    intent: Get mailbox sizes and GUIDs
    question: What is the size of each mailbox folder for my account?
  - id: Mailboxes-has_utf8_mailbox_names
    intent: Check if mailbox names use UTF-8
    question: Are my mailbox names currently encoded in UTF-8?
  - id: Mailboxes-set_utf8_mailbox_names
    intent: Turn UTF-8 mailbox names on or off in Webmail
    question: How do I get non-ASCII mailbox names to display correctly in Roundcube?
  phrasing_ops: 5
  slug: cpanel-mailboxes-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Market module for UAPI.
  name: cPanel Market API
  phrasing_intents:
  - id: Market-cancel_pending_ssl_certificate
    intent: Cancel a pending SSL certificate order
    question: How do I cancel a pending SSL certificate order before it's issued?
  - id: Market-create_shopping_cart
    intent: Add an SSL certificate to the shopping cart
    question: How do I add an SSL certificate to the shopping cart before placing the order?
  - id: Market-create_shopping_cart_non_ssl
    intent: Add a non-SSL product to the shopping cart
    question: How do I add a non-SSL product to the shopping cart?
  - id: Market-get_all_products
    intent: List all cPanel Market products
    question: Which products are available through the cPanel Market?
  - id: Market-get_build_cart_url
    intent: Build the shopping cart URL for a product
    question: How do I get the shopping cart URL for a product?
  - id: Market-get_certificate_status_details
    intent: Check the status of an SSL certificate request
    question: Has my SSL certificate been issued yet?
  - id: Market-get_completion_url
    intent: Get the product purchase completion URL
    question: Where does a user land after completing a product purchase?
  - id: Market-get_license_info
    intent: Get license info for a domain
    question: Is a license for a domain already saved in my session?
  phrasing_ops: 28
  slug: cpanel-market-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Mime module for UAPI.
  name: cPanel Mime API
  phrasing_intents:
  - id: Mime-add_handler
    intent: Add a MIME type handler for an extension
    question: How do I tell Apache to serve a file extension with a specific MIME handler?
  - id: Mime-add_hotlink
    intent: Protect files from hotlinking
    question: How do I stop other websites from linking directly to my images?
  - id: Mime-add_mime
    intent: Add a MIME type for an extension
    question: How do I make Apache serve a file extension with a new MIME type?
  - id: Mime-add_redirect
    intent: Add a redirect for a domain
    question: How do I redirect a whole domain to another URL?
  - id: Mime-delete_handler
    intent: Remove a MIME type handler
    question: How do I stop Apache from using a MIME type handler on an extension?
  - id: Mime-delete_hotlink
    intent: Remove hotlink protection
    question: How do I turn off hotlink protection for my site?
  - id: Mime-delete_mime
    intent: Remove a MIME type from Apache
    question: How do I stop Apache from serving a file type by its MIME type?
  - id: Mime-delete_redirect
    intent: Remove a redirect
    question: How do I remove a redirect from a domain?
  phrasing_ops: 14
  slug: cpanel-mime-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The ModSecurity module for UAPI.
  name: cPanel Mod Security API
  phrasing_intents:
  - id: ModSecurity-disable_all_domains
    intent: Turn off ModSecurity for every domain
    question: How do I disable ModSecurity across all of a cPanel account's domains at once?
  - id: ModSecurity-disable_domains
    intent: Turn off ModSecurity for selected domains
    question: How do I disable ModSecurity on just some of my domains?
  - id: ModSecurity-enable_all_domains
    intent: Turn on ModSecurity for all domains
    question: How do I re-enable ModSecurity on every domain at once?
  - id: ModSecurity-enable_domains
    intent: Turn on ModSecurity for selected domains
    question: How do I re-enable ModSecurity on just some of my domains?
  - id: ModSecurity-has_modsecurity_installed
    intent: Check whether ModSecurity is installed
    question: Is ModSecurity installed on this server?
  - id: ModSecurity-list_domains
    intent: List ModSecurity status for each domain
    question: What is the ModSecurity status of each of my domains?
  - id: ModSecurity-modsec_add_rule
    intent: Add a rule to a ModSecurity staging file
    question: How do I stage a new ModSecurity rule without deploying it?
  - id: ModSecurity-modsec_add_vendor
    intent: Add a vendor rule set to the server
    question: How do I add a vendor rule set from a YAML metadata URL?
  phrasing_ops: 44
  slug: cpanel-modsecurity-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Mysql module for UAPI.
  name: cPanel Mysql API
  phrasing_intents:
  - id: Mysql-add_host
    intent: Allow a remote host to access MySQL databases
    question: How do I let a remote server connect to my MySQL databases?
  - id: Mysql-add_host_note
    intent: Add a note about a remote MySQL host
    question: Can I annotate a remote MySQL server with a note?
  - id: Mysql-check_database
    intent: Check a MySQL database for errors
    question: Can I check my MySQL database for table errors?
  - id: Mysql-create_database
    intent: Create a MySQL database
    question: How do I create a new MySQL database?
  - id: Mysql-create_user
    intent: Create a MySQL database user
    question: How do I create a MySQL user with a password?
  - id: Mysql-delete_database
    intent: Delete a MySQL database
    question: How do I delete a MySQL database?
  - id: Mysql-delete_host
    intent: Revoke a remote MySQL host's access
    question: How do I block a remote server from accessing my databases?
  - id: Mysql-delete_user
    intent: Delete a MySQL user
    question: How do I remove a MySQL user from my cPanel account?
  phrasing_ops: 25
  slug: cpanel-mysql-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The NGINX Manager module for WHM API 1.
  name: cPanel NGINX Manager API
  phrasing_intents:
  - id: NGINXManager-nginxmanager_clear_cache
    intent: Clear a user's NGINX cache
    question: How do I clear the NGINX cache for a user?
  - id: NGINXManager-nginxmanager_get_cache_config_system
    intent: Get the system NGINX cache config
    question: What are the system-wide NGINX caching settings?
  - id: NGINXManager-nginxmanager_get_cache_config_users
    intent: Get a user's NGINX cache config
    question: How do I see one user's NGINX cache settings?
  - id: NGINXManager-nginxmanager_rebuild_cache_config
    intent: Rebuild a user's NGINX config
    question: How do I regenerate the NGINX configuration for a user?
  - id: NGINXManager-nginxmanager_reset_users_cache_config
    intent: Reset a user's NGINX config to defaults
    question: How do I reset a user's NGINX cache settings to the system defaults?
  - id: NGINXManager-nginxmanager_set_cache_config
    intent: Enable or disable NGINX caching
    question: How do I turn NGINX caching on or off for a user?
  phrasing_ops: 6
  slug: cpanel-nginx-manager-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The NginxCaching module for UAPI.
  name: cPanel Nginx Caching API
  phrasing_intents:
  - id: NginxCaching-clear_cache
    intent: Clear the NGINX cache
    question: How do I wipe all cached content from my NGINX cache?
  - id: NginxCaching-disable_cache
    intent: Disable the NGINX cache
    question: How do I turn off NGINX caching for my site?
  - id: NginxCaching-enable_cache
    intent: Enable the NGINX cache
    question: How do I turn NGINX caching back on?
  - id: NginxCaching-reset_cache_config
    intent: Reset the NGINX cache configuration
    question: How do I restore the NGINX cache to its default configuration?
  phrasing_ops: 4
  slug: cpanel-nginxcaching-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Notifications module for UAPI.
  name: cPanel Notifications API
  phrasing_intents:
  - id: Notifications-get_notifications_count
    intent: Count server notifications
    question: How many server-wide notifications are waiting on my account?
  phrasing_ops: 1
  slug: cpanel-notifications-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Packages module for WHM API 1.
  name: cPanel Packages API
  phrasing_intents:
  - id: Accounts-_getpkgextensionform
    intent: Get a hosting plan's package extension templates
    question: What package extension templates does a hosting plan use?
  - id: Accounts-add_override_features_for_user
    intent: Override cPanel account features
    question: How do I disable certain features for one cPanel account?
  - id: Packages-addpkg
    intent: Create a hosting plan
    question: How do I create a new hosting plan with a disk quota and email limits?
  - id: Packages-addpkgext
    intent: Add a package extension to a hosting plan
    question: How do I attach a package extension to a hosting plan?
  - id: Accounts-changepackage
    intent: Change a cPanel account's hosting plan
    question: How do I move an existing cPanel account to a different hosting plan?
  - id: FeatureLists-create_featurelist
    intent: Create or update a feature list
    question: How do I create a custom feature list for a reseller?
  - id: FeatureLists-delete_featurelist
    intent: Delete a feature list
    question: How do I delete a feature list I no longer use?
  - id: Packages-delpkgext
    intent: Remove a package extension from a hosting plan
    question: How do I detach a package extension from a hosting plan?
  phrasing_ops: 26
  slug: cpanel-packages-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Park module for UAPI.
  name: cPanel Park API
  phrasing_intents:
  - id: Park-listparkeddomains
    intent: List parked domains on the account
    question: Which domains are parked on my cPanel account?
  - id: Park-park
    intent: Park an alias domain on the account
    question: How do I alias a domain onto my cPanel account?
  - id: Park-unpark
    intent: Unpark an alias domain
    question: How do I remove a parked domain alias?
  phrasing_ops: 3
  slug: cpanel-park-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Parser module for UAPI.
  name: cPanel Parser API
  phrasing_intents:
  - id: Parser-firstfile_relative_uri
    intent: Get the first file's relative URI
    question: What is the relative path of the first file in the session?
  phrasing_ops: 1
  slug: cpanel-parser-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The PassengerApps module for UAPI.
  name: cPanel Passenger Apps API
  phrasing_intents:
  - id: PassengerApps-disable_application
    intent: Disable a Passenger app
    question: How do I stop a Passenger application from running on my account?
  - id: PassengerApps-edit_application
    intent: Update a Passenger app's settings
    question: How do I change the domain or path of a Passenger app?
  - id: PassengerApps-enable_application
    intent: Enable a Passenger app
    question: How do I turn a Passenger app back on after disabling it?
  - id: PassengerApps-ensure_deps
    intent: Install a Passenger app's dependencies
    question: How do I install the gems or node packages for a Passenger app?
  - id: PassengerApps-list_applications
    intent: List Passenger apps
    question: Which Passenger applications are registered on my account?
  - id: PassengerApps-register_application
    intent: Register a Passenger app
    question: How do I register a Passenger app so it can be enabled?
  - id: PassengerApps-unregister_application
    intent: Unregister a Passenger app
    question: How do I unregister a Passenger app without deleting it?
  phrasing_ops: 7
  slug: cpanel-passengerapps-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The PasswdStrength module for UAPI.
  name: cPanel Passwd Strength API
  phrasing_intents:
  - id: PasswdStrength-get_required_strength
    intent: Get the minimum password strength for an app
    question: What is the minimum password strength required for an application?
  phrasing_ops: 1
  slug: cpanel-passwdstrength-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: Accounts / Passwords
  name: cPanel Passwords API
  phrasing_intents:
  - id: Accounts-forcepasswordchange
    intent: Force users to change their password at next login
    question: How do I make a user change their password the next time they log in?
  - id: Accounts-get_password_strength
    intent: Measure how strong a password is
    question: How strong is a given password?
  - id: Sys-passwd
    intent: Change a cPanel account password
    question: How do I change a cPanel account's password?
  phrasing_ops: 3
  slug: cpanel-passwords-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Personalization module for UAPI.
  name: cPanel Personalization API
  phrasing_intents:
  - id: Personalization-get
    intent: Read NVData settings
    question: How do I read a custom setting stored in my cPanel NVData file?
  - id: Personalization-set
    intent: Save NVData settings
    question: How do I save a custom setting to my NVData file?
  phrasing_ops: 2
  slug: cpanel-personalization-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: PHP recommendations
  name: cPanel PHP API
  phrasing_intents:
  - id: EA4-get_php_recommendations
    intent: Get recommended PHP versions
    question: Which PHP versions does EasyApache 4 recommend for my server?
  - id: PHP-php_get_handlers
    intent: List PHP handlers on the system
    question: Which PHP handlers are available on my server?
  - id: PHP-php_get_impacted_domains
    intent: List domains using a PHP configuration
    question: Which domains use the system default PHP version?
  - id: PHP-php_get_installed_versions
    intent: List installed PHP versions
    question: What PHP versions are installed on my server?
  - id: PHP-php_get_system_default_version
    intent: Get the system default PHP version
    question: What PHP version is set as the system default?
  - id: PHP-php_get_vhost_versions
    intent: Get PHP version of every virtual host
    question: What PHP version is each of my virtual hosts running?
  - id: PHP-php_get_vhosts_by_version
    intent: List virtual hosts using a PHP version
    question: Which domains run PHP 7.4?
  - id: PHP-php_ini_get_content
    intent: Get a PHP version's php.ini contents
    question: What does the php.ini file look like for a PHP version?
  phrasing_ops: 15
  slug: cpanel-php-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: Web Server Configuration / PHP-FPM
  name: cPanel PHP FPM API
  phrasing_intents:
  - id: PHP-convert_all_domains_to_fpm
    intent: Enable PHP-FPM on every domain
    question: How do I switch all my domains to PHP-FPM at once?
  - id: PHP-get_fpm_count_and_utilization
    intent: Check PHP-FPM workload data
    question: How many PHP-FPM processes are running and how much RAM are they using?
  - id: PHP-is_conversion_in_progress
    intent: Check whether PHP-FPM conversion is running
    question: Is the server still converting domains to PHP-FPM?
  - id: PHP-php_fpm_config_get
    intent: Get PHP-FPM pool and INI settings
    question: What PHP-FPM pool and INI settings does a domain use?
  - id: PHP-php_fpm_config_set
    intent: Set PHP-FPM pool and INI settings
    question: How do I change the PHP-FPM pool settings for a domain?
  - id: PHP-php_get_default_accounts_to_fpm
    intent: Check PHP-FPM default for new accounts
    question: Is PHP-FPM enabled by default on new cPanel accounts?
  - id: PHP-php_get_old_fpm_flag
    intent: Check whether PHP-FPM is preconfigured
    question: Does this server have a preconfigured PHP-FPM setup?
  - id: PHP-php_set_default_accounts_to_fpm
    intent: Set PHP-FPM default for new accounts
    question: How do I make new accounts use PHP-FPM by default?
  phrasing_ops: 9
  slug: cpanel-php-fpm-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The plugin-based features module for WHM API 1.
  name: cPanel Plugin-Based Features API
  phrasing_intents:
  - id: is_ready
    intent: Check whether a plugin feature is ready
    question: Is a plugin-based feature installed and ready to use on my server?
  - id: local_disable
    intent: Locally disable a plugin feature
    question: How do I turn off a plugin-based feature on the server?
  - id: local_enable
    intent: Enable a plugin feature locally
    question: How do I turn on a cPanel or WHM plugin feature on the server?
  phrasing_ops: 3
  slug: cpanel-plugin-based-features-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Plugins module for UAPI.
  name: cPanel Plugins API
  phrasing_intents:
  - id: Plugins-can_show_promotions
    intent: Check whether plugin promotions show
    question: Are plugin promotions enabled in cPanel?
  - id: Plugins-create_user
    intent: Create a third-party user
    question: How do I create a user for a third-party service?
  phrasing_ops: 2
  slug: cpanel-plugins-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Postgresql module for UAPI.
  name: cPanel Postgresql API
  phrasing_intents:
  - id: Postgresql-create_database
    intent: Create a PostgreSQL database
    question: How do I create a new PostgreSQL database for my account?
  - id: Postgresql-create_user
    intent: Create a PostgreSQL user
    question: How do I create a database user for my PostgreSQL database?
  - id: Postgresql-delete_database
    intent: Delete a PostgreSQL database
    question: How do I drop a PostgreSQL database I no longer need?
  - id: Postgresql-delete_user
    intent: Delete a PostgreSQL user
    question: How do I remove a database user from my account?
  - id: Postgresql-get_restrictions
    intent: Get PostgreSQL name length limits
    question: What are the maximum lengths for PostgreSQL database and user names?
  - id: Postgresql-grant_all_privileges
    intent: Grant all privileges on a database to a user
    question: How do I give a user full access to a PostgreSQL database?
  - id: Postgresql-list_databases
    intent: List PostgreSQL databases
    question: Which PostgreSQL databases exist on my account?
  - id: Postgresql-list_users
    intent: List PostgreSQL users
    question: Who are the database users on my account?
  phrasing_ops: 14
  slug: cpanel-postgresql-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Pushbullet module for UAPI.
  name: cPanel Pushbullet API
  phrasing_intents:
  - id: Pushbullet-send_test_message
    intent: Test a Pushbullet access token
    question: How do I check that my Pushbullet access token actually works?
  phrasing_ops: 1
  slug: cpanel-pushbullet-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Quota module for UAPI.
  name: cPanel Quota API
  phrasing_intents:
  - id: Quota-get_local_quota_info
    intent: Get the local disk quota
    question: How much disk space does my account have on the server I'm running on?
  - id: Quota-get_quota_info
    intent: Get the account's disk quota
    question: What is my cPanel account's total disk quota?
  phrasing_ops: 2
  slug: cpanel-quota-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Resellers module for UAPI.
  name: cPanel Resellers API
  phrasing_intents:
  - id: Resellers-list_accounts
    intent: List a reseller's cPanel accounts
    question: Which cPanel accounts does a particular reseller own?
  - id: Resellers-acctcounts
    intent: Get a reseller's account totals and limits
    question: How many accounts does a reseller have, and how many are suspended?
  - id: PublicContact-get_public_contact
    intent: Get an account's public contact info
    question: What public contact name and URL are set on my account?
  - id: Resellers-getresellerips
    intent: List a reseller's available IP addresses
    question: Which IP addresses can a reseller use for new accounts?
  - id: AccountEnhancements-list_enhancement_limits
    intent: List a reseller's account enhancement limits
    question: What account enhancement limits does a reseller have?
  - id: ACLS-listacls
    intent: List all access control lists and their privileges
    question: Which ACLs exist on the server and what privileges do they grant?
  - id: Resellers-listresellers
    intent: List all reseller accounts on the server
    question: Who are the reseller accounts on my server?
  - id: Resellers-resellerstats
    intent: Get a reseller's account statistics
    question: How many accounts does a reseller have, and how many are suspended or deleted?
  phrasing_ops: 22
  slug: cpanel-resellers-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The RPM module for WHM API 1.
  name: cPanel RPM API
  phrasing_intents:
  - id: RPMVersions-delete_rpm_version
    intent: Remove an RPM version from rpm.versions
    question: How do I remove a specific RPM version from the rpm.versions configuration?
  - id: RPMVersions-edit_rpm_version
    intent: Update an RPM version in rpm.versions
    question: How do I change the version of an RPM listed in rpm.versions?
  - id: RPMVersions-get_rpm_version_data
    intent: List available RPM packages
    question: Which RPM packages are available for a given key?
  - id: Plugins-install_rpm_plugin
    intent: Install a WHM plugin RPM
    question: How do I install a WHM plugin RPM package?
  - id: RPMVersions-list_rpms
    intent: List required but uninstalled RPMs
    question: Which RPM packages does the server need but hasn't installed yet?
  - id: PackageManager-package_manager_fixcache
    intent: Repair yum cache issues
    question: How do I fix yum cache problems on the server?
  - id: PackageManager-package_manager_get_build_log
    intent: Get an RPM build log
    question: Where can I read the build log for a package installation?
  - id: PackageManager-package_manager_get_package_info
    intent: Get information about an RPM package
    question: What information is available about a specific RPM package?
  phrasing_ops: 14
  slug: cpanel-rpm-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Script Hooks module for WHM API 1.
  name: cPanel Script Hooks API
  phrasing_intents:
  - id: Hooks-delete_hook
    intent: Delete a script hook
    question: How do I remove a script hook from WHM?
  - id: Hooks-edit_hook
    intent: Edit a script hook
    question: How do I change the script a hook runs?
  - id: Hooks-list_hooks
    intent: List script hooks
    question: Which script hooks are installed on my server?
  - id: Hooks-reorder_hooks
    intent: Reorder script hooks
    question: How do I change the order script hooks run in?
  phrasing_ops: 4
  slug: cpanel-script-hooks-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Security module for WHM API 1.
  name: cPanel Security API
  phrasing_intents:
  - id: Security-fetch_security_advice
    intent: Run a cPanel Security Advisor scan
    question: What security issues does the Security Advisor find on my server?
  - id: Security-getminimumpasswordstrengths
    intent: Get minimum password strength settings
    question: What is the minimum password length for new cPanel accounts?
  - id: Security-setminimumpasswordstrengths
    intent: Set minimum password strength for accounts
    question: How do I require stronger passwords for new cPanel accounts?
  phrasing_ops: 3
  slug: cpanel-security-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Server Administration module for WHM API 1.
  name: cPanel Server Administration API
  phrasing_intents:
  - id: ClusterServer-add_configclusterserver
    intent: Add a server to a configuration cluster
    question: How do I add a remote server to a configuration cluster?
  - id: Sys-configurebackgroundprocesskiller
    intent: Configure the background process killer
    question: How do I tell the background process killer which processes to stop?
  - id: Services-configureservice
    intent: Enable or disable a service
    question: How do I turn off a service on my server?
  - id: Session-create_user_session
    intent: Create a temporary session for a third-party app
    question: How can I let a billing system log in to WHM without storing the password?
  - id: ClusterServer-delete_configclusterserver
    intent: Remove a server from a configuration cluster
    question: How do I remove a server from a configuration cluster?
  - id: Services-enable_monitor_all_enabled_services
    intent: Enable monitoring for all enabled services
    question: How do I start monitoring every service that is already enabled?
  - id: ConnectedApplications-fetch_connected_application
    intent: Get connection info for a connected app
    question: How do I retrieve the API tokens and keys stored for an application that has access to my server?
  - id: Cpanel-force_dedistribution_from_node
    intent: Convert distributed accounts to the local server
    question: How do I fix distributed accounts when their child node goes offline?
  phrasing_ops: 66
  slug: cpanel-server-administration-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The ServiceProxy module for UAPI.
  name: cPanel Service Proxy API
  phrasing_intents:
  - id: ServiceProxy-get_service_proxy_backends
    intent: Get a cPanel account's service proxying setup
    question: Which server handles a cPanel account's service proxy requests?
  - id: ServiceProxy-set_service_proxy_backends
    intent: Set a cPanel account's service proxying
    question: How do I route a cPanel account's service proxy requests to a different server?
  - id: ServiceProxy-unset_all_service_proxy_backends
    intent: Remove a cPanel account's service proxying
    question: How do I remove service proxying from a cPanel account?
  phrasing_ops: 3
  slug: cpanel-serviceproxy-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: Server Administration / Services
  name: cPanel Services API
  phrasing_intents:
  - id: Accounts-get_service_proxy_backends
    intent: Get a cPanel account's service proxy setup
    question: Which server handles a cPanel account's service proxy requests?
  - id: Accounts-set_service_proxy_backends
    intent: Set a cPanel account's service proxy
    question: How do I change which server handles a cPanel account's service proxy requests?
  - id: Accounts-unset_all_service_proxy_backends
    intent: Remove a cPanel account's service proxying
    question: How do I remove all service proxying from a cPanel account?
  phrasing_ops: 3
  slug: cpanel-services-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Session module for UAPI.
  name: cPanel Session API
  phrasing_intents:
  - id: Session-create_temp_user
    intent: Create a temporary session from an existing session
    question: How do I create a temporary session for a user when I already have a session?
  - id: Session-create_webmail_session_for_mail_user
    intent: Create a Webmail session for a mail user
    question: How do I create a Webmail session for a mail user on a domain?
  - id: Session-create_webmail_session_for_mail_user_check_password
    intent: Create a Webmail session for a mail user
    question: How do I get a temporary Webmail session with a password for a mail user?
  - id: Session-create_webmail_session_for_self
    intent: Create a Webmail session for the current user
    question: How do I create a Webmail session for the user who is logged in?
  phrasing_ops: 4
  slug: cpanel-session-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Sitejet module for UAPI.
  name: cPanel Sitejet API
  phrasing_intents:
  - id: add_sitejet_api_token
    intent: Add an existing Sitejet API token
    question: How do I attach a Sitejet API token I already have to my cPanel account?
  - id: can_create_domains
    intent: Check if I can create new domains
    question: Can my cPanel account still create subdomains or addon domains?
  - id: create_sitejet_account
    intent: Generate a Sitejet API key
    question: How do I get a new Sitejet API token for my cPanel account?
  - id: create_restore_point
    intent: Create a restore point for a domain
    question: How do I save a backup of a domain's files before I edit them?
  - id: create_sitejet_website
    intent: Create a Sitejet website for a domain
    question: How do I set up a new Sitejet website for my domain?
  - id: get_all_user_sitejet_info
    intent: List Sitejet websites on my account
    question: Which domains on my cPanel account have Sitejet websites?
  - id: get_sitejet_api_token
    intent: Get my Sitejet API token
    question: What Sitejet API token is attached to my cPanel account?
  - id: get_sitejet_preview_url
    intent: Get a Sitejet website's preview URL
    question: How do I preview a Sitejet site before publishing it?
  phrasing_ops: 17
  slug: cpanel-sitejet-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The SiteQuality module for UAPI.
  name: cPanel Site Quality API
  phrasing_intents:
  - id: SiteQuality-create_project
    intent: Add a domain to Site Quality Monitoring
    question: How do I start monitoring a website with Site Quality Monitoring?
  - id: SiteQuality-create_site_quality_user
    intent: Register a cPanel user for Site Quality Monitoring
    question: How do I sign up a cPanel user for Site Quality Monitoring?
  - id: SiteQuality-delete_site_quality_user
    intent: Delete a Site Quality Monitoring user account
    question: How do I delete the Site Quality Monitoring account linked to my cPanel user?
  - id: SiteQuality-get_all_scores
    intent: Get all Site Quality Monitoring project scores
    question: What were the most recent monitoring results for all my Site Quality projects?
  - id: SiteQuality-get_app_token
    intent: Get the Site Quality Monitoring app token
    question: Where do I find the long-lived application token for Site Quality Monitoring?
  - id: SiteQuality-get_monitored_domains
    intent: List domains monitored by Site Quality
    question: Which domains are currently monitored by Site Quality Monitoring?
  - id: SiteQuality-get_monitored_system_scores
    intent: Get monitoring scores for monitored domains
    question: What is the current monitoring score for each domain I monitor?
  - id: SiteQuality-has_site_quality_user
    intent: Check if a monitoring user exists
    question: Does my cPanel user already have a Site Quality Monitoring account?
  phrasing_ops: 13
  slug: cpanel-sitequality-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The SpamAssassin module for UAPI.
  name: cPanel Spam Assassin API
  phrasing_intents:
  - id: SpamAssassin-clear_spam_box
    intent: Empty the spam box for all accounts
    question: How do I clear the spam box for every email account on my cPanel account?
  - id: SpamAssassin-get_symbolic_test_names
    intent: List SpamAssassin symbolic test scores
    question: What are the symbolic test scores SpamAssassin uses to mark mail as spam?
  - id: SpamAssassin-get_user_preferences
    intent: Get SpamAssassin settings
    question: What SpamAssassin settings are configured on my account?
  - id: SpamAssassin-update_user_preference
    intent: Change SpamAssassin settings
    question: How do I raise the spam score required to mark mail as spam?
  phrasing_ops: 4
  slug: cpanel-spamassassin-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The SSH module for UAPI.
  name: cPanel SSH API
  phrasing_intents:
  - id: SSH-get_port
    intent: Get the server's SSH port
    question: What port does SSH run on my server?
  - id: SSH-get_shell
    intent: Check whether my account has shell access
    question: Does my cPanel account have shell access?
  phrasing_ops: 2
  slug: cpanel-ssh-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: Authentication / SSH Keys and Connections
  name: cPanel SSH Keys and Connections API
  phrasing_intents:
  - id: Resellers-accesshash
    intent: Get or regenerate a cPanel access hash
    question: How do I get a cPanel account's access hash for remote API calls?
  - id: SSH-authorizesshkey
    intent: Authorize a public SSH key on the server
    question: How do I let a public SSH key access the server?
  - id: SSH-check_remote_ssh_connection
    intent: Test an SSH connection to another server
    question: Can I test that SSH works to another server before connecting?
  - id: SSH-convertopensshtoputty
    intent: Convert an OpenSSH private key to PuTTY format
    question: How do I convert an OpenSSH private key to PuTTY format?
  - id: SSH-deletesshkey
    intent: Delete an SSH key from the server
    question: How do I remove an SSH key from the server?
  - id: SSH-generatesshkeypair
    intent: Generate an SSH key pair
    question: How do I generate a new SSH key pair on the server?
  - id: SSH-importsshkey
    intent: Import an SSH key
    question: How do I import an SSH key into WHM?
  - id: SSH-listsshkeys
    intent: List the server's SSH keys
    question: Which SSH keys are on the server?
  phrasing_ops: 8
  slug: cpanel-ssh-keys-and-connections-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The SSL module for UAPI.
  name: cPanel SSL API
  phrasing_intents:
  - id: SSL-add_autossl_excluded_domains
    intent: Exclude domains from AutoSSL
    question: How do I stop AutoSSL from running on certain domains?
  - id: SSL-can_ssl_redirect
    intent: Check if domains redirect to HTTPS
    question: Can the system automatically redirect my domains to HTTPS?
  - id: SSL-check_shared_cert
    intent: Check for a shared SSL certificate
    question: Is a shared SSL certificate available on this account?
  - id: SSL-delete_cert
    intent: Delete an SSL certificate
    question: How do I delete an SSL certificate from storage?
  - id: SSL-delete_csr
    intent: Delete a certificate signing request
    question: How do I delete a certificate signing request?
  - id: SSL-delete_key
    intent: Delete a private key
    question: How do I delete a private key?
  - id: SSL-delete_ssl
    intent: Remove SSL from a domain
    question: How do I turn off SSL for a domain?
  - id: SSL-disable_mail_sni
    intent: Disable SNI mail services on domains
    question: How do I disable SNI mail services on my domains?
  phrasing_ops: 84
  slug: cpanel-ssl-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Stats module for UAPI.
  name: cPanel Stats API
  phrasing_intents:
  - id: Stats-get_bandwidth
    intent: Get bandwidth usage for all domains
    question: How much bandwidth have all my domains used?
  - id: Stats-get_site_errors
    intent: Read a domain's error log
    question: What errors are my website's Apache error log showing?
  - id: Stats-get_stats_daily
    intent: Get daily AwStats for a domain
    question: How many visits did one domain get each day?
  - id: Stats-list_sites
    intent: List Analog statistics for all domains
    question: What are the Analog statistics for every domain on my account?
  - id: Stats-list_stats_by_domain
    intent: Get Analog statistics for one domain
    question: How many visits did a single domain get each day?
  phrasing_ops: 5
  slug: cpanel-stats-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The StatsBar module for UAPI.
  name: cPanel Stats Bar API
  phrasing_intents:
  - id: StatsBar-get_stats
    intent: Get cPanel account statistics for the Stats Bar
    question: How do I pull the account statistics that show up in the Stats Bar?
  phrasing_ops: 1
  slug: cpanel-statsbar-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The StatsManager module for UAPI.
  name: cPanel Stats Manager API
  phrasing_intents:
  - id: StatsManager-get_configuration
    intent: Get weblog analyzer settings
    question: Which web log analyzers are enabled for each domain on my account?
  - id: StatsManager-save_configuration
    intent: Save weblog analyzer settings
    question: How do I turn on a web log analyzer for a domain?
  phrasing_ops: 2
  slug: cpanel-statsmanager-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: Server Administration / Account Management
  name: cPanel Styles API
  phrasing_intents:
  - id: Plugins-get_users_links
    intent: Get app keys and URLs for a user's theme
    question: Where do I get the app keys and URLs for a cPanel user's theme?
  phrasing_ops: 1
  slug: cpanel-styles-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The SubDomain module for cPanel UAPI.
  name: cPanel Subdomains API
  phrasing_intents:
  - id: SubDomain-changedocroot
    intent: Change a subdomain's document root
    question: How do I point a subdomain at a different folder?
  phrasing_ops: 1
  slug: cpanel-subdomains-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Support Tickets module for WHM API 1.
  name: cPanel Support Tickets API
  phrasing_intents:
  - id: TicketSupport-ticket_create_stub_ticket
    intent: Create a stub ticket for support
    question: How do I open a new support ticket through the Customer Portal?
  - id: TicketSupport-ticket_get_support_agreement
    intent: Get the technical support agreement text
    question: Where can I read the technical support agreement?
  - id: TicketSupport-ticket_get_support_info
    intent: Get the license holder's support info
    question: What support information is on file for my license holder?
  - id: TicketSupport-ticket_grant
    intent: Grant cPanel support SSH access
    question: How do I let cPanel support SSH into my server?
  - id: TicketSupport-ticket_list
    intent: Check the status of a support ticket
    question: Has my open support ticket been addressed yet?
  - id: TicketSupport-ticket_remove_closed
    intent: Remove closed support tickets and SSH keys
    question: How do I clean up closed support tickets and their SSH keys?
  - id: TicketSupport-ticket_revoke
    intent: Revoke cPanel support SSH access
    question: How do I stop cPanel support from SSHing into my server?
  - id: TicketSupport-ticket_ssh_test
    intent: Test the Customer Portal SSH connection
    question: Is the Customer Portal able to connect to my server over SSH?
  phrasing_ops: 14
  slug: cpanel-support-tickets-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: Accounts / Suspensions
  name: cPanel Suspensions API
  phrasing_intents:
  - id: Accounts-listlockedaccounts
    intent: List locked (root-only) suspended accounts
    question: Which accounts are locked and can only be unsuspended by root?
  - id: Accounts-listsuspended
    intent: List suspended cPanel accounts
    question: Which cPanel accounts are suspended on the server?
  - id: Accounts-suspendacct
    intent: Suspend a cPanel account
    question: How do I suspend a cPanel account?
  - id: Accounts-unsuspendacct
    intent: Unsuspend a cPanel account
    question: How do I unsuspend a suspended cPanel account?
  phrasing_ops: 4
  slug: cpanel-suspensions-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Team Roles module for UAPI.
  name: cPanel Team Roles API
  phrasing_intents:
  - id: TeamRoles-list_feature_descriptions
    intent: List team role feature descriptions
    question: Which features does each team role include?
  phrasing_ops: 1
  slug: cpanel-team-roles-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Team User module for UAPI.
  name: cPanel Team Users API
  phrasing_intents:
  - id: Team-add_roles
    intent: Add roles to a team user
    question: How do I give a team user access to the database or email services?
  - id: Team-add_team_user
    intent: Create a team user
    question: How do I create a new team user with email and FTP access?
  - id: Team-cancel_expire
    intent: Stop a team user from expiring
    question: How do I undo the expiration I set on a team user?
  - id: Team-edit_team_user
    intent: Edit a team user's roles, email and password
    question: How do I change the password of a team user and add a new role?
  - id: Team-get_team_users_with_roles_count
    intent: Count team users with roles
    question: How many team users currently have roles assigned?
  - id: Team-list_team
    intent: List team users
    question: Who are the team users on my cPanel account?
  - id: Team-password_reset_request
    intent: Send a password reset link to a team user
    question: How does a team user reset their password?
  - id: Team-reinstate_team_user
    intent: Reinstate a suspended or expired team user
    question: How do I bring back a team user whose account was suspended or expired?
  phrasing_ops: 17
  slug: cpanel-team-users-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Themes module for UAPI.
  name: cPanel Themes API
  phrasing_intents:
  - id: Themes-get_theme_base
    intent: Get the current cPanel theme
    question: Which theme is my cPanel interface currently using?
  - id: Themes-list
    intent: List available cPanel themes
    question: What themes can I choose for my cPanel interface?
  - id: Themes-update
    intent: Change the cPanel theme
    question: How do I switch my cPanel interface to a different theme?
  phrasing_ops: 3
  slug: cpanel-themes-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Tokens module for UAPI.
  name: cPanel Tokens API
  phrasing_intents:
  - id: Tokens-create_full_access
    intent: Create a full-access API token
    question: How do I generate a new API token with full access to my cPanel account?
  - id: Tokens-list
    intent: List my cPanel API tokens
    question: Which API tokens exist on my cPanel account?
  - id: Tokens-rename
    intent: Rename an existing API token
    question: How do I rename an API token I already created?
  - id: Tokens-revoke
    intent: Revoke an API token
    question: How do I remove an API token from my account?
  phrasing_ops: 4
  slug: cpanel-tokens-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Transfers module for WHM API 1.
  name: cPanel Transfers API
  phrasing_intents:
  - id: Transfers-abort_transfer_session
    intent: Abort an active transfer session
    question: How do I stop a transfer session that's still running?
  - id: Transfers-analyze_transfer_session_remote
    intent: Validate the remote server's credentials
    question: Can I check that the remote server's credentials are correct before starting a transfer?
  - id: Transfers-available_transfer_modules
    intent: List transfer modules
    question: Which transfer modules can I use for a transfer session?
  - id: Transfers-create_remote_root_transfer_session
    intent: Create a root-user transfer session
    question: How do I transfer accounts from a remote server as the root user?
  - id: Transfers-create_remote_user_transfer_session
    intent: Start a transfer with a non-root user
    question: Can I transfer a hosted account using a remote non-root user?
  - id: Transfers-delete_account_archives
    intent: Remove a user's account archives
    question: How do I clean up the archives of a cPanel account?
  - id: Transfers-enqueue_transfer_item
    intent: Add a module to a transfer session
    question: How do I add a module to a transfer session's queue?
  - id: Transfers-fetch_transfer_session_log
    intent: Get a transfer session's log file
    question: Where can I read the log of a transfer session?
  phrasing_ops: 15
  slug: cpanel-transfers-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Trash module for UAPI.
  name: cPanel Trash API
  phrasing_intents:
  - id: remove
    intent: Permanently delete a file from trash
    question: How do I permanently delete a file from my trash?
  phrasing_ops: 1
  slug: cpanel-trash-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: Server Administration / Updates
  name: cPanel Updates API
  phrasing_intents:
  - id: EULA-accept_eula
    intent: Accept the cPanel & WHM EULA
    question: How do I record that I accepted the cPanel & WHM license terms?
  - id: Sys-get_available_tiers
    intent: List available cPanel & WHM versions
    question: Which cPanel & WHM versions are available, and which is the latest maintenance release?
  - id: Update-get_current_lts_expiration_status
    intent: Check if the current LTS version expires soon
    question: Is the Long-Term Support version of cPanel & WHM about to expire?
  - id: Update-get_lts_wexpire
    intent: Check Long-Term Support status for all versions
    question: Which cPanel & WHM versions qualify for Long-Term Support?
  - id: ApplicationVersions-installed_versions
    intent: List third-party software versions
    question: What versions of third-party software ship with cPanel & WHM?
  - id: Sys-set_cpanel_updates
    intent: Set the cPanel & WHM update frequency
    question: How often does cPanel & WHM check for updates?
  - id: Sys-set_tier
    intent: Switch the cPanel & WHM release tier
    question: How do I move my server to a different support tier?
  - id: CpUpdate-update_updateconf
    intent: Change software update behavior
    question: How do I change how the server handles software updates and upgrades?
  phrasing_ops: 9
  slug: cpanel-updates-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The UserManager module for UAPI.
  name: cPanel User Manager API
  phrasing_intents:
  - id: UserManager-change_password
    intent: Change the main cPanel account password
    question: How do I change the password of the main cPanel account owner?
  - id: UserManager-check_account_conflicts
    intent: Find conflicting subaccounts or service accounts
    question: Which subaccounts or service accounts conflict with a username and domain?
  - id: UserManager-create_user
    intent: Create a subaccount
    question: How do I create a subaccount with email, FTP and Web Disk access?
  - id: UserManager-delete_user
    intent: Delete a subaccount
    question: How do I delete a subaccount?
  - id: UserManager-dismiss_merge
    intent: Dismiss a service account link request
    question: How do I stop a subaccount link suggestion in User Manager?
  - id: UserManager-edit_user
    intent: Edit a subaccount's settings
    question: How do I change a subaccount's password or email quota?
  - id: UserManager-list_users
    intent: List subaccounts
    question: Which subaccounts does my cPanel account have?
  - id: UserManager-lookup_service_account
    intent: Look up a service account
    question: What are the details of a service account like an email, FTP or Web Disk account?
  phrasing_ops: 11
  slug: cpanel-usermanager-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Users module for UAPI.
  name: cPanel Users API
  phrasing_intents:
  - id: Users-change_password
    intent: Change a cPanel account password
    question: How do I reset a cPanel account's password?
  phrasing_ops: 1
  slug: cpanel-users-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Variables module for UAPI.
  name: cPanel Variables API
  phrasing_intents:
  - id: Variables-get_session_information
    intent: Get the web server's hostname
    question: What hostname is my web server running on?
  - id: Variables-get_user_information
    intent: Get cPanel account configuration settings
    question: What are my cPanel account's configuration settings?
  phrasing_ops: 2
  slug: cpanel-variables-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The VersionControlDeployment module for UAPI.
  name: cPanel Version Control Deployment API
  phrasing_intents:
  - id: VersionControlDeployment-create
    intent: Deploy changes from a managed repository
    question: How do I push changes from a cPanel-managed Git repository?
  - id: VersionControlDeployment-delete
    intent: Delete a Git deployment task
    question: Can I remove a Git deployment task I scheduled?
  - id: VersionControlDeployment-retrieve
    intent: Check Git deployment task status
    question: Has my Git deployment finished?
  phrasing_ops: 3
  slug: cpanel-versioncontroldeployment-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The Web Log Retention module for WHM API 1.
  name: cPanel Web Log Retention API
  phrasing_intents:
  - id: WebLogRetention-list_accounts_retention
    intent: List web log retention settings per account
    question: Which cPanel accounts have custom web log retention settings?
  phrasing_ops: 1
  slug: cpanel-web-log-retention-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The WebApp module for UAPI.
  name: cPanel Web App API
  phrasing_intents:
  - id: WebApp_configure
    intent: Update an application's configuration
    question: How do I change the build command or runtime tag on an existing web app?
  - id: WebApp_delete
    intent: Delete a web application
    question: How do I permanently remove a web app from my account?
  - id: WebApp_deploy
    intent: Deploy a web application
    question: How do I deploy a web app for the first time?
  - id: WebApp_fetch_logs
    intent: Fetch an application's build or runtime logs
    question: Where can I see the output of my app's build?
  - id: WebApp_get_available
    intent: List available application runtimes and limits
    question: Which runtimes and package managers can I deploy my app with?
  - id: WebApp_has_feature
    intent: Check whether Web Apps is available
    question: Is the Web Apps feature enabled on my account?
  - id: WebApp_list
    intent: List the account's web applications
    question: Which web apps do I have deployed on my account?
  - id: WebApp_redeploy
    intent: Redeploy an app pulling source updates
    question: How do I redeploy an app after pulling the latest Git changes?
  phrasing_ops: 13
  slug: cpanel-webapp-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The WebDisk module for UAPI.
  name: cPanel Web Disk API
  phrasing_intents:
  - id: WebDisk-delete_user
    intent: Delete a Web Disk account
    question: How do I remove a Web Disk account and its folder?
  - id: WebDisk-set_homedir
    intent: Change a Web Disk account's home directory
    question: How do I point a Web Disk account at a different home directory?
  - id: WebDisk-set_password
    intent: Change a Web Disk account's password
    question: How do I reset a Web Disk account's password?
  - id: WebDisk-set_permissions
    intent: Set Web Disk home directory permissions
    question: How do I change the read and write permissions on a Web Disk home directory?
  phrasing_ops: 4
  slug: cpanel-webdisk-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The WebmailApps module for UAPI.
  name: cPanel Webmail Apps API
  phrasing_intents:
  - id: WebmailApps-list_webmail_apps
    intent: List available webmail clients
    question: Which webmail clients can I use in cPanel?
  phrasing_ops: 1
  slug: cpanel-webmailapps-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The WebProsMCP module for UAPI.
  name: cPanel Web Pros MCP API
  phrasing_intents:
  - id: get_connection_config
    intent: Get the WebPros MCP connection config
    question: Is my cPanel account linked to a WebPros Account?
  - id: unlink_webpros_account
    intent: Unlink the WebPros Account from this cPanel account
    question: How do I disconnect my cPanel account from WebPros?
  phrasing_ops: 2
  slug: cpanel-webprosmcp-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The WebVhosts module for UAPI.
  name: cPanel Web Vhosts API
  phrasing_intents:
  - id: WebVhosts-list_domains
    intent: List virtual host names for domains
    question: Which virtual host names are configured for my domains?
  - id: WebVhosts-list_ssl_capable_domains
    intent: List domains that can buy SSL certificates
    question: Which domains can I purchase an SSL certificate for?
  phrasing_ops: 2
  slug: cpanel-webvhosts-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: Security / WHM Access
  name: cPanel WHM Access API
  phrasing_intents:
  - id: RootIPAccess-allow_all_whm_root_access
    intent: Allow root login from any IP
    question: How do I let anyone log in to WHM as root?
  - id: RootIPAccess-restrict_whm_root_access
    intent: Restrict root login to CIDR ranges
    question: How do I lock root login to specific IP ranges?
  phrasing_ops: 2
  slug: cpanel-whm-access-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The WordPressBackup module for UAPI.
  name: cPanel Word Press Backup API
  phrasing_intents:
  - id: WordPressBackup-any_running
    intent: Check if any WordPress site backup is running
    question: Is any WordPress site currently being backed up on my account?
  - id: WordPressBackup-cancel
    intent: Cancel a WordPress site backup
    question: How do I stop a WordPress site backup that's still running?
  - id: WordPressBackup-cleanup
    intent: Delete temporary files from a WordPress backup
    question: How do I clean up temporary files left over from a WordPress backup?
  - id: WordPressBackup-get_available_backups
    intent: List available backups for a WordPress site
    question: What WordPress backups are available for one site?
  - id: WordPressBackup-is_running
    intent: Check if a WordPress site backup is running
    question: Is a backup currently running for a specific WordPress site?
  - id: WordPressBackup-start
    intent: Start a WordPress site backup
    question: How do I start a backup of a WordPress site?
  phrasing_ops: 6
  slug: cpanel-wordpressbackup-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The WordPressRestore module for UAPI.
  name: cPanel Word Press Restore API
  phrasing_intents:
  - id: WordPressRestore-any_running
    intent: Check if a WordPress restore is in progress
    question: Is a WordPress site backup currently being restored?
  - id: WordPressRestore-cleanup
    intent: Clean up temporary files after a WordPress restore
    question: How do I clean up temporary files left after a WordPress restore?
  - id: WordPressRestore-start
    intent: Restore a WordPress site from a backup
    question: How do I restore a WordPress site from a backup archive?
  phrasing_ops: 3
  slug: cpanel-wordpressrestore-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The WordPressSite module for UAPI.
  name: cPanel Word Press Site API
  phrasing_intents:
  - id: WordPressSite-create
    intent: Install WordPress on the primary domain
    question: How do I install WordPress on my cPanel account's main domain?
  - id: WordPressSite-retrieve
    intent: Get WordPress site installation status
    question: Has my WordPress site finished installing?
  phrasing_ops: 2
  slug: cpanel-wordpresssite-api
- baseURL: https://{host}:2083/execute
  baseurl_source: declared
  description: The ZoneEdit module for UAPI.
  name: cPanel Zone Edit API
  phrasing_intents:
  - id: ZoneEdit-resetzone
    intent: Reset a DNS zone to defaults
    question: How do I restore a domain's DNS zone to the server default template?
  phrasing_ops: 1
  slug: cpanel-zoneedit-api
- baseURL: https://{host}:2083/json-api/cpanel
  baseurl_source: declared
  description: The BackupInfo module for UAPI.
  name: cPanel Backup Info API
  phrasing_intents:
  - id: list
    intent: List full-account backups
    question: Which full-account backups are available for my account?
  - id: progress
    intent: Check a running backup's progress
    question: Is my current full-account backup still running?
  - id: reset
    intent: Clear the backup run-state record
    question: How do I clear the backup run-state so a stuck 'complete' stops being reported?
  phrasing_ops: 3
  slug: cpanel-backup-info-api
- baseURL: https://{host}:2083/json-api/cpanel
  baseurl_source: declared
  description: The CCS module for UAPI.
  name: cPanel C Cs API
  phrasing_intents:
  - id: CCS-add_delegate
    intent: Delegate a calendar to another user
    question: How do I let a colleague view my calendar?
  - id: CCS-list_delegates
    intent: List calendar delegates
    question: Who has been given access to my calendar?
  - id: CCS-list_users
    intent: List calendar users
    question: Which users have calendar accounts on my account?
  - id: CCS-remove_delegate
    intent: Remove calendar delegation
    question: How do I stop someone from viewing my calendar?
  - id: CCS-update_delegate
    intent: Change a calendar delegate's access
    question: Can I change a delegate's access from read-only to full?
  phrasing_ops: 5
  slug: cpanel-c-cs-api
- baseURL: https://{host}:2083/json-api/cpanel
  baseurl_source: declared
  description: The ContactInformation module for UAPI.
  name: cPanel Contact Information API
  phrasing_intents:
  - id: ContactInformation-get_notification_preferences
    intent: Get the account's notification preferences
    question: What notification preferences does my cPanel account have?
  - id: ContactInformation-get_pushbullet_access_token
    intent: Get the Pushbullet access token
    question: What Pushbullet access token is linked to my account?
  - id: ContactInformation-set_email_addresses
    intent: Set the account's contact email addresses
    question: How do I change the contact email on my cPanel account?
  - id: ContactInformation-set_notification_preferences
    intent: Set the account's notification preferences
    question: How do I change which notifications my account receives?
  - id: ContactInformation-set_pushbullet_access_token
    intent: Update the Pushbullet access token
    question: How do I link a new Pushbullet account to cPanel?
  - id: ContactInformation-unset_email_addresses
    intent: Unset the account's contact email addresses
    question: How do I remove all contact email addresses from my account?
  phrasing_ops: 6
  slug: cpanel-contact-information-api
- baseURL: https://{host}:2083/json-api/cpanel
  baseurl_source: declared
  description: The Contactus module for UAPI.
  name: cPanel Contact Us API
  phrasing_intents:
  - id: Contactus-is_enabled
    intent: Check whether the contact option is enabled
    question: Can users of my cPanel account contact the hosting provider from the interface?
  phrasing_ops: 1
  slug: cpanel-contact-us-api
- baseURL: https://{host}:2083/json-api/cpanel
  baseurl_source: declared
  description: The DomainLookup module for UAPI.
  name: cPanel Domain Lookup API
  phrasing_intents:
  - id: DomainLookup-countbasedomains
    intent: Count base domains
    question: How many domains on my account have their own DNS zone?
  - id: DomainLookup-getbasedomains
    intent: List base domains
    question: Which domains on my account have their own DNS zone?
  - id: DomainLookup-getdocroot
    intent: Get a domain's document root
    question: Where is the document root for a specific domain?
  - id: DomainLookup-getdocroots
    intent: Get every domain's document root
    question: What document root does each domain on my account use?
  phrasing_ops: 4
  slug: cpanel-domain-lookup-api
- baseURL: https://{host}:2083/json-api/cpanel
  baseurl_source: declared
  description: The KnownHosts module for UAPI.
  name: cPanel Known Hosts API
  phrasing_intents:
  - id: KnownHosts-create
    intent: Add a host to known_hosts
    question: How do I add a new SSH host to my known_hosts file?
  - id: KnownHosts-delete
    intent: Remove a host from known_hosts
    question: How do I remove a host from known_hosts?
  - id: KnownHosts-update
    intent: Update a host entry in known_hosts
    question: How do I refresh a host's entry in known_hosts?
  - id: KnownHosts-verify
    intent: Check a host is in known_hosts
    question: Is a given host already in known_hosts?
  phrasing_ops: 4
  slug: cpanel-known-hosts-api
- baseURL: https://{host}:2083/json-api/cpanel
  baseurl_source: declared
  description: The ResourceUsage module for UAPI.
  name: cPanel Resource Usage API
  phrasing_intents:
  - id: ResourceUsage-get_usages
    intent: Get resource usage and custom stats
    question: How much disk and bandwidth has my account used?
  phrasing_ops: 1
  slug: cpanel-resource-usage-api
- baseURL: https://{host}:2083/json-api/cpanel
  baseurl_source: declared
  description: The ServerInformation module for UAPI.
  name: cPanel Server Information API
  phrasing_intents:
  - id: ServerInformation-get_information
    intent: Check service and device status
    question: Are all the cPanel services and devices running on my server?
  phrasing_ops: 1
  slug: cpanel-server-information-api
- baseURL: https://{host}:2083/json-api/cpanel
  baseurl_source: declared
  description: The SubDomain module for UAPI.
  name: cPanel Sub Domain API
  phrasing_intents:
  - id: SubDomain-addsubdomain
    intent: Create a subdomain
    question: How do I create a subdomain on my cPanel account?
  - id: SubDomain-delsubdomain
    intent: Remove a subdomain
    question: How do I remove a subdomain from my cPanel account?
  - id: SubDomain-getreservedsubdomains
    intent: List reserved subdomain names
    question: Which subdomain names are reserved and I can't create?
  - id: SubDomain-listsubdomains
    intent: List subdomains on the account
    question: What subdomains exist on my cPanel account?
  - id: SubDomain-validregex
    intent: Get the subdomain validation pattern
    question: What pattern does a subdomain label have to follow?
  phrasing_ops: 5
  slug: cpanel-sub-domain-api
- baseURL: https://{host}:2083/json-api/cpanel
  baseurl_source: declared
  description: The TwoFactorAuth module for UAPI.
  name: cPanel Two Factor Auth API
  phrasing_intents:
  - id: TwoFactorAuth-generate_user_configuration
    intent: Generate a 2FA setup code
    question: How do I get the code to set up two-factor authentication?
  - id: TwoFactorAuth-get_team_user_configuration
    intent: Get a team user's 2FA settings
    question: What two-factor authentication settings does a team user have?
  - id: TwoFactorAuth-get_user_configuration
    intent: Get my account's 2FA settings
    question: Is two-factor authentication enabled on my account?
  - id: TwoFactorAuth-remove_user_configuration
    intent: Remove my 2FA configuration
    question: How do I turn off two-factor authentication on my account?
  - id: TwoFactorAuth-set_user_configuration
    intent: Save a 2FA setup with a token
    question: How do I finish setting up two-factor authentication with a TOTP token?
  phrasing_ops: 5
  slug: cpanel-two-factor-auth-api
- baseURL: https://{host}:2083/json-api/cpanel
  baseurl_source: declared
  description: The UserData module for cPanel UAPI.
  name: cPanel User Data API
  phrasing_intents:
  - id: UserData-get_scoped_userdata
    intent: Get userdata for a scope
    question: How do I read all the userdata stored in one scope?
  - id: UserData-set_scoped_userdata
    intent: Set userdata in a scope
    question: How do I save a key and value into a userdata scope?
  - id: getGetScopedUserdata
    intent: Get userdata for a scope (legacy)
    question: Is there an older endpoint that returns a scope's userdata?
  - id: getSetScopedUserdata
    intent: Set userdata in a scope (legacy)
    question: Is there an older endpoint that sets userdata in a scope?
  phrasing_ops: 4
  slug: cpanel-user-data-api
- baseURL: https://{host}:2083/json-api/cpanel
  baseurl_source: declared
  description: The UserTasks module for UAPI.
  name: cPanel User Tasks API
  phrasing_intents:
  - id: UserTasks-delete
    intent: Remove a task from my user task queue
    question: How do I remove a process from my own user task queue?
  - id: UserTasks-retrieve
    intent: Get my user task queue information
    question: What tasks are running in my user task queue?
  phrasing_ops: 2
  slug: cpanel-user-tasks-api
- baseURL: https://{host}:2083/json-api/cpanel
  baseurl_source: declared
  description: The VersionControl module for UAPI.
  name: cPanel Version Control API
  phrasing_intents:
  - id: VersionControl-create
    intent: Create a Git repository
    question: How do I create a new Git repository on my cPanel account?
  - id: VersionControl-delete
    intent: Delete a Git repository
    question: How do I permanently delete a Git repository from my account?
  - id: VersionControl-retrieve
    intent: List Git repositories
    question: Which Git repositories exist on my cPanel account?
  - id: VersionControl-update
    intent: Update a Git repository's settings
    question: How do I pull the latest changes from a Git repository's remote?
  phrasing_ops: 4
  slug: cpanel-version-control-api
artifact_total: 160
asyncapis:
- description: ''
  name: Cpanel Webhooks
  slug: cpanel-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cpanel/capabilities/cpanel-capability-edges.yml
  title: cPanel Business Capability Map
  type: CapabilityMap
  url: capabilities/cpanel-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cpanel/overlays/cpanel-uapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cpanel-uapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cpanel/overlays/cpanel-whm-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cpanel-whm-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://cpanel.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.cpanel.net/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://api.docs.cpanel.net/
- group: docs
  title: ''
  type: APIReference
  url: https://api.docs.cpanel.net/specifications/cpanel.openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://api.docs.cpanel.net/guides/quickstart-development-guide/
- group: learn
  title: ''
  type: Tutorials
  url: https://api.docs.cpanel.net/guides/
- group: other
  title: ''
  type: KnowledgeBase
  url: https://docs.cpanel.net/knowledge-base/
- group: auth
  href: https://artifacts.apis.io/cpanel/authentication/cpanel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cpanel-authentication.yml
- group: auth
  title: ''
  type: Authentication
  url: https://api.docs.cpanel.net/guides/guide-to-api-authentication/
- group: auth
  href: https://artifacts.apis.io/cpanel/scopes/cpanel-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cpanel-scopes.yml
- group: agent
  href: https://artifacts.apis.io/cpanel/mcp/cpanel-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cpanel-mcp.yml
- group: build
  href: https://artifacts.apis.io/cpanel/mcp/cpanel-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cpanel-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cpanel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cpanel/agentic-access/cpanel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cpanel-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/cpanel/llms/cpanel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cpanel-llms.txt
- group: agent
  title: ''
  type: LlmsText
  url: https://api.docs.cpanel.net/llms.txt
- group: build
  href: https://artifacts.apis.io/cpanel/packages/cpanel-packages.yml
  title: ''
  type: Packages
  url: packages/cpanel-packages.yml
- group: build
  href: https://artifacts.apis.io/cpanel/packages/cpanel-packages.yml
  title: ''
  type: SDKs
  url: packages/cpanel-packages.yml
- group: build
  href: https://artifacts.apis.io/cpanel/cli/cpanel-cli.yml
  title: ''
  type: CLI
  url: cli/cpanel-cli.yml
- group: design
  href: https://artifacts.apis.io/cpanel/conventions/cpanel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cpanel-conventions.yml
- group: design
  href: https://artifacts.apis.io/cpanel/errors/cpanel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cpanel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cpanel/data-model/cpanel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cpanel-data-model.yml
- group: design
  href: https://artifacts.apis.io/cpanel/conformance/cpanel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cpanel-conformance.yml
- group: design
  href: https://artifacts.apis.io/cpanel/lifecycle/cpanel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cpanel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cpanel/asyncapi/cpanel-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cpanel-webhooks.yml
- group: start
  href: https://artifacts.apis.io/cpanel/sandbox/cpanel-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cpanel-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/cpanel/plans/cpanel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cpanel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cpanel/rate-limits/cpanel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cpanel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cpanel/finops/cpanel-finops.yml
  title: ''
  type: FinOps
  url: finops/cpanel-finops.yml
- group: agent
  href: https://artifacts.apis.io/cpanel/well-known/cpanel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cpanel-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cpanel/well-known/cpanel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cpanel-security.txt
- group: auth
  href: https://artifacts.apis.io/cpanel/security/cpanel-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cpanel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cpanel/security/cpanel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cpanel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cpanel/security/cpanel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cpanel-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/cpanel/changelog/cpanel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cpanel-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cpanel.net/changelogs/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.cpanel.net/release-notes/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cpanel.net/
- group: operate
  title: ''
  type: Roadmap
  url: https://features.cpanel.net/
- group: commercial
  title: ''
  type: Pricing
  url: https://cpanel.net/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.cpanel.net/products/trial/
- group: operate
  title: ''
  type: Support
  url: https://support.cpanel.net/hc/en-us
- group: operate
  title: ''
  type: Forums
  url: https://forums.cpanel.net/
- group: company
  title: ''
  type: Blog
  url: https://www.cpanel.net/blog/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/CpanelInc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CpanelInc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cpanel.net/legal-notices/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cpanel.net/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cpanel
- group: build
  title: ''
  type: Integrations
  url: https://www.cpanel.net/partners/
- group: learn
  title: ''
  type: Training
  url: https://university.cpanel.net/
- group: other
  href: https://artifacts.apis.io/cpanel/privacy/cpanel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cpanel-privacy-policy.yml
created: '2025-02-09'
description: cPanel is a web-based control panel that provides a graphical interface and automation tools to simplify the management of web hosting services. cPanel exposes a family of HTTP APIs (UAPI, WHM API 1, and the legacy cPanel API 2) for automating account, domain, email, database, DNS, and server-wide operations. APIs accept API tokens or Basic Authentication and return JSON or XML responses.
finops:
- has_sources: true
  method: derived
  name: cPanel Finops
  primary_unit: 1 account
  service_category: ''
  slug: cpanel-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cpanel.png
layout: provider
mcp_servers:
- description: 'cPanel publishes a live, anonymously reachable remote MCP server on its own developer documentation host. It is a DOCUMENTATION/DISCOVERY server, not a control-plane server: its six tools read the cPa'
  name: cPanel & WHM Developer Portal MCP Server
  slug: cpanel-whm-developer-portal-mcp-server
modified: '2026-09-05'
name: cPanel
nav: Providers
network: true
overview: 'cPanel publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 144 APIs, including 360 Monitoring API, Account Creation API, Account Enhancements API, and 141 more. Tagged areas include Control Panel, DNS, Domains, Email, and Hosting.


  The cPanel catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  cPanel''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, sandbox, changelog, and 48 more developer resources.'
plans:
- name: cPanel Plans Pricing
  plan_count: 15
  slug: cpanel-plans-pricing
- name: cPanel Price Estimates
  plan_count: 0
  slug: cpanel-price-estimates
random_paper: 27
rate_limits:
- limit_count: 0
  name: cPanel Rate Limits
  slug: cpanel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: cPanel API Rules
  rule_count: 66
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 11
  slug: cpanel-rules
score:
  band: exemplar
  composite: 67.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 62.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.28
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 13.6
    contract_quality: 63.1
    developer_ergonomics: 80.8
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 67.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 142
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
    score: 11.1
screenshot: https://apis.io/screenshots/cpanel/cpanel-2026-06-20T175154.png
security:
- kind: authentication
  name: cPanel Authentication
  slug: cpanel-authentication
  summary_line: http/api-key-in-authorization-header · 6 schemes
- kind: domain-security
  name: cPanel Domain Security
  slug: cpanel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: cPanel Vulnerability Disclosure
  slug: cpanel-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 5
skills:
- name: cpanel-manage-email-accounts
  slug: cpanel-manage-email-accounts
  url: https://artifacts.apis.io/cpanel/skills/cpanel-manage-email-accounts.md
- name: cpanel-manage-tls-autossl
  slug: cpanel-manage-tls-autossl
  url: https://artifacts.apis.io/cpanel/skills/cpanel-manage-tls-autossl.md
- name: cpanel-provision-hosting-account
  slug: cpanel-provision-hosting-account
  url: https://artifacts.apis.io/cpanel/skills/cpanel-provision-hosting-account.md
- name: cpanel-provision-mysql-database
  slug: cpanel-provision-mysql-database
  url: https://artifacts.apis.io/cpanel/skills/cpanel-provision-mysql-database.md
- name: cpanel-rotate-api-tokens
  slug: cpanel-rotate-api-tokens
  url: https://artifacts.apis.io/cpanel/skills/cpanel-rotate-api-tokens.md
slug: cpanel
tags:
- Control Panel
- DNS
- Domains
- Email
- Hosting
- Reseller
- Server Administration
- Web Hosting
- WHM
website: https://cpanel.net/
---
