---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 27.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The Alive API from Pynt — 1 operation(s) for alive.
  name: Pynt Alive API
  phrasing_intents:
  - id: alive_alive_get
    intent: Check the service is up
    question: Is the Pynt Alive service up right now?
  phrasing_ops: 1
  slug: pynt-alive-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The api-key API from Pynt — 2 operation(s) for api-key.
  name: Pynt API Key API
  phrasing_intents:
  - id: create_api_key_v1_api_key__post
    intent: Create an API key
    question: How do I generate a new API key?
  - id: list_api_keys_v1_api_key__get
    intent: List API keys
    question: Which API keys have I created?
  - id: revoke_api_key_v1_api_key_revoke_post
    intent: Revoke an API key
    question: How do I revoke an API key?
  phrasing_ops: 3
  slug: pynt-api-key-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The application API from Pynt — 21 operation(s) for application.
  name: Pynt Application API
  phrasing_intents:
  - id: get_endpoint_llm_analysis_v1_application__application_id__endpoint_llm_analysis_get
    intent: Get an application's endpoint LLM analysis
    question: What does the LLM analysis say about my application's endpoints?
  - id: create_scan_schedule_v1_application__application_id__scan_schedule_post
    intent: Schedule scans for an application
    question: How do I schedule regular scans for an application?
  - id: get_scan_schedule_by_application_v1_application__application_id__scan_schedule_get
    intent: Get an application's scan schedule
    question: What scan schedule is set up for my application?
  - id: update_scan_schedule_v1_application__application_id__scan_schedule__scan_schedule_id__patch
    intent: Update an application scan schedule
    question: Can I change the schedule or target of an existing scan?
  - id: delete_scan_schedule_v1_application__application_id__scan_schedule__scan_schedule_id__delete
    intent: Delete an application scan schedule
    question: Can I remove a scheduled scan from an application?
  - id: update_scan_schedule_state_v1_application__application_id__scan_schedule__scan_schedule_id__state_patch
    intent: Pause or resume an application scan schedule
    question: Can I pause a scheduled scan without deleting it?
  - id: list_applications_v1_application_get
    intent: List applications
    question: Which applications are in my Pynt account?
  - id: create_application_v1_application_put
    intent: Create an application
    question: How do I add a new application to Pynt?
  phrasing_ops: 27
  slug: pynt-application-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The artifacts API from Pynt — 2 operation(s) for artifacts.
  name: Pynt Artifacts API
  phrasing_intents:
  - id: get_upload_url_v1_artifacts_upload_url_post
    intent: Get a signed upload URL for an artifact
    question: How do I get a signed URL to upload a file to an artifact folder?
  - id: get_download_url_v1_artifacts_download_url_post
    intent: Get a signed download URL for an artifact
    question: How do I get a signed URL to download an artifact file?
  phrasing_ops: 2
  slug: pynt-artifacts-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The auth API from Pynt — 4 operation(s) for auth.
  name: Pynt Auth API
  phrasing_intents:
  - id: check_auth_v1_auth_check_get
    intent: Check whether I'm authenticated
    question: Is my current session still valid?
  - id: store_code_for_device_v1_auth_device_code__device_code__put
    intent: Store an authorization code for a device code
    question: How do I finish pairing a device code with an authorization code?
  - id: claim_device_code_v1_auth_device_code__device_code__get
    intent: Claim a device code
    question: How do I claim a device code so I can log in on a new device?
  - id: login_with_authorization_code_v1_auth_login_post
    intent: Log in with an authorization code
    question: How do I exchange an authorization code for a session?
  - id: issue_access_token_from_refresh_token_v1_auth_refresh_post
    intent: Issue an access token from a refresh token
    question: How do I get a new access token when my current one expires?
  phrasing_ops: 5
  slug: pynt-auth-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The aws-marketplace API from Pynt — 2 operation(s) for aws-marketplace.
  name: Pynt Aws Marketplace API
  phrasing_intents:
  - id: aws_marketplace_register_v1_marketplace_aws_register_post
    intent: Register an AWS Marketplace listing
    question: How do I register a listing on AWS Marketplace?
  - id: aws_marketplace_signup_v1_marketplace_aws_signup_post
    intent: Sign up for AWS Marketplace
    question: How do I sign up for AWS Marketplace?
  phrasing_ops: 2
  slug: pynt-aws-marketplace-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The config API from Pynt — 1 operation(s) for config.
  name: Pynt Config API
  phrasing_intents:
  - id: get_config_v1_config_get
    intent: Get the current configuration
    question: What is the current configuration of my Pynt account?
  phrasing_ops: 1
  slug: pynt-config-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The endpoint-group API from Pynt — 4 operation(s) for endpoint-group.
  name: Pynt Endpoint Group API
  phrasing_intents:
  - id: list_endpoint_groups_v1_endpoint_group_get
    intent: List endpoint groups
    question: Which endpoint groups exist in my account?
  - id: aggregate_risks_v1_endpoint_group_risks_get
    intent: Aggregate endpoint group risks
    question: What risks are aggregated across my endpoint groups?
  - id: generate_export_v1_endpoint_group_export_post
    intent: Generate an endpoint group export
    question: How do I export my endpoint groups to CSV or JSON?
  - id: generate_export_download_url_v1_endpoint_group_export__export_id___format__get
    intent: Get a download link for an endpoint group export
    question: Where do I download the endpoint group export I generated?
  phrasing_ops: 4
  slug: pynt-endpoint-group-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The endpoint-llm-analysis API from Pynt — 1 operation(s) for endpoint-llm-analysis.
  name: Pynt Endpoint Llm Analysis API
  phrasing_intents:
  - id: get_endpoint_llm_analysis_v1_application__application_id__endpoint_llm_analysis_get
    intent: Get LLM analysis for an application's endpoints
    question: What does the LLM analysis say about my application's endpoints?
  phrasing_ops: 1
  slug: pynt-endpoint-llm-analysis-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The event-logs API from Pynt — 1 operation(s) for event-logs.
  name: Pynt Event Logs API
  phrasing_intents:
  - id: get_filtered_event_log_v1_event_logs_get
    intent: Filter the event log
    question: Can I filter the event log by a condition?
  phrasing_ops: 1
  slug: pynt-event-logs-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The evidence API from Pynt — 1 operation(s) for evidence.
  name: Pynt Evidence API
  phrasing_intents:
  - id: get_evidence_v1_evidence_get
    intent: Download evidence for a scan
    question: How do I download the evidence file for a scan?
  - id: store_evidence_v1_evidence_put
    intent: Store evidence for a scan
    question: How do I upload evidence for a scan?
  phrasing_ops: 2
  slug: pynt-evidence-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The integrations API from Pynt — 1 operation(s) for integrations.
  name: Pynt Integrations API
  phrasing_intents:
  - id: list_integrations_v1_integrations_get
    intent: List integrations
    question: Which integrations are connected to my account?
  phrasing_ops: 1
  slug: pynt-integrations-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The invite API from Pynt — 4 operation(s) for invite.
  name: Pynt Invite API
  phrasing_intents:
  - id: list_invites_v1_invite_get
    intent: List team invites
    question: Which invites have been sent to my team?
  - id: create_invite_v1_invite_post
    intent: Invite a user to the team
    question: How do I invite a teammate to the team?
  - id: get_invite_by_id_v1_invite__invite_id__get
    intent: Get a team invite
    question: What role and status does a specific invite have?
  - id: delete_invite_v1_invite__invite_id__delete
    intent: Revoke a team invite
    question: How do I cancel an invite that hasn't been accepted?
  - id: count_invites_v1_invite_count_get
    intent: Count team invites
    question: How many invites have been sent to the team?
  - id: accept_invite_v1_invite_accept_post
    intent: Accept a team invite
    question: How do I accept an invite to join the team?
  phrasing_ops: 6
  slug: pynt-invite-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The jobs API from Pynt — 1 operation(s) for jobs.
  name: Pynt Jobs API
  phrasing_intents:
  - id: dequeue_job_v1_scan_jobs_dequeue_post
    intent: Dequeue a scan job
    question: How do I take a scan job off the queue for processing?
  phrasing_ops: 1
  slug: pynt-jobs-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The legacy API from Pynt — 3 operation(s) for legacy.
  name: Pynt Legacy API
  phrasing_intents:
  - id: list_applications_metadata_v1_applicationsMetadata_get
    intent: List application metadata (legacy)
    question: Can I still use the legacy v1 endpoint to list application metadata?
  - id: community_user_v1_community_user_get
    intent: Get the community user profile
    question: What profile details does the community user endpoint return?
  - id: upload_report_v1_report_put
    intent: Upload a scan report (legacy)
    question: Is the v1 report upload still supported?
  phrasing_ops: 3
  slug: pynt-legacy-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The llm-prompt API from Pynt — 2 operation(s) for llm-prompt.
  name: Pynt Llm Prompt API
  phrasing_intents:
  - id: get_active_schema_v1_llm_prompt_active_schema_get
    intent: Get the active LLM prompt schema
    question: What prompt schema is currently active for LLM prompts?
  - id: endpoint_analysis_v1_llm_prompt__application_id__endpoint_analysis_get
    intent: Analyze an application's LLM prompt endpoints
    question: Which LLM prompt endpoints does my application have, and how are they used?
  phrasing_ops: 2
  slug: pynt-llm-prompt-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The nats API from Pynt — 3 operation(s) for nats.
  name: Pynt Nats API
  phrasing_intents:
  - id: get_poids_v1_nats_poids_get
    intent: List NATS Poids
    question: What NATS Poids are configured for my application?
  - id: get_poids_map_v1_nats_poids_map_get
    intent: Get the NATS Poids map
    question: Which NATS Poids map is my application using?
  - id: create_poid_v1_nats__application_id__poids_map_post
    intent: Create a NATS Poid
    question: How do I add a new NATS Poid to an application?
  - id: delete_poid_v1_nats__application_id__poids_map_delete
    intent: Delete the NATS Poids map
    question: How do I clear the NATS Poids map from an application?
  phrasing_ops: 4
  slug: pynt-nats-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The notification-rules API from Pynt — 2 operation(s) for notification-rules.
  name: Pynt Notification Rules API
  phrasing_intents:
  - id: create_notification_rule_v1_notification_rules_post
    intent: Create a notification rule
    question: How do I get notified when a scan status changes?
  - id: update_notification_rule_v1_notification_rules__rule_id__put
    intent: Update a notification rule
    question: Can I change which scan status triggers an existing notification rule?
  - id: delete_notification_rule_v1_notification_rules__rule_id__delete
    intent: Delete a notification rule
    question: How do I stop a notification rule from firing?
  phrasing_ops: 3
  slug: pynt-notification-rules-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The organization API from Pynt — 4 operation(s) for organization.
  name: Pynt Organization API
  phrasing_intents:
  - id: create_organization_v1_organization_post
    intent: Create an organization
    question: How do I create a new organization for my tenant?
  - id: get_sso_v1_organization_sso_get
    intent: Get the organization's SSO settings
    question: What single sign-on settings does my organization have?
  - id: find_organization_by_id_v1_organization__organization_id__get
    intent: Get an organization
    question: How do I look up an organization by its ID?
  - id: update_organization_v1_organization__organization_id__patch
    intent: Rename an organization
    question: How do I rename an existing organization?
  - id: update_organization_config_v1_organization__organization_id__config_patch
    intent: Update an organization's config
    question: How do I turn on local-only mode for an organization?
  phrasing_ops: 5
  slug: pynt-organization-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The postman API from Pynt — 2 operation(s) for postman.
  name: Pynt Postman API
  phrasing_intents:
  - id: set_credentials_v1_postman_put
    intent: Set the Postman API client credentials
    question: How do I register my client ID and secret with the Postman integration?
  - id: connect_postman_v1_postman_post
    intent: Connect the Postman integration
    question: How do I connect my Postman account to Pynt?
  - id: delete_integration_v1_postman_delete
    intent: Disconnect the Postman integration
    question: How do I unlink the Postman integration?
  - id: webhook_handler_v1_postman_webhook_post
    intent: Handle a Postman webhook event
    question: How does Pynt receive events from Postman webhooks?
  phrasing_ops: 4
  slug: pynt-postman-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The postman-proxy API from Pynt — 1 operation(s) for postman-proxy.
  name: Pynt Postman Proxy API
  phrasing_intents:
  - id: postman_proxy_v1_postman_proxy___path_name__post
    intent: Create a Postman proxy path
    question: How do I create a new Postman proxy path?
  - id: patchV1PostmanProxyByPathName
    intent: Update a Postman proxy path
    question: How do I change part of a Postman proxy path?
  - id: deleteV1PostmanProxyByPathName
    intent: Delete a Postman proxy path
    question: How do I remove a Postman proxy path?
  - id: optionsV1PostmanProxyByPathName
    intent: Check a Postman proxy path's allowed methods
    question: Which HTTP methods does a Postman proxy path accept?
  - id: putV1PostmanProxyByPathName
    intent: Replace a Postman proxy path
    question: How do I overwrite a Postman proxy path's configuration?
  - id: getV1PostmanProxyByPathName
    intent: Get a Postman proxy path
    question: How do I read the configuration of a Postman proxy path?
  phrasing_ops: 6
  slug: pynt-postman-proxy-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The scan API from Pynt — 26 operation(s) for scan.
  name: Pynt Scan API
  phrasing_intents:
  - id: get_false_positive_analysis_v1_scan__scan_id__false_positive_analysis_get
    intent: Get a scan's false positive analysis
    question: What did the team decide about each finding in a scan's false positive analysis?
  - id: update_finding_approval_v1_scan__scan_id__false_positive_analysis__finding_id__approved_put
    intent: Mark a finding as a false positive
    question: How do I approve a finding as a false positive?
  - id: get_business_impact_analysis_v1_scan__scan_id__business_impact_analysis_get
    intent: Get a scan's business impact analysis
    question: What business impact did each finding in a scan have?
  - id: update_finding_approval_v1_scan__scan_id__business_impact_analysis__finding_id__approved_put
    intent: Mark a finding as business-impacted
    question: How do I approve a finding as business-impacted?
  - id: get_scan_by_id_v1_scan__scan_id__summary_get
    intent: Get a scan's summary
    question: What summary was generated for a scan?
  - id: list_scans_summaries_v1_scan_summary_get
    intent: List scan summaries
    question: Which scans have been run and what are their summaries?
  - id: count_scans_summaries_v1_scan_summary_count_get
    intent: Count scan summaries
    question: How many scan summaries exist?
  - id: get_scan_config_v1_scan_config_get
    intent: Get the scan configuration
    question: What scan configuration is set for an application?
  phrasing_ops: 27
  slug: pynt-scan-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The scan-business-impact-analysis API from Pynt — 2 operation(s) for scan-business-impact-analysis.
  name: Pynt Scan Business Impact Analysis API
  phrasing_intents:
  - id: get_business_impact_analysis_v1_scan__scan_id__business_impact_analysis_get
    intent: Get a scan's business impact analysis
    question: What business impact does a finding have on my business?
  - id: update_finding_approval_v1_scan__scan_id__business_impact_analysis__finding_id__approved_put
    intent: Approve or reject a finding's business impact
    question: Can I mark a finding as a false positive in the business impact analysis?
  phrasing_ops: 2
  slug: pynt-scan-business-impact-analysis-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The scan-false-positive-analysis API from Pynt — 2 operation(s) for scan-false-positive-analysis.
  name: Pynt Scan False Positive Analysis API
  phrasing_intents:
  - id: get_false_positive_analysis_v1_scan__scan_id__false_positive_analysis_get
    intent: Analyze a vulnerability as a false positive
    question: Is a finding marked as a false positive across my scans?
  - id: update_finding_approval_v1_scan__scan_id__false_positive_analysis__finding_id__approved_put
    intent: Approve or reject a finding as a false positive
    question: How do I mark a finding as a false positive?
  phrasing_ops: 2
  slug: pynt-scan-false-positive-analysis-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The scan-profile API from Pynt — 1 operation(s) for scan-profile.
  name: Pynt Scan Profile API
  phrasing_intents:
  - id: upsert_scan_profile_v1_scan_profile_put
    intent: Create or update a scan profile
    question: How do I save a set of tests for a Pynt application?
  phrasing_ops: 1
  slug: pynt-scan-profile-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The scan-schedule API from Pynt — 4 operation(s) for scan-schedule.
  name: Pynt Scan Schedule API
  phrasing_intents:
  - id: create_scan_schedule_v1_application__application_id__scan_schedule_post
    intent: Create a scan schedule for an application
    question: How do I set up a recurring scan for an application?
  - id: get_scan_schedule_by_application_v1_application__application_id__scan_schedule_get
    intent: Get one application's scan schedule
    question: What scan schedule is set up for a given application?
  - id: update_scan_schedule_v1_application__application_id__scan_schedule__scan_schedule_id__patch
    intent: Update a scan schedule's spec or target
    question: Can I change the schedule spec of an existing scan schedule?
  - id: delete_scan_schedule_v1_application__application_id__scan_schedule__scan_schedule_id__delete
    intent: Delete a scan schedule
    question: Can I remove a scan schedule from an application?
  - id: update_scan_schedule_state_v1_application__application_id__scan_schedule__scan_schedule_id__state_patch
    intent: Activate or deactivate a scan schedule
    question: Can I pause a scan schedule without deleting it?
  - id: list_all_scan_schedules_v1_scan_schedule_get
    intent: List all scan schedules
    question: Which applications have scan schedules set up?
  phrasing_ops: 6
  slug: pynt-scan-schedule-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The tag API from Pynt — 1 operation(s) for tag.
  name: Pynt Tag API
  phrasing_intents:
  - id: list_tags_v1_tag_get
    intent: List tags
    question: What tags are defined in my Pynt account?
  phrasing_ops: 1
  slug: pynt-tag-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The ticketing API from Pynt — 3 operation(s) for ticketing.
  name: Pynt Ticketing API
  phrasing_intents:
  - id: get_jira_projects_v1_ticketing_jira_projects_get
    intent: List connected Jira projects
    question: Which Jira projects are connected to my ticketing integration?
  - id: get_issue_type_metadata_v1_ticketing_jira_projects__project_id__issuetypes__issue_type_id__metadata_get
    intent: Get metadata for a Jira issue type
    question: What fields does a particular Jira issue type require?
  - id: connect_jira_v1_ticketing_jira_put
    intent: Connect a Jira site to ticketing
    question: How do I connect my Jira site so tickets can be created from it?
  - id: delete_integration_v1_ticketing_jira_delete
    intent: Disconnect Jira from ticketing
    question: Can I disconnect Jira from ticketing?
  - id: set_properties_v1_ticketing_jira_patch
    intent: Set Jira site and default project
    question: Can I choose which Jira site ticketing creates issues in?
  phrasing_ops: 5
  slug: pynt-ticketing-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The traffic-collector API from Pynt — 2 operation(s) for traffic-collector.
  name: Pynt Traffic Collector API
  phrasing_intents:
  - id: list_collectors_v1_traffic_collector_get
    intent: List traffic collectors
    question: Which traffic collectors are configured in my cluster?
  - id: create_collector_v1_traffic_collector_post
    intent: Create a traffic collector
    question: How do I set up a new collector to gather traffic data?
  - id: update_collector_v1_traffic_collector__collector_id__put
    intent: Update a traffic collector
    question: Can I change the cluster or routing entries of an existing collector?
  - id: delete_collector_v1_traffic_collector__collector_id__delete
    intent: Delete a traffic collector
    question: How do I remove a collector I no longer need?
  phrasing_ops: 4
  slug: pynt-traffic-collector-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The traffic-filter API from Pynt — 1 operation(s) for traffic-filter.
  name: Pynt Traffic Filter API
  phrasing_intents:
  - id: get_traffic_filters_v1_traffic_filter_get
    intent: List traffic filters
    question: Which traffic filters are configured?
  - id: update_traffic_filter_v1_traffic_filter_put
    intent: Update the traffic filter
    question: How do I change the traffic filter?
  - id: create_traffic_filter_v1_traffic_filter_post
    intent: Create a traffic filter
    question: How do I create a new traffic filter?
  phrasing_ops: 3
  slug: pynt-traffic-filter-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The user API from Pynt — 3 operation(s) for user.
  name: Pynt User API
  phrasing_intents:
  - id: get_user_me_v1_user_me_get
    intent: Get the current user
    question: Who am I logged in as in Pynt?
  - id: list_users_v1_user_get
    intent: List users
    question: Which users exist in my Pynt account?
  - id: create_user_v1_user_put
    intent: Create a user
    question: How do I add a new user to my account?
  - id: update_user_by_id_v1_user__user_id__patch
    intent: Change a user's role
    question: How do I change a user's role?
  - id: delete_user_by_id_v1_user__user_id__delete
    intent: Delete a user
    question: How do I remove a user from my account?
  phrasing_ops: 5
  slug: pynt-user-api
