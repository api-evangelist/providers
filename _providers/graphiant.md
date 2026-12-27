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
    cli: three_quarters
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
    openapi_examples: verified
    operation_distinctiveness: mostly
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 308
  human_in_the_loop: 8
  name: Graphiant Agentic Access
  operation_count: 525
  slug: graphiant-agentic-access
  summary_line: 525 operations · 308 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Account API from Graphiant — 5 operation(s) for account.
  name: Graphiant Account API
  phrasing_intents:
  - id: postV1AccountMfaConfirmation
    intent: Confirm a pending MFA type change
    question: How do I confirm a change to my MFA type with a verification code?
  - id: deleteV1AccountMfa
    intent: Remove my MFA enrollment
    question: How do I remove multi-factor authentication from my account?
  - id: getV1AccountMfa
    intent: Get my MFA type and enrollment status
    question: Which MFA type is enrolled on my account?
  - id: putV1AccountMfa
    intent: Change my MFA type
    question: How do I change my MFA type to SMS or Google Authenticator?
  - id: patchV1AccountEmail
    intent: Change my account email
    question: How do I change the email address on my account?
  - id: patchV1AccountInfo
    intent: Update my profile information
    question: How do I change my time zone or name on my account?
  - id: patchV1AccountPassword
    intent: Change my account password
    question: How do I change my password with the old one?
  phrasing_ops: 7
  slug: graphiant-account-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Ack API from Graphiant — 1 operation(s) for ack.
  name: Graphiant Ack API
  phrasing_intents:
  - id: postV2AckCreateupdate
    intent: Acknowledge alerts
    question: How do I acknowledge a list of alerts?
  phrasing_ops: 1
  slug: graphiant-ack-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Activity API from Graphiant — 1 operation(s) for activity.
  name: Graphiant Activity API
  phrasing_intents:
  - id: postV1ActivityLogs
    intent: Create activity log entries
    question: How do I send a batch of activity log entries to Graphiant?
  phrasing_ops: 1
  slug: graphiant-activity-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Aggregated Notification API from Graphiant — 2 operation(s) for aggregated notification.
  name: Graphiant Aggregated Notification API
  phrasing_intents:
  - id: postV2AggregatedNotificationEnableDisable
    intent: Enable or disable aggregated notifications
    question: How do I turn aggregated notifications on or off for my account?
  - id: getV2AggregatedNotificationGetState
    intent: Check the aggregated notification state
    question: Is aggregated notification enabled on my account?
  phrasing_ops: 2
  slug: graphiant-aggregated-notification-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Allowlist API from Graphiant — 4 operation(s) for allowlist.
  name: Graphiant Allowlist API
  phrasing_intents:
  - id: postV2AllowlistCreate
    intent: Allowlist an alert
    question: How do I add an alert to the allowlist so it stops alerting?
  - id: deleteV2AllowlistDeletebyalertidByAlertId
    intent: Remove an alert from the allowlist
    question: How do I stop allowing an alert that's on the allowlist?
  - id: deleteV2AllowlistDeletebyentityidByEntityId
    intent: Remove an entity from the allowlist
    question: How do I remove an entity from the allowlist?
  - id: getV2AllowlistByRuleId
    intent: Get an allowlist rule
    question: What are the details of a specific allowlist rule?
  phrasing_ops: 4
  slug: graphiant-allowlist-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Allowlist By Enterprise API from Graphiant — 1 operation(s) for allowlist by enterprise.
  name: Graphiant Allowlist By Enterprise API
  phrasing_intents:
  - id: getV2AllowlistByEnterprise
    intent: Get the allowlist for an enterprise
    question: Which domains are on the allowlist for my enterprise?
  phrasing_ops: 1
  slug: graphiant-allowlist-by-enterprise-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Apps API from Graphiant — 5 operation(s) for apps.
  name: Graphiant Apps API
  phrasing_intents:
  - id: postV1AppsBandwidth
    intent: Create an application bandwidth circuit
    question: How do I create a new application bandwidth circuit for a device?
  - id: postV1AppsAppSummary
    intent: Summarize application state for a device
    question: How many apps are in each state on a device?
  - id: postV1AppsVisualization
    intent: Get app and circuit visualization for a device
    question: Can I see the application and circuit utilization visualization for a device?
  - id: postV1AppsDeviceByDeviceIdTop
    intent: List top applications on a device
    question: Which applications use the most bandwidth on a device?
  - id: postV1AppsSiteBySiteIdTop
    intent: List top applications at a site
    question: Which applications are most used across a site?
  phrasing_ops: 5
  slug: graphiant-apps-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Assistant API from Graphiant — 9 operation(s) for assistant.
  name: Graphiant Assistant API
  phrasing_intents:
  - id: postV2AssistantAddToConversation
    intent: Ask a question in an assistant conversation
    question: How do I ask the assistant a question in a conversation?
  - id: deleteV2AssistantDeleteConversationChatByConversationId
    intent: Delete a conversation chat
    question: How do I delete a conversation chat?
  - id: postV2AssistantConversationInterfaceEnableDisable
    intent: Enable or disable the assistant conversation interface
    question: How do I turn the assistant conversation interface on or off?
  - id: postV2AssistantConversationContextHistory
    intent: Enable or disable conversation context history
    question: How do I keep or drop the context history of assistant conversations?
  - id: postV2AssistantVersion
    intent: Create a new assistant version
    question: How do I create a new version of the assistant?
  - id: getV2AssistantConversationInterfaceState
    intent: Get the assistant conversation interface state
    question: Is the assistant conversation interface enabled?
  - id: postV2AssistantGetConversationDetails
    intent: Get details of an assistant conversation
    question: How do I see the details of one assistant conversation?
  - id: postV2AssistantGetConversations
    intent: List assistant conversations
    question: Which conversations has the assistant had?
  phrasing_ops: 9
  slug: graphiant-assistant-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Assurance API from Graphiant — 35 operation(s) for assurance.
  name: Graphiant Assurance API
  phrasing_intents:
  - id: postV2AssuranceCreateAiAdoptionApproveEntry
    intent: Approve an AI adoption entry
    question: How do I approve an application's AI adoption in assurance?
  - id: postV2AssuranceCreateclassifiedapplication
    intent: Classify an application for assurance
    question: How do I classify an application by IP, port and protocol for assurance?
  - id: postV2AssuranceCreateDnsproxyEntry
    intent: Create a DNS proxy entry
    question: How do I add a DNS proxy entry for assurance?
  - id: postV2AssuranceCreateUserReport
    intent: Create a user report
    question: How do I generate a user report with a name and time period?
  - id: deleteV2AssuranceDeleteAiAdoptionApproveEntry
    intent: Delete AI adoption approval entries
    question: How do I remove approved AI adoption entries?
  - id: deleteV2AssuranceDeleteclassifiedapplication
    intent: Delete classified application entries
    question: How do I remove classified application entries?
  - id: deleteV2AssuranceDeleteDnsproxyEntry
    intent: Delete DNS proxy entries
    question: How do I remove DNS proxy entries?
  - id: deleteV2AssuranceDeleteUserReport
    intent: Delete a user report
    question: How do I delete a user report?
  phrasing_ops: 35
  slug: graphiant-assurance-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Audit API from Graphiant — 2 operation(s) for audit.
  name: Graphiant Audit API
  phrasing_intents:
  - id: postV1AuditLogs
    intent: Create audit logs (v1)
    question: How do I write audit log entries with the v1 audit API?
  - id: postV2AuditLogs
    intent: Request audit logs for a time range
    question: Can I pull audit logs for a specific time window?
  phrasing_ops: 2
  slug: graphiant-audit-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Auth API from Graphiant — 13 operation(s) for auth.
  name: Graphiant Auth API
  phrasing_intents:
  - id: putV1Auth
    intent: Configure the enterprise SAML identity provider
    question: How do I set up SAML single sign-on for my enterprise?
  - id: deleteV1Auth
    intent: Remove the enterprise SAML configuration
    question: How do I turn off SAML single sign-on for my enterprise?
  - id: getV1Auth
    intent: Get the enterprise SAML configuration
    question: What SAML identity provider is configured for my enterprise?
  - id: patchV1Auth
    intent: Rotate the enterprise SAML certificates
    question: How do I rotate the SAML certificate used by my enterprise?
  - id: patchV1AuthMfa
    intent: Enroll the tenant in multi-factor authentication
    question: How do I enroll my enterprise tenant in SMS or Google Authenticator MFA?
  - id: deleteV1AuthMfa
    intent: Remove MFA enrollment for the tenant
    question: How do I remove MFA enrollment for my entire tenant?
  - id: postV1AuthMfa
    intent: Enroll a user in multi-factor authentication
    question: How do I enroll a user in multi-factor authentication with a code?
  - id: getV1AuthMfaTypes
    intent: List allowed MFA types for the enterprise
    question: Which multi-factor authentication types does my enterprise policy allow?
  phrasing_ops: 19
  slug: graphiant-auth-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Backbone Health API from Graphiant — 6 operation(s) for backbone health.
  name: Graphiant Backbone Health API
  phrasing_intents:
  - id: postV1BackboneHealthDeviceByDeviceId
    intent: Get a device's backbone health
    question: How do I see backbone health for one device?
  - id: getV1BackboneHealthEtWanMatrix
    intent: Get the ET WAN matrix
    question: What does the ET WAN matrix show?
  - id: getV1BackboneHealthEtetSlaMatrix
    intent: Get the ET-ET SLA matrix
    question: What is the ET-ET SLA matrix?
  - id: getV1BackboneHealthFilter
    intent: Get the backbone health filter
    question: What filter does backbone health use?
  - id: postV1BackboneHealthOverview
    intent: Get a backbone health overview
    question: How do I get an overview of backbone health?
  - id: postV1BackboneHealthTopDevicesByAlerts
    intent: List devices with most alerts
    question: Which devices have the most alerts?
  phrasing_ops: 6
  slug: graphiant-backbone-health-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Bwtracker API from Graphiant — 19 operation(s) for bwtracker.
  name: Graphiant Bwtracker API
  phrasing_intents:
  - id: postV1BwtrackerEnterpriseCsv
    intent: Download enterprise bandwidth tracker CSV
    question: Can I export enterprise bandwidth usage as a CSV file?
  - id: postV1BwtrackerEnterpriseDetails
    intent: Get enterprise bandwidth tracker details
    question: Where can I see detailed enterprise bandwidth usage?
  - id: postV1BwtrackerEnterpriseSummary
    intent: Summarize enterprise bandwidth tracker
    question: Can I get a summary of enterprise bandwidth usage?
  - id: postV1BwtrackerRegionEdgeChart
    intent: Create a region edge bandwidth chart
    question: Can I chart bandwidth usage across edges in a region?
  - id: postV1BwtrackerRegionEdgeCsv
    intent: Download region edge bandwidth CSV
    question: Can I export bandwidth usage per edge in a region as CSV?
  - id: postV1BwtrackerRegionEdgeDetails
    intent: Get region edge bandwidth details
    question: Where can I see per-edge bandwidth usage in a region?
  - id: postV1BwtrackerRegionEdgeSummary
    intent: Summarize region edge bandwidth
    question: Can I get a summary of bandwidth usage across edges in a region?
  - id: postV1BwtrackerRegionGatewayChart
    intent: Create a region gateway bandwidth chart
    question: Can I chart bandwidth usage across gateways in a region?
  phrasing_ops: 19
  slug: graphiant-bwtracker-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Childalertlist API from Graphiant — 1 operation(s) for childalertlist.
  name: Graphiant Childalertlist API
  phrasing_intents:
  - id: postV2Childalertlist
    intent: Add a child alert to an alert list
    question: How do I add a child alert to an existing alert list?
  phrasing_ops: 1
  slug: graphiant-childalertlist-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Data Assurance API from Graphiant — 4 operation(s) for data assurance.
  name: Graphiant Data Assurance API
  phrasing_intents:
  - id: postV1DataAssuranceAssurancesGlobal
    intent: Create a data assurance assurance
    question: How do I configure a new data assurance assurance for my enterprise?
  - id: getV1DataAssuranceAssurancesGlobal
    intent: List data assurance assurances
    question: Which data assurance assurances are configured under my enterprise?
  - id: deleteV1DataAssuranceAssurancesGlobalById
    intent: Delete a data assurance assurance
    question: How do I remove a data assurance assurance from my enterprise?
  - id: getV1DataAssuranceAssurancesGlobalById
    intent: Get a data assurance assurance
    question: What config does a specific data assurance assurance have?
  - id: putV1DataAssuranceAssurancesGlobalById
    intent: Replace a data assurance assurance
    question: How do I overwrite an existing data assurance assurance?
  - id: getV1DataAssuranceAssurancesApplicationsByBucketAppName
    intent: Get data assurance assurances for an app
    question: Which data assurance assurances apply to a particular app?
  - id: getV1DataAssuranceFlexAlgos
    intent: List data assurance flex algos
    question: What configurable flex algorithms exist for data assurance?
  phrasing_ops: 7
  slug: graphiant-data-assurance-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Device API from Graphiant — 28 operation(s) for device.
  name: Graphiant Device API
  phrasing_intents:
  - id: postV1DeviceSnapshot
    intent: Create a device snapshot
    question: How do I take a snapshot of a device's state?
  - id: getV1DeviceSnapshot
    intent: Get a device snapshot by ID
    question: How do I fetch a device snapshot when I know its snapshot ID?
  - id: putV1DeviceSnapshot
    intent: Replace a device snapshot
    question: How do I overwrite an existing device snapshot with a new one?
  - id: deleteV1DeviceSnapshotBySnapshotId
    intent: Delete a device snapshot
    question: How do I delete a device snapshot I no longer need?
  - id: getV1DeviceSnapshotByDeviceId
    intent: List a device's snapshots
    question: What snapshots exist for a given device?
  - id: getV1DeviceRoutingBgpNbrsCounters
    intent: Get BGP neighbor counters for an address
    question: How many BGP neighbor counters are received and sent for a peer?
  - id: getV1DeviceRoutingBgpNbrsDetails
    intent: Get BGP neighbor details for an address
    question: What are the details of a BGP neighbor for a given address?
  - id: getV1DeviceRoutingBgpNbrid
    intent: Get BGP neighbor IDs for a VRF
    question: Which BGP neighbor IDs exist for a VRF on a device?
  phrasing_ops: 30
  slug: graphiant-device-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Device Status API from Graphiant — 2 operation(s) for device status.
  name: Graphiant Device Status API
  phrasing_intents:
  - id: postV1DeviceStatusHistory
    intent: Record device status history
    question: How do I log a device's status history for later reporting?
  - id: postV1DeviceStatus
    intent: Report a device's current status
    question: How do I report a device's current status to Graphiant?
  phrasing_ops: 2
  slug: graphiant-device-status-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Devices API from Graphiant — 40 operation(s) for devices.
  name: Graphiant Devices API
  phrasing_intents:
  - id: getV1DevicesByDeviceIdJobsByJobId
    intent: Check a device job's status
    question: Has the job I queued on a device finished?
  - id: deleteV1DevicesByDeviceIdDraft
    intent: Delete a device's draft configuration
    question: How do I discard the draft configuration on a device?
  - id: getV1DevicesByDeviceIdDraft
    intent: Get a device's draft configuration
    question: What draft configuration is saved on a device?
  - id: postV1DevicesByDeviceIdDraft
    intent: Save a draft configuration on a device
    question: How do I save a draft configuration on a device?
  - id: postV1DevicesSessionStatus
    intent: Get BGP session states for devices
    question: Are BGP sessions up on my devices?
  - id: getV1DevicesByDeviceIdCandidateCircuits
    intent: List candidate circuits for a device
    question: Which circuits are candidates for a device?
  - id: getV1DevicesByDeviceIdVrfProtocols
    intent: Get VRF routing protocols
    question: Which routing protocols are configured on a VRF?
  - id: getV1DevicesByDeviceIdConnectivity
    intent: Get a device's connectivity graph
    question: What does the connectivity graph look like for a device?
  phrasing_ops: 45
  slug: graphiant-devices-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Devices Summary API from Graphiant — 1 operation(s) for devices summary.
  name: Graphiant Devices Summary API
  phrasing_intents:
  - id: getV1DevicesSummary
    intent: Get a summary of devices in an enterprise
    question: How many devices does my enterprise have, and what state are they in?
  phrasing_ops: 1
  slug: graphiant-devices-summary-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Diagnostic API from Graphiant — 21 operation(s) for diagnostic.
  name: Graphiant Diagnostic API
  phrasing_intents:
  - id: putV1DiagnosticClearArpByDeviceId
    intent: Clear ARP entries on a device
    question: How do I clear the ARP table on a device?
  - id: postV1DiagnosticArchiveCreateByDeviceId
    intent: Create a device debug archive
    question: How do I generate a debug archive for a device?
  - id: deleteV1DiagnosticArchiveDeleteByArchiveId
    intent: Delete a device debug archive
    question: How do I delete a device debug archive?
  - id: putV1DiagnosticArchiveEditByArchiveId
    intent: Edit a device debug archive
    question: How do I change the description of an existing device archive?
  - id: getV1DiagnosticGnmiPing
    intent: Ping a device over gNMI
    question: How do I ping a device using gNMI?
  - id: getV1DiagnosticArchivesByDeviceId
    intent: List a device's debug archives
    question: What debug archives exist for a device?
  - id: getV1DiagnosticOtpByDeviceId
    intent: Get a one-time passcode for a device
    question: How do I get a one-time passcode to access a device?
  - id: getV1DiagnosticPacketcaptureByPcapId
    intent: Get a packet capture
    question: How do I download a packet capture?
  phrasing_ops: 21
  slug: graphiant-diagnostic-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Edges Hardware API from Graphiant — 2 operation(s) for edges hardware.
  name: Graphiant Edges Hardware API
  phrasing_intents:
  - id: getV1EdgesHardwareAssigned
    intent: List assigned edge hardware
    question: Which edge hardware devices are assigned to my enterprise?
  - id: getV1EdgesHardwareUnassigned
    intent: List unassigned edge hardware
    question: What edge hardware devices are still unassigned?
  phrasing_ops: 2
  slug: graphiant-edges-hardware-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Edges Summary API from Graphiant — 1 operation(s) for edges summary.
  name: Graphiant Edges Summary API
  phrasing_intents:
  - id: getV1EdgesSummary
    intent: Get a summary of edges
    question: Can I get a summary of edges for an enterprise?
  - id: postV1EdgesSummary
    intent: Create an edges summary
    question: How do I create an edges summary?
  phrasing_ops: 2
  slug: graphiant-edges-summary-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Enterprise API from Graphiant — 4 operation(s) for enterprise.
  name: Graphiant Enterprise API
  phrasing_intents:
  - id: getV1EnterpriseSnapshot
    intent: Get every device snapshot in the enterprise
    question: How do I see the latest snapshot of every device in my enterprise?
  - id: getV1EnterpriseAllocation
    intent: Get the enterprise's monthly allocation
    question: How many credits are allocated to my enterprise for a given month?
  - id: getV1EnterpriseConfiguration
    intent: Get enterprise device configuration
    question: What enterprise-level device configuration is in place?
  - id: putV1EnterpriseConfiguration
    intent: Replace the enterprise device configuration
    question: How do I change the enterprise device configuration?
  - id: putV1EnterpriseContract
    intent: Replace the enterprise contract
    question: How do I change my enterprise to a new monthly or term contract?
  phrasing_ops: 5
  slug: graphiant-enterprise-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Enterprises API from Graphiant — 6 operation(s) for enterprises.
  name: Graphiant Enterprises API
  phrasing_intents:
  - id: postV1EnterprisesEula
    intent: Accept the enterprise EULA
    question: How do I accept the end user license agreement for my enterprise?
  - id: putV1Enterprises
    intent: Create an enterprise
    question: How do I create a new enterprise with a company name and contract?
  - id: getV1Enterprises
    intent: Get enterprise details
    question: What are the details of my enterprise?
  - id: patchV1Enterprises
    intent: Update an enterprise
    question: How do I change the credit limit or contract on an existing enterprise?
  - id: deleteV1EnterprisesByEnterpriseId
    intent: Delete an enterprise
    question: How do I delete an enterprise I manage?
  - id: getV1EnterprisesByEnterpriseIdAdmin
    intent: Get an enterprise's admin account
    question: Who is the admin user for my enterprise?
  - id: getV1EnterprisesManaged
    intent: List managed enterprises
    question: Which enterprises are managed by my tenant?
  - id: getV1EnterprisesByEnterpriseIdDeviceStatus
    intent: Check an enterprise's device status
    question: Are the devices in my enterprise enrolled and compliant?
  phrasing_ops: 8
  slug: graphiant-enterprises-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Extranet API from Graphiant — 33 operation(s) for extranet.
  name: Graphiant Extranet API
  phrasing_intents:
  - id: postV2ExtranetSitesConsumptionOverview
    intent: Get extranet sites consumption overview
    question: How much extranet bandwidth did each site consume over a time window?
  - id: postV2ExtranetServiceOvertimeConsumption
    intent: Get extranet service cumulative consumption
    question: What is the cumulative extranet usage of a service over a time window?
  - id: postV2ExtranetSitesUsage
    intent: Get extranet sites usage stats
    question: How much extranet usage did each site report?
  - id: postV2ExtranetConsumersUsageTop
    intent: Get top consumers of an extranet service
    question: Which consumers used the most extranet bandwidth?
  - id: postV2ExtranetLanSegmentsUsageTop
    intent: Get top LAN segment usage
    question: Which LAN segments used the most extranet bandwidth?
  - id: postV1ExtranetSitesUsageTop
    intent: Get top sites usage for an extranet service
    question: Which sites used the most extranet bandwidth?
  - id: postV2ExtranetTotalUsage
    intent: Get extranet service total usage
    question: What is the total extranet usage of a service?
  - id: postV1ExtranetB2bMatchesByMatchIdConsumerCheck
    intent: Check a consumer's extranet configuration
    question: Is a consumer's extranet configuration valid?
  phrasing_ops: 39
  slug: graphiant-extranet-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Extranet B2b Monitoring API from Graphiant — 6 operation(s) for extranet b2b monitoring.
  name: Graphiant Extranet B2b Monitoring API
  phrasing_intents:
  - id: postV1ExtranetB2bMonitoringPeeringServiceConsumptionOverview
    intent: Get peering service consumption overview
    question: How much peering service has a B2B customer consumed over a time window?
  - id: postV1ExtranetB2bMonitoringPeeringServiceBandwidthUsage
    intent: Get peering service bandwidth usage
    question: How much bandwidth has a B2B peering service used?
  - id: postV1ExtranetB2bMonitoringPeeringServiceServiceOvertimeConsumption
    intent: Get peering service overtime consumption
    question: How much peering service did a customer use beyond their subscription?
  - id: postV1ExtranetB2bMonitoringPeeringServiceConsumersUsageTop
    intent: List top peering consumers
    question: Which B2B customers use the most peering service?
  - id: postV1ExtranetB2bMonitoringPeeringServiceServiceCustomerList
    intent: List customers of a peering service
    question: Which customers are using a B2B peering service?
  - id: postV1ExtranetB2bMonitoringPeeringServiceServiceHealth
    intent: Check peering service health
    question: Is a B2B peering service up and reachable?
  phrasing_ops: 6
  slug: graphiant-extranet-b2b-monitoring-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Extranets API from Graphiant — 6 operation(s) for extranets.
  name: Graphiant Extranets API
  phrasing_intents:
  - id: postV1ExtranetsByIdApply
    intent: Apply a policy to an extranet
    question: How do I apply a policy to an existing extranet?
  - id: postV1Extranets
    intent: Create an extranet
    question: How do I create a new extranet?
  - id: getV1Extranets
    intent: List extranets
    question: Which extranets exist in my account?
  - id: deleteV1ExtranetsById
    intent: Delete an extranet
    question: How do I delete an extranet?
  - id: getV1ExtranetsById
    intent: Get an extranet
    question: What policy does a particular extranet have?
  - id: putV1ExtranetsById
    intent: Replace an extranet's policy
    question: How do I replace the policy on an existing extranet?
  - id: postV1ExtranetsSourceSegments
    intent: Create extranet source segments
    question: How do I create source segments for an extranet?
  - id: getV1ExtranetsByIdStatus
    intent: Get an extranet's status
    question: Is an extranet active?
  phrasing_ops: 9
  slug: graphiant-extranets-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Extranets B2b API from Graphiant — 13 operation(s) for extranets b2b.
  name: Graphiant Extranets B2b API
  phrasing_intents:
  - id: postV1ExtranetsB2bByIdCustomer
    intent: Invite a customer to an extranet application
    question: How do I invite a customer to an extranet application I manage?
  - id: postV1ExtranetsB2bConsumer
    intent: Create a B2B extranet consumer
    question: How do I create a new B2B extranet consumer?
  - id: postV1ExtranetsB2b
    intent: Create a B2B extranet producer
    question: How do I create a new B2B extranet producer?
  - id: deleteV1ExtranetsB2bConsumerById
    intent: Delete a B2B extranet consumer
    question: How do I remove a B2B extranet consumer?
  - id: getV1ExtranetsB2bConsumerById
    intent: Get a B2B extranet consumer
    question: What details are stored for a B2B extranet consumer?
  - id: deleteV1ExtranetsB2bCustomerById
    intent: Delete a B2B extranet customer
    question: How do I remove a customer from an extranet application?
  - id: deleteV1ExtranetsB2bById
    intent: Delete a B2B extranet producer
    question: How do I delete a B2B extranet producer?
  - id: putV1ExtranetsB2bById
    intent: Update a B2B extranet producer
    question: How do I change the policy of an existing extranet producer?
  phrasing_ops: 15
  slug: graphiant-extranets-b2b-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Extranets B2b General API from Graphiant — 2 operation(s) for extranets b2b general.
  name: Graphiant Extranets B2b General API
  phrasing_intents:
  - id: getV1ExtranetsB2bGeneralCustomersSummary
    intent: Summarize B2B extranet customers
    question: How many B2B extranet customers do we have?
  - id: getV1ExtranetsB2bGeneralServicesSummary
    intent: Summarize B2B extranet services
    question: Which B2B extranet services are available?
  phrasing_ops: 2
  slug: graphiant-extranets-b2b-general-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Extranets B2b Peering API from Graphiant — 13 operation(s) for extranets b2b peering.
  name: Graphiant Extranets B2b Peering API
  phrasing_intents:
  - id: postV1ExtranetsB2bPeeringMatchServiceToCustomer
    intent: Match a B2B extranet service to a customer
    question: How do I connect a B2B extranet service to a customer?
  - id: postV1ExtranetsB2bPeeringConsumerByMatchId
    intent: Create a B2B extranet peering consumer
    question: How do I set up a customer as a peering consumer of a service?
  - id: postV1ExtranetsB2bPeeringCustomer
    intent: Create a B2B extranet peering service customer
    question: How do I add a new customer to B2B extranet peering?
  - id: postV1ExtranetsB2bPeeringProducer
    intent: Create a B2B extranet peering service producer
    question: How do I publish a B2B extranet service for peering?
  - id: deleteV1ExtranetsB2bPeeringMatchServiceToCustomerById
    intent: Unsubscribe a customer from a B2B extranet service
    question: How do I disconnect a customer from a B2B extranet service?
  - id: getV1ExtranetsB2bPeeringMatchServiceToCustomerById
    intent: Get a service-to-customer B2B extranet match
    question: What does a customer's service-to-customer match look like?
  - id: deleteV1ExtranetsB2bPeeringCustomerById
    intent: Delete a B2B extranet peering service customer
    question: How do I remove a customer from B2B extranet peering?
  - id: getV1ExtranetsB2bPeeringCustomerById
    intent: Get a B2B extranet peering service customer
    question: What details are stored for a B2B extranet customer?
  phrasing_ops: 15
  slug: graphiant-extranets-b2b-peering-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Extranets Monitoring API from Graphiant — 4 operation(s) for extranets monitoring.
  name: Graphiant Extranets Monitoring API
  phrasing_intents:
  - id: postV2ExtranetsMonitoringConsumers
    intent: List extranets monitoring consumers
    question: Which consumers are set up to monitor extranets for my B2B service?
  - id: getV1ExtranetsMonitoringLanSegments
    intent: List LAN segments of an extranet
    question: Which LAN segments are part of an extranet?
  - id: getV1ExtranetsMonitoringNatUsage
    intent: Get NAT usage for an extranet
    question: How much NAT address usage does an extranet have?
  - id: postV1ExtranetsMonitoringTrafficSecurityPolicy
    intent: Get traffic and security policy lists
    question: Where do I find the traffic and security policy lists for an extranet?
  phrasing_ops: 4
  slug: graphiant-extranets-monitoring-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Flows API from Graphiant — 2 operation(s) for flows.
  name: Graphiant Flows API
  phrasing_intents:
  - id: postV1FlowsFlowTable
    intent: Get the flow table for an app on a device
    question: How do I see the flow table for an app on a device?
  - id: postV1FlowsTopology
    intent: Get the flow topology for a device
    question: How do I see the node and circuit topology for a device?
  phrasing_ops: 2
  slug: graphiant-flows-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Gateways API from Graphiant — 8 operation(s) for gateways.
  name: Graphiant Gateways API
  phrasing_intents:
  - id: postV1Gateways
    intent: Create gateways
    question: How do I add new gateways to my account?
  - id: deleteV1Gateways
    intent: Delete gateways
    question: How do I remove gateways from my account?
  - id: putV1Gateways
    intent: Replace the gateways configuration
    question: How do I overwrite the entire gateways configuration?
  - id: getV1GatewaysByIdDetails
    intent: Get a gateway's details
    question: What details are stored for one gateway?
  - id: getV1GatewaysRegions
    intent: List gateway regions
    question: Which regions support gateways?
  - id: getV1GatewaysSummary
    intent: Summarize gateways
    question: How many gateways do I have, and what state are they in?
  - id: getV1GatewaysGuestConsumerByMatchId
    intent: Get a guest consumer's VPN info
    question: How do I find the Site to Site VPN details for a guest consumer?
  - id: getV1GatewaysIpsecRegionsByRegionIdVrfsByVrfIdInsideSubnet
    intent: Get an IPSec gateway's overlay subnet
    question: What IPv4 or IPv6 overlay subnet does an IPSec gateway use?
  phrasing_ops: 10
  slug: graphiant-gateways-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Global API from Graphiant — 43 operation(s) for global.
  name: Graphiant Global API
  phrasing_intents:
  - id: patchV1GlobalConfig
    intent: Update enterprise global configuration
    question: How do I change the enterprise-wide IPFIX exporters or NTP servers?
  - id: postV1GlobalAppsAppLists
    intent: Create an enterprise app list
    question: How do I create a new app list for my enterprise?
  - id: getV1GlobalAppsAppLists
    intent: List global app lists for the enterprise
    question: Which global app lists are configured for my enterprise?
  - id: postV1GlobalAppsCustom
    intent: Create an enterprise custom app
    question: How do I add a custom app to my enterprise?
  - id: getV1GlobalAppsCustom
    intent: List enterprise custom apps
    question: Which custom apps are mapped for my enterprise?
  - id: postV1GlobalContentFilters
    intent: Create an enterprise content filter
    question: How do I configure a new content filter for my enterprise?
  - id: getV1GlobalContentFilters
    intent: List enterprise content filters
    question: What content filters are configured for my enterprise?
  - id: postV1GlobalLanSegments
    intent: Create an enterprise LAN segment
    question: How do I create a new LAN segment for my enterprise?
  phrasing_ops: 56
  slug: graphiant-global-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Groups API from Graphiant — 9 operation(s) for groups.
  name: Graphiant Groups API
  phrasing_intents:
  - id: postV1GroupsByIdEnterprises
    intent: Add enterprises to a group
    question: How do I let a group access members of other enterprises?
  - id: postV1GroupsByIdMembers
    intent: Add users to a group
    question: How do I add several users to a group at once?
  - id: getV1GroupsByIdMembers
    intent: List a group's members
    question: Who are the members of a particular group?
  - id: putV1Groups
    intent: Create a group with permissions
    question: How do I create a new group and set its permissions?
  - id: getV1Groups
    intent: List all groups
    question: What groups exist in my enterprise?
  - id: deleteV1GroupsById
    intent: Delete a group and its associations
    question: How do I delete a group and remove all its member associations?
  - id: patchV1GroupsById
    intent: Update a group's details
    question: How do I change a group's name or description?
  - id: deleteV1GroupsByIdEnterprisesByEnterpriseId
    intent: Remove a group's enterprise association
    question: How do I revoke a group's access to one enterprise?
  phrasing_ops: 12
  slug: graphiant-groups-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Integration API from Graphiant — 4 operation(s) for integration.
  name: Graphiant Integration API
  phrasing_intents:
  - id: postV2Integration
    intent: Create an integration
    question: How do I set up a new integration for my enterprise?
  - id: deleteV2IntegrationByIntegrationId
    intent: Delete an integration
    question: How do I remove an integration?
  - id: putV2IntegrationByIntegrationId
    intent: Replace an integration
    question: How do I update an existing integration?
  - id: getV2IntegrationGetallByEnterpriseId
    intent: List an enterprise's integrations
    question: Which integrations are set up for my enterprise?
  - id: getV2IntegrationTestByEnterpriseIdByIntegrationId
    intent: Test an integration
    question: How do I test a specific integration?
  phrasing_ops: 5
  slug: graphiant-integration-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Invitation API from Graphiant — 1 operation(s) for invitation.
  name: Graphiant Invitation API
  phrasing_intents:
  - id: postV1InvitationEmail
    intent: Send an invitation email for a B2B connection
    question: How do I invite a customer to connect to my B2B data exchange service?
  phrasing_ops: 1
  slug: graphiant-invitation-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Lan Segments API from Graphiant — 2 operation(s) for lan segments.
  name: Graphiant Lan Segments API
  phrasing_intents:
  - id: getV1LanSegmentsInterfacesPublic
    intent: List public-facing LAN segment interfaces
    question: Which interfaces on a device have globally routable IPv4 addresses?
  - id: getV1LanSegments
    intent: List LAN segments for an enterprise
    question: What LAN segments exist in my enterprise?
  phrasing_ops: 2
  slug: graphiant-lan-segments-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Lldp API from Graphiant — 3 operation(s) for lldp.
  name: Graphiant Lldp API
  phrasing_intents:
  - id: getV1LldpByInterfaceIdNeighbors
    intent: List LLDP neighbors on an interface
    question: Which neighboring devices are reporting LLDP on a given interface?
  - id: getV1LldpByInterfaceIdSummary
    intent: Summarize LLDP neighbors on an interface
    question: How many LLDP neighbors does an interface have?
  - id: getV1LldpByInterfaceIdVendors
    intent: List LLDP vendors seen on an interface
    question: Which vendor types have LLDP packets been seen from on an interface?
  phrasing_ops: 3
  slug: graphiant-lldp-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Logs API from Graphiant — 1 operation(s) for logs.
  name: Graphiant Logs API
  phrasing_intents:
  - id: postV1Logs
    intent: Create log entries
    question: How do I send log entries to Graphiant?
  phrasing_ops: 1
  slug: graphiant-logs-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Monitoring API from Graphiant — 23 operation(s) for monitoring.
  name: Graphiant Monitoring API
  phrasing_intents:
  - id: postV2MonitoringBfd
    intent: Monitor BFD sessions on a device
    question: How do I monitor BFD sessions on a device?
  - id: postV2MonitoringBgp
    intent: Monitor BGP sessions on a device
    question: How do I monitor BGP sessions on a device?
  - id: postV2MonitoringCircuitsBandwidth
    intent: Monitor circuit bandwidth utilization
    question: How do I monitor bandwidth utilization on a circuit?
  - id: postV2MonitoringCircuitsSummary
    intent: Summarize circuit utilization for a device
    question: How do I get a summary of circuit utilization for a device?
  - id: postV2MonitoringCircuitsUtilization
    intent: Monitor circuit utilization on a device
    question: How do I monitor utilization of circuits on a device?
  - id: getV2MonitoringExtranetServiceStatusDetails
    intent: Get per-site reachability for an extranet service
    question: Which sites can reach the server IPs of an extranet service?
  - id: getV2MonitoringExtranetServiceStatus
    intent: Get reachability of an extranet service's server IPs
    question: Is the extranet service reachable from all provider sites?
  - id: postV2MonitoringExtranetLogDetails
    intent: Get connectivity logs for an extranet service
    question: How do I get connectivity logs showing when an extranet service was lost or regained?
  phrasing_ops: 23
  slug: graphiant-monitoring-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Msp API from Graphiant — 1 operation(s) for msp.
  name: Graphiant Msp API
  phrasing_intents:
  - id: getV1MspManagedEnterpriseContractInfo
    intent: Get MSP managed enterprise contract info
    question: What contract and credit allocation does my managed enterprise have for a given month?
  phrasing_ops: 1
  slug: graphiant-msp-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Nat API from Graphiant — 2 operation(s) for nat.
  name: Graphiant Nat API
  phrasing_intents:
  - id: getV1NatEntriesByDeviceId
    intent: List a device's NAT entries
    question: Which NAT port mappings does a device have?
  - id: getV1NatUtilizationByDeviceId
    intent: Get a device's NAT usage
    question: How much NAT capacity is a device using?
  phrasing_ops: 2
  slug: graphiant-nat-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Notification API from Graphiant — 4 operation(s) for notification.
  name: Graphiant Notification API
  phrasing_intents:
  - id: postV2NotificationCreate
    intent: Create a notification
    question: How do I create a new notification for a rule?
  - id: postV2NotificationDelete
    intent: Delete notifications
    question: How do I delete notifications by ID?
  - id: postV2NotificationEnabledisable
    intent: Enable or disable notifications
    question: How do I turn notifications on or off?
  - id: postV2NotificationUpdate
    intent: Update notifications
    question: How do I update an existing notification?
  phrasing_ops: 4
  slug: graphiant-notification-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Notificationmutelist API from Graphiant — 4 operation(s) for notificationmutelist.
  name: Graphiant Notificationmutelist API
  phrasing_intents:
  - id: postV2NotificationmutelistCreate
    intent: Mute notifications for an alert
    question: How do I stop notifications for a specific alert?
  - id: deleteV2NotificationmutelistDeletebyalertidByAlertId
    intent: Unmute notifications for an alert
    question: How do I turn notifications back on for an alert?
  - id: deleteV2NotificationmutelistDeletebyentityidByEntityId
    intent: Unmute notifications for all alerts of an entity
    question: How do I unmute every alert for a single entity?
  - id: getV2NotificationmutelistByRuleId
    intent: Get a notification mute rule
    question: What alert and entity does a mute rule cover?
  phrasing_ops: 4
  slug: graphiant-notificationmutelist-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Onboarding API from Graphiant — 1 operation(s) for onboarding.
  name: Graphiant Onboarding API
  phrasing_intents:
  - id: postV1OnboardingCloudinit
    intent: Create an onboarding cloudinit token
    question: How do I generate a new onboarding cloudinit token?
  - id: deleteV1OnboardingCloudinit
    intent: Delete the onboarding cloudinit token
    question: How do I remove my onboarding cloudinit token?
  - id: getV1OnboardingCloudinit
    intent: List onboarding cloudinit tokens
    question: Which onboarding cloudinit tokens exist for my account?
  phrasing_ops: 3
  slug: graphiant-onboarding-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Parentalertlist API from Graphiant — 1 operation(s) for parentalertlist.
  name: Graphiant Parentalertlist API
  phrasing_intents:
  - id: postV2Parentalertlist
    intent: Create a parent alert list
    question: How do I create a parent alert list for a child?
  phrasing_ops: 1
  slug: graphiant-parentalertlist-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Policy API from Graphiant — 6 operation(s) for policy.
  name: Graphiant Policy API
  phrasing_intents:
  - id: postV1PolicyRouteTagSets
    intent: Create a route tag set
    question: How do I create a new route tag set scoped to my enterprise?
  - id: deleteV1PolicyRouteTagSetsById
    intent: Delete a route tag set
    question: How do I delete a route tag set?
  - id: getV1PolicyApplications
    intent: List built-in DPI applications
    question: Which built-in DPI applications are available for policy?
  - id: getV1PolicyRouteTagSetsTagDetail
    intent: Get route tag summary for the enterprise
    question: What route tags exist across the enterprise?
  - id: getV1PolicyRouteTagSetsTags
    intent: List route tags for the enterprise
    question: Which route tags are defined for my enterprise?
  - id: getV1PolicyRouteTagSetsTagsSummary
    intent: Summarize route tags for the enterprise
    question: How many route tags does the enterprise have?
  phrasing_ops: 6
  slug: graphiant-policy-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Presharedkey API from Graphiant — 1 operation(s) for presharedkey.
  name: Graphiant Presharedkey API
  phrasing_intents:
  - id: getV1Presharedkey
    intent: Get the preshared key
    question: What preshared key does Graphiant use for TLS?
  phrasing_ops: 1
  slug: graphiant-presharedkey-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Pvif API from Graphiant — 4 operation(s) for pvif.
  name: Graphiant Pvif API
  phrasing_intents:
  - id: postV1Pvif
    intent: Create a Public VIF service
    question: How do I create a Public VIF service for my gateway appliances?
  - id: deleteV1PvifById
    intent: Delete a Public VIF service
    question: How do I delete a Public VIF service?
  - id: putV1PvifById
    intent: Replace a Public VIF service
    question: Can I replace the configuration of an existing Public VIF service?
  - id: getV1PvifByIdDetails
    intent: Get a Public VIF service
    question: What LAN segments and BGP neighbors does a Public VIF service have?
  - id: getV1PvifSummary
    intent: List Public VIF services
    question: Which Public VIF services exist in my account?
  phrasing_ops: 5
  slug: graphiant-pvif-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Qos API from Graphiant — 1 operation(s) for qos.
  name: Graphiant Qos API
  phrasing_intents:
  - id: getV1QosCircuitProfiles
    intent: List QoS circuit profiles
    question: Which QoS profiles exist for my circuits?
  phrasing_ops: 1
  slug: graphiant-qos-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Regions API from Graphiant — 2 operation(s) for regions.
  name: Graphiant Regions API
  phrasing_intents:
  - id: getV1RegionsByRegionIdGateways
    intent: List gateways in a region for a storage provider
    question: Which gateway appliances in a region have a LAN interface for a given storage provider?
  - id: getV1Regions
    intent: List regions used by the enterprise
    question: What regions is my enterprise using?
  phrasing_ops: 2
  slug: graphiant-regions-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Rule API from Graphiant — 1 operation(s) for rule.
  name: Graphiant Rule API
  phrasing_intents:
  - id: postV2RuleEnabledisable
    intent: Enable or disable rules
    question: How do I turn a set of rules on or off?
  phrasing_ops: 1
  slug: graphiant-rule-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Rulelist API from Graphiant — 1 operation(s) for rulelist.
  name: Graphiant Rulelist API
  phrasing_intents:
  - id: postV2Rulelist
    intent: Create a rulelist
    question: How do I create a rulelist for my agent?
  phrasing_ops: 1
  slug: graphiant-rulelist-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Search API from Graphiant — 1 operation(s) for search.
  name: Graphiant Search API
  phrasing_intents:
  - id: getV1Search
    intent: Search the knowledge graph
    question: How do I search the knowledge graph for a term?
  phrasing_ops: 1
  slug: graphiant-search-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Site API from Graphiant — 4 operation(s) for site.
  name: Graphiant Site API
  phrasing_intents:
  - id: getV1SiteByIdDetailsInterfaces
    intent: List a site's interfaces
    question: Which interfaces does a site have, with loopback first?
  - id: postV1SiteDetailsSitelists
    intent: Get site list references for a site
    question: What site list references exist for a site?
  - id: postV2SiteBySiteIdTopology
    intent: Get a site's topology
    question: What is the topology of a site?
  - id: postV2SiteBySiteIdLanSegments
    intent: Count LAN segments in a site
    question: How many LAN segments does a site have?
  phrasing_ops: 4
  slug: graphiant-site-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Sites API from Graphiant — 6 operation(s) for sites.
  name: Graphiant Sites API
  phrasing_intents:
  - id: postV1Sites
    intent: Create an enterprise site
    question: How do I add a new enterprise site?
  - id: getV1Sites
    intent: List enterprise sites
    question: Which enterprise sites do I have?
  - id: deleteV1SitesBySiteId
    intent: Delete an enterprise site
    question: How do I delete an enterprise site?
  - id: postV1SitesBySiteId
    intent: Update a site
    question: How do I update an existing enterprise site?
  - id: getV1SitesBySiteIdCircuits
    intent: List circuits at a site
    question: What circuits are attached to a site?
  - id: getV1SitesBySiteIdDevices
    intent: List devices at a site
    question: Which devices are at a site?
  - id: getV1SitesDetails
    intent: Get sites with aggregated values
    question: Can I get each site's aggregated values and status?
  - id: getV1SitesMapDetails
    intent: Map sites to LAN segments
    question: Which sites are touched by a LAN segment?
  phrasing_ops: 8
  slug: graphiant-sites-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Software API from Graphiant — 9 operation(s) for software.
  name: Graphiant Software API
  phrasing_intents:
  - id: postV1SoftwareRollouts
    intent: Create a software upgrade rollout
    question: How do I create a new software rollout?
  - id: getV1SoftwareRollouts
    intent: List software upgrade rollouts
    question: Which software upgrade rollouts are configured?
  - id: putV1SoftwareRollouts
    intent: Replace the software rollout configuration
    question: How do I change the rollout config for an existing rollout?
  - id: deleteV1SoftwareRolloutsById
    intent: Delete a software rollout
    question: How do I delete a software rollout?
  - id: getV1SoftwareRolloutsById
    intent: Get a software rollout
    question: What are the details of one software rollout?
  - id: getV1SoftwareAutoUpgradeDefault
    intent: Get the default auto-upgrade profile
    question: Which auto-upgrade profile is set as the default?
  - id: putV1SoftwareAutoUpgradeDefault
    intent: Set the default auto-upgrade profile
    question: How do I change the default auto-upgrade profile?
  - id: getV1SoftwareReleasesDownload
    intent: Download a software release image
    question: How do I download a GNOS image for a software version?
  phrasing_ops: 13
  slug: graphiant-software-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Talkers API from Graphiant — 2 operation(s) for talkers.
  name: Graphiant Talkers API
  phrasing_intents:
  - id: postV1TalkersDeviceByDeviceIdTop
    intent: Get top talkers for a device
    question: Who are the most active talkers on a device?
  - id: postV1TalkersSiteBySiteIdTop
    intent: Get top talkers for a site
    question: Which users talk the most on a site?
  phrasing_ops: 2
  slug: graphiant-talkers-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Temp API from Graphiant — 1 operation(s) for temp.
  name: Graphiant Temp API
  phrasing_intents:
  - id: putV1TempPassword
    intent: Generate temporary passwords for B2B access
    question: How do I send temporary passwords to several customers at once?
  phrasing_ops: 1
  slug: graphiant-temp-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Troubleshooting API from Graphiant — 6 operation(s) for troubleshooting.
  name: Graphiant Troubleshooting API
  phrasing_intents:
  - id: getV1TroubleshootingSiteConnectivityStatus
    intent: Check site connectivity status
    question: Is my site currently connected and responsive?
  - id: postV1TroubleshootingDeviceByDeviceId
    intent: Troubleshoot a device
    question: How do I start troubleshooting a specific device?
  - id: postV1TroubleshootingEnterprise
    intent: Troubleshoot an enterprise
    question: Can I troubleshoot an entire enterprise with a filter?
  - id: getV1TroubleshootingFilter
    intent: Get the troubleshooting filter
    question: What filter is currently set for troubleshooting?
  - id: getV1TroubleshootingSiteBySiteId
    intent: Get a troubleshooting site
    question: How do I look up troubleshooting details for one site?
  - id: postV1TroubleshootingTopSitesByAlerts
    intent: List top sites by alert count
    question: Which sites have the most alerts right now?
  phrasing_ops: 6
  slug: graphiant-troubleshooting-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Users API from Graphiant — 11 operation(s) for users.
  name: Graphiant Users API
  phrasing_intents:
  - id: patchV1UsersByEmailPassword
    intent: Reset a user's password with a token
    question: How do I set a new password for a user after they've requested a password reset?
  - id: getV1UsersByEmailRecovery
    intent: Send a password recovery email
    question: How do I trigger a password reset email for a user?
  - id: patchV1UsersByEmailVerified
    intent: Verify a user's email with a token
    question: How do I confirm a user's email address with the verification token?
  - id: putV1Users
    intent: Create a new user account
    question: How do I create a new user account with a first and last name?
  - id: getV1Users
    intent: Get user profile data by ID
    question: What profile information is stored for a user?
  - id: deleteV1UsersById
    intent: Delete a user account
    question: How do I remove a user account entirely?
  - id: postV1UsersPasswordsExpire
    intent: Expire passwords for several users
    question: How do I force multiple users to reset their passwords?
  - id: getV1UsersByIdGroupsEnterprises
    intent: List a user's enterprise groups
    question: Which enterprise-specific groups does a user belong to?
  phrasing_ops: 12
  slug: graphiant-users-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Version API from Graphiant — 1 operation(s) for version.
  name: Graphiant Version API
  phrasing_intents:
  - id: postV1Version
    intent: Update a device's configuration version
    question: How do I roll out a new config version to a device?
  phrasing_ops: 1
  slug: graphiant-version-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Zones API from Graphiant — 1 operation(s) for zones.
  name: Graphiant Zones API
  phrasing_intents:
  - id: getV1Zones
    intent: List zones for my enterprise
    question: Which zones are available to my enterprise?
  phrasing_ops: 1
  slug: graphiant-zones-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Ztagent API from Graphiant — 2 operation(s) for ztagent.
  name: Graphiant Ztagent API
  phrasing_intents:
  - id: getV1ZtagentAgents
    intent: List Conceal ztagent devices
    question: Which Conceal ztagent devices are registered for my tenant?
  - id: getV1ZtagentBindings
    intent: Get the ztagent binding for an enterprise
    question: What site and customer identifiers does ztagent use for my enterprise?
  - id: putV1ZtagentBindings
    intent: Create or replace the ztagent binding
    question: How do I bind a site and customer to ztagent for my enterprise?
  phrasing_ops: 3
  slug: graphiant-ztagent-api
