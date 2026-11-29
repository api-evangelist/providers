---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 923
  human_in_the_loop: 33
  name: Cisco Secure Firewall Agentic Access
  operation_count: 1833
  slug: cisco-secure-firewall-agentic-access
  summary_line: 1833 operations · 923 acting · 33 human-in-the-loop
api_count: 14
apis:
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Access Groups API from Cisco Secure Firewall — 2 operation(s) for access groups.
  name: Cisco Secure Firewall Access Groups API
  slug: cisco-secure-firewall-access-groups-api
- baseURL: https://api.int.security.cisco.com/v1/api/applications
  baseurl_source: contract
  description: The Access Token API from Cisco Secure Firewall — 1 operation(s) for access token.
  name: Cisco Secure Firewall Access Token API
  slug: cisco-secure-firewall-access-token-api
- baseURL: https://api.security.cisco.com/api/ai-assistant
  baseurl_source: contract
  description: Action APIs
  name: Cisco Secure Firewall Action API
  slug: cisco-secure-firewall-action-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Adjacent Zone API from Cisco Secure Firewall — 4 operation(s) for adjacent zone.
  name: Cisco Secure Firewall Adjacent Zone API
  slug: cisco-secure-firewall-adjacent-zone-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The AI Assistant API from Cisco Secure Firewall — 3 operation(s) for ai assistant.
  name: Cisco Secure Firewall AI Assistant API
  slug: cisco-secure-firewall-ai-assistant-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Analysis API from Cisco Secure Firewall — 3 operation(s) for analysis.
  name: Cisco Secure Firewall Analysis API
  slug: cisco-secure-firewall-analysis-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The API Entitlement API from Cisco Secure Firewall — 5 operation(s) for api entitlement.
  name: Cisco Secure Firewall API Entitlement API
  slug: cisco-secure-firewall-api-entitlement-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The App Group API from Cisco Secure Firewall — 3 operation(s) for app group.
  name: Cisco Secure Firewall App Group API
  slug: cisco-secure-firewall-app-group-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The ASA Access Rules API from Cisco Secure Firewall — 2 operation(s) for asa access rules.
  name: Cisco Secure Firewall ASA Access Rules API
  slug: cisco-secure-firewall-asa-access-rules-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Audit API from Cisco Secure Firewall — 3 operation(s) for audit.
  name: Cisco Secure Firewall Audit API
  slug: cisco-secure-firewall-audit-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Audit Logs API from Cisco Secure Firewall — 1 operation(s) for audit logs.
  name: Cisco Secure Firewall Audit Logs API
  slug: cisco-secure-firewall-audit-logs-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Authentication API from Cisco Secure Firewall — 5 operation(s) for authentication.
  name: Cisco Secure Firewall Authentication API
  slug: cisco-secure-firewall-authentication-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The AWS Client Credentials API from Cisco Secure Firewall — 1 operation(s) for aws client credentials.
  name: Cisco Secure Firewall AWS Client Credentials API
  slug: cisco-secure-firewall-aws-client-credentials-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Backup API from Cisco Secure Firewall — 4 operation(s) for backup.
  name: Cisco Secure Firewall Backup API
  slug: cisco-secure-firewall-backup-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Change Management API from Cisco Secure Firewall — 4 operation(s) for change management.
  name: Cisco Secure Firewall Change Management API
  slug: cisco-secure-firewall-change-management-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Change Requests API from Cisco Secure Firewall — 2 operation(s) for change requests.
  name: Cisco Secure Firewall Change Requests API
  slug: cisco-secure-firewall-change-requests-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Changelogs API from Cisco Secure Firewall — 2 operation(s) for changelogs.
  name: Cisco Secure Firewall Changelogs API
  slug: cisco-secure-firewall-changelogs-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Chassis API from Cisco Secure Firewall — 32 operation(s) for chassis.
  name: Cisco Secure Firewall Chassis API
  slug: cisco-secure-firewall-chassis-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Child Zone API from Cisco Secure Firewall — 2 operation(s) for child zone.
  name: Cisco Secure Firewall Child Zone API
  slug: cisco-secure-firewall-child-zone-api
- baseURL: https://api.int.security.cisco.com/provisioning
  baseurl_source: contract
  description: The Claim Code API from Cisco Secure Firewall — 3 operation(s) for claim code.
  name: Cisco Secure Firewall Claim Code API
  slug: cisco-secure-firewall-claim-code-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Command Line Interface API from Cisco Secure Firewall — 6 operation(s) for command line interface.
  name: Cisco Secure Firewall Command Line Interface API
  slug: cisco-secure-firewall-command-line-interface-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Commands API from Cisco Secure Firewall — 3 operation(s) for commands.
  name: Cisco Secure Firewall Commands API
  slug: cisco-secure-firewall-commands-api
- baseURL: https://api.security.cisco.com/api/ai-assistant
  baseurl_source: contract
  description: Configuration APIs
  name: Cisco Secure Firewall Config API
  slug: cisco-secure-firewall-config-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Connectors API from Cisco Secure Firewall — 2 operation(s) for connectors.
  name: Cisco Secure Firewall Connectors API
  slug: cisco-secure-firewall-connectors-api
- baseURL: https://api.security.cisco.com/api/ai-assistant
  baseurl_source: contract
  description: Conversation APIs
  name: Cisco Secure Firewall Conversation API
  slug: cisco-secure-firewall-conversation-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Deployment API from Cisco Secure Firewall — 10 operation(s) for deployment.
  name: Cisco Secure Firewall Deployment API
  slug: cisco-secure-firewall-deployment-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Device Clusters API from Cisco Secure Firewall — 5 operation(s) for device clusters.
  name: Cisco Secure Firewall Device Clusters API
  slug: cisco-secure-firewall-device-clusters-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Device Groups API from Cisco Secure Firewall — 2 operation(s) for device groups.
  name: Cisco Secure Firewall Device Groups API
  slug: cisco-secure-firewall-device-groups-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Device HA Pairs API from Cisco Secure Firewall — 6 operation(s) for device ha pairs.
  name: Cisco Secure Firewall Device HA Pairs API
  slug: cisco-secure-firewall-device-ha-pairs-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Device Health API from Cisco Secure Firewall — 2 operation(s) for device health.
  name: Cisco Secure Firewall Device Health API
  slug: cisco-secure-firewall-device-health-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Device Upgrades API from Cisco Secure Firewall — 7 operation(s) for device upgrades.
  name: Cisco Secure Firewall Device Upgrades API
  slug: cisco-secure-firewall-device-upgrades-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Devices API from Cisco Secure Firewall — 108 operation(s) for devices.
  name: Cisco Secure Firewall Devices API
  slug: cisco-secure-firewall-devices-api
- baseURL: https://api.int.security.cisco.com/identity
  baseurl_source: contract
  description: The Domains and Identity providers API from Cisco Secure Firewall — 4 operation(s) for domains and identity providers.
  name: Cisco Secure Firewall Domains and Identity providers API
  slug: cisco-secure-firewall-domains-and-identity-providers-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Dynamic Group API from Cisco Secure Firewall — 2 operation(s) for dynamic group.
  name: Cisco Secure Firewall Dynamic Group API
  slug: cisco-secure-firewall-dynamic-group-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Endpoint Group API from Cisco Secure Firewall — 6 operation(s) for endpoint group.
  name: Cisco Secure Firewall Endpoint Group API
  slug: cisco-secure-firewall-endpoint-group-api