- baseURL: https://api.pynt.io
  baseurl_source: declared
  description: The vulnerability-instance API from Pynt — 5 operation(s) for vulnerability-instance.
  name: Pynt Vulnerability Instance API
  phrasing_intents:
  - id: list_vulnerability_instances_v1_vulnerability_instance_get
    intent: List vulnerability instances
    question: Which vulnerabilities are currently open across my inventory?
  - id: find_vulnerability_instance_by_id_v1_vulnerability_instance__vulnerability_instance_id__get
    intent: Get a vulnerability instance
    question: What details are recorded for one vulnerability instance?
  - id: update_vulnerability_instance_relevance_v1_vulnerability_instance__vulnerability_instance_id__relevance_put
    intent: Mark a vulnerability instance as relevant
    question: How do I flag a vulnerability instance as relevant to my team?
  - id: update_vulnerability_instances_tags_v1_vulnerability_instance__vulnerability_instance_id__tags_put
    intent: Update tags on a vulnerability instance
    question: Can I retag a vulnerability instance?
  - id: create_ticket_jira_v1_vulnerability_instance__vulnerability_instance_id__ticket_jira_post
    intent: Create a Jira ticket for a vulnerability
    question: How do I open a Jira ticket for a vulnerability instance?
  phrasing_ops: 5
  slug: pynt-vulnerability-instance-api
