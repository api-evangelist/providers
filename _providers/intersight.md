---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    auth_clarity: bound
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 1557
  human_in_the_loop: 24
  name: Cisco Intersight Agentic Access
  operation_count: 3963
  slug: intersight-agentic-access
  summary_line: 3963 operations · 1557 acting · 24 human-in-the-loop
api_count: 11
apis:
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The access API from Cisco Intersight — 6 operation(s) for access.
  name: Cisco Intersight Access API
  slug: intersight-access-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The adapter API from Cisco Intersight — 14 operation(s) for adapter.
  name: Cisco Intersight Adapter API
  slug: intersight-adapter-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The apiproxy API from Cisco Intersight — 2 operation(s) for apiproxy.
  name: Cisco Intersight Apiproxy API
  slug: intersight-apiproxy-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The appliance API from Cisco Intersight — 104 operation(s) for appliance.
  name: Cisco Intersight Appliance API
  slug: intersight-appliance-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The auditd API from Cisco Intersight — 2 operation(s) for auditd.
  name: Cisco Intersight Auditd API
  slug: intersight-auditd-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The bios API from Cisco Intersight — 14 operation(s) for bios.
  name: Cisco Intersight Bios API
  slug: intersight-bios-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The boot API from Cisco Intersight — 28 operation(s) for boot.
  name: Cisco Intersight Boot API
  slug: intersight-boot-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The bulk API from Cisco Intersight — 16 operation(s) for bulk.
  name: Cisco Intersight Bulk API
  slug: intersight-bulk-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The catalystsdwan API from Cisco Intersight — 16 operation(s) for catalystsdwan.
  name: Cisco Intersight Catalystsdwan API
  slug: intersight-catalystsdwan-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The chassis API from Cisco Intersight — 14 operation(s) for chassis.
  name: Cisco Intersight Chassis API
  slug: intersight-chassis-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The cli API from Cisco Intersight — 2 operation(s) for cli.
  name: Cisco Intersight Cli API
  slug: intersight-cli-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The cloud API from Cisco Intersight — 7 operation(s) for cloud.
  name: Cisco Intersight Cloud API
  slug: intersight-cloud-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The comm API from Cisco Intersight — 4 operation(s) for comm.
  name: Cisco Intersight Comm API
  slug: intersight-comm-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The compute API from Cisco Intersight — 36 operation(s) for compute.
  name: Cisco Intersight Compute API
  slug: intersight-compute-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The cond API from Cisco Intersight — 25 operation(s) for cond.
  name: Cisco Intersight Cond API
  slug: intersight-cond-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The connectorpack API from Cisco Intersight — 4 operation(s) for connectorpack.
  name: Cisco Intersight Connectorpack API
  slug: intersight-connectorpack-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The console API from Cisco Intersight — 2 operation(s) for console.
  name: Cisco Intersight Console API
  slug: intersight-console-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The convergedinfra API from Cisco Intersight — 12 operation(s) for convergedinfra.
  name: Cisco Intersight Convergedinfra API
  slug: intersight-convergedinfra-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The coremanagement API from Cisco Intersight — 4 operation(s) for coremanagement.
  name: Cisco Intersight Coremanagement API
  slug: intersight-coremanagement-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The crd API from Cisco Intersight — 2 operation(s) for crd.
  name: Cisco Intersight Crd API
  slug: intersight-crd-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The deviceconnector API from Cisco Intersight — 2 operation(s) for deviceconnector.
  name: Cisco Intersight Deviceconnector API
  slug: intersight-deviceconnector-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The dnac API from Cisco Intersight — 20 operation(s) for dnac.
  name: Cisco Intersight Dnac API
  slug: intersight-dnac-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The energy API from Cisco Intersight — 2 operation(s) for energy.
  name: Cisco Intersight Energy API
  slug: intersight-energy-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The ether API from Cisco Intersight — 12 operation(s) for ether.
  name: Cisco Intersight Ether API
  slug: intersight-ether-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The externalsite API from Cisco Intersight — 2 operation(s) for externalsite.
  name: Cisco Intersight Externalsite API
  slug: intersight-externalsite-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The fabric API from Cisco Intersight — 111 operation(s) for fabric.
  name: Cisco Intersight Fabric API
  slug: intersight-fabric-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The fault API from Cisco Intersight — 2 operation(s) for fault.
  name: Cisco Intersight Fault API
  slug: intersight-fault-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The fc API from Cisco Intersight — 6 operation(s) for fc.
  name: Cisco Intersight Fc API
  slug: intersight-fc-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The fcpool API from Cisco Intersight — 12 operation(s) for fcpool.
  name: Cisco Intersight Fcpool API
  slug: intersight-fcpool-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The firmware API from Cisco Intersight — 64 operation(s) for firmware.
  name: Cisco Intersight Firmware API
  slug: intersight-firmware-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The fmc API from Cisco Intersight — 8 operation(s) for fmc.
  name: Cisco Intersight Fmc API
  slug: intersight-fmc-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The forecast API from Cisco Intersight — 6 operation(s) for forecast.
  name: Cisco Intersight Forecast API
  slug: intersight-forecast-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The graphics API from Cisco Intersight — 4 operation(s) for graphics.
  name: Cisco Intersight Graphics API
  slug: intersight-graphics-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The hci API from Cisco Intersight — 46 operation(s) for hci.
  name: Cisco Intersight Hci API
  slug: intersight-hci-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The hcl API from Cisco Intersight — 20 operation(s) for hcl.
  name: Cisco Intersight Hcl API
  slug: intersight-hcl-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The hyperflex API from Cisco Intersight — 136 operation(s) for hyperflex.
  name: Cisco Intersight Hyperflex API
  slug: intersight-hyperflex-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The iaas API from Cisco Intersight — 22 operation(s) for iaas.
  name: Cisco Intersight Iaas API
  slug: intersight-iaas-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The inventory API from Cisco Intersight — 9 operation(s) for inventory.
  name: Cisco Intersight Inventory API
  slug: intersight-inventory-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The ipmioverlan API from Cisco Intersight — 4 operation(s) for ipmioverlan.
  name: Cisco Intersight Ipmioverlan API
  slug: intersight-ipmioverlan-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The iqnpool API from Cisco Intersight — 12 operation(s) for iqnpool.
  name: Cisco Intersight Iqnpool API
  slug: intersight-iqnpool-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The iwotenant API from Cisco Intersight — 8 operation(s) for iwotenant.
  name: Cisco Intersight Iwotenant API
  slug: intersight-iwotenant-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The kvm API from Cisco Intersight — 10 operation(s) for kvm.
  name: Cisco Intersight Kvm API
  slug: intersight-kvm-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The ls API from Cisco Intersight — 2 operation(s) for ls.
  name: Cisco Intersight Ls API
  slug: intersight-ls-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The macpool API from Cisco Intersight — 12 operation(s) for macpool.
  name: Cisco Intersight Macpool API
  slug: intersight-macpool-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The management API from Cisco Intersight — 6 operation(s) for management.
  name: Cisco Intersight Management API
  slug: intersight-management-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The memory API from Cisco Intersight — 22 operation(s) for memory.
  name: Cisco Intersight Memory API
  slug: intersight-memory-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The meraki API from Cisco Intersight — 10 operation(s) for meraki.
  name: Cisco Intersight Meraki API
  slug: intersight-meraki-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The metrics API from Cisco Intersight — 6 operation(s) for metrics.
  name: Cisco Intersight Metrics API
  slug: intersight-metrics-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The mgmt API from Cisco Intersight — 22 operation(s) for mgmt.
  name: Cisco Intersight Mgmt API
  slug: intersight-mgmt-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The monitoring API from Cisco Intersight — 2 operation(s) for monitoring.
  name: Cisco Intersight Monitoring API
  slug: intersight-monitoring-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The network API from Cisco Intersight — 38 operation(s) for network.
  name: Cisco Intersight Network API
  slug: intersight-network-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The networkconfig API from Cisco Intersight — 4 operation(s) for networkconfig.
  name: Cisco Intersight Networkconfig API
  slug: intersight-networkconfig-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The niaapi API from Cisco Intersight — 48 operation(s) for niaapi.
  name: Cisco Intersight Niaapi API
  slug: intersight-niaapi-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The niatelemetry API from Cisco Intersight — 190 operation(s) for niatelemetry.
  name: Cisco Intersight Niatelemetry API
  slug: intersight-niatelemetry-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The ntp API from Cisco Intersight — 6 operation(s) for ntp.
  name: Cisco Intersight Ntp API
  slug: intersight-ntp-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The os API from Cisco Intersight — 17 operation(s) for os.
  name: Cisco Intersight Os API
  slug: intersight-os-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The pci API from Cisco Intersight — 20 operation(s) for pci.
  name: Cisco Intersight Pci API
  slug: intersight-pci-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The pool API from Cisco Intersight — 4 operation(s) for pool.
  name: Cisco Intersight Pool API
  slug: intersight-pool-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The port API from Cisco Intersight — 6 operation(s) for port.
  name: Cisco Intersight Port API
  slug: intersight-port-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The power API from Cisco Intersight — 10 operation(s) for power.
  name: Cisco Intersight Power API
  slug: intersight-power-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The processor API from Cisco Intersight — 2 operation(s) for processor.
  name: Cisco Intersight Processor API
  slug: intersight-processor-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The rack API from Cisco Intersight — 2 operation(s) for rack.
  name: Cisco Intersight Rack API
  slug: intersight-rack-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The recommendation API from Cisco Intersight — 16 operation(s) for recommendation.
  name: Cisco Intersight Recommendation API
  slug: intersight-recommendation-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The recovery API from Cisco Intersight — 14 operation(s) for recovery.
  name: Cisco Intersight Recovery API
  slug: intersight-recovery-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The resourcepool API from Cisco Intersight — 18 operation(s) for resourcepool.
  name: Cisco Intersight Resourcepool API
  slug: intersight-resourcepool-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The rproxy API from Cisco Intersight — 1 operation(s) for rproxy.
  name: Cisco Intersight Rproxy API
  slug: intersight-rproxy-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The scheduler API from Cisco Intersight — 6 operation(s) for scheduler.
  name: Cisco Intersight Scheduler API
  slug: intersight-scheduler-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The sdaaci API from Cisco Intersight — 4 operation(s) for sdaaci.
  name: Cisco Intersight Sdaaci API
  slug: intersight-sdaaci-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The sdcard API from Cisco Intersight — 4 operation(s) for sdcard.
  name: Cisco Intersight Sdcard API
  slug: intersight-sdcard-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The search API from Cisco Intersight — 5 operation(s) for search.
  name: Cisco Intersight Search API
  slug: intersight-search-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The security API from Cisco Intersight — 2 operation(s) for security.
  name: Cisco Intersight Security API
  slug: intersight-security-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The server API from Cisco Intersight — 22 operation(s) for server.
  name: Cisco Intersight Server API
  slug: intersight-server-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The servicenow API from Cisco Intersight — 8 operation(s) for servicenow.
  name: Cisco Intersight Servicenow API
  slug: intersight-servicenow-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The smtp API from Cisco Intersight — 6 operation(s) for smtp.
  name: Cisco Intersight Smtp API
  slug: intersight-smtp-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The snmp API from Cisco Intersight — 4 operation(s) for snmp.
  name: Cisco Intersight Snmp API
  slug: intersight-snmp-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The software API from Cisco Intersight — 24 operation(s) for software.
  name: Cisco Intersight Software API
  slug: intersight-software-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The softwarerepository API from Cisco Intersight — 20 operation(s) for softwarerepository.
  name: Cisco Intersight Softwarerepository API
  slug: intersight-softwarerepository-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The sol API from Cisco Intersight — 4 operation(s) for sol.
  name: Cisco Intersight Sol API
  slug: intersight-sol-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The ssh API from Cisco Intersight — 4 operation(s) for ssh.
  name: Cisco Intersight Ssh API
  slug: intersight-ssh-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The storage API from Cisco Intersight — 274 operation(s) for storage.
  name: Cisco Intersight Storage API
  slug: intersight-storage-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The syslog API from Cisco Intersight — 4 operation(s) for syslog.
  name: Cisco Intersight Syslog API
  slug: intersight-syslog-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The tam API from Cisco Intersight — 10 operation(s) for tam.
  name: Cisco Intersight Tam API
  slug: intersight-tam-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The techsupportmanagement API from Cisco Intersight — 10 operation(s) for techsupportmanagement.
  name: Cisco Intersight Techsupportmanagement API
  slug: intersight-techsupportmanagement-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The telemetry API from Cisco Intersight — 8 operation(s) for telemetry.
  name: Cisco Intersight Telemetry API
  slug: intersight-telemetry-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The terminal API from Cisco Intersight — 2 operation(s) for terminal.
  name: Cisco Intersight Terminal API
  slug: intersight-terminal-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The thermal API from Cisco Intersight — 4 operation(s) for thermal.
  name: Cisco Intersight Thermal API
  slug: intersight-thermal-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The top API from Cisco Intersight — 2 operation(s) for top.
  name: Cisco Intersight Top API
  slug: intersight-top-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The ucsd API from Cisco Intersight — 2 operation(s) for ucsd.
  name: Cisco Intersight Ucsd API
  slug: intersight-ucsd-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The uuidpool API from Cisco Intersight — 12 operation(s) for uuidpool.
  name: Cisco Intersight Uuidpool API
  slug: intersight-uuidpool-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The view API from Cisco Intersight — 4 operation(s) for view.
  name: Cisco Intersight View API
  slug: intersight-view-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The virtualization API from Cisco Intersight — 48 operation(s) for virtualization.
  name: Cisco Intersight Virtualization API
  slug: intersight-virtualization-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The vmedia API from Cisco Intersight — 4 operation(s) for vmedia.
  name: Cisco Intersight Vmedia API
  slug: intersight-vmedia-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The vmrc API from Cisco Intersight — 2 operation(s) for vmrc.
  name: Cisco Intersight Vmrc API
  slug: intersight-vmrc-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The vnic API from Cisco Intersight — 78 operation(s) for vnic.
  name: Cisco Intersight Vnic API
  slug: intersight-vnic-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The vrf API from Cisco Intersight — 2 operation(s) for vrf.
  name: Cisco Intersight Vrf API
  slug: intersight-vrf-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The webhook API from Cisco Intersight — 4 operation(s) for webhook.
  name: Cisco Intersight Webhook API
  slug: intersight-webhook-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The workflow API from Cisco Intersight — 58 operation(s) for workflow.
  name: Cisco Intersight Workflow API
  slug: intersight-workflow-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The workload API from Cisco Intersight — 14 operation(s) for workload.
  name: Cisco Intersight Workload API
  slug: intersight-workload-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The aaa API from Cisco Intersight — 6 operation(s) for aaa.
  name: Cisco Intersight Aaa API
  slug: intersight-aaa-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Asset API from Cisco Intersight — 31 operation(s) for asset.
  name: Cisco Intersight Asset API
  slug: intersight-asset-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Capability API from Cisco Intersight — 116 operation(s) for capability.
  name: Cisco Intersight Capability API
  slug: intersight-capability-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The certificate management API from Cisco Intersight — 4 operation(s) for certificate management.
  name: Cisco Intersight certificate management API
  slug: intersight-certificate-management-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Equipment API from Cisco Intersight — 78 operation(s) for equipment.
  name: Cisco Intersight Equipment API
  slug: intersight-equipment-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Feedback API from Cisco Intersight — 2 operation(s) for feedback.
  name: Cisco Intersight Feedback API
  slug: intersight-feedback-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The IAM API from Cisco Intersight — 118 operation(s) for iam.
  name: Cisco Intersight IAM API
  slug: intersight-iam-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The IP Pool API from Cisco Intersight — 16 operation(s) for ip pool.
  name: Cisco Intersight IP Pool API
  slug: intersight-ip-pool-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The License API from Cisco Intersight — 30 operation(s) for license.
  name: Cisco Intersight License API
  slug: intersight-license-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Meta API from Cisco Intersight — 2 operation(s) for meta.
  name: Cisco Intersight Meta API
  slug: intersight-meta-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Notification API from Cisco Intersight — 2 operation(s) for notification.
  name: Cisco Intersight Notification API
  slug: intersight-notification-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The OAuth API from Cisco Intersight — 4 operation(s) for oauth.
  name: Cisco Intersight OAuth API
  slug: intersight-oauth-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The On Prem API from Cisco Intersight — 8 operation(s) for on prem.
  name: Cisco Intersight On Prem API
  slug: intersight-on-prem-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Open API API from Cisco Intersight — 10 operation(s) for open api.
  name: Cisco Intersight Open API
  slug: intersight-open-api-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The oprs API from Cisco Intersight — 4 operation(s) for oprs.
  name: Cisco Intersight Oprs API
  slug: intersight-oprs-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Organization API from Cisco Intersight — 2 operation(s) for organization.
  name: Cisco Intersight Organization API
  slug: intersight-organization-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Partner Integration API from Cisco Intersight — 18 operation(s) for partner integration.
  name: Cisco Intersight Partner Integration API
  slug: intersight-partner-integration-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Resource API from Cisco Intersight — 16 operation(s) for resource.
  name: Cisco Intersight Resource API
  slug: intersight-resource-api
