---
access_model:
  confidence: medium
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
  trial: false
  try_now: true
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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 81
  human_in_the_loop: 4
  name: Ubicloud Agentic Access
  operation_count: 132
  slug: ubicloud-agentic-access
  summary_line: 132 operations · 81 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.ubicloud.com
  baseurl_source: declared
  description: Audit Log Operations
  name: Ubicloud Audit Log API
  phrasing_intents:
  - id: searchProjectAuditLog
    intent: Search a project's audit log
    question: Who changed what in my project recently?
  phrasing_ops: 1
  slug: ubicloud-audit-log-api
- baseURL: https://api.ubicloud.com
  baseurl_source: declared
  description: Firewall Operations
  name: Ubicloud Firewall API
  phrasing_intents:
  - id: getFirewall
    intent: List firewalls in a project
    question: Which firewalls exist in my project?
  - id: getLocationFirewall
    intent: List firewalls in one region
    question: What firewalls are in a single region of my project?
  - id: deleteLocationFirewall
    intent: Delete a firewall
    question: How do I delete a firewall I no longer need?
  - id: getLocationFirewallDetails
    intent: Get a firewall's details
    question: What are the rules and status of a specific firewall?
  - id: createLocationFirewall
    intent: Create a firewall in a region
    question: How do I create a new firewall in a specific region?
  - id: updateFirewall
    intent: Update a firewall's description
    question: How do I change a firewall's description?
  - id: actionLocationFirewallAttachSubnet
    intent: Attach a subnet to a firewall
    question: How do I attach a private subnet to a firewall?
  - id: actionLocationFirewallDetachSubnet
    intent: Detach a subnet from a firewall
    question: How do I detach a subnet from a firewall?
  phrasing_ops: 9
  slug: ubicloud-firewall-api
- baseURL: https://api.ubicloud.com
  baseurl_source: declared
  description: Firewall Rule Operations
  name: Ubicloud Firewall Rule API
  phrasing_intents:
  - id: createLocationFirewallRule
    intent: Allow a CIDR into a firewall
    question: How do I allow a private subnet into a firewall?
  - id: deleteLocationFirewallFirewallRule
    intent: Remove a firewall rule
    question: How do I drop a rule from a firewall?
  - id: getLocationFirewallFirewallRuleDetails
    intent: Get a firewall rule's details
    question: What CIDR and ports does a firewall rule allow?
  - id: modifyFirewallRule
    intent: Change a firewall rule
    question: Can I change the CIDR or ports on an existing firewall rule?
  - id: deleteLocationPostgresFirewallRule
    intent: Remove a PostgreSQL firewall rule
    question: How do I open the database to new IPs by deleting a PostgreSQL firewall rule?
  phrasing_ops: 5
  slug: ubicloud-firewall-rule-api
- baseURL: https://api.ubicloud.com
  baseurl_source: declared
  description: GitHub Operations
  name: Ubicloud GitHub API
  phrasing_intents:
  - id: getGithubInstallations
    intent: List GitHub installations for a project
    question: Which GitHub installations are connected to my project?
  - id: getGithubInstallation
    intent: Get a GitHub installation
    question: What are the details of one GitHub installation in my project?
  - id: getGithubInstallationRepositories
    intent: List repositories of a GitHub installation
    question: Which repositories does a GitHub installation have access to?
  - id: getGithubRepository
    intent: Get a GitHub repository
    question: What are the details of one GitHub repository in a project?
  - id: getGithubCacheEntries
    intent: List cache entries of a GitHub repository
    question: What cache entries exist for a GitHub repository?
  - id: deleteAllGithubCacheEntries
    intent: Clear all cache entries of a GitHub repository
    question: How do I clear every cached entry from a GitHub repository?
  - id: getGithubCacheEntry
    intent: Get a GitHub cache entry
    question: What are the details of one cached entry in a GitHub repository?
  - id: deleteGithubCacheEntry
    intent: Delete a GitHub cache entry
    question: How do I remove one cached entry from a GitHub repository?
  phrasing_ops: 8
  slug: ubicloud-github-api
