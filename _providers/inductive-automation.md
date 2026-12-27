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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 25.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 349
  human_in_the_loop: 9
  name: Inductive Automation Agentic Access
  operation_count: 673
  slug: inductive-automation-agentic-access
  summary_line: 673 operations · 349 acting · 9 human-in-the-loop
api_count: 1
apis:
- description: The Ignition Gateway REST API (available in Ignition 8.3+) provides an OpenAPI- compliant HTTP interface to Gateway configuration resources including tags, projects, modules, device connections, and h
  name: Ignition Gateway REST API
  slug: ignition-gateway-rest-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Access control configuration
  name: Inductive Automation Access Control API
  slug: inductive-automation-access-control-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: EAM agent group management
  name: Inductive Automation Agent Group API
  slug: inductive-automation-agent-group-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: EAM agent management
  name: Inductive Automation Agent Management API
  slug: inductive-automation-agent-management-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Alarm journal resource management
  name: Inductive Automation Alarm Journal Resources API
  slug: inductive-automation-alarm-journal-resources-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Alarm notification profile management
  name: Inductive Automation Alarm Notification Profile API
  slug: inductive-automation-alarm-notification-profile-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: API token authentication
  name: Inductive Automation API Token API
  slug: inductive-automation-api-token-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Audit log access
  name: Inductive Automation Audit API
  slug: inductive-automation-audit-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Script invocation endpoints
  name: Inductive Automation Call Script API
  slug: inductive-automation-call-script-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: TLS/SSL certificate management
  name: Inductive Automation Certificate Management API
  slug: inductive-automation-certificate-management-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Charts module information
  name: Inductive Automation Charts Info API
  slug: inductive-automation-charts-info-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Client PKI certificate management
  name: Inductive Automation Client Pki Certificate Management API
  slug: inductive-automation-client-pki-certificate-management-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Alarm configuration resources
  name: Inductive Automation Config Alarm API
  slug: inductive-automation-config-alarm-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: API token configuration
  name: Inductive Automation Config API Token API
  slug: inductive-automation-config-api-token-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Audit profile configuration
  name: Inductive Automation Config Audit Profiles API
  slug: inductive-automation-config-audit-profiles-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Database connection configuration
  name: Inductive Automation Config Databases API
  slug: inductive-automation-config-databases-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Edge system properties
  name: Inductive Automation Config Edge System Properties API
  slug: inductive-automation-config-edge-system-properties-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Email profile configuration
  name: Inductive Automation Config Email Profile API
  slug: inductive-automation-config-email-profile-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Gateway network configuration
  name: Inductive Automation Config Gateway Network API
  slug: inductive-automation-config-gateway-network-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Identity provider configuration
  name: Inductive Automation Config Identity Provider API
  slug: inductive-automation-config-identity-provider-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Keyboard layout configuration
  name: Inductive Automation Config Keyboard Layouts API
  slug: inductive-automation-config-keyboard-layouts-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Local system properties
  name: Inductive Automation Config Local System Properties API
  slug: inductive-automation-config-local-system-properties-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: General configuration management
  name: Inductive Automation Config Management API
  slug: inductive-automation-config-management-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Metrics dashboard configuration
  name: Inductive Automation Config Metrics Dashboard API
  slug: inductive-automation-config-metrics-dashboard-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: OAuth2 client configuration
  name: Inductive Automation Config Oauth2 Client API
  slug: inductive-automation-config-oauth2-client-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Perspective module branding configuration
  name: Inductive Automation Config Perspective Branding API
  slug: inductive-automation-config-perspective-branding-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Perspective font configuration
  name: Inductive Automation Config Perspective Fonts API
  slug: inductive-automation-config-perspective-fonts-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Perspective icon library configuration
  name: Inductive Automation Config Perspective Icons API
  slug: inductive-automation-config-perspective-icons-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Perspective theme configuration
  name: Inductive Automation Config Perspective Themes API
  slug: inductive-automation-config-perspective-themes-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Secret provider configuration
  name: Inductive Automation Config Secret Provider API
  slug: inductive-automation-config-secret-provider-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Security zone level configuration
  name: Inductive Automation Config Security Levels API
  slug: inductive-automation-config-security-levels-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Security properties configuration
  name: Inductive Automation Config Security Properties API
  slug: inductive-automation-config-security-properties-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Security zone configuration
  name: Inductive Automation Config Security Zone API
  slug: inductive-automation-config-security-zone-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Store-and-forward configuration
  name: Inductive Automation Config Store Forward API
  slug: inductive-automation-config-store-forward-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: System properties configuration
  name: Inductive Automation Config System Properties API
  slug: inductive-automation-config-system-properties-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Tag provider configuration
  name: Inductive Automation Config Tag Provider API
  slug: inductive-automation-config-tag-provider-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Translation configuration
  name: Inductive Automation Config Translations API
  slug: inductive-automation-config-translations-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: User source configuration
  name: Inductive Automation Config User Source API
  slug: inductive-automation-config-user-source-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Data synchronization
  name: Inductive Automation Data Syncs API
  slug: inductive-automation-data-syncs-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Designer session management
  name: Inductive Automation Designer Sessions API
  slug: inductive-automation-designer-sessions-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Device connection management
  name: Inductive Automation Device API
  slug: inductive-automation-device-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Enterprise Administration Module task management
  name: Inductive Automation Eam Tasks API
  slug: inductive-automation-eam-tasks-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Encryption utilities
  name: Inductive Automation Encryption API
  slug: inductive-automation-encryption-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Generic entity management
  name: Inductive Automation Entity API
  slug: inductive-automation-entity-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Event threshold configuration
  name: Inductive Automation Event Thresholds API
  slug: inductive-automation-event-thresholds-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Thread pool executor management
  name: Inductive Automation Executors API
  slug: inductive-automation-executors-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Gateway backup and restore
  name: Inductive Automation Gateway Backups API
  slug: inductive-automation-gateway-backups-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Gateway information
  name: Inductive Automation Gateway Info API
  slug: inductive-automation-gateway-info-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Gateway network topology
  name: Inductive Automation Gateway Network API
  slug: inductive-automation-gateway-network-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Gateway script execution
  name: Inductive Automation Gateway Scripts API
  slug: inductive-automation-gateway-scripts-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: General alarm settings
  name: Inductive Automation General Alarm Settings API
  slug: inductive-automation-general-alarm-settings-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: The general API from Inductive Automation — 3 operation(s) for general.
  name: Inductive Automation General API
  slug: inductive-automation-general-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: User group information
  name: Inductive Automation Groups Info API
  slug: inductive-automation-groups-info-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Tag historian configuration
  name: Inductive Automation Historian Config API
  slug: inductive-automation-historian-config-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Ignition Launcher operations
  name: Inductive Automation Launcher API
  slug: inductive-automation-launcher-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: License activation management
  name: Inductive Automation License Activation API
  slug: inductive-automation-license-activation-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: License management operations
  name: Inductive Automation License Management API
  slug: inductive-automation-license-management-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: License status information
  name: Inductive Automation License Status API
  slug: inductive-automation-license-status-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Local device management
  name: Inductive Automation local devices API
  slug: inductive-automation-local-devices-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Logging configuration
  name: Inductive Automation Logging API
  slug: inductive-automation-logging-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Managed tag provider operations
  name: Inductive Automation Managed Tag Provider API
  slug: inductive-automation-managed-tag-provider-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Module certificate management
  name: Inductive Automation Module Certificate API
  slug: inductive-automation-module-certificate-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Module EULA acceptance
  name: Inductive Automation Module Eula API
  slug: inductive-automation-module-eula-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Module settings configuration
  name: Inductive Automation Module Settings API
  slug: inductive-automation-module-settings-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Installed module management
  name: Inductive Automation Modules API
  slug: inductive-automation-modules-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: OPC connection management
  name: Inductive Automation opc connection API
  slug: inductive-automation-opc-connection-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Gateway overview and status
  name: Inductive Automation Overview API
  slug: inductive-automation-overview-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Perspective module session management
  name: Inductive Automation Perspective Sessions API
  slug: inductive-automation-perspective-sessions-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Alarm notification pipeline status
  name: Inductive Automation Pipeline Status API
  slug: inductive-automation-pipeline-status-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Ignition project management
  name: Inductive Automation Projects API
  slug: inductive-automation-projects-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Quick-start setup wizard
  name: Inductive Automation Quickstart API
  slug: inductive-automation-quickstart-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Gateway redundancy configuration
  name: Inductive Automation Redundancy API
  slug: inductive-automation-redundancy-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Remote Gateway upgrade operations
  name: Inductive Automation Remote Upgrade API
  slug: inductive-automation-remote-upgrade-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Reporting module information
  name: Inductive Automation Reports Info API
  slug: inductive-automation-reports-info-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Gateway restart task management
  name: Inductive Automation Restart Tasks API
  slug: inductive-automation-restart-tasks-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Alarm roster configuration
  name: Inductive Automation Roster Config API
  slug: inductive-automation-roster-config-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Running script monitoring
  name: Inductive Automation Running Scripts API
  slug: inductive-automation-running-scripts-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Secret provider management
  name: Inductive Automation Secret Providers API
  slug: inductive-automation-secret-providers-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: OPC UA server configuration
  name: Inductive Automation Server API
  slug: inductive-automation-server-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Server PKI certificate management
  name: Inductive Automation Server Pki Certificate Management API
  slug: inductive-automation-server-pki-certificate-management-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Service connector configuration
  name: Inductive Automation Service Connectors API
  slug: inductive-automation-service-connectors-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Sequential Function Chart configuration
  name: Inductive Automation Sfc Config API
  slug: inductive-automation-sfc-config-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Storage configuration
  name: Inductive Automation Storage API
  slug: inductive-automation-storage-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Data stream information
  name: Inductive Automation Streams Info API
  slug: inductive-automation-streams-info-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: System performance metrics
  name: Inductive Automation System Performance API
  slug: inductive-automation-system-performance-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: JVM thread diagnostics
  name: Inductive Automation Thread Diagnostics API
  slug: inductive-automation-thread-diagnostics-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: SCIM 2.0 user and group management
  name: Inductive Automation User Management SCIM API
  slug: inductive-automation-user-management-scim-api