- baseURL: https://api.graphiant.com
  baseurl_source: declared
  description: The Notification List API from Graphiant — 1 operation(s) for notification list.
  name: Graphiant Notification List API
  phrasing_intents:
  - id: postV2Notificationlist
    intent: Create a notification list
    question: How do I create a list of notifications to send?
  phrasing_ops: 1
  slug: graphiant-notification-list-api
artifact_total: 345
asyncapis:
- description: ''
  name: Graphiant Notifications Webhooks
  slug: graphiant-notifications-webhooks
collections:
- collection_type: open
  name: Graphiant APIs
  slug: open-graphiant-portal-openapi-original
common:
- group: agent
  href: https://artifacts.apis.io/graphiant/agentic-access/graphiant-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/graphiant-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/graphiant/rules/graphiant-rules.yml
  title: ''
  type: Spectral
  url: rules/graphiant-rules.yml
- group: design
  href: https://artifacts.apis.io/graphiant/json-ld/graphiant-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/graphiant-context.jsonld
- group: design
  href: https://artifacts.apis.io/graphiant/vocabulary/graphiant-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/graphiant-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/graphiant/llms/graphiant-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/graphiant-site-llms.txt
- group: other
  href: https://artifacts.apis.io/graphiant/hosts/graphiant-hosts.yml
  title: ''
  type: Hosts
  url: hosts/graphiant-hosts.yml
