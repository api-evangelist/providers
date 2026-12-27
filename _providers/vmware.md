---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 3
  name: VMware Agentic Access
  operation_count: 49
  slug: vmware-agentic-access
  summary_line: 49 operations · 22 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: Comprehensive SOAP-based API providing access to all vSphere management functionality including virtual machines, hosts, clusters, networking, and storage.
  name: vSphere Web Services API
  slug: vsphere-web-services-api
- description: HTTP and JSON based wire protocol as an alternative to SOAP and XML for vCenter Server 8.0 Update 1 and later, documented via OpenAPI 3.0 specification.
  name: Virtual Infrastructure JSON API
  slug: virtual-infrastructure-json-api
- description: API for managing NSX Federation with centralized configuration of multiple NSX deployments across sites.
  name: NSX-T Global Manager API
  slug: nsx-t-global-manager-api
- description: API for NSX Intelligence and Application Platform providing network traffic data collection, ingestion, and correlation capabilities.
  name: NSX Intelligence API
  slug: nsx-intelligence-api
- description: REST API for NSX Autonomous Edge providing network virtualization capabilities for edge deployments using a resource-oriented architecture with JSON encoding.
  name: NSX Autonomous Edge API
  slug: nsx-autonomous-edge-api
- description: API for managing enterprise-ready Kubernetes clusters.
  name: Tanzu Kubernetes Grid API
  slug: tanzu-kubernetes-grid-api
- description: API for unified endpoint management and digital workspace platform.
  name: Workspace ONE API
  slug: workspace-one-api
- description: API for managing the full VMware Cloud Foundation stack including SDDC Manager and Cloud Builder for automated lifecycle management of private cloud infrastructure.
  name: VMware Cloud Foundation API
  slug: vmware-cloud-foundation-api
- description: API for managing VMware Horizon virtual desktop and application delivery platform including pools, farms, desktops, and sessions.
  name: VMware Horizon Server API
  slug: vmware-horizon-server-api
- description: API for managing VMware vSAN software-defined storage including cluster configuration, disk management, health monitoring, and performance analytics.
  name: vSAN Management API
  slug: vsan-management-api
- description: REST API for VMware Aria Operations for Logs providing programmatic access to log data ingestion, querying, aggregation, and platform configuration.
  name: VMware Aria Operations for Logs API
  slug: vmware-aria-operations-for-logs-api
- description: API for network visibility, analytics, and troubleshooting providing access to application discovery, microsegmentation planning, and network flow analysis.
  name: VMware Aria Operations for Networks API
  slug: vmware-aria-operations-for-networks-api
- description: REST API for managing the lifecycle of VMware Aria suite products including deployment, upgrade, patching, and configuration management.
  name: VMware Aria Suite Lifecycle API
  slug: vmware-aria-suite-lifecycle-api
- description: REST API gateway for VMware Site Recovery Manager providing programmatic access to disaster recovery operations including protection groups, recovery plans, and replication management.
  name: VMware Site Recovery Manager API
  slug: vmware-site-recovery-manager-api
- description: REST API for VMware Live Cyber Recovery providing access to cloud file systems, protected sites, VMs, protection groups, and recovery plans for ransomware and disaster recovery.
  name: VMware Live Cyber Recovery API
  slug: vmware-live-cyber-recovery-api
- description: API for VMware Live Site Recovery providing disaster recovery as a service capabilities with automated recovery plan execution and testing.
  name: VMware Live Site Recovery API
  slug: vmware-live-site-recovery-api
- description: API for VMware vDefend lateral security platform providing network security segmentation, threat detection, network analysis, and malware prevention capabilities.
  name: VMware vDefend API
  slug: vmware-vdefend-api
- description: API for VMware Cloud Foundation operations management providing monitoring, analytics, and performance optimization for VCF deployments.
  name: VCF Operations API
  slug: vcf-operations-api
- description: API providing comprehensive access to VMware Horizon View data structures for managing virtual desktop infrastructure including desktop pools, sessions, and entitlements.
  name: VMware View API
  slug: vmware-view-api
- description: Comprehensive API reference for managing VMware Cloud on AWS infrastructure including SDDCs, organizations, subscriptions, and ESX host configurations.
  name: VMware Cloud on AWS API Reference
  slug: vmware-cloud-on-aws-api-reference
- description: API for managing logical networking in NSX for VMware Cloud on AWS customers including security policies, segments, and gateway configurations.
  name: NSX VMC Policy API
  slug: nsx-vmc-policy-api
- description: REST API for VMware Cloud Disaster Recovery providing access to cloud file systems, protected sites, protected VMs, protection groups, and Recovery SDDCs.
  name: VMware Cloud Disaster Recovery API
  slug: vmware-cloud-disaster-recovery-api
- description: 'REST API for VMware Aria Automation Orchestrator enabling programmatic access to run and schedule workflows, retrieve workflow details and logs, browse inventories and plug-ins, and import and export '
  name: VMware Aria Automation Orchestrator API
  slug: vmware-aria-automation-orchestrator-api
- description: SaaS version of the VMware Aria Operations for Networks API providing cloud-hosted network visibility, analytics, and microsegmentation planning capabilities with token-based authentication.
  name: VMware Aria Operations for Networks SaaS API
  slug: vmware-aria-operations-for-networks-saas-api
- description: API for VCF Operations for Networks providing network visibility, analytics, and troubleshooting for VMware Cloud Foundation deployments.
  name: VCF Operations for Networks API
  slug: vcf-operations-for-networks-api
- description: RESTful API for VMware Avi Load Balancer providing programmatic access to application delivery services including virtual services, pools, service engines, analytics, and health monitoring.
  name: VMware Avi Load Balancer API
  slug: vmware-avi-load-balancer-api
- description: API for VMware Data Services Manager providing on-demand provisioning and automated management of PostgreSQL, MySQL, and Microsoft SQL Server databases in vSphere environments.
  name: VMware Data Services Manager API
  slug: vmware-data-services-manager-api
- description: Kubernetes API for VMware Data Services Manager enabling self-service consumption of supported data services through Kubernetes custom resources.
  name: VMware Data Services Manager Kubernetes API
  slug: vmware-data-services-manager-kubernetes-api
- description: API for VMware App Volumes providing programmatic access to real-time application delivery and lifecycle management for virtual desktops and published applications.
  name: App Volumes API
  slug: app-volumes-api
- description: API for VMware vSphere Kubernetes Service enabling management of Tanzu Kubernetes clusters on vSphere including cluster lifecycle, node pools, and infrastructure configuration.
  name: VMware vSphere Kubernetes Service API
  slug: vmware-vsphere-kubernetes-service-api
