---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Nextcloud Agentic Access
  operation_count: 5
  slug: nextcloud-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 2
apis:
- description: Open Collaboration Services REST API for managing shares, users, groups, capabilities, status, notifications, activities, and other Nextcloud server resources. Uses Basic Auth, app passwords, or OAuth
  name: Nextcloud OCS API
  slug: ocs-api
- description: WebDAV interface for files, folders, chunked uploads, trashbin, versions, comments, and search on a Nextcloud server. Provides the primary file-sync protocol used by Nextcloud desktop and mobile clien
  name: Nextcloud WebDAV API
  slug: webdav-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The Autocomplete API from Nextcloud — 1 operation(s) for autocomplete.
  name: Nextcloud Autocomplete API
  phrasing_intents:
  - id: getOcsV2PhpCoreAutocompleteGet
    intent: Autocomplete usernames, groups and emails
    question: Can I autocomplete a user's name as they type in a share field?
  phrasing_ops: 1
  slug: nextcloud-autocomplete-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The Capabilities API from Nextcloud — 1 operation(s) for capabilities.
  name: Nextcloud Capabilities API
  phrasing_intents:
  - id: getOcsV1PhpCloudCapabilities
    intent: Get server and app capabilities
    question: Which server and app capabilities does my Nextcloud instance support?
  phrasing_ops: 1
  slug: nextcloud-capabilities-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The DAV API from Nextcloud — 1 operation(s) for dav.
  name: Nextcloud DAV API
  phrasing_intents:
  - id: postOcsV2PhpAppsDavApiV1Direct
    intent: Generate a direct download link for a file
    question: How do I get a shareable link to download a file directly?
  phrasing_ops: 1
  slug: nextcloud-dav-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The Users API from Nextcloud — 2 operation(s) for users.
  name: Nextcloud Users API
  phrasing_intents:
  - id: getOcsV1PhpCloudUsers
    intent: List all user IDs
    question: How do I get the user IDs of every account on my Nextcloud server?
  - id: getOcsV1PhpCloudUsersByUserId
    intent: Get a user's metadata
    question: How do I look up one user's details by ID?
  phrasing_ops: 2
  slug: nextcloud-users-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The appstore/api API from Nextcloud, for appstore/api.
  name: Nextcloud Appstore/api API
  slug: nextcloud-appstore-api-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: Open-Cloud-Mesh-API
  name: Nextcloud Cloud Federation Api/request Handler API
  slug: nextcloud-cloud-federation-api-request-handler-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core API from Nextcloud, for core.
  name: Nextcloud Core API
  slug: nextcloud-core-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/app_password API from Nextcloud, for core/app_password.
  name: Nextcloud Core/app Password API
  slug: nextcloud-core-app-password-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/auto_complete API from Nextcloud, for core/auto_complete.
  name: Nextcloud Core/auto Complete API
  slug: nextcloud-core-auto-complete-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: Class AvatarController
  name: Nextcloud Core/avatar API
  slug: nextcloud-core-avatar-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/client_flow_login_v2 API from Nextcloud, for core/client_flow_login_v2.
  name: Nextcloud Core/client Flow Login V2 API
  slug: nextcloud-core-client-flow-login-v2-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/collaboration_resources API from Nextcloud, for core/collaboration_resources.
  name: Nextcloud Core/collaboration Resources API
  slug: nextcloud-core-collaboration-resources-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/csrf_token API from Nextcloud, for core/csrf_token.
  name: Nextcloud Core/csrf Token API
  slug: nextcloud-core-csrf-token-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: This controller handles guest avatar requests.
  name: Nextcloud Core/guest Avatar API
  slug: nextcloud-core-guest-avatar-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/hover_card API from Nextcloud, for core/hover_card.
  name: Nextcloud Core/hover Card API
  slug: nextcloud-core-hover-card-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/login API from Nextcloud, for core/login.
  name: Nextcloud Core/login API
  slug: nextcloud-core-login-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/navigation API from Nextcloud, for core/navigation.
  name: Nextcloud Core/navigation API
  slug: nextcloud-core-navigation-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: Controller about the endpoint /ocm-provider/
  name: Nextcloud Core/ocm API
  slug: nextcloud-core-ocm-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: If you are here because you can't extend the OCSController class, you got the wrong one. Please use {@see \OCP\AppFramework\OCSController}!
  name: Nextcloud Core/ocs API
  slug: nextcloud-core-ocs-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/preview API from Nextcloud, for core/preview.
  name: Nextcloud Core/preview API
  slug: nextcloud-core-preview-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/profile_api API from Nextcloud, for core/profile_api.
  name: Nextcloud Core/profile API
  slug: nextcloud-core-profile-api-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/reference_api API from Nextcloud, for core/reference_api.
  name: Nextcloud Core/reference API
  slug: nextcloud-core-reference-api-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/reference API from Nextcloud, for core/reference.
  name: Nextcloud Core/reference API
  slug: nextcloud-core-reference-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/task_processing_api API from Nextcloud, for core/task_processing_api.
  name: Nextcloud Core/task Processing API
  slug: nextcloud-core-task-processing-api-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/teams_api API from Nextcloud, for core/teams_api.
  name: Nextcloud Core/teams API
  slug: nextcloud-core-teams-api-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/text_processing_api API from Nextcloud, for core/text_processing_api.
  name: Nextcloud Core/text Processing API
  slug: nextcloud-core-text-processing-api-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/text_to_image_api API from Nextcloud, for core/text_to_image_api.
  name: Nextcloud Core/text To Image API
  slug: nextcloud-core-text-to-image-api-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/translation_api API from Nextcloud, for core/translation_api.
  name: Nextcloud Core/translation API
  slug: nextcloud-core-translation-api-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/two_factor_api API from Nextcloud, for core/two_factor_api.
  name: Nextcloud Core/two Factor API
  slug: nextcloud-core-two-factor-api-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/unified_search API from Nextcloud, for core/unified_search.
  name: Nextcloud Core/unified Search API
  slug: nextcloud-core-unified-search-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The core/wipe API from Nextcloud, for core/wipe.
  name: Nextcloud Core/wipe API
  slug: nextcloud-core-wipe-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The dashboard/dashboard_api API from Nextcloud, for dashboard/dashboard_api.
  name: Nextcloud Dashboard/dashboard API
  slug: nextcloud-dashboard-dashboard-api-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The dav/calendar_export API from Nextcloud, for dav/calendar_export.
  name: Nextcloud Dav/calendar Export API
  slug: nextcloud-dav-calendar-export-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The dav/calendar_import API from Nextcloud, for dav/calendar_import.
  name: Nextcloud Dav/calendar Import API
  slug: nextcloud-dav-calendar-import-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The dav/contacts_import API from Nextcloud, for dav/contacts_import.
  name: Nextcloud Dav/contacts Import API
  slug: nextcloud-dav-contacts-import-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The dav/direct API from Nextcloud, for dav/direct.
  name: Nextcloud Dav/direct API
  slug: nextcloud-dav-direct-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The dav/federated_calendar API from Nextcloud, for dav/federated_calendar.
  name: Nextcloud Dav/federated Calendar API
  slug: nextcloud-dav-federated-calendar-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The dav/out_of_office API from Nextcloud, for dav/out_of_office.
  name: Nextcloud Dav/out Of Office API
  slug: nextcloud-dav-out-of-office-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The dav/upcoming_events API from Nextcloud, for dav/upcoming_events.
  name: Nextcloud Dav/upcoming Events API
  slug: nextcloud-dav-upcoming-events-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: Class MountPublicLinkController convert public links to federated shares
  name: Nextcloud Federatedfilesharing/mount Public Link API
  slug: nextcloud-federatedfilesharing-mount-public-link-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The federatedfilesharing/request_handler API from Nextcloud, for federatedfilesharing/request_handler.
  name: Nextcloud Federatedfilesharing/request Handler API
  slug: nextcloud-federatedfilesharing-request-handler-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: Class OCSAuthAPI OCS API end-points to exchange shared secret between two connected Nextclouds
  name: Nextcloud Federation/ocs Authapi API
  slug: nextcloud-federation-ocs-authapi-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The federation/settings API from Nextcloud, for federation/settings.
  name: Nextcloud Federation/settings API
  slug: nextcloud-federation-settings-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The files/api API from Nextcloud, for files/api.
  name: Nextcloud Files/api API
  slug: nextcloud-files-api-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The files/conversion_api API from Nextcloud, for files/conversion_api.
  name: Nextcloud Files/conversion API
  slug: nextcloud-files-conversion-api-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The files/direct_editing API from Nextcloud, for files/direct_editing.
  name: Nextcloud Files/direct Editing API
  slug: nextcloud-files-direct-editing-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The files_external/api API from Nextcloud, for files_external/api.
  name: Nextcloud Files External/api API
  slug: nextcloud-files-external-api-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The files/open_local_editor API from Nextcloud, for files/open_local_editor.
  name: Nextcloud Files/open Local Editor API
  slug: nextcloud-files-open-local-editor-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The files/opened API from Nextcloud, for files/opened.
  name: Nextcloud Files/opened API
  slug: nextcloud-files-opened-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The files_reminders/api API from Nextcloud, for files_reminders/api.
  name: Nextcloud Files Reminders/api API
  slug: nextcloud-files-reminders-api-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The files_sharing/deleted_shareapi API from Nextcloud, for files_sharing/deleted_shareapi.
  name: Nextcloud Files Sharing/deleted Shareapi API
  slug: nextcloud-files-sharing-deleted-shareapi-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The files_sharing/public_preview API from Nextcloud, for files_sharing/public_preview.
  name: Nextcloud Files Sharing/public Preview API
  slug: nextcloud-files-sharing-public-preview-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The files_sharing/remote API from Nextcloud, for files_sharing/remote.
  name: Nextcloud Files Sharing/remote API
  slug: nextcloud-files-sharing-remote-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The files_sharing/share_info API from Nextcloud, for files_sharing/share_info.
  name: Nextcloud Files Sharing/share Info API
  slug: nextcloud-files-sharing-share-info-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The files_sharing/shareapi API from Nextcloud, for files_sharing/shareapi.
  name: Nextcloud Files Sharing/shareapi API
  slug: nextcloud-files-sharing-shareapi-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The files_sharing/shareesapi API from Nextcloud, for files_sharing/shareesapi.
  name: Nextcloud Files Sharing/shareesapi API
  slug: nextcloud-files-sharing-shareesapi-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The files/template API from Nextcloud, for files/template.
  name: Nextcloud Files/template API
  slug: nextcloud-files-template-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The files/transfer_ownership API from Nextcloud, for files/transfer_ownership.
  name: Nextcloud Files/transfer Ownership API
  slug: nextcloud-files-transfer-ownership-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The files_trashbin/preview API from Nextcloud, for files_trashbin/preview.
  name: Nextcloud Files Trashbin/preview API
  slug: nextcloud-files-trashbin-preview-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The files_versions/preview API from Nextcloud, for files_versions/preview.
  name: Nextcloud Files Versions/preview API
  slug: nextcloud-files-versions-preview-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The oauth2/login_redirector API from Nextcloud, for oauth2/login_redirector.
  name: Nextcloud Oauth2/login Redirector API
  slug: nextcloud-oauth2-login-redirector-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The oauth2/oauth_api API from Nextcloud, for oauth2/oauth_api.
  name: Nextcloud Oauth2/oauth API
  slug: nextcloud-oauth2-oauth-api-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The profile/profile_api API from Nextcloud, for profile/profile_api.
  name: Nextcloud Profile/profile API
  slug: nextcloud-profile-profile-api-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The provisioning_api/app_config API from Nextcloud, for provisioning_api/app_config.
  name: Nextcloud Provisioning Api/app Config API
  slug: nextcloud-provisioning-api-app-config-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The provisioning_api/apps API from Nextcloud, for provisioning_api/apps.
  name: Nextcloud Provisioning Api/apps API
  slug: nextcloud-provisioning-api-apps-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The provisioning_api/groups API from Nextcloud, for provisioning_api/groups.
  name: Nextcloud Provisioning Api/groups API
  slug: nextcloud-provisioning-api-groups-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The provisioning_api/preferences API from Nextcloud, for provisioning_api/preferences.
  name: Nextcloud Provisioning Api/preferences API
  slug: nextcloud-provisioning-api-preferences-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The provisioning_api/users API from Nextcloud, for provisioning_api/users.
  name: Nextcloud Provisioning Api/users API
  slug: nextcloud-provisioning-api-users-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The settings/declarative_settings API from Nextcloud, for settings/declarative_settings.
  name: Nextcloud Settings/declarative Settings API
  slug: nextcloud-settings-declarative-settings-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The settings/log_settings API from Nextcloud, for settings/log_settings.
  name: Nextcloud Settings/log Settings API
  slug: nextcloud-settings-log-settings-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The sharing/api_v1 API from Nextcloud, for sharing/api_v1.
  name: Nextcloud Sharing/api V1 API
  slug: nextcloud-sharing-api-v1-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The theming/icon API from Nextcloud, for theming/icon.
  name: Nextcloud Theming/icon API
  slug: nextcloud-theming-icon-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: Class ThemingController handle ajax requests to update the theme
  name: Nextcloud Theming/theming API
  slug: nextcloud-theming-theming-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The theming/user_theme API from Nextcloud, for theming/user_theme.
  name: Nextcloud Theming/user Theme API
  slug: nextcloud-theming-user-theme-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The updatenotification/api API from Nextcloud, for updatenotification/api.
  name: Nextcloud Updatenotification/api API
  slug: nextcloud-updatenotification-api-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The user_ldap/configapi API from Nextcloud, for user_ldap/configapi.
  name: Nextcloud User Ldap/configapi API
  slug: nextcloud-user-ldap-configapi-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The user_ldap/wizard API from Nextcloud, for user_ldap/wizard.
  name: Nextcloud User Ldap/wizard API
  slug: nextcloud-user-ldap-wizard-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The user_status/heartbeat API from Nextcloud, for user_status/heartbeat.
  name: Nextcloud User Status/heartbeat API
  slug: nextcloud-user-status-heartbeat-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The user_status/predefined_status API from Nextcloud, for user_status/predefined_status.
  name: Nextcloud User Status/predefined Status API
  slug: nextcloud-user-status-predefined-status-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The user_status/statuses API from Nextcloud, for user_status/statuses.
  name: Nextcloud User Status/statuses API
  slug: nextcloud-user-status-statuses-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The user_status/user_status API from Nextcloud, for user_status/user_status.
  name: Nextcloud User Status/user Status API
  slug: nextcloud-user-status-user-status-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The viewer/config API from Nextcloud, for viewer/config.
  name: Nextcloud Viewer/config API
  slug: nextcloud-viewer-config-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The weather_status/weather_status API from Nextcloud, for weather_status/weather_status.
  name: Nextcloud Weather Status/weather Status API
  slug: nextcloud-weather-status-weather-status-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The webhook_listeners/webhooks API from Nextcloud, for webhook_listeners/webhooks.
  name: Nextcloud Webhook Listeners/webhooks API
  slug: nextcloud-webhook-listeners-webhooks-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The workflowengine/global_workflows API from Nextcloud, for workflowengine/global_workflows.
  name: Nextcloud Workflowengine/global Workflows API
  slug: nextcloud-workflowengine-global-workflows-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The workflowengine/user_workflows API from Nextcloud, for workflowengine/user_workflows.
  name: Nextcloud Workflowengine/user Workflows API
  slug: nextcloud-workflowengine-user-workflows-api
