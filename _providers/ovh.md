---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3046
  human_in_the_loop: 224
  name: OVHcloud Agentic Access
  operation_count: 7485
  slug: ovh-agentic-access
  summary_line: 7485 operations · 3046 acting · 224 human-in-the-loop
api_count: 89
apis:
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: Set of operations used to manage share access paths and ACLs.
  name: OVHcloud access control API
  slug: ovh-access-control-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: The Account API from OVHcloud — 5 operation(s) for account.
  name: OVHcloud Account API
  slug: ovh-account-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The AllDom API from OVHcloud — 5 operation(s) for alldom.
  name: OVHcloud All Dom API
  slug: ovh-alldom-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Auth API from OVHcloud — 6 operation(s) for auth.
  name: OVHcloud Auth API
  slug: ovh-auth-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: These routes allow to validate authorizations granted on resources.
  name: OVHcloud Authorization API
  slug: ovh-authorization-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Backup API
  slug: ovh-backup-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: The BackupServices API from OVHcloud — 24 operation(s) for backupservices.
  name: OVHcloud Backup Services API
  slug: ovh-backupservices-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Capabilities API
  slug: ovh-capabilities-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Cdn API from OVHcloud — 31 operation(s) for cdn.
  name: OVHcloud Cdn API
  slug: ovh-cdn-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Cloud API from OVHcloud — 676 operation(s) for cloud.
  name: OVHcloud Cloud API
  slug: ovh-cloud-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Cluster API from OVHcloud — 33 operation(s) for cluster.
  name: OVHcloud Cluster API
  slug: ovh-cluster-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: The CommercialCatalog API from OVHcloud — 2 operation(s) for commercialcatalog.
  name: OVHcloud Commercial Catalog API
  slug: ovh-commercialcatalog-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Compute API
  slug: ovh-compute-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Connectivity API from OVHcloud — 25 operation(s) for connectivity.
  name: OVHcloud Connectivity API
  slug: ovh-connectivity-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Contact API from OVHcloud — 2 operation(s) for contact.
  name: OVHcloud Contact API
  slug: ovh-contact-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Credentials API
  slug: ovh-credentials-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Dbaas API from OVHcloud — 74 operation(s) for dbaas.
  name: OVHcloud Dbaas API
  slug: ovh-dbaas-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Dedicated API from OVHcloud — 190 operation(s) for dedicated.
  name: OVHcloud Dedicated API
  slug: ovh-dedicated-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The DedicatedCloud API from OVHcloud — 270 operation(s) for dedicatedcloud.
  name: OVHcloud Dedicated Cloud API
  slug: ovh-dedicatedcloud-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: The Dns API from OVHcloud — 8 operation(s) for dns.
  name: OVHcloud Dns API
  slug: ovh-dns-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Domain API from OVHcloud — 90 operation(s) for domain.
  name: OVHcloud Domain API
  slug: ovh-domain-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Edge Gateway API
  slug: ovh-edgegateway-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Email API from OVHcloud — 253 operation(s) for email.
  name: OVHcloud Email API
  slug: ovh-email-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: The Finops API from OVHcloud — 10 operation(s) for finops.
  name: OVHcloud Finops API
  slug: ovh-finops-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Freefax API from OVHcloud — 15 operation(s) for freefax.
  name: OVHcloud Freefax API
  slug: ovh-freefax-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The HorizonView API from OVHcloud — 33 operation(s) for horizonview.
  name: OVHcloud Horizon View API
  slug: ovh-horizonview-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Hosting API from OVHcloud — 207 operation(s) for hosting.
  name: OVHcloud Hosting API
  slug: ovh-hosting-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Ip API from OVHcloud — 58 operation(s) for ip.
  name: OVHcloud Ip API
  slug: ovh-ip-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The IpLoadbalancing API from OVHcloud — 72 operation(s) for iploadbalancing.
  name: OVHcloud Ip Loadbalancing API
  slug: ovh-iploadbalancing-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Ip Space API
  slug: ovh-ipspace-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Key Manager API
  slug: ovh-key-manager-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The License API from OVHcloud — 126 operation(s) for license.
  name: OVHcloud License API
  slug: ovh-license-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Loadbalancer API
  slug: ovh-loadbalancer-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: The Location API from OVHcloud — 2 operation(s) for location.
  name: OVHcloud Location API
  slug: ovh-location-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Routes allowing to forward IAM logs to a given log stream.
  name: OVHcloud Logs API
  slug: ovh-logs-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Managed Analytics API
  slug: ovh-managed-analytics-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Managed Databases API
  slug: ovh-managed-databases-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Managed Kubernetes Service API
  slug: ovh-managed-kubernetes-service-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Managed Registry API
  slug: ovh-managed-registry-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: The ManagedCMS API from OVHcloud — 20 operation(s) for managedcms.
  name: OVHcloud Managed CMS API
  slug: ovh-managedcms-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Me API from OVHcloud — 298 operation(s) for me.
  name: OVHcloud Me API
  slug: ovh-me-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Metrics API from OVHcloud — 11 operation(s) for metrics.
  name: OVHcloud Metrics API
  slug: ovh-metrics-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Migration API
  slug: ovh-migration-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: Set of operations used to access service metrics.
  name: OVHcloud Monitoring API
  slug: ovh-monitoring-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The MsServices API from OVHcloud — 40 operation(s) for msservices.
  name: OVHcloud Ms Services API
  slug: ovh-msservices-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: Set of operations used to manage networks attached to the service.
  name: OVHcloud Network API
  slug: ovh-network-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: The NetworkDefense API from OVHcloud — 6 operation(s) for networkdefense.
  name: OVHcloud Network Defense API
  slug: ovh-networkdefense-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The NewAccount API from OVHcloud — 8 operation(s) for newaccount.
  name: OVHcloud New Account API
  slug: ovh-newaccount-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: The Notification API from OVHcloud — 12 operation(s) for notification.
  name: OVHcloud Notification API
  slug: ovh-notification-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Nutanix API from OVHcloud — 15 operation(s) for nutanix.
  name: OVHcloud Nutanix API
  slug: ovh-nutanix-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Observability API
  slug: ovh-observability-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Order API from OVHcloud — 559 operation(s) for order.
  name: OVHcloud Order API
  slug: ovh-order-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Organization API
  slug: ovh-organization-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The OverTheBox API from OVHcloud — 47 operation(s) for overthebox.
  name: OVHcloud Over The Box API
  slug: ovh-overthebox-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The OvhCloudConnect API from OVHcloud — 43 operation(s) for ovhcloudconnect.
  name: OVHcloud Ovh Cloud Connect API
  slug: ovh-ovhcloudconnect-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Pack API from OVHcloud — 54 operation(s) for pack.
  name: OVHcloud Pack API
  slug: ovh-pack-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Partner API from OVHcloud — 1 operation(s) for partner.
  name: OVHcloud Partner API
  slug: ovh-partner-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: A policy is a document that describes what actions an account, user and/or group of users can perform, on which resources and under what conditions.
  name: OVHcloud Permissions & policies API
  slug: ovh-permissions-policies-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Price API from OVHcloud — 581 operation(s) for price.
  name: OVHcloud Price API
  slug: ovh-price-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Private Endpoint API
  slug: ovh-private-endpoint-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: The PublicCloud API from OVHcloud — 2 operation(s) for publiccloud.
  name: OVHcloud Public Cloud API
  slug: ovh-publiccloud-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Quota API
  slug: ovh-quota-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Rancher API
  slug: ovh-rancher-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: This section contains reference data used across the IAM.
  name: OVHcloud Reference API
  slug: ovh-reference-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud References API
  slug: ovh-references-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Resource API
  slug: ovh-resource-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Resources API
  slug: ovh-resources-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Saas API from OVHcloud — 15 operation(s) for saas.
  name: OVHcloud Saas API
  slug: ovh-saas-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Secret API from OVHcloud — 1 operation(s) for secret.
  name: OVHcloud Secret API
  slug: ovh-secret-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Secrets API
  slug: ovh-secrets-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Service API from OVHcloud — 6 operation(s) for service.
  name: OVHcloud Service API
  slug: ovh-service-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Service Keys API
  slug: ovh-service-keys-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: Set of operations used to manage the service lifecycle, contacts and billing.
  name: OVHcloud service management API
  slug: ovh-service-management-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Services API from OVHcloud — 44 operation(s) for services.
  name: OVHcloud Services API
  slug: ovh-services-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: Set of operations used to manage shares and their capacity.
  name: OVHcloud share management API
  slug: ovh-share-management-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: Set of operations used to migrate share data across different services.
  name: OVHcloud share replication API
  slug: ovh-share-replication-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Sms API from OVHcloud — 78 operation(s) for sms.
  name: OVHcloud Sms API
  slug: ovh-sms-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: Set of operations used to define snapshot policies and assign them to shares.
  name: OVHcloud snapshot policies API
  slug: ovh-snapshot-policies-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: Set of operations used to manage share snapshots and their reserve space.
  name: OVHcloud Snapshots API
  slug: ovh-snapshots-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Ssl API from OVHcloud — 5 operation(s) for ssl.
  name: OVHcloud Ssl API
  slug: ovh-ssl-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The SslGateway API from OVHcloud — 16 operation(s) for sslgateway.
  name: OVHcloud Ssl Gateway API
  slug: ovh-sslgateway-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Stack API from OVHcloud — 3 operation(s) for stack.
  name: OVHcloud Stack API
  slug: ovh-stack-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Startup API from OVHcloud — 1 operation(s) for startup.
  name: OVHcloud Startup API
  slug: ovh-startup-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Storage API
  slug: ovh-storage-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Supply API from OVHcloud — 1 operation(s) for supply.
  name: OVHcloud Supply API
  slug: ovh-supply-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Support API from OVHcloud — 9 operation(s) for support.
  name: OVHcloud Support API
  slug: ovh-support-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Telephony API from OVHcloud — 417 operation(s) for telephony.
  name: OVHcloud Telephony API
  slug: ovh-telephony-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Veeam API from OVHcloud — 9 operation(s) for veeam.
  name: OVHcloud Veeam API
  slug: ovh-veeam-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The VeeamCloudConnect API from OVHcloud — 11 operation(s) for veeamcloudconnect.
  name: OVHcloud Veeam Cloud Connect API
  slug: ovh-veeamcloudconnect-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: The Videocenter API from OVHcloud — 3 operation(s) for videocenter.
  name: OVHcloud Videocenter API
  slug: ovh-videocenter-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Vip API from OVHcloud — 3 operation(s) for vip.
  name: OVHcloud Vip API
  slug: ovh-vip-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: Missing description
  name: OVHcloud Virtual Data Center API
  slug: ovh-virtualdatacenter-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Vps API from OVHcloud — 70 operation(s) for vps.
  name: OVHcloud Vps API
  slug: ovh-vps-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Vrack API from OVHcloud — 47 operation(s) for vrack.
  name: OVHcloud Vrack API
  slug: ovh-vrack-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: The Webhosting API from OVHcloud — 12 operation(s) for webhosting.
  name: OVHcloud Webhosting API
  slug: ovh-webhosting-api