- description: API for SDDC Manager providing programmatic access to VMware Cloud Foundation workload domain lifecycle management, host commissioning, and infrastructure configuration.
  name: SDDC Manager API
  slug: sddc-manager-api
- description: API for VMware Cloud Foundation Installer providing automated infrastructure bringup and initial deployment of VCF components.
  name: VCF Installer API
  slug: vcf-installer-api
- description: REST API for VMware Cloud Foundation Operations Orchestrator providing workflow automation and orchestration capabilities for VCF infrastructure management.
  name: VCF Operations Orchestrator API
  slug: vcf-operations-orchestrator-api
- description: Modern RESTful API for VMware Cloud Director defined using OpenAPI standards providing cloud service delivery and multi-tenancy management capabilities.
  name: VMware Cloud Director OpenAPI
  slug: vmware-cloud-director-openapi
- description: XML-based API for VMware Cloud Director providing comprehensive cloud service provider capabilities including organization, VDC, vApp, and catalog management.
  name: VMware Cloud Director API
  slug: vmware-cloud-director-api
- description: API for VMware Identity Manager providing identity and access management capabilities including authentication, authorization, directory integration, and single sign-on.
  name: VMware Identity Manager API
  slug: vmware-identity-manager-api
- description: REST API for Operations for Applications providing access to metrics, dashboards, alerts, events, and integrations for full-stack observability and monitoring.
  name: Operations for Applications REST API
  slug: operations-for-applications-rest-api
- description: REST API for Data Management for VMware Tanzu providing database-as-a-service capabilities for provisioning and managing data services on Kubernetes.
  name: Data Management for VMware Tanzu REST API
  slug: data-management-for-vmware-tanzu-rest-api
- description: API for managing VMware Cloud Foundation deployments on Dell VxRail hyperconverged infrastructure including cluster expansion, lifecycle management, and VxRail-specific operations.
  name: VMware Cloud Foundation for VxRail API
  slug: vmware-cloud-foundation-for-vxrail-api
- description: API for VMware Cloud Foundation Usage Meter providing metering and usage reporting capabilities for VMware product consumption tracking by service providers.
  name: VCF Usage Meter API
  slug: vcf-usage-meter-api
- description: API for managing the lifecycle of virtual storage including first-class disks, storage policies, and virtual disk operations in vSphere environments.
  name: Virtual Storage Lifecycle Management API
  slug: virtual-storage-lifecycle-management-api
- description: API for VMware Private AI providing on-premises AI and machine learning infrastructure services for deploying and managing AI workloads within VMware environments.
  name: VMware Private AI Service API
  slug: vmware-private-ai-service-api
- description: REST API for VMware HCX enabling workload mobility, network extension, and disaster recovery across data centers and clouds with support for migration automation and service mesh management.
  name: VMware HCX API
  slug: vmware-hcx-api
- description: API for managing the lifecycle of VMware cloud provider environments including deployment, upgrade, and configuration of VMware products for service providers.
  name: VMware Cloud Provider Lifecycle Manager API
  slug: vmware-cloud-provider-lifecycle-manager-api
- baseURL: https://{{vcenter}}/api
  baseurl_source: declared
  description: Cluster management for compute resource grouping, DRS, and HA configuration
  name: VMware Clusters API
  phrasing_intents:
  - id: listClusters
    intent: List vCenter clusters
    question: Which clusters exist in my vCenter inventory?
  - id: getCluster
    intent: Get a cluster's DRS and HA settings
    question: What DRS and HA settings does a cluster have?
  phrasing_ops: 2
  slug: vmware-clusters-api
- baseURL: https://{{vcenter}}/api
  baseurl_source: declared
  description: Content library management for templates, ISOs, and OVF packages shared across vCenter instances
  name: VMware Content Library API
  phrasing_intents:
  - id: listContentLibraries
    intent: List content libraries
    question: Which content libraries exist in my vCenter inventory?
  - id: createContentLibrary
    intent: Create a content library
    question: How do I create a local content library for storing templates and ISOs?
  - id: getContentLibrary
    intent: Get a content library's details
    question: What type and storage backing does a given content library use?
  - id: deleteContentLibrary
    intent: Delete a content library
    question: How do I delete a content library and everything in it?
  phrasing_ops: 4
  slug: vmware-content-library-api
- baseURL: https://{{vcenter}}/api
  baseurl_source: declared
  description: Datastore management including browsing, capacity monitoring, and storage configuration
  name: VMware Datastores API
  phrasing_intents:
  - id: listDatastores
    intent: List datastores
    question: Which datastores are available in my vCenter inventory?
  - id: getDatastore
    intent: Get a datastore's details
    question: How much free space is left on a particular datastore?
  phrasing_ops: 2
  slug: vmware-datastores-api
- baseURL: https://{{vcenter}}/api
  baseurl_source: declared
  description: Inventory folder management for organizing vSphere objects
  name: VMware Folders API
  phrasing_intents:
  - id: listFolders
    intent: List inventory folders
    question: Which folders exist in my vCenter inventory?
  phrasing_ops: 1
  slug: vmware-folders-api
- baseURL: https://{{vcenter}}/api
  baseurl_source: declared
  description: ESXi host management including connection state, maintenance mode, and host configuration
  name: VMware Hosts API
  phrasing_intents:
  - id: listHosts
    intent: List ESXi hosts in vCenter
    question: Which ESXi hosts are in my vCenter inventory?
  - id: getHost
    intent: Get details of an ESXi host
    question: What hardware and connection state does a specific ESXi host report?
  - id: connectHost
    intent: Connect to an ESXi host
    question: How do I bring an ESXi host back online so VMs can run on it?
  - id: disconnectHost
    intent: Disconnect an ESXi host
    question: How do I disconnect an ESXi host from vCenter without shutting it down?
  phrasing_ops: 4
  slug: vmware-hosts-api
- baseURL: https://{{vcenter}}/api
  baseurl_source: declared
  description: Virtual network management including standard and distributed port groups and network connectivity
  name: VMware Networks API
  phrasing_intents:
  - id: listNetworks
    intent: List networks in vCenter
    question: Which standard port groups and distributed port groups exist in my vCenter?
  phrasing_ops: 1
  slug: vmware-networks-api
- baseURL: https://{{vcenter}}/api
  baseurl_source: declared
  description: Resource pool management for allocating compute resources
  name: VMware Resource Pools API
  phrasing_intents:
  - id: listResourcePools
    intent: List resource pools
    question: Which resource pools exist in my vCenter inventory?
  phrasing_ops: 1
  slug: vmware-resource-pools-api