- baseURL: https://api.int.security.cisco.com/provisioning
  baseurl_source: contract
  description: The Enterprise API from Cisco Secure Firewall — 4 operation(s) for enterprise.
  name: Cisco Secure Firewall Enterprise API
  slug: cisco-secure-firewall-enterprise-api
- baseURL: https://api.security.cisco.com/api/ai-assistant
  baseurl_source: contract
  description: Feedback APIs
  name: Cisco Secure Firewall Feedback API
  slug: cisco-secure-firewall-feedback-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Gateway API from Cisco Secure Firewall — 4 operation(s) for gateway.
  name: Cisco Secure Firewall Gateway API
  slug: cisco-secure-firewall-gateway-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Gateway Policy Optimization API from Cisco Secure Firewall — 2 operation(s) for gateway policy optimization.
  name: Cisco Secure Firewall Gateway Policy Optimization API
  slug: cisco-secure-firewall-gateway-policy-optimization-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Gateway Status API from Cisco Secure Firewall — 4 operation(s) for gateway status.
  name: Cisco Secure Firewall Gateway Status API
  slug: cisco-secure-firewall-gateway-status-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Health API from Cisco Secure Firewall — 12 operation(s) for health.
  name: Cisco Secure Firewall Health API
  slug: cisco-secure-firewall-health-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Install Target API from Cisco Secure Firewall — 2 operation(s) for install target.
  name: Cisco Secure Firewall Install Target API
  slug: cisco-secure-firewall-install-target-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Integration API from Cisco Secure Firewall — 21 operation(s) for integration.
  name: Cisco Secure Firewall Integration API
  slug: cisco-secure-firewall-integration-api
- baseURL: https://api.security.cisco.com/context/integrations/v1
  baseurl_source: contract
  description: The Integration Health API from Cisco Secure Firewall — 1 operation(s) for integration health.
  name: Cisco Secure Firewall Integration Health API
  slug: cisco-secure-firewall-integration-health-api
- baseURL: https://api.security.cisco.com/context/integrations/v1
  baseurl_source: contract
  description: The Integrations API from Cisco Secure Firewall — 7 operation(s) for integrations.
  name: Cisco Secure Firewall Integrations API
  slug: cisco-secure-firewall-integrations-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Intelligence API from Cisco Secure Firewall — 13 operation(s) for intelligence.
  name: Cisco Secure Firewall Intelligence API
  slug: cisco-secure-firewall-intelligence-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Intermediary Manager API from Cisco Secure Firewall — 47 operation(s) for intermediary manager.
  name: Cisco Secure Firewall Intermediary Manager API
  slug: cisco-secure-firewall-intermediary-manager-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Inventory API from Cisco Secure Firewall — 26 operation(s) for inventory.
  name: Cisco Secure Firewall Inventory API
  slug: cisco-secure-firewall-inventory-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The License API from Cisco Secure Firewall — 3 operation(s) for license.
  name: Cisco Secure Firewall License API
  slug: cisco-secure-firewall-license-api
- baseURL: https://api.int.security.cisco.com/identity
  baseurl_source: contract
  description: The ManageEntitlements API from Cisco Secure Firewall — 1 operation(s) for manageentitlements.
  name: Cisco Secure Firewall Manage Entitlements API
  slug: cisco-secure-firewall-manageentitlements-api
- baseURL: https://api.int.security.cisco.com/identity
  baseurl_source: contract
  description: The Management Relationships API from Cisco Secure Firewall — 5 operation(s) for management relationships.
  name: Cisco Secure Firewall Management Relationships API
  slug: cisco-secure-firewall-management-relationships-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Meta API from Cisco Secure Firewall — 3 operation(s) for meta.
  name: Cisco Secure Firewall Meta API
  slug: cisco-secure-firewall-meta-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM App API from Cisco Secure Firewall — 7 operation(s) for mpm app.
  name: Cisco Secure Firewall MPM App API
  slug: cisco-secure-firewall-mpm-app-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM App Group API from Cisco Secure Firewall — 5 operation(s) for mpm app group.
  name: Cisco Secure Firewall MPM App Group API
  slug: cisco-secure-firewall-mpm-app-group-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Changeset API from Cisco Secure Firewall — 5 operation(s) for mpm changeset.
  name: Cisco Secure Firewall MPM Changeset API
  slug: cisco-secure-firewall-mpm-changeset-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Changeset Rebase API from Cisco Secure Firewall — 1 operation(s) for mpm changeset rebase.
  name: Cisco Secure Firewall MPM Changeset Rebase API
  slug: cisco-secure-firewall-mpm-changeset-rebase-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Changeset Validation API from Cisco Secure Firewall — 1 operation(s) for mpm changeset validation.
  name: Cisco Secure Firewall MPM Changeset Validation API
  slug: cisco-secure-firewall-mpm-changeset-validation-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Endpoint API from Cisco Secure Firewall — 5 operation(s) for mpm endpoint.
  name: Cisco Secure Firewall MPM Endpoint API
  slug: cisco-secure-firewall-mpm-endpoint-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Endpoint Group API from Cisco Secure Firewall — 5 operation(s) for mpm endpoint group.
  name: Cisco Secure Firewall MPM Endpoint Group API
  slug: cisco-secure-firewall-mpm-endpoint-group-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Entities Revision Diff API from Cisco Secure Firewall — 5 operation(s) for mpm entities revision diff.
  name: Cisco Secure Firewall MPM Entities Revision Diff API
  slug: cisco-secure-firewall-mpm-entities-revision-diff-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Manager API from Cisco Secure Firewall — 5 operation(s) for mpm manager.
  name: Cisco Secure Firewall MPM Manager API
  slug: cisco-secure-firewall-mpm-manager-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Policy API from Cisco Secure Firewall — 4 operation(s) for mpm policy.
  name: Cisco Secure Firewall MPM Policy API
  slug: cisco-secure-firewall-mpm-policy-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Policy Push API from Cisco Secure Firewall — 3 operation(s) for mpm policy push.
  name: Cisco Secure Firewall MPM Policy Push API
  slug: cisco-secure-firewall-mpm-policy-push-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Revision API from Cisco Secure Firewall — 2 operation(s) for mpm revision.
  name: Cisco Secure Firewall MPM Revision API
  slug: cisco-secure-firewall-mpm-revision-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Rule API from Cisco Secure Firewall — 2 operation(s) for mpm rule.
  name: Cisco Secure Firewall MPM Rule API
  slug: cisco-secure-firewall-mpm-rule-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The MPM Search API from Cisco Secure Firewall — 8 operation(s) for mpm search.
  name: Cisco Secure Firewall MPM Search API
  slug: cisco-secure-firewall-mpm-search-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The MSP API from Cisco Secure Firewall — 28 operation(s) for msp.
  name: Cisco Secure Firewall MSP API
  slug: cisco-secure-firewall-msp-api
- baseURL: https://api.int.security.cisco.com/provisioning
  baseurl_source: contract
  description: The MSP Entitlements Management API from Cisco Secure Firewall — 2 operation(s) for msp entitlements management.
  name: Cisco Secure Firewall MSP Entitlements Management API
  slug: cisco-secure-firewall-msp-entitlements-management-api