artifact_total: 165
collections:
- collection_type: open
  name: Nextcloud OCS Autocomplete API
  slug: open-nextcloud-autocomplete-api
- collection_type: open
  name: Nextcloud OCS Autocomplete Capabilities API
  slug: open-nextcloud-capabilities-api
- collection_type: open
  name: Nextcloud OCS Autocomplete DAV API
  slug: open-nextcloud-dav-api
- collection_type: open
  name: Nextcloud OCS Autocomplete Users API
  slug: open-nextcloud-users-api
- collection_type: open
  name: Nextcloud OCS API
  slug: open-nextcloud
common:
- group: other
  href: https://artifacts.apis.io/nextcloud/capabilities/nextcloud-capability-edges.yml
  title: Nextcloud Business Capability Map
  type: CapabilityMap
  url: capabilities/nextcloud-capability-edges.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nextcloud/nextcloud-skills
- group: commercial
  href: https://artifacts.apis.io/nextcloud/plans/nextcloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nextcloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nextcloud/rules/nextcloud-rules.yml
  title: ''
  type: Spectral
  url: rules/nextcloud-rules.yml
- group: design
  href: https://artifacts.apis.io/nextcloud/json-ld/nextcloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nextcloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/nextcloud/vocabulary/nextcloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nextcloud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nextcloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nextcloud/data-model/nextcloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nextcloud-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://nextcloud.com/compliance/