- baseURL_template: https://{server}
  baseurl_source: spec_template
  description: The Task API from Cisco Intersight — 16 operation(s) for task.
  name: Cisco Intersight Task API
  slug: intersight-task-api
artifact_total: 426
common:
- group: company
  title: ''
  type: Website
  url: https://intersight.com
- group: other
  href: https://artifacts.apis.io/intersight/capabilities/intersight-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/intersight-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-fabric-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-fabric-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-hyperflex-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-hyperflex-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-kubernetes-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-kubernetes-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-nexus-insight-advisor-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-nexus-insight-advisor-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-orchestrator-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-orchestrator-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-server-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-server-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-storage-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-storage-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-system-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-system-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-telemetry-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-telemetry-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-virtualization-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-virtualization-overlay.yaml
- group: other
  href: https://artifacts.apis.io/intersight/overlays/intersight-workflows-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intersight-workflows-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/intersight/security/intersight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intersight-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/intersight/scopes/intersight-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/intersight-scopes.yml
- group: other
  title: ''
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: start
  title: ''
  type: Portal
  url: https://intersight.com/apidocs/introduction/overview/
- group: docs
  title: ''
  type: Documentation
  url: https://intersight.com/apidocs/introduction/overview/
- group: docs
  title: ''
  type: APIReference
  url: https://intersight.com/apidocs/apirefs/
