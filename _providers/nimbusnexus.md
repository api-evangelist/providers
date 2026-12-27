---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 210
  human_in_the_loop: 5
  name: NimbusNexus Agentic Access
  operation_count: 350
  slug: nimbusnexus-agentic-access
  summary_line: 350 operations · 210 acting · 5 human-in-the-loop
api_count: 1
apis:
- description: API for Nimbus Nexus cloud platform
  name: Nimbus Nexus API
  slug: nimbus-nexus-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:account:2fa API from NimbusNexus — 4 operation(s) for v1:account:2fa.
  name: NimbusNexus V1:account:2fa API
  phrasing_intents:
  - id: two_factor_status_api_v1_2fa_status_get
    intent: Check whether 2FA is enabled
    question: Is two-factor authentication turned on for my account?
  - id: two_factor_off_api_v1_2fa_off_post
    intent: Turn off two-factor authentication
    question: How do I disable two-factor authentication on my account?
  - id: two_factor_credential_api_v1_2fa_credential_get
    intent: Get a TOTP secret and QR code for 2FA
    question: How do I set up two-factor authentication with an authenticator app?
  - id: totp_passcode_validation_api_v1_2fa_totp_passcode_validation_post
    intent: Enable 2FA with a TOTP passcode
    question: How do I finish setting up two-factor authentication with a passcode?
  phrasing_ops: 4
  slug: nimbusnexus-v1-account-2fa-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: Account Controls
  name: NimbusNexus V1:account API
  phrasing_intents:
  - id: get_session_auth_data_api_v1_account_get_session_auth_data_get
    intent: Get the session's auth data
    question: Which scope is my current session scoped to?
  - id: forgot_password_request_api_v1_account_forgot_password_request_post
    intent: Send a password reset email
    question: How do I send a password reset email to a user?
  - id: reset_password_api_v1_account_reset_password_post
    intent: Complete a password reset
    question: How do I finish a password reset with the token I received?
  - id: change_password_api_v1_account_change_password_post
    intent: Change my password
    question: How do I change my own password after verifying the current one?
  - id: registration_api_v1_account_registration_post
    intent: Start a user registration
    question: How do I start a new user registration by email?
  - id: login_api_v1_account_login_post
    intent: Log in and get a JWT token
    question: How do I authenticate and get an access token?
  - id: rescope_api_v1_account_rescope_get
    intent: Rescope the session to a project or domain
    question: How do I switch my session to a different project?
  - id: list_datacenters_api_v1_account_datacenters_get
    intent: List the datacenters the portal serves
    question: Which datacenters does the portal serve?
  phrasing_ops: 14
  slug: nimbusnexus-v1-account-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:account:careers-applications API from NimbusNexus — 1 operation(s) for v1:account:careers-applications.
  name: NimbusNexus V1:account:careers Applications API
  phrasing_intents:
  - id: submit_careers_application_api_v1_account_careers_applications_post
    intent: Submit a job application
    question: How do I apply for a job at NimbusNexus?
  phrasing_ops: 1
  slug: nimbusnexus-v1-account-careers-applications-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:account:notifications API from NimbusNexus — 5 operation(s) for v1:account:notifications.
  name: NimbusNexus V1:account:notifications API
  phrasing_intents:
  - id: we_info_api_v1_notifications_websocket_info_get
    intent: Get the WebSocket connection info
    question: What WebSocket URL do I use to receive real-time notifications?
  - id: get_notifications_list_api_v1_notifications_list_get
    intent: List the user's notifications
    question: Which notifications have I received, and which ones are still unread?
  - id: create_notification_api_v1_notifications__post
    intent: Send an in-app notification to the user
    question: How do I send a new in-app notification to the user I'm authenticated as?
  - id: delete_notification_api_v1_notifications__delete
    intent: Delete one notification
    question: How do I delete a single notification by its ID?
  - id: update_notification_api_v1_notifications__patch
    intent: Mark a notification as read or update it
    question: How do I mark a notification as read?
  - id: create_notification_for_admins_api_v1_notifications_create_for_admins_post
    intent: Broadcast a notification to all admins
    question: How do I send a notification to every administrator of a workspace?
  - id: delete_notification_bulk_api_v1_notifications_bulk_delete
    intent: Delete many notifications at once
    question: How do I delete several notifications in one request?
  - id: update_notifications_bulk_api_v1_notifications_bulk_patch
    intent: Update many notifications at once
    question: Can I update several notifications in a single transaction?
  phrasing_ops: 8
  slug: nimbusnexus-v1-account-notifications-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:account:phone API from NimbusNexus — 2 operation(s) for v1:account:phone.
  name: NimbusNexus V1:account:phone API
  phrasing_intents:
  - id: retrieve_phone_api_v1_phone__get
    intent: Get my verified phone number
    question: What phone number is on file for my account?
  - id: add_phone_api_v1_phone__post
    intent: Stage a phone number for SMS verification
    question: How do I add a phone number to my account?
  - id: delete_phone_api_v1_phone__delete
    intent: Remove my verified phone number
    question: How do I remove my phone number from my account?
  - id: phone_passcode_validation_api_v1_phone_phone_passcode_validation_post
    intent: Confirm the SMS passcode for my phone
    question: How do I confirm the SMS code I received for my phone?
  phrasing_ops: 4
  slug: nimbusnexus-v1-account-phone-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:account:region-requests API from NimbusNexus — 1 operation(s) for v1:account:region-requests.
  name: NimbusNexus V1:account:region Requests API
  phrasing_intents:
  - id: submit_region_request_api_v1_account_region_requests_post
    intent: Request a new region
    question: How do I request a new region for my account?
  phrasing_ops: 1
  slug: nimbusnexus-v1-account-region-requests-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:account:ssh API from NimbusNexus — 2 operation(s) for v1:account:ssh.
  name: NimbusNexus V1:account:ssh API
  phrasing_intents:
  - id: ssh_list_api_v1_ssh__get
    intent: List my registered SSH keys
    question: Which SSH keypairs have I registered on NimbusNexus?
  - id: ssh_generate_api_v1_ssh__post
    intent: Generate a new SSH keypair
    question: How do I generate a new SSH keypair on the server?
  - id: ssh_delete_api_v1_ssh__delete
    intent: Delete my SSH keypairs
    question: How do I remove SSH keypairs I no longer use?
  - id: ssh_add_public_api_v1_ssh_add_public_post
    intent: Register an existing SSH public key
    question: How do I register an SSH public key I already have?
  phrasing_ops: 4
  slug: nimbusnexus-v1-account-ssh-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:account:subscriptions API from NimbusNexus — 4 operation(s) for v1:account:subscriptions.
  name: NimbusNexus V1:account:subscriptions API
  phrasing_intents:
  - id: list_my_subscriptions_api_v1_account_subscriptions_get
    intent: List my subscription preferences
    question: Which channels am I subscribed to across all my accounts?
  - id: subscribe_api_v1_account_subscriptions_post
    intent: Subscribe to channels as an anonymous user
    question: How do I subscribe to newsletters as a guest without logging in?
  - id: edit_my_subscriptions_api_v1_account_subscriptions_patch
    intent: Add or remove channels on my account
    question: How do I stop receiving billing emails on my account?
  - id: confirm_api_v1_account_subscriptions_confirm_post
    intent: Confirm a subscription by token
    question: How do I confirm my newsletter subscription after clicking the link?
  - id: unsubscribe_api_v1_account_subscriptions_unsubscribe_post
    intent: Unsubscribe by token
    question: How do I unsubscribe from one channel using the link in an email?
  - id: get_preferences_api_v1_account_subscriptions_preferences_get
    intent: Read subscription preferences by token
    question: What channels am I subscribed to, as shown in the email preferences page?
  - id: update_preferences_api_v1_account_subscriptions_preferences_patch
    intent: Update subscription preferences by token
    question: How do I turn off newsletters from a tokenized link in an email?
  phrasing_ops: 7
  slug: nimbusnexus-v1-account-subscriptions-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:authz:permission API from NimbusNexus — 3 operation(s) for v1:authz:permission.
  name: NimbusNexus V1:authz:permission API
  phrasing_intents:
  - id: create_permission_api_v1_authz_permission__post
    intent: Create a permission rule
    question: How do I grant a user or group a set of permissions in a project or workspace?
  - id: update_permission_api_v1_authz_permission__patch
    intent: Update a permission rule
    question: Can I change the permissions on a rule I already created?
  - id: get_permission_api_v1_authz_permission__get
    intent: Look up one permission rule
    question: How do I fetch a single permission rule by its ID?
  - id: delete_permission_api_v1_authz_permission__permission_id__delete
    intent: Delete a permission rule
    question: How do I remove a permission rule I no longer need?
  - id: search_permissions_api_v1_authz_permission_search_post
    intent: Search permission rules
    question: Which permission rules apply to a given subject?
  phrasing_ops: 5
  slug: nimbusnexus-v1-authz-permission-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:authz:permission:versioning API from NimbusNexus — 7 operation(s) for v1:authz:permission:versioning.
  name: NimbusNexus V1:authz:permission:versioning API
  phrasing_intents:
  - id: list_versions_api_v1_authz_permission__rule_id__versions_get
    intent: List a permission rule's version tree
    question: How do I see the version history of a permission rule?
  - id: get_version_api_v1_authz_permission__rule_id__versions__version__get
    intent: Get a permission rule's snapshot at a version
    question: What did a permission rule look like at a specific version?
  - id: diff_versions_api_v1_authz_permission__rule_id__diff_get
    intent: Diff two versions of a permission rule
    question: What changed between two versions of a permission rule?
  - id: create_draft_api_v1_authz_permission__rule_id__drafts_post
    intent: Create a draft of a permission rule
    question: How do I start a draft of a permission rule?
  - id: update_draft_api_v1_authz_permission__rule_id__drafts__version__put
    intent: Replace a permission rule draft's snapshot
    question: How do I replace the snapshot of an existing permission rule draft?
  - id: discard_draft_api_v1_authz_permission__rule_id__drafts__version__delete
    intent: Discard a permission rule draft
    question: How do I throw away a draft of a permission rule?
  - id: freeze_draft_api_v1_authz_permission__rule_id__drafts__version__freeze_post
    intent: Freeze a permission rule draft
    question: How do I make a permission rule draft immutable?
  - id: publish_api_v1_authz_permission__rule_id__publish_post
    intent: Publish a version of a permission rule
    question: How do I make a permission rule version live?
  phrasing_ops: 8
  slug: nimbusnexus-v1-authz-permission-versioning-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:authz:resource API from NimbusNexus — 1 operation(s) for v1:authz:resource.
  name: NimbusNexus V1:authz:resource API
  phrasing_intents:
  - id: get_policy_catalog_api_v1_authz_policy_catalog__get
    intent: Browse the policy catalog
    question: What policies are registered for my resources?
  phrasing_ops: 1
  slug: nimbusnexus-v1-authz-resource-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:billing:payment-methods API from NimbusNexus — 6 operation(s) for v1:billing:payment-methods.
  name: NimbusNexus V1:billing:payment Methods API
  phrasing_intents:
  - id: create_setup_intent_api_v1_payment_payment_methods_setup_intent_post
    intent: Start vaulting a card
    question: How do I let a customer save a card for later top-ups?
  - id: list_payment_methods_api_v1_payment_payment_methods__get
    intent: List saved payment methods
    question: Which cards have I saved for top-ups?
  - id: set_default_payment_method_api_v1_payment_payment_methods__payment_method_id__set_default_post
    intent: Make a saved card the default
    question: How do I make a saved card my account's default top-up card?
  - id: delete_payment_method_api_v1_payment_payment_methods__payment_method_id__delete
    intent: Remove a saved card
    question: How do I detach a card I no longer want saved?
  - id: add_funds_api_v1_payment_payment_methods__payment_method_id__add_funds_post
    intent: Top up the wallet from a saved card
    question: How do I add funds to my wallet using a saved card?
  - id: sync_topup_api_v1_payment_payment_methods_topups__attempt_id__sync_post
    intent: Finish a pending card top-up
    question: How do I finish a top-up after the customer confirms the card?
  phrasing_ops: 6
  slug: nimbusnexus-v1-billing-payment-methods-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:billing:public API from NimbusNexus — 5 operation(s) for v1:billing:public.
  name: NimbusNexus V1:billing:public API
  phrasing_intents:
  - id: get_billing_info_api_v1_billing_public_billing_info_get
    intent: Get my billing address and emails
    question: What billing address and statement email does my account have?
  - id: update_billing_info_api_v1_billing_public_billing_info_patch
    intent: Update my billing address or emails
    question: How do I change my company's billing address?
  - id: get_balances_api_v1_billing_public_balances_get
    intent: Get my prepaid, credit and postpaid balances
    question: How much prepaid cash and promotional credit do I have?
  - id: accrued_charges_api_v1_billing_public_accrued_charges_get
    intent: Get charges not yet settled
    question: How much have I used that hasn't been settled yet?
  - id: get_cash_balance_api_v1_billing_public_cash_balance_get
    intent: Get my prepaid cash balance
    question: How much prepaid cash do I have left?
  - id: list_promotion_grants_api_v1_billing_public_promotion_grants_get
    intent: List my promotional credit grants
    question: Which promotional credit grants are still active?
  phrasing_ops: 6
  slug: nimbusnexus-v1-billing-public-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:cinder:backup API from NimbusNexus — 10 operation(s) for v1:cinder:backup.
  name: NimbusNexus V1:cinder:backup API
  phrasing_intents:
  - id: volume_backup_run_trigger_by_specific_conf_api_v1_backup_restore_volume_backups_run_job_single_post
    intent: Run a volume backup with a config
    question: How do I back up a volume using a specific configuration?
  - id: volume_backup_run_trigger_by_schedule_api_v1_backup_restore_volume_backups_schedule_job_post
    intent: Trigger the volume backup scheduler
    question: How do I kick off the volume backup scheduler for a frequency?
  - id: run_backup_restore_queue_job_api_v1_backup_restore_volume_backups_backup_restore_post
    intent: Restore a completed volume backup
    question: How do I restore a completed volume backup back into a volume?
  - id: run_snapshot_restore_queue_job_api_v1_backup_restore_volume_backups_snapshot_restore_post
    intent: Restore a snapshot-type backup
    question: How do I restore a snapshot-type backup into a volume?
  - id: create_volume_backup_run_trigger_api_v1_backup_restore_volume_backups_create_backup_post
    intent: Create a volume backup
    question: How do I back up a block storage volume?
  - id: upload_existing_volume_backup_to_outside_storage_api_v1_backup_restore_volume_backups_upload_exist_post
    intent: Upload a volume backup to external storage
    question: How do I upload an existing volume backup to external storage?
  - id: update_volume_backup_api_v1_backup_restore_volume_backups__volume_backup_id__patch
    intent: Update a volume backup record
    question: How do I change the status of an existing volume backup?
  - id: delete_volume_backup_bulk_api_v1_backup_restore_volume_backups_bulk_delete
    intent: Delete several volume backups at once
    question: How do I delete multiple volume backups in one call?
  phrasing_ops: 10
  slug: nimbusnexus-v1-cinder-backup-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:cinder:backup:scheduler API from NimbusNexus — 3 operation(s) for v1:cinder:backup:scheduler.
  name: NimbusNexus V1:cinder:backup:scheduler API
  phrasing_intents:
  - id: create_backup_schedule_api_v1_backup_restore_backup_scheduler__post
    intent: Create a block storage backup schedule
    question: How do I schedule regular backups of my block storage volumes?
  - id: update_backup_schedule_api_v1_backup_restore_backup_scheduler__backup_schedule_id__patch
    intent: Update a block storage backup schedule
    question: Can I change the frequency of an existing backup schedule?
  - id: delete_backup_schedule_api_v1_backup_restore_backup_scheduler__backup_schedule_id__delete
    intent: Delete a block storage backup schedule
    question: How do I stop and remove a backup schedule?
  - id: get_backup_schedule_list_api_v1_backup_restore_backup_scheduler_list_get
    intent: List block storage backup schedules
    question: Which backup schedules exist for my domain?
  phrasing_ops: 4
  slug: nimbusnexus-v1-cinder-backup-scheduler-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:cinder:backup:scheduler:conf API from NimbusNexus — 6 operation(s) for v1:cinder:backup:scheduler:conf.
  name: NimbusNexus V1:cinder:backup:scheduler:conf API
  phrasing_intents:
  - id: create_volume_scheduler_conf_api_v1_backup_restore_volume_scheduler__post
    intent: Schedule backups for a volume
    question: How do I schedule regular backups for a specific volume?
  - id: update_volume_scheduler_conf_api_v1_backup_restore_volume_scheduler__volume_scheduler_conf_id__patch
    intent: Change a volume's backup scheduler config
    question: Can I change the schedule a volume is backed up on?
  - id: delete_volume_scheduler_conf_api_v1_backup_restore_volume_scheduler__volume_scheduler_conf_id__delete
    intent: Unschedule a volume's backups
    question: How do I stop backing up a volume by removing its scheduler config?
  - id: get_volume_scheduler_conf_list_api_v1_backup_restore_volume_scheduler_list_get
    intent: List volume backup scheduler configs
    question: Which volumes in my project have backup scheduler configs?
  - id: get_volume_scheduler_conf_detail_api_v1_backup_restore_volume_scheduler_detail__config_id__get
    intent: Get a volume scheduler config
    question: What schedule and type does a particular volume scheduler config use?
  - id: create_config_storage_api_v1_backup_restore_volume_scheduler_config_storage_post
    intent: Attach an external backup storage to a scheduler config
    question: How do I add an external storage destination to a volume scheduler config?
  - id: update_config_storage_api_v1_backup_restore_volume_scheduler_config_storage__config_storage_id__patch
    intent: Change a scheduler config's backup storage priority
    question: Can I change the priority of an external backup storage on a scheduler config?
  - id: delete_config_storage_api_v1_backup_restore_volume_scheduler_config_storage__config_storage_id__delete
    intent: Remove external backup storage from a scheduler config
    question: How do I detach an external storage destination from a volume scheduler config?
  phrasing_ops: 8
  slug: nimbusnexus-v1-cinder-backup-scheduler-conf-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:cinder:storage API from NimbusNexus — 8 operation(s) for v1:cinder:storage.
  name: NimbusNexus V1:cinder:storage API
  phrasing_intents:
  - id: volumes_artifacts_api_v1_storage_artifacts_get
    intent: Get block storage creation artifacts
    question: What images and volume types can I use to create a block storage volume?
  - id: volumes_create_api_v1_storage__post
    intent: Create a block storage volume
    question: How do I create a new block storage volume?
  - id: volumes_list_api_v1_storage__get
    intent: List block storage volumes
    question: Which block storage volumes do I have access to?
  - id: volumes_delete_api_v1_storage__delete
    intent: Delete block storage volumes
    question: How do I delete block storage volumes?
  - id: volume_update_api_v1_storage__volume_id__patch
    intent: Update a block storage volume
    question: Can I rename or retag a block storage volume?
  - id: volumes_attach_artifacts_api_v1_storage_attach_artifacts_get
    intent: Get artifacts for attaching a volume
    question: Which mount points are already in use on an instance?
  - id: volumes_attach_api_v1_storage_attach_post
    intent: Attach a block storage volume to an instance
    question: How do I attach a block storage volume to a compute instance?
  - id: volumes_detach_artifacts_api_v1_storage_detach_artifacts_get
    intent: List volumes attached to an instance
    question: Which volumes are currently attached to an instance?
  phrasing_ops: 10
  slug: nimbusnexus-v1-cinder-storage-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:designate:ptr_set API from NimbusNexus — 6 operation(s) for v1:designate:ptr_set.
  name: NimbusNexus V1:designate:ptr Set API
  phrasing_intents:
  - id: list_ptrs_api_v1_zones__zone_id__ptr__get
    intent: List PTR records in a zone
    question: Which reverse DNS PTR records are set in my DNS zone?
  - id: create_ptr_api_v1_zones__zone_id__ptr__post
    intent: Create a PTR record in a zone
    question: How do I set a reverse DNS PTR record for an IP in my DNS zone?
  - id: get_ptr_api_v1_zones__zone_id__ptr__recordset_id__get
    intent: Get a PTR record in a zone
    question: What target does a specific PTR record in my zone point to?
  - id: update_ptr_api_v1_zones__zone_id__ptr__recordset_id__put
    intent: Update a PTR record in a zone
    question: How do I change the target of a PTR record already in my zone?
  - id: delete_ptr_api_v1_zones__zone_id__ptr__recordset_id__delete
    intent: Delete a PTR record from a zone
    question: How do I remove a reverse DNS PTR record from my zone?
  - id: list_ptr_records_api_v1_ptr_records__get
    intent: List PTR records for floating IPs
    question: Which floating IPs have reverse DNS PTR records set?
  - id: get_ptr_record_api_v1_ptr_records__floatingip_id__get
    intent: Get the PTR record for a floating IP
    question: What reverse DNS name is set on a particular floating IP?
  - id: set_ptr_record_api_v1_ptr_records_set__floatingip_id__put
    intent: Set the PTR record for a floating IP
    question: How do I set a reverse DNS PTR record on a floating IP?
  phrasing_ops: 9
  slug: nimbusnexus-v1-designate-ptr-set-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:designate:record_set API from NimbusNexus — 3 operation(s) for v1:designate:record_set.
  name: NimbusNexus V1:designate:record Set API
  phrasing_intents:
  - id: create_recordset_api_v1_zones__zone_id__recordsets__post
    intent: Add a record set to a zone
    question: How do I add an A record to a DNS zone?
  - id: list_zone_recordsets_api_v1_zones__zone_id__recordsets__get
    intent: List record sets in a zone
    question: Which A and MX records are in a particular DNS zone?
  - id: get_recordset_api_v1_zones__zone_id__recordsets__recordset_id__get
    intent: Get a record set in a zone
    question: What records and TTL does a specific record set hold?
  - id: update_recordset_api_v1_zones__zone_id__recordsets__recordset_id__put
    intent: Update a record set's records or attributes
    question: How do I change the records in an existing record set?
  - id: delete_recordset_api_v1_zones__zone_id__recordsets__recordset_id__delete
    intent: Delete a DNS record set
    question: How do I delete a DNS record set I no longer need?
  - id: list_all_recordsets_api_v1_recordsets__get
    intent: List all record sets across zones
    question: Which record sets does my project own across all zones?
  phrasing_ops: 6
  slug: nimbusnexus-v1-designate-record-set-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:designate:zones API from NimbusNexus — 3 operation(s) for v1:designate:zones.
  name: NimbusNexus V1:designate:zones API
  phrasing_intents:
  - id: zone_create_api_v1_zones__post
    intent: Create a DNS zone
    question: How do I create a new DNS zone for my domain?
  - id: zones_list_api_v1_zones__get
    intent: List DNS zones
    question: Which DNS zones does my project have?
  - id: get_zones_create_artifacts_api_v1_zones_artifacts_get
    intent: Get zone creation artifacts
    question: What domain artifacts are available for creating a DNS zone?
  - id: zone_retrieve_api_v1_zones__zone_id__get
    intent: Get a DNS zone
    question: How do I look up one DNS zone by ID?
  - id: zone_update_api_v1_zones__zone_id__put
    intent: Update a DNS zone
    question: Can I change the admin email or TTL of an existing zone?
  - id: zone_delete_api_v1_zones__zone_id__delete
    intent: Delete a DNS zone
    question: How do I delete a DNS zone?
  phrasing_ops: 6
  slug: nimbusnexus-v1-designate-zones-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:designate:zones:shares API from NimbusNexus — 2 operation(s) for v1:designate:zones:shares.
  name: NimbusNexus V1:designate:zones:shares API
  phrasing_intents:
  - id: shared_zones_create_api_v1_zones__zone_id__shares__post
    intent: Share a DNS zone with a project
    question: How do I share a DNS zone with another project?
  - id: shared_zones_list_api_v1_zones__zone_id__shares__get
    intent: List projects a zone is shared with
    question: Which projects is my DNS zone shared with?
  - id: shared_zone_retrieve_api_v1_zones__zone_id__shares__shared_zone_id__get
    intent: Get a DNS zone share
    question: What are the details of one zone share?
  - id: shared_zone_delete_api_v1_zones__zone_id__shares__shared_zone_id__delete
    intent: Revoke a DNS zone share
    question: How do I stop sharing a DNS zone with a project?
  phrasing_ops: 4
  slug: nimbusnexus-v1-designate-zones-shares-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:external:connections API from NimbusNexus — 4 operation(s) for v1:external:connections.
  name: NimbusNexus V1:external:connections API
  phrasing_intents:
  - id: create_storage_api_v1_external_connections__post
    intent: Register an external backup storage destination
    question: How do I register a new external backup storage for my domain?
  - id: list_storages_api_v1_external_connections__get
    intent: List external backup storage destinations
    question: Which external backup storages are registered for my domain?
  - id: test_storage_connection_api_v1_external_connections_test_post
    intent: Test external storage credentials without saving
    question: Can I check that my external storage credentials work before saving them?
  - id: test_saved_storage_connection_api_v1_external_connections__storage_id__test_post
    intent: Test a saved external storage connection
    question: How do I check that a saved external storage connection still works?
  - id: update_storage_api_v1_external_connections__storage_id__patch
    intent: Update an external backup storage destination
    question: How do I change the URL or access data of an existing external storage?
  - id: delete_storage_api_v1_external_connections__storage_id__delete
    intent: Delete an external backup storage destination
    question: How do I remove an external backup storage from my domain?
  phrasing_ops: 6
  slug: nimbusnexus-v1-external-connections-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:glance:image API from NimbusNexus — 4 operation(s) for v1:glance:image.
  name: NimbusNexus V1:glance:image API
  phrasing_intents:
  - id: image_create_api_v1_image__post
    intent: Create an image
    question: How do I create a new image record and resolve its billing product?
  - id: images_list_api_v1_image__get
    intent: List images
    question: Which images are visible to my project?
  - id: images_delete_api_v1_image__delete
    intent: Delete images
    question: How do I delete images from my project?
  - id: image_upload_api_v1_image_file_post
    intent: Upload image contents
    question: How do I upload the binary contents of an image I already created?
  - id: image_import_api_v1_image_import_post
    intent: Import an image from a URL
    question: How do I import an image by fetching it from a remote URL?
  - id: image_update_api_v1_image__image_id__patch
    intent: Update an image
    question: How do I rename an image or change its description?
  phrasing_ops: 6
  slug: nimbusnexus-v1-glance-image-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:keystone:api_keys API from NimbusNexus — 6 operation(s) for v1:keystone:api_keys.
  name: NimbusNexus V1:keystone:api Keys API
  phrasing_intents:
  - id: access_rules_artifacts_api_v1_api_keys_access_rules_artifacts_get
    intent: List registered API methods and paths
    question: Which FastAPI methods and paths are registered for my API keys?
  - id: create_api_key_api_v1_api_keys__post
    intent: Create an application credential (API key)
    question: How do I generate a new API key for my application?
  - id: list_api_keys_api_v1_api_keys_list_get
    intent: List my application credentials
    question: Which API keys have I created?
  - id: delete_api_key_api_v1_api_keys__api_key_id__delete
    intent: Revoke an application credential
    question: How do I revoke an API key I no longer need?
  - id: get_api_key_api_v1_api_keys__api_key_id__get
    intent: Get an application credential
    question: What roles and expiry does a specific API key have?
  - id: list_access_rules_api_v1_api_keys_access_rules_list_get
    intent: List my application credential access rules
    question: Which access rules apply to my application credentials?
  - id: get_access_rule_api_v1_api_keys_access_rules__access_rule_id__get
    intent: Get an application credential access rule
    question: What does a specific access rule allow?
  - id: delete_access_rule_api_v1_api_keys_access_rules__access_rule_id__delete
    intent: Delete an application credential access rule
    question: How do I remove an access rule from my application credentials?
  phrasing_ops: 8
  slug: nimbusnexus-v1-keystone-api-keys-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:keystone:domains API from NimbusNexus — 4 operation(s) for v1:keystone:domains.
  name: NimbusNexus V1:keystone:domains API
  phrasing_intents:
  - id: find_domain_api_v1_domains__get
    intent: List domains
    question: Which domains can I see?
  - id: create_domain_api_v1_domains__post
    intent: Create a domain
    question: How do I create a new domain and get admin on it?
  - id: update_domain_api_v1_domains__patch
    intent: Update a domain
    question: Can I rename a domain or change its description?
  - id: delete_domain_api_v1_domains__delete
    intent: Delete a domain
    question: How do I delete a domain and its children?
  - id: show_domain_api_v1_domains__domain_id__get
    intent: Get a domain
    question: What are the details of one domain?
  - id: invite_to_domain_api_v1_domains_invite_post
    intent: Invite a user to a domain
    question: How do I invite someone to a domain by email?
  - id: invite_action_api_v1_domains_invite_action_post
    intent: Accept or decline a domain invite
    question: How do I accept a pending domain invitation?
  phrasing_ops: 7
  slug: nimbusnexus-v1-keystone-domains-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:keystone:groups API from NimbusNexus — 4 operation(s) for v1:keystone:groups.
  name: NimbusNexus V1:keystone:groups API
  phrasing_intents:
  - id: grant_group_api_v1_groups_grant_post
    intent: Add users to groups in one call
    question: How do I add several users to several groups in a single request?
  - id: revoke_group_api_v1_groups_revoke_post
    intent: Remove users from groups in one call
    question: How do I remove users from groups in a single request?
  - id: list_groups_api_v1_groups__get
    intent: List groups in my workspace
    question: Which groups exist in my workspace?
  - id: create_group_api_v1_groups__post
    intent: Create a group
    question: How do I create a new group in my workspace?
  - id: get_group_api_v1_groups__group_id__get
    intent: Get a group
    question: What are the details of one group?
  - id: update_group_api_v1_groups__group_id__patch
    intent: Rename or redescribe a group
    question: Can I rename an existing group?
  - id: delete_group_api_v1_groups__group_id__delete
    intent: Delete a group
    question: How do I delete a group from my workspace?
  phrasing_ops: 7
  slug: nimbusnexus-v1-keystone-groups-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:keystone:projects API from NimbusNexus — 4 operation(s) for v1:keystone:projects.
  name: NimbusNexus V1:keystone:projects API
  phrasing_intents:
  - id: find_projects_api_v1_projects__get
    intent: List projects I can access
    question: Which projects can I see in my current scope?
  - id: project_create_api_v1_projects__post
    intent: Create a project
    question: How do I create a new project in a domain?
  - id: project_delete_api_v1_projects__delete
    intent: Delete a project
    question: How do I delete a project?
  - id: project_update_api_v1_projects__project_id__patch
    intent: Update a project's name, description or enabled state
    question: Can I rename an existing project?
  - id: invite_to_project_api_v1_projects_invite_post
    intent: Invite a user to a project
    question: How do I invite a colleague to a project by email?
  - id: invite_action_api_v1_projects_invite_action_post
    intent: Accept or decline a project invitation
    question: How do I accept a pending project invitation?
  phrasing_ops: 6
  slug: nimbusnexus-v1-keystone-projects-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:keystone:quota API from NimbusNexus — 3 operation(s) for v1:keystone:quota.
  name: NimbusNexus V1:keystone:quota API
  phrasing_intents:
  - id: get_quota_usage_api_v1_quota__service__usage_get
    intent: Check current usage of a service
    question: How much of a service am I using right now?
  - id: get_quotas_api_v1_quota__service__get
    intent: Get quota limits for a service
    question: What are my quota limits for a service?
  - id: update_quotas_api_v1_quota__service__patch
    intent: Change quota limits for a service
    question: How do I raise my quota limits for a service?
  - id: reset_quotas_api_v1_quota__service__reset_post
    intent: Reset a service's quotas to defaults
    question: How do I reset a service's quotas back to default?
  phrasing_ops: 4
  slug: nimbusnexus-v1-keystone-quota-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:keystone:quota:request API from NimbusNexus — 5 operation(s) for v1:keystone:quota:request.
  name: NimbusNexus V1:keystone:quota:request API
  phrasing_intents:
  - id: get_quota_request_list_api_v1_quota_request_list_get
    intent: List quota change requests
    question: Which quota change requests have I submitted for my project?
  - id: get_quota_request_api_v1_quota_request__get
    intent: Get a quota change request
    question: What are the details of one quota request I submitted?
  - id: create_quota_request_api_v1_quota_request__post
    intent: Request a quota increase
    question: How do I ask for more quota on a service?
  - id: update_quota_request_api_v1_quota_request__patch
    intent: Edit a quota request
    question: Can I change the amount I asked for on a quota request?
  - id: delete_quota_request_api_v1_quota_request__delete
    intent: Delete a quota request
    question: Can I withdraw a quota change request I submitted?
  - id: admin_approve_quota_request_api_v1_quota_request_approve_post
    intent: Approve a quota request
    question: How do I approve a pending quota change request?
  - id: admin_reject_quota_request_api_v1_quota_request_reject_post
    intent: Reject a quota request
    question: How do I turn down a quota change request?
  - id: admin_mark_quota_request_for_update_api_v1_quota_request_update_post
    intent: Ask the requester to update a quota request
    question: How do I ask the requester to fix a quota request?
  phrasing_ops: 8
  slug: nimbusnexus-v1-keystone-quota-request-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:keystone:roles API from NimbusNexus — 5 operation(s) for v1:keystone:roles.
  name: NimbusNexus V1:keystone:roles API
  phrasing_intents:
  - id: get_role_assignments_api_v1_roles_assignments_get
    intent: List role assignments
    question: Which users and groups hold which roles across my projects?
  - id: grant_role_api_v1_roles_grant_post
    intent: Grant roles to users or groups
    question: How do I give users or groups a role on a project, domain or system?
  - id: revoke_role_api_v1_roles_revoke_post
    intent: Revoke roles from users or groups
    question: How do I take a role away from users or groups?
  - id: list_roles_api_v1_roles__get
    intent: List roles available to me
    question: What roles can I assign to users in my workspace?
  - id: create_role_api_v1_roles__post
    intent: Create a role
    question: How do I create a new role for my workspace?
  - id: get_role_api_v1_roles__role_id__get
    intent: Get a role
    question: What are the details of a specific role?
  - id: update_role_api_v1_roles__role_id__patch
    intent: Update a role
    question: How do I rename a role?
  - id: delete_role_api_v1_roles__role_id__delete
    intent: Delete a role
    question: How do I delete a role I no longer need?
  phrasing_ops: 8
  slug: nimbusnexus-v1-keystone-roles-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:keystone:trusts API from NimbusNexus — 2 operation(s) for v1:keystone:trusts.
  name: NimbusNexus V1:keystone:trusts API
  phrasing_intents:
  - id: list_trusts_api_v1_trusts__get
    intent: List my trust delegations
    question: Which trust delegations have I created or been given?
  - id: get_trust_api_v1_trusts__trust_id__get
    intent: Get a trust delegation
    question: What does one trust delegation contain?
  - id: delete_trust_api_v1_trusts__trust_id__delete
    intent: Revoke a trust delegation
    question: How do I revoke a trust delegation I created?
  phrasing_ops: 3
  slug: nimbusnexus-v1-keystone-trusts-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:keystone:users API from NimbusNexus — 2 operation(s) for v1:keystone:users.
  name: NimbusNexus V1:keystone:users API
  phrasing_intents:
  - id: list_users_api_v1_users__get
    intent: List users in my workspace
    question: Which users exist in my workspace?
  - id: create_user_api_v1_users__post
    intent: Create a user in my workspace
    question: How do I add a new user to my workspace?
  - id: get_user_api_v1_users__user_id__get
    intent: Get a user by ID
    question: What are the details of one user?
  - id: update_user_api_v1_users__user_id__patch
    intent: Update a user's details
    question: Can I rename a user or change their password?
  - id: delete_user_api_v1_users__user_id__delete
    intent: Delete a user
    question: How do I permanently remove a user?
  phrasing_ops: 5
  slug: nimbusnexus-v1-keystone-users-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:neutron:address_group API from NimbusNexus — 4 operation(s) for v1:neutron:address_group.
  name: NimbusNexus V1:neutron:address Group API
  phrasing_intents:
  - id: create_address_group_api_v1_address_group__post
    intent: Create an address group
    question: How do I group IP addresses so security group rules can reference them?
  - id: list_address_groups_api_v1_address_group__get
    intent: List address groups
    question: Which IP address groups exist in my project?
  - id: get_address_group_api_v1_address_group__address_group_id__get
    intent: Get an address group
    question: What CIDR ranges are in a particular address group?
  - id: update_address_group_api_v1_address_group__address_group_id__put
    intent: Rename or redescribe an address group
    question: Can I rename an address group I already created?
  - id: delete_address_group_api_v1_address_group__address_group_id__delete
    intent: Delete an address group
    question: How do I remove an address group I no longer need?
  - id: add_addresses_api_v1_address_group__address_group_id__add_addresses_put
    intent: Add CIDR ranges to an address group
    question: How do I add more IP ranges to an existing address group?
  - id: remove_addresses_api_v1_address_group__address_group_id__remove_addresses_put
    intent: Remove CIDR ranges from an address group
    question: How do I take IP ranges out of an address group?
  phrasing_ops: 7
  slug: nimbusnexus-v1-neutron-address-group-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:neutron:bandwidth API from NimbusNexus — 1 operation(s) for v1:neutron:bandwidth.
  name: NimbusNexus V1:neutron:bandwidth API
  phrasing_intents:
  - id: bandwidth_resize_api_v1_bandwidth_resize_post
    intent: Resize a port, floating IP or router gateway bandwidth
    question: How do I raise the bandwidth limit on a floating IP?
  phrasing_ops: 1
  slug: nimbusnexus-v1-neutron-bandwidth-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:neutron:floating_ip API from NimbusNexus — 5 operation(s) for v1:neutron:floating_ip.
  name: NimbusNexus V1:neutron:floating Ip API
  phrasing_intents:
  - id: floating_ips_list_api_v1_floating_ip__get
    intent: List floating IPs in my project
    question: Which floating IPs are attached to my compute instances, routers or load balancers?
  - id: delete_ips_api_v1_floating_ip__delete
    intent: Delete floating IPs by ID
    question: How do I release several floating IPs at once?
  - id: floating_ip_artifacts_api_v1_floating_ip_artifacts_get
    intent: Get floating IP allocation artifacts
    question: What floating IPs, networks and interfaces can I reserve for allocation?
  - id: allocate_ip_api_v1_floating_ip_allocate_post
    intent: Allocate a floating IP to a VM port
    question: How do I attach a floating IP to a VM port and bill bandwidth?
  - id: reserve_ip_api_v1_floating_ip_reserve_post
    intent: Reserve a floating IP without binding it
    question: Can I reserve a floating IP on an external network without attaching it to a port?
  - id: deallocate_ip_api_v1_floating_ip_deallocate_post
    intent: Detach or delete a floating IP
    question: How do I detach a floating IP from its port?
  phrasing_ops: 6
  slug: nimbusnexus-v1-neutron-floating-ip-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:neutron:network API from NimbusNexus — 3 operation(s) for v1:neutron:network.
  name: NimbusNexus V1:neutron:network API
  phrasing_intents:
  - id: network_artifacts_api_v1_network_artifacts_get
    intent: List network availability zones and QoS policies
    question: Which availability zones and QoS policies can I use when creating a network?
  - id: create_network_api_v1_network__post
    intent: Create a virtual network
    question: How do I create a new virtual network in my project?
  - id: list_networks_api_v1_network__get
    intent: List virtual networks
    question: What virtual networks do I own in my project?
  - id: get_network_api_v1_network__network_id__get
    intent: Get a virtual network
    question: What are the details of one virtual network?
  - id: update_network_api_v1_network__network_id__put
    intent: Update a virtual network
    question: How do I rename an existing network or change its MTU?
  - id: delete_network_api_v1_network__network_id__delete
    intent: Delete a virtual network
    question: How do I delete a virtual network?
  phrasing_ops: 6
  slug: nimbusnexus-v1-neutron-network-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:neutron:port API from NimbusNexus — 3 operation(s) for v1:neutron:port.
  name: NimbusNexus V1:neutron:port API
  phrasing_intents:
  - id: port_artifacts_api_v1_portal_port_artifacts_get
    intent: List subnets and QoS policies for ports
    question: Which subnets and QoS policies can I use when creating a port?
  - id: create_port_api_v1_portal_port__post
    intent: Create a network port
    question: How do I create a port on a network and attach it to a server?
  - id: list_ports_api_v1_portal_port__get
    intent: List network ports in a project
    question: Which network ports belong to my project?
  - id: get_port_api_v1_portal_port__port_id__get
    intent: Get a network port
    question: What are the details of one network port?
  - id: update_port_api_v1_portal_port__port_id__put
    intent: Update a network port
    question: How do I change the admin state or security groups on an existing port?
  - id: delete_port_api_v1_portal_port__port_id__delete
    intent: Delete a network port
    question: How do I delete a port that is still in use?
  phrasing_ops: 6
  slug: nimbusnexus-v1-neutron-port-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:neutron:qos API from NimbusNexus — 2 operation(s) for v1:neutron:qos.
  name: NimbusNexus V1:neutron:qos API
  phrasing_intents:
  - id: create_qos_policy_api_v1_qos__post
    intent: Create a QoS policy
    question: How do I create a new QoS policy for my project?
  - id: list_qos_policies_api_v1_qos__get
    intent: List QoS policies
    question: Which QoS policies are available to my project?
  - id: get_qos_policy_api_v1_qos__policy_id__get
    intent: Get a QoS policy
    question: What are the details of one QoS policy?
  - id: update_qos_policy_api_v1_qos__policy_id__put
    intent: Update a QoS policy
    question: How do I change the description of an existing QoS policy?
  - id: delete_qos_policy_api_v1_qos__policy_id__delete
    intent: Delete a QoS policy
    question: How do I delete a QoS policy?
  phrasing_ops: 5
  slug: nimbusnexus-v1-neutron-qos-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:neutron:qos:bandwidth_limit API from NimbusNexus — 2 operation(s) for v1:neutron:qos:bandwidth_limit.
  name: NimbusNexus V1:neutron:qos:bandwidth Limit API
  phrasing_intents:
  - id: create_qos_bandwidth_limit_api_v1_qos_bandwidth_limit__policy_id__bandwidth_limit_rules_post
    intent: Add a bandwidth limit rule to a QoS policy
    question: How do I cap bandwidth on a QoS policy for a project?
  - id: list_qos_bandwidth_limits_api_v1_qos_bandwidth_limit__policy_id__bandwidth_limit_rules_get
    intent: List QoS bandwidth limit rules
    question: Which bandwidth limit rules are attached to my QoS policy?
  - id: get_qos_bandwidth_limit_api_v1_qos_bandwidth_limit__policy_id__bandwidth_limit_rules__rule_id__get
    intent: Get a QoS bandwidth limit rule
    question: What are the settings of one QoS bandwidth limit rule?
  - id: update_qos_bandwidth_limit_api_v1_qos_bandwidth_limit__policy_id__bandwidth_limit_rules__rule_id__put
    intent: Update a QoS bandwidth limit rule
    question: Can I raise the bandwidth cap on an existing QoS rule?
  - id: delete_qos_bandwidth_limit_api_v1_qos_bandwidth_limit__policy_id__bandwidth_limit_rules__rule_id__delete
    intent: Delete a QoS bandwidth limit rule
    question: How do I remove a bandwidth limit from a QoS policy?
  phrasing_ops: 5
  slug: nimbusnexus-v1-neutron-qos-bandwidth-limit-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:neutron:qos:dscp_rules API from NimbusNexus — 2 operation(s) for v1:neutron:qos:dscp_rules.
  name: NimbusNexus V1:neutron:qos:dscp Rules API
  phrasing_intents:
  - id: create_qos_dscp_marking_rules_api_v1_qos_dscp_rules__policy_id__dscp_marking_rules_post
    intent: Mark packets with a DSCP value on a QoS policy
    question: How do I mark packets with a DSCP value on a QoS policy?
  - id: list_qos_dscp_marking_rules_api_v1_qos_dscp_rules__policy_id__dscp_marking_rules_get
    intent: List DSCP marking rules on a QoS policy
    question: Which DSCP markings are attached to my QoS policy?
  - id: get_qos_dscp_marking_rules_api_v1_qos_dscp_rules__policy_id__dscp_marking_rules__dscp_rule_id__get
    intent: Get one DSCP marking rule
    question: What DSCP mark does a particular rule on my QoS policy carry?
  - id: update_qos_dscp_marking_rules_api_v1_qos_dscp_rules__policy_id__dscp_marking_rules__dscp_rule_id__put
    intent: Change a DSCP marking rule
    question: How do I change the DSCP mark on an existing QoS rule?
  - id: delete_qos_dscp_marking_rules_api_v1_qos_dscp_rules__policy_id__dscp_marking_rules__dscp_rule_id__delete
    intent: Remove a DSCP marking rule
    question: How do I remove a DSCP marking rule from a QoS policy?
  phrasing_ops: 5
  slug: nimbusnexus-v1-neutron-qos-dscp-rules-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:neutron:qos:minimum_bandwidth_rule API from NimbusNexus — 2 operation(s) for v1:neutron:qos:minimum_bandwidth_rule.
  name: NimbusNexus V1:neutron:qos:minimum Bandwidth Rule API
  phrasing_intents:
  - id: create_qos_minimum_bandwidth_rule_api_v1_qos_minimum_bandwidth_rule__policy_id__minimum_bandwidth_rules_post
    intent: Create a minimum bandwidth rule on a QoS policy
    question: How do I cap the minimum bandwidth for a direction on a QoS policy?
  - id: list_qos_minimum_bandwidth_rules_api_v1_qos_minimum_bandwidth_rule__policy_id__minimum_bandwidth_rules_get
    intent: List minimum bandwidth rules on a QoS policy
    question: Which minimum bandwidth rules apply to a QoS policy?
  - id: get_qos_minimum_bandwidth_rule_api_v1_qos_minimum_bandwidth_rule__policy_id__minimum_bandwidth_rules__rule_id__get
    intent: Get a minimum bandwidth rule
    question: What priority and minimum bandwidth does one QoS policy rule set?
  - id: update_qos_minimum_bandwidth_rule_api_v1_qos_minimum_bandwidth_rule__policy_id__minimum_bandwidth_rules__rule_id__put
    intent: Update a QoS minimum bandwidth rule
    question: How do I raise the minimum bandwidth of an existing rule?
  - id: delete_qos_minimum_bandwidth_rule_api_v1_qos_minimum_bandwidth_rule__policy_id__minimum_bandwidth_rules__rule_id__delete
    intent: Delete a minimum bandwidth rule
    question: How do I remove a minimum bandwidth rule from a QoS policy?
  phrasing_ops: 5
  slug: nimbusnexus-v1-neutron-qos-minimum-bandwidth-rule-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:neutron:rbac API from NimbusNexus — 3 operation(s) for v1:neutron:rbac.
  name: NimbusNexus V1:neutron:rbac API
  phrasing_intents:
  - id: rbac_policy_artifacts_api_v1_rbac_policy_artifacts_get
    intent: List RBAC policy artifacts
    question: What RBAC policy artifacts exist in a domain or project?
  - id: show_rbac_policy_api_v1_rbac_policy__rbac_policy_id__get
    intent: Get a networking RBAC policy
    question: How do I view one networking RBAC policy by ID?
  - id: delete_rbac_policy_api_v1_rbac_policy__rbac_policy_id__delete
    intent: Delete a networking RBAC policy
    question: How do I revoke a networking RBAC policy?
  - id: create_rbac_policy_api_v1_rbac_policy__post
    intent: Share a network object with another project
    question: How do I let another project access a network object?
  - id: update_rbac_policy_api_v1_rbac_policy__put
    intent: Update an existing RBAC policy
    question: How do I change the target tenant of an RBAC policy I already created?
  - id: list_rbac_policies_api_v1_rbac_policy__get
    intent: List networking RBAC policies
    question: Which RBAC policies apply to a given object type and action?
  phrasing_ops: 6
  slug: nimbusnexus-v1-neutron-rbac-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:neutron:router API from NimbusNexus — 8 operation(s) for v1:neutron:router.
  name: NimbusNexus V1:neutron:router API
  phrasing_intents:
  - id: create_router_api_v1_router__post
    intent: Create a virtual router
    question: How do I create a virtual router with an external gateway?
  - id: list_routers_api_v1_router__get
    intent: List virtual routers
    question: Which virtual routers exist in my project?
  - id: router_artifacts_api_v1_router_artifacts_get
    intent: List networks and subnets for routers
    question: What external networks and subnets can I attach to a router?
  - id: get_router_api_v1_router__router_id__get
    intent: Get a virtual router
    question: What are the details of one virtual router?
  - id: update_router_api_v1_router__router_id__put
    intent: Update a virtual router
    question: How do I change a router's external gateway?
  - id: delete_router_api_v1_router__router_id__delete
    intent: Delete a virtual router
    question: How do I delete a virtual router?
  - id: list_router_interfaces_api_v1_router__router_id__interface_get
    intent: List a router's interfaces
    question: Which ports are attached to my router?
  - id: add_router_interface_api_v1_router__router_id__interface_put
    intent: Attach a subnet or port to a router
    question: How do I attach a subnet to a router?
  phrasing_ops: 13
  slug: nimbusnexus-v1-neutron-router-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:neutron:security_group API from NimbusNexus — 5 operation(s) for v1:neutron:security_group.
  name: NimbusNexus V1:neutron:security Group API
  phrasing_intents:
  - id: groups_list_api_v1_security_group__get
    intent: List security groups in my project
    question: Which security groups exist in my project?
  - id: group_create_api_v1_security_group__post
    intent: Create a security group
    question: How do I create a new security group?
  - id: group_delete_api_v1_security_group__delete
    intent: Delete a security group
    question: Can I delete a security group that is still in use?
  - id: instance_groups_list_api_v1_security_group_instance_get
    intent: List security groups on an instance
    question: Which security groups are attached to a given instance?
  - id: instance_groups_update_api_v1_security_group_instance_put
    intent: Set an instance's security groups
    question: How do I attach a specific set of security groups to an instance?
  - id: group_update_api_v1_security_group__security_group_id__put
    intent: Update a security group
    question: Can I rename an existing security group?
  - id: rule_create_api_v1_security_group_rule_post
    intent: Add an ingress or egress rule to a security group
    question: How do I allow inbound SSH traffic to a security group?
  - id: rule_delete_api_v1_security_group_rule_delete_delete
    intent: Delete security group rules
    question: Can I remove several security group rules at once?
  phrasing_ops: 8
  slug: nimbusnexus-v1-neutron-security-group-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:neutron:subnet API from NimbusNexus — 3 operation(s) for v1:neutron:subnet.
  name: NimbusNexus V1:neutron:subnet API
  phrasing_intents:
  - id: subnet_artifacts_api_v1_subnet_artifacts_get
    intent: List interfaces a subnet can attach to
    question: Which networks and subnet pools can I attach a new subnet to?
  - id: create_subnet_api_v1_subnet__post
    intent: Create a subnet on a network
    question: How do I create a subnet on an existing virtual network?
  - id: list_subnets_api_v1_subnet__get
    intent: List subnets in a project
    question: Which subnets exist in my project?
  - id: get_subnet_api_v1_subnet__subnet_id__get
    intent: Get a subnet
    question: What are the details of one subnet?
  - id: update_subnet_api_v1_subnet__subnet_id__put
    intent: Update a subnet
    question: Can I change a subnet's DNS nameservers or gateway?
  - id: delete_subnet_api_v1_subnet__subnet_id__delete
    intent: Delete a subnet
    question: How do I delete a subnet?
  phrasing_ops: 6
  slug: nimbusnexus-v1-neutron-subnet-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:neutron:subnet:pool API from NimbusNexus — 2 operation(s) for v1:neutron:subnet:pool.
  name: NimbusNexus V1:neutron:subnet:pool API
  phrasing_intents:
  - id: create_subnet_pool_api_v1_subnet_pool__post
    intent: Create a subnet pool
    question: How do I create a pool of CIDR prefixes for subnets?
  - id: list_subnet_pools_api_v1_subnet_pool__get
    intent: List subnet pools
    question: Which subnet pools exist in my project?
  - id: get_subnet_pool_api_v1_subnet_pool__subnet_pool_id__get
    intent: Get a subnet pool
    question: What prefixes and default length does a subnet pool have?
  - id: update_subnet_pool_api_v1_subnet_pool__subnet_pool_id__put
    intent: Update a subnet pool
    question: How do I change the default prefix length of an existing subnet pool?
  - id: delete_subnet_pool_api_v1_subnet_pool__subnet_pool_id__delete
    intent: Delete a subnet pool
    question: How do I delete a subnet pool I no longer need?
  phrasing_ops: 5
  slug: nimbusnexus-v1-neutron-subnet-pool-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:nova:flavor API from NimbusNexus — 1 operation(s) for v1:nova:flavor.
  name: NimbusNexus V1:nova:flavor API
  phrasing_intents:
  - id: list_flavors_api_v1_flavor__get
    intent: List compute flavors
    question: What instance types are available for my Nova cloud?
  - id: create_flavor_api_v1_flavor__post
    intent: Create a compute flavor
    question: How do I define a custom instance type with a given vCPU and RAM count?
  phrasing_ops: 2
  slug: nimbusnexus-v1-nova-flavor-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:nova:instance API from NimbusNexus — 9 operation(s) for v1:nova:instance.
  name: NimbusNexus V1:nova:instance API
  phrasing_intents:
  - id: instance_create_artifacts_api_v1_instance_artifacts_get
    intent: List instance creation artifacts
    question: What images, networks and security groups can I use when provisioning a new instance?
  - id: list_instances_api_v1_instance__get
    intent: List virtual machine instances
    question: Which virtual machines do I have access to in my project?
  - id: create_instance_api_v1_instance__post
    intent: Provision a new virtual machine instance
    question: How do I spin up a new VM with a specific image, flavor and network?
  - id: instances_action_api_v1_instance_action_post
    intent: Power or lifecycle actions on instances
    question: How do I reboot or suspend several instances at once?
  - id: console_api_v1_instance__instance_id__console_get
    intent: Open a console session for an instance
    question: How do I open a VNC or serial console to a running instance?
  - id: list_instance_groups_api_v1_instance_server_groups_get
    intent: List server groups
    question: Which affinity and anti-affinity server groups exist for VM placement?
  - id: create_instance_group_api_v1_instance_server_groups_post
    intent: Create a server group
    question: How do I create an affinity group so VMs stay on the same host?
  - id: delete_instance_groups_api_v1_instance_server_groups_delete
    intent: Delete server groups
    question: How do I delete server groups by ID?
  phrasing_ops: 13
  slug: nimbusnexus-v1-nova-instance-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:nova:instance-interface API from NimbusNexus — 3 operation(s) for v1:nova:instance-interface.
  name: NimbusNexus V1:nova:instance Interface API
  phrasing_intents:
  - id: list_interfaces_api_v1_instance__server_id__interfaces__get
    intent: List a VM's attached network interfaces
    question: Which network ports are attached to my virtual machine?
  - id: attach_interface_api_v1_instance__server_id__interfaces__post
    intent: Attach a network interface to a VM
    question: How do I add a new network port to a virtual machine?
  - id: detach_interface_api_v1_instance__server_id__interfaces__port_id__delete
    intent: Detach a network interface from a VM
    question: How do I detach a port from a virtual machine?
  - id: interface_artifacts_api_v1_instance__server_id__interfaces_artifacts_get
    intent: Get networks and ports for a VM
    question: What networks and subnets can I attach to a VM?
  phrasing_ops: 4
  slug: nimbusnexus-v1-nova-instance-interface-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:octavia:health_monitors API from NimbusNexus — 2 operation(s) for v1:octavia:health_monitors.
  name: NimbusNexus V1:octavia:health Monitors API
  phrasing_intents:
  - id: create_health_monitor_api_v1_health_monitors__post
    intent: Create a health monitor
    question: How do I add a health monitor to a pool?
  - id: list_health_monitor_api_v1_health_monitors__get
    intent: List health monitors
    question: Which health monitors are watching my load balancer pools?
  - id: get_health_monitor_api_v1_health_monitors__healthmonitor_id__get
    intent: Get a health monitor
    question: What delay and timeout does a specific health monitor have?
  - id: update_health_monitor_api_v1_health_monitors__healthmonitor_id__patch
    intent: Update a health monitor
    question: Can I change the delay or timeout on an existing health monitor?
  - id: delete_health_monitor_api_v1_health_monitors__healthmonitor_id__delete
    intent: Delete a health monitor
    question: How do I remove a health monitor from a pool?
  phrasing_ops: 5
  slug: nimbusnexus-v1-octavia-health-monitors-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:octavia:listeners API from NimbusNexus — 3 operation(s) for v1:octavia:listeners.
  name: NimbusNexus V1:octavia:listeners API
  phrasing_intents:
  - id: create_listener_api_v1_listeners__post
    intent: Create a listener on a load balancer
    question: How do I attach a listener to a load balancer?
  - id: list_listeners_api_v1_listeners__get
    intent: List load balancer listeners
    question: Which listeners are attached to a load balancer?
  - id: get_listener_api_v1_listeners__listener_id__get
    intent: Get a listener
    question: What protocol and port does a listener use?
  - id: update_listener_api_v1_listeners__listener_id__patch
    intent: Update a listener
    question: Can I change a listener's default pool or TLS container?
  - id: delete_listener_api_v1_listeners__listener_id__delete
    intent: Delete a listener
    question: How do I remove a listener from a load balancer?
  - id: get_listener_stats_api_v1_listeners__listener_id__stats_get
    intent: Get listener traffic stats
    question: How much traffic is a listener handling?
  phrasing_ops: 6
  slug: nimbusnexus-v1-octavia-listeners-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:octavia:loadbalancers API from NimbusNexus — 4 operation(s) for v1:octavia:loadbalancers.
  name: NimbusNexus V1:octavia:loadbalancers API
  phrasing_intents:
  - id: create_load_balancer_api_v1_loadbalancers__post
    intent: Create a load balancer
    question: How do I create a load balancer in a project?
  - id: list_load_balancers_api_v1_loadbalancers__get
    intent: List load balancers
    question: Which load balancers exist in my project?
  - id: get_load_balancer_api_v1_loadbalancers__loadbalancer_id__get
    intent: Get a load balancer's details
    question: What are the VIP and provisioning details of one load balancer?
  - id: update_load_balancer_api_v1_loadbalancers__loadbalancer_id__patch
    intent: Update a load balancer
    question: Can I rename a load balancer or change its admin state?
  - id: delete_load_balancer_api_v1_loadbalancers__loadbalancer_id__delete
    intent: Delete a load balancer
    question: How do I delete a load balancer?
  - id: get_load_balancer_stats_api_v1_loadbalancers__loadbalancer_id__stats_get
    intent: Get a load balancer's traffic stats
    question: How much traffic is my load balancer handling?
  - id: get_load_balancer_status_api_v1_loadbalancers__loadbalancer_id__status_get
    intent: Get a load balancer's status tree
    question: Is my load balancer operational and provisioning?
  phrasing_ops: 7
  slug: nimbusnexus-v1-octavia-loadbalancers-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:octavia:members API from NimbusNexus — 2 operation(s) for v1:octavia:members.
  name: NimbusNexus V1:octavia:members API
  phrasing_intents:
  - id: create_member_api_v1_pools__pool_id__members__post
    intent: Add a backend member to a pool
    question: How do I add a new backend server to a load balancer pool?
  - id: list_members_api_v1_pools__pool_id__members__get
    intent: List members of a load balancer pool
    question: Which backend servers are members of a load balancer pool?
  - id: batch_update_members_api_v1_pools__pool_id__members__put
    intent: Replace or add all members of a pool
    question: How do I replace every backend member of a pool in one request?
  - id: get_member_api_v1_pools__pool_id__members__member_id__get
    intent: Get one backend member of a pool
    question: What is the admin state and weight of a specific pool member?
  - id: update_member_api_v1_pools__pool_id__members__member_id__patch
    intent: Update a backend member's attributes
    question: How do I change the admin state of an existing pool member?
  - id: delete_member_api_v1_pools__pool_id__members__member_id__delete
    intent: Remove a backend member from a pool
    question: How do I take a backend server out of a load balancer pool?
  phrasing_ops: 6
  slug: nimbusnexus-v1-octavia-members-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:octavia:pools API from NimbusNexus — 2 operation(s) for v1:octavia:pools.
  name: NimbusNexus V1:octavia:pools API
  phrasing_intents:
  - id: create_pool_api_v1_pools__post
    intent: Create a backend pool
    question: How do I add a pool of backends to a load balancer?
  - id: list_pools_api_v1_pools__get
    intent: List backend pools
    question: Which backend pools exist on my load balancers?
  - id: get_pool_api_v1_pools__pool_id__get
    intent: Get a backend pool
    question: What protocol and algorithm does a given pool use?
  - id: update_pool_api_v1_pools__pool_id__patch
    intent: Update a backend pool
    question: Can I change the algorithm of an existing pool?
  - id: delete_pool_api_v1_pools__pool_id__delete
    intent: Delete a backend pool
    question: How do I remove a pool of backends from a load balancer?
  phrasing_ops: 5
  slug: nimbusnexus-v1-octavia-pools-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:pricing:pricing API from NimbusNexus — 6 operation(s) for v1:pricing:pricing.
  name: NimbusNexus V1:pricing:pricing API
  phrasing_intents:
  - id: vm_pricing_api_v1_pricing_vm_get
    intent: Get virtual machine pricing
    question: How much does a virtual machine of a given CPU and RAM cost?
  - id: storage_pricing_api_v1_pricing_storage_get
    intent: Get block storage pricing
    question: What does block storage cost per gigabyte?
  - id: port_pricing_api_v1_pricing_port_get
    intent: Get networking port pricing
    question: How much do virtual network ports cost?
  - id: floating_ip_pricing_api_v1_pricing_floating_ip_get
    intent: Get floating IP pricing
    question: How much does a floating IP address cost?
  - id: image_pricing_api_v1_pricing_image_get
    intent: Get image storage pricing
    question: How much does image storage cost?
  - id: bandwidth_pricing_api_v1_pricing_bandwidth_get
    intent: Get outbound bandwidth pricing
    question: What does outbound network bandwidth cost?
  phrasing_ops: 6
  slug: nimbusnexus-v1-pricing-pricing-api