artifact_total: 45
asyncapis:
- description: ''
  name: Pynt Webhooks
  slug: pynt-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/pynt/finops/pynt-finops.yml
  title: ''
  type: FinOps
  url: finops/pynt-finops.yml
- group: other
  href: https://artifacts.apis.io/pynt/capabilities/pynt-capability-edges.yml
  title: Pynt Business Capability Map
  type: CapabilityMap
  url: capabilities/pynt-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/pynt/overlays/pynt-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pynt-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.pynt.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.pynt.io/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pynt.io/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pynt.io/documentation/api-security-testing/prerequisites-for-running-pynt-scans
- group: operate
  title: ''
  type: Support
  url: https://www.pynt.io/contact-us
- group: operate
  title: ''
  type: Community
  url: https://www.pynt.io/community
- group: company
  title: ''
  type: Blog
  url: https://www.pynt.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pynt-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pynt
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/pynt-io/pynt/overview
- group: start
  title: ''
  type: SignUp
  url: https://www.pynt.io/get-free-api-pentest
- group: start
  title: ''
  type: Login
  url: https://app.pynt.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pynt.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pynt.io/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.pynt.io/llms.txt
- group: build
  href: https://artifacts.apis.io/pynt/packages/pynt-packages.yml
  title: ''
  type: Packages
  url: packages/pynt-packages.yml