- group: build
  title: ''
  type: SDKs
  url: https://github.com/CiscoDevNet/intersight-python
- group: other
  title: ''
  type: Terraform
  url: https://github.com/CiscoDevNet/terraform-provider-intersight
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoDevNet
- group: build
  href: https://artifacts.apis.io/intersight/packages/intersight-packages.yml
  title: ''
  type: Packages
  url: packages/intersight-packages.yml
- group: build
  href: https://artifacts.apis.io/intersight/packages/intersight-packages.yml
  title: ''
  type: SDKs
  url: packages/intersight-packages.yml
- group: build
  title: ''
  type: Postman
  url: https://github.com/CiscoDevNet/intersight-postman
- group: auth
  href: https://artifacts.apis.io/intersight/well-known/intersight-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intersight-security.txt
- group: agent
  href: https://artifacts.apis.io/intersight/llms/intersight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intersight-llms.txt
- group: design
  href: https://artifacts.apis.io/intersight/conformance/intersight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intersight-conformance.yml
- group: auth
  href: https://artifacts.apis.io/intersight/security/intersight-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/intersight-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/intersight/security/intersight-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/intersight-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/intersight/security/intersight-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/intersight-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/intersight/errors/intersight-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/intersight-problem-types.yml
- group: design
  href: https://artifacts.apis.io/intersight/lifecycle/intersight-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/intersight-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.intersight.com/
- group: operate
  href: https://artifacts.apis.io/intersight/lifecycle/intersight-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/intersight-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/intersight/conventions/intersight-conventions.yml
  title: ''
  type: Conventions
  url: conventions/intersight-conventions.yml
- group: design
  href: https://artifacts.apis.io/intersight/conventions/intersight-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/intersight-conventions.yml