- baseURL: https://api.nimbusnexus.net
  baseurl_source: declared
  description: The v1:swift:object_storage API from NimbusNexus — 9 operation(s) for v1:swift:object_storage.
  name: NimbusNexus V1:swift:object Storage API
  phrasing_intents:
  - id: create_container_api_v1_object_storage__post
    intent: Create an object storage container
    question: How do I create a new container for storing files?
  - id: list_containers_api_v1_object_storage__get
    intent: List object storage containers
    question: Which object storage containers belong to my project?
  - id: mint_storage_credential_api_v1_object_storage_credentials_post
    intent: Mint a short-lived storage credential
    question: How do I get a short-lived trust for object storage without exposing my full token?
  - id: revoke_storage_credential_api_v1_object_storage_credentials__trust_id__delete
    intent: Revoke an object storage credential
    question: Can I revoke a storage credential I minted earlier?
  - id: delete_container_api_v1_object_storage__container_name__delete
    intent: Delete an object storage container
    question: How do I delete a container that still holds objects?
  - id: get_container_metadata_api_v1_object_storage__container_name__get
    intent: Get a container's metadata
    question: What metadata headers are set on a container?
  - id: head_container_api_v1_object_storage__container_name__head
    intent: Check a container's metadata headers
    question: Can I fetch a container's metadata headers without a response body?
  - id: update_container_metadata_api_v1_object_storage__container_name__patch
    intent: Update a container's metadata
    question: How do I change the metadata on an existing container?
  phrasing_ops: 18
  slug: nimbusnexus-v1-swift-object-storage-api