- baseURL: https://eu.api.ovh.com/v1
  baseurl_source: declared
  description: The Xdsl API from OVHcloud — 104 operation(s) for xdsl.
  name: OVHcloud Xdsl API
  slug: ovh-xdsl-api
- baseURL: https://eu.api.ovh.com/v2
  baseurl_source: declared
  description: The Zimbra API from OVHcloud — 12 operation(s) for zimbra.
  name: OVHcloud Zimbra API
  slug: ovh-zimbra-api
artifact_total: 285
common:
- group: other
  href: https://artifacts.apis.io/ovh/capabilities/ovh-capability-edges.yml
  title: OVHcloud Business Capability Map
  type: CapabilityMap
  url: capabilities/ovh-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ovh/mcp/ovh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ovh-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ovh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/ovh/changelog/ovh-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ovh-changelog.yml
- group: design
  href: https://artifacts.apis.io/ovh/conventions/ovh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ovh-conventions.yml
- group: design
  href: https://artifacts.apis.io/ovh/lifecycle/ovh-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ovh-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/ovh/mcp/ovh-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ovh-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ovh/agentic-access/ovh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ovh-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ovh/rules/ovh-rules.yml
  title: ''
  type: Spectral
  url: rules/ovh-rules.yml
- group: design
  href: https://artifacts.apis.io/ovh/json-ld/ovh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ovh-context.jsonld