- baseURL: https://api.ubicloud.com
  baseurl_source: declared
  description: Inference API Key Operations
  name: Ubicloud Inference Api Key API
  phrasing_intents:
  - id: getInferenceApiKeys
    intent: List inference API keys
    question: Which inference API keys exist in my project?
  - id: createInferenceApiKey
    intent: Create an inference API key
    question: How do I generate a new API key for model inference?
  - id: getInferenceApiKey
    intent: Get an inference API key
    question: What are the details of one inference API key?
  - id: deleteInferenceApiKey
    intent: Delete an inference API key
    question: How do I revoke an inference API key?
  phrasing_ops: 4
  slug: ubicloud-inference-api-key-api
- baseURL: https://api.ubicloud.com
  baseurl_source: declared
  description: Inference Endpoint Operations
  name: Ubicloud Inference Endpoint API
  phrasing_intents:
  - id: listInferenceEndpoints
    intent: List inference endpoints in a project
    question: Which inference endpoints are deployed in my project?
  phrasing_ops: 1
  slug: ubicloud-inference-endpoint-api
- baseURL: https://api.ubicloud.com
  baseurl_source: declared
  description: Kubernetes Cluster Operations
  name: Ubicloud Kubernetes Cluster API
  phrasing_intents:
  - id: listProjectKubernetesClusters
    intent: List Kubernetes clusters in a project
    question: Which Kubernetes clusters exist across my whole project?
  - id: listLocationKubernetesClusters
    intent: List Kubernetes clusters in a region
    question: What Kubernetes clusters are running in a particular region?
  - id: deleteKubernetesCluster
    intent: Delete a Kubernetes cluster
    question: How do I tear down a Kubernetes cluster I no longer need?
  - id: getKubernetesClusterDetails
    intent: Get a Kubernetes cluster's details
    question: What version and status is my Kubernetes cluster running?
  - id: createKubernetesCluster
    intent: Create a Kubernetes cluster
    question: How do I spin up a new managed Kubernetes cluster?
  - id: getKubernetesKubeconfigFile
    intent: Download a cluster's kubeconfig
    question: How do I get the kubeconfig file to connect kubectl to my cluster?
  - id: getKubernetesClusterMetrics
    intent: Get metrics for a Kubernetes cluster
    question: What CPU and memory usage is my Kubernetes cluster showing?
  - id: retireKubernetesNode
    intent: Retire a worker node from a cluster
    question: How do I safely retire a worker node from a Kubernetes cluster?
  phrasing_ops: 15
  slug: ubicloud-kubernetes-cluster-api
- baseURL: https://api.ubicloud.com
  baseurl_source: declared
  description: Load Balancer Operations
  name: Ubicloud Load Balancer API
  phrasing_intents:
  - id: listLoadBalancers
    intent: List load balancers in a project
    question: Which load balancers exist in my project?
  - id: listLocationLoadBalancers
    intent: List load balancers in a region
    question: What load balancers are running in a particular region?
  - id: deleteLoadBalancer
    intent: Delete a load balancer
    question: How do I remove a load balancer I no longer need?
  - id: getLoadBalancerDetails
    intent: Get a load balancer's details
    question: What algorithm and ports does a load balancer use?
  - id: patchLocationLoadBalancer
    intent: Update a load balancer's settings
    question: Can I change the algorithm or ports of an existing load balancer?
  - id: createLocationLoadBalancer
    intent: Create a load balancer in a region
    question: How do I create a load balancer that listens on a specific port?
  - id: attachVmLocationLoadBalancer
    intent: Attach a VM to a load balancer
    question: How do I add a virtual machine to a load balancer?
  - id: detachVmLocationLoadBalancer
    intent: Detach a VM from a load balancer
    question: How do I take a virtual machine out of a load balancer?
  phrasing_ops: 10
  slug: ubicloud-load-balancer-api