artifact_total: 69
common:
- group: other
  href: https://artifacts.apis.io/nimbusnexus/capabilities/nimbusnexus-capability-edges.yml
  title: NimbusNexus Business Capability Map
  type: CapabilityMap
  url: capabilities/nimbusnexus-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nimbusnexus/agentic-access/nimbusnexus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nimbusnexus-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nimbusnexus/plans/nimbusnexus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nimbusnexus-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nimbusnexus/rules/nimbusnexus-rules.yml
  title: ''
  type: Spectral
  url: rules/nimbusnexus-rules.yml
- group: design
  href: https://artifacts.apis.io/nimbusnexus/json-ld/nimbusnexus-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nimbusnexus-context.jsonld
- group: design
  href: https://artifacts.apis.io/nimbusnexus/vocabulary/nimbusnexus-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nimbusnexus-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nimbusnexus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nimbusnexus/data-model/nimbusnexus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nimbusnexus-data-model.yml
- group: design
  href: https://artifacts.apis.io/nimbusnexus/conventions/nimbusnexus-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nimbusnexus-conventions.yml
- group: design
  href: https://artifacts.apis.io/nimbusnexus/conventions/nimbusnexus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nimbusnexus-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nimbusnexus/authentication/nimbusnexus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nimbusnexus-authentication.yml