- baseURL: https://{{vcenter}}/api
  baseurl_source: declared
  description: Authentication session management for the vSphere REST API
  name: VMware Session API
  phrasing_intents:
  - id: createSession
    intent: Log in to vCenter and get a session
    question: How do I authenticate with vCenter Server and get a session ID?
  - id: deleteSession
    intent: Log out of vCenter
    question: How do I log out of vCenter and invalidate my session?
  - id: getSessionInfo
    intent: Get the current session
    question: Who is the user behind my current vCenter session?
  phrasing_ops: 3
  slug: vmware-session-api
- baseURL: https://{{vcenter}}/api
  baseurl_source: declared
  description: VM storage policy management for defining storage requirements and compliance
  name: VMware Storage Policies API
  phrasing_intents:
  - id: listStoragePolicies
    intent: List storage policies
    question: What storage policies are available in my vCenter inventory?
  phrasing_ops: 1
  slug: vmware-storage-policies-api
- baseURL: https://{{vcenter}}/api
  baseurl_source: declared
  description: Tag and category management for organizing and classifying vSphere inventory objects
  name: VMware Tagging API
  phrasing_intents:
  - id: listTagCategories
    intent: List tag categories
    question: What tag categories exist in my vSphere tagging system?
  - id: createTagCategory
    intent: Create a tag category
    question: How do I group related tags into a category?
  - id: listTags
    intent: List all tag identifiers in vSphere
    question: How do I get every tag identifier in vSphere?
  - id: createTag
    intent: Create a tag in a category
    question: How do I create a tag inside an existing category?
  - id: attachTag
    intent: Attach a tag to an object
    question: How do I tag a virtual machine or host with a tag?
  phrasing_ops: 5
  slug: vmware-tagging-api
- baseURL: https://{{vcenter}}/api
  baseurl_source: declared
  description: Guest operating system operations including identity, networking, local filesystem, and process management via VMware Tools
  name: VMware VM Guest API
  phrasing_intents:
  - id: getVMGuestIdentity
    intent: Get a VM's guest OS identity
    question: What OS name, version and hostname does VMware Tools report for a VM?
  - id: getVMGuestNetworking
    intent: Get a VM's guest networking
    question: What IP addresses and DNS settings does the guest operating system report?
  phrasing_ops: 2
  slug: vmware-vm-guest-api
- baseURL: https://{{vcenter}}/api
  baseurl_source: declared
  description: Virtual machine hardware configuration including CPU, memory, disks, network adapters, CD-ROMs, and other virtual devices
  name: VMware VM Hardware API
  phrasing_intents:
  - id: getVMHardware
    intent: Get a VM's full hardware configuration
    question: What CPU, memory and devices does a given virtual machine have?
  - id: updateVMHardware
    intent: Upgrade a VM's hardware version
    question: How do I upgrade a virtual machine's hardware version?
  - id: getVMCpu
    intent: Get a VM's CPU configuration
    question: How many vCPUs and cores per socket does a VM have?
  - id: updateVMCpu
    intent: Change a VM's CPU configuration
    question: Can I add more vCPUs to a powered-on virtual machine?
  - id: getVMMemory
    intent: Get a VM's memory configuration
    question: How much RAM is configured on a virtual machine?
  - id: updateVMMemory
    intent: Change a VM's memory configuration
    question: Can I add more RAM to a VM while it is running?
  - id: listVMDisks
    intent: List a VM's virtual disks
    question: Which virtual disks are attached to a VM?
  - id: createVMDisk
    intent: Add a virtual disk to a VM
    question: How do I attach a new virtual disk to a VM?
  phrasing_ops: 10
  slug: vmware-vm-hardware-api
- baseURL: https://{{vcenter}}/api
  baseurl_source: declared
  description: Virtual machine power state operations including power on, power off, suspend, reset, and guest shutdown
  name: VMware VM Power API
  phrasing_intents:
  - id: getVMPowerState
    intent: Check a VM's power state
    question: Is a particular virtual machine powered on or off right now?
  - id: powerOnVM
    intent: Power on a virtual machine
    question: How do I turn on a virtual machine that is powered off?
  - id: powerOffVM
    intent: Power off a virtual machine immediately
    question: How do I shut down a VM by pulling the power cord?
  - id: suspendVM
    intent: Suspend a virtual machine
    question: How do I save a VM's state to disk so I can resume it later?
  - id: resetVM
    intent: Reset a virtual machine
    question: How do I reset a VM as if I pressed its reset button?
  phrasing_ops: 5
  slug: vmware-vm-power-api
- baseURL: https://{{vcenter}}/sdk
  baseurl_source: declared
  description: Virtual machine lifecycle management including creation, power operations, cloning, migration, and configuration
  name: VMware V Ms API
  phrasing_intents:
  - id: listVMs
    intent: List virtual machines
    question: Which VMs are running in my vCenter inventory?
  - id: createVM
    intent: Create a virtual machine
    question: How do I create a new VM from a template?
  - id: getVM
    intent: Get a virtual machine's details
    question: What hardware and storage does a VM have?
  - id: deleteVM
    intent: Delete a virtual machine
    question: How do I permanently remove a VM and its disks?
  phrasing_ops: 4
  slug: vmware-vms-api
- baseURL: https://{{vcenter}}/sdk
  baseurl_source: declared
  description: Datacenter management for organizing vSphere inventory
  name: VMware Data Centers API
  phrasing_intents:
  - id: listDatacenters
    intent: List datacenters
    question: Which datacenters exist in my vCenter inventory?
  - id: createDatacenter
    intent: Create a datacenter
    question: How do I create a new datacenter in vCenter?
  - id: getDatacenter
    intent: Get a datacenter's details
    question: What hosts and VMs are in a particular datacenter?
  - id: deleteDatacenter
    intent: Delete a datacenter
    question: How do I delete a datacenter that is no longer used?
  phrasing_ops: 4
  slug: vmware-data-centers-api
artifact_total: 314
collections:
- collection_type: postman
  name: VMware vSphere Automation REST Clusters API
  slug: postman-vmware-clusters-api
- collection_type: postman
  name: VMware vSphere Automation REST Clusters Content Library API
  slug: postman-vmware-content-library-api
- collection_type: postman
  name: VMware vSphere Automation REST Clusters Datacenters API
  slug: postman-vmware-datacenters-api
- collection_type: postman
  name: VMware vSphere Automation REST Clusters Datastores API
  slug: postman-vmware-datastores-api
- collection_type: postman
  name: VMware vSphere Automation REST Clusters Folders API
  slug: postman-vmware-folders-api
- collection_type: postman
  name: VMware vSphere Automation REST Clusters Hosts API
  slug: postman-vmware-hosts-api
- collection_type: postman
  name: VMware vSphere Automation REST Clusters Networks API
  slug: postman-vmware-networks-api
- collection_type: postman
  name: VMware vSphere Automation REST Clusters Resource Pools API
  slug: postman-vmware-resource-pools-api