- group: build
  href: https://artifacts.apis.io/graphiant/integrations/graphiant-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/graphiant-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/graphiant/vendors/graphiant-vendors.yml
  title: ''
  type: Vendors
  url: vendors/graphiant-vendors.yml
- group: other
  href: https://artifacts.apis.io/graphiant/capabilities/graphiant-capability-edges.yml
  title: Graphiant Business Capability Map
  type: CapabilityMap
  url: capabilities/graphiant-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Graphiant-Inc/graphiant-sdk-python/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Graphiant-Inc/graphiant-sdk-python/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/Graphiant-Inc/graphiant-sdk-python/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Graphiant-Inc/graphiant-sdk-python/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Graphiant-Inc/graphiant-sdk-python/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Graphiant-Inc/graphiant-sdk-python/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/graphiant/security/graphiant-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/graphiant-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/graphiant/security/graphiant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graphiant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.graphiant.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.graphiant.com/
- group: start
  title: ''
  type: Portal
  url: https://portal.graphiant.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.graphiant.com/docs/graphiant-portal-rest-api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.graphiant.com/apidocs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.graphiant.com/docs/graphiant-portal-rest-api
- group: operate
  title: ''
  type: Support
  url: https://support.graphiant.com/
- group: company
  title: ''
  type: Blog
  url: https://www.graphiant.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Graphiant-Inc
