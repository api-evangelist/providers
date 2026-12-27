---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: documented
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: na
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
  score: 22.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Nutanix Agentic Access
  operation_count: 54
  slug: nutanix-agentic-access
  summary_line: 54 operations · 23 acting
api_count: 2
apis:
- description: The next-generation v4 API for managing the Nutanix Cloud Platform through Prism Central with GA SDKs for Python, Java, Go, and JavaScript. The v4 API is now the recommended version for production env
  name: Nutanix Prism Central API V4
  slug: prism-central-v4
- description: API for managing Kubernetes clusters through Nutanix Karbon, including cluster lifecycle, upgrades, and configuration.
  name: Nutanix Karbon API
  slug: karbon
- description: REST API for Nutanix Database Service (NDB) providing database-as-a-service capabilities for PostgreSQL, MySQL, SQL Server, Oracle, and MongoDB.
  name: Nutanix Database Service API
  slug: ndb
- description: REST API for Nutanix Cloud Clusters (NC2), enabling creation and management of Nutanix clusters on AWS and Azure public clouds.
  name: Nutanix Cloud Clusters API
  slug: nc2
- description: API for Nutanix Cloud Manager Self-Service (formerly Calm), enabling automation of application deployment and lifecycle management through blueprints and runbooks.
  name: Nutanix NCM Self-Service API
  slug: ncm-self-service
- description: API for Foundation and Foundation Central, enabling automated cluster deployment and remote node imaging.
  name: Nutanix Foundation API
  slug: foundation
- baseURL: https://{{prism-central-ip}}:9440/api/nutanix/v3
  baseurl_source: declared
  description: Retrieve and manage cluster alerts for monitoring health and operational events.
  name: Nutanix Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List cluster health alerts
    question: What health and operational alerts are firing on my cluster?
  - id: getAlert
    intent: Get a cluster alert
    question: What details are in a specific cluster alert?
  phrasing_ops: 2
  slug: nutanix-alerts-api
- baseURL: https://{{prism-central-ip}}:9440/api/nutanix/v3
  baseurl_source: declared
  description: Manage categories and category values used for tagging and organizing resources across the Nutanix environment.
  name: Nutanix Categories API
  phrasing_intents:
  - id: getCategory
    intent: Get a category key
    question: What metadata is stored on a category key?
  - id: updateCategory
    intent: Create or update a category key
    question: How do I create a new category key for tagging resources?
  - id: deleteCategory
    intent: Delete a category key
    question: Can I delete a category key and all its values?
  - id: updateCategoryValue
    intent: Create or update a value in a category
    question: How do I add a new value to an existing category?
  - id: deleteCategoryValue
    intent: Remove a value from a category
    question: Can I remove one value from a category without deleting the category?
  phrasing_ops: 5
  slug: nutanix-categories-api
- baseURL: https://{{prism-central-ip}}:9440/api/nutanix/v3
  baseurl_source: declared
  description: Retrieve and manage Nutanix cluster configurations and metadata across the Prism Central deployment.
  name: Nutanix Clusters API
  phrasing_intents:
  - id: listClusters
    intent: List clusters managed by Prism Central
    question: Which clusters does Prism Central manage?
  - id: getCluster
    intent: Get a cluster by UUID
    question: What is the configuration and status of a cluster with a given UUID?
  - id: getCluster
    intent: Get the local cluster's health and utilization
    question: What is the health status and resource utilization of my local cluster?
  phrasing_ops: 3
  slug: nutanix-clusters-api
- baseURL: https://{{prism-central-ip}}:9440/api/nutanix/v3
  baseurl_source: declared
  description: Retrieve information about physical hosts in the Nutanix cluster infrastructure.
  name: Nutanix Hosts API
  phrasing_intents:
  - id: listHosts
    intent: List physical hosts with filtering
    question: How do I list the physical hosts in my cluster with a filter?
  - id: getHost
    intent: Get a physical host by UUID
    question: How do I look up one host's details by its UUID?
  - id: getHosts
    intent: List all hosts with hardware and CVM status
    question: Which hosts are in my cluster, with hardware details and CVM status?
  - id: getHostsById
    intent: Retrieve a single host by its ID
    question: What are the full details of one particular Nutanix host when I know its ID?
  phrasing_ops: 4
  slug: nutanix-hosts-api