- baseURL: https://api.ubicloud.com
  baseurl_source: declared
  description: Machine Image Operations
  name: Ubicloud Machine Image API
  phrasing_intents:
  - id: listLocationMachineImages
    intent: List machine images in a region
    question: Which machine images are available in a given region?
  - id: createMachineImage
    intent: Create a machine image from a stopped VM
    question: How do I capture a stopped VM as a new machine image?
  - id: deleteMachineImage
    intent: Delete a machine image
    question: Can I delete a machine image I no longer need?
  - id: getMachineImage
    intent: Get a machine image
    question: What are the details of one machine image?
  - id: updateMachineImage
    intent: Set a machine image version as latest
    question: How do I mark a particular version of a machine image as latest?
  - id: renameMachineImage
    intent: Rename a machine image
    question: Can I change the name of a machine image?
  - id: listMachineImageVersions
    intent: List versions of a machine image
    question: What versions exist for a machine image?
  - id: createMachineImageVersion
    intent: Add a version to a machine image from a VM
    question: How do I add a new version to an existing machine image?
  phrasing_ops: 10
  slug: ubicloud-machine-image-api
- baseURL: https://api.ubicloud.com
  baseurl_source: declared
  description: Postgres Database Operations
  name: Ubicloud Postgres Database API
  phrasing_intents:
  - id: listLocationPostgresDatabases
    intent: List PostgreSQL databases in a region
    question: Which PostgreSQL databases exist in a given region of my project?
  - id: deletePostgresDatabase
    intent: Delete a PostgreSQL database
    question: How do I delete a PostgreSQL database I no longer need?
  - id: getPostgresDatabaseDetails
    intent: Get a PostgreSQL database's details
    question: What are the details of one PostgreSQL database in my project?
  - id: createPostgresDatabase
    intent: Create a PostgreSQL database
    question: How do I spin up a new PostgreSQL database in a region?
  - id: patchPostgresDatabase
    intent: Resize or retag a PostgreSQL database
    question: Can I resize the VM or storage of an existing PostgreSQL database?
  - id: listPostgresDatabaseBackups
    intent: List backups of a PostgreSQL database
    question: What backups exist for my PostgreSQL database?
  - id: createPostgresDatabaseBackupCredentials
    intent: Get credentials to download a database backup
    question: How do I download a PostgreSQL database backup directly?
  - id: getPostgresCACertificatesByName
    intent: Download a PostgreSQL database's CA certificates
    question: Where do I get the CA certificate to connect to my PostgreSQL database?
  phrasing_ops: 30
  slug: ubicloud-postgres-database-api
- baseURL: https://api.ubicloud.com
  baseurl_source: declared
  description: Postgres Firewall Rule Operations
  name: Ubicloud Postgres Firewall Rule API
  phrasing_intents:
  - id: listLocationPostgresFirewallRules
    intent: List a PostgreSQL database's firewall rules
    question: Which IP ranges are allowed to connect to my PostgreSQL database?
  - id: createLocationPostgresFirewallRule
    intent: Add an IP range to a PostgreSQL firewall
    question: How do I let a new office IP range connect to my Postgres database?
  - id: patchLocationPostgresFirewallRule
    intent: Update a PostgreSQL firewall rule
    question: Can I change the IP range on an existing Postgres firewall rule?
  phrasing_ops: 3
  slug: ubicloud-postgres-firewall-rule-api
- baseURL: https://api.ubicloud.com
  baseurl_source: declared
  description: Postgres Log Destination
  name: Ubicloud Postgres Log Destination API
  phrasing_intents:
  - id: createLocationPostgresLogDestination
    intent: Send PostgreSQL logs to an endpoint
    question: How do I ship my PostgreSQL logs to a syslog server?
  - id: deleteLocationPostgresLogDestination
    intent: Delete a PostgreSQL log destination
    question: How do I stop sending PostgreSQL logs to a destination?
  phrasing_ops: 2
  slug: ubicloud-postgres-log-destination-api
- baseURL: https://api.ubicloud.com
  baseurl_source: declared
  description: Postgres Metric Destination
  name: Ubicloud Postgres Metric Destination API
  phrasing_intents:
  - id: createLocationPostgresMetricDestination
    intent: Send Prometheus metrics to a PostgreSQL database
    question: How do I send Prometheus metrics from a database to a remote URL?
  - id: deleteLocationPostgresMetricDestination
    intent: Delete a PostgreSQL metric destination
    question: How do I stop a database from sending metrics to a destination?
  phrasing_ops: 2
  slug: ubicloud-postgres-metric-destination-api