- baseURL: https://{gateway-host}:8088/api
  baseurl_source: declared
  description: Vision module client sessions
  name: Inductive Automation Vision Sessions API
  slug: inductive-automation-vision-sessions-api
artifact_total: 194
collections:
- collection_type: open
  name: Ignition Gateway REST access-control API
  slug: open-inductive-automation-access-control-api
- collection_type: open
  name: Ignition Gateway REST access-control agent-group API
  slug: open-inductive-automation-agent-group-api
- collection_type: open
  name: Ignition Gateway REST access-control agent-management API
  slug: open-inductive-automation-agent-management-api
- collection_type: open
  name: Ignition Gateway REST access-control alarm-journal-resources API
  slug: open-inductive-automation-alarm-journal-resources-api
- collection_type: open
  name: Ignition Gateway REST access-control alarm-notification-profile API
  slug: open-inductive-automation-alarm-notification-profile-api
- collection_type: open
  name: Ignition Gateway REST access-control api-token API
  slug: open-inductive-automation-api-token-api
- collection_type: open
  name: Ignition Gateway REST access-control audit API
  slug: open-inductive-automation-audit-api
- collection_type: open
  name: Ignition Gateway REST access-control call-script API
  slug: open-inductive-automation-call-script-api
- collection_type: open
  name: Ignition Gateway REST access-control certificate-management API
  slug: open-inductive-automation-certificate-management-api