- group: operate
  href: https://artifacts.apis.io/nimbusnexus/lifecycle/nimbusnexus-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nimbusnexus-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nimbusnexus/lifecycle/nimbusnexus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nimbusnexus-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nimbusnexus/errors/nimbusnexus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nimbusnexus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nimbusnexus/conformance/nimbusnexus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nimbusnexus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nimbusnexus/llms/nimbusnexus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nimbusnexus-llms.txt
- group: other
  href: https://artifacts.apis.io/nimbusnexus/hosts/nimbusnexus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nimbusnexus-hosts.yml
- group: other
  href: https://artifacts.apis.io/nimbusnexus/vendors/nimbusnexus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nimbusnexus-vendors.yml
- group: build
  href: https://artifacts.apis.io/nimbusnexus/packages/nimbusnexus-packages.yml
  title: ''
  type: SDKs
  url: packages/nimbusnexus-packages.yml
- group: build
  href: https://artifacts.apis.io/nimbusnexus/packages/nimbusnexus-packages.yml
  title: ''
  type: Packages
  url: packages/nimbusnexus-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.nimbusnexus.net/webhooks
- group: auth
  title: ''
  type: Security
  url: https://www.nimbusnexus.net/contact/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NimbusNexus
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.nimbusnexus.net/changelog
- group: auth
  href: https://artifacts.apis.io/nimbusnexus/security/nimbusnexus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nimbusnexus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nimbusnexus.net/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nimbusnexus.net/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.nimbusnexus.net/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.nimbusnexus.net/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.nimbusnexus.net/contact/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nimbusnexus.net/pricing