- baseURL: https://{{prism-central-ip}}:9440/api/nutanix/v3
  baseurl_source: declared
  description: Manage disk images distributed across clusters for VM provisioning, including ISO and disk image uploads.
  name: Nutanix Images API
  phrasing_intents:
  - id: listImages
    intent: List disk images
    question: Which disk images are available for VM provisioning?
  - id: createImage
    intent: Create a disk image
    question: How do I upload a disk image from a URL for VMs?
  - id: getImage
    intent: Get a disk image
    question: What is the status of a specific image?
  - id: deleteImage
    intent: Delete a disk image
    question: How do I remove an old image?
  phrasing_ops: 4
  slug: nutanix-images-api
- baseURL: https://{{prism-central-ip}}:9440/api/nutanix/v3
  baseurl_source: declared
  description: Manage Flow microsegmentation policies that control network traffic between VMs based on categories.
  name: Nutanix Network Security Rules API
  phrasing_intents:
  - id: listNetworkSecurityRules
    intent: List flow network security rules
    question: Which microsegmentation rules are in my Prism Central environment?
  - id: createNetworkSecurityRule
    intent: Create a flow network security rule
    question: How do I block traffic between two categories of VMs with a new flow rule?
  - id: getNetworkSecurityRule
    intent: Get a flow network security rule
    question: What source and destination categories does a specific flow rule use?
  - id: updateNetworkSecurityRule
    intent: Update a flow network security rule
    question: Can I change the source or destination categories of an existing flow rule?
  - id: deleteNetworkSecurityRule
    intent: Delete a flow network security rule
    question: How do I remove a flow security rule I no longer need?
  phrasing_ops: 5
  slug: nutanix-network-security-rules-api
- baseURL: https://{{prism-central-ip}}:9440/api/nutanix/v3
  baseurl_source: declared
  description: Manage projects that define resource quotas, user access, and infrastructure boundaries for self-service consumption.
  name: Nutanix Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects
    question: Which projects exist in Prism Central?
  - id: getProject
    intent: Get a project
    question: What is the status of one project?
  phrasing_ops: 2
  slug: nutanix-projects-api
- baseURL: https://{{prism-central-ip}}:9440/api/nutanix/v3
  baseurl_source: declared
  description: Manage protection domains that define groups of VMs and volume groups for data protection and disaster recovery.
  name: Nutanix Protection Domains API
  phrasing_intents:
  - id: listProtectionDomains
    intent: List protection domains
    question: Which protection domains exist on my cluster for data protection?
  - id: createProtectionDomain
    intent: Create a protection domain
    question: How do I group entities for data protection and replication?
  phrasing_ops: 2
  slug: nutanix-protection-domains-api
- baseURL: https://{{prism-central-ip}}:9440/api/nutanix/v3
  baseurl_source: declared
  description: Manage VM snapshots for point-in-time recovery of virtual machines.
  name: Nutanix Snapshots API
  phrasing_intents:
  - id: listSnapshots
    intent: List all VM snapshots in the cluster
    question: Which VM snapshots exist across my cluster?
  phrasing_ops: 1
  slug: nutanix-snapshots-api
- baseURL: https://{{prism-central-ip}}:9440/api/nutanix/v3
  baseurl_source: declared
  description: Manage storage containers that provide logical storage partitions within the Nutanix distributed storage fabric.
  name: Nutanix Storage Containers API
  phrasing_intents:
  - id: listStorageContainers
    intent: List storage containers
    question: Which storage containers exist in my cluster?
  - id: createStorageContainer
    intent: Create a storage container
    question: How do I create a storage container for my VMs?
  - id: getStorageContainer
    intent: Get a storage container
    question: What are the settings of one storage container?
  - id: updateStorageContainer
    intent: Update a storage container
    question: How do I change the replication factor of an existing container?
  - id: deleteStorageContainer
    intent: Delete a storage container
    question: How do I delete a storage container I no longer use?
  phrasing_ops: 5
  slug: nutanix-storage-containers-api
- baseURL: https://{{prism-central-ip}}:9440/api/nutanix/v3
  baseurl_source: declared
  description: Manage storage pools which represent groups of physical disks used for storing data across the cluster.
  name: Nutanix Storage Pools API
  phrasing_intents:
  - id: listStoragePools
    intent: List storage pools
    question: Which storage pools exist in my cluster?
  - id: getStoragePool
    intent: Get a storage pool
    question: How do I see the details of one storage pool?
  phrasing_ops: 2
  slug: nutanix-storage-pools-api