- group: start
  title: ''
  type: SignUp
  url: https://portal.graphiant.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.graphiant.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://trust.graphiant.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.graphiant.io/
- group: operate
  title: ''
  type: SLA
  url: https://docs.graphiant.com/docs/graphiant-service-level-agreements-sla
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Graphiant-Inc/graphiant-sdk-python/blob/main/CHANGELOG.md
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/graphiant/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Graphiant
- group: docs
  href: https://artifacts.apis.io/graphiant/openapi/_original/graphiant-portal-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/graphiant-portal-openapi-original.json
- group: build
  href: https://artifacts.apis.io/graphiant/packages/graphiant-packages.yml
  title: ''
  type: Packages
  url: packages/graphiant-packages.yml
- group: build
  href: https://artifacts.apis.io/graphiant/packages/graphiant-packages.yml
  title: ''
  type: SDKs
  url: packages/graphiant-packages.yml
- group: build
  href: https://artifacts.apis.io/graphiant/cli/graphiant-cli.yml
  title: ''
  type: CLI
  url: cli/graphiant-cli.yml
- group: auth
  href: https://artifacts.apis.io/graphiant/authentication/graphiant-authentication.yml
  title: ''
  type: Authentication
  url: authentication/graphiant-authentication.yml
- group: design
  href: https://artifacts.apis.io/graphiant/conventions/graphiant-conventions.yml
  title: ''
  type: Conventions
  url: conventions/graphiant-conventions.yml