- group: operate
  href: https://artifacts.apis.io/intersight/changelog/intersight-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/intersight-changelog.yml
- group: design
  href: https://artifacts.apis.io/intersight/data-model/intersight-data-model.yml
  title: ''
  type: DataModel
  url: data-model/intersight-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/intersight/plans/intersight-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intersight-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cisco.com/site/us/en/products/computing/hybrid-cloud-operations/intersight-platform/licensing.html
- group: operate
  href: https://artifacts.apis.io/intersight/rate-limits/intersight-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/intersight-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/intersight/sandbox/intersight-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/intersight-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/intersight/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/intersight/authentication/intersight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intersight-authentication.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cisco.com/learning/tracks/intersight-infra/intersight-rest-api/
- group: operate
  title: ''
  type: Support
  url: https://intersight.com/help
- group: start
  title: ''
  type: SignUp
  url: https://www.cisco.com/go/intersightfreetrial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/cloud-and-software/end_user_license_agreement.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
created: '2026-08-19'
description: 'Cisco Intersight is Cisco''s SaaS operations platform for UCS servers, HyperFlex clusters, Nexus fabrics, third-party storage and virtualization, covering provisioning, firmware lifecycle, workload optimization, telemetry and Kubernetes service delivery. Cisco publishes the full OpenAPI 3.0.2 contract for the platform anonymously — 3,963 operations across 2,448 paths and 5,612 schemas, split into twelve per-service documents plus a combined document, served from cdn.intersight.com and refreshed on every production release. Every operation carries a summary, a tag and a unique operationId. The API uses OData-style query semantics ($filter, $top, $skip, $select, $expand, $apply), HTTP-signature or OAuth2 authorization-code authentication with 54 role scopes, RFC 7240 Prefer: respond-async for long-running work, and conditional requests (If-Match / If-None-Match) for lost-update protection.'
finops:
- has_sources: true
  method: derived
  name: Cisco Intersight Finops
  primary_unit: ''
  service_category: ''
  slug: intersight-finops
  template: true
image: https://cdn.intersight.com/components/ucs-an-common/1.0.11-20260717085249663/images/social/socialMediaPreviewImage1024.png
json_schemas:
- name: aaa.AuditRecord.Response
  property_count: 0
  slug: intersight-aaa-audit-record-response
- name: Aaa:Audit Record
  property_count: 36
  slug: intersight-aaa-audit-record
- name: aaa.RetentionConfig.Response
  property_count: 0
  slug: intersight-aaa-retention-config-response
- name: Aaa:Retention Config
  property_count: 16
  slug: intersight-aaa-retention-config
- name: aaa.RetentionPolicy.Response
  property_count: 0
  slug: intersight-aaa-retention-policy-response
- name: Audit Log Retention Policy
  property_count: 19
  slug: intersight-aaa-retention-policy
- name: access.IpAddress.Response
  property_count: 0
  slug: intersight-access-ip-address-response
- name: IP Address Lease Information
  property_count: 9
  slug: intersight-access-ip-address
- name: access.PolicyInventory.Response
  property_count: 0
  slug: intersight-access-policy-inventory-response
- name: Access Policy
  property_count: 10
  slug: intersight-access-policy-inventory
- name: access.Policy.Response
  property_count: 0
  slug: intersight-access-policy-response
- name: Access Policy
  property_count: 11
  slug: intersight-access-policy
- name: Adapter:Ext Eth Interface
  property_count: 17
  slug: intersight-adapter-ext-eth-interface
- name: Adapter:Host Eth Interface
  property_count: 31
  slug: intersight-adapter-host-eth-interface
- name: Adapter:Host Fc Interface
  property_count: 32
  slug: intersight-adapter-host-fc-interface
- name: Adapter:Host Iscsi Interface
  property_count: 24
  slug: intersight-adapter-host-iscsi-interface
- name: Adapter:Unit Expander
  property_count: 16
  slug: intersight-adapter-unit-expander
- name: Adapter:Unit
  property_count: 36
  slug: intersight-adapter-unit
- name: apiproxy.AllowList.Response
  property_count: 0
  slug: intersight-apiproxy-allow-list-response
- name: Apiproxy:Allow List
  property_count: 17
  slug: intersight-apiproxy-allow-list
- name: Appliance:Device Claim
  property_count: 30
  slug: intersight-appliance-device-claim
- name: Appliance:Device State
  property_count: 36
  slug: intersight-appliance-device-state
- name: Appliance:Image Bundle
  property_count: 40
  slug: intersight-appliance-image-bundle
- name: Appliance:Node Op Status
  property_count: 30
  slug: intersight-appliance-node-op-status
- name: Appliance:System Info
  property_count: 26
  slug: intersight-appliance-system-info
- name: Appliance:Upgrade
  property_count: 43
  slug: intersight-appliance-upgrade
- name: Asset:Deployment Device
  property_count: 31
  slug: intersight-asset-deployment-device
- name: Asset:Deployment
  property_count: 27
  slug: intersight-asset-deployment
- name: Asset:Device Contract Information
  property_count: 45
  slug: intersight-asset-device-contract-information
- name: Asset:Device Contract Notification
  property_count: 42
  slug: intersight-asset-device-contract-notification
- name: Asset:Device Registration
  property_count: 49
  slug: intersight-asset-device-registration
- name: Asset:Target
  property_count: 40
  slug: intersight-asset-target
- name: auditd.Policy.Response
  property_count: 0
  slug: intersight-auditd-policy-response
- name: AuditD Policy
  property_count: 22
  slug: intersight-auditd-policy
- name: Bios:Boot Mode
  property_count: 10
  slug: intersight-bios-boot-mode
- name: BIOS
  property_count: 478
  slug: intersight-bios-policy
- name: Bios:System Boot Order
  property_count: 17
  slug: intersight-bios-system-boot-order
- name: Bios:Token Settings
  property_count: 12
  slug: intersight-bios-token-settings
- name: Bios:Unit
  property_count: 20
  slug: intersight-bios-unit
- name: Bios:Vf Select Memory Ras Configuration
  property_count: 11
  slug: intersight-bios-vf-select-memory-ras-configuration
- name: Boot:Device Boot Mode
  property_count: 10
  slug: intersight-boot-device-boot-mode
- name: Boot:Device Boot Security
  property_count: 9
  slug: intersight-boot-device-boot-security
- name: Boot:Iscsi Device
  property_count: 19
  slug: intersight-boot-iscsi-device
- name: Boot:Pch Storage Device
  property_count: 19
  slug: intersight-boot-pch-storage-device
- name: Boot Order
  property_count: 8
  slug: intersight-boot-precision-policy
- name: Boot:Vmedia Device
  property_count: 19
  slug: intersight-boot-vmedia-device
- name: Bulk:Export
  property_count: 40
  slug: intersight-bulk-export
- name: Bulk:Exported Item
  property_count: 31
  slug: intersight-bulk-exported-item