- group: build
  href: https://artifacts.apis.io/pynt/cli/pynt-cli.yml
  title: ''
  type: CLI
  url: cli/pynt-cli.yml
- group: auth
  href: https://artifacts.apis.io/pynt/authentication/pynt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pynt-authentication.yml
- group: design
  href: https://artifacts.apis.io/pynt/conventions/pynt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pynt-conventions.yml
- group: design
  href: https://artifacts.apis.io/pynt/errors/pynt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pynt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pynt/lifecycle/pynt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pynt-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pynt/data-model/pynt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pynt-data-model.yml
- group: design
  href: https://artifacts.apis.io/pynt/conformance/pynt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pynt-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.pynt.io/trust-center
- group: auth
  href: https://artifacts.apis.io/pynt/security/pynt-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pynt-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/pynt-io/pynt/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/pynt/security/pynt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pynt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pynt/security/pynt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pynt-domain-security.yml
- group: design
  href: https://artifacts.apis.io/pynt/asyncapi/pynt-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pynt-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/pynt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/pynt/plans/pynt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pynt-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pynt/rate-limits/pynt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pynt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pynt/terms/pynt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pynt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pynt/privacy/pynt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pynt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pynt/compliance/pynt-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pynt-compliance.yml
- group: other
  href: https://artifacts.apis.io/pynt/eligibility/pynt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pynt-eligibility.yml