- collection_type: postman
  name: VMware vSphere Automation REST Clusters Session API
  slug: postman-vmware-session-api
- collection_type: postman
  name: VMware vSphere Automation REST Clusters Storage Policies API
  slug: postman-vmware-storage-policies-api
- collection_type: postman
  name: VMware vSphere Automation REST Clusters Tagging API
  slug: postman-vmware-tagging-api
- collection_type: postman
  name: VMware vSphere Automation REST Clusters VM Guest API
  slug: postman-vmware-vm-guest-api
- collection_type: postman
  name: VMware vSphere Automation REST Clusters VM Hardware API
  slug: postman-vmware-vm-hardware-api
- collection_type: postman
  name: VMware vSphere Automation REST Clusters VM Power API
  slug: postman-vmware-vm-power-api
- collection_type: postman
  name: VMware vSphere Automation REST Clusters VMs API
  slug: postman-vmware-vms-api
- collection_type: open
  name: VMware vSphere Automation REST Clusters API
  slug: open-vmware-clusters-api
- collection_type: open
  name: VMware vSphere Automation REST Clusters Content Library API
  slug: open-vmware-content-library-api
- collection_type: open
  name: VMware vSphere Automation REST Clusters Datacenters API
  slug: open-vmware-datacenters-api
- collection_type: open
  name: VMware vSphere Automation REST Clusters Datastores API
  slug: open-vmware-datastores-api
- collection_type: open
  name: VMware vSphere Automation REST Clusters Folders API
  slug: open-vmware-folders-api
- collection_type: open
  name: VMware vSphere Automation REST Clusters Hosts API
  slug: open-vmware-hosts-api
- collection_type: open
  name: VMware vSphere Automation REST Clusters Networks API
  slug: open-vmware-networks-api
- collection_type: open
  name: VMware vSphere Automation REST Clusters Resource Pools API
  slug: open-vmware-resource-pools-api
- collection_type: open
  name: VMware vSphere Automation REST Clusters Session API
  slug: open-vmware-session-api
- collection_type: open
  name: VMware vSphere Automation REST Clusters Storage Policies API
  slug: open-vmware-storage-policies-api
- collection_type: open
  name: VMware vSphere Automation REST Clusters Tagging API
  slug: open-vmware-tagging-api
- collection_type: open
  name: VMware vSphere Automation REST Clusters VM Guest API
  slug: open-vmware-vm-guest-api
- collection_type: open
  name: VMware vSphere Automation REST Clusters VM Hardware API
  slug: open-vmware-vm-hardware-api
- collection_type: open
  name: VMware vSphere Automation REST Clusters VM Power API
  slug: open-vmware-vm-power-api
- collection_type: open
  name: VMware vSphere Automation REST Clusters VMs API
  slug: open-vmware-vms-api
- collection_type: open
  name: VMware vSphere Automation REST API
  slug: open-vmware-vsphere-api
common:
- group: auth
  title: ''
  type: Security
  url: https://www.broadcom.com/products/mainframe/security
- group: other
  title: ''
  type: Leadership
  url: https://www.broadcom.com/products/cybersecurity/endpoint/management/it-management-suite
- group: design
  href: https://artifacts.apis.io/vmware/rules/vmware-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/vmware-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/vmware/rules/vmware-rules.yml
  title: ''
  type: Spectral
  url: rules/vmware-rules.yml
- group: design
  href: https://artifacts.apis.io/vmware/rules/vmware-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/vmware-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/vmware/vocabulary/vmware-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vmware-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vmware/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vmware/data-model/vmware-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vmware-data-model.yml
- group: build
  href: https://artifacts.apis.io/vmware/cli/vmware-cli.yml
  title: ''
  type: CLI
  url: cli/vmware-cli.yml
- group: design
  href: https://artifacts.apis.io/vmware/conventions/vmware-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vmware-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vmware/security/vmware-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vmware-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/vmware/lifecycle/vmware-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vmware-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vmware/errors/vmware-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vmware-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vmware/conformance/vmware-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vmware-conformance.yml
- group: other
  href: https://artifacts.apis.io/vmware/overlays/vmware-clusters-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vmware-clusters-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/vmware/hosts/vmware-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vmware-hosts.yml
- group: build
  href: https://artifacts.apis.io/vmware/integrations/vmware-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/vmware-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vmware/vendors/vmware-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vmware-vendors.yml
- group: build
  href: https://artifacts.apis.io/vmware/packages/vmware-packages.yml
  title: ''
  type: Packages
  url: packages/vmware-packages.yml
- group: commercial
  href: https://artifacts.apis.io/vmware/plans/vmware-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vmware-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vmware/rate-limits/vmware-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vmware-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vmware/finops/vmware-finops.yml
  title: ''
  type: FinOps
  url: finops/vmware-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.broadcom.com/
- group: other
  href: https://artifacts.apis.io/vmware/capabilities/vmware-capability-edges.yml
  title: VMware Business Capability Map
  type: CapabilityMap
  url: capabilities/vmware-capability-edges.yml
- group: other
  title: Broadcom
  type: ParentCompany
  url: https://apis.io/providers/broadcom/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/vmware/overview
- group: agent
  href: https://artifacts.apis.io/vmware/agentic-access/vmware-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vmware-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vmware/security/vmware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vmware-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vmware/authentication/vmware-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vmware-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vmware
- group: start
  title: ''
  type: Portal
  url: https://developer.broadcom.com/
- group: docs
  title: ''
  type: Documentation
  url: https://techdocs.broadcom.com/us/en/vmware-cis.html
- group: build
  title: ''
  type: SDKs
  url: https://developer.broadcom.com/vmware-sdk-api
- group: company
  title: ''
  type: Blog
  url: https://blogs.vmware.com/code/
- group: operate
  title: ''
  type: Support
  url: https://www.broadcom.com/support/vmware-services
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vmware
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/vmware-samples
- group: start
  title: ''
  type: Login
  url: https://developer.broadcom.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.broadcom.com/company/legal/privacy/policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.broadcom.com/company/legal/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vmware-services.io/
- group: design
  href: https://artifacts.apis.io/vmware/json-ld/vmware-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vmware-context.jsonld
- group: docs
  href: https://artifacts.apis.io/vmware/json-schema/vmware-virtual-machine-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/vmware-virtual-machine-schema.json
- group: design
  href: https://artifacts.apis.io/vmware/rules/vmware-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/vmware-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/vmware/vocabulary/vmware-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/vmware-vocabulary.yaml
- group: other
  title: Apteligent
  type: Subsidiary
  url: https://apis.io/providers/apteligent/
- group: other
  title: AVI Networks
  type: Subsidiary
  url: https://apis.io/providers/avi-networks/