- group: design
  href: https://artifacts.apis.io/nextcloud/errors/nextcloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nextcloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nextcloud/conformance/nextcloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nextcloud-conformance.yml
- group: other
  href: https://artifacts.apis.io/nextcloud/overlays/nextcloud-autocomplete-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nextcloud-autocomplete-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nextcloud/llms/nextcloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nextcloud-llms.txt
- group: auth
  href: https://artifacts.apis.io/nextcloud/well-known/nextcloud-cloud-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nextcloud-cloud-security.txt
- group: agent
  href: https://artifacts.apis.io/nextcloud/well-known/nextcloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nextcloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/nextcloud/hosts/nextcloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nextcloud-hosts.yml
- group: build
  href: https://artifacts.apis.io/nextcloud/integrations/nextcloud-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/nextcloud-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nextcloud/vendors/nextcloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nextcloud-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nextcloud.com/
- group: auth
  title: ''
  type: Security
  url: https://nextcloud.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nextcloud.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://nextcloud.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://nextcloud.com/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.nextcloud.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://nextcloud.com/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/discourse/discourse-mcp#quick-start-release
- group: agent
  href: https://artifacts.apis.io/nextcloud/agentic-access/nextcloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nextcloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nextcloud/security/nextcloud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nextcloud-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nextcloud/security/nextcloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nextcloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nextcloud/security/nextcloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextcloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nextcloud/authentication/nextcloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nextcloud-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nextcloud-gmbh