- name: Bulk:Mo Deep Cloner
  property_count: 23
  slug: intersight-bulk-mo-deep-cloner
- name: Bulk:Request
  property_count: 35
  slug: intersight-bulk-request
- name: Bulk:Result
  property_count: 29
  slug: intersight-bulk-result
- name: Bulk:Sub Request Obj
  property_count: 30
  slug: intersight-bulk-sub-request-obj
- name: Capability:Actions Meta Data
  property_count: 11
  slug: intersight-capability-actions-meta-data
- name: Capability:Adapter Unit Descriptor
  property_count: 25
  slug: intersight-capability-adapter-unit-descriptor
- name: Capability:Server Actions Meta
  property_count: 6
  slug: intersight-capability-server-actions-meta
- name: Capability:Storage Controllers Meta Data
  property_count: 11
  slug: intersight-capability-storage-controllers-meta-data
- name: Capability:Switch Capability
  property_count: 45
  slug: intersight-capability-switch-capability
- name: Catalystsdwan:Interface
  property_count: 18
  slug: intersight-catalystsdwan-interface
- name: Catalystsdwan:Physical Port
  property_count: 23
  slug: intersight-catalystsdwan-physical-port
- name: Catalystsdwan:Port Channel
  property_count: 16
  slug: intersight-catalystsdwan-port-channel
- name: Catalystsdwan:Vedge Device
  property_count: 15
  slug: intersight-catalystsdwan-vedge-device
- name: Catalystsdwan:Vlan
  property_count: 11
  slug: intersight-catalystsdwan-vlan
- name: Catalystsdwan:Wan Edge Device
  property_count: 29
  slug: intersight-catalystsdwan-wan-edge-device
- name: Chassis:Config Change Detail
  property_count: 4
  slug: intersight-chassis-config-change-detail
- name: Chassis:Config Import
  property_count: 9
  slug: intersight-chassis-config-import
- name: Chassis:Config Result Entry
  property_count: 3
  slug: intersight-chassis-config-result-entry
- name: IOM Profile
  property_count: 8
  slug: intersight-chassis-iom-profile
- name: Chassis Profile
  property_count: 18
  slug: intersight-chassis-profile
- name: Chassis Profile Template
  property_count: 7
  slug: intersight-chassis-profile-template
- name: cli.CliPolicy.Response
  property_count: 0
  slug: intersight-cli-cli-policy-response
- name: Cli:Cli Policy
  property_count: 17
  slug: intersight-cli-cli-policy
- name: Cloud:Collect Inventory
  property_count: 17
  slug: intersight-cloud-collect-inventory
- name: cloud.TfcAgentpool.Response
  property_count: 0
  slug: intersight-cloud-tfc-agentpool-response
- name: Cloud:Tfc Agentpool
  property_count: 20
  slug: intersight-cloud-tfc-agentpool
- name: cloud.TfcOrganization.Response
  property_count: 0
  slug: intersight-cloud-tfc-organization-response
- name: Cloud:Tfc Organization
  property_count: 24
  slug: intersight-cloud-tfc-organization
- name: Cloud:Tfc Workspace
  property_count: 23
  slug: intersight-cloud-tfc-workspace
- name: comm.HttpProxyPolicy.Response
  property_count: 0
  slug: intersight-comm-http-proxy-policy-response
- name: HTTP Proxy
  property_count: 9
  slug: intersight-comm-http-proxy-policy
- name: comm.TagDefinition.Response
  property_count: 0
  slug: intersight-comm-tag-definition-response
- name: Comm:Tag Definition
  property_count: 11
  slug: intersight-comm-tag-definition
- name: Compute:Blade
  property_count: 98
  slug: intersight-compute-blade
- name: Compute:Board
  property_count: 34
  slug: intersight-compute-board
- name: PhysicalSummary
  property_count: 65
  slug: intersight-compute-physical-summary
- name: Compute:Rack Unit
  property_count: 104
  slug: intersight-compute-rack-unit
- name: Compute:Server Power Parameters
  property_count: 13
  slug: intersight-compute-server-power-parameters
- name: Server Settings
  property_count: 32
  slug: intersight-compute-server-setting
- name: Cond:Alarm
  property_count: 43
  slug: intersight-cond-alarm
- name: Alarm Suppression
  property_count: 26
  slug: intersight-cond-alarm-suppression
- name: Cond:Custom Hcl Baseline
  property_count: 31
  slug: intersight-cond-custom-hcl-baseline
- name: Cond:Custom Hcl Status
  property_count: 33
  slug: intersight-cond-custom-hcl-status
- name: Cond:Hcl Status Detail
  property_count: 32
  slug: intersight-cond-hcl-status-detail
- name: Cond:Hcl Status
  property_count: 39
  slug: intersight-cond-hcl-status
- name: connectorpack.ConnectorPackUpgrade.Response
  property_count: 0
  slug: intersight-connectorpack-connector-pack-upgrade-response
- name: Connectorpack:Connector Pack Upgrade
  property_count: 5
  slug: intersight-connectorpack-connector-pack-upgrade
- name: connectorpack.UpgradeImpact.Response
  property_count: 0
  slug: intersight-connectorpack-upgrade-impact-response
- name: Connectorpack:Upgrade Impact
  property_count: 6
  slug: intersight-connectorpack-upgrade-impact
- name: console.ConsoleConfig.Response
  property_count: 0
  slug: intersight-console-console-config-response
- name: Console:Console Config
  property_count: 8
  slug: intersight-console-console-config
- name: Convergedinfra:Adapter Compliance Details
  property_count: 14
  slug: intersight-convergedinfra-adapter-compliance-details
- name: Convergedinfra:Pod Compliance Info
  property_count: 7
  slug: intersight-convergedinfra-pod-compliance-info
- name: Convergedinfra:Pod
  property_count: 12
  slug: intersight-convergedinfra-pod
- name: Convergedinfra:Server Compliance Details
  property_count: 15
  slug: intersight-convergedinfra-server-compliance-details
- name: Convergedinfra:Storage Compliance Details
  property_count: 12
  slug: intersight-convergedinfra-storage-compliance-details
- name: Convergedinfra:Switch Compliance Details
  property_count: 11
  slug: intersight-convergedinfra-switch-compliance-details
- name: coremanagement.CoreFile.Response
  property_count: 0
  slug: intersight-coremanagement-core-file-response
- name: Coremanagement:Core File
  property_count: 28
  slug: intersight-coremanagement-core-file
- name: coremanagement.Download.Response
  property_count: 0
  slug: intersight-coremanagement-download-response
- name: Coremanagement:Download
  property_count: 16
  slug: intersight-coremanagement-download
- name: crd.CustomResource.Response
  property_count: 0
  slug: intersight-crd-custom-resource-response
- name: Crd:Custom Resource
  property_count: 12
  slug: intersight-crd-custom-resource
