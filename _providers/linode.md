---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: half
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 357
  human_in_the_loop: 25
  name: Linode Agentic Access
  operation_count: 727
  slug: linode-agentic-access
  summary_line: 727 operations · 357 acting · 25 human-in-the-loop
api_count: 3
apis:
- description: The Linode CLI is a command-line interface that wraps the Linode API v4, allowing developers and system administrators to manage Akamai Connected Cloud resources directly from the terminal. It support
  name: Linode CLI
  slug: cli
- description: The Linode Python SDK (linode_api4) is the official Python client library for interacting with the Linode API v4. It provides a Pythonic interface for managing all Akamai Connected Cloud resources inc
  name: Linode Python SDK
  slug: python-sdk
- description: The Linode Go SDK (linodego) is the official Go client library for the Linode API v4. It provides idiomatic Go interfaces for managing Akamai Connected Cloud infrastructure programmatically, including
  name: Linode Go SDK
  slug: go-sdk
- description: The Linode Terraform Provider enables infrastructure-as-code management of Akamai Connected Cloud resources using HashiCorp Terraform. It supports provisioning and managing compute instances, Kubernet
  name: Linode Terraform Provider
  slug: terraform-provider
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Manage your account settings, users, billing information, OAuth clients, service transfers, and payment methods.
  name: linode Account API
  phrasing_intents:
  - id: get-account
    intent: Get my account contact and billing details
    question: What is my account's current balance and contact email?
  - id: put-account
    intent: Update my account contact and billing info
    question: How do I change the billing address on my account?
  - id: post-cancel-account
    intent: Permanently delete my account
    question: How do I cancel and permanently delete my Akamai account?
  - id: getAccount
    intent: Get my account info (legacy endpoint)
    question: Is there an older /account endpoint that returns my name, balance and phone?
  - id: updateAccount
    intent: Update my account info (legacy endpoint)
    question: How do I change the company name on my account with the legacy endpoint?
  - id: getUsers
    intent: List users on my account
    question: Who are the users on my account?
  - id: createUser
    intent: Create a user on my account
    question: How do I add a new user to my account?
  - id: getUser
    intent: Get a user on my account
    question: What email and restricted status does a user on my account have?
  phrasing_ops: 15
  slug: linode-account-api
- baseURL: https://api.linode.com/v4
  baseurl_source: declared
  conformant_ops: 2
  description: Manage Managed Database instances including MySQL and PostgreSQL clusters, backups, credentials, and maintenance windows.
  name: linode Databases API
  phrasing_intents:
  - id: getDatabaseInstances
    intent: List managed databases
    question: Which managed databases do I have running?
  - id: getDatabaseEngines
    intent: List managed database engines
    question: What database engines and versions can I use for managed databases?
  - id: getDatabaseTypes
    intent: List managed database node types
    question: What node types and pricing are available for managed databases?
  - id: getDatabaseInstance
    intent: Get a managed database
    question: What are the details of one managed database instance?
  - id: updateDatabaseInstance
    intent: Update a managed database
    question: Can I rename a managed database or change its allow list?
  - id: deleteDatabaseInstance
    intent: Delete a managed database
    question: How do I delete a managed database and its data?
  phrasing_ops: 6
  slug: linode-databases-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Manage DNS domains and their associated resource records including A, AAAA, CNAME, MX, TXT, SRV, CAA, and NS records.
  name: linode Domains API
  phrasing_intents:
  - id: post-domain
    intent: Create a domain in DNS Manager
    question: How do I add a new domain to DNS Manager so it resolves?
  - id: get-domains
    intent: List domains in DNS Manager
    question: Which domains have I registered in Linode DNS Manager?
  - id: post-import-domain
    intent: Import a domain zone from another nameserver
    question: Can I import an entire DNS zone from another nameserver?
  - id: get-domain
    intent: Get a domain's configuration
    question: What are the SOA email and refresh settings of one domain?
  - id: put-domain
    intent: Update a domain's configuration
    question: How do I disable a domain or change its TTL in DNS Manager?
  - id: delete-domain
    intent: Delete a domain from DNS Manager
    question: Which call removes a domain and all its DNS records from DNS Manager?
  - id: post-clone-domain
    intent: Clone a domain and its records
    question: Can I duplicate a domain with all its DNS records into a new domain name?
  - id: getDomains
    intent: List domains (legacy v4beta)
    question: Which domains do I have on my account according to the v4beta API?
  phrasing_ops: 14
  slug: linode-domains-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Manage custom images for deploying Linode instances, including creating images from disks, uploading images, and managing image metadata.
  name: linode Images API
  phrasing_intents:
  - id: post-image
    intent: Create a gold image from a disk
    question: How do I capture a Linode disk into a private gold image?
  - id: get-images
    intent: List public and private images
    question: Which public and private images are available on my account?
  - id: post-upload-image
    intent: Upload a custom disk image
    question: How do I upload my own disk image to a new private image container?
  - id: get-image
    intent: Get an image
    question: What regions does a private image exist in?
  - id: put-image
    intent: Update a private image
    question: Can I rename or relabel a private image?
  - id: delete-image
    intent: Delete a private image
    question: How do I permanently delete a private image?
  - id: post-replicate-image
    intent: Replicate an image to another region
    question: How do I make an existing image available in another compute region?
  - id: getImages
    intent: List images (legacy endpoint)
    question: Which images does the legacy images endpoint list?
  phrasing_ops: 12
  slug: linode-images-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Create and manage Linode compute instances, including configuration profiles, disks, backups, networking, migration, resize, and rebuild operations.
  name: linode Instances API
  phrasing_intents:
  - id: post-linode-instance
    intent: Create a new Linode
    question: How do I spin up a new virtual server?
  - id: get-linode-instances
    intent: List my Linodes
    question: Which Linode servers do I have access to?
  - id: get-linode-instance
    intent: Get a Linode
    question: What are the details of one Linode?
  - id: put-linode-instance
    intent: Rename or relabel a Linode
    question: How do I change a Linode's label?
  - id: delete-linode-instance
    intent: Delete a Linode
    question: How do I permanently remove a Linode?
  - id: post-boot-linode-instance
    intent: Boot a Linode from a config
    question: How do I boot a Linode from a specific configuration profile?
  - id: post-clone-linode-instance
    intent: Clone a Linode
    question: Can I copy all of a Linode's disks and configs to a new server?
  - id: post-migrate-linode-instance
    intent: Migrate a Linode to another data center
    question: How do I move my Linode to a different region?
  phrasing_ops: 32
  slug: linode-linode-instances-api
- baseURL: https://api.linode.com/v4
  baseurl_source: declared
  description: Deploy and manage Kubernetes clusters, node pools, and cluster configurations through the Linode Kubernetes Engine.
  name: linode Kubernetes Engine (LKE) API
  phrasing_intents:
  - id: getLKEClusters
    intent: List Kubernetes clusters
    question: Which Kubernetes clusters do I have on my account?
  - id: createLKECluster
    intent: Create a Kubernetes cluster
    question: How do I spin up a new Kubernetes cluster in a region?
  - id: getLKECluster
    intent: Get an LKE cluster
    question: What are the details of one Kubernetes cluster?
  - id: updateLKECluster
    intent: Update an LKE cluster
    question: Can I upgrade an existing cluster to a newer Kubernetes version?
  - id: deleteLKECluster
    intent: Delete a Kubernetes cluster
    question: How do I tear down a whole Kubernetes cluster and its nodes?
  - id: getLKENodePools
    intent: List node pools of a cluster
    question: Which node pools belong to a Kubernetes cluster?
  - id: createLKENodePool
    intent: Add a node pool to a cluster
    question: How do I add more worker nodes to an existing LKE cluster?
  - id: getLKEClusterKubeconfig
    intent: Get a cluster's kubeconfig
    question: Where do I get the kubeconfig to connect kubectl to my LKE cluster?
  phrasing_ops: 9
  slug: linode-linode-kubernetes-engine-lke-api
- baseURL: https://api.linode.com/v4
  baseurl_source: declared
  description: Manage Longview clients and subscriptions for system-level monitoring and metrics collection on Linode instances.
  name: linode Longview API
  phrasing_intents:
  - id: getLongviewClients
    intent: List Longview clients
    question: Which systems have Longview clients installed on my account?
  - id: createLongviewClient
    intent: Create a Longview client
    question: How do I start monitoring a new system with Longview?
  phrasing_ops: 2
  slug: linode-longview-api
- baseURL: https://api.linode.com/v4
  baseurl_source: declared
  description: Manage Linode Managed services including monitored contacts, credentials, issues, service monitors, and SSH access settings.
  name: linode Managed API
  phrasing_intents:
  - id: getManagedServices
    intent: List managed service monitors
    question: Which managed service monitors are set up on my account?
  - id: createManagedService
    intent: Create a managed service monitor
    question: How do I add a new uptime check for my website?
  - id: getManagedContacts
    intent: List managed contacts
    question: Who is notified when a managed issue happens?
  - id: getManagedIssues
    intent: List recent managed issues
    question: What managed issues has my account had recently?
  phrasing_ops: 4
  slug: linode-managed-api
- baseURL: https://api.linode.com/v4
  baseurl_source: declared
  description: Manage networking resources including IP addresses, IPv6 ranges and pools, firewalls, VLANs, and IP address sharing and assignment.
  name: linode Networking API
  phrasing_intents:
  - id: getIPAddresses
    intent: List IP addresses
    question: Which IPv4 and IPv6 addresses are on my account?
  - id: getIPAddress
    intent: Look up an IP address
    question: What is the status of a particular IP address?
  - id: getFirewalls
    intent: List firewalls
    question: What firewall rules are defined on my account?
  - id: createFirewall
    intent: Create a firewall
    question: How do I block or allow traffic with a new firewall?
  - id: getFirewall
    intent: Get a firewall
    question: What rules and status does one firewall have?
  - id: updateFirewall
    intent: Update a firewall
    question: How do I turn a firewall on or off?
  - id: deleteFirewall
    intent: Delete a firewall
    question: How do I remove a firewall from all devices?
  - id: getVLANs
    intent: List VLANs
    question: Which VLANs exist on my account?
  phrasing_ops: 8
  slug: linode-networking-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Create and manage NodeBalancer load balancers, their configurations, and backend nodes for distributing traffic across Linode instances.
  name: linode NodeBalancers API
  phrasing_intents:
  - id: post-node-balancer
    intent: Create a NodeBalancer
    question: How do I create a load balancer for my servers in a specific region?
  - id: get-node-balancers
    intent: List my NodeBalancers
    question: Which NodeBalancers do I have access to on my account?
  - id: get-node-balancer
    intent: Get a NodeBalancer
    question: What are the hostname and IP address of a particular NodeBalancer?
  - id: put-node-balancer
    intent: Update a NodeBalancer's settings
    question: How do I change the label or connection throttle on an existing NodeBalancer?
  - id: delete-node-balancer
    intent: Delete a NodeBalancer
    question: How do I delete a NodeBalancer I no longer need?
  - id: getNodeBalancers
    intent: List NodeBalancers (legacy)
    question: Which NodeBalancers exist on my account through the legacy endpoint?
  - id: createNodeBalancer
    intent: Create a NodeBalancer (legacy)
    question: How do I create a NodeBalancer with the legacy endpoint?
  - id: getNodeBalancer
    intent: Get a NodeBalancer (legacy)
    question: What does one NodeBalancer look like through the legacy endpoint?
  phrasing_ops: 11
  slug: linode-nodebalancers-api
- baseURL: https://api.linode.com/v4
  baseurl_source: declared
  description: Manage Object Storage buckets, access keys, clusters, and endpoints for S3-compatible object storage.
  name: linode Object Storage API
  phrasing_intents:
  - id: getObjectStorageBuckets
    intent: List Object Storage buckets
    question: Which Object Storage buckets do I have on my account?
  - id: getObjectStorageBucket
    intent: Get an Object Storage bucket
    question: What are the details of one Object Storage bucket?
  - id: deleteObjectStorageBucket
    intent: Delete an Object Storage bucket
    question: How do I delete an empty Object Storage bucket?
  - id: getObjectStorageKeys
    intent: List Object Storage access keys
    question: What Object Storage access keys exist on my account?
  - id: createObjectStorageKey
    intent: Create an Object Storage access key
    question: How do I get a new access key for Object Storage?
  - id: getObjectStorageEndpoints
    intent: List Object Storage endpoints
    question: Which regions can I use for Object Storage?
  phrasing_ops: 6
  slug: linode-object-storage-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Create and manage placement groups for controlling the physical placement of Linode instances within a data center.
  name: linode Placement Groups API
  phrasing_intents:
  - id: post-placement-group
    intent: Create a placement group
    question: How do I create a new placement group for my Linodes?
  - id: get-placement-groups
    intent: List placement groups on my account
    question: Which placement groups exist on my account?
  - id: get-placement-group
    intent: Get details of one placement group
    question: Where can I see the details of one specific placement group?
  - id: put-placement-group
    intent: Rename a placement group
    question: Can I rename an existing placement group?
  - id: delete-placement-group
    intent: Delete a placement group
    question: Can a deleted placement group be recovered?
  - id: post-group-add-linode
    intent: Add Linodes to a placement group
    question: How do I put Linodes into an existing placement group?
  - id: post-group-unassign
    intent: Remove Linodes from a placement group
    question: How do I pull Linodes out of a placement group?
  - id: getPlacementGroups
    intent: List placement groups (legacy)
    question: What does the legacy placement group list return?
  phrasing_ops: 9
  slug: linode-placement-groups-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Manage your user profile settings, SSH keys, authorized applications, personal access tokens, and two-factor authentication.
  name: linode Profile API
  phrasing_intents:
  - id: get-profile
    intent: Get the current user's profile
    question: Who is the user behind the current API token?
  - id: put-profile
    intent: Update my profile settings by API version
    question: How do I change the email address Linode uses to contact me?
  - id: getProfile
    intent: Get the current user's profile (legacy)
    question: What's my username, email and timezone in the older profile endpoint?
  - id: updateProfile
    intent: Update my profile via the legacy path
    question: How do I change my username or email with the older /profile update endpoint?
  - id: getPersonalAccessTokens
    intent: List personal access tokens
    question: Which personal access tokens have I created?
  - id: createPersonalAccessToken
    intent: Create a personal access token
    question: How do I generate a personal access token with specific scopes?
  - id: getSSHKeys
    intent: List SSH keys on the profile
    question: Which SSH keys are on my profile?
  - id: createSSHKey
    intent: Add an SSH key to the profile
    question: How do I add an SSH public key to my profile?
  phrasing_ops: 8
  slug: linode-profile-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: List available data center regions and their capabilities for deploying Linode services.
  name: linode Regions API
  phrasing_intents:
  - id: get-regions
    intent: List regions available for services
    question: Which regions are available for deploying Linode services?
  - id: get-regions-availability
    intent: List region service availability
    question: Is a particular service available in each region?
  - id: get-regions-vpc-availability
    intent: List region VPC availability
    question: Which regions support VPC peering?
  - id: get-region
    intent: Get a region's details
    question: What are the details of one specific region?
  - id: get-region-availability
    intent: Get one region's service availability
    question: Is a service available in a specific region right now?
  - id: get-region-vpc-availability
    intent: Check VPC availability in a region
    question: Is VPC peering available in a particular region?
  - id: getRegions
    intent: List all regions
    question: Which regions can I deploy services into?
  - id: getRegion
    intent: Look up a region's details
    question: What is the label and status of a specific region?
  phrasing_ops: 8
  slug: linode-regions-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Create and manage StackScripts for automating the deployment and configuration of Linode instances.
  name: linode StackScripts API
  phrasing_intents:
  - id: post-add-stack-script
    intent: Create a StackScript
    question: How do I save a script that installs and configures MySQL for every new server?
  - id: get-stack-scripts
    intent: List StackScripts
    question: Which StackScripts are available to me, public or private?
  - id: get-stack-script
    intent: Get one StackScript's details
    question: What script is contained in one of my StackScripts?
  - id: put-stack-script
    intent: Update a StackScript
    question: How do I change the script inside a StackScript?
  - id: delete-stack-script
    intent: Delete a private StackScript
    question: Can I delete a StackScript others might still use?
  - id: getStackScripts
    intent: List StackScripts (legacy)
    question: Which community StackScripts are available to my account?
  - id: createStackScript
    intent: Create a StackScript (legacy endpoint)
    question: Is there an older endpoint that still creates a StackScript with just its label, images and script?
  - id: getStackScript
    intent: Get a StackScript (legacy)
    question: What does the legacy endpoint return for one StackScript?
  phrasing_ops: 10
  slug: linode-stackscripts-api