- baseURL: https://{{prism-central-ip}}:9440/api/nutanix/v3
  baseurl_source: declared
  description: Manage AHV network subnets including VLAN and overlay network configurations.
  name: Nutanix Subnets API
  phrasing_intents:
  - id: listSubnets
    intent: List subnets
    question: Which subnets exist in my Prism Central environment?
  - id: createSubnet
    intent: Create an AHV subnet
    question: How do I create a new subnet for my AHV clusters?
  - id: getSubnet
    intent: Get a subnet
    question: What is the configuration and status of one subnet?
  - id: updateSubnet
    intent: Update a subnet
    question: How do I change an existing subnet's configuration?
  - id: deleteSubnet
    intent: Delete a subnet
    question: How do I delete a subnet I no longer need?
  phrasing_ops: 5
  slug: nutanix-subnets-api
- baseURL: https://{{prism-central-ip}}:9440/api/nutanix/v3
  baseurl_source: declared
  description: Manage virtual disks including disk statistics and configuration within the cluster.
  name: Nutanix Virtual Disks API
  phrasing_intents:
  - id: listVirtualDisks
    intent: List virtual disks in the cluster
    question: Which virtual disks exist on my Nutanix cluster?
  phrasing_ops: 1
  slug: nutanix-virtual-disks-api
- baseURL: https://{{prism-central-ip}}:9440/api/nutanix/v3
  baseurl_source: declared
  description: Manage webhook listeners that receive event notifications from the Nutanix platform.
  name: Nutanix Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List registered webhook listeners
    question: Which webhook listeners are registered on my Prism Central?
  - id: createWebhook
    intent: Register a webhook listener
    question: How do I get event notifications sent to my own URL?
  - id: getWebhook
    intent: Get a webhook listener's configuration
    question: What URL and event types does a particular webhook listener use?
  - id: updateWebhook
    intent: Update a webhook listener
    question: Can I change the URL or event types of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook listener
    question: How do I stop a webhook from receiving notifications?
  phrasing_ops: 5
  slug: nutanix-webhooks-api
- baseURL: https://{{prism-central-ip}}:9440/api
  baseurl_source: declared
  description: Manage virtual machines including creation, update, deletion, and power state operations through the intent-based API model.
  name: Nutanix V Ms API
  phrasing_intents:
  - id: listVms
    intent: List VMs with filtering and sorting
    question: How do I list all VMs on my cluster with their current state?
  - id: createVm
    intent: Create a virtual machine
    question: How do I create a new VM from a spec?
  - id: getVms
    intent: List virtual machines on the local cluster
    question: Which VMs are currently running on my local Prism Element cluster?
  - id: getVm
    intent: Get a VM's current state and spec
    question: What is the current state of a VM by its UUID?
  - id: updateVm
    intent: Update a VM's spec
    question: How do I change a VM's configuration?
  - id: deleteVm
    intent: Delete a VM
    question: How do I delete a VM I no longer need?
  - id: getVmsById
    intent: Get details of one virtual machine by ID
    question: How do I look up the details of a single VM using its ID?
  - id: setVmPowerState
    intent: Power a VM on or off
    question: How do I power on a VM?
  phrasing_ops: 8
  slug: nutanix-vms-api
artifact_total: 100
collections:
- collection_type: postman
  name: Nutanix Prism Central API v3 Alerts API
  slug: postman-nutanix-alerts-api
- collection_type: postman
  name: Nutanix Prism Central API v3 Alerts Categories API
  slug: postman-nutanix-categories-api
- collection_type: postman
  name: Nutanix Prism Central API v3 Alerts Clusters API
  slug: postman-nutanix-clusters-api
- collection_type: postman
  name: Nutanix Prism Central API v3 Alerts Hosts API
  slug: postman-nutanix-hosts-api
- collection_type: postman
  name: Nutanix Prism Central API v3 Alerts Images API
  slug: postman-nutanix-images-api
- collection_type: postman
  name: Nutanix Prism Central API v3 Alerts Network Security Rules API
  slug: postman-nutanix-network-security-rules-api
- collection_type: postman
  name: Nutanix Prism Central API v3 Alerts Projects API
  slug: postman-nutanix-projects-api
- collection_type: postman
  name: Nutanix Prism Central API v3 Alerts Protection Domains API
  slug: postman-nutanix-protection-domains-api