- baseURL: https://api.ubicloud.com
  baseurl_source: declared
  description: Private Location Operations
  name: Ubicloud Private Location API
  phrasing_intents:
  - id: getPrivateLocations
    intent: List private locations in a project
    question: Which private locations are configured in my project?
  - id: createPrivateLocation
    intent: Create a private location
    question: How do I add a private location to my project?
  - id: deletePrivateLocation
    intent: Delete a private location
    question: How do I remove a private location from my project?
  - id: getPrivateLocationDetails
    intent: Get a private location's details
    question: What provider location and credentials does a private location use?
  - id: updatePrivateLocation
    intent: Rename a private location
    question: Can I rename an existing private location?
  phrasing_ops: 5
  slug: ubicloud-private-location-api
- baseURL: https://api.ubicloud.com
  baseurl_source: declared
  description: Private Subnet Operations
  name: Ubicloud Private Subnet API
  phrasing_intents:
  - id: listLocationPrivateSubnets
    intent: List private subnets in a region
    question: Which private subnets exist in a given region of my project?
  - id: deletePrivateSubnet
    intent: Delete a private subnet
    question: How do I delete a private subnet?
  - id: getPrivateSubnetDetails
    intent: Get a private subnet's details
    question: What are the details of one private subnet?
  - id: createPrivateSubnet
    intent: Create a private subnet
    question: How do I create a new private subnet in a region?
  - id: connectPrivateSubnet
    intent: Connect a private subnet to another
    question: How do I connect a private subnet to another private subnet?
  - id: disconnectPrivateSubnet
    intent: Disconnect a private subnet from another
    question: How do I disconnect a private subnet from another private subnet?
  - id: renamePrivateSubnet
    intent: Rename a private subnet
    question: How do I rename a private subnet?
  - id: listPSs
    intent: List all private subnets across the project
    question: What private subnets exist across my whole project?
  phrasing_ops: 8
  slug: ubicloud-private-subnet-api
- baseURL: https://api.ubicloud.com
  baseurl_source: declared
  description: Project Operations
  name: Ubicloud Project API
  phrasing_intents:
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project?
  - id: getProject
    intent: Get a project
    question: What are the details of a project?
  - id: getObjectInfo
    intent: Get an object's type, location and name
    question: What type and location is a given object in a project?
  phrasing_ops: 3
  slug: ubicloud-project-api
- baseURL: https://api.ubicloud.com
  baseurl_source: declared
  description: SSH Public Key Operations
  name: Ubicloud SSH Public Key API
  phrasing_intents:
  - id: getSshPublicKeys
    intent: List SSH public keys in a project
    question: Which SSH public keys are registered in my project?
  - id: registerSshPublicKey
    intent: Register an SSH public key
    question: How do I add a public SSH key to a project?
  - id: getSshPublicKey
    intent: Get an SSH public key
    question: What is the fingerprint of a registered SSH key?
  - id: updateSshPublicKey
    intent: Update an SSH public key
    question: Can I rename an existing SSH public key?
  - id: deleteSshPublicKey
    intent: Delete an SSH public key
    question: How do I remove an SSH public key from a project?
  phrasing_ops: 5
  slug: ubicloud-ssh-public-key-api
- baseURL: https://api.ubicloud.com
  baseurl_source: declared
  description: Virtual Machine Operations
  name: Ubicloud Virtual Machine API
  phrasing_intents:
  - id: listLocationVMs
    intent: List VMs in a region
    question: Which virtual machines are running in a particular region of my project?
  - id: deleteVM
    intent: Delete a virtual machine
    question: How do I delete a VM I no longer need?
  - id: getVMDetails
    intent: Get a VM's details
    question: What size, storage and GPU does a specific VM have?
  - id: createVM
    intent: Create a virtual machine
    question: How do I spin up a new VM in a region with a boot image and SSH key?
  - id: renameVM
    intent: Rename a virtual machine
    question: How do I rename a VM to a new name?
  - id: restartVM
    intent: Restart a virtual machine
    question: How do I reboot a VM that's hung?
  - id: getVMSerialLog
    intent: Get a VM's serial console log
    question: How do I read the boot console log of a VM?
  - id: setVMMaintenanceWindow
    intent: Set a VM's maintenance window
    question: How do I schedule maintenance for a VM?
  phrasing_ops: 11
  slug: ubicloud-virtual-machine-api