- baseURL: https://api.int.security.cisco.com/provisioning
  baseurl_source: contract
  description: The MSP Organizations Management API from Cisco Secure Firewall — 1 operation(s) for msp organizations management.
  name: Cisco Secure Firewall MSP Organizations Management API
  slug: cisco-secure-firewall-msp-organizations-management-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Network Map API from Cisco Secure Firewall — 4 operation(s) for network map.
  name: Cisco Secure Firewall Network Map API
  slug: cisco-secure-firewall-network-map-api
- baseURL: https://api.security.cisco.com/api/ai-assistant
  baseurl_source: contract
  description: Notification APIs
  name: Cisco Secure Firewall Notification API
  slug: cisco-secure-firewall-notification-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Object API from Cisco Secure Firewall — 262 operation(s) for object.
  name: Cisco Secure Firewall Object API
  slug: cisco-secure-firewall-object-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Object Management API from Cisco Secure Firewall — 7 operation(s) for object management.
  name: Cisco Secure Firewall Object Management API
  slug: cisco-secure-firewall-object-management-api
- baseURL: https://api.int.security.cisco.com/identity
  baseurl_source: contract
  description: The Org creation API from Cisco Secure Firewall — 5 operation(s) for org creation.
  name: Cisco Secure Firewall Org creation API
  slug: cisco-secure-firewall-org-creation-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Policy API from Cisco Secure Firewall — 164 operation(s) for policy.
  name: Cisco Secure Firewall Policy API
  slug: cisco-secure-firewall-policy-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Policy Assignments API from Cisco Secure Firewall — 2 operation(s) for policy assignments.
  name: Cisco Secure Firewall Policy Assignments API
  slug: cisco-secure-firewall-policy-assignments-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Policy Based Access Control Privilege API from Cisco Secure Firewall — 6 operation(s) for policy based access control privilege.
  name: Cisco Secure Firewall Policy Based Access Control Privilege API
  slug: cisco-secure-firewall-policy-based-access-control-privilege-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Policy Based Access Control Role API from Cisco Secure Firewall — 2 operation(s) for policy based access control role.
  name: Cisco Secure Firewall Policy Based Access Control Role API
  slug: cisco-secure-firewall-policy-based-access-control-role-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Policy Based Access Control User API from Cisco Secure Firewall — 4 operation(s) for policy based access control user.
  name: Cisco Secure Firewall Policy Based Access Control User API
  slug: cisco-secure-firewall-policy-based-access-control-user-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Policy Import Service API from Cisco Secure Firewall — 2 operation(s) for policy import service.
  name: Cisco Secure Firewall Policy Import Service API
  slug: cisco-secure-firewall-policy-import-service-api
- baseURL: https://api.int.security.cisco.com/provisioning
  baseurl_source: contract
  description: The Product Instance API from Cisco Secure Firewall — 3 operation(s) for product instance.
  name: Cisco Secure Firewall Product Instance API
  slug: cisco-secure-firewall-product-instance-api
- baseURL: https://api.security.cisco.com/context/provision/v1
  baseurl_source: contract
  description: The Provision API from Cisco Secure Firewall — 2 operation(s) for provision.
  name: Cisco Secure Firewall Provision API
  slug: cisco-secure-firewall-provision-api
- baseURL: https://api.int.security.cisco.com/identity
  baseurl_source: contract
  description: The RBAC API from Cisco Secure Firewall — 3 operation(s) for rbac.
  name: Cisco Secure Firewall RBAC API
  slug: cisco-secure-firewall-rbac-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Remote Access Monitoring API from Cisco Secure Firewall — 7 operation(s) for remote access monitoring.
  name: Cisco Secure Firewall Remote Access Monitoring API
  slug: cisco-secure-firewall-remote-access-monitoring-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Request API from Cisco Secure Firewall — 12 operation(s) for request.
  name: Cisco Secure Firewall Request API
  slug: cisco-secure-firewall-request-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Search API from Cisco Secure Firewall — 6 operation(s) for search.
  name: Cisco Secure Firewall Search API
  slug: cisco-secure-firewall-search-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Status API from Cisco Secure Firewall — 3 operation(s) for status.
  name: Cisco Secure Firewall Status API
  slug: cisco-secure-firewall-status-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Support API from Cisco Secure Firewall — 14 operation(s) for support.
  name: Cisco Secure Firewall Support API
  slug: cisco-secure-firewall-support-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The System Configuration API from Cisco Secure Firewall — 2 operation(s) for system configuration.
  name: Cisco Secure Firewall System Configuration API
  slug: cisco-secure-firewall-system-configuration-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The System Info API from Cisco Secure Firewall — 2 operation(s) for system info.
  name: Cisco Secure Firewall System Info API
  slug: cisco-secure-firewall-system-info-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The System Information API from Cisco Secure Firewall — 4 operation(s) for system information.
  name: Cisco Secure Firewall System Information API
  slug: cisco-secure-firewall-system-information-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Templates API from Cisco Secure Firewall — 17 operation(s) for templates.
  name: Cisco Secure Firewall Templates API
  slug: cisco-secure-firewall-templates-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Tenant Management API from Cisco Secure Firewall — 4 operation(s) for tenant management.
  name: Cisco Secure Firewall Tenant Management API
  slug: cisco-secure-firewall-tenant-management-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Terminal Zone API from Cisco Secure Firewall — 2 operation(s) for terminal zone.
  name: Cisco Secure Firewall Terminal Zone API
  slug: cisco-secure-firewall-terminal-zone-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Topology Tag API from Cisco Secure Firewall — 1 operation(s) for topology tag.
  name: Cisco Secure Firewall Topology Tag API
  slug: cisco-secure-firewall-topology-tag-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Topology Tag Key API from Cisco Secure Firewall — 1 operation(s) for topology tag key.
  name: Cisco Secure Firewall Topology Tag Key API
  slug: cisco-secure-firewall-topology-tag-key-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Transactions API from Cisco Secure Firewall — 1 operation(s) for transactions.
  name: Cisco Secure Firewall Transactions API
  slug: cisco-secure-firewall-transactions-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Troubleshoot API from Cisco Secure Firewall — 12 operation(s) for troubleshoot.
  name: Cisco Secure Firewall Troubleshoot API
  slug: cisco-secure-firewall-troubleshoot-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Updates API from Cisco Secure Firewall — 7 operation(s) for updates.
  name: Cisco Secure Firewall Updates API
  slug: cisco-secure-firewall-updates-api
- baseURL: https://api.security.cisco.com/api/ai-assistant
  baseurl_source: contract
  description: Usage APIs
  name: Cisco Secure Firewall Usage API
  slug: cisco-secure-firewall-usage-api
- baseURL: https://api.int.security.cisco.com/identity
  baseurl_source: contract
  description: The User group management API from Cisco Secure Firewall — 4 operation(s) for user group management.
  name: Cisco Secure Firewall User group management API
  slug: cisco-secure-firewall-user-group-management-api
- baseURL: https://api.int.security.cisco.com/identity
  baseurl_source: contract
  description: The User Management API from Cisco Secure Firewall — 3 operation(s) for user management.
  name: Cisco Secure Firewall User Management API
  slug: cisco-secure-firewall-user-management-api
- baseURL: https://api.us.security.cisco.com/firewall
  baseurl_source: declared
  description: The Users API from Cisco Secure Firewall — 13 operation(s) for users.
  name: Cisco Secure Firewall Users API
  slug: cisco-secure-firewall-users-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Zone Address API from Cisco Secure Firewall — 2 operation(s) for zone address.
  name: Cisco Secure Firewall Zone Address API
  slug: cisco-secure-firewall-zone-address-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Zone API from Cisco Secure Firewall — 5 operation(s) for zone.
  name: Cisco Secure Firewall Zone API
  slug: cisco-secure-firewall-zone-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Zone Path API from Cisco Secure Firewall — 5 operation(s) for zone path.
  name: Cisco Secure Firewall Zone Path API
  slug: cisco-secure-firewall-zone-path-api