- group: design
  href: https://artifacts.apis.io/graphiant/errors/graphiant-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/graphiant-problem-types.yml
- group: design
  href: https://artifacts.apis.io/graphiant/lifecycle/graphiant-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/graphiant-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/graphiant/lifecycle/graphiant-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/graphiant-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/graphiant/conformance/graphiant-conformance.yml
  title: ''
  type: Conformance
  url: conformance/graphiant-conformance.yml
- group: design
  href: https://artifacts.apis.io/graphiant/data-model/graphiant-data-model.yml
  title: ''
  type: DataModel
  url: data-model/graphiant-data-model.yml
- group: design
  href: https://artifacts.apis.io/graphiant/asyncapi/graphiant-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/graphiant-notifications-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/graphiant/llms/graphiant-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/graphiant-llms.txt
- group: agent
  href: https://artifacts.apis.io/graphiant/well-known/graphiant-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/graphiant-well-known.yml
- group: other
  href: https://artifacts.apis.io/graphiant/overlays/graphiant-portal-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/graphiant-portal-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/graphiant/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/graphiant/mcp/graphiant-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/graphiant-mcp.yml
- group: operate
  href: https://artifacts.apis.io/graphiant/changelog/graphiant-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/graphiant-changelog.yml
- group: agent
  href: https://artifacts.apis.io/graphiant/skills/graphiant-authenticate-and-scope.md
  title: Authenticate against the Graphiant Portal API and establish tenant scope
  type: AgentSkill
  url: skills/graphiant-authenticate-and-scope.md
- group: agent
  href: https://artifacts.apis.io/graphiant/skills/graphiant-inventory-network.md
  title: Inventory a Graphiant network
  type: AgentSkill
  url: skills/graphiant-inventory-network.md
- group: agent
  href: https://artifacts.apis.io/graphiant/skills/graphiant-push-device-config.md
  title: Push a Graphiant device configuration safely
  type: AgentSkill
  url: skills/graphiant-push-device-config.md
- group: agent
  href: https://artifacts.apis.io/graphiant/skills/graphiant-triage-alarms.md
  title: Triage Graphiant alarms and route notifications
  type: AgentSkill
  url: skills/graphiant-triage-alarms.md
- group: agent
  href: https://artifacts.apis.io/graphiant/skills/graphiant-plan-software-rollout.md
  title: Plan and schedule a Graphiant software rollout
  type: AgentSkill
  url: skills/graphiant-plan-software-rollout.md
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Graphiant-Inc/graphiant-sdk-python
- group: build
  title: ''
  type: PythonSDK
  url: https://pypi.org/project/graphiant-sdk/
- group: build
  title: ''
  type: GoSDK
  url: https://pkg.go.dev/github.com/Graphiant-Inc/graphiant-sdk-go
- group: other
  href: https://artifacts.apis.io/graphiant/privacy/graphiant-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/graphiant-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/graphiant/compliance/graphiant-compliance.yml
  title: ''
  type: Attestations
  url: compliance/graphiant-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/graphiant/data-license/graphiant-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/graphiant-data-license.yml
created: '2026-08-01'
description: Graphiant is a Network-as-a-Service (NaaS) provider that replaces fragmented SD-WAN, MPLS and cloud-networking stacks with a single cloud-native subscription service built on a stateless core architecture. Founded by former Viptela CTO Khalid Raza, the platform connects branches, data centers, public and neo-cloud environments, remote users, AI agents, applications, customers and business partners, delivering private connectivity, end-to-end and post-quantum encryption, data-sovereignty routing controls, Zero Trust Network Access, data loss prevention, deep packet inspection and real-time observability. Everything the Graphiant Portal can do is exposed through a token-authenticated REST/JSON API at api.graphiant.com covering device and edge configuration, sites, circuits and interfaces, LAN segments, BGP and routing policy, gateways, B2B extranet and Data Exchange, assurance and AI-adoption analytics, alarms, notifications and third-party integrations, users, tenants and MSP
  account switching. Graphiant publishes the OpenAPI bundle that generates its open-source Python and Go SDKs, ships a graphiant CLI, and maintains an Ansible collection of NaaS playbooks.
finops:
- has_sources: true
  method: derived
  name: Graphiant Finops
  primary_unit: ''
  service_category: ''
  slug: graphiant-finops
  template: true
image: https://cdn.prod.website-files.com/67d32c440becfce0b9a701db/67dd287e7799445a06559bab_favicon.svg
json_schemas:
- name: v1AccountEmailPatchRequest
  property_count: 1
  slug: graphiant-v1-account-email-patch-request
- name: v1AccountInfoPatchRequest
  property_count: 3
  slug: graphiant-v1-account-info-patch-request
- name: v1AccountMfaConfirmationPostRequest
  property_count: 4
  slug: graphiant-v1-account-mfa-confirmation-post-request
- name: v1AccountMfaPutRequest
  property_count: 2
  slug: graphiant-v1-account-mfa-put-request
- name: v1AccountMfaPutResponse
  property_count: 4
  slug: graphiant-v1-account-mfa-put-response
- name: v1AccountPasswordPatchRequest
  property_count: 2
  slug: graphiant-v1-account-password-patch-request
- name: v1ActivityLogsPostRequest
  property_count: 6
  slug: graphiant-v1-activity-logs-post-request
- name: v1ActivityLogsPostResponse
  property_count: 5
  slug: graphiant-v1-activity-logs-post-response
- name: v1AppsAppSummaryPostRequest
  property_count: 3
  slug: graphiant-v1-apps-app-summary-post-request
- name: v1AppsBandwidthPostRequest
  property_count: 7
  slug: graphiant-v1-apps-bandwidth-post-request
- name: v1AppsDeviceDeviceIdTopPostRequest
  property_count: 2
  slug: graphiant-v1-apps-device-device-id-top-post-request
- name: v1AppsSiteSiteIdTopPostRequest
  property_count: 2
  slug: graphiant-v1-apps-site-site-id-top-post-request
- name: v1AppsVisualizationPostRequest
  property_count: 5
  slug: graphiant-v1-apps-visualization-post-request
- name: v1AppsVisualizationPostResponse
  property_count: 4
  slug: graphiant-v1-apps-visualization-post-response
- name: v1AuditLogsPostRequest
  property_count: 6
  slug: graphiant-v1-audit-logs-post-request
- name: v1AuditLogsPostResponse
  property_count: 4
  slug: graphiant-v1-audit-logs-post-response
- name: v1AuthGetResponse
  property_count: 4
  slug: graphiant-v1-auth-get-response
- name: v1AuthLoginPostResponse
  property_count: 7
  slug: graphiant-v1-auth-login-post-response
- name: v1AuthLoginPreGetResponse
  property_count: 5
  slug: graphiant-v1-auth-login-pre-get-response
- name: v1AuthPatchRequest
  property_count: 4
  slug: graphiant-v1-auth-patch-request