artifact_total: 38
common:
- group: other
  href: https://artifacts.apis.io/ubicloud/capabilities/ubicloud-capability-edges.yml
  title: Ubicloud Business Capability Map
  type: CapabilityMap
  url: capabilities/ubicloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ubicloud/agentic-access/ubicloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ubicloud-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ubicloud/plans/ubicloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ubicloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ubicloud/rules/ubicloud-ubicloud-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ubicloud-ubicloud-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ubicloud/rules/ubicloud-rules.yml
  title: ''
  type: Spectral
  url: rules/ubicloud-rules.yml
- group: design
  href: https://artifacts.apis.io/ubicloud/json-ld/ubicloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ubicloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/ubicloud/vocabulary/ubicloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ubicloud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ubicloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ubicloud/data-model/ubicloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ubicloud-data-model.yml
- group: build
  href: https://artifacts.apis.io/ubicloud/cli/ubicloud-cli.yml
  title: ''
  type: CLI
  url: cli/ubicloud-cli.yml
- group: operate
  href: https://artifacts.apis.io/ubicloud/changelog/ubicloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ubicloud-changelog.yml
- group: design
  href: https://artifacts.apis.io/ubicloud/conventions/ubicloud-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ubicloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/ubicloud/conventions/ubicloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ubicloud-conventions.yml
- group: operate
  href: https://artifacts.apis.io/ubicloud/lifecycle/ubicloud-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ubicloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ubicloud/lifecycle/ubicloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ubicloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ubicloud/errors/ubicloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ubicloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ubicloud/conformance/ubicloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ubicloud-conformance.yml
- group: other
  href: https://artifacts.apis.io/ubicloud/overlays/ubicloud-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ubicloud-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ubicloud/hosts/ubicloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ubicloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/ubicloud/vendors/ubicloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ubicloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/ubicloud/packages/ubicloud-packages.yml
  title: ''
  type: SDKs
  url: packages/ubicloud-packages.yml
- group: build
  href: https://artifacts.apis.io/ubicloud/packages/ubicloud-packages.yml
  title: ''
  type: Packages
  url: packages/ubicloud-packages.yml
- group: auth
  href: https://artifacts.apis.io/ubicloud/authentication/ubicloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ubicloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ubicloud/security/ubicloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubicloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ubicloud.com/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/ubicloud/ubicloud/blob/33a6864a3236158c3e5e59dffd35ead66a5bd1d7/openapi/.spectral.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.ubicloud.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://www.ubicloud.com/docs/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ubicloud.com/docs/machine-images/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.ubicloud.com/docs/about/support
- group: company
  title: ''
  type: Blog
  url: https://www.ubicloud.com/blog
- group: other
  title: ''
  type: RSSFeed
  url: https://www.ubicloud.com/rss/rss.xml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.ubicloud.com/docs/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ubicloud
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/ubicloud/ubicloud
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ubicloud.com/docs/about/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.ubicloud.com/create-account
- group: start
  title: ''
  type: Login
  url: https://console.ubicloud.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ubicloud.com/docs/about/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ubicloud.com/docs/about/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ubicloud.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.ubicloud.com
- group: company
  title: ''
  type: About
  url: https://www.ubicloud.com/about-ubicloud
- group: operate
  title: ''
  type: Contact
  url: https://www.ubicloud.com/contact-us
- group: other
  title: ''
  type: X
  url: https://twitter.com/UbicloudHQ
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ubicloud/
- group: commercial
  href: https://artifacts.apis.io/ubicloud/terms/ubicloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ubicloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ubicloud/privacy/ubicloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ubicloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ubicloud/compliance/ubicloud-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ubicloud-compliance.yml