- group: design
  href: https://artifacts.apis.io/ovh/vocabulary/ovh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ovh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ovh/data-model/ovh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ovh-data-model.yml
- group: build
  href: https://artifacts.apis.io/ovh/cli/ovh-cli.yml
  title: ''
  type: CLI
  url: cli/ovh-cli.yml
- group: design
  href: https://artifacts.apis.io/ovh/errors/ovh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ovh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ovh/conformance/ovh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ovh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ovh/llms/ovh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ovh-llms.txt
- group: auth
  href: https://artifacts.apis.io/ovh/well-known/ovh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ovh-security.txt
- group: agent
  href: https://artifacts.apis.io/ovh/well-known/ovh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ovh-well-known.yml
- group: other
  href: https://artifacts.apis.io/ovh/hosts/ovh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ovh-hosts.yml
- group: build
  href: https://artifacts.apis.io/ovh/packages/ovh-packages.yml
  title: ''
  type: SDKs
  url: packages/ovh-packages.yml
- group: build
  href: https://artifacts.apis.io/ovh/packages/ovh-packages.yml
  title: ''
  type: Packages
  url: packages/ovh-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://us.ovhcloud.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://us.ovhcloud.com/press/press-releases/2025/ovhcloud-us-expands-cloud-network-with-new-seattle-local-zone/
- group: company
  title: ''
  type: Website
  url: https://www.ovhcloud.com/en/
- group: auth
  href: https://artifacts.apis.io/ovh/scopes/ovh-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ovh-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ovh/authentication/ovh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ovh-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ovh/security/ovh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ovh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ovh/security/ovh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ovh-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.eu.ovhcloud.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.ovhcloud.com/csm
- group: docs
  title: ''
  type: APIReference
  url: https://eu.api.ovh.com/console/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ovh