- name: v1AuthPutRequest
  property_count: 4
  slug: graphiant-v1-auth-put-request
- name: v1AuthUserGetResponse
  property_count: 4
  slug: graphiant-v1-auth-user-get-response
- name: v1BackboneHealthDeviceDeviceIdPostResponse
  property_count: 10
  slug: graphiant-v1-backbone-health-device-device-id-post-response
- name: v1BackboneHealthEtWanMatrixGetResponse
  property_count: 2
  slug: graphiant-v1-backbone-health-et-wan-matrix-get-response
- name: v1BackboneHealthEtetSlaMatrixGetResponse
  property_count: 3
  slug: graphiant-v1-backbone-health-etet-sla-matrix-get-response
- name: v1BackboneHealthFilterGetResponse
  property_count: 5
  slug: graphiant-v1-backbone-health-filter-get-response
- name: v1BackboneHealthOverviewPostRequest
  property_count: 2
  slug: graphiant-v1-backbone-health-overview-post-request
- name: v1BackboneHealthTopDevicesByAlertsPostResponse
  property_count: 3
  slug: graphiant-v1-backbone-health-top-devices-by-alerts-post-response
- name: v1BwtrackerRegionSiteChartPostRequest
  property_count: 3
  slug: graphiant-v1-bwtracker-region-site-chart-post-request
- name: v1BwtrackerRegionSiteDetailsPostRequest
  property_count: 3
  slug: graphiant-v1-bwtracker-region-site-details-post-request
- name: v1BwtrackerRegionSiteGatewayChartPostRequest
  property_count: 3
  slug: graphiant-v1-bwtracker-region-site-gateway-chart-post-request
- name: v1BwtrackerRegionSiteGatewayDetailsPostRequest
  property_count: 3
  slug: graphiant-v1-bwtracker-region-site-gateway-details-post-request
- name: v1BwtrackerRegionSiteGatewaySummaryPostRequest
  property_count: 3
  slug: graphiant-v1-bwtracker-region-site-gateway-summary-post-request
- name: v1BwtrackerRegionSiteSummaryPostRequest
  property_count: 3
  slug: graphiant-v1-bwtracker-region-site-summary-post-request
- name: v1DataAssuranceAssurancesApplicationsBucketAppNameGetResponse
  property_count: 1
  slug: graphiant-v1-data-assurance-assurances-applications-bucket-app-name-get-response
- name: v1DataAssuranceAssurancesGlobalGetResponse
  property_count: 1
  slug: graphiant-v1-data-assurance-assurances-global-get-response
- name: v1DataAssuranceAssurancesGlobalIdPutRequest
  property_count: 2
  slug: graphiant-v1-data-assurance-assurances-global-id-put-request
- name: v1DataAssuranceAssurancesGlobalIdPutResponse
  property_count: 1
  slug: graphiant-v1-data-assurance-assurances-global-id-put-response
- name: v1DataAssuranceAssurancesGlobalPostResponse
  property_count: 2
  slug: graphiant-v1-data-assurance-assurances-global-post-response
- name: v1DataAssuranceFlexAlgosGetResponse
  property_count: 1
  slug: graphiant-v1-data-assurance-flex-algos-get-response
- name: v1DeviceRoutingBgpNbridGetResponse
  property_count: 3
  slug: graphiant-v1-device-routing-bgp-nbrid-get-response
- name: v1DeviceRoutingOdpNbridGetResponse
  property_count: 3
  slug: graphiant-v1-device-routing-odp-nbrid-get-response
- name: v1DeviceRoutingOspfv2AreaInterfaceNbridGetResponse
  property_count: 3
  slug: graphiant-v1-device-routing-ospfv2-area-interface-nbrid-get-response
- name: v1DeviceRoutingOspfv2AreaidGetResponse
  property_count: 3
  slug: graphiant-v1-device-routing-ospfv2-areaid-get-response
- name: v1DeviceRoutingOspfv3AreaidGetResponse
  property_count: 3
  slug: graphiant-v1-device-routing-ospfv3-areaid-get-response
- name: v1DeviceRoutingVrfBgpEibgpRouteCountGetResponse
  property_count: 5
  slug: graphiant-v1-device-routing-vrf-bgp-eibgp-route-count-get-response
- name: v1DeviceStatusHistoryPostRequest
  property_count: 2
  slug: graphiant-v1-device-status-history-post-request
- name: v1DeviceStatusHistoryPostResponse
  property_count: 1
  slug: graphiant-v1-device-status-history-post-response
- name: v1DeviceStatusPostRequest
  property_count: 2
  slug: graphiant-v1-device-status-post-request
- name: v1DeviceStatusPostResponse
  property_count: 1
  slug: graphiant-v1-device-status-post-response
- name: v1DevicesDeviceIdConfigPutRequest
  property_count: 6
  slug: graphiant-v1-devices-device-id-config-put-request
- name: v1DevicesDeviceIdVrfProtocolsGetResponse
  property_count: 6
  slug: graphiant-v1-devices-device-id-vrf-protocols-get-response
- name: v1DevicesOauthPostRequest
  property_count: 6
  slug: graphiant-v1-devices-oauth-post-request
- name: v1DevicesOauthPostResponse
  property_count: 3
  slug: graphiant-v1-devices-oauth-post-response
- name: v1DevicesSessionStatusPostResponse
  property_count: 3
  slug: graphiant-v1-devices-session-status-post-response
- name: v1DevicesSummaryGetResponse
  property_count: 1
  slug: graphiant-v1-devices-summary-get-response
- name: v1DevicesUpgradeSchedulePutRequest
  property_count: 5
  slug: graphiant-v1-devices-upgrade-schedule-put-request
- name: v1DiagnosticBgpResetDeviceIdPutRequest
  property_count: 4
  slug: graphiant-v1-diagnostic-bgp-reset-device-id-put-request
- name: v1DiagnosticPacketcapturePcapIdGetResponse
  property_count: 5
  slug: graphiant-v1-diagnostic-packetcapture-pcap-id-get-response
- name: v1DiagnosticPacketcaptureStartPostRequest
  property_count: 5
  slug: graphiant-v1-diagnostic-packetcapture-start-post-request
- name: v1DiagnosticPingPostRequest
  property_count: 4
  slug: graphiant-v1-diagnostic-ping-post-request
- name: v1DiagnosticSpeedtestReportPutResponse
  property_count: 2
  slug: graphiant-v1-diagnostic-speedtest-report-put-response
- name: v1DiagnosticTraceroutePostRequest
  property_count: 4
  slug: graphiant-v1-diagnostic-traceroute-post-request
- name: v1EdgesHardwareAssignedGetResponse
  property_count: 1
  slug: graphiant-v1-edges-hardware-assigned-get-response
- name: v1EdgesHardwareUnassignedGetResponse
  property_count: 2
  slug: graphiant-v1-edges-hardware-unassigned-get-response
- name: v1EdgesSummaryGetResponse
  property_count: 2
  slug: graphiant-v1-edges-summary-get-response
- name: v1EdgesSummaryPostRequest
  property_count: 1
  slug: graphiant-v1-edges-summary-post-request
- name: v1EdgesSummaryPostResponse
  property_count: 1
  slug: graphiant-v1-edges-summary-post-response
- name: v1EnterpriseAllocationGetResponse
  property_count: 4
  slug: graphiant-v1-enterprise-allocation-get-response
- name: v1EnterpriseConfigurationGetResponse
  property_count: 1
  slug: graphiant-v1-enterprise-configuration-get-response
- name: v1EnterpriseConfigurationPutRequest
  property_count: 1
  slug: graphiant-v1-enterprise-configuration-put-request
- name: v1EnterpriseConfigurationPutResponse
  property_count: 0
  slug: graphiant-v1-enterprise-configuration-put-response
- name: v1EnterpriseContractPutRequest
  property_count: 2
  slug: graphiant-v1-enterprise-contract-put-request
- name: v1EnterpriseSnapshotGetResponse
  property_count: 2
  slug: graphiant-v1-enterprise-snapshot-get-response
- name: v1EnterprisesEnterpriseIdAdminGetResponse
  property_count: 1
  slug: graphiant-v1-enterprises-enterprise-id-admin-get-response
- name: v1EnterprisesEnterpriseIdDeviceStatusGetResponse
  property_count: 1
  slug: graphiant-v1-enterprises-enterprise-id-device-status-get-response
- name: v1EnterprisesGetResponse
  property_count: 1
  slug: graphiant-v1-enterprises-get-response
- name: v1EnterprisesManagedGetResponse
  property_count: 2
  slug: graphiant-v1-enterprises-managed-get-response
- name: v1EnterprisesPatchRequest
  property_count: 14
  slug: graphiant-v1-enterprises-patch-request
- name: v1EnterprisesPutRequest
  property_count: 13
  slug: graphiant-v1-enterprises-put-request
- name: v1ExtranetB2bConsumersCustomerIdGetResponse
  property_count: 9
  slug: graphiant-v1-extranet-b2b-consumers-customer-id-get-response
- name: v1ExtranetB2bMonitoringPeeringServiceBandwidthUsagePostRequest
  property_count: 8
  slug: graphiant-v1-extranet-b2b-monitoring-peering-service-bandwidth-usage-post-request
- name: v1ExtranetB2bMonitoringPeeringServiceConsumersUsageTopPostRequest
  property_count: 4
  slug: graphiant-v1-extranet-b2b-monitoring-peering-service-consumers-usage-top-post-request
- name: v1ExtranetB2bMonitoringPeeringServiceConsumptionOverviewPostRequest
  property_count: 8
  slug: graphiant-v1-extranet-b2b-monitoring-peering-service-consumption-overview-post-request
- name: v1ExtranetB2bMonitoringPeeringServiceConsumptionOverviewPostResponse
  property_count: 4
  slug: graphiant-v1-extranet-b2b-monitoring-peering-service-consumption-overview-post-response
- name: v1ExtranetB2bMonitoringPeeringServiceServiceCustomerListPostRequest
  property_count: 3
  slug: graphiant-v1-extranet-b2b-monitoring-peering-service-service-customer-list-post-request
- name: v1ExtranetB2bMonitoringPeeringServiceServiceOvertimeConsumptionPostRequest
  property_count: 7
  slug: graphiant-v1-extranet-b2b-monitoring-peering-service-service-overtime-consumption-post-request
- name: v1ExtranetSitesUsageTopPostRequest
  property_count: 5
  slug: graphiant-v1-extranet-sites-usage-top-post-request
- name: v1ExtranetsB2bConsumerDeviceStatusIdGetResponse
  property_count: 2
  slug: graphiant-v1-extranets-b2b-consumer-device-status-id-get-response
- name: v1ExtranetsB2bConsumerIdGetResponse
  property_count: 4
  slug: graphiant-v1-extranets-b2b-consumer-id-get-response
- name: v1ExtranetsB2bConsumerPostRequest
  property_count: 4
  slug: graphiant-v1-extranets-b2b-consumer-post-request
- name: v1ExtranetsB2bConsumerPostResponse
  property_count: 4
  slug: graphiant-v1-extranets-b2b-consumer-post-response
- name: v1ExtranetsB2bCustomerInfoIdGetResponse
  property_count: 4
  slug: graphiant-v1-extranets-b2b-customer-info-id-get-response
- name: v1ExtranetsB2bGeneralCustomersSummaryGetResponse
  property_count: 1
  slug: graphiant-v1-extranets-b2b-general-customers-summary-get-response
- name: v1ExtranetsB2bGeneralServicesSummaryGetResponse
  property_count: 1
  slug: graphiant-v1-extranets-b2b-general-services-summary-get-response
- name: v1ExtranetsB2bPeeringConsumerCustomerIdConsumerDetailsGetResponse
  property_count: 12
  slug: graphiant-v1-extranets-b2b-peering-consumer-customer-id-consumer-details-get-response
- name: v1ExtranetsB2bPeeringConsumerMatchIdPostRequest
  property_count: 7
  slug: graphiant-v1-extranets-b2b-peering-consumer-match-id-post-request
- name: v1ExtranetsB2bPeeringConsumerMatchIdPostResponse
  property_count: 5
  slug: graphiant-v1-extranets-b2b-peering-consumer-match-id-post-response
- name: v1ExtranetsB2bPeeringCustomerIdGetResponse
  property_count: 5
  slug: graphiant-v1-extranets-b2b-peering-customer-id-get-response
