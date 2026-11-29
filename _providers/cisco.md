---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 659
  human_in_the_loop: 122
  name: Cisco Agentic Access
  operation_count: 1243
  slug: cisco-agentic-access
  summary_line: 1243 operations · 659 acting · 122 human-in-the-loop
api_count: 1
apis:
- description: RESTful API for managing Cisco Meraki cloud-managed networking devices including wireless access points, switches, security appliances, and cameras. Supports network configuration, monitoring, and aut
  name: Cisco Meraki Dashboard API
  slug: meraki-api
- description: REST API for Webex collaboration platform enabling messaging, meeting management, device control, and administration. Supports bots, integrations, and embedded apps for extending Webex functionality.
  name: Cisco Webex API
  slug: webex-api
- description: 'REST API for Cisco Catalyst Center (formerly DNA Center), providing intent-based networking capabilities including network design, provisioning, assurance, and policy management for enterprise campus '
  name: Cisco Catalyst Center API
  slug: catalyst-center-api
- description: REST API for Cisco Application Centric Infrastructure (ACI) providing programmable access to data center network fabric configuration, policy management, and monitoring through the APIC controller.
  name: Cisco ACI API
  slug: aci-api
- description: REST API for Cisco Identity Services Engine (ISE) enabling network access policy management, guest services, BYOD onboarding, and security group administration for zero-trust network access.
  name: Cisco ISE API
  slug: ise-api
- description: REST API for Cisco Intersight cloud operations platform providing infrastructure management, workload optimization, and lifecycle automation for Cisco UCS, HyperFlex, and third-party infrastructure.
  name: Cisco Intersight API
  slug: intersight-api
- description: REST API for Cisco SD-WAN (formerly Viptela) providing programmatic access to WAN edge device management, policy configuration, monitoring, and analytics through the vManage controller.
  name: Cisco SD-WAN API
  slug: sdwan-api
