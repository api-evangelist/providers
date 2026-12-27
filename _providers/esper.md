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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 164
  human_in_the_loop: 0
  name: Esper Agentic Access
  operation_count: 354
  slug: esper-agentic-access
  summary_line: 354 operations · 164 acting
api_count: 1
apis:
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: Unified API to query Webclips and Tenant IOS Apps
  name: Esper apps_management_App List API
  phrasing_intents:
  - id: getV2Apps
    intent: List iOS and Windows apps in the tenant library
    question: Which iOS and Windows apps are in my tenant library?
  phrasing_ops: 1
  slug: esper-apps-management-app-list-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: API to search apple app store for apps
  name: Esper apps_management_Apple App Store API
  phrasing_intents:
  - id: getV2Appleappstore
    intent: Search the Apple App Store for apps
    question: How do I find an app in the Apple App Store by its name?
  phrasing_ops: 1
  slug: esper-apps-management-apple-app-store-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: The apps_management_Esper Apps API from Esper — 1 operation(s) for apps_management_esper apps.
  name: Esper apps_management_Esper Apps API
  phrasing_intents:
  - id: getV2EsperAppsByAppIdVersionsByVersionId
    intent: Get an Esper app version's details
    question: Where can I find the download URL and hashes for one version of an Esper app?
  phrasing_ops: 1
  slug: esper-apps-management-esper-apps-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs for retrieving OEM config schemas parsed from OEM APKs
  name: Esper apps_management_OEM Config Schema API
  phrasing_intents:
  - id: getOEMConfigSchema
    intent: Get an OEM config schema
    question: What managed configuration keys does an OEM app support?
  phrasing_ops: 1
  slug: esper-apps-management-oem-config-schema-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs for managing a tenant's preferred country/region list for App Store lookups
  name: Esper apps_management_Preferred Regions API
  phrasing_intents:
  - id: postV2PreferredRegions
    intent: Set the tenant's preferred App Store regions
    question: How do I limit which App Store regions I can assign to VPP apps?
  - id: getV2PreferredRegions
    intent: List the tenant's preferred App Store regions
    question: Which App Store storefronts can I assign to my VPP apps?
  phrasing_ops: 2
  slug: esper-apps-management-preferred-regions-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs for managing iOS provisioning profiles for app distribution
  name: Esper apps_management_Provisioning Profiles API
  phrasing_intents:
  - id: postV2ProvisioningProfiles
    intent: Upload an iOS provisioning profile
    question: How do I register a new iOS provisioning profile for Enterprise app distribution?
  - id: getV2ProvisioningProfiles
    intent: List iOS provisioning profiles
    question: Which iOS provisioning profiles are registered for my tenant?
  - id: getV2ProvisioningProfilesById
    intent: Get an iOS provisioning profile
    question: What app identifier and team does a provisioning profile cover?
  - id: getV2ProvisioningProfilesByIdVersions
    intent: List versions of an iOS provisioning profile
    question: What versions of an iOS provisioning profile have been uploaded for an App ID?
  - id: getV2ProvisioningProfilesByIdVersionsByVersionId
    intent: Get one provisioning profile version
    question: Can I download a specific older version of a provisioning profile?
  - id: deleteV2ProvisioningProfilesByIdVersionsByVersionId
    intent: Delete a provisioning profile version
    question: Can I remove an old provisioning profile version?
  phrasing_ops: 6
  slug: esper-apps-management-provisioning-profiles-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: API to manage Enterprise iOS apps for a tenant.
  name: Esper apps_management_Tenant Apps API
  phrasing_intents:
  - id: postV2TenantApps
    intent: Upload an iOS or Windows app
    question: How do I upload a new enterprise app for iOS or Windows devices?
  - id: getV2TenantApps
    intent: List tenant-uploaded apps
    question: Which enterprise apps have I uploaded for iOS or Windows devices?
  - id: getV2TenantAppsByAppId
    intent: Get a tenant app's details
    question: What platform and package name does a specific tenant app have?
  - id: getV2TenantAppsByAppIdVersions
    intent: List versions of a tenant app
    question: What builds have been uploaded for my tenant app?
  - id: getV2TenantAppsByAppIdVersionsByVersionId
    intent: Get a tenant app version's details
    question: What metadata is stored on one specific version of a tenant app?
  - id: putV2TenantAppsByAppIdVersionsByVersionId
    intent: Update a tenant app version's description
    question: Can I annotate a tenant app version with a description?
  - id: deleteV2TenantAppsByAppIdVersionsByVersionId
    intent: Delete a tenant app version
    question: How do I permanently remove an old version of a tenant app?
  - id: postV2TenantAppsByAppIdVersionsByVersionIdArtifacts
    intent: Add an artifact to a UWP app version
    question: How do I attach a framework dependency to a UWP app version?
  phrasing_ops: 9
  slug: esper-apps-management-tenant-apps-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: The apps_management_Tenant Esper Apps API from Esper — 1 operation(s) for apps_management_tenant esper apps.
  name: Esper apps_management_Tenant Esper Apps API
  phrasing_intents:
  - id: getV2TenantEsperApps
    intent: List Esper-provided apps
    question: Which Esper-provided apps can I install on my devices?
  phrasing_ops: 1
  slug: esper-apps-management-tenant-esper-apps-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs for getting information about VPP apps. Learn more about [VPP apps](https://help.esper.io/hc/en-us/articles/20518326865681-Managing-iOS-Applications).
  name: Esper apps_management_VPP App Management API
  phrasing_intents:
  - id: getV2Itunesapps
    intent: Look up iTunes app metadata for VPP apps
    question: What is the current version and developer of an iOS app I manage through VPP?
  - id: putV2ItunesappsByAppleAppIdPreferredRegion
    intent: Set the preferred App Store region for a VPP app
    question: How do I make a VPP app update from the right App Store region?
  - id: postV2ItunesappsByAppIdRefreshVersion
    intent: Force a VPP app's iTunes metadata refresh
    question: How do I get the latest iTunes version details for a VPP app right away?
  phrasing_ops: 3
  slug: esper-apps-management-vpp-app-management-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs for managing VPP licenses for apps. Learn more about [VPP licenses](https://help.esper.io/hc/en-us/articles/20361103311761-Setting-Up-Apple-MDM-Management).
  name: Esper apps_management_VPP License Management API
  phrasing_intents:
  - id: getAppsV0Vpp
    intent: List VPP app licenses
    question: How many Apple VPP app licenses does my tenant have?
  - id: getAppsV0VppByAppId
    intent: Get VPP license info for one app
    question: How many licenses of a specific VPP app are left?
  phrasing_ops: 2
  slug: esper-apps-management-vpp-license-management-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: API to manage webclips for a tenant
  name: Esper Apps Management Webclips API
  phrasing_intents:
  - id: postV2Webclips
    intent: Create a webclip for iOS devices
    question: How do I add a home screen shortcut to iOS devices?
  - id: getV2Webclips
    intent: List webclips in the tenant library
    question: Which home screen webclips are available in my tenant?
  - id: getV2WebclipsByWebclipId
    intent: Get one webclip by UUID
    question: What URL and target bundle does a specific webclip use?
  - id: deleteV2WebclipsByWebclipId
    intent: Delete a webclip from the tenant
    question: How do I remove a webclip from the tenant library?
  phrasing_ops: 4
  slug: esper-apps-management-webclips-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to manage background scripts. Background scripts are scripts that can be configured to run continuously or at specified intervals on devices.
  name: Esper blueprints_Background Scripts API
  phrasing_intents:
  - id: postV2BackgroundScripts
    intent: Create a background script
    question: How do I upload a PowerShell script to run on devices?
  - id: getV2BackgroundScripts
    intent: List background scripts
    question: Which PowerShell scripts are configured for background execution on my devices?
  - id: getV2BackgroundScriptsByBackgroundScriptId
    intent: Get a background script's content
    question: What does a specific background script contain?
  phrasing_ops: 3
  slug: esper-blueprints-background-scripts-api-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to manage blueprints. Learn more about [blueprints](https://help.esper.io/hc/en-us/articles/19118758564369-Introduction-to-Blueprints).
  name: Esper blueprints_Blueprints API
  phrasing_intents:
  - id: getV2Blueprints
    intent: List device configuration blueprints
    question: Which device configuration blueprints exist in my enterprise?
  - id: postV2Blueprints
    intent: Create a device configuration blueprint
    question: How do I create a new device configuration blueprint?
  - id: getV2BlueprintsByBlueprintId
    intent: Get a device configuration blueprint
    question: What are the settings of a specific device configuration blueprint?
  - id: putV2BlueprintsByBlueprintId
    intent: Replace a device configuration blueprint
    question: How do I rename or update a device configuration blueprint?
  - id: deleteV2BlueprintsByBlueprintId
    intent: Delete a device configuration blueprint
    question: How do I permanently remove a device configuration blueprint?
  - id: getV2BlueprintsByBlueprintIdVersions
    intent: List a blueprint's versions
    question: What versions have been published for a device configuration blueprint?
  - id: getV2BlueprintsByBlueprintIdVersionsByVersionId
    intent: Get one blueprint version's settings
    question: What exactly does a specific blueprint version configure on devices?
  phrasing_ops: 7
  slug: esper-blueprints-blueprints-api-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to manage custom actions. Custom actions allow you to define custom scripts and commands that can be executed on Linux devices. Currently, only Linux platform is supported for custom actions.
  name: Esper blueprints_Custom Actions API
  phrasing_intents:
  - id: getV2CustomActions
    intent: List custom actions
    question: Which custom actions are defined for my Linux devices?
  - id: postV2CustomActions
    intent: Create a custom action
    question: How do I add a custom button or toggle that runs a script on Linux devices?
  - id: getV2CustomActionsByCustomActionId
    intent: Get a custom action
    question: What options and scripts does a specific custom action have?
  - id: putV2CustomActionsByCustomActionId
    intent: Update a custom action
    question: How do I rename a custom action or change its placement?
  - id: deleteV2CustomActionsByCustomActionId
    intent: Delete a custom action
    question: How do I permanently remove a custom action?
  - id: getV2ScriptsByScriptId
    intent: Get a script
    question: What does the script behind a custom action actually contain?
  phrasing_ops: 6
  slug: esper-blueprints-custom-actions-api-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to view and manage command requests. Learn more about [commands](https://help.esper.io/hc/en-us/articles/16036992814609-Commonly-Used-APIs#h_01H2GZ8WM86BSQBGXE998QY8SM) or how to [schedule a comm
  name: Esper commands_Command Request API
  phrasing_intents:
  - id: listCommandRequests
    intent: List device commands across the enterprise
    question: Which device commands have been issued across my enterprise?
  - id: createCommandRequest
    intent: Send a command to devices or groups
    question: How do I push a certificate to a group of devices?
  - id: getCommandRequest
    intent: Get a command request
    question: What exactly was requested in a particular command request?
  - id: getCommandRequestStats
    intent: Count devices by command status
    question: How many devices have succeeded versus failed a command?
  phrasing_ops: 4
  slug: esper-commands-command-request-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to view, filter, and manage command requests.
  name: Esper commands_Command Status API
  phrasing_intents:
  - id: getCommandRequestStatuses
    intent: List command execution status per device
    question: How do I see whether a command succeeded on each device in my fleet?
  - id: getCommandStatus
    intent: Get one device's command execution status
    question: What state is a specific command on one device in right now?
  - id: updateCommandStatus
    intent: Cancel a command on a device
    question: Can I cancel a command that's stuck on a device?
  - id: getCommandInbox
    intent: Get a device's queued commands
    question: What commands is my device waiting to execute?
  phrasing_ops: 4
  slug: esper-commands-command-status-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to retrieve information about the device or delete the device.
  name: Esper Device Device API
  phrasing_intents:
  - id: getDeviceList
    intent: List devices (deprecated v0)
    question: How do I list all enrolled devices with the older v0 device endpoint?
  - id: getDeviceRequest
    intent: Get a device's full record (v0)
    question: What hardware and OS version does a single device report according to the v0 device detail?
  - id: deleteDeviceRequest
    intent: Delete a device (v0)
    question: How do I permanently remove a decommissioned device from Esper with the v0 endpoint?
  - id: getDeviceStateRequest
    intent: Get a device's current settings state (v0)
    question: What are the live settings of a device right now, according to the v0 device state endpoint?
  - id: updateDeviceState
    intent: Report device drift settings (v2)
    question: How do I send a device state report so Esper can detect blueprint drift?
  - id: getV2Devices
    intent: List devices (v2)
    question: What devices are enrolled in my tenant using the current v2 device list?
  - id: getV2DevicesById
    intent: Get a device's details (v2)
    question: What detailed information does the v2 device endpoint return for one device?
  - id: putV2DevicesByIdTags
    intent: Update a device's tags (v2)
    question: How do I add or remove tags on a device with the v2 endpoint?
  phrasing_ops: 9
  slug: esper-device-device-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to get apps installed on iOS devices. Use [Application](https://api.esper.io/tag/Application/) to get apps for Android devices.
  name: Esper device_Device Apps API
  phrasing_intents:
  - id: getV2DevicesByDeviceIdDeviceApps
    intent: List apps installed on a device
    question: Which apps are installed on a specific device?
  - id: getV2DeviceApps
    intent: Find devices that have an app
    question: Which devices in my fleet have a particular app version?
  phrasing_ops: 2
  slug: esper-device-device-apps-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to enroll device with Google EMM
  name: Esper device_Device Enrollment in EMM API
  phrasing_intents:
  - id: getV2DevicesByDeviceIdGoogleAccountsPolicy
    intent: Get a device's Google EMM policy
    question: What Google EMM policy is currently applied to a device?
  - id: putV2DevicesByDeviceIdGoogleAccountsPolicy
    intent: Update a device's Google EMM policy
    question: How do I change the managed apps on a Google EMM device?
  - id: getV2DevicesByDeviceIdGoogleAccountsEmmManaged
    intent: List Google EMM-managed devices for a user
    question: Which devices does a user's Google account manage?
  - id: getV2DevicesByDeviceIdGoogleAccounts
    intent: Get a device's stored Google EMM account
    question: Which Google user and device IDs does Esper store for a device?
  - id: putV2DevicesByDeviceIdGoogleAccounts
    intent: Update a device's stored Google EMM account
    question: How do I fix Esper's Google account record for a device?
  - id: postV2DevicesByDeviceIdGoogleAccounts
    intent: Create a Google EMM user for a device
    question: How do I create a Google EMM user for a device that has none?
  - id: deleteV2DevicesByDeviceIdGoogleAccounts
    intent: Unenroll a device from Google EMM
    question: How do I unenroll a device from Google EMM?
  phrasing_ops: 7
  slug: esper-device-device-enrollment-in-emm-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to retrieve information about device's heartbeat which contains the last seen details.
  name: Esper device_Device Heartbeat API
  phrasing_intents:
  - id: getDeviceHeartbeat
    intent: Get a device's last seen time
    question: When did a specific device last check in?
  - id: getDeviceHeartbeatList
    intent: List devices that checked in within a time range
    question: Which devices checked in between two dates?
  phrasing_ops: 2
  slug: esper-device-device-heartbeat-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to get information about device operations
  name: Esper Device Device Operations API
  phrasing_intents:
  - id: getDeviceOperations
    intent: See where each device stands in a fleet operation
    question: Which devices succeeded or failed a Converge or install operation?
  - id: getV0DevicesByDeviceIdOperations
    intent: List the fleet operations a device was targeted by
    question: Which Converge, install or uninstall operations targeted a particular device?
  - id: getDeviceOperation
    intent: Check one device's status in a fleet operation
    question: Has a specific device finished processing a Converge or install operation?
  - id: updateDeviceOperation
    intent: Request cancellation of one device's operation
    question: Can I cancel a Converge or install operation for just one device?
  phrasing_ops: 4
  slug: esper-device-deviceoperations-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: API to get Remote Viewer activity for the tenant. Currently supports only Android devices with DPC 8.4 and above along with RemoteViewer 3.x.
  name: Esper device_MultiOS Remote Viewer API
  phrasing_intents:
  - id: getV2RvActivityFeed
    intent: List Remote Viewer sessions
    question: Who has remotely viewed devices in my tenant?
  phrasing_ops: 1
  slug: esper-device-multios-remote-viewer-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to perform ABM provisioning. Learn more about [ABM provisioning](https://help.esper.io/hc/en-us/articles/20361103311761-Setting-Up-Apple-MDM-Management)
  name: Esper device_onboarding_ABM Provisioning API
  phrasing_intents:
  - id: postV2SeamlessUpload
    intent: Provision Apple devices from a CSV upload
    question: How do I bulk pre-assign newly enrolled Apple devices to a blueprint by uploading a CSV file?
  - id: postV2Seamless
    intent: Provision a device by serial number
    question: How do I assign a single device to a blueprint and group by its serial number?
  phrasing_ops: 2
  slug: esper-device-onboarding-abm-provisioning-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to create and access DEP sync request information. Use DEP sync to sync the information from your Apple Business Manager account to the Esper console.
  name: Esper device_onboarding_DEP Sync Request API
  phrasing_intents:
  - id: listDEPSyncRequest
    intent: List DEP sync requests
    question: Which Apple Business Manager device sync requests has my tenant run?
  - id: createDEPSyncRequest
    intent: Trigger a DEP sync
    question: How do I force Esper to pull the latest Apple device assignments from Business Manager?
  - id: getDEPSyncRequest
    intent: Get a DEP sync request
    question: What's the status of one DEP sync request, including device failures?
  phrasing_ops: 3
  slug: esper-device-onboarding-dep-sync-request-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to get information about operations
  name: Esper Device Operations API
  phrasing_intents:
  - id: getOperationsList
    intent: List fleet operations
    question: Which Converge and app install operations have been issued across my fleet?
  - id: createOperation
    intent: Run a fleet operation
    question: How do I push a Converge command to many devices at once?
  - id: getOperation
    intent: Check a fleet operation's status
    question: Has my Converge operation completed?
  - id: putV0OperationsByOperationId
    intent: Cancel a fleet operation
    question: Can I cancel a fleet operation that hasn't dispatched yet?
  phrasing_ops: 4
  slug: esper-device-operations-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to fetch device Blueprint Drift status
  name: Esper drift_Blueprint Drift API
  phrasing_intents:
  - id: getBlueprintDriftSummary
    intent: Summarize blueprint drift across the fleet
    question: How many devices in my fleet are drifted from their blueprint?
  - id: getBlueprintDriftStatus
    intent: Check blueprint drift status for devices
    question: Which of my devices are compliant with their blueprint?
  - id: getDeviceBlueprintDriftSettings
    intent: Audit per-setting blueprint drift for a device
    question: Which individual settings on a device have drifted from its blueprint?
  phrasing_ops: 3
  slug: esper-drift-blueprint-drift-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to list and create converge actions for devices.
  name: Esper Drift Converge API
  phrasing_intents:
  - id: listConverges
    intent: List converge actions on devices
    question: Which devices have been converged to a blueprint and what is their status?
  - id: createConverge
    intent: Converge a device to a blueprint
    question: How do I bring a device into alignment with a blueprint's apps and settings?
  - id: getConverge
    intent: Get a converge action's status
    question: Why did a particular converge action fail?
  phrasing_ops: 3
  slug: esper-drift-converge-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: API for converge command
  name: Esper drift_Converge Command API
  phrasing_intents:
  - id: listConvergeCommands
    intent: List commands fired by a Converge action
    question: Which individual commands did a Converge action send to a device?
  phrasing_ops: 1
  slug: esper-drift-converge-command-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: The esper_cloud_api_Alarms API from Esper — 3 operation(s) for esper_cloud_api_alarms.
  name: Esper Esper Cloud API Alarms API
  phrasing_intents:
  - id: getAlarmRules
    intent: List alarm rules
    question: Which device metric alarms are configured in my enterprise?
  - id: addAlarmRule
    intent: Create an alarm rule
    question: How do I get a device battery low alert sent to my email?
  - id: getAlarmRule
    intent: Get an alarm rule
    question: What devices and groups does a given alarm rule apply to?
  - id: updateAlarmRule
    intent: Replace an alarm rule
    question: How do I fully replace an alarm rule's configuration?
  - id: patchAlarmRule
    intent: Partially update an alarm rule
    question: Can I change just the alert channels on an existing alarm rule?
  - id: deleteAlarmRule
    intent: Delete an alarm rule
    question: How do I permanently remove an alarm rule?
  - id: getAlarmHistory
    intent: Get an alarm rule's firing history
    question: Which devices triggered a specific alarm rule?
  phrasing_ops: 7
  slug: esper-esper-cloud-api-alarms-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: The esper_cloud_api_Alerts API from Esper — 2 operation(s) for esper_cloud_api_alerts.
  name: Esper Esper Cloud API Alerts API
  phrasing_intents:
  - id: listAlertChannels
    intent: List alert channels in an enterprise
    question: Which email alert channels are configured in my enterprise?
  - id: createAlertChannel
    intent: Create an alert channel
    question: How do I set up a new email destination for device alerts?
  - id: getAlertChannel
    intent: Get an alert channel's details
    question: What destination and alarm rules are linked to a specific alert channel?
  - id: updateAlertChannel
    intent: Replace an alert channel's configuration
    question: How do I fully replace an alert channel's settings in one request?
  - id: patchAlertChannel
    intent: Update part of an alert channel
    question: Can I change just the destination email on an existing alert channel?
  - id: deleteAlertChannel
    intent: Delete an alert channel
    question: How do I permanently remove an email alert channel so alarms stop going there?
  phrasing_ops: 6
  slug: esper-esper-cloud-api-alerts-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs for android device management
  name: Esper Esper Cloud API Android Device API
  phrasing_intents:
  - id: getAllDevices
    intent: List enrolled Android devices
    question: Which Android devices are enrolled in my enterprise?
  - id: getDeviceById
    intent: Get an enrolled Android device
    question: What are the full details of one enrolled Android device?
  - id: getDeviceApps
    intent: List apps on an Android device
    question: Which apps are installed on a specific Android device?
  - id: getDeviceAppById
    intent: Get an app on an Android device
    question: What state is a particular app on an Android device in?
  - id: getAppInstalls
    intent: List app installs on an Android device
    question: Which apps have been installed on an Android device?
  - id: getDeviceEvent
    intent: Get the latest status event for an Android device
    question: What is the latest battery, memory and connectivity state of an Android device?
  - id: getEnterpriseByEnterpriseIdDeviceByDeviceIdDownloadEventfeed
    intent: Download an Android device's event feed
    question: Where can I download the full command and status history of an Android device?
  - id: getEnterpriseByEnterpriseIdGroupByGroupIdDownloadEventfeed
    intent: Download a device group's event feed
    question: Can I get the command history for a whole Android device group at once?
  phrasing_ops: 9
  slug: esper-esper-cloud-api-androiddevice-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs for application management
  name: Esper Esper Cloud API Application API
  phrasing_intents:
  - id: getAllApplications
    intent: List apps in the enterprise app library
    question: Which apps have I uploaded to my enterprise app library?
  - id: getApplication
    intent: List the versions of one app
    question: What versions of a specific app are in my enterprise library?
  - id: deleteApplication
    intent: Delete an app from the enterprise
    question: How do I permanently remove an app and all its versions from my enterprise?
  - id: getAppVersions
    intent: List an application's versions
    question: Which versions of one of my enterprise apps are registered?
  - id: getAppVersion
    intent: Get one app version's details
    question: What are the full details of a specific app version?
  - id: deleteAppVersion
    intent: Delete one app version
    question: How do I remove a single buggy version of an app?
  - id: patchAppVersion
    intent: Update an app version's metadata
    question: How do I change the release track or approval status of an app version?
  - id: getInstallDevices
    intent: List devices with an app version installed
    question: Which devices have a particular app version installed?
  phrasing_ops: 25
  slug: esper-esper-cloud-api-application-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs for application management
  name: Esper esper_cloud_api_Application V1 API
  phrasing_intents:
  - id: getAllApplicationsV1
    intent: List Android apps in the enterprise
    question: Which Android apps have I uploaded to my enterprise?
  - id: getApplicationv1
    intent: Get an Android app's details
    question: What is the latest version and minimum SDK of an Android app?
  - id: deleteApplicationV1
    intent: Delete an Android app and all its versions
    question: Can I permanently remove an Android app and every version uploaded under it?
  - id: getAppVersionsV1
    intent: List versions of an Android app
    question: Which versions of an Android app have I uploaded?
  - id: getAppVersionV1
    intent: Get one Android app version's details
    question: Where can I download a specific version of an Android app?
  - id: deleteAppVersionV1
    intent: Delete one Android app version
    question: Can I remove a single version of an Android app without deleting the app?
  - id: patchAppVersionV1
    intent: Rename or relabel an Android app version
    question: Can I change the release name on an Android app version?
  - id: getInstallDevicesV1
    intent: List devices that have an app version installed
    question: Which devices in my fleet have a particular app version installed?
  phrasing_ops: 8
  slug: esper-esper-cloud-api-application-v1-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: This is the API for the former Blueprints service. ⚠️ **Deprecation Notice:** The following APIs will soon be deprecated. Use [Blueprints API](https://api.esper.io/tag/Blueprints-API) instead.
  name: Esper esper_cloud_api_Blueprint (Deprecated) API
  phrasing_intents:
  - id: listBlueprint
    intent: List device group blueprints
    question: What device group blueprints exist for a device group?
  - id: createBlueprint
    intent: Create a device group blueprint
    question: How do I create a new blueprint for a device group?
  - id: getBlueprint
    intent: Get a device group blueprint
    question: What are the details of one blueprint in a device group?
  - id: partialUpdateBlueprint
    intent: Update a device group blueprint
    question: Can I rename an existing blueprint in a device group?
  - id: deleteBlueprint
    intent: Delete a device group blueprint
    question: How do I delete a blueprint from a device group?
  - id: listBlueprintRevisions
    intent: List revisions of a device group blueprint
    question: What revisions exist for the device group blueprint?
  - id: getBlueprintRevision
    intent: Get a device group blueprint revision
    question: How do I view the settings of one revision of a device group blueprint?
  - id: restoreBlueprintRevision
    intent: Restore a device group blueprint to a revision
    question: How do I roll back a device group's blueprint to a previous revision?
  phrasing_ops: 9
  slug: esper-esper-cloud-api-blueprint-deprecated-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: Commands V2.0 provides advanced device commands capabilities like queuing, support for offline devices, dynamic device set for commands and command history. Commands 2.0 is in active development and w
  name: Esper esper_cloud_api_Commands V2 API
  phrasing_intents:
  - id: listCommandRequest
    intent: List command requests in an enterprise
    question: Which commands have been issued to my Android devices, and what is their status?
  - id: postV0EnterpriseByEnterpriseIdCommand
    intent: Issue a command to Android devices
    question: How do I reboot or install an app on several Android devices at once?
  - id: getCommandRequestStatus
    intent: Get per-device status of a command request
    question: Did a command I issued to my devices actually run on each device?
  - id: getDeviceCommandHistory
    intent: Get the command history of a device
    question: What commands has a particular Android device executed over time?
  phrasing_ops: 4
  slug: esper-esper-cloud-api-commands-v2-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: The Company Settings API manage the account information set up for your organization. Formerly known as Enterprise Information.
  name: Esper esper_cloud_api_Company Settings API
  phrasing_intents:
  - id: getEnterprise
    intent: Get company settings
    question: What contact person and phone number are on file for my company?
  - id: partialUpdateEnterprise
    intent: Update company settings
    question: Can I change the company contact email without resending everything?
  phrasing_ops: 2
  slug: esper-esper-cloud-api-company-settings-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to manage files
  name: Esper Esper Cloud API Content API
  phrasing_intents:
  - id: getAllContent
    intent: List files in the content library
    question: Which files have I uploaded to the enterprise content library?
  - id: getContent
    intent: Get one content file's metadata
    question: What type, size and tags does a particular content file have?
  - id: deleteContent
    intent: Delete a content file from the library
    question: How do I permanently remove a file from the enterprise content library?
  - id: patchContent
    intent: Update tags and description of a content file
    question: Can I add tags to a file I already uploaded?
  - id: postContent
    intent: Upload a file to the content library
    question: How do I upload a file so I can push it to devices?
  - id: uploadRemoteFile
    intent: Upload a file to the Remote File Manager
    question: Can I upload a file to a temporary Remote File Manager bucket?
  - id: generateDownloadUrl
    intent: Generate a new download URL for a Remote File Manager file
    question: The download link for my Remote File Manager file expired, can I get a fresh one?
  phrasing_ops: 7
  slug: esper-esper-cloud-api-content-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: The esper_cloud_api_Daily and Custom Reports API from Esper — 6 operation(s) for esper_cloud_api_daily and custom reports.
  name: Esper esper_cloud_api_Daily and Custom Reports API
  phrasing_intents:
  - id: getEnterpriseReportInfo
    intent: Check daily report availability
    question: How far back does the legacy daily report data go?
  - id: getDeviceReport
    intent: Get device status reports by date
    question: How many devices were active, inactive or disabled in each group last week?
  - id: getEnterpriseReport
    intent: Get enterprise-wide device totals
    question: What was my peak number of active devices last month?
  - id: getGroupReport
    intent: Get device counts by group
    question: How many devices are active versus disabled in each of my device groups?
  - id: getSubscriptionReports
    intent: List legacy report subscriptions
    question: Which email addresses receive my legacy daily reports?
  - id: addSubscription
    intent: Subscribe emails to daily reports
    question: How do I start receiving daily fleet reports by email?
  - id: getSubscriptionReport
    intent: Get a legacy report subscription
    question: What recipients and state does a specific report subscription have?
  - id: updateSubscriptionReport
    intent: Replace a report subscription
    question: How do I fully overwrite a report subscription's recipient list?
  phrasing_ops: 10
  slug: esper-esper-cloud-api-daily-and-custom-reports-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs for device group management
  name: Esper esper_cloud_api_Device Group API
  phrasing_intents:
  - id: getAllGroups
    intent: List device groups in an enterprise
    question: What device groups exist in my enterprise and which devices are in each?
  - id: createGroup
    intent: Create a device group
    question: How do I create a new device group to organize my devices?
  - id: getGroupById
    intent: Get a device group's details
    question: What devices are in a particular device group?
  - id: updateGroup
    intent: Fully update a device group
    question: How do I rename a device group or move it to another parent?
  - id: deleteGroup
    intent: Delete an empty device group
    question: How do I delete a device group that is no longer needed?
  - id: partialUpdateGroup
    intent: Add, remove or rename devices in a group
    question: Can I add a few devices to a group without resending the whole group object?
  - id: uploadGroupThumbnail
    intent: Upload a thumbnail for a device group
    question: How do I upload an image to use as a device group's thumbnail?
  - id: listGroupThumbnail
    intent: List device group thumbnail images
    question: Which thumbnail images have I uploaded for my device groups?
  phrasing_ops: 11
  slug: esper-esper-cloud-api-device-group-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: The esper_cloud_api_Device Telemetry API from Esper — 6 operation(s) for esper_cloud_api_device telemetry.
  name: Esper esper_cloud_api_Device Telemetry API
  phrasing_intents:
  - id: getDeviceLocations
    intent: List device location reports
    question: Which devices in my fleet have reported a location?
  - id: getSpecificLocations
    intent: Get one device location report
    question: What location was reported for a specific device location record?
  - id: getDeviceTileReports
    intent: List device tile reports
    question: Which Android devices in my fleet are at risk or low on battery?
  - id: getDeviceTileReport
    intent: Get one device tile report
    question: What is the full device tile detail for one device?
  - id: getStatusMetrics
    intent: Get fleet status counts (v1)
    question: How many devices in my fleet are enrolled, at risk or low on battery?
  - id: getStatusMetricsV2
    intent: Get fleet status counts (v2)
    question: How are my devices distributed by last-seen recency, battery status and risk level?
  phrasing_ops: 6
  slug: esper-esper-cloud-api-device-telemetry-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs for Directory Record management. These APIs are only available to the customers using the new Onboarding experience.
  name: Esper esper_cloud_api_Directory Record API
  phrasing_intents:
  - id: getDirectoryRecords
    intent: List pending device registration records
    question: Which devices are waiting in the directory approval workflow before enrollment?
  - id: createDirectoryRecord
    intent: Register a device for enrollment
    question: How do I register a device by its IMEI or serial number before it enrolls?
  - id: getDirectoryRecord
    intent: Get a directory record
    question: What approval status does a specific directory record have?
  - id: updateDirectoryRecord
    intent: Update a directory record
    question: Can I change the device group or tags on a directory record?
  - id: deleteDirectoryRecord
    intent: Delete a directory record
    question: Can I remove a device registration record from the directory?
  phrasing_ops: 5
  slug: esper-esper-cloud-api-directory-record-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to Esper Compliance Policy
  name: Esper esper_cloud_api_Enterprise Policy API
  phrasing_intents:
  - id: listPolicies
    intent: List compliance policies
    question: Which compliance policies are configured for my enterprise?
  - id: createPolicy
    intent: Create a compliance policy
    question: How do I create a new compliance policy for my enterprise?
  - id: getPolicyById
    intent: Get a compliance policy
    question: What restrictions and permissions does a specific compliance policy contain?
  - id: updatePolicy
    intent: Replace a compliance policy
    question: How do I fully replace an existing compliance policy with a new policy object?
  - id: deleteEnterprisePolicy
    intent: Delete a compliance policy
    question: How do I delete a compliance policy that no devices are using?
  - id: partialupdatePolicy
    intent: Change fields of a compliance policy
    question: Can I deactivate a compliance policy without resending the whole policy object?
  phrasing_ops: 6
  slug: esper-esper-cloud-api-enterprise-policy-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs for geofence management
  name: Esper Esper Cloud API Geofence API
  phrasing_intents:
  - id: getAllGeofences
    intent: List legacy geofences (legacy path)
    question: What geofences are defined in my enterprise using the older geofence path?
  - id: getGeofence
    intent: Get a legacy geofence (legacy path)
    question: What coordinates and radius does a legacy geofence have?
  - id: updateGeofence
    intent: Replace a legacy geofence (legacy path)
    question: How do I fully replace a legacy geofence's definition?
  - id: deleteGeofence
    intent: Delete a legacy geofence (legacy path)
    question: How do I permanently remove a legacy geofence?
  - id: partialUpdateGeofence
    intent: Partially update a legacy geofence (legacy path)
    question: Can I change just a geofence's radius without resending the rest?
  - id: createGeofence
    intent: Create a geofence and apply it to devices
    question: Can I create a geofence and apply it to devices in one request?
  - id: getGeofenceList
    intent: List legacy geofences (create-apply path)
    question: Which geofences were created through the create-apply-geo-fence flow?
  - id: getTheGeofence
    intent: Get a geofence (create-apply-geofence path)
    question: What does the create-apply-geofence detail path return for a geofence?
  phrasing_ops: 9
  slug: esper-esper-cloud-api-geofence-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: The esper_cloud_api_Personal Access Token API from Esper — 2 operation(s) for esper_cloud_api_personal access token.
  name: Esper esper_cloud_api_Personal Access Token API
  phrasing_intents:
  - id: postAuthn2V0PersonalAccessToken
    intent: Create a personal access token
    question: How do I generate a new API key with an expiry date?
  - id: getAuthn2V0PersonalAccessToken
    intent: List my personal access tokens
    question: Which personal access tokens do I have in my tenant?
  - id: putAuthn2V0PersonalAccessTokenByPersonalAccessTokenId
    intent: Renew a personal access token
    question: Can I extend the expiry of an API key without regenerating it?
  - id: deleteAuthn2V0PersonalAccessTokenByPersonalAccessTokenId
    intent: Delete a personal access token
    question: How do I permanently revoke an API key?
  phrasing_ops: 4
  slug: esper-esper-cloud-api-personal-access-token-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: The esper_cloud_api_Roles API from Esper — 3 operation(s) for esper_cloud_api_roles.
  name: Esper Esper Cloud API Roles API
  phrasing_intents:
  - id: GetRoleURL
    intent: List custom roles
    question: Which custom roles have been defined for our tenant?
  - id: PostRoleURL
    intent: Create a custom role
    question: How do I create a custom role with its own set of scopes?
  - id: GetRoleIdURL
    intent: Get a custom role's details
    question: What name and description does a given custom role have?
  - id: UpdateRoleIdURL
    intent: Rename or redescribe a custom role
    question: Can I fix the name of a custom role without changing its scopes?
  - id: DeleteRoleIdURL
    intent: Delete a custom role
    question: How do I permanently remove a custom role?
  - id: PutRoleScopeURL
    intent: Replace a role's scopes
    question: How do I give a custom role its initial set of scopes?
  - id: GetRoleScopeURL
    intent: List a role's assigned scopes
    question: Which scopes are assigned to a custom role?
  phrasing_ops: 7
  slug: esper-esper-cloud-api-roles-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: The esper_cloud_api_SSO Connections API from Esper — 2 operation(s) for esper_cloud_api_sso connections.
  name: Esper esper_cloud_api_SSO Connections API
  phrasing_intents:
  - id: getConnections
    intent: List SSO connections for a tenant
    question: Which SAML or OIDC identity provider connections are set up for my enterprise?
  - id: editCustomConnection
    intent: Edit an existing SSO connection
    question: How do I rename an existing SSO connection?
  phrasing_ops: 2
  slug: esper-esper-cloud-api-sso-connections-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to manage tile icons. Tile icons allow Templates-based users to apply a icons to devices.
  name: Esper esper_cloud_api_Tile Icon API
  phrasing_intents:
  - id: getTileIcons
    intent: List device tile icons
    question: Which custom tile icons has my enterprise uploaded?
  - id: addTileIcon
    intent: Upload a custom device tile icon
    question: How do I upload a custom icon for devices in the console view?
  - id: getTileIcon
    intent: Get a tile icon
    question: What does one tile icon record contain?
  - id: deleteTileIcon
    intent: Delete a tile icon
    question: How do I remove a custom icon from my icon library?
  - id: applyTileIcon
    intent: Apply a tile icon to devices
    question: How do I set a custom icon on a group of devices?
  - id: removeTileIcon
    intent: Remove a tile icon from a device model
    question: How do I clear the tile icon from every device of a model?
  phrasing_ops: 6
  slug: esper-esper-cloud-api-tile-icon-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: ⚠️ **Deprecation Notice:** The following APIs will soon be deprecated. Use the console to manage API keys instead.
  name: Esper esper_cloud_api_Token (Deprecated) API
  phrasing_intents:
  - id: renewToken
    intent: Renew a deprecated developer app token
    question: How do I extend the expiry of a developer app token I no longer have?
  - id: getTokenInfo
    intent: Get info for a deprecated token
    question: Which enterprise and user does my deprecated API token belong to?
  phrasing_ops: 2
  slug: esper-esper-cloud-api-token-deprecated-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs for User Management
  name: Esper Esper Cloud API User API
  phrasing_intents:
  - id: userInfo
    intent: Get the user behind my API key
    question: Which user account is my API key tied to?
  - id: tenantUserInvite
    intent: Invite a user to my enterprise
    question: How do I add a new team member to my Esper enterprise?
  - id: getTenantUserInvites
    intent: List pending user invites
    question: Who has been invited to my enterprise but hasn't registered yet?
  - id: deleteTenantUserInvite
    intent: Cancel a pending user invite
    question: How do I revoke an invitation sent by mistake?
  - id: getUsers
    intent: List all users in the enterprise
    question: Who are all the users in my Esper enterprise?
  - id: getUser
    intent: Get one user's profile
    question: What role and groups does a specific user have?
  - id: updateDifferentUser
    intent: Change another user's role and groups
    question: How do I promote a teammate to a different role?
  - id: updateOwnUser
    intent: Update my own user profile name
    question: How do I change the first name on my own account?
  phrasing_ops: 11
  slug: esper-esper-cloud-api-user-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: ⚠️ **Deprecation Notice:** The following APIs will soon be deprecated. Please transition to the User APIs.
  name: Esper esper_cloud_api_User (Deprecated) API
  phrasing_intents:
  - id: createUser
    intent: Create a user (deprecated)
    question: How do I add a new user to my enterprise with the deprecated user endpoint?
  - id: updateUser
    intent: Replace a user (deprecated)
    question: How do I overwrite a user's profile with the deprecated user endpoint?
  - id: partialUpdateUser
    intent: Partially update a user (deprecated)
    question: How do I change just a user's email with the deprecated user endpoint?
  - id: userDelete
    intent: Delete a user (deprecated)
    question: How do I delete a user with the deprecated user endpoint?
  phrasing_ops: 4
  slug: esper-esper-cloud-api-user-deprecated-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: The esper_cloud_api_Wallpapers API from Esper — 2 operation(s) for esper_cloud_api_wallpapers.
  name: Esper Esper Cloud API Wallpapers API
  phrasing_intents:
  - id: getWallpapers
    intent: List wallpapers uploaded to the enterprise
    question: Which branded wallpapers have I uploaded to my enterprise?
  - id: addWallpaper
    intent: Upload a wallpaper image
    question: How do I upload a new branded wallpaper to the enterprise?
  - id: getWallpaper
    intent: Get a wallpaper's details
    question: What image URL and thumbnail does a specific wallpaper have?
  - id: deleteWallpaper
    intent: Delete a wallpaper
    question: How do I permanently remove an outdated wallpaper?
  phrasing_ops: 4
  slug: esper-esper-cloud-api-wallpapers-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: The foundation_FoundryBuilds API from Esper — 2 operation(s) for foundation_foundrybuilds.
  name: Esper Foundation Foundry Builds API
  phrasing_intents:
  - id: getFoundryBuilds
    intent: List Foundation OS builds
    question: Which Foundation OS versions are enrolled across my fleet?
  - id: getV1FoundryBuildsByBuildId
    intent: Get a Foundation OS build
    question: What are the details of one Foundation build?
  - id: updateFoundryBuild
    intent: Approve or remark on a Foundation build
    question: How do I approve a Foundation build for OTA update?
  phrasing_ops: 3
  slug: esper-foundation-foundrybuilds-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: The foundation_FoundryDeviceModels API from Esper — 2 operation(s) for foundation_foundrydevicemodels.
  name: Esper Foundation Foundry Device Models API
  phrasing_intents:
  - id: getV1FoundryDeviceModels
    intent: List Foundation device models
    question: Which device models in my tenant can run Foundation OS?
  - id: putV1FoundryDeviceModelsByDeviceModelId
    intent: Set auto-updates for a device model
    question: How do I turn on automatic Foundation OS updates for a device model?
  phrasing_ops: 2
  slug: esper-foundation-foundrydevicemodels-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: The foundation_FoundryEvents API from Esper — 1 operation(s) for foundation_foundryevents.
  name: Esper Foundation Foundry Events API
  phrasing_intents:
  - id: getV1FoundryEvents
    intent: List Foundation build approval events
    question: Who approved or unapproved a Foundation build?
  phrasing_ops: 1
  slug: esper-foundation-foundryevents-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: The geofence_Device State API from Esper — 3 operation(s) for geofence_device state.
  name: Esper geofence_Device State API
  phrasing_intents:
  - id: geofence_getDeviceSummary
    intent: Get device counts for a geofence
    question: How many devices are inside and outside a geofence right now?
  - id: geofence_getBlueprintUsage
    intent: List blueprint usage in a geofence
    question: Which blueprints are devices in a geofence using, and how many devices each?
  - id: geofence_getDevices
    intent: List devices relative to a geofence
    question: Which devices are inside or outside a geofence right now?
  phrasing_ops: 3
  slug: esper-geofence-device-state-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: The geofence_Geofences API from Esper — 2 operation(s) for geofence_geofences.
  name: Esper Geofence Geofences API
  phrasing_intents:
  - id: geofence_createGeofence
    intent: Create a geofence
    question: How do I create a geofence that locks devices when they enter a location?
  - id: geofence_listGeofences
    intent: List geofences
    question: Which geofences are configured for my tenant?
  - id: geofence_deleteGeofence
    intent: Delete a geofence
    question: How do I remove a geofence without deleting its device associations?
  phrasing_ops: 3
  slug: esper-geofence-geofences-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to modify Device Groups
  name: Esper pipelines_Device Groups API
  phrasing_intents:
  - id: getTargetListDeviceGroups
    intent: List device groups attached to a target list
    question: Which device groups are attached to a pipeline's target list?
  - id: addTargetListDeviceGroups
    intent: Add a device group to a target list
    question: How do I target a whole device group through a pipeline target list?
  - id: deleteTargetListDeviceGroup
    intent: Remove a device group from a target list
    question: How do I stop a device group from being targeted by a pipeline?
  - id: getDeviceGroupDevices
    intent: List devices in a device group on a target list
    question: Which devices belong to a device group as scoped by a target list?
  phrasing_ops: 4
  slug: esper-pipelines-device-groups-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to modify Operation List
  name: Esper pipelines_Operation Lists API
  phrasing_intents:
  - id: getStageOperationLists
    intent: List the operation lists on a stage
    question: Which operation lists are attached to a pipeline stage?
  - id: addStageOperationList
    intent: Create an operation list for a stage
    question: How do I define the actions a new pipeline stage runs?
  - id: updatePipelineOperationList
    intent: Rename or redescribe an operation list
    question: Can I rename an operation list without touching its actions?
  - id: deleteStageOperationList
    intent: Delete an operation list from a stage
    question: How do I stop a stage from running a particular operation list?
  phrasing_ops: 4
  slug: esper-pipelines-operation-lists-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: Operations subsystem
  name: Esper Pipelines Operations API
  phrasing_intents:
  - id: getOperationListOperations
    intent: List operations in a pipeline operation list
    question: Which actions are queued in a pipeline operation list?
  - id: addOperationListOperations
    intent: Add an operation to a pipeline operation list
    question: How do I queue a reboot or wipe for a device in a pipeline?
  - id: getOperationListOperation
    intent: Get one operation in a pipeline operation list
    question: What type and arguments does a specific operation in an operation list have?
  - id: updateOperationListOperation
    intent: Update an operation in a pipeline operation list
    question: Can I change the type or arguments of an operation in an operation list?
  - id: deleteOperationListOperation
    intent: Remove an operation from an operation list
    question: How do I stop an action running in a pipeline stage?
  phrasing_ops: 5
  slug: esper-pipelines-operations-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to manage Pipeline Runs. Pipeline run status descriptions * PENDING - Pipeline run created. * QUEUED - Pipeline run queued for processing. * PROCESSING - Pipeline run received by scheduler for pr
  name: Esper pipelines_Pipeline Runs API
  phrasing_intents:
  - id: getAllPipelineRuns
    intent: List all pipeline runs across the enterprise
    question: How do I see every pipeline run across my whole enterprise?
  - id: getPipelineRuns
    intent: List a pipeline's runs
    question: What runs have been executed for one specific pipeline?
  - id: createPipelineRun
    intent: Trigger a new run of a pipeline
    question: How do I kick off a new execution of a pipeline?
  - id: getPipelineRun
    intent: Get one pipeline run
    question: What status and timestamps does a specific pipeline run have?
  - id: updatePipelineRun
    intent: Change a pipeline run's status
    question: Can I manually set a pipeline run's status to success or failure?
  - id: deletePipelineRun
    intent: Delete a pipeline run
    question: Can I delete a pipeline run that is still running?
  phrasing_ops: 6
  slug: esper-pipelines-pipeline-runs-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: Pipelines composition APIs
  name: Esper Pipelines Pipelines API
  phrasing_intents:
  - id: getPipelines
    intent: List enterprise pipelines
    question: Which device update pipelines are configured for my enterprise?
  - id: createPipeline
    intent: Create a device update pipeline
    question: How do I create a new pipeline to roll out an app update across devices?
  - id: getPipeline
    intent: Get a pipeline's details
    question: What is the status and timeout of a specific pipeline?
  - id: updatePipeline
    intent: Update a pipeline
    question: How do I rename an existing pipeline or change its timeout?
  - id: deletePipeline
    intent: Delete a pipeline
    question: How do I permanently remove a pipeline I no longer use?
  phrasing_ops: 5
  slug: esper-pipelines-pipelines-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to manage Stage Runs. Stage run status descriptions * PENDING - Stage run created. * QUEUED - Stage run queued for processing. * PROCESSING - Stage run received by scheduler for processing.(Proce
  name: Esper pipelines_Stage Runs API
  phrasing_intents:
  - id: getPipelineRunStageRuns
    intent: List stage runs in a pipeline run
    question: Which stages ran in a pipeline run and what was their status?
  - id: getPipelineRunStageRun
    intent: Get one stage run in a pipeline run
    question: What happened in a specific stage of a pipeline run?
  - id: updatePipelineRunStageRun
    intent: Cancel a stage run in a pipeline run
    question: Can I manually cancel a stuck stage in a pipeline run?
  - id: getPipelineStageRunOperations
    intent: List operations executed in a stage run
    question: What operations actually ran during a stage of a pipeline run?
  - id: getPipelineStageRunOperation
    intent: Get one operation executed in a stage run
    question: What did a single operation in a stage run do?
  phrasing_ops: 5
  slug: esper-pipelines-stage-runs-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to modify Stage information
  name: Esper Pipelines Stages API
  phrasing_intents:
  - id: getPipelineStages
    intent: List the stages of a device pipeline
    question: What steps are configured in a device provisioning pipeline?
  - id: createPipelineStage
    intent: Add a stage to a device pipeline
    question: How do I add a new step to a device provisioning pipeline?
  - id: getPipelineStage
    intent: Get one stage of a device pipeline
    question: What targets and operations does a specific pipeline stage have?
  - id: updatePipelineStage
    intent: Rename or retarget a pipeline stage
    question: Can I rename a step in a device provisioning pipeline?
  - id: deletePipelineStage
    intent: Remove a stage from a device pipeline
    question: How do I remove a step from a device provisioning pipeline?
  - id: getStageTargetLists
    intent: List a pipeline stage's target lists
    question: Which devices or device groups does a pipeline stage target?
  - id: addStageTargetList
    intent: Attach a target list to a pipeline stage
    question: How do I make a pipeline stage act on a device group?
  - id: deleteStageTargetList
    intent: Detach a target list from a pipeline stage
    question: How do I stop a pipeline stage from targeting a device group?
  phrasing_ops: 8
  slug: esper-pipelines-stages-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: System level APIs
  name: Esper Pipelines System API
  phrasing_intents:
  - id: getServiceHealth
    intent: Check system health
    question: Is the Esper system up and responding?
  phrasing_ops: 1
  slug: esper-pipelines-system-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to modify Target List
  name: Esper pipelines_Target Lists API
  phrasing_intents:
  - id: getPipelineTargetLists
    intent: List a pipeline's target lists
    question: Which sets of devices and device groups are configured as targets across a pipeline's stages?
  - id: addPipelineTargetList
    intent: Create a target list in a pipeline
    question: How do I define a new set of devices for a pipeline stage?
  - id: getPipelineTargetList
    intent: Get one pipeline target list
    question: What devices and device groups does a specific target list include?
  - id: updatePipelineTargetList
    intent: Update a pipeline target list
    question: Can I rename an existing target list?
  - id: deletePipelineTargetList
    intent: Delete a pipeline target list
    question: How do I permanently remove a target list from a pipeline?
  phrasing_ops: 5
  slug: esper-pipelines-target-lists-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to manage Target Runs. Target run status descriptions * PENDING - Target run created. * QUEUED - Target run queued for processing. * PROCESSING - Target run received by scheduler for processing (
  name: Esper pipelines_Target Runs API
  phrasing_intents:
  - id: getPipelineStageTargetRuns
    intent: List a stage run's device execution records
    question: Which devices succeeded or failed in a stage run?
  - id: createPipelineStageTargetRuns
    intent: Add a device to a stage run
    question: How do I add a single device to a stage run?
  - id: getPipelineStageTargetRun
    intent: Get one device's execution record in a stage run
    question: What was the outcome of one device in a stage run?
  - id: updatePipelineStageTargetRun
    intent: Cancel a device's execution in a stage run
    question: How do I stop a single device from running a stage?
  - id: getTargetRunCommandStatus
    intent: Check the device command behind a target run
    question: What is the device command doing for a target run?
  - id: createTargetRunCommand
    intent: Dispatch the device command for a target run
    question: How do I trigger the device command for a target run?
  - id: putTargetRunCommandStatus
    intent: Cancel a device command mid-flight
    question: How do I stop a stuck device command without waiting?
  phrasing_ops: 7
  slug: esper-pipelines-target-runs-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: Targets subsystem
  name: Esper Pipelines Targets API
  phrasing_intents:
  - id: getTargetListTargets
    intent: List the devices in a target list
    question: Which individual devices are in a target list?
  - id: createTargetListTargets
    intent: Add a device as a target in a target list
    question: How do I add one specific device to a target list?
  - id: getTargetListTarget
    intent: Get one device target from a target list
    question: What are the details of a single device target in a target list?
  - id: updateTargetListTarget
    intent: Update a device target in a target list
    question: How do I rename a device target in a target list?
  - id: deleteTargetListTarget
    intent: Remove a device target from a target list
    question: How do I take a device out of a target list's scope?
  - id: bulkAddTargetListTargets
    intent: Add many devices to a target list at once
    question: Can I add several devices to a target list in one request?
  phrasing_ops: 6
  slug: esper-pipelines-targets-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs for managing reports.<br /> Currently supports [App Reports](https://help.esper.io/hc/en-us/articles/27379366650257-App-Reports).
  name: Esper reports_Reports API
  phrasing_intents:
  - id: getReportTypes
    intent: List report types available to the tenant
    question: Which report types can I generate for my fleet?
  - id: createReportStatus
    intent: Generate a device or device apps report
    question: How do I generate a fleet device report?
  - id: getReportStatus
    intent: Check a report's status and download results
    question: Has my report finished generating yet?
  phrasing_ops: 3
  slug: esper-reports-reports-api-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs for managing APNS certificates. Learn more about [APNS certificates](https://help.esper.io/hc/en-us/articles/20361103311761-Setting-Up-Apple-MDM-Management)
  name: Esper tenant_APNs certificate API
  phrasing_intents:
  - id: listAPNsCerts
    intent: List APNs certificates for iOS push
    question: Which Apple Push Notification service certificates does my tenant have?
  - id: getAPNsCSR
    intent: Generate an APNs certificate signing request
    question: How do I start setting up Apple Push Notifications for my devices?
  - id: getAPNsCert
    intent: Get an APNs certificate's metadata
    question: What state is a particular APNs certificate in?
  - id: uploadAPNsCert
    intent: Upload a signed APNs certificate
    question: How do I complete the APNs certificate setup after getting the signed certificate from Apple?
  - id: deleteAPNsCert
    intent: Delete an APNs certificate
    question: What happens to iOS devices when I delete their APNs certificate?
  phrasing_ops: 5
  slug: esper-tenant-apns-certificate-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to create and manage DEP profiles. Learn more about [DEP profiles](https://help.esper.io/hc/en-us/articles/20361103311761-Setting-Up-Apple-MDM-Management)
  name: Esper tenant_DEP Profile API
  phrasing_intents:
  - id: getDEPProfileList
    intent: List DEP profiles
    question: Which Device Enrollment Program profiles are configured for my tenant?
  - id: createDEPProfile
    intent: Create a DEP profile
    question: How do I create a setup profile that skips certain screens during iOS device enrollment?
  phrasing_ops: 2
  slug: esper-tenant-dep-profile-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to create and access DEP tokens. Learn more about [DEP tokens](https://help.esper.io/hc/en-us/articles/20361103311761-Setting-Up-Apple-MDM-Management)
  name: Esper tenant_DEP Tokens API
  phrasing_intents:
  - id: DEPToken
    intent: Generate a DEP public key
    question: How do I start setting up a DEP token?
  - id: ListDEPTokens
    intent: List DEP tokens
    question: Which DEP tokens are registered to my tenant?
  - id: DEPTokenBasedOnID
    intent: Get a DEP token's details
    question: What state is a specific DEP token in?
  - id: DEPTokenUpload
    intent: Upload a DEP token
    question: How do I complete DEP token setup after getting the .p7m file?
  phrasing_ops: 4
  slug: esper-tenant-dep-tokens-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to enroll the enterprise in Google EMM.
  name: Esper tenant_Google Enterprise API
  phrasing_intents:
  - id: postV2EmmEnrollmentBegin
    intent: Generate a Google EMM sign-up URL
    question: How do I start the Google EMM enrollment flow for my enterprise?
  - id: getV2EmmDetails
    intent: Check Google EMM enrollment status
    question: Has my enterprise been enrolled in Google EMM?
  - id: postV2EmmDetails
    intent: Bind a tenant to Google Enterprise
    question: How do I complete the Google Enterprise enrollment flow for my tenant?
  - id: postV2EmmWebToken
    intent: Create a web token for the Console Play Store
    question: How do I embed the Console Google Play Store in my web app?
  - id: postV2EmmEnrollmentComplete
    intent: Complete Google EMM enrollment
    question: How do I finalize Google EMM enrollment with the tokens Google returned?
  - id: getV2EmmAccounts
    intent: Get the enterprise's Google service account
    question: Which Google service account does my enterprise use for EMM?
  - id: postV2EmmAccounts
    intent: Create a Google service account
    question: How do I register a service account credential for server-to-server EMM?
  phrasing_ops: 7
  slug: esper-tenant-google-enterprise-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: Unauthenticated discovery endpoint for Apple's MDMServiceConfig spec.
  name: Esper tenant_MDM Service Config API
  phrasing_intents:
  - id: getMDMServiceConfig
    intent: Get the MDM service configuration for ADE
    question: Where does a device discover the MDM server during Automated Device Enrollment?
  - id: getDepAnchorCerts
    intent: Get the DEP anchor certificates
    question: Which anchor certificates does DEP enrollment trust?
  phrasing_ops: 2
  slug: esper-tenant-mdm-service-config-api
- baseURL: https://foo-api.esper.cloud/api
  baseurl_source: declared
  description: APIs to create, access, and delete VPP tokens. Learn more about [VPP tokens](https://help.esper.io/hc/en-us/articles/20361103311761-Setting-Up-Apple-MDM-Management).
  name: Esper tenant_VPP Token Management API
  phrasing_intents:
  - id: getTenantV0Vpptokens
    intent: List VPP tokens on file
    question: Which Apple Volume Purchase Program tokens are registered to my tenant?
  - id: postTenantV0Vpptokens
    intent: Upload a VPP token file
    question: How do I upload a VPP token so Esper can distribute App Store apps?
  - id: deleteTenantV0VpptokensById
    intent: Delete a VPP token
    question: How do I stop Esper from managing apps from a VPP token?
  phrasing_ops: 3
  slug: esper-tenant-vpp-token-management-api
artifact_total: 293
asyncapis:
- description: ''
  name: Esper Events Webhooks
  slug: esper-events-webhooks
collections:
- collection_type: open
  name: ESPER API REFERENCE Application API
  slug: open-esper-application-api
- collection_type: open
  name: ESPER API REFERENCE Application Application V1 API
  slug: open-esper-application-v1-api
- collection_type: open
  name: ESPER API REFERENCE Application Commands API
  slug: open-esper-commands-api
- collection_type: open
  name: ESPER API REFERENCE Application Commands V2 API
  slug: open-esper-commands-v2-api
- collection_type: open
  name: ESPER API REFERENCE Application Content API
  slug: open-esper-content-api
- collection_type: open
  name: ESPER API REFERENCE Application Device API
  slug: open-esper-device-api
- collection_type: open
  name: ESPER API REFERENCE Application Device Group API
  slug: open-esper-device-group-api
- collection_type: open
  name: ESPER API REFERENCE Application Enterprise API
  slug: open-esper-enterprise-api
- collection_type: open
  name: ESPER API REFERENCE Application Enterprise Policy API
  slug: open-esper-enterprise-policy-api
- collection_type: open
  name: ESPER API REFERENCE Application Geofence API
  slug: open-esper-geofence-api
- collection_type: open
  name: ESPER API REFERENCE Application Group Commands API
  slug: open-esper-group-commands-api
- collection_type: open
  name: ESPER API REFERENCE Application Subscription API
  slug: open-esper-subscription-api
- collection_type: open
  name: ESPER API REFERENCE Application Token API
  slug: open-esper-token-api
common:
- group: agent
  href: https://artifacts.apis.io/esper/agentic-access/esper-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/esper-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/esper/finops/esper-finops.yml
  title: ''
  type: FinOps
  url: finops/esper-finops.yml
- group: design
  href: https://artifacts.apis.io/esper/rules/esper-rules.yml
  title: ''
  type: Spectral
  url: rules/esper-rules.yml
- group: design
  href: https://artifacts.apis.io/esper/json-ld/esper-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/esper-context.jsonld
- group: design
  href: https://artifacts.apis.io/esper/vocabulary/esper-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/esper-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/esper/lifecycle/esper-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/esper-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/esper/a2a/esper-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/esper-a2a.yml
- group: agent
  href: https://artifacts.apis.io/esper/well-known/esper-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/esper-well-known.yml
- group: other
  href: https://artifacts.apis.io/esper/hosts/esper-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esper-hosts.yml
- group: build
  href: https://artifacts.apis.io/esper/integrations/esper-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/esper-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/esper/vendors/esper-vendors.yml
  title: ''
  type: Vendors
  url: vendors/esper-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.esper.io/security
- group: commercial
  href: https://artifacts.apis.io/esper/plans/esper-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/esper-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.esper.io/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/esper/capabilities/esper-capability-edges.yml
  title: Esper Business Capability Map
  type: CapabilityMap
  url: capabilities/esper-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/esper/skills/esper-deploy-app-to-group.md
  title: ''
  type: AgentSkill
  url: skills/esper-deploy-app-to-group.md
- group: agent
  href: https://artifacts.apis.io/esper/mcp/esper-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/esper-mcp.yml
- group: other
  href: https://artifacts.apis.io/esper/overlays/esper-manage-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/esper-manage-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/esper/security/esper-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/esper-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.esper.io/
- group: auth
  href: https://artifacts.apis.io/esper/security/esper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://esper.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.esper.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.esper.io/hc/en-us/categories/11385054747153-Developer-Documentation
- group: docs
  title: ''
  type: APIReference
  url: https://api.esper.io/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://help.esper.io/hc/en-us/articles/14199291792145-Getting-Started-with-APIs
- group: operate
  title: ''
  type: Support
  url: https://help.esper.io/
- group: company
  title: ''
  type: Blog
  url: https://www.esper.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/esper-io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.esper.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://esper.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://esper.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.esper.io/privacy-policy
- group: build
  href: https://artifacts.apis.io/esper/cli/esper-cli.yml
  title: ''
  type: CLI
  url: cli/esper-cli.yml
- group: agent
  href: https://artifacts.apis.io/esper/llms/esper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/esper-llms.txt
- group: commercial
  href: https://artifacts.apis.io/esper/terms/esper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/esper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/esper/privacy/esper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/esper-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/esper/compliance/esper-compliance.yml
  title: ''
  type: Attestations
  url: compliance/esper-compliance.yml
- group: other
  href: https://artifacts.apis.io/esper/eligibility/esper-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/esper-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/esper/data-license/esper-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/esper-data-license.yml
created: '2026-07-17'
description: 'Esper is the DevOps platform for connected devices, providing cloud-based Android (and edge) device management, application deployment, and remote orchestration for dedicated-device fleets. The Esper Manage REST API lets developers programmatically provision, monitor, and control Android-based dedicated devices running the Esper agent: manage devices and device groups, upload and roll out applications and versions, run device and group commands, configure compliance and enterprise policies, set up geofences, manage content, and subscribe to device events via webhooks. APIs are authenticated with a Bearer API key and served per-tenant on a dedicated Esper Cloud environment, with an official Python SDK (esperclient) and CLI.'
finops:
- has_sources: true
  method: derived
  name: Esper Finops
  primary_unit: device
  service_category: ''
  slug: esper-finops
  template: false
image: https://avatars.githubusercontent.com/u/49017159?v=4
json_schemas:
- name: apps_management_AppInfo
  property_count: 22
  slug: esper-apps-management-app-info
- name: apps_management_AppleAppStoreApp
  property_count: 8
  slug: esper-apps-management-apple-app-store-app
- name: apps_management_ArtifactMutationResponse
  property_count: 6
  slug: esper-apps-management-artifact-mutation-response
- name: apps_management_EsperAppVersionResponse
  property_count: 20
  slug: esper-apps-management-esper-app-version-response
- name: apps_management_ItunesAppInfoV2
  property_count: 17
  slug: esper-apps-management-itunes-app-info-v2
- name: apps_management_OEMConfigSchema
  property_count: 12
  slug: esper-apps-management-oemconfig-schema
- name: apps_management_ProvisioningProfileUploadRequest
  property_count: 1
  slug: esper-apps-management-provisioning-profile-upload-request
- name: apps_management_ProvisioningProfileUploadResponse
  property_count: 12
  slug: esper-apps-management-provisioning-profile-upload-response
- name: apps_management_ProvisioningProfileVersionWithDownloadResponse
  property_count: 19
  slug: esper-apps-management-provisioning-profile-version-with-download-response
- name: apps_management_ProvisioningProfileWithDownloadResponse
  property_count: 13
  slug: esper-apps-management-provisioning-profile-with-download-response
- name: apps_management_SetPreferredRegionRequest
  property_count: 1
  slug: esper-apps-management-set-preferred-region-request
- name: apps_management_SetPreferredRegionsRequest
  property_count: 1
  slug: esper-apps-management-set-preferred-regions-request
- name: apps_management_TenantAppResponse
  property_count: 8
  slug: esper-apps-management-tenant-app-response
- name: apps_management_TenantAppUploadResponse
  property_count: 10
  slug: esper-apps-management-tenant-app-upload-response
- name: apps_management_TenantAppVersionDetailResponse
  property_count: 34
  slug: esper-apps-management-tenant-app-version-detail-response
- name: apps_management_TenantAppVersionResponse
  property_count: 21
  slug: esper-apps-management-tenant-app-version-response
- name: apps_management_TenantEsperAppsItem
  property_count: 11
  slug: esper-apps-management-tenant-esper-apps-item
- name: apps_management_TenantPreferredRegions
  property_count: 6
  slug: esper-apps-management-tenant-preferred-regions
- name: apps_management_VPPLicense
  property_count: 6
  slug: esper-apps-management-vpplicense
- name: apps_management_WebclipCreateRequest
  property_count: 8
  slug: esper-apps-management-webclip-create-request
- name: apps_management_Webclip
  property_count: 13
  slug: esper-apps-management-webclip
- name: apps_management_WindowsExeConfigRequest
  property_count: 3
  slug: esper-apps-management-windows-exe-config-request
- name: blueprints_BackgroundScriptCreate
  property_count: 7
  slug: esper-blueprints-background-script-create
- name: blueprints_BackgroundScriptDetailRead
  property_count: 12
  slug: esper-blueprints-background-script-detail-read
- name: blueprints_BackgroundScriptRead
  property_count: 11
  slug: esper-blueprints-background-script-read
- name: blueprints_BlueprintV2Put
  property_count: 13
  slug: esper-blueprints-blueprint-v2-put
- name: blueprints_BlueprintV2
  property_count: 13
  slug: esper-blueprints-blueprint-v2
- name: blueprints_CustomActionCreate
  property_count: 7
  slug: esper-blueprints-custom-action-create
- name: blueprints_CustomActionRead
  property_count: 12
  slug: esper-blueprints-custom-action-read
- name: blueprints_CustomActionUpdate
  property_count: 7
  slug: esper-blueprints-custom-action-update
- name: blueprints_platformScript
  property_count: 3
  slug: esper-blueprints-platform-script
- name: commands_CommandInbox
  property_count: 7
  slug: esper-commands-command-inbox
- name: commands_CommandRequest_POST
  property_count: 9
  slug: esper-commands-command-request-post
- name: commands_CommandRequest
  property_count: 12
  slug: esper-commands-command-request
- name: commands_CommandRequestStats
  property_count: 2
  slug: esper-commands-command-request-stats
- name: commands_CommandStatus_PUT
  property_count: 2
  slug: esper-commands-command-status-put
- name: commands_CommandStatus
  property_count: 8
  slug: esper-commands-command-status
- name: device_AndroidDevice
  property_count: 33
  slug: esper-device-android-device
- name: device_AndroidDeviceV2
  property_count: 38
  slug: esper-device-android-device-v2
- name: device_AppleDevice
  property_count: 36
  slug: esper-device-apple-device
- name: device_AppleDeviceV2
  property_count: 40
  slug: esper-device-apple-device-v2
- name: device_DeviceAppsResponse
  property_count: 10
  slug: esper-device-device-apps-response
- name: device_DeviceLastSeen
  property_count: 4
  slug: esper-device-device-last-seen
- name: device_DeviceOperationWithStats
  property_count: 8
  slug: esper-device-device-operation-with-stats
- name: device_DevicesListResponse
  property_count: 1
  slug: esper-device-devices-list-response
- name: device_EsperDeviceHeartbeat
  property_count: 3
  slug: esper-device-esper-device-heartbeat
- name: device_GoogleAccount
  property_count: 9
  slug: esper-device-google-account
- name: device_GoogleAccountUpdateRequestBody
  property_count: 2
  slug: esper-device-google-account-update-request-body
- name: device_GoogleAccountUpdateResponseBody
  property_count: 2
  slug: esper-device-google-account-update-response-body
- name: device_GoogleEMMDevicePolicyRequest
  property_count: 1
  slug: esper-device-google-emmdevice-policy-request
- name: device_GoogleEMMDevice
  property_count: 3
  slug: esper-device-google-emmdevice
- name: device_LinuxDeviceV2
  property_count: 31
  slug: esper-device-linux-device-v2
- name: device_onboarding_DEPSyncRequestForGetResponse
  property_count: 7
  slug: esper-device-onboarding-depsync-request-for-get-response
- name: device_onboarding_DEPSyncRequest
  property_count: 5
  slug: esper-device-onboarding-depsync-request
- name: device_onboarding_SeamlessRequestBody
  property_count: 5
  slug: esper-device-onboarding-seamless-request-body
- name: device_onboarding_SeamlessRequest
  property_count: 8
  slug: esper-device-onboarding-seamless-request
- name: device_OperationWithStats
  property_count: 15
  slug: esper-device-operation-with-stats
- name: device_Operations_POST
  property_count: 6
  slug: esper-device-operations-post
- name: device_RemoteViewerSessionsListForTenantResponse
  property_count: 13
  slug: esper-device-remote-viewer-sessions-list-for-tenant-response
- name: device_WindowsDeviceV2
  property_count: 32
  slug: esper-device-windows-device-v2
- name: drift_BlueprintDriftDeviceSettingsResponse
  property_count: 2
  slug: esper-drift-blueprint-drift-device-settings-response
- name: drift_BlueprintDriftStatusResponse
  property_count: 1
  slug: esper-drift-blueprint-drift-status-response
- name: drift_BlueprintDriftSummaryResponse
  property_count: 6
  slug: esper-drift-blueprint-drift-summary-response
- name: drift_ConvergeCommand
  property_count: 5
  slug: esper-drift-converge-command
- name: drift_Converge_POST
  property_count: 4
  slug: esper-drift-converge-post
- name: drift_Converge
  property_count: 11
  slug: esper-drift-converge
- name: esper_cloud_api_AlarmHistory
  property_count: 6
  slug: esper-esper-cloud-api-alarm-history
- name: esper_cloud_api_AlarmRule
  property_count: 18
  slug: esper-esper-cloud-api-alarm-rule
- name: esper_cloud_api_AlertChannelsV1
  property_count: 8
  slug: esper-esper-cloud-api-alert-channels-v1
- name: esper_cloud_api_AppInstall
  property_count: 9
  slug: esper-esper-cloud-api-app-install
- name: esper_cloud_api_AppVersionDelete
  property_count: 2
  slug: esper-esper-cloud-api-app-version-delete
- name: Application Version
  property_count: 21
  slug: esper-esper-cloud-api-app-version
- name: Application Version V1
  property_count: 17
  slug: esper-esper-cloud-api-app-version-v1
- name: esper_cloud_api_Application
  property_count: 13
  slug: esper-esper-cloud-api-application
- name: esper_cloud_api_ApplicationV1
  property_count: 6
  slug: esper-esper-cloud-api-application-v1
- name: esper_cloud_api_ApplyTileIcon
  property_count: 5
  slug: esper-esper-cloud-api-apply-tile-icon
- name: Blueprint
  property_count: 19
  slug: esper-esper-cloud-api-blueprint-revision
- name: Blueprint
  property_count: 8
  slug: esper-esper-cloud-api-blueprint
- name: esper_cloud_api_Content
  property_count: 16
  slug: esper-esper-cloud-api-content
- name: CustomConnectionRequest
  property_count: 3
  slug: esper-esper-cloud-api-custom-connection-request
- name: CustomConnectionResponse
  property_count: 10
  slug: esper-esper-cloud-api-custom-connection-response
- name: CustomConnectionsListResponse
  property_count: 2
  slug: esper-esper-cloud-api-custom-connections-list-response
- name: esper_cloud_api_DeviceApp
  property_count: 17
  slug: esper-esper-cloud-api-device-app
- name: esper_cloud_api_DeviceGroupPartialUpdate
  property_count: 9
  slug: esper-esper-cloud-api-device-group-partial-update
- name: esper_cloud_api_DeviceGroup
  property_count: 10
  slug: esper-esper-cloud-api-device-group
- name: esper_cloud_api_DeviceGroupUpdate
  property_count: 9
  slug: esper-esper-cloud-api-device-group-update
- name: esper_cloud_api_DeviceInfo
  property_count: 39
  slug: esper-esper-cloud-api-device-info
- name: esper_cloud_api_DeviceLocations
  property_count: 11
  slug: esper-esper-cloud-api-device-locations
- name: esper_cloud_api_DeviceStatusReport
  property_count: 12
  slug: esper-esper-cloud-api-device-status-report
- name: esper_cloud_api_DeviceStatus
  property_count: 5
  slug: esper-esper-cloud-api-device-status
- name: esper_cloud_api_DeviceSubGroup
  property_count: 1
  slug: esper-esper-cloud-api-device-sub-group
- name: esper_cloud_api_DeviceTiles
  property_count: 23
  slug: esper-esper-cloud-api-device-tiles
- name: DirectoryRecordCreate
  property_count: 4
  slug: esper-esper-cloud-api-directory-record-create
- name: DirectoryRecord
  property_count: 10
  slug: esper-esper-cloud-api-directory-record
- name: DirectoryRecordUpdate
  property_count: 4
  slug: esper-esper-cloud-api-directory-record-update
- name: esper_cloud_api_EnterprisePolicyPartialUpdate
  property_count: 11
  slug: esper-esper-cloud-api-enterprise-policy-partial-update
- name: esper_cloud_api_EnterprisePolicy
  property_count: 11
  slug: esper-esper-cloud-api-enterprise-policy
- name: esper_cloud_api_EnterpriseUpdateV1
  property_count: 10
  slug: esper-esper-cloud-api-enterprise-update-v1
- name: esper_cloud_api_EnterpriseV1
  property_count: 14
  slug: esper-esper-cloud-api-enterprise-v1
- name: esper_cloud_api_EventFeed
  property_count: 7
  slug: esper-esper-cloud-api-event-feed
- name: esper_cloud_api_GeofenceCreate
  property_count: 8
  slug: esper-esper-cloud-api-geofence-create
- name: esper_cloud_api_Geofence
  property_count: 13
  slug: esper-esper-cloud-api-geofence
- name: esper_cloud_api_GeofenceUpdate
  property_count: 7
  slug: esper-esper-cloud-api-geofence-update
- name: esper_cloud_api_GoogleEnterprise
  property_count: 12
  slug: esper-esper-cloud-api-google-enterprise
- name: esper_cloud_api_GoogleProductInstall
  property_count: 12
  slug: esper-esper-cloud-api-google-product-install
- name: esper_cloud_api_GoogleProduct
  property_count: 11
  slug: esper-esper-cloud-api-google-product
- name: esper_cloud_api_GroupReport
  property_count: 8
  slug: esper-esper-cloud-api-group-report
- name: esper_cloud_api_GroupThumbnail
  property_count: 4
  slug: esper-esper-cloud-api-group-thumbnail
- name: esper_cloud_api_InstallDevices
  property_count: 4
  slug: esper-esper-cloud-api-install-devices
- name: esper_cloud_api_PatchGoogleProduct
  property_count: 10
  slug: esper-esper-cloud-api-patch-google-product
- name: PersonalAccessTokenCreateResponse
  property_count: 8
  slug: esper-esper-cloud-api-personal-access-token-create-response
- name: PersonalAccessTokenGetResponse
  property_count: 2
  slug: esper-esper-cloud-api-personal-access-token-get-response
- name: PersonalAccessTokenUpdateResponse
  property_count: 10
  slug: esper-esper-cloud-api-personal-access-token-update-response
- name: esper_cloud_api_RoleResponse
  property_count: 4
  slug: esper-esper-cloud-api-role-response
- name: esper_cloud_api_Role
  property_count: 2
  slug: esper-esper-cloud-api-role
- name: esper_cloud_api_ScopeResponse
  property_count: 4
  slug: esper-esper-cloud-api-scope-response
- name: esper_cloud_api_StatusMetrics
  property_count: 11
  slug: esper-esper-cloud-api-status-metrics
- name: esper_cloud_api_StatusMetricsV2
  property_count: 10
  slug: esper-esper-cloud-api-status-metrics-v2
- name: esper_cloud_api_Subscription
  property_count: 5
  slug: esper-esper-cloud-api-subscription
- name: TenantUserInviteResponse
  property_count: 10
  slug: esper-esper-cloud-api-tenant-user-invite-create-response
- name: TenantUserInviteResponse
  property_count: 9
  slug: esper-esper-cloud-api-tenant-user-invite-response
- name: esper_cloud_api_TileIcon
  property_count: 7
  slug: esper-esper-cloud-api-tile-icon
- name: esper_cloud_api_TokenInfoV1
  property_count: 10
  slug: esper-esper-cloud-api-token-info-v1
- name: esper_cloud_api_TokenRenewV0
  property_count: 9
  slug: esper-esper-cloud-api-token-renew-v0
- name: esper_cloud_api_UpdateAlarmRule
  property_count: 18
  slug: esper-esper-cloud-api-update-alarm-rule
- name: esper_cloud_api_UpdateAlertChannelsV1
  property_count: 7
  slug: esper-esper-cloud-api-update-alert-channels-v1
- name: esper_cloud_api_UpdateDifferentUserRequest
  property_count: 5
  slug: esper-esper-cloud-api-update-different-user-request
- name: UserCreate
  property_count: 7
  slug: esper-esper-cloud-api-user-create
- name: User
  property_count: 14
  slug: esper-esper-cloud-api-user-list
- name: UserInfo
  property_count: 15
  slug: esper-esper-cloud-api-user
- name: UserUpdation
  property_count: 7
  slug: esper-esper-cloud-api-user-update
- name: UsersListResponse
  property_count: 8
  slug: esper-esper-cloud-api-users-list-response
- name: esper_cloud_api_V0CommandRequest
  property_count: 12
  slug: esper-esper-cloud-api-v0-command-request
- name: esper_cloud_api_V0CommandStatus
  property_count: 11
  slug: esper-esper-cloud-api-v0-command-status
- name: esper_cloud_api_V0CommandStatus1
  property_count: 8
  slug: esper-esper-cloud-api-v0-command-status1
- name: esper_cloud_api_Wallpaper
  property_count: 8
  slug: esper-esper-cloud-api-wallpaper
- name: foundation_Build_V1
  property_count: 36
  slug: esper-foundation-build-v1
- name: foundation_Device_Model_PUT_Request_V1
  property_count: 3
  slug: esper-foundation-device-model-put-request-v1
- name: foundation_Device_Model_V1
  property_count: 14
  slug: esper-foundation-device-model-v1
- name: foundation_Foundry_Build_PUT_Request_V1
  property_count: 2
  slug: esper-foundation-foundry-build-put-request-v1
- name: foundation_Foundry_Event_V1
  property_count: 9
  slug: esper-foundation-foundry-event-v1
- name: geofence_BlueprintUsageItem
  property_count: 3
  slug: esper-geofence-blueprint-usage-item
- name: geofence_DeviceListingItem
  property_count: 8
  slug: esper-geofence-device-listing-item
- name: geofence_DeviceSummaryResponse
  property_count: 4
  slug: esper-geofence-device-summary-response
- name: geofence_GeofenceListResponse
  property_count: 9
  slug: esper-geofence-geofence-list-response
- name: geofence_GeofenceRequest
  property_count: 4
  slug: esper-geofence-geofence-request
- name: geofence_GeofenceResponse
  property_count: 7
  slug: esper-geofence-geofence-response
- name: pipelines_AndroidCommandRequest
  property_count: 0
  slug: esper-pipelines-android-command-request
- name: pipelines_CommandRequest_PUT
  property_count: 1
  slug: esper-pipelines-command-request-put
- name: pipelines_CommandResponse
  property_count: 12
  slug: esper-pipelines-command-response
- name: pipelines_Device
  property_count: 12
  slug: esper-pipelines-device
- name: pipelines_Health
  property_count: 3
  slug: esper-pipelines-health
- name: pipelines_OperationList_POST
  property_count: 3
  slug: esper-pipelines-operation-list-post
- name: pipelines_OperationList
  property_count: 9
  slug: esper-pipelines-operation-list
- name: pipelines_Operation_POST
  property_count: 2
  slug: esper-pipelines-operation-post
- name: pipelines_Operation
  property_count: 9
  slug: esper-pipelines-operation
- name: pipelines_Pipeline_POST
  property_count: 5
  slug: esper-pipelines-pipeline-post
- name: pipelines_Pipeline_PUT
  property_count: 5
  slug: esper-pipelines-pipeline-put
- name: pipelines_PipelineRun_POST
  property_count: 0
  slug: esper-pipelines-pipeline-run-post
- name: pipelines_PipelineRun_PUT
  property_count: 1
  slug: esper-pipelines-pipeline-run-put
- name: pipelines_PipelineRun
  property_count: 13
  slug: esper-pipelines-pipeline-run
- name: pipelines_Pipeline
  property_count: 14
  slug: esper-pipelines-pipeline
- name: pipelines_Stage_POST
  property_count: 3
  slug: esper-pipelines-stage-post
- name: pipelines_Stage_PUT
  property_count: 3
  slug: esper-pipelines-stage-put
- name: pipelines_StageRunOperation
  property_count: 7
  slug: esper-pipelines-stage-run-operation
- name: pipelines_StageRun
  property_count: 13
  slug: esper-pipelines-stage-run
- name: pipelines_Stage
  property_count: 10
  slug: esper-pipelines-stage
- name: pipelines_StageTargetList_POST
  property_count: 1
  slug: esper-pipelines-stage-target-list-post
- name: pipelines_TargetListDeviceGroup
  property_count: 7
  slug: esper-pipelines-target-list-device-group
- name: pipelines_TargetListDeviceGroups_POST
  property_count: 1
  slug: esper-pipelines-target-list-device-groups-post
- name: pipelines_TargetList_POST
  property_count: 2
  slug: esper-pipelines-target-list-post
- name: pipelines_TargetList
  property_count: 8
  slug: esper-pipelines-target-list
- name: pipelines_Target_POST
  property_count: 4
  slug: esper-pipelines-target-post
- name: pipelines_Target_PUT
  property_count: 2
  slug: esper-pipelines-target-put
- name: pipelines_TargetRun_POST
  property_count: 3
  slug: esper-pipelines-target-run-post
- name: pipelines_TargetRun_PUT
  property_count: 2
  slug: esper-pipelines-target-run-put
- name: pipelines_TargetRun
  property_count: 16
  slug: esper-pipelines-target-run
- name: pipelines_Target
  property_count: 10
  slug: esper-pipelines-target
- name: reports_GetReportResponsePreview
  property_count: 1
  slug: esper-reports-get-report-response-preview
- name: reports_Report
  property_count: 5
  slug: esper-reports-report
- name: tenant_APNSCertInfo
  property_count: 8
  slug: esper-tenant-apnscert-info
- name: tenant_APNSCert_PUT
  property_count: 2
  slug: esper-tenant-apnscert-put
- name: tenant_BeginGoogleEMMEnrollmentRequest
  property_count: 1
  slug: esper-tenant-begin-google-emmenrollment-request
- name: tenant_BeginGoogleEMMEnrollmentResponse
  property_count: 2
  slug: esper-tenant-begin-google-emmenrollment-response
- name: tenant_CreateWebTokenRequest
  property_count: 2
  slug: esper-tenant-create-web-token-request
- name: tenant_CreateWebTokenResponse
  property_count: 1
  slug: esper-tenant-create-web-token-response
- name: tenant_DEP_Token_GET
  property_count: 8
  slug: esper-tenant-dep-token-get
- name: tenant_DEP_Token_POST
  property_count: 0
  slug: esper-tenant-dep-token-post
- name: tenant_DEPProfileCreateRequest
  property_count: 2
  slug: esper-tenant-depprofile-create-request
- name: tenant_DEPProfile
  property_count: 8
  slug: esper-tenant-depprofile
- name: tenant_GoogleEnterpriseDetails
  property_count: 11
  slug: esper-tenant-google-enterprise-details
- name: tenant_GoogleServiceAccountDetails
  property_count: 11
  slug: esper-tenant-google-service-account-details
- name: tenant_VPPToken
  property_count: 8
  slug: esper-tenant-vpptoken
jsonld:
- class_count: 120
  name: Esper Context
  property_count: 301
  slug: esper-context
layout: provider
modified: '2026-10-06'
name: Esper
nav: Providers
network: true
overview: 'Esper publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 74 APIs, including apps_management_App List API, apps_management_Apple App Store API, apps_management_Esper Apps API, and 71 more. Tagged areas include Device Management, Mobile Device Management, Android, DevOps, and IoT.


  The Esper catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Esper''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Esper Plans Pricing
  plan_count: 4
  slug: esper-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Esper API Rules
  rule_count: 70
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 24
  slug: esper-rules
score:
  band: exemplar
  composite: 69.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 66.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.06
  coverage:
    artifact_dirs: 45
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 35.6
    contract_quality: 80.7
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 69.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 74
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/esper/esper-2026-07-25T213623.png
security:
- kind: authentication
  name: Esper Authentication
  slug: esper-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Esper Domain Security
  slug: esper-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Esper Trust Center
  slug: esper-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
skill_count: 4
skills:
- name: upload-an-app-and-deploy-it-to-a-device-group
  slug: esper-deploy-app-to-group
  url: https://artifacts.apis.io/esper/skills/esper-deploy-app-to-group.md
- name: manage-device-groups
  slug: esper-manage-device-groups
  url: https://artifacts.apis.io/esper/skills/esper-manage-device-groups.md
- name: find-a-device-and-run-a-command-on-it
  slug: esper-provision-and-command-device
  url: https://artifacts.apis.io/esper/skills/esper-provision-and-command-device.md
- name: subscribe-to-device-events
  slug: esper-subscribe-device-events
  url: https://artifacts.apis.io/esper/skills/esper-subscribe-device-events.md
slug: esper
tags:
- Device Management
- Mobile Device Management
- Android
- DevOps
- IoT
- Fleet Management
- Enterprise Mobility
- Edge Computing
- Kiosk
website: https://esper.io
---