- group: company
  title: ''
  type: Blog
  url: https://blog.ovhcloud.com/
- group: operate
  title: ''
  type: Support
  url: https://help.ovhcloud.com/csm
- group: operate
  title: ''
  type: StatusPage
  url: https://www.status-ovhcloud.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ovhcloud.com/en/terms-and-conditions/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.ovhcloud.com/en/roadmap-changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ovhcloud.com/en/public-cloud/prices/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ovhcloud.com/en/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.eu.ovhcloud.com/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.eu.ovhcloud.com/authentication
- group: company
  title: ''
  type: Blog
  url: https://blog.ovhcloud.com/en/
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/ovh/public-cloud-roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ovhcloud.com/en/terms-and-conditions/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.eu.ovhcloud.com/changelog/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ovh/shai
created: '2026-11-24'
description: OVHcloud (OVH SAS, France) is a European cloud provider offering bare metal, public and private cloud, web hosting, domains, network, storage and telecom services. Everything in an OVHcloud account is exposed over one REST API in two coexisting versions (v1 and v2) across EU, CA and US regions, with a per-section OpenAPI 3 document, official Python, Go and TypeScript SDKs, the ovhcloud CLI, a Terraform provider and a remote MCP server per API section at mcp.eu.ovhcloud.com.
image: https://developers.eu.ovhcloud.com/icon.svg
json_schemas:
- name: allDom.AllDomServiceWithIAM
  property_count: 4
  slug: ovh-all-dom-all-dom-service-with-iam
- name: allDom.Domain
  property_count: 1
  slug: ovh-all-dom-domain
- name: audit.Log
  property_count: 28
  slug: ovh-audit-log
- name: auth.ApiCredentialRequestParams
  property_count: 3
  slug: ovh-auth-api-credential-request-params
- name: auth.ApiCredentialRequest
  property_count: 3
  slug: ovh-auth-api-credential-request
- name: auth.ApiCredential
  property_count: 9
  slug: ovh-auth-api-credential
- name: auth.Details
  property_count: 7
  slug: ovh-auth-details
- name: auth.Token
  property_count: 1
  slug: ovh-auth-token
- name: cdnanycast.AnycastWithIAM
  property_count: 10
  slug: ovh-cdnanycast-anycast-with-iam
- name: cdnanycast.CacheRule
  property_count: 7
  slug: ovh-cdnanycast-cache-rule
- name: cdnanycast.Ssl
  property_count: 6
  slug: ovh-cdnanycast-ssl
- name: cloud.kube.Cluster
  property_count: 23
  slug: ovh-cloud-kube-cluster
- name: cloud.project.database.Availability
  property_count: 25
  slug: ovh-cloud-project-database-availability
- name: cloud.project.database.kafka.Service
  property_count: 27
  slug: ovh-cloud-project-database-kafka-service
- name: cloud.project.database.opensearch.Service
  property_count: 26
  slug: ovh-cloud-project-database-opensearch-service
- name: cloud.project.database.Service
  property_count: 25
  slug: ovh-cloud-project-database-service
- name: cloud.project.database.ServiceWithoutPrometheus
  property_count: 24
  slug: ovh-cloud-project-database-service-without-prometheus
- name: cluster.hadoop.hadoopWithIAM
  property_count: 5
  slug: ovh-cluster-hadoop-hadoop-with-iam
- name: cluster.hadoop.NodeBillingProfile
  property_count: 7
  slug: ovh-cluster-hadoop-node-billing-profile
- name: cluster.hadoop.NodeConsumption
  property_count: 3
  slug: ovh-cluster-hadoop-node-consumption
- name: cluster.hadoop.Node
  property_count: 6
  slug: ovh-cluster-hadoop-node
- name: cluster.hadoop.User
  property_count: 4
  slug: ovh-cluster-hadoop-user
- name: complexType.SafeKeyValue_string
  property_count: 2
  slug: ovh-complex-type-safe-key-value-string
- name: connectivity.eligibility.EligibilityRecall
  property_count: 10
  slug: ovh-connectivity-eligibility-eligibility-recall
- name: connectivity.eligibility.search.meetings.post
  property_count: 9
  slug: ovh-connectivity-eligibility-search-meetings-post
- name: connectivity.eligibility.test.address.partners.post
  property_count: 5
  slug: ovh-connectivity-eligibility-test-address-partners-post
- name: connectivity.eligibility.test.address.post
  property_count: 5
  slug: ovh-connectivity-eligibility-test-address-post
- name: connectivity.maintenance.WorkPlanned
  property_count: 15
  slug: ovh-connectivity-maintenance-work-planned
- name: connectivity.monitoring.GenericIncident
  property_count: 15
  slug: ovh-connectivity-monitoring-generic-incident
- name: contact.FormCharacteristic
  property_count: 2
  slug: ovh-contact-form-characteristic