- description: REST API for Cisco ThousandEyes digital experience monitoring platform, providing access to network, application, and internet visibility data for monitoring end-to-end digital experiences.
  name: Cisco ThousandEyes API
  slug: thousandeyes-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Messages API from Cisco — 1 operation(s) for messages.
  name: Cisco Messages API
  slug: cisco-messages-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: APIs for retrieving AI Receptionist sessions and conversational transcripts. Restricted to organization Full Administrators (CI role `id_full_admin`).
  name: Cisco AI Receptionist API
  slug: cisco-ai-receptionist-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: APIs for managing AI Receptionists in Webex Calling.
  name: Cisco AI Receptionist for Webex Calling API
  slug: cisco-ai-receptionist-for-webex-calling-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Beta Call Settings For Me With Userhub Phase1 API from Cisco — 9 operation(s) for beta call settings for me with userhub phase1.
  name: Cisco Beta Call Settings For Me With Userhub Phase1 API
  slug: cisco-beta-call-settings-for-me-with-userhub-phase1-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Beta Device Call Settings With Dynamic Device Settings API from Cisco — 1 operation(s) for beta device call settings with dynamic device settings.
  name: Cisco Beta Device Call Settings With Dynamic Device Settings API
  slug: cisco-beta-device-call-settings-with-dynamic-device-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Beta Settings Features For Barge-In API from Cisco — 1 operation(s) for beta settings features for barge-in.
  name: Cisco Beta Settings Features For Barge-In API
  slug: cisco-beta-settings-features-for-barge-in-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Controls API from Cisco — 73 operation(s) for call controls.
  name: Cisco Call Controls API
  slug: cisco-call-controls-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Controls Members API from Cisco — 1 operation(s) for call controls members.
  name: Cisco Call Controls Members API
  slug: cisco-call-controls-members-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Controls Members Me API from Cisco — 1 operation(s) for call controls members me.
  name: Cisco Call Controls Members Me API
  slug: cisco-call-controls-members-me-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Queue Settings with Playlist Settings API from Cisco — 1 operation(s) for call queue settings with playlist settings.
  name: Cisco Call Queue Settings with Playlist Settings API
  slug: cisco-call-queue-settings-with-playlist-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Routing API from Cisco — 29 operation(s) for call routing.
  name: Cisco Call Routing API
  slug: cisco-call-routing-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Settings Configurable Storage Region API from Cisco — 3 operation(s) for call settings configurable storage region.
  name: Cisco Call Settings Configurable Storage Region API
  slug: cisco-call-settings-configurable-storage-region-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Settings For Me API from Cisco — 45 operation(s) for call settings for me.
  name: Cisco Call Settings For Me API
  slug: cisco-call-settings-for-me-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Settings For Me Phase 4 API from Cisco — 6 operation(s) for call settings for me phase 4.
  name: Cisco Call Settings For Me Phase 4 API
  slug: cisco-call-settings-for-me-phase-4-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Settings For Me Phase 5 API from Cisco — 5 operation(s) for call settings for me phase 5.
  name: Cisco Call Settings For Me Phase 5 API
  slug: cisco-call-settings-for-me-phase-5-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Settings For Me With UserHub Phase2 API from Cisco — 18 operation(s) for call settings for me with userhub phase2.
  name: Cisco Call Settings For Me With UserHub Phase2 API
  slug: cisco-call-settings-for-me-with-userhub-phase2-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Call Settings For Me With UserHub Phase3 API from Cisco — 8 operation(s) for call settings for me with userhub phase3.
  name: Cisco Call Settings For Me With UserHub Phase3 API
  slug: cisco-call-settings-for-me-with-userhub-phase3-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Caller Reputation Provider API from Cisco — 4 operation(s) for caller reputation provider.
  name: Cisco Caller Reputation Provider API
  slug: cisco-caller-reputation-provider-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: Webex Calling call and media-quality metrics.
  name: Cisco Calling Metrics API
  slug: cisco-calling-metrics-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Calling Service Settings API from Cisco — 6 operation(s) for calling service settings.
  name: Cisco Calling Service Settings API
  slug: cisco-calling-service-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Client Call Settings API from Cisco — 1 operation(s) for client call settings.
  name: Cisco Client Call Settings API
  slug: cisco-client-call-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Conference Controls API from Cisco — 30 operation(s) for conference controls.
  name: Cisco Conference Controls API
  slug: cisco-conference-controls-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Converged Recordings API from Cisco — 8 operation(s) for converged recordings.
  name: Cisco Converged Recordings API
  slug: cisco-converged-recordings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The DECT Devices Settings API from Cisco — 15 operation(s) for dect devices settings.
  name: Cisco DECT Devices Settings API
  slug: cisco-dect-devices-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Device Call Settings API from Cisco — 33 operation(s) for device call settings.
  name: Cisco Device Call Settings API
  slug: cisco-device-call-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Device Call Settings With Device Dynamic Settings API from Cisco — 9 operation(s) for device call settings with device dynamic settings.
  name: Cisco Device Call Settings With Device Dynamic Settings API
  slug: cisco-device-call-settings-with-device-dynamic-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Devices API from Cisco — 3 operation(s) for devices.
  name: Cisco Devices API
  slug: cisco-devices-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Emergency Services Settings API from Cisco — 17 operation(s) for emergency services settings.
  name: Cisco Emergency Services Settings API
  slug: cisco-emergency-services-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: Operations related to external voicemail Message Waiting Indicator (MWI) status.
  name: Cisco External Voicemail API
  slug: cisco-external-voicemail-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Announcement Playlist API from Cisco — 3 operation(s) for features: announcement playlist.'
  name: 'Cisco Features: Announcement Playlist API'
  slug: cisco-features-announcement-playlist-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Announcement Repository API from Cisco — 14 operation(s) for features: announcement repository.'
  name: 'Cisco Features: Announcement Repository API'
  slug: cisco-features-announcement-repository-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Auto Attendant API from Cisco — 12 operation(s) for features: auto attendant.'
  name: 'Cisco Features:  Auto Attendant API'
  slug: cisco-features-auto-attendant-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Call Park API from Cisco — 8 operation(s) for features: call park.'
  name: 'Cisco Features:  Call Park API'
  slug: cisco-features-call-park-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Call Pickup API from Cisco — 3 operation(s) for features: call pickup.'
  name: 'Cisco Features:  Call Pickup API'
  slug: cisco-features-call-pickup-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Call Queue API from Cisco — 30 operation(s) for features: call queue.'
  name: 'Cisco Features:  Call Queue API'
  slug: cisco-features-call-queue-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: Webex Calling Call Recording settings, including organization- and location-level vendor configuration, terms of service, compliance announcements, and custom call recording announcements.
  name: 'Cisco Features: Call Recording API'
  slug: cisco-features-call-recording-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Customer Assist API from Cisco — 8 operation(s) for features: customer assist.'
  name: 'Cisco Features: Customer Assist API'
  slug: cisco-features-customer-assist-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Hot Desking Members API from Cisco — 2 operation(s) for features: hot desking members.'
  name: 'Cisco Features: Hot Desking Members API'
  slug: cisco-features-hot-desking-members-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Hot Desking Sign-in via Voice Portal API from Cisco — 2 operation(s) for features: hot desking sign-in via voice portal.'
  name: 'Cisco Features: Hot Desking Sign-in via Voice Portal API'
  slug: cisco-features-hot-desking-sign-in-via-voice-portal-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Hunt Group API from Cisco — 10 operation(s) for features: hunt group.'
  name: 'Cisco Features:  Hunt Group API'
  slug: cisco-features-hunt-group-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Operating Modes API from Cisco — 7 operation(s) for features: operating modes.'
  name: 'Cisco Features: Operating Modes API'
  slug: cisco-features-operating-modes-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Paging Group API from Cisco — 4 operation(s) for features: paging group.'
  name: 'Cisco Features:  Paging Group API'
  slug: cisco-features-paging-group-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Single Number Reach API from Cisco — 4 operation(s) for features: single number reach.'
  name: 'Cisco Features: Single Number Reach API'
  slug: cisco-features-single-number-reach-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Features: Virtual Extensions API from Cisco — 7 operation(s) for features: virtual extensions.'
  name: 'Cisco Features: Virtual Extensions API'
  slug: cisco-features-virtual-extensions-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Hot Desk API from Cisco — 2 operation(s) for hot desk.
  name: Cisco Hot Desk API
  slug: cisco-hot-desk-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Location Call Settings API from Cisco — 28 operation(s) for location call settings.
  name: Cisco Location Call Settings API
  slug: cisco-location-call-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Location Call Settings: Call Handling API from Cisco — 8 operation(s) for location call settings: call handling.'
  name: 'Cisco Location Call Settings: Call Handling API'
  slug: cisco-location-call-settings-call-handling-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Location Call Settings: Schedules API from Cisco — 4 operation(s) for location call settings: schedules.'
  name: 'Cisco Location Call Settings:  Schedules API'
  slug: cisco-location-call-settings-schedules-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Location Call Settings: Voicemail API from Cisco — 9 operation(s) for location call settings: voicemail.'
  name: 'Cisco Location Call Settings:  Voicemail API'
  slug: cisco-location-call-settings-voicemail-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Locations API from Cisco — 4 operation(s) for locations.
  name: Cisco Locations API
  slug: cisco-locations-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Mode Management API from Cisco — 9 operation(s) for mode management.
  name: Cisco Mode Management API
  slug: cisco-mode-management-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Numbers API from Cisco — 8 operation(s) for numbers.
  name: Cisco Numbers API
  slug: cisco-numbers-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Partner Reports/Templates API from Cisco — 3 operation(s) for partner reports/templates.
  name: Cisco Partner Reports/Templates API
  slug: cisco-partner-reports-templates-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The People API from Cisco — 3 operation(s) for people.
  name: Cisco People API
  slug: cisco-people-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Person Call Settings API from Cisco — 1 operation(s) for person call settings.
  name: Cisco Person Call Settings API
  slug: cisco-person-call-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The PSTN API from Cisco — 8 operation(s) for pstn.
  name: Cisco PSTN API
  slug: cisco-pstn-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Recording Report API from Cisco — 4 operation(s) for recording report.
  name: Cisco Recording Report API
  slug: cisco-recording-report-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Reports API from Cisco — 2 operation(s) for reports.
  name: Cisco Reports API
  slug: cisco-reports-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: 'The Reports: Detailed Call History API from Cisco — 2 operation(s) for reports: detailed call history.'
  name: 'Cisco Reports: Detailed Call History API'
  slug: cisco-reports-detailed-call-history-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Telephony API from Cisco — 1 operation(s) for telephony.
  name: Cisco Telephony API
  slug: cisco-telephony-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The User Call Settings (1/2) API from Cisco — 26 operation(s) for user call settings (1/2).
  name: Cisco User Call Settings (1/2) API
  slug: cisco-user-call-settings-1-2-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: APIs for managing user call settings including music on hold, access codes, transfer numbers, digit patterns, and more.
  name: Cisco User Call Settings (2/2) API
  slug: cisco-user-call-settings-2-2-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The User Call Settings (3/3) API from Cisco — 11 operation(s) for user call settings (3/3).
  name: Cisco User Call Settings (3/3) API
  slug: cisco-user-call-settings-3-3-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The User Call Settings API from Cisco — 2 operation(s) for user call settings.
  name: Cisco User Call Settings API
  slug: cisco-user-call-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The User Call Settings Members API from Cisco — 6 operation(s) for user call settings members.
  name: Cisco User Call Settings Members API
  slug: cisco-user-call-settings-members-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The User Call Settings Members Me API from Cisco — 6 operation(s) for user call settings members me.
  name: Cisco User Call Settings Members Me API
  slug: cisco-user-call-settings-members-me-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: Webex Calling settings for a specific virtual line.
  name: Cisco Virtual Line Call Settings API
  slug: cisco-virtual-line-call-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: Operations for managing client registrations that enable organization-wide emission of Webex Calling webhook events that are not emitted by default.
  name: Cisco Webhook Interest Registrations API
  slug: cisco-webhook-interest-registrations-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Workspace Call Settings (1/2) API from Cisco — 9 operation(s) for workspace call settings (1/2).
  name: Cisco Workspace Call Settings (1/2) API
  slug: cisco-workspace-call-settings-1-2-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: Webex Calling settings for a specific workspace.
  name: Cisco Workspace Call Settings (2/2) API
  slug: cisco-workspace-call-settings-2-2-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Workspace Call Settings API from Cisco — 3 operation(s) for workspace call settings.
  name: Cisco Workspace Call Settings API
  slug: cisco-workspace-call-settings-api