- baseURL: https://api.security.cisco.com/pinacl/api
  baseurl_source: contract
  description: The Zone Tag API from Cisco Secure Firewall — 2 operation(s) for zone tag.
  name: Cisco Secure Firewall Zone Tag API
  slug: cisco-secure-firewall-zone-tag-api
- baseURL: https://api.int.security.cisco.com/v1/api/applications
  baseurl_source: contract
  description: The API Keys API from Cisco Secure Firewall — 2 operation(s) for api keys.
  name: Cisco Secure Firewall API Keys API
  slug: cisco-secure-firewall-api-keys-api
artifact_total: 359
common:
- group: company
  title: ''
  type: Website
  url: https://www.cisco.com/
- group: other
  href: https://artifacts.apis.io/cisco-secure-firewall/capabilities/cisco-secure-firewall-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/cisco-secure-firewall-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/cisco-secure-firewall/authentication/cisco-secure-firewall-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-secure-firewall-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cisco-secure-firewall/security/cisco-secure-firewall-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cisco-secure-firewall-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-secure-firewall/security/cisco-secure-firewall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-secure-firewall-domain-security.yml
- group: other
  title: ''
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cisco.com/secure-firewall/
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cisco.com/docs/cisco-security-cloud-control-firewall-manager/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.cisco.com/docs/cisco-security-cloud-control-firewall-manager/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cisco.com/docs/cisco-security-cloud-control-firewall-manager/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://blogs.cisco.com/tag/cisco-secure-firewall
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoDevNet
- group: operate
  title: ''
  type: Support
  url: https://mycase.cloudapps.cisco.com/
- group: start
  title: ''
  type: SignUp
  url: https://us.manage.security.cisco.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/cloud-and-software/end_user_license_agreement.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: build
  title: ''
  type: Postman
  url: https://github.com/CiscoDevNet/scc-public-api-docs/blob/main/cdo/postman-collection.json
- group: other
  title: ''
  type: Ansible
  url: https://github.com/CiscoDevNet/FMCAnsible
- group: other
  title: ''
  type: Terraform
  url: https://registry.terraform.io/providers/CiscoDevNet/fmc/latest
- group: build
  href: https://artifacts.apis.io/cisco-secure-firewall/packages/cisco-secure-firewall-packages.yml
  title: ''
  type: Packages
  url: packages/cisco-secure-firewall-packages.yml
- group: build
  href: https://artifacts.apis.io/cisco-secure-firewall/packages/cisco-secure-firewall-packages.yml
  title: ''
  type: SDKs
  url: packages/cisco-secure-firewall-packages.yml
- group: build
  title: ''
  type: Python SDK
  url: https://pypi.org/project/scc-firewall-manager-sdk/
- group: agent
  href: https://artifacts.apis.io/cisco-secure-firewall/well-known/cisco-secure-firewall-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cisco-secure-firewall-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cisco-secure-firewall/well-known/cisco-secure-firewall-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-secure-firewall-security.txt
- group: agent
  href: https://artifacts.apis.io/cisco-secure-firewall/mcp/cisco-secure-firewall-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cisco-secure-firewall-mcp.yml
- group: build
  href: https://artifacts.apis.io/cisco-secure-firewall/mcp/cisco-secure-firewall-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cisco-secure-firewall-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cisco-secure-firewall/llms/cisco-secure-firewall-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cisco-secure-firewall-llms.txt
- group: other
  href: https://artifacts.apis.io/cisco-secure-firewall/overlays/cisco-secure-firewall-cdfmc-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-secure-firewall-cdfmc-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cisco-secure-firewall/overlays/cisco-secure-firewall-scc-firewall-manager-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cisco-secure-firewall-scc-firewall-manager-overlay.yaml
- group: design
  href: https://artifacts.apis.io/cisco-secure-firewall/conformance/cisco-secure-firewall-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-secure-firewall-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cisco-secure-firewall/conformance/cisco-secure-firewall-conformance.yml
  title: ''
  type: Compliance
  url: conformance/cisco-secure-firewall-conformance.yml
- group: design
  href: https://artifacts.apis.io/cisco-secure-firewall/errors/cisco-secure-firewall-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-secure-firewall-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cisco-secure-firewall/lifecycle/cisco-secure-firewall-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-secure-firewall-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.security.cisco.com/
- group: operate
  href: https://artifacts.apis.io/cisco-secure-firewall/lifecycle/cisco-secure-firewall-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cisco-secure-firewall-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/cisco-secure-firewall/security/cisco-secure-firewall-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cisco-secure-firewall-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-secure-firewall/security/cisco-secure-firewall-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cisco-secure-firewall-trust-center.yml
- group: start
  href: https://artifacts.apis.io/cisco-secure-firewall/sandbox/cisco-secure-firewall-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cisco-secure-firewall-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cisco-secure-firewall/conventions/cisco-secure-firewall-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-secure-firewall-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cisco-secure-firewall/changelog/cisco-secure-firewall-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cisco-secure-firewall-changelog.yml
- group: design
  href: https://artifacts.apis.io/cisco-secure-firewall/data-model/cisco-secure-firewall-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-secure-firewall-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cisco-secure-firewall/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cisco-secure-firewall/agentic-access/cisco-secure-firewall-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cisco-secure-firewall-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-secure-firewall/plans/cisco-secure-firewall-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-secure-firewall-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cisco-secure-firewall/rate-limits/cisco-secure-firewall-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-secure-firewall-rate-limits.yml
created: '2026-08-19'
description: 'Cisco Secure Firewall is the product line built on the Sourcefire technology Cisco acquired in 2013 — the Firepower/Secure Firewall appliances and Threat Defense (FTD) software, the Secure Firewall Management Center (FMC), the on-box device manager (FDM), and the cloud-delivered Firewall Management Center (cdFMC) operated under Cisco Security Cloud Control. Programmatic management runs through two published REST contracts: the cdFMC API (1,311 operations across 706 paths, covering devices, policy, objects, deployment, health, licensing and analysis) and the Security Cloud Control Firewall Manager API (160 operations covering inventory, connectors, transactions, changelogs, search and remote-access VPN monitoring). Both are bearer-JWT authenticated, region-scoped across US/EU/APJ/AU/IN, and published first-party by Cisco in the CiscoDevNet scc-public-api-docs repository that backs developer.cisco.com. Automation is further supported by a Python SDK, an Ansible collection, a
  Terraform provider, Postman collections and community MCP servers.'
finops:
- has_sources: true
  method: derived
  name: Cisco Secure Firewall Finops
  primary_unit: ''
  service_category: ''
  slug: cisco-secure-firewall-finops
  template: true
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: AccessGroupCreateInput
  property_count: 5
  slug: cisco-secure-firewall-access-group-create-input
- name: AccessGroupPage
  property_count: 4
  slug: cisco-secure-firewall-access-group-page
- name: AccessGroup
  property_count: 9
  slug: cisco-secure-firewall-access-group
- name: AccessGroupUpdateInput
  property_count: 4
  slug: cisco-secure-firewall-access-group-update-input
- name: AccessRuleCreateInput
  property_count: 15
  slug: cisco-secure-firewall-access-rule-create-input