- name: dbaas.logs.Cluster
  property_count: 13
  slug: ovh-dbaas-logs-cluster
- name: dbaas.logs.Input
  property_count: 19
  slug: ovh-dbaas-logs-input
- name: dbaas.logs.LogKind
  property_count: 6
  slug: ovh-dbaas-logs-log-kind
- name: dbaas.logs.LogSubscription
  property_count: 7
  slug: ovh-dbaas-logs-log-subscription
- name: dbaas.logs.Operation
  property_count: 16
  slug: ovh-dbaas-logs-operation
- name: dbaas.logs.OutputGraylogStreamCreation
  property_count: 15
  slug: ovh-dbaas-logs-output-graylog-stream-creation
- name: dbaas.logs.OutputGraylogStreamUpdate
  property_count: 13
  slug: ovh-dbaas-logs-output-graylog-stream-update
- name: dbaas.logs.StreamWithIAM
  property_count: 26
  slug: ovh-dbaas-logs-stream-with-iam
- name: dedicated.ceph.clusterGet.responseWithIAM
  property_count: 12
  slug: ovh-dedicated-ceph-cluster-get-response-with-iam
- name: dedicated.ceph.clusterHealth.response
  property_count: 6
  slug: ovh-dedicated-ceph-cluster-health-response
- name: dedicated.ceph.poolGet.response
  property_count: 6
  slug: ovh-dedicated-ceph-pool-get-response
- name: dedicated.ceph.userGet.response
  property_count: 7
  slug: ovh-dedicated-ceph-user-get-response
- name: dedicatedCloud.dedicatedCloud
  property_count: 23
  slug: ovh-dedicated-cloud-dedicated-cloud
- name: dedicatedCloud.dedicatedCloudWithIAM
  property_count: 24
  slug: ovh-dedicated-cloud-dedicated-cloud-with-iam
- name: dedicatedCloud.sap.params
  property_count: 18
  slug: ovh-dedicated-cloud-sap-params
- name: dedicatedCloud.sapWithIAM
  property_count: 16
  slug: ovh-dedicated-cloud-sap-with-iam
- name: dedicatedCloud.User
  property_count: 23
  slug: ovh-dedicated-cloud-user
- name: dedicatedCloud.Vm
  property_count: 36
  slug: ovh-dedicated-cloud-vm
- name: dedicated.cluster.AvailabilitiesRaw
  property_count: 8
  slug: ovh-dedicated-cluster-availabilities-raw
- name: dedicated.cluster.availability
  property_count: 8
  slug: ovh-dedicated-cluster-availability
- name: dedicated.cluster.ClusterWithIAM
  property_count: 6
  slug: ovh-dedicated-cluster-cluster-with-iam
- name: dedicated.housing.HousingWithIAM
  property_count: 7
  slug: ovh-dedicated-housing-housing-with-iam
- name: dedicated.housing.Task
  property_count: 7
  slug: ovh-dedicated-housing-task
- name: dedicated.installationTemplate.hardwareRaid
  property_count: 4
  slug: ovh-dedicated-installation-template-hardware-raid
- name: dedicated.installationTemplate.templatePartitioningSchemes
  property_count: 2
  slug: ovh-dedicated-installation-template-template-partitioning-schemes
- name: dedicated.installationTemplate.templatePartitions
  property_count: 7
  slug: ovh-dedicated-installation-template-template-partitions
- name: dedicated.installationTemplate.Templates
  property_count: 16
  slug: ovh-dedicated-installation-template-templates
- name: dedicated.nasTask.Task
  property_count: 9
  slug: ovh-dedicated-nas-task-task
- name: dedicated.nasha.Storage
  property_count: 9
  slug: ovh-dedicated-nasha-storage
- name: dedicated.nasha.StorageWithIAM
  property_count: 10
  slug: ovh-dedicated-nasha-storage-with-iam
- name: dedicated.server.BackupFtpAcl
  property_count: 6
  slug: ovh-dedicated-server-backup-ftp-acl
- name: dedicated.server.BackupFtp
  property_count: 5
  slug: ovh-dedicated-server-backup-ftp
- name: dedicated.server.Dedicated
  property_count: 24
  slug: ovh-dedicated-server-dedicated
- name: dedicated.server.DedicatedWithIAM
  property_count: 25
  slug: ovh-dedicated-server-dedicated-with-iam
- name: dedicated.server.HardwareSpecifications
  property_count: 16
  slug: ovh-dedicated-server-hardware-specifications
- name: dedicated.server.NetworkSpecifications
  property_count: 8
  slug: ovh-dedicated-server-network-specifications
- name: dedicated.server.Task
  property_count: 13
  slug: ovh-dedicated-server-task
- name: dedicated.TemplateOsInfo
  property_count: 8
  slug: ovh-dedicated-template-os-info