- collection_type: postman
  name: Nutanix Prism Central API v3 Alerts Snapshots API
  slug: postman-nutanix-snapshots-api
- collection_type: postman
  name: Nutanix Prism Central API v3 Alerts Storage Containers API
  slug: postman-nutanix-storage-containers-api
- collection_type: postman
  name: Nutanix Prism Central API v3 Alerts Storage Pools API
  slug: postman-nutanix-storage-pools-api
- collection_type: postman
  name: Nutanix Prism Central API v3 Alerts Subnets API
  slug: postman-nutanix-subnets-api
- collection_type: postman
  name: Nutanix Prism Central API v3 Alerts Virtual Disks API
  slug: postman-nutanix-virtual-disks-api
- collection_type: postman
  name: Nutanix Prism Central API v3 Alerts VMs API
  slug: postman-nutanix-vms-api
- collection_type: postman
  name: Nutanix Prism Central API v3 Alerts Webhooks API
  slug: postman-nutanix-webhooks-api
- collection_type: open
  name: Nutanix Prism Central API v3 Alerts API
  slug: open-nutanix-alerts-api
- collection_type: open
  name: Nutanix Prism Central API v3 Alerts Categories API
  slug: open-nutanix-categories-api
- collection_type: open
  name: Nutanix Prism Central API v3 Alerts Clusters API
  slug: open-nutanix-clusters-api
- collection_type: open
  name: Nutanix Prism Central API v3 Alerts Hosts API
  slug: open-nutanix-hosts-api
- collection_type: open
  name: Nutanix Prism Central API v3 Alerts Images API
  slug: open-nutanix-images-api
- collection_type: open
  name: Nutanix Prism Central API v3 Alerts Network Security Rules API
  slug: open-nutanix-network-security-rules-api
- collection_type: open
  name: Nutanix Prism Central API v3
  slug: open-nutanix-prism-central-v3
- collection_type: open
  name: Nutanix Prism Element API v2
  slug: open-nutanix-prism-element-v2
- collection_type: open
  name: Nutanix Prism Central API v3 Alerts Projects API
  slug: open-nutanix-projects-api
- collection_type: open
  name: Nutanix Prism Central API v3 Alerts Protection Domains API
  slug: open-nutanix-protection-domains-api
- collection_type: open
  name: Nutanix Prism Central API v3 Alerts Snapshots API
  slug: open-nutanix-snapshots-api
- collection_type: open
  name: Nutanix Prism Central API v3 Alerts Storage Containers API
  slug: open-nutanix-storage-containers-api
- collection_type: open
  name: Nutanix Prism Central API v3 Alerts Storage Pools API
  slug: open-nutanix-storage-pools-api
- collection_type: open
  name: Nutanix Prism Central API v3 Alerts Subnets API
  slug: open-nutanix-subnets-api
- collection_type: open
  name: Nutanix Prism Central API v3 Alerts Virtual Disks API
  slug: open-nutanix-virtual-disks-api
- collection_type: open
  name: Nutanix Prism Central API v3 Alerts VMs API
  slug: open-nutanix-vms-api
- collection_type: open
  name: Nutanix Prism Central API v3 Alerts Webhooks API
  slug: open-nutanix-webhooks-api
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nutanix.com/trust/privacy
- group: commercial
  href: https://artifacts.apis.io/nutanix/finops/nutanix-finops.yml
  title: ''
  type: FinOps
  url: finops/nutanix-finops.yml
- group: design
  href: https://artifacts.apis.io/nutanix/rules/nutanix-rules.yml
  title: ''
  type: Spectral
  url: rules/nutanix-rules.yml
- group: design
  href: https://artifacts.apis.io/nutanix/rules/nutanix-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/nutanix-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/nutanix/json-ld/nutanix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nutanix-context.jsonld
- group: design
  href: https://artifacts.apis.io/nutanix/vocabulary/nutanix-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nutanix-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nutanix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nutanix/data-model/nutanix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nutanix-data-model.yml
- group: design
  href: https://artifacts.apis.io/nutanix/errors/nutanix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nutanix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nutanix/conformance/nutanix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nutanix-conformance.yml
- group: auth
  href: https://artifacts.apis.io/nutanix/well-known/nutanix-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nutanix-status-security.txt
- group: agent
  href: https://artifacts.apis.io/nutanix/well-known/nutanix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nutanix-well-known.yml