- baseURL: https://api.meraki.com/api/v1
  baseurl_source: declared
  description: The Workspaces API from Cisco — 3 operation(s) for workspaces.
  name: Cisco Workspaces API
  slug: cisco-workspaces-api
arazzos:
- description: Drill from organization to network to devices to connected clients in a single audited pass.
  name: Cisco Meraki Network Inventory Snapshot
  slug: cisco-meraki-network-inventory-workflow
- description: Verify organization access, guard against a duplicate network name, create the network, and read it back.
  name: Cisco Meraki Provision an Organization Network
  slug: cisco-provision-meraki-network-workflow
artifact_total: 130
asyncapis:
- description: ''
  name: Cisco Webhooks
  slug: cisco-webhooks
collections:
- collection_type: postman
  name: Cisco Meraki Dashboard Clients API
  slug: postman-cisco-clients-api
- collection_type: postman
  name: Cisco Meraki Dashboard Clients Devices API
  slug: postman-cisco-devices-api
- collection_type: postman
  name: Cisco Meraki Dashboard Clients Networks API
  slug: postman-cisco-networks-api
- collection_type: postman
  name: Cisco Meraki Dashboard Clients Organizations API
  slug: postman-cisco-organizations-api
common:
- group: commercial
  href: https://artifacts.apis.io/cisco/finops/cisco-finops.yml
  title: ''
  type: FinOps
  url: finops/cisco-finops.yml