- group: other
  title: Carbon Black
  type: Subsidiary
  url: https://apis.io/providers/carbon-black/
- group: other
  title: CloudHealth
  type: Subsidiary
  url: https://apis.io/providers/cloudhealth/
- group: other
  title: Datrium
  type: Subsidiary
  url: https://apis.io/providers/datrium/
- group: other
  title: Heptio
  type: Subsidiary
  url: https://apis.io/providers/heptio/
- group: other
  title: Lastline
  type: Subsidiary
  url: https://apis.io/providers/lastline/
- group: other
  title: Nicira Networks
  type: Subsidiary
  url: https://apis.io/providers/nicira-networks/
- group: other
  title: Octarine
  type: Subsidiary
  url: https://apis.io/providers/octarine/
- group: other
  title: SpringSource
  type: Subsidiary
  url: https://apis.io/providers/springsource/
- group: other
  title: VMware Tanzu
  type: Subsidiary
  url: https://apis.io/providers/vmware-tanzu/
- group: other
  href: https://artifacts.apis.io/vmware/privacy/vmware-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vmware-privacy-policy.yml
created: '2024-01-01'
description: Collection of VMware APIs for cloud infrastructure, virtualization, and management solutions including vSphere, NSX, vCloud Director, Tanzu, and Aria operations.
examples:
- key_count: 6
  name: VMware Attachtag Example
  slug: vmware-attachtag-example
- key_count: 6
  name: VMware Createcontentlibrary Example
  slug: vmware-createcontentlibrary-example
- key_count: 6
  name: VMware Createdatacenter Example
  slug: vmware-createdatacenter-example
- key_count: 6
  name: VMware Createsession Example
  slug: vmware-createsession-example
- key_count: 6
  name: VMware Createtag Example
  slug: vmware-createtag-example
- key_count: 6
  name: VMware Createtagcategory Example
  slug: vmware-createtagcategory-example
- key_count: 6
  name: VMware Createvm Example
  slug: vmware-createvm-example
- key_count: 6
  name: VMware Createvmdisk Example
  slug: vmware-createvmdisk-example
- key_count: 6
  name: VMware Createvmethernet Example
  slug: vmware-createvmethernet-example
- key_count: 6
  name: VMware Getcluster Example
  slug: vmware-getcluster-example
- key_count: 6
  name: VMware Getcontentlibrary Example
  slug: vmware-getcontentlibrary-example
- key_count: 6
  name: VMware Getdatacenter Example
  slug: vmware-getdatacenter-example
- key_count: 6
  name: VMware Getdatastore Example
  slug: vmware-getdatastore-example
- key_count: 6
  name: VMware Gethost Example
  slug: vmware-gethost-example
- key_count: 6
  name: VMware Getsessioninfo Example
  slug: vmware-getsessioninfo-example
- key_count: 6
  name: VMware Getvm Example
  slug: vmware-getvm-example
- key_count: 6
  name: VMware Getvmcpu Example
  slug: vmware-getvmcpu-example
- key_count: 6
  name: VMware Getvmguestidentity Example
  slug: vmware-getvmguestidentity-example
- key_count: 6
  name: VMware Getvmguestnetworking Example
  slug: vmware-getvmguestnetworking-example
- key_count: 6
  name: VMware Getvmhardware Example
  slug: vmware-getvmhardware-example
- key_count: 6
  name: VMware Getvmmemory Example
  slug: vmware-getvmmemory-example
- key_count: 6
  name: VMware Getvmpowerstate Example
  slug: vmware-getvmpowerstate-example
- key_count: 6
  name: VMware Listclusters Example
  slug: vmware-listclusters-example
- key_count: 6
  name: VMware Listcontentlibraries Example
  slug: vmware-listcontentlibraries-example
- key_count: 6
  name: VMware Listdatacenters Example
  slug: vmware-listdatacenters-example
- key_count: 6
  name: VMware Listdatastores Example
  slug: vmware-listdatastores-example
- key_count: 6
  name: VMware Listfolders Example
  slug: vmware-listfolders-example
- key_count: 6
  name: VMware Listhosts Example
  slug: vmware-listhosts-example
- key_count: 6
  name: VMware Listnetworks Example
  slug: vmware-listnetworks-example
- key_count: 6
  name: VMware Listresourcepools Example
  slug: vmware-listresourcepools-example
- key_count: 6
  name: VMware Liststoragepolicies Example
  slug: vmware-liststoragepolicies-example
- key_count: 6
  name: VMware Listtagcategories Example
  slug: vmware-listtagcategories-example
- key_count: 6
  name: VMware Listtags Example
  slug: vmware-listtags-example
- key_count: 6
  name: VMware Listvmdisks Example
  slug: vmware-listvmdisks-example
- key_count: 6
  name: VMware Listvmethernet Example
  slug: vmware-listvmethernet-example
- key_count: 6
  name: VMware Listvms Example
  slug: vmware-listvms-example
- key_count: 6
  name: VMware Updatevmcpu Example
  slug: vmware-updatevmcpu-example
- key_count: 6
  name: VMware Updatevmhardware Example
  slug: vmware-updatevmhardware-example
- key_count: 6
  name: VMware Updatevmmemory Example
  slug: vmware-updatevmmemory-example
- key_count: 2
  name: VMware Vsphere Cluster Info Example
  slug: vmware-vsphere-cluster-info-example
- key_count: 4
  name: VMware Vsphere Cluster Summary Example
  slug: vmware-vsphere-cluster-summary-example
- key_count: 4
  name: VMware Vsphere Cpu Info Example
  slug: vmware-vsphere-cpu-info-example
- key_count: 4
  name: VMware Vsphere Cpu Update Spec Example
  slug: vmware-vsphere-cpu-update-spec-example
- key_count: 2
  name: VMware Vsphere Datacenter Create Spec Example
  slug: vmware-vsphere-datacenter-create-spec-example
- key_count: 5
  name: VMware Vsphere Datacenter Info Example
  slug: vmware-vsphere-datacenter-info-example
- key_count: 2
  name: VMware Vsphere Datacenter Summary Example
  slug: vmware-vsphere-datacenter-summary-example
- key_count: 7
  name: VMware Vsphere Datastore Info Example
  slug: vmware-vsphere-datastore-info-example
- key_count: 5
  name: VMware Vsphere Datastore Summary Example
  slug: vmware-vsphere-datastore-summary-example
- key_count: 3
  name: VMware Vsphere Disk Create Spec Example
  slug: vmware-vsphere-disk-create-spec-example
- key_count: 4
  name: VMware Vsphere Disk Info Example
  slug: vmware-vsphere-disk-info-example
- key_count: 1
  name: VMware Vsphere Disk Summary Example
  slug: vmware-vsphere-disk-summary-example