- name: CsvFile
  property_count: 0
  slug: intersight-csv-file
- name: deviceconnector.Policy.Response
  property_count: 0
  slug: intersight-deviceconnector-policy-response
- name: Device Connector
  property_count: 5
  slug: intersight-deviceconnector-policy
- name: Dnac:Fabric Site
  property_count: 8
  slug: intersight-dnac-fabric-site
- name: Energy:Daily Metrics
  property_count: 0
  slug: intersight-energy-daily-metrics
- name: Energy:Metrics
  property_count: 0
  slug: intersight-energy-metrics
- name: Equipment:Chassis
  property_count: 50
  slug: intersight-equipment-chassis
- name: Equipment:Enclosure Element
  property_count: 24
  slug: intersight-equipment-enclosure-element
- name: Equipment:Expander Module
  property_count: 23
  slug: intersight-equipment-expander-module
- name: Equipment:Fan Module
  property_count: 29
  slug: intersight-equipment-fan-module
- name: Equipment:Fan
  property_count: 26
  slug: intersight-equipment-fan
- name: Equipment:Psu
  property_count: 32
  slug: intersight-equipment-psu
- name: Ether:Host Port
  property_count: 31
  slug: intersight-ether-host-port
- name: Ether:Inter Switch Port
  property_count: 24
  slug: intersight-ether-inter-switch-port
- name: Ether:Lan Port
  property_count: 8
  slug: intersight-ether-lan-port
- name: Ether:Network Port
  property_count: 14
  slug: intersight-ether-network-port
- name: Ether:Physical Port
  property_count: 36
  slug: intersight-ether-physical-port
- name: Ether:Port Channel
  property_count: 27
  slug: intersight-ether-port-channel
- name: ExcelFile
  property_count: 0
  slug: intersight-excel-file
- name: externalsite.Authorization.Response
  property_count: 0
  slug: intersight-externalsite-authorization-response
- name: Externalsite:Authorization
  property_count: 21
  slug: intersight-externalsite-authorization
- name: MACsec
  property_count: 13
  slug: intersight-fabric-mac-sec-policy
- name: Fabric:Net Flow Exporter
  property_count: 14
  slug: intersight-fabric-net-flow-exporter
- name: Switch Cluster Profile
  property_count: 20
  slug: intersight-fabric-switch-cluster-profile
- name: Switch Cluster Profile Template
  property_count: 11
  slug: intersight-fabric-switch-cluster-profile-template
- name: Switch Control
  property_count: 18
  slug: intersight-fabric-switch-control-policy
- name: Switch Profile
  property_count: 19
  slug: intersight-fabric-switch-profile
- name: fault.Instance.Response
  property_count: 0
  slug: intersight-fault-instance-response
- name: Fault:Instance
  property_count: 24
  slug: intersight-fault-instance
- name: fc.Neighbor.Response
  property_count: 0
  slug: intersight-fc-neighbor-response
- name: Fc:Neighbor
  property_count: 12
  slug: intersight-fc-neighbor
- name: fc.PhysicalPort.Response
  property_count: 0
  slug: intersight-fc-physical-port-response
- name: Fc:Physical Port
  property_count: 29
  slug: intersight-fc-physical-port
- name: fc.PortChannel.Response
  property_count: 0
  slug: intersight-fc-port-channel-response
- name: Fc:Port Channel
  property_count: 19
  slug: intersight-fc-port-channel
- name: Fcpool:Fc Block
  property_count: 5
  slug: intersight-fcpool-fc-block
- name: Fcpool:Lease
  property_count: 10
  slug: intersight-fcpool-lease
- name: Fcpool:Pool Member
  property_count: 8
  slug: intersight-fcpool-pool-member
- name: Fcpool:Pool
  property_count: 7
  slug: intersight-fcpool-pool
- name: Fcpool:Reservation
  property_count: 9
  slug: intersight-fcpool-reservation
- name: Fcpool:Universe
  property_count: 3
  slug: intersight-fcpool-universe
- name: Feedback:Feedback Post
  property_count: 17
  slug: intersight-feedback-feedback-post
- name: Firmware:Firmware Summary
  property_count: 9
  slug: intersight-firmware-firmware-summary
- name: Firmware:Running Firmware
  property_count: 21
  slug: intersight-firmware-running-firmware
- name: Firmware:Switch Upgrade
  property_count: 20
  slug: intersight-firmware-switch-upgrade
- name: Firmware:Upgrade Impact
  property_count: 17
  slug: intersight-firmware-upgrade-impact
- name: Firmware:Upgrade
  property_count: 18
  slug: intersight-firmware-upgrade
- name: Firmware:Upgrade Status
  property_count: 17
  slug: intersight-firmware-upgrade-status
- name: fmc.DeviceHaPair.Response
  property_count: 0
  slug: intersight-fmc-device-ha-pair-response
- name: Fmc:Device Ha Pair
  property_count: 6
  slug: intersight-fmc-device-ha-pair
- name: Fmc:Device
  property_count: 6
  slug: intersight-fmc-device
- name: Fmc:Domain
  property_count: 5
  slug: intersight-fmc-domain
- name: fmc.PhysicalInterface.Response
  property_count: 0
  slug: intersight-fmc-physical-interface-response
- name: Fmc:Physical Interface
  property_count: 7
  slug: intersight-fmc-physical-interface
- name: forecast.Catalog.Response
  property_count: 0
  slug: intersight-forecast-catalog-response
- name: Forecast:Catalog
  property_count: 5
  slug: intersight-forecast-catalog
- name: forecast.Definition.Response
  property_count: 0
  slug: intersight-forecast-definition-response
- name: Forecast:Definition
  property_count: 9
  slug: intersight-forecast-definition
- name: forecast.Instance.Response
  property_count: 0
  slug: intersight-forecast-instance-response
- name: Forecast:Instance
  property_count: 15
  slug: intersight-forecast-instance
- name: Graphics:Card
  property_count: 43
  slug: intersight-graphics-card
- name: Graphics:Controller
  property_count: 18
  slug: intersight-graphics-controller
- name: Hci:Ahv Vm
  property_count: 58
  slug: intersight-hci-ahv-vm
- name: Hci:Cluster
  property_count: 73
  slug: intersight-hci-cluster
- name: Hci:Disk
  property_count: 54
  slug: intersight-hci-disk
- name: Hci:Node
  property_count: 76
  slug: intersight-hci-node
- name: Hci:Storage Container
  property_count: 44
  slug: intersight-hci-storage-container
- name: Hci:Virtual Gpu
  property_count: 36
  slug: intersight-hci-virtual-gpu
- name: Hcl:Compatibility Status
  property_count: 17
  slug: intersight-hcl-compatibility-status
- name: Hcl:Data Import Log
  property_count: 23
  slug: intersight-hcl-data-import-log
- name: Hcl:Exempted Catalog
  property_count: 26
  slug: intersight-hcl-exempted-catalog