- group: start
  title: ''
  type: SignUp
  url: https://auth.nimbusnexus.net/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nimbusnexus.net/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nimbusnexus.net/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/nimbusnexus/terms/nimbusnexus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nimbusnexus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nimbusnexus/privacy/nimbusnexus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nimbusnexus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nimbusnexus/eligibility/nimbusnexus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nimbusnexus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nimbusnexus/ai-preferences/nimbusnexus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nimbusnexus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nimbusnexus/data-license/nimbusnexus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nimbusnexus-data-license.yml
coverage:
  checked: '2026-10-18'
  detail: Documentation pages are rendered JavaScript and no OpenAPI or other contract was found.
  evidence:
  - status: 404
    url: https://api.nimbusnexus.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-18'
description: NimbusNexus provides cloud hosting, webhooks, and test inboxes. It offers virtual machines, managed databases, block and object storage, cold archival storage, and a suite of developer tools like JSON formatter, JWT decoder, and a mosaic editor. The platform includes disposable email inboxes for testing, QR code generators, and business tools. With a focus on API‑first services, NimbusNexus enables developers to build, deploy, and monitor applications via robust, API‑accessible infrastructure.
finops:
- has_sources: true
  method: derived
  name: NimbusNexus Finops
  primary_unit: subscription
  service_category: ''
  slug: nimbusnexus-finops
  template: false