- key_count: 7
  name: VMware Vsphere Ethernet Create Spec Example
  slug: vmware-vsphere-ethernet-create-spec-example
- key_count: 9
  name: VMware Vsphere Ethernet Info Example
  slug: vmware-vsphere-ethernet-info-example
- key_count: 1
  name: VMware Vsphere Ethernet Summary Example
  slug: vmware-vsphere-ethernet-summary-example
- key_count: 3
  name: VMware Vsphere Folder Summary Example
  slug: vmware-vsphere-folder-summary-example
- key_count: 5
  name: VMware Vsphere Guest Identity Info Example
  slug: vmware-vsphere-guest-identity-info-example
- key_count: 3
  name: VMware Vsphere Guest Networking Info Example
  slug: vmware-vsphere-guest-networking-info-example
- key_count: 3
  name: VMware Vsphere Hardware Info Example
  slug: vmware-vsphere-hardware-info-example
- key_count: 2
  name: VMware Vsphere Hardware Update Spec Example
  slug: vmware-vsphere-hardware-update-spec-example
- key_count: 3
  name: VMware Vsphere Host Info Example
  slug: vmware-vsphere-host-info-example
- key_count: 4
  name: VMware Vsphere Host Summary Example
  slug: vmware-vsphere-host-summary-example
- key_count: 4
  name: VMware Vsphere Library Create Spec Example
  slug: vmware-vsphere-library-create-spec-example
- key_count: 9
  name: VMware Vsphere Library Info Example
  slug: vmware-vsphere-library-info-example
- key_count: 4
  name: VMware Vsphere Memory Info Example
  slug: vmware-vsphere-memory-info-example
- key_count: 2
  name: VMware Vsphere Memory Update Spec Example
  slug: vmware-vsphere-memory-update-spec-example
- key_count: 3
  name: VMware Vsphere Network Summary Example
  slug: vmware-vsphere-network-summary-example
- key_count: 2
  name: VMware Vsphere Power Info Example
  slug: vmware-vsphere-power-info-example
- key_count: 2
  name: VMware Vsphere Resource Pool Summary Example
  slug: vmware-vsphere-resource-pool-summary-example
- key_count: 3
  name: VMware Vsphere Session Info Example
  slug: vmware-vsphere-session-info-example
- key_count: 3
  name: VMware Vsphere Storage Policy Summary Example
  slug: vmware-vsphere-storage-policy-summary-example
- key_count: 2
  name: VMware Vsphere Tag Association Spec Example
  slug: vmware-vsphere-tag-association-spec-example
- key_count: 4
  name: VMware Vsphere Tag Category Create Spec Example
  slug: vmware-vsphere-tag-category-create-spec-example
- key_count: 3
  name: VMware Vsphere Tag Create Spec Example
  slug: vmware-vsphere-tag-create-spec-example
- key_count: 7
  name: VMware Vsphere Vm Create Spec Example
  slug: vmware-vsphere-vm-create-spec-example
- key_count: 11
  name: VMware Vsphere Vm Info Example
  slug: vmware-vsphere-vm-info-example
- key_count: 5
  name: VMware Vsphere Vm Summary Example
  slug: vmware-vsphere-vm-summary-example
features:
- description: Industry-leading server virtualization platform for running and managing virtual machines across data center infrastructure.
  name: vSphere Virtualization
- description: Software-defined networking and security platform with micro-segmentation, load balancing, and distributed firewall.
  name: NSX Networking
- description: Hyper-converged software-defined storage integrated with vSphere for simplified storage management and high availability.
  name: vSAN Storage
- description: Enterprise Kubernetes management for building, running, and managing modern containerized applications at scale.
  name: Tanzu Kubernetes
- description: AI-powered operations management for proactive performance optimization, capacity planning, and intelligent remediation.
  name: Aria Operations
- description: Virtual desktop and application delivery platform for secure remote work with published desktops and applications.
  name: Horizon VDI
- description: Integrated software stack for private and hybrid cloud with automated lifecycle management and consistent operations.
  name: Cloud Foundation
- description: Automated disaster recovery and business continuity with recovery plan orchestration and non-disruptive testing.
  name: Site Recovery
- description: On-premises AI infrastructure services for deploying and managing AI workloads within VMware environments.
  name: Private AI
finops:
- has_sources: true
  method: generated
  name: VMware Finops
  primary_unit: ''
  service_category: Cloud Infrastructure / Virtualization
  slug: vmware-finops
  template: false
image: /assets/icons/vmware.png
json_schemas:
- name: ClusterInfo
  property_count: 2
  slug: vmware-clusterinfo
- name: ClusterSummary
  property_count: 4
  slug: vmware-clustersummary
- name: CpuInfo
  property_count: 4
  slug: vmware-cpuinfo
- name: CpuUpdateSpec
  property_count: 4
  slug: vmware-cpuupdatespec
- name: DatacenterCreateSpec
  property_count: 2
  slug: vmware-datacentercreatespec
- name: DatacenterInfo
  property_count: 5
  slug: vmware-datacenterinfo
- name: DatacenterSummary
  property_count: 2
  slug: vmware-datacentersummary
- name: DatastoreInfo
  property_count: 7
  slug: vmware-datastoreinfo
- name: DatastoreSummary
  property_count: 5
  slug: vmware-datastoresummary
- name: DiskCreateSpec
  property_count: 3
  slug: vmware-diskcreatespec
- name: DiskInfo
  property_count: 4
  slug: vmware-diskinfo
- name: DiskSummary
  property_count: 1
  slug: vmware-disksummary
- name: EthernetCreateSpec
  property_count: 7
  slug: vmware-ethernetcreatespec
- name: EthernetInfo
  property_count: 9
  slug: vmware-ethernetinfo
- name: EthernetSummary
  property_count: 1
  slug: vmware-ethernetsummary
- name: FolderSummary
  property_count: 3
  slug: vmware-foldersummary
- name: GuestIdentityInfo
  property_count: 5
  slug: vmware-guestidentityinfo
- name: GuestNetworkingInfo
  property_count: 3
  slug: vmware-guestnetworkinginfo
- name: HardwareInfo
  property_count: 3
  slug: vmware-hardwareinfo
- name: HardwareUpdateSpec
  property_count: 2
  slug: vmware-hardwareupdatespec
- name: HostInfo
  property_count: 3
  slug: vmware-hostinfo
- name: HostSummary
  property_count: 4
  slug: vmware-hostsummary
- name: LibraryCreateSpec
  property_count: 4
  slug: vmware-librarycreatespec
- name: LibraryInfo
  property_count: 9
  slug: vmware-libraryinfo
- name: MemoryInfo
  property_count: 4
  slug: vmware-memoryinfo