- group: other
  href: https://artifacts.apis.io/nutanix/hosts/nutanix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nutanix-hosts.yml
- group: other
  href: https://artifacts.apis.io/nutanix/vendors/nutanix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nutanix-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.nutanix.com/trust
- group: auth
  title: ''
  type: Security
  url: https://www.nutanix.com/products/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.nutanix.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.nutanix.com/company/leadership
- group: operate
  href: https://artifacts.apis.io/nutanix/rate-limits/nutanix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nutanix-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nutanix.com/products/nutanix-cloud-clusters/pricing
- group: commercial
  href: https://artifacts.apis.io/nutanix/plans/nutanix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nutanix-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/nutanix/capabilities/nutanix-capability-edges.yml
  title: Nutanix Business Capability Map
  type: CapabilityMap
  url: capabilities/nutanix-capability-edges.yml
- group: agent
  title: Nutanix MCP Server
  type: MCPServer
  url: https://github.com/nutanix/ntnx-api-mcp-server
- group: docs
  title: Nutanix MCP Server Documentation
  type: MCPDocumentation
  url: https://github.com/nutanix/ntnx-api-mcp-server/blob/main/docs/quickstart.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/nutanix/overview
- group: agent
  href: https://artifacts.apis.io/nutanix/agentic-access/nutanix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nutanix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nutanix/security/nutanix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nutanix-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nutanix/authentication/nutanix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nutanix-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nutanix
- group: company
  title: ''
  type: Website
  url: https://www.nutanix.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.nutanix.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.nutanix.dev/nutanix-api-user-guide/
- group: docs
  title: ''
  type: Reference
  url: https://www.nutanix.dev/api_references/
- group: build
  title: ''
  type: CodeExamples
  url: https://www.nutanix.dev/code_samples/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.nutanix.dev/api-versions/
- group: company
  title: ''
  type: Blog
  url: https://www.nutanix.dev/blog/
- group: operate
  title: ''
  type: Community
  url: https://next.nutanix.com/
- group: operate
  title: ''
  type: Support
  url: https://www.nutanix.com/support-services/product-support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nutanix.com/
- group: start
  title: ''
  type: Login
  url: https://my.nutanix.com/
- group: start
  title: ''
  type: Signup
  url: https://my.nutanix.com/page/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nutanix
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.nutanix.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nutanix.com/legal/terms-of-use
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.nutanix.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/nutanix/terms/nutanix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nutanix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nutanix/privacy/nutanix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nutanix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nutanix/compliance/nutanix-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nutanix-compliance.yml
- group: other
  href: https://artifacts.apis.io/nutanix/eligibility/nutanix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nutanix-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nutanix/ai-preferences/nutanix-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nutanix-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nutanix/data-license/nutanix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nutanix-data-license.yml
created: '2025-03-14'
description: Nutanix is a hyper-converged infrastructure solution that integrates compute, virtualization, storage, networking, and security to power enterprise applications. Nutanix provides public APIs for managing and automating infrastructure including Prism Central, Prism Element, Karbon Kubernetes, Nutanix Database Service (NDB), Cloud Clusters (NC2), NCM Self-Service, and the GA v4 API platform.
finops:
- has_sources: true
  method: derived
  name: Nutanix Finops
  primary_unit: hour per node
  service_category: ''
  slug: nutanix-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nutanix.png
json_schemas:
- name: ClusterIntentResponse
  property_count: 3
  slug: nutanix-cluster-intent-response
- name: ClusterListResponse
  property_count: 3
  slug: nutanix-cluster-list-response
- name: Cluster
  property_count: 7
  slug: nutanix-cluster
- name: ClusterIntentResponse
  property_count: 3
  slug: nutanix-clusterintentresponse
- name: ClusterListResponse
  property_count: 3
  slug: nutanix-clusterlistresponse
- name: EntityMetadata
  property_count: 6
  slug: nutanix-entitymetadata
- name: Host
  property_count: 11
  slug: nutanix-host
- name: ImageIntentInput
  property_count: 2
  slug: nutanix-image-intent-input
- name: ImageListResponse
  property_count: 3
  slug: nutanix-image-list-response
- name: ImageIntentInput
  property_count: 2
  slug: nutanix-imageintentinput
- name: ImageListResponse
  property_count: 3
  slug: nutanix-imagelistresponse