- group: operate
  href: https://artifacts.apis.io/cisco/rate-limits/cisco-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cisco/plans/cisco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cisco/rules/cisco-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco/rules/cisco-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco/rules/cisco-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco/json-ld/cisco-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cisco-context.jsonld
- group: design
  href: https://artifacts.apis.io/cisco/vocabulary/cisco-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cisco-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cisco/asyncapi/cisco-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cisco-webhooks.yml
- group: auth
  title: ''
  type: Security
  url: https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.cisco.com/meraki/api-v1/deprecation/
- group: build
  href: https://artifacts.apis.io/cisco/mcp/cisco-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cisco-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/cisco/hosts/cisco-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cisco-hosts.yml
- group: other
  href: https://artifacts.apis.io/cisco/vendors/cisco-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cisco-vendors.yml
- group: build
  href: https://artifacts.apis.io/cisco/packages/cisco-packages.yml
  title: ''
  type: SDKs
  url: packages/cisco-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.cisco.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cisco/overview
- group: design
  href: https://artifacts.apis.io/cisco/arazzo/cisco-meraki-network-inventory-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/cisco-meraki-network-inventory-workflow.yml
- group: design
  href: https://artifacts.apis.io/cisco/arazzo/cisco-provision-meraki-network-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/cisco-provision-meraki-network-workflow.yml