- name: AccessRulePage
  property_count: 4
  slug: cisco-secure-firewall-access-rule-page
- name: AccessRule
  property_count: 24
  slug: cisco-secure-firewall-access-rule
- name: AccessRuleUpdateInput
  property_count: 14
  slug: cisco-secure-firewall-access-rule-update-input
- name: actionGetResponse
  property_count: 12
  slug: cisco-secure-firewall-action-get-response
- name: actionInvokeResponse
  property_count: 4
  slug: cisco-secure-firewall-action-invoke-response
- name: actionUpdateRequest
  property_count: 3
  slug: cisco-secure-firewall-action-update-request
- name: actionValidateResponse
  property_count: 3
  slug: cisco-secure-firewall-action-validate-response
- name: ActiveSessionListContainer
  property_count: 3
  slug: cisco-secure-firewall-active-session-list-container
- name: ActiveSession
  property_count: 32
  slug: cisco-secure-firewall-active-session
- name: AdjacentZones
  property_count: 1
  slug: cisco-secure-firewall-adjacent-zones
- name: AdjacentZonesToGatewaySets
  property_count: 1
  slug: cisco-secure-firewall-adjacent-zones-to-gateway-sets
- name: AggregateMetricsListContainer
  property_count: 3
  slug: cisco-secure-firewall-aggregate-metrics-list-container
- name: AiAssistantConversationPage
  property_count: 4
  slug: cisco-secure-firewall-ai-assistant-conversation-page
- name: AiConversation
  property_count: 5
  slug: cisco-secure-firewall-ai-conversation
- name: AiMessage
  property_count: 5
  slug: cisco-secure-firewall-ai-message
- name: AiQuestion
  property_count: 1
  slug: cisco-secure-firewall-ai-question
- name: AppGroupApi
  property_count: 5
  slug: cisco-secure-firewall-app-group-api
- name: AppGroupUserApi
  property_count: 3
  slug: cisco-secure-firewall-app-group-user-api
- name: ApplicationProtocolEnumObj
  property_count: 2
  slug: cisco-secure-firewall-application-protocol-enum-obj
- name: AsaCompatibleVersionsResponse
  property_count: 2
  slug: cisco-secure-firewall-asa-compatible-versions-response
- name: AsaCreateOrUpdateInput
  property_count: 8
  slug: cisco-secure-firewall-asa-create-or-update-input
- name: AuditConfigChangesListContainer
  property_count: 3
  slug: cisco-secure-firewall-audit-config-changes-list-container
- name: AuditLogPage
  property_count: 4
  slug: cisco-secure-firewall-audit-log-page
- name: AuditModelListContainer
  property_count: 3
  slug: cisco-secure-firewall-audit-model-list-container
- name: AuditModel
  property_count: 17
  slug: cisco-secure-firewall-audit-model
- name: BackupRecordListContainer
  property_count: 3
  slug: cisco-secure-firewall-backup-record-list-container
- name: BackupRecord
  property_count: 15
  slug: cisco-secure-firewall-backup-record
- name: BGPGeneralSettingModel
  property_count: 25
  slug: cisco-secure-firewall-bgpgeneral-setting-model
- name: CdoCliMacroPage
  property_count: 4
  slug: cisco-secure-firewall-cdo-cli-macro-page
- name: CdoCliMacro
  property_count: 6
  slug: cisco-secure-firewall-cdo-cli-macro
- name: CdoCliResultPage
  property_count: 4
  slug: cisco-secure-firewall-cdo-cli-result-page
- name: CdoCliResult
  property_count: 6
  slug: cisco-secure-firewall-cdo-cli-result
- name: CdoManagerRequest
  property_count: 6
  slug: cisco-secure-firewall-cdo-manager-request
- name: CdoRegionList
  property_count: 1
  slug: cisco-secure-firewall-cdo-region-list
- name: CdoTransaction
  property_count: 12
  slug: cisco-secure-firewall-cdo-transaction
- name: ChangeRequestCreateInput
  property_count: 2
  slug: cisco-secure-firewall-change-request-create-input
- name: ChangeRequestPage
  property_count: 4
  slug: cisco-secure-firewall-change-request-page
- name: ChangeRequest
  property_count: 3
  slug: cisco-secure-firewall-change-request
- name: ChangelogPage
  property_count: 4
  slug: cisco-secure-firewall-changelog-page
- name: Changelog
  property_count: 6
  slug: cisco-secure-firewall-changelog
- name: ChassisInterface
  property_count: 14
  slug: cisco-secure-firewall-chassis-interface
- name: ChassisSnmpSettings
  property_count: 8
  slug: cisco-secure-firewall-chassis-snmp-settings
- name: CliMacroCreateInput
  property_count: 4
  slug: cisco-secure-firewall-cli-macro-create-input
- name: ClientCredentials
  property_count: 1
  slug: cisco-secure-firewall-client-credentials
- name: CloudEvents
  property_count: 14
  slug: cisco-secure-firewall-cloud-events
- name: CloudRegion
  property_count: 9
  slug: cisco-secure-firewall-cloud-region
- name: ClusterHealthMonitorSettingsModel
  property_count: 10
  slug: cisco-secure-firewall-cluster-health-monitor-settings-model
- name: CommandResponse
  property_count: 5
  slug: cisco-secure-firewall-command-response
- name: configUserResponse
  property_count: 7
  slug: cisco-secure-firewall-config-user-response
- name: conversationListResponse
  property_count: 2
  slug: cisco-secure-firewall-conversation-list-response
- name: createConversationRequest
  property_count: 3
  slug: cisco-secure-firewall-create-conversation-request
- name: CreateIntegrationDetails
  property_count: 2
  slug: cisco-secure-firewall-create-integration-details
- name: CreateIntegrationReq
  property_count: 3
  slug: cisco-secure-firewall-create-integration-req
- name: CredentialNameRequest
  property_count: 1
  slug: cisco-secure-firewall-credential-name-request
- name: DeployableDeviceListContainer
  property_count: 3
  slug: cisco-secure-firewall-deployable-device-list-container
- name: DeploymentRequest
  property_count: 14
  slug: cisco-secure-firewall-deployment-request
- name: DeviceBackup
  property_count: 10
  slug: cisco-secure-firewall-device-backup
- name: DeviceGatewayApiRequest
  property_count: 2
  slug: cisco-secure-firewall-device-gateway-api-request
- name: DeviceGroupListContainer
  property_count: 3
  slug: cisco-secure-firewall-device-group-list-container
- name: DeviceGroup
  property_count: 8
  slug: cisco-secure-firewall-device-group
- name: DeviceLicenseListContainer
  property_count: 3
  slug: cisco-secure-firewall-device-license-list-container
- name: DeviceLicense
  property_count: 10
  slug: cisco-secure-firewall-device-license
- name: Device
  property_count: 43
  slug: cisco-secure-firewall-device
- name: Domain
  property_count: 2
  slug: cisco-secure-firewall-domain
- name: EmailReport
  property_count: 1
  slug: cisco-secure-firewall-email-report
- name: EndpointGroupApi
  property_count: 5
  slug: cisco-secure-firewall-endpoint-group-api
- name: EndpointGroupIdPageApi
  property_count: 2
  slug: cisco-secure-firewall-endpoint-group-id-page-api
- name: EndpointGroupPageApi
  property_count: 2
  slug: cisco-secure-firewall-endpoint-group-page-api