- name: domain.configuration.rules.Rule
  property_count: 10
  slug: ovh-domain-configuration-rules-rule
- name: domain.Contact
  property_count: 41
  slug: ovh-domain-contact
- name: domain.DomainService
  property_count: 24
  slug: ovh-domain-domain-service
- name: domain.DomainServiceWithIAM
  property_count: 25
  slug: ovh-domain-domain-service-with-iam
- name: domain.order.OrderRequest
  property_count: 8
  slug: ovh-domain-order-order-request
- name: domain.Task
  property_count: 13
  slug: ovh-domain-task
- name: email.domain.DomainServiceWithIAM
  property_count: 11
  slug: ovh-email-domain-domain-service-with-iam
- name: email.domain.Filter
  property_count: 7
  slug: ovh-email-domain-filter
- name: email.domain.MailingList
  property_count: 8
  slug: ovh-email-domain-mailing-list
- name: email.domain.MigrationService
  property_count: 7
  slug: ovh-email-domain-migration-service
- name: email.domain.Responder
  property_count: 6
  slug: ovh-email-domain-responder
- name: email.exchange.Account
  property_count: 58
  slug: ovh-email-exchange-account
- name: email.exchange.Domain
  property_count: 23
  slug: ovh-email-exchange-domain
- name: email.exchange.exchangeRemoteMailbox
  property_count: 32
  slug: ovh-email-exchange-exchange-remote-mailbox
- name: email.exchange.ExchangeService
  property_count: 24
  slug: ovh-email-exchange-exchange-service
- name: email.exchange.ExchangeServiceWithIAM
  property_count: 25
  slug: ovh-email-exchange-exchange-service-with-iam
- name: email.exchange.publicFolder
  property_count: 15
  slug: ovh-email-exchange-public-folder
- name: email.mxplan.AccountDiagnosis
  property_count: 9
  slug: ovh-email-mxplan-account-diagnosis
- name: email.mxplan.Account
  property_count: 28
  slug: ovh-email-mxplan-account
- name: email.mxplan.Domain
  property_count: 14
  slug: ovh-email-mxplan-domain
- name: email.mxplan.Server
  property_count: 11
  slug: ovh-email-mxplan-server
- name: email.mxplan.Service
  property_count: 19
  slug: ovh-email-mxplan-service
- name: email.mxplan.ServiceWithIAM
  property_count: 20
  slug: ovh-email-mxplan-service-with-iam
- name: email.pro.AccountNative
  property_count: 28
  slug: ovh-email-pro-account-native
- name: email.pro.Account
  property_count: 28
  slug: ovh-email-pro-account
- name: email.pro.DomainNative
  property_count: 19
  slug: ovh-email-pro-domain-native
- name: email.pro.Domain
  property_count: 13
  slug: ovh-email-pro-domain
- name: email.pro.ServiceNativeWithIAM
  property_count: 19
  slug: ovh-email-pro-service-native-with-iam
- name: email.pro.Service
  property_count: 18
  slug: ovh-email-pro-service
- name: freefax.FreefaxProperties
  property_count: 7
  slug: ovh-freefax-freefax-properties
- name: freefax.FreefaxPropertiesWithIAM
  property_count: 8
  slug: ovh-freefax-freefax-properties-with-iam
- name: horizonView.DatacenterWithIAM
  property_count: 11
  slug: ovh-horizon-view-datacenter-with-iam
- name: horizonView.DedicatedHorizon
  property_count: 7
  slug: ovh-horizon-view-dedicated-horizon
- name: horizonView.DomainTrust
  property_count: 5
  slug: ovh-horizon-view-domain-trust
- name: horizonView.Pool
  property_count: 10
  slug: ovh-horizon-view-pool
- name: horizonView.Task
  property_count: 6
  slug: ovh-horizon-view-task
- name: hosting.privateDatabase.Service
  property_count: 26
  slug: ovh-hosting-private-database-service
- name: hosting.privateDatabase.ServiceWithIAM
  property_count: 27
  slug: ovh-hosting-private-database-service-with-iam
- name: hosting.privateDatabase.Task
  property_count: 9
  slug: ovh-hosting-private-database-task
- name: hosting.privateDatabase.Whitelist
  property_count: 8
  slug: ovh-hosting-private-database-whitelist
- name: hosting.web.localSeo.VisibilityCheckResultResponse
  property_count: 30
  slug: ovh-hosting-web-local-seo-visibility-check-result-response
- name: hosting.web.Service
  property_count: 34
  slug: ovh-hosting-web-service
- name: hosting.web.ServiceWithIAM
  property_count: 35
  slug: ovh-hosting-web-service-with-iam
- name: hycu.ActivateLicensePayload
  property_count: 1
  slug: ovh-hycu-activate-license-payload
- name: hycu.StateWithIAM
  property_count: 6
  slug: ovh-hycu-state-with-iam