- name: Hyperflex Software Compatibility Information
  property_count: 24
  slug: intersight-hcl-hyperflex-software-compatibility-info
- name: Hardware Catalog Information for HyperFlex Server
  property_count: 22
  slug: intersight-hcl-server-hw-catalog-info
- name: Hcl:Supported Driver Name
  property_count: 18
  slug: intersight-hcl-supported-driver-name
- name: HyperFlex Cluster Profile
  property_count: 37
  slug: intersight-hyperflex-cluster-profile
- name: Hyperflex:Cluster
  property_count: 46
  slug: intersight-hyperflex-cluster
- name: Hyperflex:Drive
  property_count: 20
  slug: intersight-hyperflex-drive
- name: Hyperflex:Node
  property_count: 26
  slug: intersight-hyperflex-node
- name: Hyperflex:Storage Container
  property_count: 20
  slug: intersight-hyperflex-storage-container
- name: DNS, NTP and Timezone
  property_count: 8
  slug: intersight-hyperflex-sys-config-policy
- name: Iaas:Connector Pack
  property_count: 9
  slug: intersight-iaas-connector-pack
- name: Iaas:Device Status
  property_count: 14
  slug: intersight-iaas-device-status
- name: Iaas:Diagnostic Messages
  property_count: 11
  slug: intersight-iaas-diagnostic-messages
- name: Iaas:Service Request
  property_count: 12
  slug: intersight-iaas-service-request
- name: Iaas:Ucsd Info
  property_count: 20
  slug: intersight-iaas-ucsd-info
- name: Iaas:Ucsd Managed Infra
  property_count: 14
  slug: intersight-iaas-ucsd-managed-infra
- name: Iam:Account
  property_count: 32
  slug: intersight-iam-account
- name: Iam:Api Key
  property_count: 30
  slug: intersight-iam-api-key
- name: App Registration
  property_count: 44
  slug: intersight-iam-app-registration
- name: Iam:End Point Privilege
  property_count: 19
  slug: intersight-iam-end-point-privilege
- name: Iam:End Point Role
  property_count: 21
  slug: intersight-iam-end-point-role
- name: User
  property_count: 36
  slug: intersight-iam-user
- name: Inventory:Device Info
  property_count: 11
  slug: intersight-inventory-device-info
- name: Inventory:Dn Mo Binding
  property_count: 6
  slug: intersight-inventory-dn-mo-binding
- name: inventory.GenericInventoryHolder.Response
  property_count: 0
  slug: intersight-inventory-generic-inventory-holder-response
- name: Inventory:Generic Inventory Holder
  property_count: 11
  slug: intersight-inventory-generic-inventory-holder
- name: Inventory:Generic Inventory
  property_count: 11
  slug: intersight-inventory-generic-inventory
- name: Inventory:Request
  property_count: 4
  slug: intersight-inventory-request
- name: ipmioverlan.PolicyInventory.Response
  property_count: 0
  slug: intersight-ipmioverlan-policy-inventory-response
- name: IPMI Over LAN
  property_count: 7
  slug: intersight-ipmioverlan-policy-inventory
- name: ipmioverlan.Policy.Response
  property_count: 0
  slug: intersight-ipmioverlan-policy-response
- name: IPMI Over LAN
  property_count: 8
  slug: intersight-ipmioverlan-policy
- name: Iqnpool:Block
  property_count: 6
  slug: intersight-iqnpool-block
- name: Iqnpool:Lease
  property_count: 12
  slug: intersight-iqnpool-lease
- name: Iqnpool:Pool Member
  property_count: 11
  slug: intersight-iqnpool-pool-member
- name: Iqnpool:Pool
  property_count: 7
  slug: intersight-iqnpool-pool
- name: Iqnpool:Reservation
  property_count: 11
  slug: intersight-iqnpool-reservation
- name: Iqnpool:Universe
  property_count: 3
  slug: intersight-iqnpool-universe
- name: iwotenant.MaintenanceNotification.Response
  property_count: 0
  slug: intersight-iwotenant-maintenance-notification-response
- name: Iwotenant:Maintenance Notification
  property_count: 22
  slug: intersight-iwotenant-maintenance-notification
- name: Iwotenant:Migrate
  property_count: 19
  slug: intersight-iwotenant-migrate
- name: iwotenant.TenantCustomization.Response
  property_count: 0
  slug: intersight-iwotenant-tenant-customization-response
- name: Iwotenant:Tenant Customization
  property_count: 23
  slug: intersight-iwotenant-tenant-customization
- name: Iwotenant:Tenant Status
  property_count: 19
  slug: intersight-iwotenant-tenant-status
- name: Virtual KVM
  property_count: 9
  slug: intersight-kvm-policy-inventory
- name: Virtual KVM
  property_count: 10
  slug: intersight-kvm-policy
- name: Kvm:Session
  property_count: 10
  slug: intersight-kvm-session
- name: Kvm:Tunnel
  property_count: 5
  slug: intersight-kvm-tunnel
- name: kvm.TunneledKvmPolicy.Response
  property_count: 0
  slug: intersight-kvm-tunneled-kvm-policy-response
- name: Kvm:Tunneled Kvm Policy
  property_count: 5
  slug: intersight-kvm-tunneled-kvm-policy
- name: License:Account License Data
  property_count: 57
  slug: intersight-license-account-license-data
- name: License:License Info
  property_count: 35
  slug: intersight-license-license-info
- name: ls.ServiceProfile.Response
  property_count: 0
  slug: intersight-ls-service-profile-response
- name: Ls:Service Profile
  property_count: 13
  slug: intersight-ls-service-profile
- name: Macpool:Id Block
  property_count: 5
  slug: intersight-macpool-id-block
- name: Macpool:Lease
  property_count: 9
  slug: intersight-macpool-lease
- name: Macpool:Pool Member
  property_count: 8
  slug: intersight-macpool-pool-member
- name: Macpool:Pool
  property_count: 6
  slug: intersight-macpool-pool
- name: Macpool:Reservation
  property_count: 9
  slug: intersight-macpool-reservation
- name: Macpool:Universe
  property_count: 3
  slug: intersight-macpool-universe
- name: management.Controller.Response
  property_count: 0
  slug: intersight-management-controller-response
- name: Management:Controller
  property_count: 25
  slug: intersight-management-controller
- name: management.Entity.Response
  property_count: 0
  slug: intersight-management-entity-response
- name: Management:Entity
  property_count: 13
  slug: intersight-management-entity
- name: management.Interface.Response
  property_count: 0
  slug: intersight-management-interface-response
- name: Management:Interface
  property_count: 24
  slug: intersight-management-interface
- name: Memory:Array
  property_count: 26
  slug: intersight-memory-array
- name: Memory:Persistent Memory Config Result
  property_count: 13
  slug: intersight-memory-persistent-memory-config-result