- name: EndpointGroupUserApi
  property_count: 3
  slug: cisco-secure-firewall-endpoint-group-user-api
- name: EntitlementShareRequest
  property_count: 1
  slug: cisco-secure-firewall-entitlement-share-request
- name: EtherChannelInterface
  property_count: 14
  slug: cisco-secure-firewall-ether-channel-interface
- name: ExistingAndMissingEndpointGroupsApi
  property_count: 2
  slug: cisco-secure-firewall-existing-and-missing-endpoint-groups-api
- name: ExternalIdpGroupMappingCreateResponse
  property_count: 3
  slug: cisco-secure-firewall-external-idp-group-mapping-create-response
- name: ExternalIdpGroupMappingListResponse
  property_count: 4
  slug: cisco-secure-firewall-external-idp-group-mapping-list-response
- name: ExternalStorage
  property_count: 24
  slug: cisco-secure-firewall-external-storage
- name: FetchBackupURLListContainer
  property_count: 3
  slug: cisco-secure-firewall-fetch-backup-urllist-container
- name: FmcHealthMetrics
  property_count: 12
  slug: cisco-secure-firewall-fmc-health-metrics
- name: FMCManagedChassis
  property_count: 17
  slug: cisco-secure-firewall-fmcmanaged-chassis
- name: FtdCreateOrUpdateInput
  property_count: 7
  slug: cisco-secure-firewall-ftd-create-or-update-input
- name: FtdVersionsResponse
  property_count: 2
  slug: cisco-secure-firewall-ftd-versions-response
- name: FTDClusterDeviceCommandContainer
  property_count: 7
  slug: cisco-secure-firewall-ftdcluster-device-command-container
- name: FTDClusterDeviceReadinessContainer
  property_count: 7
  slug: cisco-secure-firewall-ftdcluster-device-readiness-container
- name: FTDEtherChannelInterface
  property_count: 42
  slug: cisco-secure-firewall-ftdether-channel-interface
- name: FTDHADeviceContainerListContainer
  property_count: 3
  slug: cisco-secure-firewall-ftdhadevice-container-list-container
- name: FTDHADeviceContainer
  property_count: 27
  slug: cisco-secure-firewall-ftdhadevice-container
- name: FTDHAInterfaceMACAddressesListContainer
  property_count: 3
  slug: cisco-secure-firewall-ftdhainterface-macaddresses-list-container
- name: FTDHAInterfaceMACAddresses
  property_count: 10
  slug: cisco-secure-firewall-ftdhainterface-macaddresses
- name: FTDHAMonitoredInterfacesListContainer
  property_count: 3
  slug: cisco-secure-firewall-ftdhamonitored-interfaces-list-container
- name: FTDHAMonitoredInterfaces
  property_count: 10
  slug: cisco-secure-firewall-ftdhamonitored-interfaces
- name: FTDLoopbackInterface
  property_count: 31
  slug: cisco-secure-firewall-ftdloopback-interface
- name: FTDPhysicalInterface
  property_count: 40
  slug: cisco-secure-firewall-ftdphysical-interface
- name: FTDVNIInterface
  property_count: 40
  slug: cisco-secure-firewall-ftdvniinterface
- name: GatewaySetApi
  property_count: 6
  slug: cisco-secure-firewall-gateway-set-api
- name: GatewaySetRespPage
  property_count: 2
  slug: cisco-secure-firewall-gateway-set-resp-page
- name: GatewaySetResp
  property_count: 7
  slug: cisco-secure-firewall-gateway-set-resp
- name: GroupReferences
  property_count: 2
  slug: cisco-secure-firewall-group-references
- name: HealthAlertModelListContainer
  property_count: 3
  slug: cisco-secure-firewall-health-alert-model-list-container
- name: HealthEventModelListContainer
  property_count: 3
  slug: cisco-secure-firewall-health-event-model-list-container
- name: IdentifiedUserListContainer
  property_count: 3
  slug: cisco-secure-firewall-identified-user-list-container
- name: IdentifiedUser
  property_count: 20
  slug: cisco-secure-firewall-identified-user
- name: IDPGroupMappingInput
  property_count: 1
  slug: cisco-secure-firewall-idpgroup-mapping-input
- name: IntegrationDetails
  property_count: 5
  slug: cisco-secure-firewall-integration-details
- name: IntegrationHealth
  property_count: 2
  slug: cisco-secure-firewall-integration-health
- name: IntegrationHub
  property_count: 1
  slug: cisco-secure-firewall-integration-hub
- name: IntegrationList
  property_count: 4
  slug: cisco-secure-firewall-integration-list
- name: Integration
  property_count: 10
  slug: cisco-secure-firewall-integration
- name: JobHistory
  property_count: 10
  slug: cisco-secure-firewall-job-history
- name: JwkSet
  property_count: 1
  slug: cisco-secure-firewall-jwk-set
- name: listActionStepResponse
  property_count: 1
  slug: cisco-secure-firewall-list-action-step-response
- name: LogicalDevice
  property_count: 15
  slug: cisco-secure-firewall-logical-device
- name: messageResponseGet
  property_count: 2
  slug: cisco-secure-firewall-message-response-get
- name: Meta
  property_count: 1
  slug: cisco-secure-firewall-meta
- name: MetricsResponse
  property_count: 4
  slug: cisco-secure-firewall-metrics-response
- name: model.ClaimCodeReadRequest
  property_count: 2
  slug: cisco-secure-firewall-model-claim-code-read-request
- name: model.ClaimSubscription
  property_count: 6
  slug: cisco-secure-firewall-model-claim-subscription
- name: model.EnterpriseProductInstances
  property_count: 3
  slug: cisco-secure-firewall-model-enterprise-product-instances
- name: model.MspRevokedManagedOrgsInfo
  property_count: 1
  slug: cisco-secure-firewall-model-msp-revoked-managed-orgs-info
- name: model.OrgEntitlements
  property_count: 2
  slug: cisco-secure-firewall-model-org-entitlements
- name: model.ProductInstanceWithMetadata
  property_count: 4
  slug: cisco-secure-firewall-model-product-instance-with-metadata
- name: model.ProductInstancesAndRegionsAndServices
  property_count: 3
  slug: cisco-secure-firewall-model-product-instances-and-regions-and-services
- name: model.RegionalHierarchy
  property_count: 6
  slug: cisco-secure-firewall-model-regional-hierarchy
- name: model.RevokeAPIResponse
  property_count: 1
  slug: cisco-secure-firewall-model-revoke-apiresponse
- name: model.UpdateEntitlementResponse
  property_count: 5
  slug: cisco-secure-firewall-model-update-entitlement-response
- name: model.UpdateEntitlementsRequest
  property_count: 1
  slug: cisco-secure-firewall-model-update-entitlements-request
- name: MpmAppGroupObj
  property_count: 4
  slug: cisco-secure-firewall-mpm-app-group-obj
- name: MpmAppGroupRevisionDiff
  property_count: 3
  slug: cisco-secure-firewall-mpm-app-group-revision-diff
- name: MpmAppGroupsPage
  property_count: 2
  slug: cisco-secure-firewall-mpm-app-groups-page
- name: MpmAppObj
  property_count: 12
  slug: cisco-secure-firewall-mpm-app-obj
- name: MpmAppRevisionDiff
  property_count: 3
  slug: cisco-secure-firewall-mpm-app-revision-diff