- name: ip.Destinations
  property_count: 9
  slug: ovh-ip-destinations
- name: ip.FirewallNetworkRule
  property_count: 13
  slug: ovh-ip-firewall-network-rule
- name: ip.Ip
  property_count: 13
  slug: ovh-ip-ip
- name: ip.IpTask
  property_count: 8
  slug: ovh-ip-ip-task
- name: ip.IpWithIAM
  property_count: 14
  slug: ovh-ip-ip-with-iam
- name: ipLoadbalancing.backendHttpCustomerServer.BackendHTTPServer
  property_count: 15
  slug: ovh-ip-loadbalancing-backend-http-customer-server-backend-httpserver
- name: ipLoadbalancing.backendTcpCustomerServer.BackendTCPServer
  property_count: 14
  slug: ovh-ip-loadbalancing-backend-tcp-customer-server-backend-tcpserver
- name: ipLoadbalancing.frontendHttp.FrontendHttp
  property_count: 17
  slug: ovh-ip-loadbalancing-frontend-http-frontend-http
- name: ipLoadbalancing.frontendTcp.FrontendTcp
  property_count: 14
  slug: ovh-ip-loadbalancing-frontend-tcp-frontend-tcp
- name: ipLoadbalancing.Ip
  property_count: 13
  slug: ovh-ip-loadbalancing-ip
- name: ipLoadbalancing.IpWithIAM
  property_count: 14
  slug: ovh-ip-loadbalancing-ip-with-iam
- name: license.cloudLinux.CloudLinuxWithIAM
  property_count: 7
  slug: ovh-license-cloud-linux-cloud-linux-with-iam
- name: license.CloudLinuxOrderConfiguration
  property_count: 2
  slug: ovh-license-cloud-linux-order-configuration
- name: license.cpanel.Cpanel
  property_count: 7
  slug: ovh-license-cpanel-cpanel
- name: license.cpanel.CpanelWithIAM
  property_count: 8
  slug: ovh-license-cpanel-cpanel-with-iam
- name: license.CpanelOrderConfiguration
  property_count: 2
  slug: ovh-license-cpanel-order-configuration
- name: license.DirectAdminOsEnum
  property_count: 0
  slug: ovh-license-direct-admin-os-enum
- name: license.directadmin.DirectAdmin
  property_count: 9
  slug: ovh-license-directadmin-direct-admin
- name: license.directadmin.DirectAdminWithIAM
  property_count: 10
  slug: ovh-license-directadmin-direct-admin-with-iam
- name: license.hycu.Hycu
  property_count: 6
  slug: ovh-license-hycu-hycu
- name: license.office.OfficeTaskNative
  property_count: 5
  slug: ovh-license-office-office-task-native
- name: license.office.OfficeTenantNative
  property_count: 12
  slug: ovh-license-office-office-tenant-native
- name: license.office.OfficeTenantNativeWithIAM
  property_count: 13
  slug: ovh-license-office-office-tenant-native-with-iam
- name: license.office.OfficeUserNative
  property_count: 9
  slug: ovh-license-office-office-user-native
- name: license.office.PostUserNative
  property_count: 6
  slug: ovh-license-office-post-user-native
- name: license.officePrepaid.createAttestationPostPayload
  property_count: 7
  slug: ovh-license-office-prepaid-create-attestation-post-payload
- name: license.officePrepaid.OfficeTaskNative
  property_count: 5
  slug: ovh-license-office-prepaid-office-task-native
- name: license.officePrepaid.OfficeTenantNative
  property_count: 12
  slug: ovh-license-office-prepaid-office-tenant-native
- name: license.officePrepaid.OfficeTenantPostChangePassword
  property_count: 3
  slug: ovh-license-office-prepaid-office-tenant-post-change-password
- name: license.officePrepaid.OfficeUserNativeWithIAM
  property_count: 11
  slug: ovh-license-office-prepaid-office-user-native-with-iam
- name: license.Option
  property_count: 5
  slug: ovh-license-option
- name: license.plesk.Plesk
  property_count: 11
  slug: ovh-license-plesk-plesk
- name: license.plesk.PleskWithIAM
  property_count: 12
  slug: ovh-license-plesk-plesk-with-iam
- name: license.redhat.RedHat
  property_count: 7
  slug: ovh-license-redhat-red-hat
- name: license.redhat.RedHatWithIAM
  property_count: 8
  slug: ovh-license-redhat-red-hat-with-iam
- name: license.SqlServerOrderConfiguration
  property_count: 2
  slug: ovh-license-sql-server-order-configuration
- name: license.sqlserver.SqlServerWithIAM
  property_count: 7
  slug: ovh-license-sqlserver-sql-server-with-iam
- name: license.Task
  property_count: 7
  slug: ovh-license-task