created: '2025-01-08'
description: Pynt is an API security testing platform that discovers and secures APIs, LLM endpoints and MCP servers. It wraps a team's existing functional tests — or proxies live traffic — and runs automated attack simulations against whatever API surface it observes, covering business-logic flaws, injection, mass assignment, authentication bypass, SSRF, GraphQL introspection and alias overloading, LLM prompt injection and sensitive-data exposure. Pynt builds an API catalog from Swagger/OpenAPI definitions, Postman collections, API gateways, code repositories and eBPF live-traffic capture, scores each endpoint for risk, applies LLM false-positive and business-impact analysis to its findings, and generates automated penetration-test reports. It is delivered as a Python CLI that manages a Docker container, with integrations across Postman, Burp Suite, Insomnia, ReadyAPI, a dozen test frameworks, and the major CI/CD platforms. Pynt exposes a public REST API at api.pynt.io.
finops:
- has_sources: true
  method: derived
  name: Pynt Finops
  primary_unit: ''
  service_category: ''
  slug: pynt-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pynt.png
layout: provider
modified: '2026-08-27'
name: Pynt
nav: Providers
network: true
overview: 'Pynt publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Alive API, API Key API, Application API, and 29 more. Tagged areas include API Testing, API Security, Security, Application Security, and DAST.


  The Pynt catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Pynt''s developer surface includes documentation, getting-started guide, support, engineering blog, signup flow, CLI, authentication, and 32 more developer resources.'