image: https://www.nimbusnexus.net/og/base-en-1200x630.png
jsonld:
- class_count: 120
  name: Nimbusnexus Context
  property_count: 150
  slug: nimbusnexus-context
layout: provider
modified: '2026-10-18'
name: NimbusNexus
nav: Providers
network: true
overview: 'NimbusNexus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 57 APIs, including V1:account:2fa API, V1:account API, V1:account:careers Applications API, and 54 more. Tagged areas include Cloud, Hosting, Webhook, Developer Tools, and Storage.


  The NimbusNexus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NimbusNexus'' developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, pricing, and 32 more developer resources.'
plans:
- name: NimbusNexus Plans Pricing
  plan_count: 7
  slug: nimbusnexus-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: NimbusNexus API Rules
  rule_count: 15
  severity_counts:
    error: 9
    hint: 0
    info: 3
    warn: 3
  slug: nimbusnexus-rules
scopes:
- name: NimbusNexus Scopes
  scope_count: 0
  slug: nimbusnexus-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 56.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.22
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 56.7
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 60.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 56
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/nimbusnexus/nimbusnexus-2026-11-03T140218.png
security:
- kind: authentication
  name: NimbusNexus Authentication
  slug: nimbusnexus-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NimbusNexus Domain Security
  slug: nimbusnexus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: nimbusnexus-add-funds
  slug: nimbusnexus-add-funds
  url: https://artifacts.apis.io/nimbusnexus/skills/nimbusnexus-add-funds.md
- name: nimbusnexus-login-get-session-auth-data
  slug: nimbusnexus-login-get-session-auth-data
  url: https://artifacts.apis.io/nimbusnexus/skills/nimbusnexus-login-get-session-auth-data.md
- name: nimbusnexus-manage-subscription
  slug: nimbusnexus-manage-subscription
  url: https://artifacts.apis.io/nimbusnexus/skills/nimbusnexus-manage-subscription.md
- name: nimbusnexus-manage-users
  slug: nimbusnexus-manage-users
  url: https://artifacts.apis.io/nimbusnexus/skills/nimbusnexus-manage-users.md
slug: nimbusnexus
tags:
- Cloud
- Hosting
- Webhook
- Developer Tools
- Storage
website: https://nimbusnexus.net/
---