- group: other
  href: https://artifacts.apis.io/ubicloud/eligibility/ubicloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ubicloud-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ubicloud/data-license/ubicloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ubicloud-data-license.yml
created: '2026-10-09'
description: Ubicloud is an open source cloud that can run anywhere, positioned as an open source alternative to AWS. It provides cloud services such as compute (virtual machines), managed PostgreSQL, Kubernetes, GitHub Actions runners and machine images on bare metal providers like Hetzner, Leaseweb and AWS Bare Metal, offered as a managed service at console.ubicloud.com or self-hosted. It publishes an API reference and documentation at ubicloud.com/docs. Founded by Ozgun Erdogan, Umur Cubukcu and Daniel Farina.
finops:
- has_sources: true
  method: derived
  name: Ubicloud Finops
  primary_unit: ''
  service_category: ''
  slug: ubicloud-finops
  template: true
image: https://cdn.prod.website-files.com/64f9d9b4e737e7b37d4e39a4/64fe41a59732cbbaa5762828_Webclip.png
json_schemas:
- name: FirewallRuleUpdate
  property_count: 0
  slug: ubicloud-firewall-rule-update
- name: PostgresCapabilities
  property_count: 2
  slug: ubicloud-postgres-capabilities
- name: PostgresConfig
  property_count: 4
  slug: ubicloud-postgres-config
- name: PostgresPatchConfig
  property_count: 0
  slug: ubicloud-postgres-patch-config
- name: SshPublicKey
  property_count: 3
  slug: ubicloud-ssh-public-key
- name: SshPublicKeyUpdate
  property_count: 0
  slug: ubicloud-ssh-public-key-update
jsonld:
- class_count: 37
  name: Ubicloud Context
  property_count: 111
  slug: ubicloud-context
layout: provider
modified: '2026-10-09'
name: Ubicloud
nav: Providers
network: true
overview: 'Ubicloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Audit Log API, Firewall API, Firewall Rule API, and 15 more. Tagged areas include Company, Cloud Computing, Open Source, Infrastructure-as-a-Service, and PostgreSQL.


  The Ubicloud catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Ubicloud''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 44 more developer resources.'
plans:
- name: Ubicloud Plans Pricing
  plan_count: 13
  slug: ubicloud-plans-pricing
- name: Ubicloud Price Estimates
  plan_count: 0
  slug: ubicloud-price-estimates
random_paper: 15
rate_limits:
- limit_count: 0
  name: Ubicloud Rate Limits
  slug: ubicloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Ubicloud API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: ubicloud-rules
- authorship: provider
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Ubicloud — ubicloud rules
  rule_count: 4
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 0
  slug: ubicloud-ubicloud-spectral-rules
score:
  band: strong
  composite: 62.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.37
  coverage:
    artifact_dirs: 42
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 35.6
    contract_quality: 63.7
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 38.1
  previous_composite: 62.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ubicloud/ubicloud-2026-10-11T131342.png
security:
- kind: authentication
  name: Ubicloud Authentication
  slug: ubicloud-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ubicloud Domain Security
  slug: ubicloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: ubicloud-kubernetes-cluster
  slug: ubicloud-kubernetes-cluster
  url: https://artifacts.apis.io/ubicloud/skills/ubicloud-kubernetes-cluster.md
- name: ubicloud-managed-postgres
  slug: ubicloud-managed-postgres
  url: https://artifacts.apis.io/ubicloud/skills/ubicloud-managed-postgres.md
- name: ubicloud-network-load-balancing
  slug: ubicloud-network-load-balancing
  url: https://artifacts.apis.io/ubicloud/skills/ubicloud-network-load-balancing.md
- name: ubicloud-provision-vm
  slug: ubicloud-provision-vm
  url: https://artifacts.apis.io/ubicloud/skills/ubicloud-provision-vm.md
slug: ubicloud
tags:
- Company
- Cloud Computing
- Open Source
- Infrastructure-as-a-Service
- PostgreSQL
- Kubernetes
- Virtual Machines
- GitHub Actions
website: https://www.ubicloud.com/
---