- name: v1ExtranetsB2bPeeringCustomerPostRequest
  property_count: 3
  slug: graphiant-v1-extranets-b2b-peering-customer-post-request
- name: v1ExtranetsB2bPeeringMatchServiceToCustomerIdGetResponse
  property_count: 5
  slug: graphiant-v1-extranets-b2b-peering-match-service-to-customer-id-get-response
- name: v1ExtranetsB2bPostRequest
  property_count: 3
  slug: graphiant-v1-extranets-b2b-post-request
- name: v1ExtranetsGetResponse
  property_count: 2
  slug: graphiant-v1-extranets-get-response
- name: v1ExtranetsIdApplyPostResponse
  property_count: 2
  slug: graphiant-v1-extranets-id-apply-post-response
- name: v1ExtranetsMonitoringLanSegmentsGetResponse
  property_count: 1
  slug: graphiant-v1-extranets-monitoring-lan-segments-get-response
- name: v1ExtranetsMonitoringNatUsageGetResponse
  property_count: 3
  slug: graphiant-v1-extranets-monitoring-nat-usage-get-response
- name: v1ExtranetsMonitoringTrafficSecurityPolicyPostRequest
  property_count: 2
  slug: graphiant-v1-extranets-monitoring-traffic-security-policy-post-request
- name: v1ExtranetsMonitoringTrafficSecurityPolicyPostResponse
  property_count: 2
  slug: graphiant-v1-extranets-monitoring-traffic-security-policy-post-response
- name: v1FlowsFlowTablePostRequest
  property_count: 8
  slug: graphiant-v1-flows-flow-table-post-request
- name: v1FlowsFlowTablePostResponse
  property_count: 2
  slug: graphiant-v1-flows-flow-table-post-response
- name: v1FlowsTopologyPostRequest
  property_count: 3
  slug: graphiant-v1-flows-topology-post-request
- name: v1FlowsTopologyPostResponse
  property_count: 1
  slug: graphiant-v1-flows-topology-post-response
- name: v1GatewaysGuestConsumerMatchIdGetResponse
  property_count: 3
  slug: graphiant-v1-gateways-guest-consumer-match-id-get-response
- name: v1GatewaysIpsecRegionsRegionIdVrfsVrfIdInsideSubnetGetResponse
  property_count: 2
  slug: graphiant-v1-gateways-ipsec-regions-region-id-vrfs-vrf-id-inside-subnet-get-response
- name: v1GatewaysPostResponse
  property_count: 2
  slug: graphiant-v1-gateways-post-response
- name: v1GatewaysPutRequest
  property_count: 2
  slug: graphiant-v1-gateways-put-request
- name: v1GatewaysReferenceConsumerGetResponse
  property_count: 2
  slug: graphiant-v1-gateways-reference-consumer-get-response
- name: v1GatewaysStatusPostRequest
  property_count: 4
  slug: graphiant-v1-gateways-status-post-request
- name: v1GlobalAttachedEdgesPostRequest
  property_count: 7
  slug: graphiant-v1-global-attached-edges-post-request
- name: v1GlobalConfigPatchRequest
  property_count: 9
  slug: graphiant-v1-global-config-patch-request
- name: v1GlobalConfigPatchResponse
  property_count: 10
  slug: graphiant-v1-global-config-patch-response
- name: v1GlobalSiteListsPostRequest
  property_count: 3
  slug: graphiant-v1-global-site-lists-post-request
- name: v1GlobalSummaryPostRequest
  property_count: 7
  slug: graphiant-v1-global-summary-post-request
- name: v1GlobalSyncPostRequest
  property_count: 8
  slug: graphiant-v1-global-sync-post-request
- name: v1GroupsIdEnterprisesPostRequest
  property_count: 1
  slug: graphiant-v1-groups-id-enterprises-post-request
- name: v1GroupsIdMembersDeletePostRequest
  property_count: 1
  slug: graphiant-v1-groups-id-members-delete-post-request
- name: v1GroupsIdMembersGetResponse
  property_count: 1
  slug: graphiant-v1-groups-id-members-get-response
- name: v1GroupsIdMembersPostRequest
  property_count: 2
  slug: graphiant-v1-groups-id-members-post-request
- name: v1GroupsIdPatchRequest
  property_count: 6
  slug: graphiant-v1-groups-id-patch-request
- name: v1GroupsPutRequest
  property_count: 8
  slug: graphiant-v1-groups-put-request
- name: v1InvitationEmailPostRequest
  property_count: 8
  slug: graphiant-v1-invitation-email-post-request
- name: v1InvitationEmailPostResponse
  property_count: 0
  slug: graphiant-v1-invitation-email-post-response
- name: v1LanSegmentsGetResponse
  property_count: 2
  slug: graphiant-v1-lan-segments-get-response
- name: v1LanSegmentsInterfacesPublicGetResponse
  property_count: 1
  slug: graphiant-v1-lan-segments-interfaces-public-get-response
- name: v1LldpInterfaceIdNeighborsGetResponse
  property_count: 1
  slug: graphiant-v1-lldp-interface-id-neighbors-get-response
- name: v1LldpInterfaceIdSummaryGetResponse
  property_count: 2
  slug: graphiant-v1-lldp-interface-id-summary-get-response
- name: v1LldpInterfaceIdVendorsGetResponse
  property_count: 1
  slug: graphiant-v1-lldp-interface-id-vendors-get-response
- name: v1LogsPostRequest
  property_count: 8
  slug: graphiant-v1-logs-post-request
- name: v1LogsPostResponse
  property_count: 4
  slug: graphiant-v1-logs-post-response
- name: v1MspManagedEnterpriseContractInfoGetResponse
  property_count: 3
  slug: graphiant-v1-msp-managed-enterprise-contract-info-get-response
- name: v1NatEntriesDeviceIdGetResponse
  property_count: 3
  slug: graphiant-v1-nat-entries-device-id-get-response
- name: v1NatUtilizationDeviceIdGetResponse
  property_count: 2
  slug: graphiant-v1-nat-utilization-device-id-get-response
- name: v1OnboardingCloudinitGetResponse
  property_count: 1
  slug: graphiant-v1-onboarding-cloudinit-get-response
- name: v1OnboardingCloudinitPostRequest
  property_count: 1
  slug: graphiant-v1-onboarding-cloudinit-post-request
- name: v1OnboardingCloudinitPostResponse
  property_count: 0
  slug: graphiant-v1-onboarding-cloudinit-post-response
- name: v1PolicyApplicationsGetResponse
  property_count: 2
  slug: graphiant-v1-policy-applications-get-response
- name: v1PolicyRouteTagSetsIdDeleteResponse
  property_count: 1
  slug: graphiant-v1-policy-route-tag-sets-id-delete-response
- name: v1PolicyRouteTagSetsPostResponse
  property_count: 1
  slug: graphiant-v1-policy-route-tag-sets-post-response
- name: v1PolicyRouteTagSetsTagDetailGetResponse
  property_count: 1
  slug: graphiant-v1-policy-route-tag-sets-tag-detail-get-response
- name: v1PolicyRouteTagSetsTagsGetResponse
  property_count: 1
  slug: graphiant-v1-policy-route-tag-sets-tags-get-response
- name: v1PolicyRouteTagSetsTagsSummaryGetResponse
  property_count: 1
  slug: graphiant-v1-policy-route-tag-sets-tags-summary-get-response
- name: v1PresharedkeyGetResponse
  property_count: 1
  slug: graphiant-v1-presharedkey-get-response
- name: v1PvifIdDetailsGetResponse
  property_count: 11
  slug: graphiant-v1-pvif-id-details-get-response
- name: v1PvifIdPutRequest
  property_count: 1
  slug: graphiant-v1-pvif-id-put-request
- name: v1PvifIdPutResponse
  property_count: 11
  slug: graphiant-v1-pvif-id-put-response
- name: v1PvifPostRequest
  property_count: 9
  slug: graphiant-v1-pvif-post-request
- name: v1PvifPostResponse
  property_count: 11
  slug: graphiant-v1-pvif-post-response
- name: v1PvifSummaryGetResponse
  property_count: 1
  slug: graphiant-v1-pvif-summary-get-response
- name: v1QosCircuitProfilesGetResponse
  property_count: 1
  slug: graphiant-v1-qos-circuit-profiles-get-response
- name: v1RegionsGetResponse
  property_count: 1
  slug: graphiant-v1-regions-get-response
- name: v1RegionsRegionIdGatewaysGetResponse
  property_count: 1
  slug: graphiant-v1-regions-region-id-gateways-get-response
- name: v1SearchGetResponse
  property_count: 1
  slug: graphiant-v1-search-get-response
- name: v1SiteDetailsSitelistsPostRequest
  property_count: 1
  slug: graphiant-v1-site-details-sitelists-post-request
- name: v1SiteDetailsSitelistsPostResponse
  property_count: 1
  slug: graphiant-v1-site-details-sitelists-post-response
- name: v1SiteIdDetailsInterfacesGetResponse
  property_count: 1
  slug: graphiant-v1-site-id-details-interfaces-get-response
- name: v1SitesDetailsGetResponse
  property_count: 1
  slug: graphiant-v1-sites-details-get-response
- name: v1SitesGetResponse
  property_count: 2
  slug: graphiant-v1-sites-get-response
- name: v1SitesMapDetailsGetResponse
  property_count: 1
  slug: graphiant-v1-sites-map-details-get-response
- name: v1SitesPostRequest
  property_count: 2
  slug: graphiant-v1-sites-post-request
- name: v1SitesSiteIdCircuitsGetResponse
  property_count: 1
  slug: graphiant-v1-sites-site-id-circuits-get-response
- name: v1SitesSiteIdDevicesGetResponse
  property_count: 1
  slug: graphiant-v1-sites-site-id-devices-get-response
- name: v1SoftwareAutoUpgradeDefaultGetResponse
  property_count: 2
  slug: graphiant-v1-software-auto-upgrade-default-get-response
- name: v1SoftwareAutoUpgradeDefaultPutRequest
  property_count: 2
  slug: graphiant-v1-software-auto-upgrade-default-put-request
- name: v1SoftwareRolloutsPostResponse
  property_count: 1
  slug: graphiant-v1-software-rollouts-post-response
- name: v1SoftwareRolloutsPutRequest
  property_count: 2
  slug: graphiant-v1-software-rollouts-put-request
- name: v1SoftwareRolloutsSchedulePostRequest
  property_count: 3
  slug: graphiant-v1-software-rollouts-schedule-post-request
- name: v1SoftwareRunningSummaryGetResponse
  property_count: 1
  slug: graphiant-v1-software-running-summary-get-response
- name: v1TalkersDeviceDeviceIdTopPostRequest
  property_count: 2
  slug: graphiant-v1-talkers-device-device-id-top-post-request
- name: v1TalkersSiteSiteIdTopPostRequest
  property_count: 2
  slug: graphiant-v1-talkers-site-site-id-top-post-request
- name: v1TempPasswordPutRequest
  property_count: 4
  slug: graphiant-v1-temp-password-put-request
- name: v1TempPasswordPutResponse
  property_count: 0
  slug: graphiant-v1-temp-password-put-response
- name: v1TroubleshootingDeviceDeviceIdPostResponse
  property_count: 11
  slug: graphiant-v1-troubleshooting-device-device-id-post-response
- name: v1TroubleshootingEnterprisePostRequest
  property_count: 2
  slug: graphiant-v1-troubleshooting-enterprise-post-request
- name: v1TroubleshootingFilterGetResponse
  property_count: 5
  slug: graphiant-v1-troubleshooting-filter-get-response
- name: v1TroubleshootingSiteConnectivityStatusGetResponse
  property_count: 1
  slug: graphiant-v1-troubleshooting-site-connectivity-status-get-response
- name: v1TroubleshootingSiteSiteIdGetResponse
  property_count: 3
  slug: graphiant-v1-troubleshooting-site-site-id-get-response
- name: v1TroubleshootingTopSitesByAlertsPostResponse
  property_count: 3
  slug: graphiant-v1-troubleshooting-top-sites-by-alerts-post-response
- name: v1UsersEmailPasswordPatchRequest
  property_count: 1
  slug: graphiant-v1-users-email-password-patch-request
- name: v1UsersGetResponse
  property_count: 1
  slug: graphiant-v1-users-get-response
- name: v1UsersIdEnterprisesGetResponse
  property_count: 1
  slug: graphiant-v1-users-id-enterprises-get-response