- group: company
  title: ''
  type: Website
  url: https://nextcloud.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nextcloud.com
- group: docs
  title: ''
  type: Developer Manual
  url: https://docs.nextcloud.com/server/latest/developer_manual/
- group: commercial
  title: ''
  type: Pricing
  url: https://nextcloud.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://nextcloud.com/sign-up/
- group: operate
  title: ''
  type: Support
  url: https://nextcloud.com/support/
- group: company
  title: ''
  type: Blog
  url: https://nextcloud.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nextcloud
- group: build
  title: ''
  type: GitHub Server
  url: https://github.com/nextcloud/server
- group: other
  title: ''
  type: App Store
  url: https://apps.nextcloud.com
- group: other
  href: https://artifacts.apis.io/nextcloud/compliance/nextcloud-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nextcloud-compliance.yml
created: '2026-05-11'
description: Nextcloud is an open-source, self-hosted productivity platform offering file sync and share, collaboration, communication (Talk, Mail, Calendar, Contacts), and office (Nextcloud Office) features as a privacy-focused alternative to public cloud suites. Hosted in private datacenters or on-premises, Nextcloud is widely used by enterprises, governments, and individuals. The Nextcloud APIs include OCS REST APIs, WebDAV for file/folder operations, CalDAV/CardDAV, and an OpenAPI-described developer surface for apps and integrations.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nextcloud.png
json_schemas:
- name: CloudFederationApiAddShare
  property_count: 2
  slug: nextcloud-cloud-federation-api-add-share