- name: MpmAppsAndAppGroupsResult
  property_count: 2
  slug: cisco-secure-firewall-mpm-apps-and-app-groups-result
- name: MpmAppsPage
  property_count: 2
  slug: cisco-secure-firewall-mpm-apps-page
- name: MpmChangesetContentError
  property_count: 1
  slug: cisco-secure-firewall-mpm-changeset-content-error
- name: MpmChangesetContent
  property_count: 2
  slug: cisco-secure-firewall-mpm-changeset-content
- name: MpmChangesetErrorUpdate
  property_count: 2
  slug: cisco-secure-firewall-mpm-changeset-error-update
- name: MpmChangeset
  property_count: 12
  slug: cisco-secure-firewall-mpm-changeset
- name: MpmChangesetUserApi
  property_count: 2
  slug: cisco-secure-firewall-mpm-changeset-user-api
- name: MpmChangesetsPage
  property_count: 3
  slug: cisco-secure-firewall-mpm-changesets-page
- name: MpmConflict
  property_count: 1
  slug: cisco-secure-firewall-mpm-conflict
- name: MpmConflictUpdate
  property_count: 2
  slug: cisco-secure-firewall-mpm-conflict-update
- name: MpmCreateChangesetWithContentApi
  property_count: 3
  slug: cisco-secure-firewall-mpm-create-changeset-with-content-api
- name: MpmDynamicGroupMpmRulesPage
  property_count: 2
  slug: cisco-secure-firewall-mpm-dynamic-group-mpm-rules-page
- name: MpmDynamicGroupRelations
  property_count: 2
  slug: cisco-secure-firewall-mpm-dynamic-group-relations
- name: MpmEndpointGroupObj
  property_count: 5
  slug: cisco-secure-firewall-mpm-endpoint-group-obj
- name: MpmEndpointGroupRevisionDiff
  property_count: 3
  slug: cisco-secure-firewall-mpm-endpoint-group-revision-diff
- name: MpmEndpointGroupsPage
  property_count: 2
  slug: cisco-secure-firewall-mpm-endpoint-groups-page
- name: MpmEndpointObj
  property_count: 6
  slug: cisco-secure-firewall-mpm-endpoint-obj
- name: MpmEndpointRevisionDiff
  property_count: 3
  slug: cisco-secure-firewall-mpm-endpoint-revision-diff
- name: MpmEndpointsAndEndpointGroupsResult
  property_count: 2
  slug: cisco-secure-firewall-mpm-endpoints-and-endpoint-groups-result
- name: MpmEndpointsPage
  property_count: 2
  slug: cisco-secure-firewall-mpm-endpoints-page
- name: MpmEntityRelations
  property_count: 3
  slug: cisco-secure-firewall-mpm-entity-relations
- name: MpmGatewaySetResp
  property_count: 7
  slug: cisco-secure-firewall-mpm-gateway-set-resp
- name: MpmGatewaySetsPage
  property_count: 2
  slug: cisco-secure-firewall-mpm-gateway-sets-page
- name: MpmManagerObj
  property_count: 3
  slug: cisco-secure-firewall-mpm-manager-obj
- name: MpmManagersPage
  property_count: 2
  slug: cisco-secure-firewall-mpm-managers-page
- name: MpmMultiPolicyPushRequestApi
  property_count: 2
  slug: cisco-secure-firewall-mpm-multi-policy-push-request-api
- name: MpmPoliciesPage
  property_count: 2
  slug: cisco-secure-firewall-mpm-policies-page
- name: MpmPolicyObj
  property_count: 7
  slug: cisco-secure-firewall-mpm-policy-obj
- name: MpmPolicyPushRequestApi
  property_count: 5
  slug: cisco-secure-firewall-mpm-policy-push-request-api
- name: MpmPolicyPushRequestsPage
  property_count: 4
  slug: cisco-secure-firewall-mpm-policy-push-requests-page
- name: MpmPolicyRevisionDiff
  property_count: 3
  slug: cisco-secure-firewall-mpm-policy-revision-diff
- name: MpmPolicyWithoutRulesObj
  property_count: 5
  slug: cisco-secure-firewall-mpm-policy-without-rules-obj
- name: MpmRevision
  property_count: 4
  slug: cisco-secure-firewall-mpm-revision
- name: MpmRuleObj
  property_count: 16
  slug: cisco-secure-firewall-mpm-rule-obj
- name: MpmRuleResp
  property_count: 2
  slug: cisco-secure-firewall-mpm-rule-resp
- name: MpmRuleSearchResults
  property_count: 7
  slug: cisco-secure-firewall-mpm-rule-search-results
- name: MpmRulesPage
  property_count: 2
  slug: cisco-secure-firewall-mpm-rules-page
- name: MpmSearchCriteriaResp
  property_count: 1
  slug: cisco-secure-firewall-mpm-search-criteria-resp
- name: MspManagedCloudService
  property_count: 12
  slug: cisco-secure-firewall-msp-managed-cloud-service
- name: MspManagedDeviceDistinctAttributeValues
  property_count: 7
  slug: cisco-secure-firewall-msp-managed-device-distinct-attribute-values
- name: MspManagedDeviceManager
  property_count: 12
  slug: cisco-secure-firewall-msp-managed-device-manager
- name: MspManagedDevice
  property_count: 19
  slug: cisco-secure-firewall-msp-managed-device
- name: MspManagedTemplate
  property_count: 10
  slug: cisco-secure-firewall-msp-managed-template
- name: NetmapHostListContainer
  property_count: 3
  slug: cisco-secure-firewall-netmap-host-list-container
- name: NetmapHost
  property_count: 21
  slug: cisco-secure-firewall-netmap-host
- name: NetmapVuln
  property_count: 12
  slug: cisco-secure-firewall-netmap-vuln
- name: NetworkModule
  property_count: 13
  slug: cisco-secure-firewall-network-module
- name: organizationsRelationship
  property_count: 6
  slug: cisco-secure-firewall-organizations-relationship
- name: ParentChildZonePairs
  property_count: 1
  slug: cisco-secure-firewall-parent-child-zone-pairs
- name: patchConfigUserState
  property_count: 1
  slug: cisco-secure-firewall-patch-config-user-state
- name: PathMonitoredInterfaceListContainer
  property_count: 3
  slug: cisco-secure-firewall-path-monitored-interface-list-container
- name: PendingChangesRequest
  property_count: 9
  slug: cisco-secure-firewall-pending-changes-request
- name: PendingDomain
  property_count: 7
  slug: cisco-secure-firewall-pending-domain
- name: PensandoDscManagerApi
  property_count: 6
  slug: cisco-secure-firewall-pensando-dsc-manager-api
- name: PensandoDscPdtManagerApi
  property_count: 6
  slug: cisco-secure-firewall-pensando-dsc-pdt-manager-api
- name: PensandoDssManagerApi
  property_count: 5
  slug: cisco-secure-firewall-pensando-dss-manager-api
- name: pollActionExecutionStatusResponse
  property_count: 2
  slug: cisco-secure-firewall-poll-action-execution-status-response
- name: PostManagedRelationshipResponse
  property_count: 3
  slug: cisco-secure-firewall-post-managed-relationship-response
- name: postMessageRequest
  property_count: 4
  slug: cisco-secure-firewall-post-message-request
- name: postMessageResponse
  property_count: 3
  slug: cisco-secure-firewall-post-message-response
- name: postMessageSseResponse
  property_count: 3
  slug: cisco-secure-firewall-post-message-sse-response