- baseURL: https://api.linode.com/v4
  baseurl_source: declared
  description: Create and manage support tickets and view replies for getting help from the Linode support team.
  name: linode Support API
  phrasing_intents:
  - id: getSupportTickets
    intent: List support tickets
    question: What support tickets have I opened on my account?
  - id: createSupportTicket
    intent: Open a support ticket
    question: How do I contact Linode support about a problem?
  phrasing_ops: 2
  slug: linode-support-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The Tags API from linode — 2 operation(s) for tags.
  name: linode Tags API
  phrasing_intents:
  - id: post-tag
    intent: Create a tag
    question: Can I create a tag to group my Linodes, NodeBalancers and volumes?
  - id: get-tags
    intent: List account tags (v4)
    question: Which tags have I created across my account?
  - id: get-tagged-objects
    intent: List everything tagged with a label
    question: Which Linodes, NodeBalancers and volumes share a tag?
  - id: delete-tag
    intent: Delete a tag
    question: How do I remove a tag I no longer use?
  - id: getTags
    intent: List account tags (legacy)
    question: What tags exist on my account through the legacy endpoint?
  - id: createTag
    intent: Create a tag (legacy)
    question: How do I create a tag through the legacy endpoint?
  - id: deleteTag
    intent: Delete an account tag (legacy)
    question: How do I delete a tag through the legacy endpoint?
  phrasing_ops: 7
  slug: linode-tags-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Create and manage Block Storage volumes that can be attached to Linode instances for persistent data storage.
  name: linode Volumes API
  phrasing_intents:
  - id: post-volume
    intent: Create a block storage volume
    question: How do I create extra storage for my Linode?
  - id: get-volumes
    intent: List block storage volumes
    question: Which block storage volumes do I have access to?
  - id: get-volume
    intent: Get a block storage volume
    question: What are the details of one block storage volume?
  - id: put-volume
    intent: Update a block storage volume
    question: How do I rename a block storage volume?
  - id: delete-volume
    intent: Delete a block storage volume
    question: Can I delete a block storage volume?
  - id: post-attach-volume
    intent: Attach a storage volume to a Linode
    question: Does a volume need to be in the same region as the Linode before I attach it?
  - id: post-clone-volume
    intent: Clone a block storage volume
    question: How do I copy an existing volume to a new one?
  - id: post-detach-volume
    intent: Detach a storage volume from a Linode
    question: Does detaching a volume remove it from the instance?
  phrasing_ops: 16
  slug: linode-volumes-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Create and manage Virtual Private Clouds for isolated network environments and subnets for Linode instances.
  name: linode VPCs API
  phrasing_intents:
  - id: get-node-balancer-vpcs
    intent: List VPC configurations on a NodeBalancer
    question: Which VPC configurations exist on my NodeBalancer?
  - id: get-node-balancer-vpc-config
    intent: Get one VPC configuration on a NodeBalancer
    question: What does one VPC configuration on my NodeBalancer look like?
  - id: post-vpc
    intent: Create a VPC with subnets
    question: How do I create a new VPC with its own subnets?
  - id: get-vpcs
    intent: List all VPCs on an account
    question: Which VPCs exist across my account?
  - id: get-vpc
    intent: Get a VPC's details
    question: What are the details of one of my VPCs?
  - id: put-vpc
    intent: Update a VPC's description or IPv4 ranges
    question: Can I change the description of an existing VPC?
  - id: delete-vpc
    intent: Delete a VPC and all of its subnets
    question: How do I delete a VPC along with all of its subnets?
  - id: getVPCs
    intent: List VPCs (legacy v4beta path)
    question: Which VPCs exist on my account using the v4beta path?
  phrasing_ops: 14
  slug: linode-vpcs-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Object Storage keys are used to authenticate access to your Object Storage buckets. Use these operations to create, view, update, and revoke these keys.
  name: Linode Access keys API
  phrasing_intents:
  - id: post-object-storage-keys
    intent: Create an Object Storage access key
    question: How do I get a new access key to upload files to Object Storage?
  - id: get-object-storage-keys
    intent: List Object Storage access keys
    question: Which access keys exist for my Object Storage buckets?
  - id: get-object-storage-key
    intent: Get one Object Storage access key
    question: What regions and label does a specific Object Storage key have?
  - id: put-object-storage-key
    intent: Update an Object Storage access key
    question: Can I rename an existing Object Storage access key?
  - id: delete-object-storage-key
    intent: Revoke an Object Storage access key
    question: How do I stop third-party clients from using a leaked Object Storage key?
  phrasing_ops: 5
  slug: linode-access-keys-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to review and manage any agreements you need to acknowledge to use the API's services.
  name: Linode Account agreements API
  phrasing_intents:
  - id: post-account-agreements
    intent: Accept required account agreements
    question: How do I accept the master service agreement for my account?
  - id: get-account-agreements
    intent: List account agreements and their status
    question: Which agreements has my Linode account accepted so far?
  phrasing_ops: 2
  slug: linode-account-agreements-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to review the services available for use with your account.
  name: Linode Account availability API
  phrasing_intents:
  - id: get-availability
    intent: List services available to my account
    question: Which Linode services are available to my account across all regions?
  - id: get-account-availability
    intent: List services available in one region
    question: What services can I order in a particular region?
  phrasing_ops: 2
  slug: linode-account-availability-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to review successful login data.
  name: Linode Account logins API
  phrasing_intents:
  - id: get-account-logins
    intent: List recent account logins
    question: Who signed into our Linode account over the last 90 days?
  - id: get-account-login
    intent: Get one account login
    question: What IP and user agent did a specific account login come from?
  phrasing_ops: 2
  slug: linode-account-logins-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Account settings applies to various services available on your account, including Backups, Linode Interfaces, a Longview subscription, Maintenance Policy, our Managed service, Network Helper, and Obje
  name: Linode Account settings API
  phrasing_intents:
  - id: get-account-settings
    intent: Get account settings
    question: Is my account-wide backups setting enabled?
  - id: put-account-settings
    intent: Update account-wide settings
    question: How do I turn off account-wide backups so new Linodes don't have them automatically?
  - id: post-enable-account-managed
    intent: Enable account-wide Linode Managed
    question: How do I turn on Linode Managed for my whole account?
  phrasing_ops: 3
  slug: linode-account-settings-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Used to manage transfer objects that show your network utilization.
  name: Linode Account transfer API
  phrasing_intents:
  - id: get-transfer
    intent: Get current month network usage
    question: How much network bandwidth have I used this month?
  phrasing_ops: 1
  slug: linode-account-transfer-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Akamai Cloud Pulse lets you configure alerts to monitor key metrics and events in real time and automatically trigger notifications or actions when predefined thresholds or conditions are met.
  name: Linode Alerts API
  phrasing_intents:
  - id: post-notification-channel
    intent: Create a monitoring notification channel
    question: How do I get alert emails sent to specific people?
  - id: get-notification-channels
    intent: List monitoring notification channels
    question: What monitoring alert notification channels do I have set up?
  - id: get-notification-channel
    intent: Get a monitoring notification channel
    question: Where can I see the settings of one alert notification channel?
  - id: put-notification-channel
    intent: Update a monitoring notification channel
    question: How do I change the email addresses on an existing alert channel?
  - id: delete-notification-channel
    intent: Delete a user notification channel
    question: Can I delete a notification channel that's still in use by an alert?
  - id: get-notification-channel-alerts
    intent: List alerts using a notification channel
    question: Which monitoring alerts send to a particular notification channel?
  - id: get-alert-definitions
    intent: List all alert definitions
    question: What alert definitions exist across all my services?
  - id: post-alert-definition-for-service-type
    intent: Create an alert definition
    question: How do I create a new monitor alert for my databases?
  phrasing_ops: 14
  slug: linode-alerts-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Mange any attachments you may need to include with your support tickets, such as log entry files and screenshot images.
  name: Linode Attachments API
  phrasing_intents:
  - id: post-ticket-attachment
    intent: Attach a file to a support ticket
    question: How do I attach a log file to a support ticket so tech support can see the error?
  phrasing_ops: 1
  slug: linode-attachments-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Buckets are the primary containers within Object Storage. Each bucket stores your files (objects) and lets you access or share those files. Use these operations to create and manage buckets, as well a
  name: Linode Buckets API
  phrasing_intents:
  - id: post-object-storage-bucket
    intent: Create an Object Storage bucket
    question: How do I create a new Object Storage bucket in a region?
  - id: get-object-storage-buckets
    intent: List all Object Storage buckets
    question: Which Object Storage buckets exist in my account?
  - id: get-object-storage-bucketin-cluster
    intent: List buckets in one region
    question: What buckets do I have in a specific region?
  - id: get-object-storage-bucket
    intent: Get one Object Storage bucket
    question: How do I check the settings of a single Object Storage bucket?
  - id: delete-object-storage-bucket
    intent: Delete an Object Storage bucket
    question: How do I remove an Object Storage bucket I no longer need?
  - id: post-object-storage-bucket-access
    intent: Grant basic CORS and ACL to a bucket
    question: How do I apply a canned ACL and CORS to a bucket for the first time?
  - id: get-object-storage-bucket-access
    intent: Get a bucket's CORS and ACL settings
    question: What CORS and canned ACL settings does my bucket use?
  - id: put-storage-bucket-access
    intent: Enable CORS and change ACL on a bucket
    question: How do I turn on CORS for all origins on a bucket?
  phrasing_ops: 15
  slug: linode-buckets-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Child accounts let you, as an Akamai partner (a parent account holder), switch between and manage your end customers' accounts (child accounts). Talk to your account team about [setting up a parent-ch
  name: Linode Child accounts API
  phrasing_intents:
  - id: get-child-accounts
    intent: List child accounts (deprecated)
    question: Which child accounts am I part of the account delegations for, using the older list call?
  - id: get-child-account
    intent: Get a child account (deprecated)
    question: How do I look up one child account's details using the deprecated call?
  - id: post-child-account-token
    intent: Create a proxy user token (deprecated)
    question: Is the old proxy user token call still available for child account access?
  phrasing_ops: 3
  slug: linode-child-accounts-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to upgrade and manage a legacy configuration profile on your Linode to include networking interfaces.
  name: Linode Configuration profile interfaces API
  phrasing_intents:
  - id: post-linode-config-interface
    intent: Add one network interface to a config profile
    question: How do I attach a new network interface to a configuration profile?
  - id: get-linode-config-interfaces
    intent: List a configuration profile's network interfaces
    question: Which network interfaces are attached to my Linode's boot configuration?
  - id: post-linode-config-interfaces
    intent: Reorder a configuration profile's interface list
    question: Can I change the order of my configuration profile's interfaces?
  - id: get-linode-config-interface
    intent: Get one configuration profile interface
    question: What IP addresses and purpose does a single config profile interface have?
  - id: put-linode-config-interface
    intent: Update a configuration profile interface
    question: Can I change the primary flag on a config profile interface?
  - id: delete-linode-config-interface
    intent: Delete a configuration profile interface
    question: Can I remove a network interface from a configuration profile?
  phrasing_ops: 6
  slug: linode-configuration-profile-interfaces-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: A configuration profile establishes the disk layout, kernel installation, and other specifics for a Linode. This is the legacy method used to define a Linode's makeup, and it does not include networki
  name: Linode Configuration profiles API
  phrasing_intents:
  - id: post-add-linode-config
    intent: Create a legacy Linode configuration profile
    question: How do I add a new boot configuration to my Linode?
  - id: get-linode-configs
    intent: List a Linode's legacy configuration profiles
    question: What boot configurations are set up on my Linode?
  - id: get-linode-config
    intent: Get one Linode configuration profile
    question: What kernel and devices does a specific Linode config use?
  - id: put-linode-config
    intent: Update a Linode configuration profile
    question: How do I change the kernel or memory limit on a Linode config?
  - id: delete-linode-config
    intent: Delete a Linode configuration profile
    question: How do I remove an old boot configuration from a Linode?
  phrasing_ops: 5
  slug: linode-configuration-profiles-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The Configurations API from Linode — 3 operation(s) for configurations.
  name: Linode Configurations API
  phrasing_intents:
  - id: post-node-balancer-config
    intent: Open a new port on a NodeBalancer
    question: How do I accept traffic on a new port through a NodeBalancer?
  - id: get-node-balancer-configs
    intent: List ports a NodeBalancer accepts traffic on
    question: Which ports does my NodeBalancer accept traffic on?
  - id: get-node-balancer-config
    intent: Get one NodeBalancer port's settings
    question: What protocol and settings does a specific NodeBalancer port use?
  - id: put-node-balancer-config
    intent: Update a NodeBalancer port's settings
    question: How do I change the settings of an existing NodeBalancer port?
  - id: delete-node-balancer-config
    intent: Delete a NodeBalancer port config
    question: How do I stop a NodeBalancer from accepting traffic on a port?
  - id: post-rebuild-node-balancer-config
    intent: Rebuild a NodeBalancer config and its nodes
    question: Can I rebuild a NodeBalancer config with new nodes in one request?
  phrasing_ops: 6
  slug: linode-configurations-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: View and manage access control lists (ACLs) for the control planes on your LKE clusters. Control Plane ACLs allow you to restrict access to your cluster's control plane to specific IP addresses or ran
  name: Linode Control Plane ACL API
  phrasing_intents:
  - id: get-lke-cluster-acl
    intent: Get an LKE cluster's control plane ACL
    question: Which IP ranges are allowed to access this LKE cluster's control plane?
  - id: put-lke-cluster-acl
    intent: Update an LKE cluster's control plane ACL
    question: How do I restrict access to my LKE cluster's control plane to certain IP ranges?
  - id: delete-lke-cluster-acl
    intent: Remove an LKE cluster's control plane ACL
    question: How do I completely clear the control plane access controls on a cluster?
  phrasing_ops: 3
  slug: linode-control-plane-acl-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to manage delegations for [parent and child accounts](https://techdocs.akamai.com/cloud-computing/docs/parent-and-child-accounts-for-akamai-partners).
  name: Linode Delegation for parent and child accounts API
  phrasing_intents:
  - id: get-iam-delegation-all-child-accounts
    intent: List child accounts under a parent
    question: Which child accounts exist under my parent account?
  - id: get-iam-delegation-child-account-users
    intent: Get the delegation for one child account
    question: Who has been delegated to manage a specific child account?
  - id: put-iam-delegation-child-account-users
    intent: Update delegate users on a child account
    question: How do I add or remove users from the delegation of a child account?
  - id: get-iam-delegation-default-role-permissions
    intent: Get default roles for new delegates
    question: What access roles do new delegate users get by default?
  - id: put-iam-delegation-default-role-permissions
    intent: Set default roles for new delegates
    question: Can I change the default permissions of delegate users on a child account?
  - id: get-iam-delegation-profile-child-account
    intent: List child accounts I'm delegated to
    question: Which child accounts am I part of the delegation for?
  - id: get-delegation-profile-child-account
    intent: Get one child account
    question: What are the details of a child account I'm delegated to?
  - id: post-iam-delegation-profile-child-account-token
    intent: Create a delegate token for a child account
    question: How does a delegate user get a short-lived token to call the child account's API?
  phrasing_ops: 9
  slug: linode-delegation-for-parent-and-child-accounts-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The Devices API from Linode — 2 operation(s) for devices.
  name: Linode Devices API
  phrasing_intents:
  - id: post-firewall-device
    intent: Assign a firewall to a service
    question: How do I protect a NodeBalancer with my firewall?
  - id: get-firewall-devices
    intent: List a firewall's assigned services
    question: Which Linodes and NodeBalancers does this firewall protect?
  - id: get-firewall-device
    intent: Get one firewall assignment
    question: What entity is a specific firewall device attached to?
  - id: delete-firewall-device
    intent: Remove a firewall from a service
    question: How do I take a firewall off a NodeBalancer?
  phrasing_ops: 4
  slug: linode-devices-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to create and manage domain records on your account.
  name: Linode Domain records API
  phrasing_intents:
  - id: post-domain-record
    intent: Add a DNS record to a domain
    question: How do I point my domain's records at a new IP address?
  - id: get-domain-records
    intent: List DNS records on a domain
    question: What DNS records does my domain have?
  - id: get-domain-record
    intent: Get one DNS record
    question: What type and target does a specific record on my domain have?
  - id: put-domain-record
    intent: Update a DNS record
    question: How do I change the IP address a DNS record points to?
  - id: delete-domain-record
    intent: Delete a DNS record
    question: Can I remove a DNS record from my domain?
  phrasing_ops: 5
  slug: linode-domain-records-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: These operations involve viewing specifics for a domain zone file.
  name: Linode Domain zone files API
  phrasing_intents:
  - id: get-domain-zone
    intent: Get a domain's zone file
    question: What does the DNS zone file look like for one of my domains?
  phrasing_ops: 1
  slug: linode-domain-zone-files-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: An endpoint is the S3-compatible URL to an Object Storage bucket. Use these operations to review details about your endpoints.
  name: Linode Endpoints API
  phrasing_intents:
  - id: get-object-storage-endpoints
    intent: List Object Storage endpoints
    question: Which endpoints can I use to connect to my Object Storage?
  phrasing_ops: 1
  slug: linode-endpoints-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: These legacy operations are available to review and manage the transfer of one entity to another. These operations have been deprecated. Use the Service transfers category operations instead.
  name: Linode Entity transfers API
  phrasing_intents:
  - id: post-entity-transfer
    intent: Create an entity transfer (deprecated)
    question: How do I transfer entities to another account with the deprecated entity transfers endpoint?
  - id: get-entity-transfers
    intent: List entity transfers (deprecated)
    question: Which entity transfers have been made in my account?
  - id: get-entity-transfer
    intent: Get an entity transfer (deprecated)
    question: Did a particular entity transfer complete?
  - id: delete-entity-transfer
    intent: Cancel an entity transfer (deprecated)
    question: How do I cancel an entity transfer request made with the deprecated endpoint?
  - id: post-accept-entity-transfer
    intent: Accept an entity transfer (deprecated)
    question: How do I accept a received entity transfer with the deprecated endpoint?
  phrasing_ops: 5
  slug: linode-entity-transfers-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: An event represents an action you've taken on your account, over the last 90 days. Use these operations to review your current events.
  name: Linode Events API
  phrasing_intents:
  - id: get-events
    intent: List account events
    question: What actions have I taken on my Linode account over the last 90 days?
  - id: get-event
    intent: Get one account event
    question: Can I look up a single event by its ID?
  - id: post-event-seen
    intent: Mark an event as seen
    question: How do I acknowledge an event I've seen?
  phrasing_ops: 3
  slug: linode-events-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The Firewall settings API from Linode — 1 operation(s) for firewall settings.
  name: Linode Firewall settings API
  phrasing_intents:
  - id: get-firewall-settings
    intent: List default firewalls
    question: Which default firewall is assigned to my Linodes and NodeBalancers?
  - id: put-firewall-settings
    intent: Set default firewalls
    question: How do I change the default firewall on my Linodes?
  phrasing_ops: 2
  slug: linode-firewall-settings-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The Firewalls API from Linode — 6 operation(s) for firewalls.
  name: Linode Firewalls API
  phrasing_intents:
  - id: post-firewalls
    intent: Create a network firewall
    question: How do I block all inbound traffic to my web server with a new firewall?
  - id: get-firewalls
    intent: List network firewalls
    question: Which firewalls are protecting my Linode network?
  - id: get-firewall
    intent: Get a network firewall
    question: What are the rules and status of one firewall?
  - id: put-firewall
    intent: Update a firewall's status or tags
    question: How do I disable a firewall temporarily without deleting it?
  - id: delete-firewall
    intent: Delete a network firewall
    question: How do I remove a firewall from my network?
  - id: get-firewall-rule-versions
    intent: List a firewall's rule history
    question: Which rule versions has a firewall had?
  - id: get-firewall-rule-version
    intent: Get an old firewall rule version
    question: Can I see what a firewall looked like before its rules changed?
  - id: get-firewall-rules
    intent: List a firewall's inbound and outbound rules
    question: What inbound and outbound rules are on a firewall?
  phrasing_ops: 11
  slug: linode-firewalls-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Object Storage is Akamai cloud computing's S3-compatible data storage service. Use these operations to review and manage your Object Storage service.
  name: Linode General API
  phrasing_intents:
  - id: get-databases-engines
    intent: List Managed Databases engines and versions
    question: Which database engines and versions can I run as managed databases?
  - id: get-databases-engine
    intent: Get details of one Managed Databases engine
    question: What does a particular managed database engine and version offer?
  - id: get-databases-instances
    intent: List all my Managed Databases
    question: What managed database instances do I have on my account?
  - id: get-databases-types
    intent: List Managed Databases node types
    question: Which node types are available for managed databases?
  - id: get-databases-type
    intent: Get details of one Managed Databases node type
    question: What resources does a particular managed database node type provide?
  - id: post-cancel-object-storage
    intent: Cancel Object Storage on my account
    question: Can I permanently remove Object Storage from my account?
  - id: get-object-storage-transfer
    intent: Check Object Storage outbound transfer usage
    question: How much outbound data transfer are my Object Storage buckets using?
  - id: get-object-storage-types
    intent: List Object Storage types and prices
    question: What are the Object Storage prices, including region-specific rates?
  phrasing_ops: 8
  slug: linode-general-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: View the grants (permissions) available to your user account.
  name: Linode Grants API
  phrasing_intents:
  - id: get-profile-grants
    intent: List what my user has been granted access to
    question: Which Linodes and other entities is the acting user allowed to create and manage?
  phrasing_ops: 1
  slug: linode-grants-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to manage access to entities and roles on your account.
  name: Linode Identity Management API
  phrasing_intents:
  - id: get-entities
    intent: List entities on the account
    question: Which virtual machines and firewalls have I created on my account?
  - id: get-role-permissions
    intent: List account and entity access roles
    question: What account access roles can I assign to users?
  - id: get-iam-users-role-permissions
    intent: Get a user's access level
    question: What roles has a particular user been given?
  - id: put-iam-users-role-permissions
    intent: Set a user's access level
    question: How do I give a user a new set of account and entity access roles?
  phrasing_ops: 4
  slug: linode-identity-management-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use the Identity Management IDP Configuration endpoints to configure SAML-based Single Sign-On (SSO) for your account. You can create and manage an external identity provider (IDP) configuration, cont
  name: Linode IDP configuration API
  phrasing_intents:
  - id: post-idp-config
    intent: Create the SSO identity provider config
    question: How do I connect my SAML identity provider to account access?
  - id: get-idp-configs
    intent: List the SSO identity provider configs
    question: What SSO identity provider configurations are set up on my account?
  - id: get-idp-config
    intent: Get one SSO identity provider config
    question: What label and SAML settings does my IDP config use?
  - id: put-idp-config
    intent: Update an SSO identity provider config
    question: Can I change the SAML settings on my existing IDP config?
  - id: delete-idp-config
    intent: Delete the SSO identity provider config
    question: What happens to certificates and user lists when I remove the SSO config?
  - id: post-idp-config-certificate
    intent: Add a certificate to the IDP config
    question: How do I rotate the public certificate on my SSO IDP config?
  - id: get-idp-config-certificates
    intent: List certificates for the IDP config
    question: Which public certificates are configured for my identity provider?
  - id: delete-idp-config-certificate
    intent: Remove a certificate from the IDP config
    question: Can I remove an expired certificate from my identity provider config?
  phrasing_ops: 12
  slug: linode-idp-configuration-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to create and mange groups of users that can access your stored images.
  name: Linode Image sharing API
  phrasing_intents:
  - id: post-sharegroups
    intent: Create an image share group
    question: How do I share a set of images with a colleague?
  - id: get-sharegroups
    intent: List share groups I own
    question: Which image share groups have I created?
  - id: post-sharegroup-tokens
    intent: Create a membership token for an image share group
    question: How do I invite a colleague to an image share group?
  - id: get-user-tokens
    intent: List share group membership tokens
    question: What share group membership tokens do I have?
  - id: get-sharegroup-token
    intent: Check a share group membership token
    question: Is a member of a share group accepted yet?
  - id: put-sharegroup-token
    intent: Rename a share group membership token
    question: Can I relabel a share group membership token?
  - id: delete-sharegroup-token
    intent: Revoke a share group membership token
    question: How can I cancel a colleague's invitation to a share group?
  - id: get-sharegroup-by-token
    intent: Find the share group behind a membership token
    question: What image share group does a membership token grant access to?
  phrasing_ops: 22
  slug: linode-image-sharing-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Review invoice and billing data for services on your account.
  name: Linode Invoices API
  phrasing_intents:
  - id: get-invoices
    intent: List my account invoices
    question: Which invoices have I been billed for on my account?
  - id: get-invoice
    intent: Get a single account invoice
    question: How do I view one specific invoice on my Linode account?
  - id: get-invoice-items
    intent: List the line items on an invoice
    question: What line items are on a particular invoice?
  phrasing_ops: 3
  slug: linode-invoices-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: 'Use the IP addresses endpoints to view Virtual Private Cloud (VPC): - IP addresses - default address ranges - forbidden CIDR blocks for your environment'
  name: Linode IP addresses API
  phrasing_intents:
  - id: post-allocate-ip
    intent: Allocate an IPv4 address for a Linode
    question: How do I get a static reserved IPv4 address for a Linode?
  - id: get-ips
    intent: List my public IP addresses
    question: Which public IPv4 and IPv6 addresses are assigned to my account?
  - id: post-assign-ips
    intent: Assign IP addresses to Linodes
    question: How do I move several IPv4 addresses or ranges onto a group of Linodes?
  - id: post-share-ips
    intent: Set up IP failover between Linodes
    question: Can I share public IP addresses so traffic reroutes when the primary Linode fails?
  - id: get-ip
    intent: Get a single IP address
    question: What are the details of one IPv4 or IPv6 address on my account?
  - id: put-ip
    intent: Update an IP's RDNS or reserved status
    question: How do I set reverse DNS for an IP address assigned to a Linode?
  - id: get-vpcs-default-ranges
    intent: List VPC address ranges
    question: What IPv4 ranges are forbidden or allowed for Virtual Private Clouds?
  - id: get-vpcs-ips
    intent: List all VPC IPv4 addresses
    question: Which IPv4 addresses and ranges are used by all VPCs on my account?
  phrasing_ops: 11
  slug: linode-ip-addresses-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The IPv4 addresses API from Linode — 2 operation(s) for ipv4 addresses.
  name: Linode IPv4 addresses API
  phrasing_intents:
  - id: post-assign-ipv4s
    intent: Assign IPv4 addresses to Linodes in a region
    question: How do I assign an extra public IPv4 to a Linode?
  - id: post-share-ipv4s
    intent: Configure shared IPs for Linode failover
    question: How do I set up IP failover so traffic reroutes if my primary Linode stops responding?
  phrasing_ops: 2
  slug: linode-ipv4-addresses-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The IPv6 pools API from Linode — 1 operation(s) for ipv6 pools.
  name: Linode IPv6 pools API
  phrasing_intents:
  - id: get-ipv6-pools
    intent: List IPv6 pools
    question: Which IPv6 pools are available on my account?
  phrasing_ops: 1
  slug: linode-ipv6-pools-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The IPv6 ranges API from Linode — 2 operation(s) for ipv6 ranges.
  name: Linode IPv6 ranges API
  phrasing_intents:
  - id: post-ipv6-range
    intent: Create an IPv6 range on a Linode
    question: How do I get a /64 or /56 block of IPv6 addresses routed to my Linode?
  - id: get-ipv6-ranges
    intent: List IPv6 ranges on an account
    question: Which /64 or /56 IPv6 ranges do I have assigned to my Linodes?
  - id: get-ipv6-range
    intent: Get an IPv6 range
    question: What are the details of one particular IPv6 range?
  - id: delete-ipv6-range
    intent: Delete an IPv6 range
    question: How do I remove an IPv6 range from my account?
  phrasing_ops: 4
  slug: linode-ipv6-ranges-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: View or regenerate the kubeconfig files for your LKE clusters, which authenticate and configure access to your Kubernetes clusters.
  name: Linode Kubeconfigs API
  phrasing_intents:
  - id: get-lke-cluster-kubeconfig
    intent: Get a Kubernetes cluster's kubeconfig
    question: Where do I get the kubeconfig file for a Linode Kubernetes Engine cluster?
  - id: delete-lke-cluster-kubeconfig
    intent: Regenerate a Kubernetes cluster's kubeconfig
    question: How do I rotate a cluster's kubeconfig file?
  phrasing_ops: 2
  slug: linode-kubeconfigs-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Clusters refer to the legacy methodology Object Storage used, before moving Object Storage to our actual data centers (regions). These operations have been deprecated and only apply if you're still us
  name: Linode Legacy clusters API
  phrasing_intents:
  - id: get-object-storage-clusters
    intent: List deprecated Object Storage clusters
    question: Which deprecated Object Storage clusters are available?
  - id: get-object-storage-cluster
    intent: Get a deprecated Object Storage cluster
    question: What does a single deprecated Object Storage cluster return?
  phrasing_ops: 2
  slug: linode-legacy-clusters-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The Backups service lets you enable automatic backups of the disks on your Linodes. Use these operations to manage your backups.
  name: Linode Linode disk backups API
  phrasing_intents:
  - id: post-snapshot
    intent: Take a snapshot of a Linode
    question: Can I make a new backup of a Linode by taking a snapshot?
  - id: get-backups
    intent: List a Linode's available backups
    question: Which backups exist for one of my Linodes?
  - id: post-cancel-backups
    intent: Cancel the backup service on a Linode
    question: Can I permanently delete every backup a Linode has?
  - id: post-enable-backups
    intent: Turn on backups for a Linode
    question: How do I start the backup service for a Linode?
  - id: get-backup
    intent: Get details of one Linode backup
    question: What are the details of a specific Linode backup?
  - id: post-restore-backup
    intent: Restore a Linode backup to a Linode
    question: Can I restore a Linode backup onto another Linode?
  phrasing_ops: 6
  slug: linode-linode-disk-backups-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to manage the individual disks on your Linode.
  name: Linode Linode disks API
  phrasing_intents:
  - id: post-add-linode-disk
    intent: Add a new disk to a Linode
    question: How do I add another disk to an existing Linode?
  - id: get-linode-disks
    intent: List the disks on a Linode
    question: Which disks are attached to one of my Linodes?
  - id: get-linode-disk
    intent: Get a Linode disk
    question: How much space does a particular Linode disk use?
  - id: put-disk
    intent: Rename a Linode disk
    question: Can I rename a disk attached to a Linode?
  - id: delete-disk
    intent: Delete a Linode disk
    question: How do I remove a disk from a Linode?
  - id: post-clone-linode-disk
    intent: Copy a Linode disk to a new disk
    question: Can I make a byte-for-byte copy of a Linode disk?
  - id: post-reset-disk-password
    intent: Reset a Linode disk's root password
    question: How do I reset the root password on a Linode disk?
  - id: post-resize-disk
    intent: Resize a Linode disk
    question: Can I resize a Linode disk that's in use?
  phrasing_ops: 8
  slug: linode-linode-disks-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to manage the firewalls applied to your Linodes.
  name: Linode Linode firewalls API
  phrasing_intents:
  - id: get-linode-firewalls
    intent: List the firewalls assigned to a Linode
    question: Which firewalls are currently assigned to my Linode?
  - id: put-linode-firewalls
    intent: Replace the firewalls assigned to a Linode
    question: How do I replace the set of firewalls on a Linode?
  - id: post-apply-firewalls
    intent: Reapply a Linode's assigned firewalls
    question: How do I reapply firewalls to a Linode that failed to pick them up?
  phrasing_ops: 3
  slug: linode-linode-firewalls-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: A Linode interface lets you set up networking on your Linode. A Linode interface links to the Linode, rather than to a legacy configuration profile. Use these operations to manage the Linode interface
  name: Linode Linode interfaces API
  phrasing_intents:
  - id: post-linode-interface
    intent: Add a network interface to a Linode
    question: How do I add a VPC, public or VLAN interface to a Linode?
  - id: get-linode-interfaces
    intent: List a Linode's network interfaces
    question: What network interfaces are assigned to my Linode?
  - id: get-linode-interface-history
    intent: List a Linode's interface version history
    question: Which network interface versions has my Linode had?
  - id: get-linode-interface-settings
    intent: Get a Linode's interface settings
    question: What default route settings does my Linode use?
  - id: put-linode-interface-settings
    intent: Update a Linode's interface settings
    question: How do I change which interface is the default route on a Linode?
  - id: get-linode-interface
    intent: Get one Linode interface
    question: What configuration does a particular interface on my Linode have?
  - id: put-linode-interface
    intent: Update a Linode interface
    question: How do I change the addresses or default route of an existing Linode interface?
  - id: delete-linode-interface
    intent: Delete a Linode interface
    question: How do I remove a network interface from a Linode?
  phrasing_ops: 10
  slug: linode-linode-interfaces-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to view and manage the IP addresses assigned to your Linodes.
  name: Linode Linode IP addresses API
  phrasing_intents:
  - id: post-add-linode-ip
    intent: Allocate an IPv4 address to a Linode
    question: How do I get another public IP address for my Linode?
  - id: get-linode-ips
    intent: Get a Linode's network addresses
    question: Which public and private IPv4 and IPv6 addresses does my Linode have?
  - id: get-linode-ip
    intent: Look up one IP address on a Linode
    question: What type and status is a specific IP address on my Linode?
  - id: put-linode-ip
    intent: Set reverse DNS on a Linode IP
    question: How do I change the reverse DNS name for my Linode's IP?
  - id: delete-linode-ip
    intent: Delete an IPv4 address from a Linode
    question: How do I remove a public IPv4 address from my Linode?
  phrasing_ops: 5
  slug: linode-linode-ip-addresses-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to review information for the Linux kernels on your Linodes.
  name: Linode Linode kernels API
  phrasing_intents:
  - id: get-kernels
    intent: List available Linode kernels
    question: Which Linux kernel versions can I boot my Linode on?
  - id: get-kernel
    intent: Get details of a single kernel
    question: What release and architecture does a given kernel have?
  phrasing_ops: 2
  slug: linode-linode-kernels-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: A NodeBalancer is a managed load balancer that intelligently distributes incoming requests to multiple backend Linodes, so that there's no single point of failure. Use these operations to review the N
  name: Linode Linode NodeBalancers API
  phrasing_intents:
  - id: get-linode-node-balancers
    intent: List NodeBalancers assigned to a Linode
    question: Which NodeBalancers does a given Linode have?
  phrasing_ops: 1
  slug: linode-linode-nodebalancers-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to review various statistics for your Linodes.
  name: Linode Linode statistics API
  phrasing_intents:
  - id: get-linode-stats
    intent: Get a Linode's last 24 hours of stats
    question: How much CPU and network did my Linode use in the last 24 hours?
  - id: get-linode-stats-by-year-month
    intent: Get a Linode's stats for a given month
    question: What did my Linode's CPU and IO look like for a whole month?
  - id: get-linode-transfer
    intent: Get a Linode's current month network transfer
    question: How much network transfer has my Linode used this month?
  - id: get-linode-transfer-by-year-month
    intent: Get a Linode's network transfer for a past month
    question: What was my Linode's network transfer for a specific past month?
  - id: get-node-balancer-stats
    intent: Get a NodeBalancer's statistics
    question: How is my NodeBalancer performing?
  phrasing_ops: 5
  slug: linode-linode-statistics-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to get information about Linode plan types, including pricing information, hardware resources, and network transfer allotment.
  name: Linode Linode types API
  phrasing_intents:
  - id: get-linode-types
    intent: List Linode types and pricing
    question: What CPU, memory and pricing does each Linode type offer?
  - id: get-linode-type
    intent: Get specs and pricing for one Linode type
    question: How much RAM and disk does a g6-standard-2 Linode have?
  phrasing_ops: 2
  slug: linode-linode-types-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The Block Storage service lets you add storage drives, called volumes to your Linodes. This lets you store more data without resizing your Linode to a larger plan. Use these operations to review the B
  name: Linode Linode volumes API
  phrasing_intents:
  - id: get-linode-volumes
    intent: List block storage volumes on a Linode
    question: Which block storage volumes are attached to my Linode?
  phrasing_ops: 1
  slug: linode-linode-volumes-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: View the API endpoints for your LKE clusters.
  name: Linode LKE API endpoints API
  phrasing_intents:
  - id: get-lke-cluster-api-endpoints
    intent: List a LKE cluster's Kubernetes API endpoints
    question: What endpoint do I use to connect a client to my LKE cluster?
  phrasing_ops: 1
  slug: linode-lke-api-endpoints-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: View the Kubernetes Dashboard URLs for your LKE clusters, which provides a web-based user interface for managing and monitoring each Kubernetes cluster.
  name: Linode LKE cluster dashboard API
  phrasing_intents:
  - id: get-lke-cluster-dashboard
    intent: Get the Kubernetes dashboard URL for a cluster
    question: How do I get the Kubernetes dashboard link for my LKE cluster?
  phrasing_ops: 1
  slug: linode-lke-cluster-dashboard-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Create and manage Kubernetes clusters on LKE (Linode Kubernetes Engine).
  name: Linode LKE clusters API
  phrasing_intents:
  - id: post-lke-cluster
    intent: Create a Kubernetes cluster
    question: How do I spin up a new managed Kubernetes cluster?
  - id: get-lke-clusters
    intent: List my Kubernetes clusters
    question: Which Kubernetes clusters do I have running on my account?
  - id: get-lke-cluster
    intent: Get a Kubernetes cluster
    question: What are the details of one Kubernetes cluster?
  - id: put-lke-cluster
    intent: Update a Kubernetes cluster's settings
    question: Can I upgrade a managed Kubernetes cluster to a newer Kubernetes version?
  - id: delete-lke-cluster
    intent: Delete a Kubernetes cluster
    question: How do I tear down a Kubernetes cluster I no longer need?
  - id: post-lke-cluster-recycle
    intent: Recycle all nodes in a cluster
    question: How do I replace every node in a Kubernetes cluster with fresh ones?
  - id: post-lke-cluster-regenerate
    intent: Regenerate a cluster's Kubeconfig or service token
    question: How do I rotate the service account token for a Kubernetes cluster?
  phrasing_ops: 7
  slug: linode-lke-clusters-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Create, manage, and configure node pools within your LKE clusters. Node pools allow you to group nodes with similar configurations and manage them collectively.
  name: Linode LKE node pools API
  phrasing_intents:
  - id: post-lke-cluster-pools
    intent: Create a node pool in an LKE cluster
    question: How do I add a new pool of worker nodes to an LKE cluster?
  - id: get-lke-cluster-pools
    intent: List node pools in an LKE cluster
    question: What node pools exist on my managed Kubernetes cluster?
  - id: get-lke-node-pool
    intent: Get a node pool in an LKE cluster
    question: What node type and count does one pool in my LKE cluster have?
  - id: put-lke-node-pool
    intent: Update a node pool's count, labels or taints
    question: How do I scale an existing node pool up or down?
  - id: delete-lke-node-pool
    intent: Delete a node pool from an LKE cluster
    question: How do I remove a node pool from my LKE cluster?
  - id: post-lke-cluster-pool-recycle
    intent: Recycle the Linodes in a node pool
    question: How do I roll new Linodes into an existing node pool?
  phrasing_ops: 6
  slug: linode-lke-node-pools-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: View, recycle, and delete nodes within your LKE clusters. Nodes are the worker machines in your Kubernetes cluster that run your containerized applications.
  name: Linode LKE nodes API
  phrasing_intents:
  - id: get-lke-cluster-node
    intent: Get details of a Kubernetes cluster node
    question: What are the details of a single node in my Linode Kubernetes Engine cluster?
  - id: delete-lke-cluster-node
    intent: Delete a node from a node pool
    question: How do I permanently remove a node from my managed Kubernetes cluster?
  - id: post-lke-cluster-node-recycle
    intent: Recycle a Kubernetes cluster node
    question: How do I replace a broken node in my managed Kubernetes cluster with a fresh one?
  phrasing_ops: 3
  slug: linode-lke-nodes-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Regenerate service account tokens for your LKE clusters, which are used by the cluster's control plane components and Linode CSI drivers to authenticate with the Kubernetes API server.
  name: Linode LKE service tokens API
  phrasing_intents:
  - id: delete-lke-service-token
    intent: Regenerate an LKE cluster's service account token
    question: How do I issue a new service account token for a Linode Kubernetes Engine cluster?
  phrasing_ops: 1
  slug: linode-lke-service-tokens-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: View the LKE tiers (types) available for your Kubernetes clusters. The cluster tier determines the control plane configuration and features available for your cluster.
  name: Linode LKE types API
  phrasing_intents:
  - id: get-lke-types
    intent: List Kubernetes node types and prices
    question: Which Kubernetes node types are available, and what do they cost?
  phrasing_ops: 1
  slug: linode-lke-types-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: View the Kubernetes versions available for deployment on your LKE clusters.
  name: Linode LKE versions API
  phrasing_intents:
  - id: get-lke-tiers-versions
    intent: List Kubernetes versions for a tiered LKE cluster
    question: Which Kubernetes versions can I deploy to a dedicated-tier LKE cluster?
  - id: get-lke-tiers-version
    intent: View one LKE Kubernetes version on any tier
    question: What are the details of a particular Kubernetes version available on a given LKE tier?
  - id: get-lke-versions
    intent: List Kubernetes versions for standard LKE clusters
    question: Which Kubernetes versions can I deploy to a standard-tier LKE cluster?
  - id: get-lke-version
    intent: Get one Kubernetes version for standard LKE clusters
    question: What does a specific version of standard LKE support?
  phrasing_ops: 4
  slug: linode-lke-versions-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Akamai Cloud Pulse lets you capture log data across multiple Akamai Cloud services and deliver it to the destination of your choice. These logs can help you improve operational efficiency, enhance sec
  name: Linode Logs API
  phrasing_intents:
  - id: post-stream
    intent: Create a log stream
    question: How do I start tracking audit logs for a service?
  - id: get-streams
    intent: List log streams
    question: Which log streams can I track with Akamai Cloud Manager?
  - id: post-destination
    intent: Create a log destination
    question: How do I create a place to send audit logs?
  - id: get-destinations
    intent: List log destinations
    question: Where can I send log data for sync?
  - id: get-destination
    intent: Get one log destination
    question: Can I view a single log destination's details?
  - id: put-destination
    intent: Update a log destination
    question: How do I change an existing log destination?
  - id: delete-destination
    intent: Delete a log destination
    question: How do I remove a destination that an active stream still uses?
  - id: get-destination-history
    intent: List a destination's version history
    question: How do I see the change history of a log destination?
  phrasing_ops: 12
  slug: linode-logs-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Create an manage Longview Clients to monitor the performance and health of your Linode instances and other servers.
  name: Linode Longview clients API
  phrasing_intents:
  - id: post-longview-client
    intent: Create a Longview client
    question: How do I start monitoring a new server with Longview?
  - id: get-longview-clients
    intent: List Longview monitoring clients
    question: Which servers am I monitoring with Longview?
  - id: get-longview-client
    intent: Get a Longview client
    question: What are the details of one particular Longview client?
  - id: put-longview-client
    intent: Rename a Longview client
    question: Can I relabel an existing Longview client?
  - id: delete-longview-client
    intent: Delete a Longview client
    question: How do I stop tracking a server by removing its Longview client?
  phrasing_ops: 5
  slug: linode-longview-clients-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Get details on your current Longview plan subscription and, if needed, update your plan.
  name: Linode Longview plans API
  phrasing_intents:
  - id: get-longview-plan
    intent: View the Longview monitoring plan
    question: Which Longview subscription plan is my account on?
  - id: put-longview-plan
    intent: Change the Longview subscription plan
    question: How do I upgrade my Longview plan?
  phrasing_ops: 2
  slug: linode-longview-plans-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Get publicly-accessible information about the Longview plans available on Akamai Cloud, including the number of supported clients.
  name: Linode Longview subscriptions API
  phrasing_intents:
  - id: get-longview-subscriptions
    intent: List Longview subscriptions
    question: Which Longview subscription plans does Longview offer?
  - id: get-longview-subscription
    intent: Get a Longview subscription
    question: What does a specific Longview subscription plan include?
  phrasing_ops: 2
  slug: linode-longview-subscriptions-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Get publicly-accessible information about the Longview plans available on Akamai Cloud, including network transfer and region-specific pricing.
  name: Linode Longview types API
  phrasing_intents:
  - id: get-longview-types
    intent: List Longview types and prices
    question: What Longview plan types are available and what do they cost?
  phrasing_ops: 1
  slug: linode-longview-types-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to view maintenance policies that are available for your Linodes.
  name: Linode Maintenance policies API
  phrasing_intents:
  - id: get-maintenance-policies
    intent: List maintenance policies
    question: Which maintenance policies can I apply to my Linodes?
  phrasing_ops: 1
  slug: linode-maintenance-policies-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Review details on scheduled maintenance for your Akamai Cloud Computing services.
  name: Linode Maintenances API
  phrasing_intents:
  - id: get-maintenance
    intent: List maintenance events
    question: What maintenance events are scheduled for my Linodes?
  phrasing_ops: 1
  slug: linode-maintenances-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to view information about available beta programs and sign up to participate in them.
  name: Linode Manage Beta programs API
  phrasing_intents:
  - id: post-beta-program
    intent: Enroll my account in a Beta program
    question: How do I join an active Beta program on my account?
  - id: get-enrolled-beta-programs
    intent: List my account's enrolled Beta programs
    question: Which beta programs is my Linode account enrolled in?
  - id: get-enrolled-beta-program
    intent: Get one enrolled Beta program
    question: Is a specific beta program I enrolled in still active?
  phrasing_ops: 3
  slug: linode-manage-beta-programs-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Create and manage contacts associated with Linode Managed, who can be notified about issues with your managed Linodes.
  name: Linode Managed contacts API
  phrasing_intents:
  - id: post-managed-contact
    intent: Add a managed contact
    question: How do I add someone Akamai Support can reach when a service monitor has an issue?
  - id: get-managed-contacts
    intent: List my managed contacts
    question: Who are all the managed contacts Akamai Support could reach on my account?
  - id: get-managed-contact
    intent: Get one managed contact
    question: What details are on file for a single managed contact?
  - id: put-managed-contact
    intent: Update a managed contact
    question: Can I change the phone number on a managed contact I already created?
  - id: delete-managed-contact
    intent: Delete a managed contact
    question: How do I remove a contact from my managed contacts for good?
  phrasing_ops: 5
  slug: linode-managed-contacts-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Create and manage credentials used by Linode Managed to access your Linodes for support and maintenance.
  name: Linode Managed credentials API
  phrasing_intents:
  - id: post-managed-credential
    intent: Store a username and password for Akamai Support
    question: How does Akamai Support get a username and password for my application?
  - id: get-managed-credentials
    intent: List managed credentials
    question: Which usernames and passwords are stored for Akamai Support to access my apps?
  - id: get-managed-credential
    intent: Get a stored managed credential
    question: What are the details of one specific managed credential?
  - id: put-managed-credential
    intent: Rename a managed credential
    question: How do I relabel a stored credential?
  - id: post-managed-credential-revoke
    intent: Delete a managed credential
    question: How does Akamai Support lose access to a password I stored for it?
  - id: post-managed-credential-username-password
    intent: Rotate the password on a managed credential
    question: Can I rotate the password on a credential Akamai Support holds?
  phrasing_ops: 6
  slug: linode-managed-credentials-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: View details about issues detected on your managed Linodes and their resolution status.
  name: Linode Managed issues API
  phrasing_intents:
  - id: get-managed-issues
    intent: List managed issues on service monitors
    question: What service monitor issues are showing up on my account?
  - id: get-managed-issue
    intent: Get one managed issue
    question: How do I see the details of a single service monitor issue?
  phrasing_ops: 2
  slug: linode-managed-issues-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: View and update settings related to Linode Managed for each of your Linodes.
  name: Linode Managed Linode settings API
  phrasing_intents:
  - id: get-managed-linode-settings
    intent: List managed settings for all Linodes
    question: Which Linodes in my account have managed settings configured?
  - id: get-managed-linode-setting
    intent: Get managed settings for one Linode
    question: What managed settings does a specific Linode have?
  - id: put-managed-linode-setting
    intent: Update a Linode's managed settings
    question: How do I change the SSH settings for a managed Linode?
  phrasing_ops: 3
  slug: linode-managed-linode-settings-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Create and configure the service monitors that are used to check the health of your managed Linodes.
  name: Linode Managed service monitors API
  phrasing_intents:
  - id: post-managed-service
    intent: Create a service monitor
    question: How do I have Linode Managed alert me if a service is down?
  - id: get-managed-services
    intent: List monitored services
    question: Which services are monitored by Linode Managed on my account?
  - id: get-managed-service
    intent: Get a service monitor
    question: How do I view the configuration of one service monitor?
  - id: put-managed-service
    intent: Update a service monitor
    question: How do I add a body matcher to a service monitor?
  - id: delete-managed-service
    intent: Delete a service monitor
    question: How do I stop monitoring a service by deleting its monitor?
  - id: post-disable-managed-service
    intent: Temporarily disable a service monitor
    question: How do I pause monitoring on a service without deleting it?
  - id: post-enable-managed-service
    intent: Resume monitoring on a service monitor
    question: How do I turn a disabled service monitor back on?
  phrasing_ops: 7
  slug: linode-managed-service-monitors-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: View the unique SSH public key assigned to your Linode Managed account.
  name: Linode Managed SSH keys API
  phrasing_intents:
  - id: get-managed-ssh-key
    intent: Get my account's managed SSH public key
    question: Is there a managed SSH public key assigned to my account?
  phrasing_ops: 1
  slug: linode-managed-ssh-keys-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: View key metrics for your managed Linodes, including CPU usage, disk I/O, and network transfer.
  name: Linode Managed statistics API
  phrasing_intents:
  - id: get-managed-stats
    intent: Get managed Linode usage stats
    question: How do I get CPU, disk I/O and network usage for all managed Linodes on my account?
  phrasing_ops: 1
  slug: linode-managed-statistics-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Akamai Cloud Pulse automatically collects and stores performance metrics for your cloud services. You can view them through dashboards and inspect them at the entity level. Metrics data provides insig
  name: Linode Metrics API
  phrasing_intents:
  - id: get-dashboards-all
    intent: List all monitoring dashboards
    question: Which monitoring dashboards are available for my account?
  - id: get-dashboards-by-id
    intent: Get a monitoring dashboard
    question: How do I retrieve a specific monitoring dashboard by its ID?
  - id: get-monitor-services
    intent: List supported monitoring service types
    question: Which service types can I monitor?
  - id: get-monitor-services-for-service-type
    intent: Get a supported service type's details
    question: What details are available for a particular supported service type?
  - id: get-dashboards
    intent: List dashboards for a service type
    question: Which dashboards are available for a given service type?
  - id: get-monitor-information
    intent: List metrics for a service type
    question: What metrics does a service type expose?
  - id: post-read-metric
    intent: Read metrics for a service type's entities
    question: How do I read metrics for the entities inside a service type?
  - id: post-get-token
    intent: Create a token for a service type's entities
    question: How do I get a token to read metrics for a service type?
  phrasing_ops: 8
  slug: linode-metrics-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Managed Databases is Akamai's fully-managed, high-performance database service. Use these operations to create and manage clusters for MySQL engine databases.
  name: Linode My SQL API
  phrasing_intents:
  - id: get-databases-mysql-config
    intent: List MySQL advanced parameters
    question: Which advanced parameters can I set on a MySQL Managed Database?
  - id: post-databases-mysql-instances
    intent: Create or restore a MySQL Managed Database
    question: How do I provision a new MySQL Managed Database?
  - id: get-databases-mysql-instances
    intent: List MySQL Managed Databases
    question: Which MySQL Managed Databases do I have?
  - id: get-databases-mysql-instance
    intent: Get a MySQL Managed Database
    question: What are the details of one MySQL Managed Database?
  - id: put-databases-mysql-instance
    intent: Update a MySQL Managed Database
    question: Can I resize my MySQL Managed Database cluster?
  - id: delete-databases-mysql-instance
    intent: Delete a MySQL Managed Database
    question: How do I delete a MySQL Managed Database?
  - id: get-databases-mysql-instance-credentials
    intent: Get MySQL Managed Database credentials
    question: Where do I find the root username and password for a MySQL database?
  - id: post-databases-mysql-instance-credentials-reset
    intent: Reset a MySQL Managed Database password
    question: How do I rotate the root password on a MySQL Managed Database?
  phrasing_ops: 12
  slug: linode-mysql-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Review network transfer pricing information.
  name: Linode Network transfer prices API
  phrasing_intents:
  - id: get-network-transfer-prices
    intent: Get network transfer prices
    question: What are the network transfer prices for each region?
  phrasing_ops: 1
  slug: linode-network-transfer-prices-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The NodeBalancer types API from Linode — 1 operation(s) for nodebalancer types.
  name: Linode NodeBalancer types API
  phrasing_intents:
  - id: get-node-balancer-types
    intent: List NodeBalancer types and prices
    question: What NodeBalancer types and prices are available?
  phrasing_ops: 1
  slug: linode-nodebalancer-types-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The Nodes API from Linode — 2 operation(s) for nodes.
  name: Linode Nodes API
  phrasing_intents:
  - id: post-node-balancer-node
    intent: Add a backend node to a NodeBalancer config
    question: How do I add a web server to a NodeBalancer as a backend?
  - id: get-node-balancer-config-nodes
    intent: List backends of a NodeBalancer config
    question: Which machines are backends for a NodeBalancer port?
  - id: get-node-balancer-node
    intent: Get a NodeBalancer backend node
    question: What address and status does a NodeBalancer node have?
  - id: put-node-balancer-node
    intent: Update a NodeBalancer backend node
    question: Can I change the address or weight of an existing NodeBalancer node?
  - id: delete-node-balancer-config-node
    intent: Remove a NodeBalancer backend node
    question: How do I stop a backend server from receiving NodeBalancer traffic?
  phrasing_ops: 5
  slug: linode-nodes-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Review notifications that represent important, often time-sensitive details about your account.
  name: Linode Notifications API
  phrasing_intents:
  - id: get-notifications
    intent: List account notifications
    question: What important account notifications have I received?
  phrasing_ops: 1
  slug: linode-notifications-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: View authorized apps that have been granted access to your account. You can also revoke access for any authorized app.
  name: Linode OAuth apps API
  phrasing_intents:
  - id: get-profile-apps
    intent: List apps with access to my account
    question: Which OAuth apps have access to my Linode account?
  - id: get-profile-app
    intent: Get an authorized app
    question: What scopes and permissions does an authorized app have on my account?
  - id: delete-profile-app
    intent: Revoke an authorized app
    question: How do I revoke an app's token so it can't access my account anymore?
  phrasing_ops: 3
  slug: linode-oauth-apps-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use an OAuth client to allow users (using their Akamai Cloud Computing account) to log in to your own application, and optionally grant your application some amount of access to their Akamai Cloud Com
  name: Linode OAuth clients API
  phrasing_intents:
  - id: post-client
    intent: Create an OAuth client
    question: How do I let users log into my app with their Linode account?
  - id: get-clients
    intent: List my OAuth clients
    question: Which OAuth clients have I registered on my Linode account?
  - id: get-client
    intent: Get details of one OAuth client
    question: What are the redirect URI and status of one specific OAuth client?
  - id: put-client
    intent: Update an OAuth client
    question: Can I change the callback URL on an OAuth client I already created?
  - id: delete-client
    intent: Delete an OAuth client
    question: Can I delete an OAuth client I no longer use?
  - id: post-reset-client-secret
    intent: Reset an OAuth client's secret
    question: How do I rotate the secret of an OAuth client after a leak?
  - id: get-client-thumbnail
    intent: Get an OAuth client's thumbnail
    question: Can I fetch the image shown for my OAuth client?
  - id: put-client-thumbnail
    intent: Upload an OAuth client's thumbnail
    question: How do I upload a logo for my OAuth client?
  phrasing_ops: 8
  slug: linode-oauth-clients-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: View and update user preferences tied to OAuth clients.
  name: Linode OAuth preferences API
  phrasing_intents:
  - id: get-user-preferences
    intent: Get a user's OAuth preferences
    question: What font size or display name preferences does the current user have stored?
  - id: put-user-preferences
    intent: Update a user's OAuth preferences
    question: How do I change a user's font size or display name preference?
  phrasing_ops: 2
  slug: linode-oauth-preferences-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The Marketplace offers the Partner referrals program. This is a new space for Akamai qualified partners to offer their products to Cloud Manager customers.
  name: Linode Partner referrals API
  phrasing_intents:
  - id: post-marketplace-contact
    intent: Request access to a Marketplace partner product
    question: How does an Akamai customer request access to a third-party product through Marketplace?
  phrasing_ops: 1
  slug: linode-partner-referrals-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to review and manage the payment method you've set up to pay your invoices.
  name: Linode Payment methods API
  phrasing_intents:
  - id: post-payment-method
    intent: Add a payment method to my account
    question: How do I add a credit card to pay my Linode bills?
  - id: get-payment-methods
    intent: List payment methods
    question: Which credit cards and payment methods are on file for my account?
  - id: get-payment-method
    intent: View a single payment method
    question: What card details are on file for one specific payment method?
  - id: delete-payment-method
    intent: Deactivate a payment method
    question: How do I remove an old card from my account?
  - id: post-make-payment-method-default
    intent: Make a payment method the default
    question: How do I set a different card as my automatic payment method?
  phrasing_ops: 5
  slug: linode-payment-methods-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to view current payment due information and make a payment.
  name: Linode Payments API
  phrasing_intents:
  - id: post-credit-card
    intent: Add or edit a credit card (deprecated)
    question: How do I add a credit card to my account and make it the default?
  - id: post-payment
    intent: Make a payment to my account
    question: How do I pay an amount onto my account balance?
  - id: get-payments
    intent: List account payments
    question: What payments have been made against my account?
  - id: post-pay-pal-payment
    intent: Stage a PayPal payment (deprecated)
    question: Can I pay onto my account from PayPal by staging a payment first?
  - id: post-execute-pay-pal-payment
    intent: Execute a staged PayPal payment
    question: How do I confirm a PayPal payment I already staged?
  - id: get-payment
    intent: Get an account payment by ID
    question: What are the details of one specific payment on my account?
  phrasing_ops: 6
  slug: linode-payments-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Manage personal access tokens for your user account. Personal access tokens can be used for authentication with the Linode API.
  name: Linode Personal access tokens API
  phrasing_intents:
  - id: post-personal-access-token
    intent: Create a personal access token
    question: How do I generate a new personal access token for the API?
  - id: get-personal-access-tokens
    intent: List my personal access tokens
    question: Which personal access tokens are currently active for my Linode user?
  - id: get-personal-access-token
    intent: Get a single personal access token
    question: What are the details of one specific personal access token?
  - id: put-personal-access-token
    intent: Update a personal access token
    question: How do I rename an existing personal access token?
  - id: delete-personal-access-token
    intent: Revoke a personal access token
    question: How do I invalidate a leaked personal access token?
  phrasing_ops: 5
  slug: linode-personal-access-tokens-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Operations to verify and delete the phone number associated with your user account, which is used to send SMS messages as a form of two-factor authentication (2FA).
  name: Linode Phone number API
  phrasing_intents:
  - id: post-profile-phone-number
    intent: Send an SMS verification code to a phone number
    question: How do I get a code sent to my phone number for account verification?
  - id: delete-profile-phone-number
    intent: Remove my verified phone number
    question: How do I stop receiving SMS messages after my phone number is verified?
  - id: post-profile-phone-number-verify
    intent: Confirm a phone verification code
    question: How do I confirm the SMS code I received to finish verifying my phone number?
  phrasing_ops: 3
  slug: linode-phone-number-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Managed Databases is Akamai's fully-managed, high-performance database service. Use these operations to create and manage clusters for PostgreSQL engine databases.
  name: Linode Postgre SQL API
  phrasing_intents:
  - id: get-databases-postgresql-config
    intent: List PostgreSQL advanced parameters
    question: Which advanced parameters can I set on my PostgreSQL Managed Database?
  - id: post-databases-postgre-sql-instances
    intent: Create or restore a PostgreSQL Managed Database
    question: How do I provision a new PostgreSQL Managed Database?
  - id: get-databases-postgre-sql-instances
    intent: List PostgreSQL managed databases
    question: Which PostgreSQL managed databases exist in my account?
  - id: get-databases-postgre-sql-instance
    intent: Get a PostgreSQL managed database
    question: What are the details of one managed PostgreSQL database?
  - id: put-databases-postgre-sql-instance
    intent: Update a PostgreSQL managed database
    question: How do I resize a managed PostgreSQL database cluster?
  - id: delete-databases-postgre-sql-instance
    intent: Delete a PostgreSQL managed database
    question: How do I delete a managed PostgreSQL database?
  - id: post-databases-postgre-sql-conn-pools
    intent: Create a connection pool for a PostgreSQL database
    question: How do I add a PGBouncer connection pool to a managed PostgreSQL database?
  - id: get-databases-postgre-sql-conn-pools
    intent: List connection pools for a PostgreSQL database
    question: Which PGBouncer connection pools exist for a managed PostgreSQL database?
  phrasing_ops: 17
  slug: linode-postgresql-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The Prefix Lists API from Linode — 3 operation(s) for prefix lists.
  name: Linode Prefix Lists API
  phrasing_intents:
  - id: get-expanded-firewall-rules
    intent: List firewall rules with expanded Prefix Lists
    question: How do I see the actual IPs and CIDRs behind the Prefix Lists in a firewall's rules?
  - id: get-prefixlists
    intent: List Prefix Lists
    question: Which Prefix Lists exist for my Cloud Firewall rules?
  - id: get-prefixlist
    intent: Get a single Prefix List
    question: What CIDRs are in one particular Prefix List?
  phrasing_ops: 3
  slug: linode-prefix-lists-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: View a history of successful logins to your Linode account.
  name: Linode Profile logins API
  phrasing_intents:
  - id: get-profile-logins
    intent: List recent successful account logins
    question: Who has logged in to my account over the last 90 days?
  - id: get-profile-login
    intent: Get one successful login
    question: What time and IP did a specific login use?
  phrasing_ops: 2
  slug: linode-profile-logins-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to manage any promotional codes you've been granted for special offers.
  name: Linode Promo credits API
  phrasing_intents:
  - id: post-promo-credit
    intent: Add an expiring promo credit
    question: Can I add a promo credit to an account that is older than 90 days?
  phrasing_ops: 1
  slug: linode-promo-credits-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Quotas are limits related to your resource usage in Object Storage. Use these operations to review and manage your Object Storage quotas.
  name: Linode Quotas API
  phrasing_intents:
  - id: get-object-storage-global-quotas
    intent: List Object Storage global quotas
    question: What is my account's maximum number of Object Storage access keys?
  - id: get-object-storage-global-quota
    intent: Get one Object Storage global quota
    question: What does a specific global Object Storage quota limit?
  - id: get-object-storage-global-quota-usage
    intent: Get usage of an Object Storage global quota
    question: How close am I to my global Object Storage quota?
  - id: get-object-storage-quotas
    intent: List Object Storage quotas
    question: Which Object Storage quotas apply to my account and have overrides?
  - id: get-object-storage-quota
    intent: Get one Object Storage quota
    question: How many buckets am I allowed to create on a single endpoint?
  - id: get-object-storage-quota-usage
    intent: Get Object Storage quota usage
    question: How many of a quota's resources are already in use on an endpoint?
  phrasing_ops: 6
  slug: linode-quotas-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to create and view replies to correspondence for your support tickets.
  name: Linode Replies API
  phrasing_intents:
  - id: post-ticket-reply
    intent: Reply to a support ticket
    question: How do I answer a support ticket on my account?
  - id: get-ticket-replies
    intent: List a support ticket's replies
    question: What has been said so far on a Linode support ticket?
  phrasing_ops: 2
  slug: linode-replies-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The Reserved IPs API from Linode — 3 operation(s) for reserved ips.
  name: Linode Reserved IPs API
  phrasing_intents:
  - id: post-reserved-ip
    intent: Reserve a public IPv4 address
    question: How do I reserve a public IP that stays the same when I rebuild my Linode?
  - id: get-reserved-ips
    intent: List reserved IP addresses
    question: Which public IPv4 addresses on my account are reserved?
  - id: get-reserved-ip-types
    intent: Get reserved IP pricing
    question: How much does a reserved IPv4 address cost?
  - id: get-reserved-ip
    intent: Get a reserved IP address
    question: What's the status of a reserved IP on my account?
  - id: put-reserved-ip
    intent: Replace tags on a reserved IP
    question: How do I change the tags on a reserved IP?
  - id: delete-reserved-ip
    intent: Unreserve an IP address
    question: How do I remove a reserved IP I no longer need?
  phrasing_ops: 6
  slug: linode-reserved-ips-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Add and manage locks on your Akamai Cloud resources to prevent you from inadvertently deleting them.
  name: Linode Resource locks API
  phrasing_intents:
  - id: post-resource-lock
    intent: Lock a resource from deletion
    question: How do I prevent accidentally deleting a Linode?
  - id: get-resource-locks
    intent: List resource locks
    question: Which resources are locked in my account?
  - id: get-resource-lock
    intent: Get a resource lock
    question: What does one resource lock cover and when does it expire?
  - id: delete-resource-lock
    intent: Remove a resource lock
    question: How do I unlock a resource that was locked?
  phrasing_ops: 4
  slug: linode-resource-locks-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to view information about available beta programs. You can sign up to participate in one of these programs using the [Enroll in a Beta program](https://techdocs.akamai.com/linode-
  name: Linode Review Beta programs API
  phrasing_intents:
  - id: get-beta-programs
    intent: List active beta programs
    question: Which beta programs are currently active?
  - id: get-beta-program
    intent: Get details of a beta program
    question: What are the details of a specific Linode beta program?
  phrasing_ops: 2
  slug: linode-review-beta-programs-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: View and configure security questions for your user account. Security questions can be used to help verify your identity when contacting Akamai Support.
  name: Linode Security questions API
  phrasing_intents:
  - id: post-security-questions
    intent: Answer or reset my security questions
    question: How do I set answers to the security questions on my Linode profile?
  - id: get-security-questions
    intent: List my profile's security questions
    question: What security questions are set on my Linode profile?
  phrasing_ops: 2
  slug: linode-security-questions-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to manage transfer requests for specific Akamai Cloud Computing services. For example, you could request a service transfer to move a Linode from one region to another. Service tr
  name: Linode Service transfers API
  phrasing_intents:
  - id: post-service-transfer
    intent: Request a service transfer
    question: How do I transfer my Linode instances to another account?
  - id: get-service-transfers
    intent: List service transfers
    question: Which services have been transferred to or from my account?
  - id: get-service-transfer
    intent: Get a service transfer request
    question: What are the details of a service transfer I requested?
  - id: delete-service-transfer
    intent: Cancel a service transfer
    question: How do I cancel a service transfer I requested?
  - id: post-accept-service-transfer
    intent: Accept a service transfer
    question: How do I accept a service transfer request sent to my account?
  phrasing_ops: 5
  slug: linode-service-transfers-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Manage SSH keys for your user account. When creating a Linode, you can choose to have one or more SSH keys automatically added to the new Linode for secure access.
  name: Linode SSH keys API
  phrasing_intents:
  - id: post-add-ssh-key
    intent: Add an SSH key to my profile
    question: How do I add my public SSH key so I can log in to Linodes?
  - id: get-ssh-keys
    intent: List my SSH keys
    question: Which SSH keys are stored on my account?
  - id: get-ssh-key
    intent: Get one SSH key
    question: Can I view the public key and label for a specific SSH key?
  - id: put-ssh-key
    intent: Rename an SSH key
    question: Can I relabel an existing SSH key without changing anything else?
  - id: delete-ssh-key
    intent: Delete an SSH key from my profile
    question: How do I remove an SSH key from my account?
  phrasing_ops: 5
  slug: linode-ssh-keys-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to open, view, and close support tickets, when you need assistance from Akamai.
  name: Linode Support tickets API
  phrasing_intents:
  - id: post-ticket
    intent: Open a support ticket
    question: How do I open a ticket with Linode support about a problem with a specific VM?
  - id: get-tickets
    intent: List my support tickets
    question: Which support tickets have I opened recently?
  - id: get-ticket
    intent: Get a support ticket
    question: What is the status and response history of one support ticket?
  - id: post-close-ticket
    intent: Close a support ticket
    question: How do I close a support ticket I opened?
  phrasing_ops: 4
  slug: linode-support-tickets-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The Templates API from Linode — 2 operation(s) for templates.
  name: Linode Templates API
  phrasing_intents:
  - id: get-firewall-templates
    intent: List firewall templates
    question: What firewall templates come with default protection rules for VPC and public interfaces?
  - id: get-firewall-template
    intent: Get a firewall template
    question: What rules does the public interface firewall template allow?
  phrasing_ops: 2
  slug: linode-templates-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: View details about trusted devices associated with your user account. If needed, you can revoke a trusted device so any future login attempts from that device will go through the full authentication p
  name: Linode Trusted devices API
  phrasing_intents:
  - id: get-devices
    intent: List trusted browser devices
    question: Which browsers have a Remember Me session on my account?
  - id: get-trusted-device
    intent: View one trusted device
    question: When did a particular trusted device sign in, and where was it from?
  - id: delete-trusted-device
    intent: Revoke a trusted device
    question: How do I force a browser to sign in again?
  phrasing_ops: 3
  slug: linode-trusted-devices-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The Two-factor authentication (2FA) API from Linode — 4 operation(s) for two-factor authentication (2fa).
  name: Linode Two-factor authentication (2FA) API
  phrasing_intents:
  - id: get-tfa-optional-users
    intent: List users who can opt out of 2FA
    question: Which users on my account are allowed to turn off two-factor authentication?
  - id: put-tfa-optional-users
    intent: Set users for whom 2FA is optional
    question: How do I let certain users opt out of required 2FA?
  - id: post-tfa-disable
    intent: Disable two-factor authentication
    question: How do I turn off two-factor authentication for my own account?
  - id: post-tfa-enable
    intent: Generate a secret for two-factor authentication
    question: How do I get a secret key to set up two-factor authentication?
  - id: post-tfa-confirm
    intent: Confirm and enable two-factor authentication
    question: How do I finish setting up two-factor authentication?
  phrasing_ops: 5
  slug: linode-two-factor-authentication-2fa-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Users are individuals on your account that you set up to perform specific tasks. Use these operations to view and manage users, including giving them various levels of access to the services on your a
  name: Linode Users API
  phrasing_intents:
  - id: post-user
    intent: Create an account user
    question: How do I add a new person to my account with restricted access?
  - id: get-users
    intent: List account users
    question: Which users have access to my account, and who is restricted?
  - id: get-user
    intent: Get a user's details
    question: What role and last login time does a specific user have?
  - id: put-user
    intent: Update a user's access level
    question: Can I change a user from unrestricted to restricted access?
  - id: delete-user
    intent: Delete a user from the account
    question: How do I revoke someone's access to the account by deleting their user?
  - id: get-user-grants
    intent: List a user's grants (deprecated)
    question: What grants did the deprecated grants list show for a user?
  - id: put-user-grants
    intent: Update a user's grants (deprecated)
    question: Can I grant a restricted user access to a new Linode or domain with the deprecated grants update?
  phrasing_ops: 7
  slug: linode-users-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Managed Databases is Akamai's fully-managed, high-performance database service. Use these operations to create and manage clusters for Valkey engine databases.
  name: Linode Valkey API
  phrasing_intents:
  - id: get-databases-valkey-config
    intent: List Valkey database advanced parameters
    question: Which advanced parameters can I set on a Valkey managed database?
  - id: post-databases-valkey-instances
    intent: Create or restore a Valkey database
    question: How do I create a new Valkey Managed Database?
  - id: get-databases-valkey-instances
    intent: List Valkey managed databases
    question: Which Valkey managed databases do I have in my account?
  - id: get-databases-valkey-instance
    intent: Get one Valkey managed database
    question: What are the details of a single Valkey managed database?
  - id: put-databases-valkey-instance
    intent: Update a managed Valkey database
    question: Can I resize my managed Valkey database or change its region?
  - id: delete-databases-valkey-instance
    intent: Delete a managed Valkey database
    question: Can I delete a managed Valkey database from my account?
  - id: get-databases-valkey-instance-credentials
    intent: Get credentials for a managed Valkey database
    question: Where can I find the root username and password for a managed Valkey database?
  - id: post-databases-valkey-instance-credentials-reset
    intent: Reset credentials for a managed Valkey database
    question: Can I rotate the root password of a managed Valkey database?
  phrasing_ops: 12
  slug: linode-valkey-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The VLANs API from Linode — 2 operation(s) for vlans.
  name: Linode VLANs API
  phrasing_intents:
  - id: get-vlans
    intent: List VLANs
    question: Which VLANs exist on my account and where are they?
  - id: delete-vlan
    intent: Delete a legacy VLAN
    question: How do I delete a VLAN that a Linode still uses?
  phrasing_ops: 2
  slug: linode-vlans-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use these operations to review the available Block Storage volume types, including pricing.
  name: Linode Volume types API
  phrasing_intents:
  - id: get-volume-types
    intent: List block storage volume types and prices
    question: What sizes and prices are available for block storage volumes?
  phrasing_ops: 1
  slug: linode-volume-types-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: Use the VPC subnet endpoints to view, create, and manage Virtual Private Cloud (VPC) subnet resources.
  name: Linode VPC subnets API
  phrasing_intents:
  - id: post-vpc-subnet
    intent: Create a subnet in a VPC
    question: How do I carve out a new subnet inside an existing VPC?
  - id: get-vpc-subnets
    intent: List subnets of a VPC
    question: Which subnets sit inside a VPC?
  - id: get-vpc-subnet
    intent: Get one VPC subnet
    question: What are the details of one specific subnet in a VPC?
  - id: put-vpc-subnet
    intent: Rename a VPC subnet
    question: Can I relabel a subnet inside a VPC?
  - id: delete-vpc-subnet
    intent: Delete a VPC subnet
    question: What do I need to remove before deleting a VPC subnet?
  phrasing_ops: 5
  slug: linode-vpc-subnets-api
- baseURL: https://api.linode.com
  baseurl_source: contract
  description: The Rulesets API from Linode — 2 operation(s) for rulesets.
  name: Linode Rulesets API
  phrasing_intents:
  - id: post-ruleset
    intent: Create a firewall rule set
    question: How do I group firewall rules into a reusable set?
  - id: get-rulesets
    intent: List network firewall rule sets
    question: Which inbound and outbound rule sets control my cloud firewalls?
  - id: get-ruleset
    intent: Get a firewall rule set
    question: What rules are in a particular rule set?
  - id: put-ruleset
    intent: Update a firewall rule set
    question: How do I rename or change the rules of a rule set?
  - id: delete-ruleset
    intent: Delete a firewall rule set
    question: How do I remove a rule set I no longer use?
  phrasing_ops: 5
  slug: linode-rulesets-api
- baseURL: https://api.linode.com
  baseurl_source: declared
  description: Use these operations to manage the username and password values used to access your MySQL or PostgreSQL Managed Database.
  name: Linode Credentials API
  phrasing_intents:
  - id: get-databases-mysql-instance-credentials
    intent: Get MySQL database root credentials
    question: What is the root username and password for my MySQL Managed Database?
  - id: post-databases-mysql-instance-credentials-reset
    intent: Reset MySQL database root password
    question: How do I rotate the root password on a MySQL Managed Database?
  - id: get-databases-postgre-sql-instance-credentials
    intent: Get PostgreSQL database root credentials
    question: What is the root username and password for my PostgreSQL Managed Database?
  - id: post-databases-postgre-sql-instance-credentials-reset
    intent: Reset PostgreSQL database root password
    question: How do I reset the root password on a PostgreSQL Managed Database?
  phrasing_ops: 4
  slug: linode-credentials-api
- baseURL: https://api.linode.com
  baseurl_source: declared
  description: Use these operations to view the SSL CA certificate for an accessible MySQL or PostgreSQL Managed Database
  name: Linode SSL certificates API
  phrasing_intents:
  - id: get-databases-mysql-instance-ssl
    intent: Get a MySQL database's SSL certificate
    question: Where do I get the CA certificate for a MySQL Managed Database?
  - id: get-databases-postgresql-instance-ssl
    intent: Get a PostgreSQL database's SSL certificate
    question: What CA certificate do I use to connect to a PostgreSQL Managed Database?
  phrasing_ops: 2
  slug: linode-ssl-certificates-api
artifact_total: 340
collections:
- collection_type: open
  name: Linode API v4 Account API
  slug: open-linode-account-api
- collection_type: open
  name: Linode API v4
  slug: open-linode-api-v4
- collection_type: open
  name: Linode API v4 Account Databases API
  slug: open-linode-databases-api
- collection_type: open
  name: Linode API v4 Account Domains API
  slug: open-linode-domains-api
- collection_type: open
  name: Linode API v4 Account Images API
  slug: open-linode-images-api
- collection_type: open
  name: Linode API v4 Account Linode Instances API
  slug: open-linode-linode-instances-api
- collection_type: open
  name: Linode API v4 Account Linode Kubernetes Engine (LKE) API
  slug: open-linode-linode-kubernetes-engine-lke-api
- collection_type: open
  name: Linode API v4 Account Longview API
  slug: open-linode-longview-api
- collection_type: open
  name: Linode API v4 Account Managed API
  slug: open-linode-managed-api
- collection_type: open
  name: Linode API v4 Account Networking API
  slug: open-linode-networking-api
- collection_type: open
  name: Linode API v4 Account NodeBalancers API
  slug: open-linode-nodebalancers-api
- collection_type: open
  name: Linode API v4 Account Object Storage API
  slug: open-linode-object-storage-api
- collection_type: open
  name: Linode API v4 Account Placement Groups API
  slug: open-linode-placement-groups-api
- collection_type: open
  name: Linode API v4 Account Profile API
  slug: open-linode-profile-api
- collection_type: open
  name: Linode API v4 Account Regions API
  slug: open-linode-regions-api
- collection_type: open
  name: Linode API v4 Account StackScripts API
  slug: open-linode-stackscripts-api
- collection_type: open
  name: Linode API v4 Account Support API
  slug: open-linode-support-api
- collection_type: open
  name: Linode API v4 Account Tags API
  slug: open-linode-tags-api
- collection_type: open
  name: Linode API v4 Account Volumes API
  slug: open-linode-volumes-api
- collection_type: open
  name: Linode API v4 Account VPCs API
  slug: open-linode-vpcs-api
common:
- group: design
  href: https://artifacts.apis.io/linode/rules/linode-rules.yml
  title: ''
  type: Spectral
  url: rules/linode-rules.yml
- group: design
  href: https://artifacts.apis.io/linode/rules/linode-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/linode-jsonschema-spectral-rules.yml
- group: other
  href: https://artifacts.apis.io/linode/hosts/linode-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linode-hosts.yml
- group: build
  href: https://artifacts.apis.io/linode/integrations/linode-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/linode-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/linode/vendors/linode-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linode-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://api.linode.com/v4/linode/types
- group: other
  href: https://artifacts.apis.io/linode/capabilities/linode-capability-edges.yml
  title: Linode Business Capability Map
  type: CapabilityMap
  url: capabilities/linode-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/linode/agentic-access/linode-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linode-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/linode/security/linode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linode-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/linode/authentication/linode-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linode-authentication.yml
- group: auth
  href: https://artifacts.apis.io/linode/scopes/linode-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/linode-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/linode
- group: design
  href: https://artifacts.apis.io/linode/json-ld/linode-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/linode-context.jsonld
- group: docs
  href: https://artifacts.apis.io/linode/json-schema/linode-instance-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/linode-instance-schema.json
- group: company
  title: ''
  type: Website
  url: https://www.linode.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://techdocs.akamai.com/linode-api/reference/api
- group: docs
  title: ''
  type: Documentation
  url: https://techdocs.akamai.com/linode-api/
- group: docs
  title: ''
  type: APIReference
  url: https://techdocs.akamai.com/linode-api/reference/api
- group: start
  title: ''
  type: GettingStarted
  url: https://techdocs.akamai.com/linode-api/reference/get-started
- group: start
  title: ''
  type: SignUp
  url: https://login.linode.com/signup
- group: start
  title: ''
  type: Login
  url: https://login.linode.com/login
- group: start
  title: ''
  type: Console
  url: https://cloud.linode.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/linode
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/linode/linode-api-openapi
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/linode/linode-cli/issues
- group: commercial
  title: ''
  type: License
  url: https://github.com/linode/linode-api-openapi/blob/main/LICENSE
- group: operate
  title: ''
  type: StatusPage
  url: https://status.linode.com/
- group: build
  href: https://artifacts.apis.io/linode/packages/linode-packages.yml
  title: ''
  type: Packages
  url: packages/linode-packages.yml
- group: build
  href: https://artifacts.apis.io/linode/packages/linode-packages.yml
  title: ''
  type: SDKs
  url: packages/linode-packages.yml
- group: agent
  href: https://artifacts.apis.io/linode/well-known/linode-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linode-well-known.yml
- group: agent
  href: https://artifacts.apis.io/linode/mcp/linode-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linode-mcp.yml
- group: build
  href: https://artifacts.apis.io/linode/mcp/linode-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/linode-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/linode/conformance/linode-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linode-conformance.yml
- group: design
  href: https://artifacts.apis.io/linode/errors/linode-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/linode-problem-types.yml
- group: design
  href: https://artifacts.apis.io/linode/lifecycle/linode-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linode-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/linode/lifecycle/linode-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/linode-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/linode/security/linode-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/linode-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/linode/security/linode-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/linode-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/linode/conventions/linode-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linode-conventions.yml
- group: operate
  href: https://artifacts.apis.io/linode/changelog/linode-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/linode-changelog.yml
- group: build
  href: https://artifacts.apis.io/linode/cli/linode-cli.yml
  title: ''
  type: CLI
  url: cli/linode-cli.yml
- group: design
  href: https://artifacts.apis.io/linode/data-model/linode-data-model.yml
  title: ''
  type: DataModel
  url: data-model/linode-data-model.yml
- group: agent
  href: https://artifacts.apis.io/linode/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/linode/plans/linode-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linode-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/linode/rate-limits/linode-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linode-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/linode/finops/linode-finops.yml
  title: ''
  type: FinOps
  url: finops/linode-finops.yml
- group: design
  href: https://artifacts.apis.io/linode/vocabulary/linode-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/linode-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/linode/json-structure/linode-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/linode-structure.json
- group: design
  href: https://artifacts.apis.io/linode/rules/linode-jsonschema-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/linode-jsonschema-spectral-rules.yml
created: '2026-05-04'
description: 'Linode — operating as Akamai Cloud since Akamai''s acquisition, with the Linode brand retained on the API, the CLI and the developer surface — is a cloud infrastructure provider offering virtual compute instances, GPU and accelerated plans, managed Kubernetes (LKE), S3-compatible Object Storage, Block Storage volumes, NodeBalancers, VPCs, Cloud Firewalls, managed MySQL/PostgreSQL/Valkey databases and DNS hosting. The Linode API v4 is a single cohesive REST surface at api.linode.com/v4 covering all of it: 358 paths and 539 operations in the first-party OpenAPI, documented at techdocs.akamai.com, with a generated CLI, first-party SDKs in Python, Go and TypeScript, a Terraform provider and an official read-only MCP server. Its price book is published as an unauthenticated API, so a stack can be costed with no account at all.'
features:
- Nanode 1 GB at $5/mo (smallest plan)
- Shared CPU 4 GB at $20/mo (most popular)
- Dedicated CPU 4 GB at $36/mo
- High Memory from $60/mo
- GPU (NVIDIA Blackwell) from ~$1.50/hr
- Distributed Compute Regions (200+ edge locations)
- Hourly billing capped at monthly rate
- 'API v4: 800 req/2-min default'
- 'Linode create/boot: 25 req/min'
- 'Object Storage (S3-compatible): $5/250 GB'
- 'NodeBalancer (load balancer): $10/mo'
- 'Backups: $2-$60/mo'
- 'Linode Kubernetes Engine (LKE): control plane free'
- Managed Databases (Postgres, MySQL, MongoDB)
- Personal access tokens (PATs)
- Now Akamai Cloud Computing (Linode brand retired)
finops:
- has_sources: true
  method: derived
  name: Linode Finops
  primary_unit: hourly
  service_category: ''
  slug: linode-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/linode.png
json_schemas:
- name: Account
  property_count: 14
  slug: linode-account
- name: Backup
  property_count: 8
  slug: linode-backup
- name: BackupResponse
  property_count: 2
  slug: linode-backupresponse
- name: DatabaseRequest
  property_count: 2
  slug: linode-database-request
- name: Database
  property_count: 13
  slug: linode-database
- name: DatabaseRequest
  property_count: 2
  slug: linode-databaserequest
- name: DomainRecordRequest
  property_count: 7
  slug: linode-domain-record-request
- name: DomainRecord
  property_count: 9
  slug: linode-domain-record
- name: DomainRequest
  property_count: 5
  slug: linode-domain-request
- name: Domain
  property_count: 13
  slug: linode-domain
- name: DomainRecord
  property_count: 9
  slug: linode-domainrecord
- name: DomainRecordRequest
  property_count: 7
  slug: linode-domainrecordrequest
- name: DomainRequest
  property_count: 5
  slug: linode-domainrequest
- name: Event
  property_count: 9
  slug: linode-event
- name: FirewallRequest
  property_count: 3
  slug: linode-firewall-request
- name: Firewall
  property_count: 7
  slug: linode-firewall
- name: FirewallUpdateRequest
  property_count: 3
  slug: linode-firewall-update-request
- name: FirewallRequest
  property_count: 3
  slug: linode-firewallrequest
- name: FirewallRule
  property_count: 6
  slug: linode-firewallrule
- name: FirewallUpdateRequest
  property_count: 3
  slug: linode-firewallupdaterequest
- name: ImageRequest
  property_count: 3
  slug: linode-image-request
- name: Image
  property_count: 11
  slug: linode-image
- name: ImageUpdateRequest
  property_count: 2
  slug: linode-image-update-request
- name: ImageRequest
  property_count: 3
  slug: linode-imagerequest
- name: ImageUpdateRequest
  property_count: 2
  slug: linode-imageupdaterequest
- name: Linode Instance
  property_count: 16
  slug: linode-instance
- name: Invoice
  property_count: 6
  slug: linode-invoice
- name: IPAddress
  property_count: 9
  slug: linode-ipaddress
- name: IPv6Address
  property_count: 5
  slug: linode-ipv6address
- name: IPv6Range
  property_count: 3
  slug: linode-ipv6range
- name: KubernetesVersion
  property_count: 1
  slug: linode-kubernetesversion
- name: LinodeIPAddresses
  property_count: 2
  slug: linode-linode-ipaddresses
- name: LinodeRebuildRequest
  property_count: 7
  slug: linode-linode-rebuild-request
- name: LinodeRequest
  property_count: 14
  slug: linode-linode-request
- name: Linode
  property_count: 17
  slug: linode-linode
- name: LinodeUpdateRequest
  property_count: 4
  slug: linode-linode-update-request
- name: LinodeIPAddresses
  property_count: 2
  slug: linode-linodeipaddresses
- name: LinodeRebuildRequest
  property_count: 7
  slug: linode-linoderebuildrequest
- name: LinodeRequest
  property_count: 14
  slug: linode-linoderequest
- name: LinodeUpdateRequest
  property_count: 4
  slug: linode-linodeupdaterequest
- name: LKEClusterRequest
  property_count: 6
  slug: linode-lkecluster-request
- name: LKECluster
  property_count: 9
  slug: linode-lkecluster
- name: LKEClusterUpdateRequest
  property_count: 4
  slug: linode-lkecluster-update-request
- name: LKEClusterRequest
  property_count: 6
  slug: linode-lkeclusterrequest
- name: LKEClusterUpdateRequest
  property_count: 4
  slug: linode-lkeclusterupdaterequest
- name: LongviewClientRequest
  property_count: 1
  slug: linode-longview-client-request
- name: LongviewClient
  property_count: 7
  slug: linode-longview-client
- name: LongviewClient
  property_count: 7
  slug: linode-longviewclient
- name: LongviewClientRequest
  property_count: 1
  slug: linode-longviewclientrequest
- name: ManagedServiceRequest
  property_count: 8
  slug: linode-managed-service-request
- name: ManagedService
  property_count: 13
  slug: linode-managed-service
- name: ManagedService
  property_count: 13
  slug: linode-managedservice
- name: ManagedServiceRequest
  property_count: 8
  slug: linode-managedservicerequest
- name: NodeBalancerRequest
  property_count: 4
  slug: linode-node-balancer-request
- name: NodeBalancer
  property_count: 11
  slug: linode-node-balancer
- name: NodeBalancerUpdateRequest
  property_count: 3
  slug: linode-node-balancer-update-request
- name: NodePoolRequest
  property_count: 3
  slug: linode-node-pool-request
- name: NodePool
  property_count: 5
  slug: linode-node-pool
- name: NodeBalancer
  property_count: 11
  slug: linode-nodebalancer
- name: NodeBalancerRequest
  property_count: 4
  slug: linode-nodebalancerrequest
- name: NodeBalancerUpdateRequest
  property_count: 3
  slug: linode-nodebalancerupdaterequest
- name: NodePool
  property_count: 5
  slug: linode-nodepool
- name: NodePoolRequest
  property_count: 3
  slug: linode-nodepoolrequest
- name: ObjectStorageBucket
  property_count: 6
  slug: linode-object-storage-bucket
- name: ObjectStorageEndpointList
  property_count: 1
  slug: linode-object-storage-endpoint-list
- name: ObjectStorageKeyRequest
  property_count: 2
  slug: linode-object-storage-key-request
- name: ObjectStorageKey
  property_count: 6
  slug: linode-object-storage-key
- name: ObjectStorageBucket
  property_count: 6
  slug: linode-objectstoragebucket
- name: ObjectStorageEndpointList
  property_count: 1
  slug: linode-objectstorageendpointlist
- name: ObjectStorageKey
  property_count: 6
  slug: linode-objectstoragekey
- name: ObjectStorageKeyRequest
  property_count: 2
  slug: linode-objectstoragekeyrequest
- name: PaginatedDatabaseEngineList
  property_count: 4
  slug: linode-paginated-database-engine-list
- name: PaginatedDatabaseList
  property_count: 4
  slug: linode-paginated-database-list
- name: PaginatedDatabaseTypeList
  property_count: 4
  slug: linode-paginated-database-type-list
- name: PaginatedDomainList
  property_count: 4
  slug: linode-paginated-domain-list
- name: PaginatedDomainRecordList
  property_count: 4
  slug: linode-paginated-domain-record-list
- name: PaginatedImageList
  property_count: 4
  slug: linode-paginated-image-list
- name: PaginatedInvoiceList
  property_count: 4
  slug: linode-paginated-invoice-list
- name: PaginatedIPAddressList
  property_count: 4
  slug: linode-paginated-ipaddress-list
- name: PaginatedLinodeTypeList
  property_count: 4
  slug: linode-paginated-linode-type-list
- name: PaginatedLKEClusterList
  property_count: 4
  slug: linode-paginated-lkecluster-list
- name: PaginatedLongviewClientList
  property_count: 4
  slug: linode-paginated-longview-client-list
- name: PaginatedManagedContactList
  property_count: 4
  slug: linode-paginated-managed-contact-list
- name: PaginatedManagedIssueList
  property_count: 4
  slug: linode-paginated-managed-issue-list
- name: PaginatedManagedServiceList
  property_count: 4
  slug: linode-paginated-managed-service-list
- name: PaginatedNodeBalancerConfigList
  property_count: 4
  slug: linode-paginated-node-balancer-config-list
- name: PaginatedNodeBalancerList
  property_count: 4
  slug: linode-paginated-node-balancer-list
- name: PaginatedObjectStorageBucketList
  property_count: 4
  slug: linode-paginated-object-storage-bucket-list
- name: PaginatedObjectStorageKeyList
  property_count: 4
  slug: linode-paginated-object-storage-key-list
- name: PaginatedVLANList
  property_count: 4
  slug: linode-paginated-vlanlist
- name: PaginatedConfigList
  property_count: 1
  slug: linode-paginatedconfiglist
- name: PaginatedDatabaseEngineList
  property_count: 1
  slug: linode-paginateddatabaseenginelist
- name: PaginatedDatabaseList
  property_count: 1
  slug: linode-paginateddatabaselist
- name: PaginatedDatabaseTypeList
  property_count: 1
  slug: linode-paginateddatabasetypelist
- name: PaginatedDiskList
  property_count: 1
  slug: linode-paginateddisklist
- name: PaginatedDomainList
  property_count: 1
  slug: linode-paginateddomainlist
- name: PaginatedDomainRecordList
  property_count: 1
  slug: linode-paginateddomainrecordlist
- name: PaginatedEventList
  property_count: 1
  slug: linode-paginatedeventlist
- name: PaginatedFirewallList
  property_count: 1
  slug: linode-paginatedfirewalllist
- name: PaginatedImageList
  property_count: 1
  slug: linode-paginatedimagelist
- name: PaginatedInvoiceList
  property_count: 1
  slug: linode-paginatedinvoicelist
- name: PaginatedIPAddressList
  property_count: 1
  slug: linode-paginatedipaddresslist
- name: PaginatedKernelList
  property_count: 1
  slug: linode-paginatedkernellist
- name: PaginatedLinodeList
  property_count: 1
  slug: linode-paginatedlinodelist
- name: PaginatedLinodeTypeList
  property_count: 1
  slug: linode-paginatedlinodetypelist
- name: PaginatedLKEClusterList
  property_count: 1
  slug: linode-paginatedlkeclusterlist
- name: PaginatedLongviewClientList
  property_count: 1
  slug: linode-paginatedlongviewclientlist
- name: PaginatedManagedContactList
  property_count: 1
  slug: linode-paginatedmanagedcontactlist
- name: PaginatedManagedIssueList
  property_count: 1
  slug: linode-paginatedmanagedissuelist
- name: PaginatedManagedServiceList
  property_count: 1
  slug: linode-paginatedmanagedservicelist
- name: PaginatedNodeBalancerConfigList
  property_count: 1
  slug: linode-paginatednodebalancerconfiglist
- name: PaginatedNodeBalancerList
  property_count: 1
  slug: linode-paginatednodebalancerlist
- name: PaginatedNodePoolList
  property_count: 1
  slug: linode-paginatednodepoollist
- name: PaginatedObjectStorageBucketList
  property_count: 1
  slug: linode-paginatedobjectstoragebucketlist
- name: PaginatedObjectStorageKeyList
  property_count: 1
  slug: linode-paginatedobjectstoragekeylist
- name: PaginatedPaymentList
  property_count: 1
  slug: linode-paginatedpaymentlist
- name: PaginatedPlacementGroupList
  property_count: 1
  slug: linode-paginatedplacementgrouplist
- name: PaginatedRegionList
  property_count: 1
  slug: linode-paginatedregionlist
- name: PaginatedSSHKeyList
  property_count: 1
  slug: linode-paginatedsshkeylist
- name: PaginatedStackScriptList
  property_count: 1
  slug: linode-paginatedstackscriptlist
- name: PaginatedSubnetList
  property_count: 1
  slug: linode-paginatedsubnetlist
- name: PaginatedSupportTicketList
  property_count: 1
  slug: linode-paginatedsupportticketlist
- name: PaginatedTagList
  property_count: 1
  slug: linode-paginatedtaglist
- name: PaginatedTokenList
  property_count: 1
  slug: linode-paginatedtokenlist
- name: PaginatedUserList
  property_count: 1
  slug: linode-paginateduserlist
- name: PaginatedVLANList
  property_count: 1
  slug: linode-paginatedvlanlist
- name: PaginatedVolumeList
  property_count: 1
  slug: linode-paginatedvolumelist
- name: PaginatedVPCList
  property_count: 1
  slug: linode-paginatedvpclist
- name: Pagination
  property_count: 3
  slug: linode-pagination
- name: Payment
  property_count: 3
  slug: linode-payment
- name: PaymentRequest
  property_count: 1
  slug: linode-paymentrequest
- name: PlacementGroupRequest
  property_count: 4
  slug: linode-placement-group-request
- name: PlacementGroup
  property_count: 7
  slug: linode-placement-group
- name: PlacementGroup
  property_count: 7
  slug: linode-placementgroup
- name: PlacementGroupRequest
  property_count: 4
  slug: linode-placementgrouprequest
- name: Profile
  property_count: 8
  slug: linode-profile
- name: Region
  property_count: 7
  slug: linode-region
- name: SSHKey
  property_count: 4
  slug: linode-sshkey
- name: SSHKeyRequest
  property_count: 2
  slug: linode-sshkeyrequest
- name: StackScript
  property_count: 12
  slug: linode-stackscript
- name: StackScriptRequest
  property_count: 6
  slug: linode-stackscriptrequest
- name: Subnet
  property_count: 6
  slug: linode-subnet
- name: SubnetRequest
  property_count: 2
  slug: linode-subnetrequest
- name: SupportTicket
  property_count: 8
  slug: linode-supportticket
- name: SupportTicketRequest
  property_count: 8
  slug: linode-supportticketrequest
- name: Tag
  property_count: 1
  slug: linode-tag
- name: TagRequest
  property_count: 5
  slug: linode-tagrequest
- name: Token
  property_count: 6
  slug: linode-token
- name: TokenRequest
  property_count: 3
  slug: linode-tokenrequest
- name: UserRequest
  property_count: 3
  slug: linode-user-request
- name: User
  property_count: 5
  slug: linode-user
- name: UserRequest
  property_count: 3
  slug: linode-userrequest
- name: Volume
  property_count: 11
  slug: linode-volume
- name: VolumeRequest
  property_count: 5
  slug: linode-volumerequest
- name: VolumeUpdateRequest
  property_count: 2
  slug: linode-volumeupdaterequest
- name: VPC
  property_count: 7
  slug: linode-vpc
- name: VPCRequest
  property_count: 4
  slug: linode-vpcrequest
- name: VPCUpdateRequest
  property_count: 2
  slug: linode-vpcupdaterequest
json_structures:
- name: Linode Structure
  property_count: 0
  slug: linode-structure
jsonld:
- class_count: 0
  name: Linode Context
  property_count: 12
  slug: linode-context
layout: provider
mcp_servers:
- description: Akamai publishes one official Model Context Protocol server for Akamai Cloud — the product formerly and still widely known as Linode — at akamai-developers/akamai-cloud-mcp. It is read-only by constru
  name: Akamai Cloud MCP Server
  slug: akamai-cloud-mcp-server
modified: '2026-09-17'
name: Linode
nav: Providers
network: true
overview: 'Linode publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 129 APIs, including Account API, Databases API, Domains API, and 126 more. Tagged areas include Cloud Computing, Infrastructure-as-a-Service, Virtual Machines, Kubernetes, and Object Storage.


  The Linode catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Linode''s developer surface includes pricing, authentication, documentation, API reference, getting-started guide, signup flow, developer console, and 42 more developer resources.'
plans:
- name: Linode Plans Pricing
  plan_count: 9
  slug: linode-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 12
  name: Linode Rate Limits
  slug: linode-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Linode — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: linode-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Linode API Rules
  rule_count: 67
  severity_counts:
    error: 47
    hint: 0
    info: 7
    warn: 13
  slug: linode-rules
scopes:
- name: Linode Scopes
  scope_count: 30
  slug: linode-scopes
  summary_line: 30 scopes · authorizationCode
score:
  band: exemplar
  composite: 68.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 65.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.49
  coverage:
    artifact_dirs: 45
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 76.5
    developer_ergonomics: 66.9
    discoverability: 86.7
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 72.0
      total: 125
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/linode/linode-2026-06-20T184550.png
security:
- kind: authentication
  name: Linode Authentication
  slug: linode-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Linode Domain Security
  slug: linode-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Linode Vulnerability Disclosure
  slug: linode-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 4
skills:
- name: linode-deploy-compute-instance
  slug: linode-deploy-compute-instance
  url: https://artifacts.apis.io/linode/skills/linode-deploy-compute-instance.md
- name: linode-estimate-cost-before-provisioning
  slug: linode-estimate-cost-before-provisioning
  url: https://artifacts.apis.io/linode/skills/linode-estimate-cost-before-provisioning.md
- name: linode-manage-dns-zone
  slug: linode-manage-dns-zone
  url: https://artifacts.apis.io/linode/skills/linode-manage-dns-zone.md
- name: linode-provision-lke-cluster
  slug: linode-provision-lke-cluster
  url: https://artifacts.apis.io/linode/skills/linode-provision-lke-cluster.md
slug: linode
tags:
- Cloud Computing
- Infrastructure-as-a-Service
- Virtual Machines
- Kubernetes
- Object Storage
- Block Storage
- DNS
- Managed Database
- Networking
- GPU
- Load Balancer
- Developer Tools
website: https://www.linode.com/
---