- name: license.virtuozzo.Virtuozzo
  property_count: 10
  slug: ovh-license-virtuozzo-virtuozzo
- name: license.virtuozzo.VirtuozzoWithIAM
  property_count: 11
  slug: ovh-license-virtuozzo-virtuozzo-with-iam
- name: license.WindowsOsVersionEnum
  property_count: 0
  slug: ovh-license-windows-os-version-enum
- name: license.WindowsSqlVersionEnum
  property_count: 0
  slug: ovh-license-windows-sql-version-enum
- name: license.windows.Windows
  property_count: 7
  slug: ovh-license-windows-windows
- name: license.windows.WindowsWithIAM
  property_count: 8
  slug: ovh-license-windows-windows-with-iam
- name: license.WorkLightOrderConfiguration
  property_count: 2
  slug: ovh-license-work-light-order-configuration
- name: license.worklight.WorkLight
  property_count: 7
  slug: ovh-license-worklight-work-light
- name: license.worklight.WorkLightWithIAM
  property_count: 8
  slug: ovh-license-worklight-work-light-with-iam
- name: me.contact.Contact
  property_count: 22
  slug: ovh-me-contact-contact
- name: me.payment.PaymentMethod
  property_count: 17
  slug: ovh-me-payment-payment-method
- name: metrics.api.Service
  property_count: 8
  slug: ovh-metrics-api-service
- name: metrics.api.ServiceWithIAM
  property_count: 9
  slug: ovh-metrics-api-service-with-iam
- name: metrics.api.Token
  property_count: 8
  slug: ovh-metrics-api-token
- name: nichandle.CountryEnum
  property_count: 0
  slug: ovh-nichandle-country-enum
- name: nichandle.Nichandle
  property_count: 35
  slug: ovh-nichandle-nichandle
- name: reseller.Nichandle
  property_count: 35
  slug: ovh-reseller-nichandle
- name: service.TerminationFutureUseEnum
  property_count: 0
  slug: ovh-service-termination-future-use-enum
- name: service.TerminationReasonEnum
  property_count: 0
  slug: ovh-service-termination-reason-enum
- name: services.changeContact
  property_count: 3
  slug: ovh-services-change-contact
- name: services.confirmTermination
  property_count: 6
  slug: ovh-services-confirm-termination
- name: services.Service
  property_count: 13
  slug: ovh-services-service
- name: telephony.DirectoryInfo
  property_count: 38
  slug: ovh-telephony-directory-info
- name: telephony.EntrepriseNumberInformationsTask
  property_count: 2
  slug: ovh-telephony-entreprise-number-informations-task
- name: telephony.VoicemailProperties
  property_count: 15
  slug: ovh-telephony-voicemail-properties
jsonld:
- class_count: 120
  name: Ovh Context
  property_count: 215
  slug: ovh-context
layout: provider
mcp_servers:
- description: 'One remote MCP server per OVHcloud API section, at https://mcp.eu.ovhcloud.com/mcp/{section}, each exposing that section''s operations as tools and signing the client in with the OVHcloud account over '
  name: OVHcloud MCP servers
  slug: ovhcloud-mcp-servers
modified: '2026-11-24'
name: OVHcloud
nav: Providers
network: true
overview: 'OVHcloud publishes 89 API contracts, indexed on the [APIs.io](https://apis.io/) network as 97 APIs, including access control API, Account API, All Dom API, and 94 more. Tagged areas include Cloud, Infrastructure, Hosting, Bare Metal, and Domains.


  The OVHcloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OVHcloud''s developer surface includes changelog, CLI, authentication, documentation, API reference, engineering blog, support, and 39 more developer resources.'
plans:
- name: OVHcloud Plans Pricing
  plan_count: 0
  slug: ovh-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: OVHcloud Rate Limits
  slug: ovh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: OVHcloud API Rules
  rule_count: 65
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 18
  slug: ovh-rules
scopes:
- name: OVHcloud Scopes
  scope_count: 3
  slug: ovh-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 20.4
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 54.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.92
  coverage:
    artifact_dirs: 31
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 73.8
    discoverability: 81.7
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 97
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: OVHcloud Authentication
  slug: ovh-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: OVHcloud Domain Security
  slug: ovh-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: OVHcloud Vulnerability Disclosure
  slug: ovh-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: ovh-dns-zone-maintenance
  slug: ovh-dns-zone-maintenance
  url: https://artifacts.apis.io/ovh/skills/ovh-dns-zone-maintenance.md
- name: ovh-launch-cloud-instance
  slug: ovh-launch-cloud-instance
  url: https://artifacts.apis.io/ovh/skills/ovh-launch-cloud-instance.md
slug: ovh
tags:
- Cloud
- Infrastructure
- Hosting
- Bare Metal
- Domains
- DNS
- Kubernetes
- Storage
- Telecommunications
- Company
website: https://www.ovhcloud.com/en/
---