- collection_type: open
  name: Ignition Gateway REST access-control charts-info API
  slug: open-inductive-automation-charts-info-api
- collection_type: open
  name: Ignition Gateway REST access-control client-pki-certificate-management API
  slug: open-inductive-automation-client-pki-certificate-management-api
- collection_type: open
  name: Ignition Gateway REST access-control config-alarm API
  slug: open-inductive-automation-config-alarm-api
- collection_type: open
  name: Ignition Gateway REST access-control config-api-token API
  slug: open-inductive-automation-config-api-token-api
- collection_type: open
  name: Ignition Gateway REST access-control config-audit-profiles API
  slug: open-inductive-automation-config-audit-profiles-api
- collection_type: open
  name: Ignition Gateway REST access-control config-databases API
  slug: open-inductive-automation-config-databases-api
- collection_type: open
  name: Ignition Gateway REST access-control config-edge-system-properties API
  slug: open-inductive-automation-config-edge-system-properties-api
- collection_type: open
  name: Ignition Gateway REST access-control config-email-profile API
  slug: open-inductive-automation-config-email-profile-api
- collection_type: open
  name: Ignition Gateway REST access-control config-gateway-network API
  slug: open-inductive-automation-config-gateway-network-api
- collection_type: open
  name: Ignition Gateway REST access-control config-identity-provider API
  slug: open-inductive-automation-config-identity-provider-api
- collection_type: open
  name: Ignition Gateway REST access-control config-keyboard-layouts API
  slug: open-inductive-automation-config-keyboard-layouts-api
- collection_type: open
  name: Ignition Gateway REST access-control config-local-system-properties API
  slug: open-inductive-automation-config-local-system-properties-api