- name: MemoryUpdateSpec
  property_count: 2
  slug: vmware-memoryupdatespec
- name: NetworkSummary
  property_count: 3
  slug: vmware-networksummary
- name: PowerInfo
  property_count: 2
  slug: vmware-powerinfo
- name: ResourcePoolSummary
  property_count: 2
  slug: vmware-resourcepoolsummary
- name: SessionInfo
  property_count: 3
  slug: vmware-sessioninfo
- name: StoragePolicySummary
  property_count: 3
  slug: vmware-storagepolicysummary
- name: TagAssociationSpec
  property_count: 2
  slug: vmware-tagassociationspec
- name: TagCategoryCreateSpec
  property_count: 4
  slug: vmware-tagcategorycreatespec
- name: TagCreateSpec
  property_count: 3
  slug: vmware-tagcreatespec
- name: VMware vSphere Virtual Machine
  property_count: 16
  slug: vmware-virtual-machine
- name: VMCreateSpec
  property_count: 9
  slug: vmware-vmcreatespec
- name: VMInfo
  property_count: 14
  slug: vmware-vminfo
- name: VMSummary
  property_count: 5
  slug: vmware-vmsummary
- name: ClusterInfo
  property_count: 2
  slug: vmware-vsphere-cluster-info
- name: ClusterSummary
  property_count: 4
  slug: vmware-vsphere-cluster-summary
- name: CpuInfo
  property_count: 4
  slug: vmware-vsphere-cpu-info
- name: CpuUpdateSpec
  property_count: 4
  slug: vmware-vsphere-cpu-update-spec
- name: DatacenterCreateSpec
  property_count: 2
  slug: vmware-vsphere-datacenter-create-spec
- name: DatacenterInfo
  property_count: 5
  slug: vmware-vsphere-datacenter-info
- name: DatacenterSummary
  property_count: 2
  slug: vmware-vsphere-datacenter-summary
- name: DatastoreInfo
  property_count: 7
  slug: vmware-vsphere-datastore-info
- name: DatastoreSummary
  property_count: 5
  slug: vmware-vsphere-datastore-summary
- name: DiskCreateSpec
  property_count: 3
  slug: vmware-vsphere-disk-create-spec
- name: DiskInfo
  property_count: 4
  slug: vmware-vsphere-disk-info
- name: DiskSummary
  property_count: 1
  slug: vmware-vsphere-disk-summary
- name: EthernetCreateSpec
  property_count: 7
  slug: vmware-vsphere-ethernet-create-spec
- name: EthernetInfo
  property_count: 9
  slug: vmware-vsphere-ethernet-info
- name: EthernetSummary
  property_count: 1
  slug: vmware-vsphere-ethernet-summary
- name: FolderSummary
  property_count: 3
  slug: vmware-vsphere-folder-summary
- name: GuestIdentityInfo
  property_count: 5
  slug: vmware-vsphere-guest-identity-info
- name: GuestNetworkingInfo
  property_count: 3
  slug: vmware-vsphere-guest-networking-info
- name: HardwareInfo
  property_count: 3
  slug: vmware-vsphere-hardware-info
- name: HardwareUpdateSpec
  property_count: 2
  slug: vmware-vsphere-hardware-update-spec
- name: HostInfo
  property_count: 3
  slug: vmware-vsphere-host-info
- name: HostSummary
  property_count: 4
  slug: vmware-vsphere-host-summary
- name: LibraryCreateSpec
  property_count: 4
  slug: vmware-vsphere-library-create-spec
- name: LibraryInfo
  property_count: 9
  slug: vmware-vsphere-library-info
- name: MemoryInfo
  property_count: 4
  slug: vmware-vsphere-memory-info
- name: MemoryUpdateSpec
  property_count: 2
  slug: vmware-vsphere-memory-update-spec
- name: NetworkSummary
  property_count: 3
  slug: vmware-vsphere-network-summary
- name: PowerInfo
  property_count: 2
  slug: vmware-vsphere-power-info
- name: ResourcePoolSummary
  property_count: 2
  slug: vmware-vsphere-resource-pool-summary
- name: SessionInfo
  property_count: 3
  slug: vmware-vsphere-session-info
- name: StoragePolicySummary
  property_count: 3
  slug: vmware-vsphere-storage-policy-summary
- name: TagAssociationSpec
  property_count: 2
  slug: vmware-vsphere-tag-association-spec
- name: TagCategoryCreateSpec
  property_count: 4
  slug: vmware-vsphere-tag-category-create-spec
- name: TagCreateSpec
  property_count: 3
  slug: vmware-vsphere-tag-create-spec
- name: VMCreateSpec
  property_count: 7
  slug: vmware-vsphere-vm-create-spec
- name: VMInfo
  property_count: 11
  slug: vmware-vsphere-vm-info
- name: VMSummary
  property_count: 5
  slug: vmware-vsphere-vm-summary
json_structures:
- name: VMware Structure
  property_count: 0
  slug: vmware-structure
- name: VMware Vsphere Cluster Info Structure
  property_count: 2
  slug: vmware-vsphere-cluster-info-structure
- name: VMware Vsphere Cluster Summary Structure
  property_count: 4
  slug: vmware-vsphere-cluster-summary-structure
- name: VMware Vsphere Cpu Info Structure
  property_count: 4
  slug: vmware-vsphere-cpu-info-structure
- name: VMware Vsphere Cpu Update Spec Structure
  property_count: 4
  slug: vmware-vsphere-cpu-update-spec-structure
- name: VMware Vsphere Datacenter Create Spec Structure
  property_count: 2
  slug: vmware-vsphere-datacenter-create-spec-structure
- name: VMware Vsphere Datacenter Info Structure
  property_count: 5
  slug: vmware-vsphere-datacenter-info-structure
- name: VMware Vsphere Datacenter Summary Structure
  property_count: 2
  slug: vmware-vsphere-datacenter-summary-structure
- name: VMware Vsphere Datastore Info Structure
  property_count: 7
  slug: vmware-vsphere-datastore-info-structure
- name: VMware Vsphere Datastore Summary Structure
  property_count: 5
  slug: vmware-vsphere-datastore-summary-structure
- name: VMware Vsphere Disk Create Spec Structure
  property_count: 3
  slug: vmware-vsphere-disk-create-spec-structure
- name: VMware Vsphere Disk Info Structure
  property_count: 4
  slug: vmware-vsphere-disk-info-structure
- name: VMware Vsphere Disk Summary Structure
  property_count: 1
  slug: vmware-vsphere-disk-summary-structure
- name: VMware Vsphere Ethernet Create Spec Structure
  property_count: 7
  slug: vmware-vsphere-ethernet-create-spec-structure