plans:
- name: Pynt Plans Pricing
  plan_count: 0
  slug: pynt-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Pynt Rate Limits
  slug: pynt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Pynt API Rules
  rule_count: 46
  severity_counts:
    error: 32
    hint: 0
    info: 3
    warn: 11
  slug: pynt-rules
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.62
  coverage:
    artifact_dirs: 37
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 56.1
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 55.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 32
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/pynt/pynt-2026-06-20T192329.png
security:
- kind: authentication
  name: Pynt Authentication
  slug: pynt-authentication
  summary_line: apiKey · 5 schemes
- kind: domain-security
  name: Pynt Domain Security
  slug: pynt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pynt Vulnerability Disclosure
  slug: pynt-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Pynt Trust Center
  slug: pynt-trust-center
  summary_line: SOC 2 Type II, ISO 27001, PCI DSS, HIPAA, FedRAMP
skill_count: 4
skills:
- name: pynt-generate-pentest-report
  slug: pynt-generate-pentest-report
  url: https://artifacts.apis.io/pynt/skills/pynt-generate-pentest-report.md
- name: pynt-onboard-application
  slug: pynt-onboard-application
  url: https://artifacts.apis.io/pynt/skills/pynt-onboard-application.md
- name: pynt-run-api-security-scan
  slug: pynt-run-api-security-scan
  url: https://artifacts.apis.io/pynt/skills/pynt-run-api-security-scan.md
- name: pynt-triage-vulnerabilities
  slug: pynt-triage-vulnerabilities
  url: https://artifacts.apis.io/pynt/skills/pynt-triage-vulnerabilities.md
slug: pynt
tags:
- API Testing
- API Security
- Security
- Application Security
- DAST
- API Discovery
- Vulnerability Management
- Penetration Testing
- DevSecOps
- LLM Security
- MCP Security
- Platform
- Developer Tools
website: https://www.pynt.io/
---