- collection_type: open
  name: Ignition Gateway REST access-control config-management API
  slug: open-inductive-automation-config-management-api
- collection_type: open
  name: Ignition Gateway REST access-control config-metrics-dashboard API
  slug: open-inductive-automation-config-metrics-dashboard-api
- collection_type: open
  name: Ignition Gateway REST access-control config-oauth2-client API
  slug: open-inductive-automation-config-oauth2-client-api
- collection_type: open
  name: Ignition Gateway REST access-control config-perspective-branding API
  slug: open-inductive-automation-config-perspective-branding-api
- collection_type: open
  name: Ignition Gateway REST access-control config-perspective-fonts API
  slug: open-inductive-automation-config-perspective-fonts-api
- collection_type: open
  name: Ignition Gateway REST access-control config-perspective-icons API
  slug: open-inductive-automation-config-perspective-icons-api
- collection_type: open
  name: Ignition Gateway REST access-control config-perspective-themes API
  slug: open-inductive-automation-config-perspective-themes-api
- collection_type: open
  name: Ignition Gateway REST access-control config-secret-provider API
  slug: open-inductive-automation-config-secret-provider-api
- collection_type: open
  name: Ignition Gateway REST access-control config-security-levels API
  slug: open-inductive-automation-config-security-levels-api
- collection_type: open
  name: Ignition Gateway REST access-control config-security-properties API
  slug: open-inductive-automation-config-security-properties-api
- collection_type: open
  name: Ignition Gateway REST access-control config-security-zone API
  slug: open-inductive-automation-config-security-zone-api
- collection_type: open
  name: Ignition Gateway REST access-control config-store-forward API
  slug: open-inductive-automation-config-store-forward-api
- collection_type: open
  name: Ignition Gateway REST access-control config-system-properties API
  slug: open-inductive-automation-config-system-properties-api
- collection_type: open
  name: Ignition Gateway REST access-control config-tag-provider API
  slug: open-inductive-automation-config-tag-provider-api
- collection_type: open
  name: Ignition Gateway REST access-control config-translations API
  slug: open-inductive-automation-config-translations-api
- collection_type: open
  name: Ignition Gateway REST access-control config-user-source API
  slug: open-inductive-automation-config-user-source-api
- collection_type: open
  name: Ignition Gateway REST access-control data-syncs API
  slug: open-inductive-automation-data-syncs-api
- collection_type: open
  name: Ignition Gateway REST access-control designer-sessions API
  slug: open-inductive-automation-designer-sessions-api
- collection_type: open
  name: Ignition Gateway REST access-control device API
  slug: open-inductive-automation-device-api
- collection_type: open
  name: Ignition Gateway REST access-control eam-tasks API
  slug: open-inductive-automation-eam-tasks-api
- collection_type: open
  name: Ignition Gateway REST access-control encryption API
  slug: open-inductive-automation-encryption-api
- collection_type: open
  name: Ignition Gateway REST access-control entity API
  slug: open-inductive-automation-entity-api
- collection_type: open
  name: Ignition Gateway REST access-control event-thresholds API
  slug: open-inductive-automation-event-thresholds-api
- collection_type: open
  name: Ignition Gateway REST access-control executors API
  slug: open-inductive-automation-executors-api
- collection_type: open
  name: Ignition Gateway REST access-control gateway-backups API
  slug: open-inductive-automation-gateway-backups-api
- collection_type: open
  name: Ignition Gateway REST access-control gateway-info API
  slug: open-inductive-automation-gateway-info-api
- collection_type: open
  name: Ignition Gateway REST access-control gateway-network API
  slug: open-inductive-automation-gateway-network-api
- collection_type: open
  name: Ignition Gateway REST access-control gateway-scripts API
  slug: open-inductive-automation-gateway-scripts-api
- collection_type: open
  name: Ignition Gateway REST access-control general-alarm-settings API
  slug: open-inductive-automation-general-alarm-settings-api
- collection_type: open
  name: Ignition Gateway REST access-control general API
  slug: open-inductive-automation-general-api
- collection_type: open
  name: Ignition Gateway REST access-control groups-info API
  slug: open-inductive-automation-groups-info-api
- collection_type: open
  name: Ignition Gateway REST access-control historian-config API
  slug: open-inductive-automation-historian-config-api
- collection_type: open
  name: Ignition Gateway REST access-control launcher API
  slug: open-inductive-automation-launcher-api
- collection_type: open
  name: Ignition Gateway REST access-control license-activation API
  slug: open-inductive-automation-license-activation-api