- name: VMware Vsphere Ethernet Info Structure
  property_count: 9
  slug: vmware-vsphere-ethernet-info-structure
- name: VMware Vsphere Ethernet Summary Structure
  property_count: 1
  slug: vmware-vsphere-ethernet-summary-structure
- name: VMware Vsphere Folder Summary Structure
  property_count: 3
  slug: vmware-vsphere-folder-summary-structure
- name: VMware Vsphere Guest Identity Info Structure
  property_count: 5
  slug: vmware-vsphere-guest-identity-info-structure
- name: VMware Vsphere Guest Networking Info Structure
  property_count: 3
  slug: vmware-vsphere-guest-networking-info-structure
- name: VMware Vsphere Hardware Info Structure
  property_count: 3
  slug: vmware-vsphere-hardware-info-structure
- name: VMware Vsphere Hardware Update Spec Structure
  property_count: 2
  slug: vmware-vsphere-hardware-update-spec-structure
- name: VMware Vsphere Host Info Structure
  property_count: 3
  slug: vmware-vsphere-host-info-structure
- name: VMware Vsphere Host Summary Structure
  property_count: 4
  slug: vmware-vsphere-host-summary-structure
- name: VMware Vsphere Library Create Spec Structure
  property_count: 4
  slug: vmware-vsphere-library-create-spec-structure
- name: VMware Vsphere Library Info Structure
  property_count: 9
  slug: vmware-vsphere-library-info-structure
- name: VMware Vsphere Memory Info Structure
  property_count: 4
  slug: vmware-vsphere-memory-info-structure
- name: VMware Vsphere Memory Update Spec Structure
  property_count: 2
  slug: vmware-vsphere-memory-update-spec-structure
- name: VMware Vsphere Network Summary Structure
  property_count: 3
  slug: vmware-vsphere-network-summary-structure
- name: VMware Vsphere Power Info Structure
  property_count: 2
  slug: vmware-vsphere-power-info-structure
- name: VMware Vsphere Resource Pool Summary Structure
  property_count: 2
  slug: vmware-vsphere-resource-pool-summary-structure
- name: VMware Vsphere Session Info Structure
  property_count: 3
  slug: vmware-vsphere-session-info-structure
- name: VMware Vsphere Storage Policy Summary Structure
  property_count: 3
  slug: vmware-vsphere-storage-policy-summary-structure
- name: VMware Vsphere Tag Association Spec Structure
  property_count: 2
  slug: vmware-vsphere-tag-association-spec-structure
- name: VMware Vsphere Tag Category Create Spec Structure
  property_count: 4
  slug: vmware-vsphere-tag-category-create-spec-structure
- name: VMware Vsphere Tag Create Spec Structure
  property_count: 3
  slug: vmware-vsphere-tag-create-spec-structure
- name: VMware Vsphere Vm Create Spec Structure
  property_count: 7
  slug: vmware-vsphere-vm-create-spec-structure
- name: VMware Vsphere Vm Info Structure
  property_count: 11
  slug: vmware-vsphere-vm-info-structure
- name: VMware Vsphere Vm Summary Structure
  property_count: 5
  slug: vmware-vsphere-vm-summary-structure
jsonld:
- class_count: 0
  name: Vmware Context
  property_count: 12
  slug: vmware-context
- class_count: 0
  name: Vmware Vsphere Context
  property_count: 0
  slug: vmware-vsphere-context
layout: provider
modified: '2026-08-21'
name: VMware
nav: Providers
network: true
overview: 'VMware publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 59 APIs, including Clusters API, Content Library API, Datastores API, and 56 more. Tagged areas include Cloud Computing, Container Management, Hybrid Cloud, Infrastructure, and Virtualization.


  The VMware catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  VMware''s developer surface includes CLI, authentication, developer portal, documentation, engineering blog, support, and 51 more developer resources.'
plans:
- name: VMware Plans Pricing
  plan_count: 1
  slug: vmware-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: VMware Rate Limits
  slug: vmware-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: VMware — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: vmware-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: VMware API Rules
  rule_count: 76
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 9
  slug: vmware-rules
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: VMware API Rules
  rule_count: 14
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 6
  slug: vmware-spectral-rules
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.35
  coverage:
    artifact_dirs: 44
    catalog_earned: 53.0
    catalog_earned_first_party: 0.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 66.2
    developer_ergonomics: 84.3
    discoverability: 58.9
    operational_transparency: 33.3
  previous_composite: 56.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vmware/vmware-2026-06-20T201116.png
security:
- kind: authentication
  name: VMware Authentication
  slug: vmware-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: VMware Domain Security
  slug: vmware-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: VMware Vulnerability Disclosure
  slug: vmware-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: vmware-provision-vm
  slug: vmware-provision-vm
  url: https://artifacts.apis.io/vmware/skills/vmware-provision-vm.md
- name: vmware-tag-inventory
  slug: vmware-tag-inventory
  url: https://artifacts.apis.io/vmware/skills/vmware-tag-inventory.md
slug: vmware
tags:
- Cloud Computing
- Container Management
- Hybrid Cloud
- Infrastructure
- Virtualization
- VMware
- Data Center
use_cases:
- description: Transform traditional data centers with software-defined compute, storage, and networking for improved agility and efficiency.
  name: Data Center Modernization
- description: Extend on-premises infrastructure to public clouds with consistent management, security, and networking across environments.
  name: Hybrid Cloud Operations
- description: Containerize existing applications and deploy new cloud-native workloads on Kubernetes with enterprise-grade management.
  name: Application Modernization
- description: Protect business-critical workloads with automated failover, recovery plan testing, and ransomware protection.
  name: Disaster Recovery
- description: Deliver secure virtual desktops and applications to remote workers with centralized management and endpoint security.
  name: Virtual Desktop Infrastructure
- description: Implement zero-trust security with micro-segmentation, distributed firewall, and threat detection across the network.
  name: Network Security
- description: VMware Cloud on AWS provides a jointly engineered hybrid cloud service running vSphere on AWS bare-metal infrastructure.
  name: AWS
- description: Azure VMware Solution runs VMware workloads natively on Azure with full vSphere, vSAN, and NSX integration.
  name: Microsoft Azure
- description: Google Cloud VMware Engine provides a fully managed VMware environment on Google Cloud infrastructure.
  name: Google Cloud
- description: Jointly engineered hyperconverged infrastructure combining VCF with Dell PowerEdge servers for turnkey private cloud.
  name: Dell VxRail
- description: Native Kubernetes integration through Tanzu and vSphere with Kubernetes for container orchestration at enterprise scale.
  name: Kubernetes
- description: Official VMware Terraform provider for infrastructure-as-code automation of vSphere, NSX, and VCF resources.
  name: Terraform
website: https://www.broadcom.com/
---