- group: agent
  href: https://artifacts.apis.io/cisco/agentic-access/_scaffold/cisco-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/_scaffold/cisco-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/cisco/packages/cisco-packages.yml
  title: ''
  type: Packages
  url: packages/cisco-packages.yml
- group: agent
  href: https://artifacts.apis.io/cisco/well-known/cisco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cisco-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cisco/well-known/cisco-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-security.txt
- group: agent
  href: https://artifacts.apis.io/cisco/mcp/cisco-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cisco-mcp.yml
- group: design
  href: https://artifacts.apis.io/cisco/conformance/cisco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-conformance.yml
- group: design
  href: https://artifacts.apis.io/cisco/lifecycle/cisco-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cisco/changelog/cisco-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cisco-changelog.yml
- group: design
  href: https://artifacts.apis.io/cisco/conventions/cisco-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-conventions.yml
- group: design
  href: https://artifacts.apis.io/cisco/components/cisco-components.yml
  title: ''
  type: Components
  url: components/cisco-components.yml
- group: auth
  href: https://artifacts.apis.io/cisco/security/cisco-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cisco-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco/security/cisco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cisco/authentication/cisco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cisco
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cisco.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cisco.com/learning/
- group: company
  title: ''
  type: Blog
  url: https://blogs.cisco.com/developer
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoDevNet
- group: operate
  title: ''
  type: Support
  url: https://developer.cisco.com/site/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/cloud-and-software.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: start
  title: ''
  type: Sandbox
  url: https://developer.cisco.com/site/sandbox/
- group: start
  href: https://artifacts.apis.io/cisco/sandbox/cisco-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cisco-sandbox.yml
- group: learn
  title: ''
  type: Training
  url: https://developer.cisco.com/certification/
- group: other
  title: ''
  type: X
  url: https://twitter.com/CiscoDevNet
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/cisco
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/acacia/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/agntcy/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/appdynamics/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/broadsoft/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/cisco-aci/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/cisco-catalyst-center/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/cisco-catalyst-sdwan/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/cisco-crosswork/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/cisco-hardware/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/cisco-ise/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/cisco-meraki/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/cisco-nexus/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/cisco-psirt/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/cisco-secure-client/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/cisco-secure-firewall/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/cisco-support-apis/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/cisco-umbrella/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/cisco-voice-portal/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/cisco-xdr/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/duo-security/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/epsagon/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/intersight/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/isovalent/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/kenna-security/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/splunk/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/thousandeyes/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/valtix/
- group: other
  title: ''
  type: Subsidiary
  url: https://apis.io/providers/webex/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/CiscoAandI/flowlint/blob/301e9ee861aa9f488c83e9cf0f5a55945404e2af/flowlint/rulesets/securex_ruleset.yaml
- group: other
  href: https://artifacts.apis.io/cisco/privacy/cisco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cisco-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/cisco/deprecation/cisco-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/cisco-deprecation-policy.yml
created: '2024-01-01'
description: Cisco provides a comprehensive suite of APIs across its networking, security, collaboration, and cloud infrastructure platforms. Through Cisco DevNet, developers can access REST APIs, SDKs, and developer tools for Meraki, Webex, Catalyst Center, ACI, ISE, Intersight, ThousandEyes, SD-WAN, and other Cisco products to automate network operations, build integrations, and extend platform capabilities.
examples:
- key_count: 7
  name: Cisco Meraki Api Device Example
  slug: cisco-meraki-api-device-example
- key_count: 6
  name: Cisco Meraki Api Network Example
  slug: cisco-meraki-api-network-example
- key_count: 3
  name: Cisco Meraki Api Organization Example
  slug: cisco-meraki-api-organization-example
features:
- 'Cisco (Networking + Security + Collaboration): hundreds of services across Networking + Security'
- 'Detailed pricing: see https://www.cisco.com/c/en/us/products/index.html'
- 'Service: Meraki Dashboard API'
- 'Service: Catalyst Center API'
- 'Service: DNA Center API'
- 'Service: Webex API'
- 'Service: Webex Calling'
- 'Service: Cisco Secure Endpoint API'
- 'Service: Umbrella API'
- 'Service: AppDynamics API'
- 'Service: ThousandEyes API'
- 'Service: Cisco Intersight API'
finops:
- has_sources: true
  method: generated
  name: Cisco Finops
  primary_unit: ''
  service_category: Networking + Security
  slug: cisco-finops
  template: false