- collection_type: open
  name: Ignition Gateway REST access-control license-management API
  slug: open-inductive-automation-license-management-api
- collection_type: open
  name: Ignition Gateway REST access-control license-status API
  slug: open-inductive-automation-license-status-api
- collection_type: open
  name: Ignition Gateway REST access-control local devices API
  slug: open-inductive-automation-local-devices-api
- collection_type: open
  name: Ignition Gateway REST access-control logging API
  slug: open-inductive-automation-logging-api
- collection_type: open
  name: Ignition Gateway REST access-control managed-tag-provider API
  slug: open-inductive-automation-managed-tag-provider-api
- collection_type: open
  name: Ignition Gateway REST access-control module-certificate API
  slug: open-inductive-automation-module-certificate-api
- collection_type: open
  name: Ignition Gateway REST access-control module-eula API
  slug: open-inductive-automation-module-eula-api
- collection_type: open
  name: Ignition Gateway REST access-control module-settings API
  slug: open-inductive-automation-module-settings-api
- collection_type: open
  name: Ignition Gateway REST access-control modules API
  slug: open-inductive-automation-modules-api
- collection_type: open
  name: Ignition Gateway REST access-control opc connection API
  slug: open-inductive-automation-opc-connection-api
- collection_type: open
  name: Ignition Gateway REST access-control overview API
  slug: open-inductive-automation-overview-api
- collection_type: open
  name: Ignition Gateway REST access-control perspective-sessions API
  slug: open-inductive-automation-perspective-sessions-api
- collection_type: open
  name: Ignition Gateway REST access-control pipeline-status API
  slug: open-inductive-automation-pipeline-status-api
- collection_type: open
  name: Ignition Gateway REST access-control projects API
  slug: open-inductive-automation-projects-api
- collection_type: open
  name: Ignition Gateway REST access-control quickstart API
  slug: open-inductive-automation-quickstart-api
- collection_type: open
  name: Ignition Gateway REST access-control redundancy API
  slug: open-inductive-automation-redundancy-api
- collection_type: open
  name: Ignition Gateway REST access-control remote-upgrade API
  slug: open-inductive-automation-remote-upgrade-api
- collection_type: open
  name: Ignition Gateway REST access-control reports-info API
  slug: open-inductive-automation-reports-info-api
- collection_type: open
  name: Ignition Gateway REST access-control restart-tasks API
  slug: open-inductive-automation-restart-tasks-api
- collection_type: open
  name: Ignition Gateway REST access-control roster-config API
  slug: open-inductive-automation-roster-config-api
- collection_type: open
  name: Ignition Gateway REST access-control running-scripts API
  slug: open-inductive-automation-running-scripts-api
- collection_type: open
  name: Ignition Gateway REST access-control secret-providers API
  slug: open-inductive-automation-secret-providers-api
- collection_type: open
  name: Ignition Gateway REST access-control server API
  slug: open-inductive-automation-server-api
- collection_type: open
  name: Ignition Gateway REST access-control server-pki-certificate-management API
  slug: open-inductive-automation-server-pki-certificate-management-api
- collection_type: open
  name: Ignition Gateway REST access-control service-connectors API
  slug: open-inductive-automation-service-connectors-api
- collection_type: open
  name: Ignition Gateway REST access-control sfc-config API
  slug: open-inductive-automation-sfc-config-api
- collection_type: open
  name: Ignition Gateway REST access-control storage API
  slug: open-inductive-automation-storage-api
- collection_type: open
  name: Ignition Gateway REST access-control streams-info API
  slug: open-inductive-automation-streams-info-api
- collection_type: open
  name: Ignition Gateway REST access-control system-performance API
  slug: open-inductive-automation-system-performance-api
- collection_type: open
  name: Ignition Gateway REST access-control thread-diagnostics API
  slug: open-inductive-automation-thread-diagnostics-api
- collection_type: open
  name: Ignition Gateway REST access-control user-management-scim API
  slug: open-inductive-automation-user-management-scim-api
- collection_type: open
  name: Ignition Gateway REST access-control vision-sessions API
  slug: open-inductive-automation-vision-sessions-api
common:
- group: company
  title: ''
  type: Blog
  url: https://inductiveautomation.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://inductiveautomation.com/blog/rss.xml