- name: PsmPdtAddAddressResponse
  property_count: 3
  slug: cisco-secure-firewall-psm-pdt-add-address-response
- name: PsmPdtRetireZoneResponse
  property_count: 4
  slug: cisco-secure-firewall-psm-pdt-retire-zone-response
- name: quickPicks
  property_count: 1
  slug: cisco-secure-firewall-quick-picks
- name: RefreshTokenFormRequest
  property_count: 3
  slug: cisco-secure-firewall-refresh-token-form-request
- name: RefreshTokenResponse
  property_count: 2
  slug: cisco-secure-firewall-refresh-token-response
- name: RestFTDClusterDeviceContainerListContainer
  property_count: 3
  slug: cisco-secure-firewall-rest-ftdcluster-device-container-list-container
- name: RestFTDClusterDeviceContainer
  property_count: 10
  slug: cisco-secure-firewall-rest-ftdcluster-device-container
- name: RESTDiscoveryInfo
  property_count: 43
  slug: cisco-secure-firewall-restdiscovery-info
- name: RESTIncident
  property_count: 20
  slug: cisco-secure-firewall-restincident
- name: RESTIndicator
  property_count: 25
  slug: cisco-secure-firewall-restindicator
- name: RESTObservable
  property_count: 15
  slug: cisco-secure-firewall-restobservable
- name: RESTTaxiiCollection
  property_count: 43
  slug: cisco-secure-firewall-resttaxii-collection
- name: RESTTidSource
  property_count: 43
  slug: cisco-secure-firewall-resttid-source
- name: RollbackRequest
  property_count: 3
  slug: cisco-secure-firewall-rollback-request
- name: routes.PlatformBootstrapRequest
  property_count: 2
  slug: cisco-secure-firewall-routes-platform-bootstrap-request
- name: SdcCreateInput
  property_count: 1
  slug: cisco-secure-firewall-sdc-create-input
- name: SdcPage
  property_count: 4
  slug: cisco-secure-firewall-sdc-page
- name: SdcPatchInput
  property_count: 1
  slug: cisco-secure-firewall-sdc-patch-input
- name: Sdc
  property_count: 8
  slug: cisco-secure-firewall-sdc
- name: SecurexConfigRefresh
  property_count: 8
  slug: cisco-secure-firewall-securex-config-refresh
- name: SmartLicenseListContainer
  property_count: 3
  slug: cisco-secure-firewall-smart-license-list-container
- name: SmartLicense
  property_count: 10
  slug: cisco-secure-firewall-smart-license
- name: TerminateRAVPNSession
  property_count: 11
  slug: cisco-secure-firewall-terminate-ravpnsession
- name: TicketListContainer
  property_count: 3
  slug: cisco-secure-firewall-ticket-list-container
- name: TicketPreviewChangeListContainer
  property_count: 3
  slug: cisco-secure-firewall-ticket-preview-change-list-container
- name: Ticket
  property_count: 12
  slug: cisco-secure-firewall-ticket
- name: TicketValidationResultListContainer
  property_count: 3
  slug: cisco-secure-firewall-ticket-validation-result-list-container
- name: TopologyRequestResponse
  property_count: 1
  slug: cisco-secure-firewall-topology-request-response
- name: TopologyRequestsResponse
  property_count: 1
  slug: cisco-secure-firewall-topology-requests-response
- name: TunnelStatus
  property_count: 13
  slug: cisco-secure-firewall-tunnel-status
- name: UmbrellaConnection
  property_count: 12
  slug: cisco-secure-firewall-umbrella-connection
- name: UmbrellaDeploymentData
  property_count: 14
  slug: cisco-secure-firewall-umbrella-deployment-data
- name: UpdatedIDPGroupMapping
  property_count: 2
  slug: cisco-secure-firewall-updated-idpgroup-mapping
- name: UpgradeAsaDeviceInput
  property_count: 2
  slug: cisco-secure-firewall-upgrade-asa-device-input
- name: UpgradeFtdDeviceInput
  property_count: 1
  slug: cisco-secure-firewall-upgrade-ftd-device-input
- name: UpgradeFtdDevicesInput
  property_count: 2
  slug: cisco-secure-firewall-upgrade-ftd-devices-input
- name: UserActivityListContainer
  property_count: 3
  slug: cisco-secure-firewall-user-activity-list-container
- name: UserActivity
  property_count: 30
  slug: cisco-secure-firewall-user-activity
- name: UserToRole
  property_count: 4
  slug: cisco-secure-firewall-user-to-role
- name: ZtpOnboardingInput
  property_count: 7
  slug: cisco-secure-firewall-ztp-onboarding-input
jsonld:
- class_count: 120
  name: Cisco Secure Firewall Context
  property_count: 281
  slug: cisco-secure-firewall-context
layout: provider
mcp_servers:
- description: ''
  name: Cisco Secure Firewall MCP Server
  slug: cisco-secure-firewall-mcp-yml
modified: '2026-08-19'
name: Cisco Secure Firewall
nav: Providers
network: true
overview: 'Cisco Secure Firewall publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 108 APIs, including Access Groups API, Access Token API, Action API, and 105 more. Tagged areas include Security, Firewall, Network Security, Threat Defense, and Policy.


  The Cisco Secure Firewall catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cisco Secure Firewall''s developer surface includes authentication, developer portal, documentation, API reference, getting-started guide, engineering blog, support, and 39 more developer resources.'
plans:
- name: Cisco Secure Firewall Plans Pricing
  plan_count: 0
  slug: cisco-secure-firewall-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Cisco Secure Firewall Rate Limits
  slug: cisco-secure-firewall-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Cisco Secure Firewall API Rules
  rule_count: 66
  severity_counts:
    error: 39
    hint: 0
    info: 6
    warn: 21
  slug: cisco-secure-firewall-rules
scopes:
- name: Cisco Secure Firewall Scopes
  scope_count: 20
  slug: cisco-secure-firewall-scopes
  summary_line: 20 scopes · clientCredentials
score:
  band: strong
  composite: 63.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 15.1
      score: 45.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 56.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.72
  coverage:
    artifact_dirs: 38
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.5
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 68.2
    developer_ergonomics: 78.0
    discoverability: 76.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 108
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
    score: 45.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/cisco-secure-firewall/cisco-secure-firewall-2026-09-02T145045.png
security:
- kind: authentication
  name: Cisco Secure Firewall Authentication
  slug: cisco-secure-firewall-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cisco Secure Firewall Domain Security
  slug: cisco-secure-firewall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cisco Secure Firewall Vulnerability Disclosure
  slug: cisco-secure-firewall-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Cisco Secure Firewall Trust Center
  slug: cisco-secure-firewall-trust-center
  summary_line: FedRAMP
skill_count: 4
skills:
- name: cisco-secure-firewall-audit-access-policy
  slug: cisco-secure-firewall-audit-access-policy
- name: cisco-secure-firewall-deploy-pending-changes
  slug: cisco-secure-firewall-deploy-pending-changes
- name: cisco-secure-firewall-inventory-fleet
  slug: cisco-secure-firewall-inventory-fleet
- name: cisco-secure-firewall-upgrade-ftd
  slug: cisco-secure-firewall-upgrade-ftd
slug: cisco-secure-firewall
tags:
- Security
- Firewall
- Network Security
- Threat Defense
- Policy
- Enterprise
- Firewall Management
- Cloud Security
- Networking
- Automation
website: https://www.cisco.com/
---