image: /assets/icons/cisco.png
integrations:
- description: Network automation modules for Cisco platforms including IOS, NX-OS, ACI, and Meraki.
  name: Ansible
- description: Terraform providers for Cisco ACI, Intersight, Meraki, and other platforms for infrastructure as code.
  name: Terraform
- description: ITSM integration for automated incident management and change control with Cisco platforms.
  name: ServiceNow
- description: Security and network analytics integration for log aggregation and threat detection.
  name: Splunk
- description: Python SDKs and libraries for all major Cisco platforms including Meraki, Webex, and ACI.
  name: Python
json_schemas:
- name: GetV1MessagesY2Lzy29Zcgfyazovl3Vzl01Fu1Nbr0Uvmzizzwuyzjatowf
  property_count: 6
  slug: cisco-get-v1-messages-y2-lzy29-zcgfyazovl3-vzl01-fu1-nbr0-uvmzizzwuyzjatowf
- name: Device
  property_count: 7
  slug: cisco-meraki-api-device
- name: Network
  property_count: 6
  slug: cisco-meraki-api-network
- name: Organization
  property_count: 3
  slug: cisco-meraki-api-organization
jsonld:
- class_count: 4
  name: Cisco Context
  property_count: 14
  slug: cisco-context
layout: provider
mcp_servers:
- description: Remote MCP server at devnet.cisco.com.
  name: Cisco MCP Server
  slug: cisco-mcp-yml
modified: '2026-08-19'
name: Cisco
nav: Providers
network: true
overview: 'Cisco publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 80 APIs, including Messages API, AI Receptionist API, AI Receptionist for Webex Calling API, and 77 more. Tagged areas include Fortune 100, Collaboration, Enterprise, Networking, and Security.


  The Cisco catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Cisco''s developer surface includes changelog, authentication, developer portal, documentation, getting-started guide, engineering blog, support, and 70 more developer resources.'
plans:
- name: Cisco Plans Pricing
  plan_count: 3
  slug: cisco-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Cisco Rate Limits
  slug: cisco-rate-limits
rules:
- authorship: provider
  effective_rule_count: 22
  extends:
  - atomic_action_ruleset.yaml
  - workflow_ruleset.yaml
  name: Cisco — flowlint rules
  rule_count: 22
  severity_counts:
    error: 9
    hint: 2
    info: 2
    warn: 9
  slug: cisco-flowlint-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cisco — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cisco-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Cisco API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: cisco-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Cisco API Rules
  rule_count: 18
  severity_counts:
    error: 6
    hint: 0
    info: 2
    warn: 10
  slug: cisco-spectral-rules
scopes:
- name: Cisco Scopes
  scope_count: 0
  slug: cisco-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 64.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 60.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.85
  coverage:
    artifact_dirs: 46
    catalog_earned: 77.9
    catalog_earned_first_party: 18.0
    catalog_gap: 37.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.4
  facets:
    access_clarity: 27.7
    contract_governance: 86.4
    contract_quality: 61.3
    developer_ergonomics: 75.7
    discoverability: 75.0
    operational_transparency: 52.4
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 2.8
      derived: 2
      marker_coverage: 2.7
      total: 73
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/cisco/cisco-2026-07-25T205421.png
security:
- kind: authentication
  name: Cisco Authentication
  slug: cisco-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Cisco Domain Security
  slug: cisco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cisco Vulnerability Disclosure
  slug: cisco-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cisco
tags:
- Fortune 100
- Collaboration
- Enterprise
- Networking
- Security
- SD-WAN
use_cases:
- description: Automate network device configuration changes across thousands of devices using APIs and templates.
  name: Network Configuration Management
- description: Programmatically manage access control policies, security groups, and compliance enforcement.
  name: Security Policy Automation
- description: Build bots, integrations, and custom applications on the Webex platform for team collaboration.
  name: Collaboration Integration
- description: Manage hybrid cloud infrastructure with Intersight APIs for lifecycle management and workload optimization.
  name: Cloud Infrastructure Management
- description: Collect and analyze network telemetry data for performance monitoring and troubleshooting.
  name: Network Monitoring and Analytics
website: https://www.cisco.com/
---