- name: CoreAutocompleteResult
  property_count: 7
  slug: nextcloud-core-autocomplete-result
- name: CoreCollection
  property_count: 3
  slug: nextcloud-core-collection
- name: CoreContactsAction
  property_count: 4
  slug: nextcloud-core-contacts-action
- name: CoreLoginFlowV2Credentials
  property_count: 3
  slug: nextcloud-core-login-flow-v2-credentials
- name: CoreLoginFlowV2
  property_count: 2
  slug: nextcloud-core-login-flow-v2
- name: CoreNavigationEntry
  property_count: 11
  slug: nextcloud-core-navigation-entry
- name: CoreNavigationSettingsEntry
  property_count: 11
  slug: nextcloud-core-navigation-settings-entry
- name: CoreProfileData
  property_count: 12
  slug: nextcloud-core-profile-data
- name: CoreReferenceProvider
  property_count: 5
  slug: nextcloud-core-reference-provider
- name: CoreReference
  property_count: 4
  slug: nextcloud-core-reference
- name: CoreStatus
  property_count: 8
  slug: nextcloud-core-status
- name: CoreTaskProcessingTaskType
  property_count: 12
  slug: nextcloud-core-task-processing-task-type
- name: CoreTeamResource
  property_count: 7
  slug: nextcloud-core-team-resource