- name: v1UsersPasswordsExpirePostRequest
  property_count: 1
  slug: graphiant-v1-users-passwords-expire-post-request
- name: v1UsersPasswordsExpirePostResponse
  property_count: 3
  slug: graphiant-v1-users-passwords-expire-post-response
- name: v1UsersPutRequest
  property_count: 5
  slug: graphiant-v1-users-put-request
- name: v1VersionPostRequest
  property_count: 3
  slug: graphiant-v1-version-post-request
- name: v1VersionPostResponse
  property_count: 1
  slug: graphiant-v1-version-post-response
- name: v1ZonesGetResponse
  property_count: 2
  slug: graphiant-v1-zones-get-response
- name: v1ZtagentAgentsGetResponse
  property_count: 2
  slug: graphiant-v1-ztagent-agents-get-response
- name: v1ZtagentBindingsGetResponse
  property_count: 3
  slug: graphiant-v1-ztagent-bindings-get-response
- name: v1ZtagentBindingsPutRequest
  property_count: 3
  slug: graphiant-v1-ztagent-bindings-put-request
- name: v1ZtagentBindingsPutResponse
  property_count: 0
  slug: graphiant-v1-ztagent-bindings-put-response
- name: v2AckCreateupdatePostRequest
  property_count: 2
  slug: graphiant-v2-ack-createupdate-post-request
- name: v2AckCreateupdatePostResponse
  property_count: 0
  slug: graphiant-v2-ack-createupdate-post-response
- name: v2AggregatedNotificationEnableDisablePostRequest
  property_count: 1
  slug: graphiant-v2-aggregated-notification-enable-disable-post-request
- name: v2AggregatedNotificationEnableDisablePostResponse
  property_count: 0
  slug: graphiant-v2-aggregated-notification-enable-disable-post-response
- name: v2AggregatedNotificationGetStateGetResponse
  property_count: 1
  slug: graphiant-v2-aggregated-notification-get-state-get-response
- name: v2AllowlistByEnterpriseGetResponse
  property_count: 1
  slug: graphiant-v2-allowlist-by-enterprise-get-response
- name: v2AllowlistCreatePostRequest
  property_count: 2
  slug: graphiant-v2-allowlist-create-post-request
- name: v2AllowlistCreatePostResponse
  property_count: 0
  slug: graphiant-v2-allowlist-create-post-response
- name: v2AllowlistDeletebyalertidAlertIdDeleteResponse
  property_count: 0
  slug: graphiant-v2-allowlist-deletebyalertid-alert-id-delete-response
- name: v2AllowlistDeletebyentityidEntityIdDeleteResponse
  property_count: 0
  slug: graphiant-v2-allowlist-deletebyentityid-entity-id-delete-response
- name: v2AllowlistRuleIdGetResponse
  property_count: 1
  slug: graphiant-v2-allowlist-rule-id-get-response
- name: v2AssistantAddToConversationPostRequest
  property_count: 2
  slug: graphiant-v2-assistant-add-to-conversation-post-request
- name: v2AssistantAddToConversationPostResponse
  property_count: 9
  slug: graphiant-v2-assistant-add-to-conversation-post-response
- name: v2AssistantGetConversationDetailsPostRequest
  property_count: 3
  slug: graphiant-v2-assistant-get-conversation-details-post-request
- name: v2AssistantGetConversationDetailsPostResponse
  property_count: 3
  slug: graphiant-v2-assistant-get-conversation-details-post-response
- name: v2AssistantGetConversationsPostResponse
  property_count: 2
  slug: graphiant-v2-assistant-get-conversations-post-response
- name: v2AssistantUpdateConversationNamePostRequest
  property_count: 2
  slug: graphiant-v2-assistant-update-conversation-name-post-request
- name: v2AssuranceCreateUserReportPostRequest
  property_count: 7
  slug: graphiant-v2-assurance-create-user-report-post-request
- name: v2AssuranceTopologyClientSessionsPostRequest
  property_count: 9
  slug: graphiant-v2-assurance-topology-client-sessions-post-request
- name: v2AssuranceTopologyClientSummariesPostRequest
  property_count: 8
  slug: graphiant-v2-assurance-topology-client-summaries-post-request
- name: v2AssuranceTopologyInventoryPostResponse
  property_count: 5
  slug: graphiant-v2-assurance-topology-inventory-post-response
- name: v2AssuranceTopologyOverviewPostRequest
  property_count: 10
  slug: graphiant-v2-assurance-topology-overview-post-request
- name: v2AssuranceTopologySiteSummariesPostRequest
  property_count: 7
  slug: graphiant-v2-assurance-topology-site-summaries-post-request
- name: v2AuditLogsPostRequest
  property_count: 5
  slug: graphiant-v2-audit-logs-post-request
- name: v2AuditLogsPostResponse
  property_count: 3
  slug: graphiant-v2-audit-logs-post-response
- name: v2ChildalertlistPostRequest
  property_count: 1
  slug: graphiant-v2-childalertlist-post-request
- name: v2ExtranetLanSegmentsUsageTopPostRequest
  property_count: 4
  slug: graphiant-v2-extranet-lan-segments-usage-top-post-request
- name: v2ExtranetServiceOvertimeConsumptionPostRequest
  property_count: 7
  slug: graphiant-v2-extranet-service-overtime-consumption-post-request
- name: v2ExtranetSitesConsumptionOverviewPostRequest
  property_count: 8
  slug: graphiant-v2-extranet-sites-consumption-overview-post-request
- name: v2ExtranetSitesUsagePostRequest
  property_count: 8
  slug: graphiant-v2-extranet-sites-usage-post-request
- name: v2ExtranetsMonitoringConsumersPostRequest
  property_count: 1
  slug: graphiant-v2-extranets-monitoring-consumers-post-request
- name: v2ExtranetsMonitoringConsumersPostResponse
  property_count: 1
  slug: graphiant-v2-extranets-monitoring-consumers-post-response
- name: v2IntegrationGetallEnterpriseIdGetResponse
  property_count: 1
  slug: graphiant-v2-integration-getall-enterprise-id-get-response
- name: v2IntegrationIntegrationIdDeleteResponse
  property_count: 0
  slug: graphiant-v2-integration-integration-id-delete-response
- name: v2IntegrationIntegrationIdPutRequest
  property_count: 1
  slug: graphiant-v2-integration-integration-id-put-request
- name: v2IntegrationIntegrationIdPutResponse
  property_count: 0
  slug: graphiant-v2-integration-integration-id-put-response
- name: v2IntegrationPostRequest
  property_count: 1
  slug: graphiant-v2-integration-post-request
- name: v2IntegrationPostResponse
  property_count: 1
  slug: graphiant-v2-integration-post-response
- name: v2MonitoringExtranetLogDetailsPostRequest
  property_count: 3
  slug: graphiant-v2-monitoring-extranet-log-details-post-request
- name: v2MonitoringExtranetStatusDetailsGetResponse
  property_count: 4
  slug: graphiant-v2-monitoring-extranet-status-details-get-response
- name: v2MonitoringQueueInstantPostRequest
  property_count: 5
  slug: graphiant-v2-monitoring-queue-instant-post-request
- name: v2NotificationCreatePostRequest
  property_count: 2
  slug: graphiant-v2-notification-create-post-request
- name: v2NotificationCreatePostResponse
  property_count: 0
  slug: graphiant-v2-notification-create-post-response
- name: v2NotificationDeletePostRequest
  property_count: 1
  slug: graphiant-v2-notification-delete-post-request
- name: v2NotificationDeletePostResponse
  property_count: 0
  slug: graphiant-v2-notification-delete-post-response
- name: v2NotificationEnabledisablePostRequest
  property_count: 2
  slug: graphiant-v2-notification-enabledisable-post-request
- name: v2NotificationUpdatePostRequest
  property_count: 2
  slug: graphiant-v2-notification-update-post-request
- name: v2NotificationlistPostRequest
  property_count: 1
  slug: graphiant-v2-notificationlist-post-request
- name: v2NotificationlistPostResponse
  property_count: 1
  slug: graphiant-v2-notificationlist-post-response
- name: v2NotificationmutelistCreatePostRequest
  property_count: 2
  slug: graphiant-v2-notificationmutelist-create-post-request
- name: v2NotificationmutelistCreatePostResponse
  property_count: 0
  slug: graphiant-v2-notificationmutelist-create-post-response
- name: v2NotificationmutelistDeletebyalertidAlertIdDeleteResponse
  property_count: 0
  slug: graphiant-v2-notificationmutelist-deletebyalertid-alert-id-delete-response
- name: v2NotificationmutelistDeletebyentityidEntityIdDeleteResponse
  property_count: 0
  slug: graphiant-v2-notificationmutelist-deletebyentityid-entity-id-delete-response
- name: v2NotificationmutelistRuleIdGetResponse
  property_count: 1
  slug: graphiant-v2-notificationmutelist-rule-id-get-response
- name: v2ParentalertlistPostRequest
  property_count: 1
  slug: graphiant-v2-parentalertlist-post-request
- name: v2ParentalertlistPostResponse
  property_count: 1
  slug: graphiant-v2-parentalertlist-post-response
- name: v2RuleEnabledisablePostRequest
  property_count: 2
  slug: graphiant-v2-rule-enabledisable-post-request
- name: v2RuleEnabledisablePostResponse
  property_count: 0
  slug: graphiant-v2-rule-enabledisable-post-response
- name: v2RulelistPostRequest
  property_count: 0
  slug: graphiant-v2-rulelist-post-request
- name: v2RulelistPostResponse
  property_count: 1
  slug: graphiant-v2-rulelist-post-response
- name: v2SiteSiteIdLanSegmentsPostResponse
  property_count: 1
  slug: graphiant-v2-site-site-id-lan-segments-post-response
- name: v2SiteSiteIdTopologyPostRequest
  property_count: 2
  slug: graphiant-v2-site-site-id-topology-post-request
- name: v2SiteSiteIdTopologyPostResponse
  property_count: 3
  slug: graphiant-v2-site-site-id-topology-post-response
jsonld:
- class_count: 120
  name: Graphiant Context
  property_count: 282
  slug: graphiant-context
layout: provider
modified: '2026-09-16'
name: Graphiant
nav: Providers
network: true
overview: 'Graphiant publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 66 APIs, including Account API, Ack API, Activity API, and 63 more. Tagged areas include Networking, Network as a Service, NaaS, Connectivity, and SD-WAN.


  The Graphiant catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Graphiant''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 56 more developer resources.'
plans:
- name: Graphiant Plans Pricing
  plan_count: 0
  slug: graphiant-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Graphiant Rate Limits
  slug: graphiant-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Graphiant API Rules
  rule_count: 14
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 4
  slug: graphiant-rules
score:
  band: exemplar
  composite: 66.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    - against: base
      contribution: 4.24
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 57.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.84
  coverage:
    artifact_dirs: 43
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 68.8
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 61.9
  open_source:
    applies: true
    score: 100.0
  previous_composite: 66.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 66
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/graphiant/graphiant-2026-08-07T165827.png
security:
- kind: authentication
  name: Graphiant Authentication
  slug: graphiant-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Graphiant Domain Security
  slug: graphiant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Graphiant Trust Center
  slug: graphiant-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 5
skills:
- name: graphiant-authenticate-and-scope
  slug: graphiant-authenticate-and-scope
  url: https://artifacts.apis.io/graphiant/skills/graphiant-authenticate-and-scope.md
- name: graphiant-inventory-network
  slug: graphiant-inventory-network
  url: https://artifacts.apis.io/graphiant/skills/graphiant-inventory-network.md
- name: graphiant-plan-software-rollout
  slug: graphiant-plan-software-rollout
  url: https://artifacts.apis.io/graphiant/skills/graphiant-plan-software-rollout.md
- name: graphiant-push-device-config
  slug: graphiant-push-device-config
  url: https://artifacts.apis.io/graphiant/skills/graphiant-push-device-config.md
- name: graphiant-triage-alarms
  slug: graphiant-triage-alarms
  url: https://artifacts.apis.io/graphiant/skills/graphiant-triage-alarms.md
slug: graphiant
tags:
- Networking
- Network as a Service
- NaaS
- Connectivity
- SD-WAN
- Cloud Networking
- Zero Trust
- Network Security
- Data Sovereignty
- Observability
- Infrastructure
- Automation
website: https://www.graphiant.com/
---