- group: commercial
  href: https://artifacts.apis.io/inductive-automation/plans/inductive-automation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inductive-automation-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/inductive-automation/capabilities/inductive-automation-capability-edges.yml
  title: Inductive Automation Business Capability Map
  type: CapabilityMap
  url: capabilities/inductive-automation-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/inductive-automation/agentic-access/inductive-automation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inductive-automation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/inductive-automation/security/inductive-automation-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inductive-automation-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inductive-automation/security/inductive-automation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inductive-automation-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inductive-automation/security/inductive-automation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inductive-automation-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/inductive-automation/authentication/inductive-automation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inductive-automation-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://inductiveautomation.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.docs.inductiveautomation.com/
- group: start
  title: ''
  type: Portal
  url: https://inductiveautomation.com/moduleshowcase/api-docs
- group: company
  title: ''
  type: Blog
  url: https://inductiveautomation.com/resources/article
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inductiveautomation
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/inductive-automation
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@InductiveAutomation
- group: commercial
  title: ''
  type: Pricing
  url: https://inductiveautomation.com/pricing/
- group: company
  title: ''
  type: About
  url: https://inductiveautomation.com/about-inductive-automation
- group: operate
  title: ''
  type: Support
  url: https://support.inductiveautomation.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://inductiveautomation.com/ignition/trial/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/inductiveautomation/ignition-module-starter
created: '2026-06-05'
description: Inductive Automation is the developer of Ignition, an industrial application platform used for SCADA, HMI, MES, and IIoT deployments across manufacturing, utilities, and infrastructure. Ignition 8.3 exposes an OpenAPI-compliant REST API through its Gateway that provides programmatic access to configuration, tags, projects, and modules, enabling containerized and cloud-native industrial automation deployments.
examples:
- key_count: 2
  name: Inductive Automation Create Database Connection Example
  slug: inductive-automation-create-database-connection-example
- key_count: 2
  name: Inductive Automation Gateway Info Example
  slug: inductive-automation-gateway-info-example
- key_count: 2
  name: Inductive Automation List Projects Example
  slug: inductive-automation-list-projects-example
finops:
- has_sources: true
  method: derived
  name: Inductive Automation Finops
  primary_unit: '% of software retail price'
  service_category: ''
  slug: inductive-automation-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/inductive-automation.png
json_schemas:
- name: GatewayInfo
  property_count: 7
  slug: inductive-automation-gateway-info
- name: ResourceRecord
  property_count: 7
  slug: inductive-automation-resource-record
- name: ScimUser
  property_count: 12
  slug: inductive-automation-scim-user
json_structures:
- name: Inductive Automation Gateway Info Structure
  property_count: 0
  slug: inductive-automation-gateway-info-structure
- name: Inductive Automation Resource Record Structure
  property_count: 0
  slug: inductive-automation-resource-record-structure
jsonld:
- class_count: 34
  name: Inductive Automation Context
  property_count: 19
  slug: inductive-automation-context
layout: provider
modified: '2026-10-06'
name: Inductive Automation
nav: Providers
network: true
overview: 'Inductive Automation publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 88 APIs, including Access Control API, Agent Group API, Agent Management API, and 85 more. Tagged areas include SCADA, HMI, Manufacturing, Industrial IoT, and Industrial Automation.


  The Inductive Automation catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Inductive Automation''s developer surface includes engineering blog, authentication, documentation, developer portal, YouTube channel, pricing, support, and 14 more developer resources.'
plans:
- name: Inductive Automation Plans Pricing
  plan_count: 4
  slug: inductive-automation-plans-pricing
- name: Inductive Automation Price Estimates
  plan_count: 0
  slug: inductive-automation-price-estimates
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Inductive Automation — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: inductive-automation-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 8
  extends: []
  name: Inductive Automation API Rules
  rule_count: 8
  severity_counts:
    error: 0
    hint: 0
    info: 3
    warn: 5
  slug: inductive-automation-rules
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 43.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.23
  coverage:
    artifact_dirs: 24
    catalog_earned: 66.3
    catalog_earned_first_party: 12.0
    catalog_gap: 48.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 9.8
    contract_quality: 63.3
    developer_ergonomics: 43.5
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 46.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 87
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/inductive-automation/inductive-automation-2026-06-20T183324.png
security:
- kind: authentication
  name: Inductive Automation Authentication
  slug: inductive-automation-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Inductive Automation Domain Security
  slug: inductive-automation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Inductive Automation Vulnerability Disclosure
  slug: inductive-automation-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Inductive Automation Trust Center
  slug: inductive-automation-trust-center
  summary_line: ISO 27001
slug: inductive-automation
tags:
- SCADA
- HMI
- Manufacturing
- Industrial IoT
- Industrial Automation
- OPC UA
website: https://inductiveautomation.com
---