- name: CoreTeamWithResources
  property_count: 4
  slug: nextcloud-core-team-with-resources
- name: CoreTextProcessingTask
  property_count: 9
  slug: nextcloud-core-text-processing-task
- name: CoreTextToImageTask
  property_count: 8
  slug: nextcloud-core-text-to-image-task
- name: CoreUnifiedSearchProvider
  property_count: 9
  slug: nextcloud-core-unified-search-provider
- name: CoreUnifiedSearchResult
  property_count: 4
  slug: nextcloud-core-unified-search-result
- name: DashboardWidgetItem
  property_count: 6
  slug: nextcloud-dashboard-widget-item
- name: DashboardWidgetItems
  property_count: 3
  slug: nextcloud-dashboard-widget-items
- name: DashboardWidget
  property_count: 10
  slug: nextcloud-dashboard-widget
- name: DavCurrentOutOfOfficeData
  property_count: 8
  slug: nextcloud-dav-current-out-of-office-data
- name: DavOutOfOfficeData
  property_count: 8
  slug: nextcloud-dav-out-of-office-data
- name: DavPendingFederatedCalendar
  property_count: 8
  slug: nextcloud-dav-pending-federated-calendar
- name: DavUpcomingEvent
  property_count: 5
  slug: nextcloud-dav-upcoming-event
- name: FilesExternalMount
  property_count: 9
  slug: nextcloud-files-external-mount
- name: FilesFolderTree
  property_count: 0
  slug: nextcloud-files-folder-tree
- name: FilesSharingCapabilities
  property_count: 1
  slug: nextcloud-files-sharing-capabilities
- name: FilesSharingDeletedShare
  property_count: 20
  slug: nextcloud-files-sharing-deleted-share
- name: FilesSharingRemoteShare
  property_count: 17
  slug: nextcloud-files-sharing-remote-share
- name: FilesSharingShareInfo
  property_count: 10
  slug: nextcloud-files-sharing-share-info
- name: FilesSharingShare
  property_count: 45
  slug: nextcloud-files-sharing-share
- name: FilesSharingShareesSearchResult
  property_count: 10
  slug: nextcloud-files-sharing-sharees-search-result
- name: FilesTemplateField
  property_count: 7
  slug: nextcloud-files-template-field
- name: FilesTemplateFileCreator
  property_count: 8
  slug: nextcloud-files-template-file-creator
- name: FilesTemplateFileCreatorWithTemplates
  property_count: 9
  slug: nextcloud-files-template-file-creator-with-templates
- name: FilesTemplateFile
  property_count: 10
  slug: nextcloud-files-template-file
- name: OcsEnvelope
  property_count: 1
  slug: nextcloud-ocs-envelope
- name: OCSMeta
  property_count: 5
  slug: nextcloud-ocsmeta
- name: ProfileSharedResource
  property_count: 5
  slug: nextcloud-profile-shared-resource
- name: ProvisioningApiUserDetails
  property_count: 48
  slug: nextcloud-provisioning-api-user-details
- name: SettingsDeclarativeForm
  property_count: 10
  slug: nextcloud-settings-declarative-form
- name: SharingRecipient
  property_count: 8
  slug: nextcloud-sharing-recipient