- name: Memory:Persistent Memory Configuration
  property_count: 17
  slug: intersight-memory-persistent-memory-configuration
- name: Persistent Memory
  property_count: 9
  slug: intersight-memory-persistent-memory-policy
- name: Memory:Persistent Memory Region
  property_count: 18
  slug: intersight-memory-persistent-memory-region
- name: Memory:Persistent Memory Unit
  property_count: 48
  slug: intersight-memory-persistent-memory-unit
- name: Meraki:Device
  property_count: 7
  slug: intersight-meraki-device
- name: Meraki:Network
  property_count: 9
  slug: intersight-meraki-network
- name: meraki.Organization.Response
  property_count: 0
  slug: intersight-meraki-organization-response
- name: Meraki:Organization
  property_count: 5
  slug: intersight-meraki-organization
- name: Meraki:Port Profile
  property_count: 5
  slug: intersight-meraki-port-profile
- name: Meraki:Tag
  property_count: 7
  slug: intersight-meraki-tag
- name: meta.Definition.Response
  property_count: 0
  slug: intersight-meta-definition-response
- name: Meta:Definition
  property_count: 33
  slug: intersight-meta-definition
- name: metrics.Configuration.Response
  property_count: 0
  slug: intersight-metrics-configuration-response
- name: Metrics:Configuration
  property_count: 21
  slug: intersight-metrics-configuration
- name: metrics.MetricsExploration.Response
  property_count: 0
  slug: intersight-metrics-metrics-exploration-response
- name: Metrics:Metrics Exploration
  property_count: 24
  slug: intersight-metrics-metrics-exploration
- name: metrics.ResourceConfiguration.Response
  property_count: 0
  slug: intersight-metrics-resource-configuration-response
- name: Metrics:Resource Configuration
  property_count: 18
  slug: intersight-metrics-resource-configuration
- name: Mgmt:Config Backup Instance
  property_count: 34
  slug: intersight-mgmt-config-backup-instance
- name: Mgmt:Config Backup Operation
  property_count: 36
  slug: intersight-mgmt-config-backup-operation
- name: Mgmt:Config Category Summary
  property_count: 20
  slug: intersight-mgmt-config-category-summary
- name: Mgmt:Config Restore Operation
  property_count: 33
  slug: intersight-mgmt-config-restore-operation
- name: Mgmt:Org Backup Operation
  property_count: 22
  slug: intersight-mgmt-org-backup-operation
- name: Mgmt:Org Restore Operation
  property_count: 23
  slug: intersight-mgmt-org-restore-operation
- name: monitoring.HealthStatus.Response
  property_count: 0
  slug: intersight-monitoring-health-status-response
- name: Monitoring:Health Status
  property_count: 20
  slug: intersight-monitoring-health-status
- name: Network:Element
  property_count: 109
  slug: intersight-network-element
- name: ElementSummary
  property_count: 89
  slug: intersight-network-element-summary
- name: Network:Interface List
  property_count: 21
  slug: intersight-network-interface-list
- name: Network:Secure Router
  property_count: 25
  slug: intersight-network-secure-router
- name: Network:Vethernet
  property_count: 15
  slug: intersight-network-vethernet
- name: Network:Vfc
  property_count: 15
  slug: intersight-network-vfc
- name: networkconfig.PolicyInventory.Response
  property_count: 0
  slug: intersight-networkconfig-policy-inventory-response
- name: Network Connectivity
  property_count: 12
  slug: intersight-networkconfig-policy-inventory
- name: networkconfig.Policy.Response
  property_count: 0
  slug: intersight-networkconfig-policy-response
- name: Network Connectivity
  property_count: 14
  slug: intersight-networkconfig-policy
- name: Niaapi:Nia Metadata
  property_count: 7
  slug: intersight-niaapi-nia-metadata
- name: Niaapi:Nib Metadata
  property_count: 7
  slug: intersight-niaapi-nib-metadata
- name: Niaapi:Puv Script Downloader
  property_count: 4
  slug: intersight-niaapi-puv-script-downloader
- name: Niaapi:Sn Validator Metadata
  property_count: 5
  slug: intersight-niaapi-sn-validator-metadata
- name: Niaapi:Upgrade Assist File
  property_count: 4
  slug: intersight-niaapi-upgrade-assist-file
- name: Niaapi:Version Regex
  property_count: 5
  slug: intersight-niaapi-version-regex
- name: PatchDocument
  property_count: 4
  slug: intersight-patch-document
jsonld:
- class_count: 33
  name: Intersight Context
  property_count: 76
  slug: intersight-context
layout: provider
modified: '2026-09-16'
name: Cisco Intersight
nav: Providers
network: true
overview: 'Cisco Intersight publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 117 APIs, including Access API, Adapter API, Apiproxy API, and 114 more. Tagged areas include Infrastructure, Cloud Operations, Data Center, Compute, and Networking.


  The Cisco Intersight catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cisco Intersight''s developer surface includes developer portal, documentation, API reference, changelog, pricing, sandbox, authentication, and 43 more developer resources.'
plans:
- name: Cisco Intersight Plans Pricing
  plan_count: 2
  slug: intersight-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Cisco Intersight Rate Limits
  slug: intersight-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Cisco Intersight API Rules
  rule_count: 65
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 9
  slug: intersight-rules
scopes:
- name: Cisco Intersight Scopes
  scope_count: 3317
  slug: intersight-scopes
  summary_line: 3317 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 15.1
      score: 45.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.28
  coverage:
    artifact_dirs: 37
    catalog_earned: 58.5
    catalog_earned_first_party: 8.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.9
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 63.2
    developer_ergonomics: 75.6
    discoverability: 69.6
    operational_transparency: 50.0
  previous_composite: 60.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 117
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/intersight/intersight-2026-09-02T145914.png
security:
- kind: authentication
  name: Cisco Intersight Authentication
  slug: intersight-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Cisco Intersight Domain Security
  slug: intersight-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Cisco Intersight Vulnerability Disclosure
  slug: intersight-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Cisco Intersight Trust Center
  slug: intersight-trust-center
  summary_line: trust center published
skill_count: 6
skills:
- name: intersight-alarm-triage
  slug: intersight-alarm-triage
- name: intersight-api-key-and-signing
  slug: intersight-api-key-and-signing
- name: intersight-firmware-upgrade
  slug: intersight-firmware-upgrade
- name: intersight-fleet-inventory
  slug: intersight-fleet-inventory
- name: intersight-server-profile-deploy
  slug: intersight-server-profile-deploy
- name: intersight-workflow-execute
  slug: intersight-workflow-execute
slug: intersight
tags:
- Infrastructure
- Cloud Operations
- Data Center
- Compute
- Networking
- Enterprise
- Storage
- Virtualization
- Kubernetes
- Orchestration
- Telemetry
- Firmware Management
- Virtual Machines
website: https://intersight.com
---