- name: ListMetadata
  property_count: 6
  slug: nutanix-list-metadata
- name: ListMetadata
  property_count: 6
  slug: nutanix-listmetadata
- name: PaginationMetadata
  property_count: 5
  slug: nutanix-pagination-metadata
- name: PaginationMetadata
  property_count: 5
  slug: nutanix-paginationmetadata
- name: Reference
  property_count: 3
  slug: nutanix-reference
- name: StorageContainerInput
  property_count: 5
  slug: nutanix-storage-container-input
- name: StorageContainer
  property_count: 8
  slug: nutanix-storage-container
- name: StorageContainer
  property_count: 8
  slug: nutanix-storagecontainer
- name: StorageContainerInput
  property_count: 5
  slug: nutanix-storagecontainerinput
- name: SubnetIntentInput
  property_count: 2
  slug: nutanix-subnet-intent-input
- name: SubnetListResponse
  property_count: 3
  slug: nutanix-subnet-list-response
- name: SubnetIntentInput
  property_count: 2
  slug: nutanix-subnetintentinput
- name: SubnetListResponse
  property_count: 3
  slug: nutanix-subnetlistresponse
- name: VmIntentInput
  property_count: 2
  slug: nutanix-vm-intent-input
- name: VmIntentResponse
  property_count: 3
  slug: nutanix-vm-intent-response
- name: VmListResponse
  property_count: 3
  slug: nutanix-vm-list-response
- name: VmIntentInput
  property_count: 2
  slug: nutanix-vmintentinput
- name: VmIntentResponse
  property_count: 3
  slug: nutanix-vmintentresponse
- name: VmListResponse
  property_count: 3
  slug: nutanix-vmlistresponse
- name: VmSpec
  property_count: 4
  slug: nutanix-vmspec
json_structures:
- name: Nutanix Structure
  property_count: 0
  slug: nutanix-structure
jsonld:
- class_count: 18
  name: Nutanix Context
  property_count: 46
  slug: nutanix-context
layout: provider
mcp_servers:
- description: ''
  name: Nutanix MCP Server
  slug: nutanix-mcp-server
modified: '2026-08-15'
name: Nutanix
nav: Providers
network: true
overview: 'Nutanix publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Alerts API, Categories API, Clusters API, and 18 more. Tagged areas include Cloud Management, Hyperconverged, Infrastructure, Virtualization, and Kubernetes.


  The Nutanix catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Nutanix''s developer surface includes pricing, authentication, documentation, getting-started guide, code examples, changelog, engineering blog, and 44 more developer resources.'
plans:
- name: Nutanix Plans Pricing
  plan_count: 19
  slug: nutanix-plans-pricing
- name: Nutanix Price Estimates
  plan_count: 0
  slug: nutanix-price-estimates
random_paper: 15
rate_limits:
- limit_count: 4
  name: Nutanix Rate Limits
  slug: nutanix-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Nutanix — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: nutanix-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Nutanix API Rules
  rule_count: 16
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 0
  slug: nutanix-rules
score:
  band: exemplar
  composite: 72.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 68.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.65
  coverage:
    artifact_dirs: 45
    catalog_earned: 88.0
    catalog_earned_first_party: 24.0
    catalog_gap: 27.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 71.1
    developer_ergonomics: 56.4
    discoverability: 78.6
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 72.6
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
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/nutanix/nutanix-2026-06-20T190530.png
security:
- kind: authentication
  name: Nutanix Authentication
  slug: nutanix-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nutanix Domain Security
  slug: nutanix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: nutanix-create-vm-and-power-on
  slug: nutanix-create-vm-and-power-on
  url: https://artifacts.apis.io/nutanix/skills/nutanix-create-vm-and-power-on.md
- name: nutanix-create-webhook
  slug: nutanix-create-webhook
  url: https://artifacts.apis.io/nutanix/skills/nutanix-create-webhook.md
- name: nutanix-images-manage
  slug: nutanix-images-manage
  url: https://artifacts.apis.io/nutanix/skills/nutanix-images-manage.md
- name: nutanix-projects-fetch-details
  slug: nutanix-projects-fetch-details
  url: https://artifacts.apis.io/nutanix/skills/nutanix-projects-fetch-details.md
slug: nutanix
tags:
- Cloud Management
- Hyperconverged
- Infrastructure
- Virtualization
- Kubernetes
- Database
- Data Center
website: https://www.nutanix.com
---