- name: SharingShare
  property_count: 10
  slug: nextcloud-sharing-share
- name: SharingState
  property_count: 0
  slug: nextcloud-sharing-state
- name: SharingUserStatus
  property_count: 0
  slug: nextcloud-sharing-user-status
- name: ThemingBackground
  property_count: 4
  slug: nextcloud-theming-background
- name: ThemingPublicCapabilities
  property_count: 1
  slug: nextcloud-theming-public-capabilities
- name: UpdatenotificationApp
  property_count: 2
  slug: nextcloud-updatenotification-app
- name: UserStatusPredefined
  property_count: 4
  slug: nextcloud-user-status-predefined
- name: UserStatusPrivate
  property_count: 8
  slug: nextcloud-user-status-private
- name: UserStatusPublic
  property_count: 5
  slug: nextcloud-user-status-public
- name: WeatherStatusForecast
  property_count: 2
  slug: nextcloud-weather-status-forecast
- name: WeatherStatusLocationWithMode
  property_count: 4
  slug: nextcloud-weather-status-location-with-mode
- name: WeatherStatusLocationWithSuccess
  property_count: 4
  slug: nextcloud-weather-status-location-with-success
- name: WeatherStatusSuccess
  property_count: 1
  slug: nextcloud-weather-status-success
- name: WebhookListenersWebhookInfo
  property_count: 11
  slug: nextcloud-webhook-listeners-webhook-info
- name: WorkflowengineCheck
  property_count: 3
  slug: nextcloud-workflowengine-check
- name: WorkflowengineRule
  property_count: 7
  slug: nextcloud-workflowengine-rule
jsonld:
- class_count: 100
  name: Nextcloud Context
  property_count: 339
  slug: nextcloud-context
layout: provider
modified: '2026-05-11'
name: Nextcloud
nav: Providers
network: true
overview: 'Nextcloud publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 88 APIs, including Autocomplete API, Capabilities API, DAV API, and 85 more. Tagged areas include File Sync, File Sharing, Collaboration, Self-Hosted, and Open Source.


  The Nextcloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nextcloud''s developer surface includes changelog, getting-started guide, authentication, documentation, pricing, signup flow, support, and 36 more developer resources.'
plans:
- name: Nextcloud Plans Pricing
  plan_count: 3
  slug: nextcloud-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Nextcloud API Rules
  rule_count: 60
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 15
  slug: nextcloud-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.49
  coverage:
    artifact_dirs: 33
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 35.6
    contract_quality: 63.0
    developer_ergonomics: 50.6
    discoverability: 87.5
    operational_transparency: 42.9
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 97.7
      total: 86
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nextcloud/nextcloud-2026-06-20T190256.png
security:
- kind: authentication
  name: Nextcloud Authentication
  slug: nextcloud-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Nextcloud Domain Security
  slug: nextcloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nextcloud Vulnerability Disclosure
  slug: nextcloud-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Nextcloud Trust Center
  slug: nextcloud-trust-center
  summary_line: ISO 27001, PCI DSS, HIPAA, GDPR
skill_count: 4
skills:
- name: nextcloud-core-task-processing-schedule-and-monitor
  slug: nextcloud-core-task-processing-schedule-and-monitor
  url: https://artifacts.apis.io/nextcloud/skills/nextcloud-core-task-processing-schedule-and-monitor.md
- name: nextcloud-create-and-retrieve-share
  slug: nextcloud-create-and-retrieve-share
  url: https://artifacts.apis.io/nextcloud/skills/nextcloud-create-and-retrieve-share.md
- name: nextcloud-reference-extract-and-resolve
  slug: nextcloud-reference-extract-and-resolve
  url: https://artifacts.apis.io/nextcloud/skills/nextcloud-reference-extract-and-resolve.md
- name: nextcloud-register-webhook
  slug: nextcloud-register-webhook
  url: https://artifacts.apis.io/nextcloud/skills/nextcloud-register-webhook.md
slug: nextcloud
tags:
- File Sync
- File Sharing
- Collaboration
- Self-Hosted
- Open Source
- Productivity
- WebDAV
website: https://nextcloud.com
---
