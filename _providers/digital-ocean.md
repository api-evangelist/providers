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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 896
  human_in_the_loop: 2
  name: Digital Ocean Agentic Access
  operation_count: 1827
  slug: digital-ocean-agentic-access
  summary_line: 1827 operations · 896 acting · 2 human-in-the-loop
api_count: 5
apis:
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: Provides information about your current account.
  name: Digital Ocean Account API
  phrasing_intents:
  - id: getV2Account
    intent: Get my account details
    question: What is my current account balance and billing info?
  - id: getV2AccountKeys
    intent: List my SSH keys
    question: Which SSH keys are registered on my account?
  - id: postV2AccountKeys
    intent: Add an SSH key to my account
    question: How do I add a new SSH key to my account?
  - id: getV2AccountKeysBySshKeyIdentifier
    intent: Get an account SSH key
    question: What is the fingerprint of a specific SSH key on my account?
  - id: putV2AccountKeysBySshKeyIdentifier
    intent: Replace an account SSH key
    question: How do I replace an existing SSH key on my account?
  - id: deleteV2AccountKeysBySshKeyIdentifier
    intent: Delete an account SSH key
    question: How do I remove an SSH key from my account?
  phrasing_ops: 6
  slug: digital-ocean-account-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: Actions are records of events that have occurred on the resources in your account. These can be things like rebooting a Droplet, or transferring an image to a new region. An action object is created e
  name: Digital Ocean Actions API
  phrasing_intents:
  - id: getV2Actions
    intent: List actions on my account
    question: What actions have been taken on my Droplets and other resources?
  - id: getV2ActionsByActionId
    intent: Get one action by ID
    question: How do I check the status of a single action I started?
  phrasing_ops: 2
  slug: digital-ocean-actions-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: 'App Platform is a Platform-as-a-Service (PaaS) offering from DigitalOcean that allows developers to publish code directly to DigitalOcean servers without worrying about the underlying infrastructure. '
  name: Digital Ocean Apps API
  phrasing_intents:
  - id: getV2Apps
    intent: List apps
    question: Which apps have I deployed on App Platform?
  - id: postV2Apps
    intent: Create an app
    question: How do I deploy a new app to App Platform?
  - id: deleteV2AppsById
    intent: Delete an app
    question: How do I delete an app I no longer need?
  - id: getV2AppsById
    intent: Get an app
    question: What is the status of one of my apps?
  - id: putV2AppsById
    intent: Replace an app
    question: How do I overwrite an app's configuration?
  - id: postV2AppsByAppIdRestart
    intent: Restart an app
    question: How do I restart an app without redeploying?
  - id: getV2AppsByAppIdComponentsByComponentNameLogs
    intent: Get component logs
    question: Where can I see the logs for one component of an app?
  - id: getV2AppsByAppIdComponentsByComponentNameExec
    intent: Open a shell to a component
    question: Can I run a shell command inside one component of an app?
  phrasing_ops: 38
  slug: digital-ocean-apps-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: The billing endpoints allow you to retrieve your account balance, invoices and billing history. **Balance:** By sending requests to the `/v2/customers/my/balance` endpoint, you can retrieve the balanc
  name: Digital Ocean Billing API
  phrasing_intents:
  - id: getV2BillingByAccountUrnInsightsByStartDateByEndDate
    intent: Get billing insights for a date range
    question: How much did I spend on DigitalOcean last month?
  phrasing_ops: 1
  slug: digital-ocean-billing-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: 'In order to perform SSL termination on load balancers, DigitalOcean offers two types of [SSL certificate management](https://docs.digitalocean.com/platform/teams/manage-certificates): * **Custom**: Us'
  name: Digital Ocean Certificates API
  phrasing_intents:
  - id: getV2Certificates
    intent: List SSL certificates
    question: Which SSL certificates have I uploaded to DigitalOcean?
  - id: postV2Certificates
    intent: Upload or request an SSL certificate
    question: How do I upload my own SSL certificate to DigitalOcean?
  - id: getV2CertificatesByCertificateId
    intent: Get an SSL certificate
    question: What domains and expiry does a specific certificate cover?
  - id: deleteV2CertificatesByCertificateId
    intent: Delete an SSL certificate
    question: How do I remove a custom certificate I no longer need?
  phrasing_ops: 4
  slug: digital-ocean-certificates-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: DigitalOcean's [managed database service](https://docs.digitalocean.com/products/databases) simplifies the creation and management of highly available database clusters. Currently, it offers support f
  name: Digital Ocean Databases API
  phrasing_intents:
  - id: getV2DatabasesOptions
    intent: List database cluster options
    question: Which database engines and plans can I choose from when creating a cluster?
  - id: getV2Databases
    intent: List database clusters
    question: Which managed database clusters do I have?
  - id: postV2Databases
    intent: Create a database cluster
    question: How do I create a new managed database cluster?
  - id: getV2DatabasesByDatabaseClusterUuid
    intent: Get a database cluster
    question: What are the details of one database cluster?
  - id: deleteV2DatabasesByDatabaseClusterUuid
    intent: Delete a database cluster
    question: How do I delete a managed database cluster?
  - id: getV2DatabasesByDatabaseClusterUuidConfig
    intent: Get a database cluster's configuration
    question: What configuration settings does my database cluster have?
  - id: patchV2DatabasesByDatabaseClusterUuidConfig
    intent: Update a database cluster's configuration
    question: How do I change the configuration of an existing database cluster?
  - id: getV2DatabasesByDatabaseClusterUuidCa
    intent: Get a database cluster's CA certificate
    question: Where do I get the CA certificate for a managed database cluster?
  phrasing_ops: 71
  slug: digital-ocean-databases-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: Domain resources are domain names that you have purchased from a domain name registrar that you are managing through the [DigitalOcean DNS interface](https://docs.digitalocean.com/products/networking/
  name: Digital Ocean Domains API
  phrasing_intents:
  - id: getV2Domains
    intent: List managed domains
    question: Which domains am I managing through DigitalOcean DNS?
  - id: postV2Domains
    intent: Register a new domain
    question: How do I register a new domain name with DigitalOcean?
  - id: getV2DomainsByDomainName
    intent: Get a managed domain
    question: What are the details of one domain I manage?
  - id: deleteV2DomainsByDomainName
    intent: Delete a managed domain
    question: How do I stop managing a domain through DNS?
  - id: getV2DomainsByDomainNameRecords
    intent: List a domain's DNS records
    question: What DNS records exist for one of my domains?
  - id: postV2DomainsByDomainNameRecords
    intent: Add a DNS record to a domain
    question: How do I add a new DNS record to a managed domain?
  - id: getV2DomainsByDomainNameRecordsByDomainRecordId
    intent: Get one DNS record on a domain
    question: What type and value does a specific record on my domain have?
  - id: patchV2DomainsByDomainNameRecordsByDomainRecordId
    intent: Update a DNS record on a domain
    question: How do I change just the value of a DNS record?
  phrasing_ops: 10
  slug: digital-ocean-domains-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: A [Droplet](https://docs.digitalocean.com/products/droplets/) is a DigitalOcean virtual machine. By sending requests to the Droplet endpoint, you can list, create, or delete Droplets. Some of the attr
  name: Digital Ocean Droplets API
  phrasing_intents:
  - id: getV2Droplets
    intent: List my Droplets
    question: Which Droplets do I have running?
  - id: postV2Droplets
    intent: Create a Droplet
    question: How do I spin up a new virtual machine?
  - id: deleteV2Droplets
    intent: Delete Droplets in bulk
    question: Can I delete several Droplets at once?
  - id: getV2DropletsByDropletId
    intent: Get a Droplet
    question: What are the details of one Droplet?
  - id: deleteV2DropletsByDropletId
    intent: Delete a Droplet
    question: How do I delete one Droplet?
  - id: getV2DropletsByDropletIdBackups
    intent: List a Droplet's backups
    question: What backups exist for my Droplet?
  - id: getV2DropletsByDropletIdBackupsPolicy
    intent: Get a Droplet's backup policy
    question: Is automatic backup enabled on my Droplet?
  - id: getV2DropletsBackupsPolicies
    intent: List backup policies for Droplets
    question: What backup policies can I choose for Droplets?
  phrasing_ops: 30
  slug: digital-ocean-droplets-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: '[DigitalOcean Cloud Firewalls](https://docs.digitalocean.com/products/networking/firewalls/) provide the ability to restrict network access to and from a Droplet allowing you to define which ports wil'
  name: Digital Ocean Firewalls API
  phrasing_intents:
  - id: getV2Firewalls
    intent: List firewalls
    question: Which firewalls are configured on my account?
  - id: postV2Firewalls
    intent: Create a firewall
    question: How do I block all traffic to a Droplet except SSH?
  - id: getV2FirewallsByFirewallId
    intent: Get a firewall
    question: What rules does a specific firewall have?
  - id: putV2FirewallsByFirewallId
    intent: Replace a firewall's rules
    question: How do I overwrite all rules on a firewall?
  - id: deleteV2FirewallsByFirewallId
    intent: Delete a firewall
    question: How do I remove a firewall I no longer use?
  - id: postV2FirewallsByFirewallIdDroplets
    intent: Add Droplets to a firewall
    question: How do I protect a new Droplet with an existing firewall?
  - id: deleteV2FirewallsByFirewallIdDroplets
    intent: Detach an app from a firewall
    question: How do I detach an app from a firewall so it no longer obeys the rules?
  - id: postV2FirewallsByFirewallIdTags
    intent: Add tags to a firewall
    question: How do I tag a firewall for cost tracking?
  phrasing_ops: 11
  slug: digital-ocean-firewalls-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: As of 16 June 2022, we have renamed the Floating IP product to [Reserved IPs](https://docs.digitalocean.com/reference/api/api-reference/#tag/Reserved-IPs). The Reserved IP product's endpoints function
  name: Digital Ocean Floating IPs API
  phrasing_intents:
  - id: getV2FloatingIps
    intent: List floating IPs
    question: Which floating IPs do I have in DigitalOcean?
  - id: postV2FloatingIps
    intent: Reserve a floating IP
    question: How do I reserve a new floating IP address?
  - id: getV2FloatingIpsByFloatingIp
    intent: Get a floating IP
    question: What is the status of one floating IP?
  - id: deleteV2FloatingIpsByFloatingIp
    intent: Release a floating IP
    question: How do I release a floating IP I no longer need?
  - id: getV2FloatingIpsByFloatingIpActions
    intent: List actions on a floating IP
    question: What actions have been taken on a floating IP?
  - id: postV2FloatingIpsByFloatingIpActions
    intent: Send an action on a floating IP
    question: How do I attach a floating IP to a droplet?
  - id: getV2FloatingIpsByFloatingIpActionsByActionId
    intent: Get an action on a floating IP
    question: Has a particular floating IP action finished?
  phrasing_ops: 7
  slug: digital-ocean-floating-ips-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: '[Serverless functions](https://docs.digitalocean.com/products/functions) are blocks of code that run on demand without the need to manage any infrastructure. You can develop functions on your local ma'
  name: Digital Ocean Functions API
  phrasing_intents:
  - id: getV2FunctionsNamespaces
    intent: List serverless function namespaces
    question: Which serverless function namespaces exist in my account?
  - id: postV2FunctionsNamespaces
    intent: Create a serverless function namespace
    question: How do I create a new namespace for my Functions?
  - id: getV2FunctionsNamespacesByNamespaceId
    intent: Get a function namespace
    question: What are the details of one Functions namespace?
  - id: deleteV2FunctionsNamespacesByNamespaceId
    intent: Delete a function namespace
    question: How do I delete a Functions namespace?
  - id: getV2FunctionsNamespacesByNamespaceIdTriggers
    intent: List triggers in a function namespace
    question: Which triggers are set up in a Functions namespace?
  - id: postV2FunctionsNamespacesByNamespaceIdTriggers
    intent: Create a trigger in a function namespace
    question: How do I add a trigger to a Functions namespace?
  - id: getV2FunctionsNamespacesByNamespaceIdTriggersByTriggerName
    intent: Get a trigger in a function namespace
    question: What are the details of one trigger in a Functions namespace?
  - id: putV2FunctionsNamespacesByNamespaceIdTriggersByTriggerName
    intent: Replace a trigger in a function namespace
    question: How do I update a trigger in a Functions namespace?
  phrasing_ops: 13
  slug: digital-ocean-functions-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: 'A DigitalOcean [image](https://docs.digitalocean.com/products/images/) can be used to create a Droplet and may come in a number of flavors. Currently, there are five types of images: snapshots, backup'
  name: Digital Ocean Images API
  phrasing_intents:
  - id: getV2Images
    intent: List images
    question: What images are available to create Droplets from?
  - id: postV2Images
    intent: Create an image from a Droplet
    question: How do I save a Droplet as a reusable image?
  - id: getV2ImagesByImageId
    intent: Get an image
    question: What is the name and type of a specific image?
  - id: putV2ImagesByImageId
    intent: Replace an image
    question: Can I overwrite an image's details?
  - id: deleteV2ImagesByImageId
    intent: Delete an image
    question: How do I delete an image I no longer need?
  - id: postV2ImagesByImageIdAccountTransfer
    intent: Transfer an image to another account
    question: How do I share an image with a user on a different account?
  - id: postV2ImagesByImageIdAccountTransferAccept
    intent: Accept an image transfer
    question: How do I accept an image transfer from another account?
  - id: postV2ImagesByImageIdAccountTransferCancel
    intent: Cancel an image transfer
    question: Can I stop an image transfer I started?
  phrasing_ops: 13
  slug: digital-ocean-images-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: '[DigitalOcean Kubernetes](https://docs.digitalocean.com/products/kubernetes/) allows you to quickly deploy scalable and secure Kubernetes clusters. By sending requests to the `/v2/kubernetes/clusters`'
  name: Digital Ocean Kubernetes API
  phrasing_intents:
  - id: getV2KubernetesClusters
    intent: List Kubernetes clusters
    question: Which managed Kubernetes clusters do I have?
  - id: postV2KubernetesClusters
    intent: Create a Kubernetes cluster
    question: How do I spin up a new managed Kubernetes cluster?
  - id: getV2KubernetesClustersByClusterId
    intent: Get a Kubernetes cluster
    question: What version and status is one of my clusters in?
  - id: putV2KubernetesClustersByClusterId
    intent: Replace a Kubernetes cluster
    question: Can I replace a whole cluster's configuration at once?
  - id: deleteV2KubernetesClustersByClusterId
    intent: Delete a Kubernetes cluster
    question: How do I delete a managed Kubernetes cluster?
  - id: getV2KubernetesClustersByClusterIdDestroyWithAssociatedResources
    intent: Get the destroy-with-resources status
    question: Will deleting my cluster also remove its load balancers and volumes?
  - id: deleteV2KubernetesClustersByClusterIdDestroyWithAssociatedResourcesSelective
    intent: Delete a cluster with selective resource removal
    question: Can I delete a cluster and keep some of its resources?
  - id: deleteV2KubernetesClustersByClusterIdDestroyWithAssociatedResourcesDangerous
    intent: Delete a cluster with all resources
    question: How do I delete a cluster and everything attached to it?
  phrasing_ops: 28
  slug: digital-ocean-kubernetes-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: '[DigitalOcean Load Balancers](https://docs.digitalocean.com/products/networking/load-balancers/) provide a way to distribute traffic across multiple Droplets. By sending requests to the `/v2/load_bala'
  name: Digital Ocean Load Balancers API
  phrasing_intents:
  - id: postV2LoadBalancers
    intent: Create a load balancer
    question: How do I set up a load balancer for my Droplets?
  - id: getV2LoadBalancers
    intent: List load balancers
    question: Which load balancers do I have?
  - id: getV2LoadBalancersByLbId
    intent: Get a load balancer
    question: What are the settings of one load balancer?
  - id: putV2LoadBalancersByLbId
    intent: Replace a load balancer's settings
    question: How do I fully replace a load balancer's configuration?
  - id: deleteV2LoadBalancersByLbId
    intent: Delete a load balancer
    question: How do I delete a load balancer I no longer use?
  - id: deleteV2LoadBalancersByLbIdCache
    intent: Clear a load balancer's cache
    question: How do I clear the cache of a load balancer?
  - id: postV2LoadBalancersByLbIdDroplets
    intent: Add Droplets to a load balancer
    question: How do I add Droplets to an existing load balancer?
  - id: deleteV2LoadBalancersByLbIdDroplets
    intent: Remove a Droplet from a load balancer
    question: How do I take one Droplet out of a load balancer?
  phrasing_ops: 10
  slug: digital-ocean-load-balancers-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: The DigitalOcean Monitoring API makes it possible to programmatically retrieve metrics as well as configure alert policies based on these metrics. The Monitoring API can help you gain insight into how
  name: Digital Ocean Monitoring API
  phrasing_intents:
  - id: getV2MonitoringAlerts
    intent: List monitoring alert policies
    question: Which alert policies are configured for my Droplets?
  - id: postV2MonitoringAlerts
    intent: Create a monitoring alert policy
    question: How do I get an alert when a Droplet's CPU goes above a threshold?
  - id: getV2MonitoringAlertsByAlertUuid
    intent: Get a monitoring alert policy
    question: What does one specific alert policy check?
  - id: putV2MonitoringAlertsByAlertUuid
    intent: Replace a monitoring alert policy
    question: How do I overwrite an existing alert policy?
  - id: deleteV2MonitoringAlertsByAlertUuid
    intent: Delete a monitoring alert policy
    question: How do I remove an alert policy I no longer need?
  - id: getV2MonitoringMetricsDropletBandwidth
    intent: Get a Droplet's network bandwidth
    question: How much network bandwidth is my Droplet using?
  - id: getV2MonitoringMetricsDropletCpu
    intent: Get a Droplet's CPU usage
    question: What is my Droplet's CPU usage right now?
  - id: getV2MonitoringMetricsDropletFilesystemFree
    intent: Get free disk space on a Droplet
    question: How much free disk space is left on my Droplet?
  phrasing_ops: 72
  slug: digital-ocean-monitoring-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: 'Projects allow you to organize your resources into groups that fit the way you work. You can group resources (like Droplets, Spaces, load balancers, domains, and floating IPs) in ways that align with '
  name: Digital Ocean Projects API
  phrasing_intents:
  - id: getV2Projects
    intent: List all projects
    question: Which projects have I created?
  - id: postV2Projects
    intent: Create a project
    question: How do I group my resources into a project?
  - id: getV2ProjectsDefault
    intent: Get my default project
    question: Which project is my default?
  - id: putV2ProjectsDefault
    intent: Replace my default project
    question: How do I make a different project my default?
  - id: patchV2ProjectsDefault
    intent: Update my default project
    question: Can I change just the name of my default project?
  - id: getV2ProjectsByProjectId
    intent: Get a project
    question: What are the details of one project?
  - id: putV2ProjectsByProjectId
    intent: Replace a project
    question: How do I overwrite a project's settings?
  - id: patchV2ProjectsByProjectId
    intent: Update a project
    question: Can I rename a project without replacing it?
  phrasing_ops: 13
  slug: digital-ocean-projects-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: Provides information about DigitalOcean data center regions.
  name: Digital Ocean Regions API
  phrasing_intents:
  - id: getV2Regions
    intent: List data center regions
    question: Which data centers can I deploy droplets into?
  phrasing_ops: 1
  slug: digital-ocean-regions-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: As of 16 June 2022, we have renamed the [Floating IP](https://docs.digitalocean.com/reference/api/api-reference/#tag/Floating-IPs) product to Reserved IPs. The Reserved IP product's endpoints function
  name: Digital Ocean Reserved IPs API
  phrasing_intents:
  - id: getV2ReservedIps
    intent: List reserved IPs
    question: Which IP addresses have I reserved for floating use?
  - id: postV2ReservedIps
    intent: Reserve an IP address
    question: How do I reserve a new floating IP address?
  - id: getV2ReservedIpsByReservedIp
    intent: Get a reserved IP
    question: What is the status of one reserved IP?
  - id: deleteV2ReservedIpsByReservedIp
    intent: Release a reserved IP
    question: How do I release a reserved IP address I no longer need?
  - id: getV2ReservedIpsByReservedIpActions
    intent: List actions on a reserved IP
    question: What actions have been taken on a reserved IP?
  - id: postV2ReservedIpsByReservedIpActions
    intent: Perform an action on a reserved IP
    question: Can I attach a reserved IP to a droplet through an action?
  - id: getV2ReservedIpsByReservedIpActionsByActionId
    intent: Get an action on a reserved IP
    question: Was a particular action on my reserved IP completed?
  phrasing_ops: 7
  slug: digital-ocean-reserved-ips-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: The sizes objects represent different packages of hardware resources that can be used for Droplets. When a Droplet is created, a size must be selected so that the correct resources can be allocated. E
  name: Digital Ocean Sizes API
  phrasing_intents:
  - id: getV2Sizes
    intent: List Droplet sizes
    question: What Droplet sizes are available to create a new Droplet?
  phrasing_ops: 1
  slug: digital-ocean-sizes-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: '[Snapshots](https://docs.digitalocean.com/products/snapshots/) are saved instances of a Droplet or a block storage volume, which is reflected in the `resource_type` attribute. In order to avoid proble'
  name: Digital Ocean Snapshots API
  phrasing_intents:
  - id: getV2Snapshots
    intent: List snapshots
    question: Which snapshots have I saved?
  - id: getV2SnapshotsBySnapshotId
    intent: Get a snapshot
    question: How do I look up one snapshot by its ID?
  - id: deleteV2SnapshotsBySnapshotId
    intent: Delete a snapshot
    question: How do I delete a snapshot?
  phrasing_ops: 3
  slug: digital-ocean-snapshots-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: A tag is a label that can be applied to a resource (currently Droplets, Images, Volumes, Volume Snapshots, and Database clusters) in order to better organize or facilitate the lookups and actions on i
  name: Digital Ocean Tags API
  phrasing_intents:
  - id: getV2Tags
    intent: List all tags
    question: What tags have I applied to my resources?
  - id: postV2Tags
    intent: Create a tag
    question: How do I create a tag to group my Droplets?
  - id: getV2TagsByTagId
    intent: Get a tag by ID
    question: How do I look up a single tag by its ID?
  - id: deleteV2TagsByTagId
    intent: Delete a tag
    question: How do I delete a tag I no longer use?
  - id: postV2TagsByTagIdResources
    intent: Add resources to a tag
    question: How do I add a Droplet to an existing tag?
  - id: deleteV2TagsByTagIdResources
    intent: Remove resources from a tag
    question: How do I remove a resource from a tag?
  phrasing_ops: 6
  slug: digital-ocean-tags-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: '[DigitalOcean Uptime Checks](https://docs.digitalocean.com/products/uptime/) provide the ability to monitor your endpoints from around the world, and alert you when they''re slow, unavailable, or SSL c'
  name: Digital Ocean Uptime API
  phrasing_intents:
  - id: getV2UptimeChecks
    intent: List uptime checks
    question: Which uptime checks are monitoring my endpoints?
  - id: postV2UptimeChecks
    intent: Create an uptime check
    question: How do I start monitoring a URL with uptime checks?
  - id: getV2UptimeChecksByCheckId
    intent: Get an uptime check
    question: What URL and interval does a specific uptime check use?
  - id: putV2UptimeChecksByCheckId
    intent: Replace an uptime check
    question: How do I change the URL or interval of an existing uptime check?
  - id: deleteV2UptimeChecksByCheckId
    intent: Delete an uptime check
    question: How do I stop monitoring an endpoint by removing its uptime check?
  - id: getV2UptimeChecksByCheckIdState
    intent: Get an uptime check's state
    question: Is my uptime check currently up or down?
  - id: getV2UptimeChecksByCheckIdAlerts
    intent: List alerts on an uptime check
    question: Which alerts are configured on a given uptime check?
  - id: postV2UptimeChecksByCheckIdAlerts
    intent: Create an alert on an uptime check
    question: How do I add a new alert rule to an uptime check?
  phrasing_ops: 11
  slug: digital-ocean-uptime-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: '[VPC Peerings](https://docs.digitalocean.com/products/networking/vpc/how-to/create-peering/) join two VPC networks with a secure, private connection. This allows resources in those networks to connect'
  name: Digital Ocean VPC Peerings API
  phrasing_intents:
  - id: getV2VpcPeerings
    intent: List VPC peering connections
    question: Which VPC peering connections exist in my account?
  - id: postV2VpcPeerings
    intent: Create a VPC peering connection
    question: How do I peer two VPCs together?
  - id: getV2VpcPeeringsByVpcPeeringId
    intent: Get a VPC peering connection
    question: What are the details of one VPC peering connection?
  - id: patchV2VpcPeeringsByVpcPeeringId
    intent: Update a VPC peering connection
    question: Can I change the settings of an existing VPC peering?
  - id: deleteV2VpcPeeringsByVpcPeeringId
    intent: Delete a VPC peering connection
    question: How do I remove a VPC peering connection?
  phrasing_ops: 5
  slug: digital-ocean-vpc-peerings-api
- baseURL: https://api.digitalocean.com/v2
  baseurl_source: declared
  description: '[VPCs (virtual private clouds)](https://docs.digitalocean.com/products/networking/vpc/) allow you to create virtual networks containing resources that can communicate with each other in full isolation'
  name: Digital Ocean VP Cs API
  phrasing_intents:
  - id: getV2Vpcs
    intent: List VPCs
    question: Which virtual private clouds exist in my account?
  - id: postV2Vpcs
    intent: Create a VPC
    question: How do I create a new virtual private cloud?
  - id: getV2VpcsByVpcId
    intent: Get a VPC
    question: What are the details of one VPC?
  - id: putV2VpcsByVpcId
    intent: Replace a VPC
    question: Can I overwrite a VPC's settings entirely?
  - id: patchV2VpcsByVpcId
    intent: Update a VPC
    question: Can I rename a VPC or change its settings?
  - id: deleteV2VpcsByVpcId
    intent: Delete a VPC
    question: How do I delete a VPC?
  - id: getV2VpcsByVpcIdMembers
    intent: List a VPC's members
    question: Which resources are members of a VPC?
  - id: getV2VpcsByVpcIdPeerings
    intent: List VPC peerings
    question: Which VPC peering connections exist for a VPC?
  phrasing_ops: 21
  slug: digital-ocean-vpcs-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  conformant_ops: 0
  description: The 1 Clicks API from Digital Ocean — 2 operation(s) for 1 clicks.
  name: Digital Ocean 1 Clicks API
  phrasing_intents:
  - id: getV21Clicks
    intent: List 1-click apps
    question: Which 1-click apps are available for my account?
  - id: postV21ClicksKubernetes
    intent: Create a managed Kubernetes 1-Click app
    question: How do I spin up a managed Kubernetes cluster with a single click?
  phrasing_ops: 2
  slug: digital-ocean-1-clicks-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: 'Action Gateway gives AI agents governed access to tools over the Model Context Protocol (MCP). The `/v2/action-gateway` endpoints manage the tool catalog and the resources that control how agents use '
  name: Digital Ocean Action Gateway API
  phrasing_intents:
  - id: getV2ActionGatewayActorsByActorIdLimits
    intent: Get an actor's action gateway limits
    question: What limits are set on an action gateway actor?
  - id: postV2ActionGatewayActorsByActorIdLimits:clear
    intent: Clear an actor's action gateway limits
    question: How do I reset an actor's action gateway limits to zero?
  - id: postV2ActionGatewayActorsByActorIdLimits:set
    intent: Set an actor's action gateway limits
    question: Can I cap how much an action gateway actor can use?
  - id: postV2ActionGatewayConnections
    intent: Create an action gateway connection
    question: How do I add a new connection to the action gateway?
  - id: getV2ActionGatewayConnections
    intent: List action gateway connections
    question: Which action gateway connections are configured?
  - id: getV2ActionGatewayConnectionsById
    intent: Get an action gateway connection
    question: What are the details of one action gateway connection?
  - id: deleteV2ActionGatewayConnectionsById
    intent: Delete an action gateway connection
    question: How do I remove a connection from the action gateway?
  - id: postV2ActionGatewayMcpServers
    intent: Register an MCP server with the action gateway
    question: How do I register a remote MCP server with the action gateway?
  phrasing_ops: 43
  slug: digital-ocean-action-gateway-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Add Ons API from Digital Ocean — 5 operation(s) for add ons.
  name: Digital Ocean Add Ons API
  phrasing_intents:
  - id: getV2AddOnsApps
    intent: List add-on apps
    question: Which add-on apps are available for my account?
  - id: getV2AddOnsAppsByAppSlugMetadata
    intent: Get an add-on app's metadata
    question: What does a specific add-on app offer, like its pricing and features?
  - id: getV2AddOnsSaas
    intent: List SaaS add-on resources
    question: Which SaaS add-on resources are running on my account?
  - id: postV2AddOnsSaas
    intent: Create a SaaS add-on resource
    question: How do I install a SaaS add-on on my account?
  - id: getV2AddOnsSaasByResourceUuid
    intent: Get a SaaS add-on resource
    question: What is the status of one SaaS add-on resource?
  - id: deleteV2AddOnsSaasByResourceUuid
    intent: Delete a SaaS add-on resource
    question: How do I remove a SaaS add-on from my account?
  - id: patchV2AddOnsSaasByResourceUuid
    intent: Update a SaaS add-on resource
    question: Can I change the settings of an existing SaaS add-on?
  - id: patchV2AddOnsSaasByResourceUuidPlan
    intent: Change a SaaS add-on's plan
    question: Can I upgrade or downgrade a SaaS add-on's plan?
  phrasing_ops: 8
  slug: digital-ocean-add-ons-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Agents API from Digital Ocean — 41 operation(s) for agents.
  name: Digital Ocean Agents API
  phrasing_intents:
  - id: getV2AgentsConfigs
    intent: List agent configuration templates
    question: What agent configuration templates are available for my AI agents?
  - id: postV2AgentsConfigs
    intent: Create an agent configuration template
    question: How do I create a reusable template for my AI agents?
  - id: getV2AgentsConfigsByConfigId
    intent: Get an agent configuration template
    question: What does one agent config template contain?
  - id: deleteV2AgentsConfigsByConfigId
    intent: Delete an agent configuration template
    question: How do I remove an agent config template I no longer use?
  - id: postV2AgentsConfigsByConfigIdClone
    intent: Clone an agent configuration template
    question: Can I duplicate an existing agent config template?
  - id: getV2AgentsConfigsByConfigIdSessions
    intent: List sessions using an agent config template
    question: Which agent sessions are using a particular config template?
  - id: getV2AgentsSessions
    intent: List agent sessions
    question: What agent sessions have been run?
  - id: postV2AgentsSessions
    intent: Start a new agent session
    question: How do I start a new agent session?
  phrasing_ops: 54
  slug: digital-ocean-agents-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Approvals API from Digital Ocean — 2 operation(s) for approvals.
  name: Digital Ocean Approvals API
  phrasing_intents:
  - id: postApprovalsSessionBySessionIdByApprovalId
    intent: Approve an action through an approvals session
    question: How do I approve a pending action using its approvals session?
  - id: postApprovalsByApprovalId
    intent: Approve an action by approval ID
    question: How do I approve a pending action by its approval ID?
  phrasing_ops: 2
  slug: digital-ocean-approvals-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Async Invoke API from Digital Ocean — 1 operation(s) for async invoke.
  name: Digital Ocean Async Invoke API
  phrasing_intents:
  - id: postV1AsyncInvoke
    intent: Invoke a function asynchronously
    question: How do I run a function without waiting for it to finish?
  phrasing_ops: 1
  slug: digital-ocean-async-invoke-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Audio API from Digital Ocean — 1 operation(s) for audio.
  name: Digital Ocean Audio API
  phrasing_intents:
  - id: postV1AudioSpeech
    intent: Generate speech from text
    question: How do I turn a text prompt into spoken audio?
  phrasing_ops: 1
  slug: digital-ocean-audio-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Batches API from Digital Ocean — 5 operation(s) for batches.
  name: Digital Ocean Batches API
  phrasing_intents:
  - id: postV1BatchesFiles
    intent: Create a batch of API requests
    question: How do I send a batch of API requests to DigitalOcean?
  - id: postV1Batches
    intent: Submit a batch of API requests
    question: How do I submit a batch of API requests in one call?
  - id: getV1Batches
    intent: List API batches
    question: Which API batches have I submitted?
  - id: getV1BatchesByBatchId
    intent: Get an API batch
    question: What is the status of one API batch?
  - id: getV1BatchesByBatchIdResults
    intent: Get results of an API batch
    question: What were the results of an API batch?
  - id: postV1BatchesByBatchIdCancel
    intent: Cancel an API batch
    question: How do I cancel a batch of API requests?
  phrasing_ops: 6
  slug: digital-ocean-batches-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Byoip Prefixes API from Digital Ocean — 3 operation(s) for byoip prefixes.
  name: Digital Ocean Byoip Prefixes API
  phrasing_intents:
  - id: postV2ByoipPrefixes
    intent: Register a BYOIP prefix
    question: How do I bring my own IP range into DigitalOcean?
  - id: getV2ByoipPrefixes
    intent: List BYOIP prefixes
    question: Which IP prefixes have I registered for bringing my own IP address?
  - id: getV2ByoipPrefixesByByoipPrefixUuid
    intent: Get a BYOIP prefix
    question: What is the status of one registered IP prefix?
  - id: deleteV2ByoipPrefixesByByoipPrefixUuid
    intent: Delete a BYOIP prefix
    question: How do I remove a registered IP prefix?
  - id: patchV2ByoipPrefixesByByoipPrefixUuid
    intent: Update a BYOIP prefix
    question: Can I change the description of a registered IP prefix?
  - id: getV2ByoipPrefixesByByoipPrefixUuidIps
    intent: List IPs in a BYOIP prefix
    question: Which IP addresses are in a registered prefix?
  phrasing_ops: 6
  slug: digital-ocean-byoip-prefixes-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Cdn API from Digital Ocean — 3 operation(s) for cdn.
  name: Digital Ocean Cdn API
  phrasing_intents:
  - id: getV2CdnEndpoints
    intent: List CDN endpoints
    question: Which CDN endpoints are configured on my account?
  - id: postV2CdnEndpoints
    intent: Create a CDN endpoint
    question: How do I create a new CDN endpoint?
  - id: getV2CdnEndpointsByCdnId
    intent: Get one CDN endpoint
    question: What are the settings of a specific CDN endpoint?
  - id: putV2CdnEndpointsByCdnId
    intent: Replace a CDN endpoint
    question: How do I replace the settings of a CDN endpoint?
  - id: deleteV2CdnEndpointsByCdnId
    intent: Delete a CDN endpoint
    question: How do I delete a CDN endpoint?
  - id: deleteV2CdnEndpointsByCdnIdCache
    intent: Purge a CDN endpoint's cache
    question: How do I clear the cached content of a CDN endpoint?
  phrasing_ops: 6
  slug: digital-ocean-cdn-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Code API from Digital Ocean — 1 operation(s) for code.
  name: Digital Ocean Code API
  phrasing_intents:
  - id: postCodeExecute
    intent: Execute code in a temporary environment
    question: How do I run code in a temporary environment without setting up a server?
  phrasing_ops: 1
  slug: digital-ocean-code-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Consent API from Digital Ocean — 2 operation(s) for consent.
  name: Digital Ocean Consent API
  phrasing_intents:
  - id: getV1Consent
    intent: Get the agent consent record
    question: What consent has been given for my agent?
  - id: putV1Consent
    intent: Replace the agent consent record
    question: How do I update the consent record for my agent?
  - id: getV1ConsentByAgentId
    intent: Get consent for an agent
    question: Has a specific agent given consent?
  - id: putV1ConsentByAgentId
    intent: Replace consent for an agent
    question: How do I update consent for one agent?
  phrasing_ops: 4
  slug: digital-ocean-consent-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Customers API from Digital Ocean — 9 operation(s) for customers.
  name: Digital Ocean Customers API
  phrasing_intents:
  - id: getV2CustomersMyBalance
    intent: Check my account balance
    question: How much money is left on my DigitalOcean account?
  - id: getV2CustomersMyPrepaymentConfig
    intent: View my prepayment settings
    question: How do I see my prepayment configuration?
  - id: getV2CustomersMyPrepaymentStatus
    intent: Check my prepayment status
    question: Is prepayment currently on for my account?
  - id: getV2CustomersMyBillingHistory
    intent: List my billing history
    question: What charges and credits have been applied to my account?
  - id: getV2CustomersMyInvoices
    intent: List my invoices
    question: Which invoices have I been billed for?
  - id: getV2CustomersMyInvoicesByInvoiceUuid
    intent: Get one invoice
    question: How do I view a single invoice?
  - id: getV2CustomersMyInvoicesByInvoiceUuidCsv
    intent: Download an invoice as CSV
    question: Can I export an invoice as a CSV file?
  - id: getV2CustomersMyInvoicesByInvoiceUuidPdf
    intent: Download an invoice as PDF
    question: Can I download an invoice as a PDF?
  phrasing_ops: 9
  slug: digital-ocean-customers-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Dedicated Inferences API from Digital Ocean — 9 operation(s) for dedicated inferences.
  name: Digital Ocean Dedicated Inferences API
  phrasing_intents:
  - id: getV2DedicatedInferencesByDedicatedInferenceId
    intent: Get a dedicated inference instance
    question: How do I check the status of one of my dedicated inference instances?
  - id: patchV2DedicatedInferencesByDedicatedInferenceId
    intent: Update a dedicated inference instance
    question: Can I change the size of an existing dedicated inference instance?
  - id: deleteV2DedicatedInferencesByDedicatedInferenceId
    intent: Delete a dedicated inference instance
    question: How do I tear down a dedicated inference instance I no longer need?
  - id: getV2DedicatedInferences
    intent: List dedicated inference instances
    question: Which dedicated inference instances do I have running?
  - id: postV2DedicatedInferences
    intent: Create a dedicated inference instance
    question: How do I spin up a new dedicated inference instance for running models?
  - id: getV2DedicatedInferencesByDedicatedInferenceIdAccelerators
    intent: List accelerators on a dedicated inference
    question: Which accelerators are attached to a dedicated inference instance?
  - id: getV2DedicatedInferencesByDedicatedInferenceIdAcceleratorsByAcceleratorId
    intent: Get one accelerator on a dedicated inference
    question: How do I check the details of a single accelerator on a dedicated inference?
  - id: getV2DedicatedInferencesByDedicatedInferenceIdCa
    intent: Get the certificate authority for a dedicated inference
    question: Where do I get the certificate authority certificate for a dedicated inference?
  phrasing_ops: 13
  slug: digital-ocean-dedicated-inferences-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: Text embedding vectors via `POST /v1/embeddings` on the [Serverless Inference](https://docs.digitalocean.com/reference/api/api-reference/#tag/Serverless-Inference) base URL `https://inference.do-ai.ru
  name: Digital Ocean Embeddings API
  phrasing_intents:
  - id: postV1Embeddings
    intent: Create text embedding vectors
    question: How do I turn a piece of text into vector embeddings?
  phrasing_ops: 1
  slug: digital-ocean-embeddings-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Gen Ai API from Digital Ocean — 96 operation(s) for gen ai.
  name: Digital Ocean Gen Ai API
  slug: digital-ocean-gen-ai-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The DigitalOcean Insights API provides observability resources for monitoring your infrastructure, including alert rules that evaluate metrics, notification channels that deliver alert events, read-on
  name: Digital Ocean Insights API
  phrasing_intents:
  - id: getV2InsightsAlertInstances
    intent: List alert instances
    question: Which alert rules fired in my account recently?
  - id: getV2InsightsAlertInstancesById
    intent: Get one alert instance
    question: What happened when a specific alert fired?
  - id: getV2InsightsAlertRules
    intent: List alert rules
    question: What alert rules are set up for my account?
  - id: postV2InsightsAlertRules
    intent: Create an alert rule
    question: How do I create a new alert rule that watches CPU usage?
  - id: getV2InsightsAlertRulesById
    intent: Get one alert rule
    question: What does a particular alert rule check for?
  - id: putV2InsightsAlertRulesById
    intent: Replace an alert rule
    question: How do I change the condition of an existing alert rule?
  - id: deleteV2InsightsAlertRulesById
    intent: Delete an alert rule
    question: How do I remove an alert rule I no longer need?
  - id: getV2InsightsNotificationChannels
    intent: List notification channels
    question: Which notification channels are set up for alert events?
  phrasing_ops: 28
  slug: digital-ocean-insights-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Messages API from Digital Ocean — 1 operation(s) for messages.
  name: Digital Ocean Messages API
  phrasing_intents:
  - id: postV1Messages
    intent: Send a message to a user
    question: How do I send a private message to another user?
  phrasing_ops: 1
  slug: digital-ocean-messages-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Microvms API from Digital Ocean — 10 operation(s) for microvms.
  name: Digital Ocean Microvms API
  phrasing_intents:
  - id: getV2Microvms
    intent: List microvms
    question: Which microvms do I have running?
  - id: postV2Microvms
    intent: Create a microvm
    question: How do I create a new microvm?
  - id: getV2MicrovmsOptions
    intent: Get microvm options
    question: What options are available when creating a microvm?
  - id: getV2MicrovmsCheckpoints
    intent: List microvm checkpoints
    question: What checkpoints exist for my microvms?
  - id: getV2MicrovmsCheckpointsByCheckpointId
    intent: Get one microvm checkpoint
    question: How do I view a single microvm checkpoint?
  - id: deleteV2MicrovmsCheckpointsByCheckpointId
    intent: Delete a microvm checkpoint
    question: How do I delete a saved microvm checkpoint?
  - id: getV2MicrovmsByMicrovmId
    intent: Get a microvm
    question: How do I look up one microvm by ID?
  - id: deleteV2MicrovmsByMicrovmId
    intent: Delete a microvm
    question: How do I delete a microvm?
  phrasing_ops: 13
  slug: digital-ocean-microvms-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Models API from Digital Ocean — 1 operation(s) for models.
  name: Digital Ocean Models API
  phrasing_intents:
  - id: getV1Models
    intent: List available machine learning models
    question: Which machine learning models can I use for inference?
  phrasing_ops: 1
  slug: digital-ocean-models-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Nfs API from Digital Ocean — 7 operation(s) for nfs.
  name: Digital Ocean Nfs API
  phrasing_intents:
  - id: postV2Nfs
    intent: Create an NFS mount
    question: How do I create a new NFS mount for file storage?
  - id: getV2Nfs
    intent: List NFS mounts
    question: Which NFS mounts are available on my account?
  - id: getV2NfsByNfsId
    intent: Get an NFS mount
    question: What are the details of a specific NFS mount?
  - id: deleteV2NfsByNfsId
    intent: Delete an NFS mount
    question: How do I delete an NFS mount I no longer need?
  - id: postV2NfsByNfsIdActions
    intent: Run an action on an NFS mount
    question: Can I reboot or resize an NFS mount through an action?
  - id: getV2NfsSnapshots
    intent: List NFS snapshots
    question: Which snapshots exist for my NFS mounts?
  - id: getV2NfsSnapshotsByNfsSnapshotId
    intent: Get an NFS snapshot
    question: What are the details of one NFS snapshot?
  - id: deleteV2NfsSnapshotsByNfsSnapshotId
    intent: Delete an NFS snapshot
    question: How do I delete an NFS snapshot?
  phrasing_ops: 12
  slug: digital-ocean-nfs-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: Organizations group multiple teams under a shared administrative boundary. The Organizations API lets you create teams within an organization and list the teams that belong to it. These endpoints must
  name: Digital Ocean Organizations API
  phrasing_intents:
  - id: postV2OrganizationsTeam
    intent: Create a team in an organization
    question: How do I create a new team inside my organization?
  - id: getV2OrganizationsTeams
    intent: List the teams in an organization
    question: Which teams belong to my organization?
  phrasing_ops: 2
  slug: digital-ocean-organizations-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: Partner Network Connect lets you establish high-bandwidth, low-latency network connections directly between DigitalOcean VPC networks and other public cloud providers or on-premises datacenters.
  name: Digital Ocean Partner Network Connect API
  phrasing_intents:
  - id: getV2PartnerNetworkConnectAttachments
    intent: List partner network connect attachments
    question: Which partner network connect attachments exist?
  - id: postV2PartnerNetworkConnectAttachments
    intent: Create a partner network connect attachment
    question: How do I attach my partner network to a VPC?
  - id: getV2PartnerNetworkConnectAttachmentsByPaId
    intent: Get a partner network connect attachment
    question: What is the status of one partner network connect attachment?
  - id: patchV2PartnerNetworkConnectAttachmentsByPaId
    intent: Update a partner network connect attachment
    question: Can I change the settings of an existing partner network connect attachment?
  - id: deleteV2PartnerNetworkConnectAttachmentsByPaId
    intent: Delete a partner network connect attachment
    question: How do I detach my partner network from a VPC?
  - id: getV2PartnerNetworkConnectAttachmentsByPaIdBgpAuthKey
    intent: Get a partner network connect attachment's BGP auth key
    question: Where do I find the BGP authentication key for a partner network connect attachment?
  - id: getV2PartnerNetworkConnectAttachmentsByPaIdRemoteRoutes
    intent: List remote routes of a partner network connect attachment
    question: Which remote routes are advertised by a partner network connect attachment?
  - id: getV2PartnerNetworkConnectAttachmentsByPaIdServiceKey
    intent: Get a partner network connect attachment's service key
    question: Where do I get the service key for a partner network connect attachment?
  phrasing_ops: 9
  slug: digital-ocean-partner-network-connect-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Registries API from Digital Ocean — 15 operation(s) for registries.
  name: Digital Ocean Registries API
  phrasing_intents:
  - id: getV2Registries
    intent: List container registries
    question: Which container registries do I have?
  - id: postV2Registries
    intent: Create a container registry
    question: How do I create a new container registry?
  - id: getV2RegistriesByRegistryName
    intent: Get a container registry
    question: What are the details of one registry?
  - id: deleteV2RegistriesByRegistryName
    intent: Delete a container registry
    question: How do I delete a registry?
  - id: getV2RegistriesByRegistryNameDockerCredentials
    intent: Get Docker credentials for a registry
    question: How do I get Docker credentials for a registry?
  - id: getV2RegistriesSubscription
    intent: Get the registry subscription
    question: What registry subscription is my account on?
  - id: postV2RegistriesSubscription
    intent: Subscribe to a registry plan
    question: How do I upgrade my registry subscription?
  - id: getV2RegistriesOptions
    intent: Get registry options
    question: What registry options are available?
  phrasing_ops: 19
  slug: digital-ocean-registries-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Registry API from Digital Ocean — 14 operation(s) for registry.
  name: Digital Ocean Registry API
  phrasing_intents:
  - id: getV2Registry
    intent: Get the registry settings
    question: What registry settings are configured for my account?
  - id: postV2Registry
    intent: Create a registry
    question: How do I create a new registry for my images?
  - id: deleteV2Registry
    intent: Delete a registry
    question: How do I delete a registry I no longer use?
  - id: getV2RegistrySubscription
    intent: Get the registry subscription
    question: What registry subscription plan am I on?
  - id: postV2RegistrySubscription
    intent: Create a registry subscription
    question: How do I subscribe to a registry plan?
  - id: getV2RegistryDockerCredentials
    intent: Get registry Docker credentials
    question: Where do I get the credentials to push images to my registry?
  - id: postV2RegistryValidateName
    intent: Validate a registry name
    question: Is a registry name already taken before I create it?
  - id: getV2RegistryByRegistryNameRepositories
    intent: List repositories in a registry
    question: Which repositories are stored in my registry?
  phrasing_ops: 18
  slug: digital-ocean-registry-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Reports API from Digital Ocean — 1 operation(s) for reports.
  name: Digital Ocean Reports API
  phrasing_intents:
  - id: getV2ReportsDropletNeighborsIds
    intent: Get droplet neighbor IDs
    question: Which droplets are neighbors to each other in my account?
  phrasing_ops: 1
  slug: digital-ocean-reports-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Reserved Ipv6 API from Digital Ocean — 3 operation(s) for reserved ipv6.
  name: Digital Ocean Reserved Ipv6 API
  phrasing_intents:
  - id: getV2ReservedIpv6
    intent: List reserved IPv6 addresses
    question: Which IPv6 addresses have I reserved for my Droplets?
  - id: postV2ReservedIpv6
    intent: Reserve an IPv6 address
    question: How do I reserve a new IPv6 address for a Droplet?
  - id: getV2ReservedIpv6ByReservedIpv6
    intent: Get a reserved IPv6 address
    question: What are the details of one reserved IPv6 address?
  - id: deleteV2ReservedIpv6ByReservedIpv6
    intent: Release a reserved IPv6 address
    question: How do I release a reserved IPv6 address I no longer need?
  - id: postV2ReservedIpv6ByReservedIpv6Actions
    intent: Perform an action on a reserved IPv6
    question: Can I attach a reserved IPv6 to a Droplet through an action?
  phrasing_ops: 5
  slug: digital-ocean-reserved-ipv6-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Responses API from Digital Ocean — 1 operation(s) for responses.
  name: Digital Ocean Responses API
  phrasing_intents:
  - id: postV1Responses
    intent: Create a response to a support ticket
    question: How do I reply to a support ticket through the API?
  phrasing_ops: 1
  slug: digital-ocean-responses-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: Security CSPM endpoints for scans, scan findings, and settings.
  name: Digital Ocean Security API
  phrasing_intents:
  - id: getV2SecurityScans
    intent: List security scans
    question: What security scans have been run on my account?
  - id: postV2SecurityScans
    intent: Run a security scan
    question: How do I kick off a new security scan?
  - id: getV2SecurityScansByScanId
    intent: Get a security scan
    question: What did one specific security scan find?
  - id: getV2SecurityScansLatest
    intent: Get the latest security scan
    question: What was the most recent security scan?
  - id: postV2SecurityScansRules
    intent: Create a security scan rule
    question: How do I create a rule that a security scan must follow?
  - id: getV2SecurityScansByScanIdFindingsByFindingUuidAffectedResources
    intent: List resources affected by a finding
    question: Which resources are affected by a particular security finding?
  - id: getV2SecuritySettings
    intent: Get security settings
    question: What security settings are configured on my account?
  - id: putV2SecuritySettingsPlan
    intent: Replace the security settings plan
    question: How do I change the security plan settings?
  phrasing_ops: 10
  slug: digital-ocean-security-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The DigitalOcean Signals API provides observability for environment conversations, such as Harness Runtime conversations and Serverless Inference chat completions, detecting behavioral signals such as
  name: Digital Ocean Signals API
  phrasing_intents:
  - id: getV1SignalsAgentsByAgentIdSessions
    intent: List a runtime agent's conversation sessions
    question: Which conversations did my Harness Runtime agent have?
  - id: getV1SignalsSessionsBySessionIdDialogues
    intent: List the dialogues in a conversation
    question: What did the user and agent say in a single conversation?
  - id: getV1SignalsExports
    intent: List signal export jobs
    question: Which signal export jobs have I run?
  - id: postV1SignalsExports
    intent: Export signal data
    question: How do I export all the signals I collected?
  - id: getV1SignalsExportsOptions
    intent: Get signal export options
    question: What can I choose when exporting signals?
  - id: getV1SignalsExportsByExportId
    intent: Get a signal export job
    question: Has my signal export finished?
  - id: getV1SignalsExportsByExportIdDownload
    intent: Download a signal export file
    question: How do I download the file from a finished signal export?
  - id: getV1SignalsDeletions
    intent: List signal deletion jobs
    question: Which signal deletion jobs have I run?
  phrasing_ops: 10
  slug: digital-ocean-signals-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Spaces API from Digital Ocean — 2 operation(s) for spaces.
  name: Digital Ocean Spaces API
  phrasing_intents:
  - id: getV2SpacesKeys
    intent: List Spaces access keys
    question: Which Spaces access keys exist on my account?
  - id: postV2SpacesKeys
    intent: Create a Spaces access key
    question: How do I generate a new access key for Spaces?
  - id: getV2SpacesKeysByAccessKey
    intent: Get a Spaces access key
    question: What are the details of one Spaces access key?
  - id: deleteV2SpacesKeysByAccessKey
    intent: Delete a Spaces access key
    question: How do I revoke a leaked Spaces access key?
  - id: putV2SpacesKeysByAccessKey
    intent: Replace a Spaces access key
    question: Can I overwrite a Spaces access key entirely?
  - id: patchV2SpacesKeysByAccessKey
    intent: Update a Spaces access key
    question: Can I rotate the secret of an existing Spaces key?
  phrasing_ops: 6
  slug: digital-ocean-spaces-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Systemone API from Digital Ocean — 1 operation(s) for systemone.
  name: Digital Ocean Systemone API
  phrasing_intents:
  - id: postV1Systemone
    intent: Create a systemone
    question: How do I create a systemone resource?
  phrasing_ops: 1
  slug: digital-ocean-systemone-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Tools API from Digital Ocean — 3 operation(s) for tools.
  name: Digital Ocean Tools API
  phrasing_intents:
  - id: getTools
    intent: List available tools
    question: Which tools does the tools API offer?
  - id: postToolsSearch
    intent: Search tools
    question: How do I find a tool by name?
  - id: postToolsInvoke
    intent: Invoke a tool
    question: How do I run a tool?
  phrasing_ops: 3
  slug: digital-ocean-tools-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The <upload Url> API from Digital Ocean — 1 operation(s) for <upload url>.
  name: Digital Ocean <upload Url> API
  phrasing_intents:
  - id: put<uploadUrl>
    intent: Replace the file at an upload URL
    question: How do I overwrite the file a pre-signed upload URL points to?
  phrasing_ops: 1
  slug: digital-ocean-upload-url-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: Vector DB provides APIs for provisioning and managing vector database instances on DigitalOcean. By sending requests to the `/v2/vector-databases` endpoint, you can list, create, update, resize, and d
  name: Digital Ocean Vector Databases API
  phrasing_intents:
  - id: getV2VectorDatabases
    intent: List vector databases
    question: Which vector databases do I have?
  - id: postV2VectorDatabases
    intent: Create a vector database
    question: How do I provision a new vector database?
  - id: getV2VectorDatabasesById
    intent: Get a vector database
    question: What are the details of one vector database?
  - id: putV2VectorDatabasesById
    intent: Replace a vector database
    question: Can I replace a vector database's configuration?
  - id: deleteV2VectorDatabasesById
    intent: Delete a vector database
    question: How do I delete a vector database?
  - id: getV2VectorDatabasesByIdBackups
    intent: List a vector database's backups
    question: What backups exist for my vector database?
  - id: getV2VectorDatabasesByIdBackupsByBackupIdRestore
    intent: Check a vector database backup restore
    question: Can I check whether a backup of my vector database can be restored?
  - id: postV2VectorDatabasesByIdBackupsByBackupIdRestore
    intent: Restore a vector database from a backup
    question: How do I restore a vector database from a backup?
  phrasing_ops: 11
  slug: digital-ocean-vector-databases-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Videos API from Digital Ocean — 3 operation(s) for videos.
  name: Digital Ocean Videos API
  phrasing_intents:
  - id: postV1Videos
    intent: Create a video
    question: How do I upload a video to DigitalOcean Videos?
  - id: getV1VideosByVideoId
    intent: Get a video
    question: How do I check the status of a video I uploaded?
  - id: getV1VideosByVideoIdContent
    intent: Get a video's upload URL
    question: Where do I upload the video file for a video?
  phrasing_ops: 3
  slug: digital-ocean-videos-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Volumes API from Digital Ocean — 7 operation(s) for volumes.
  name: Digital Ocean Volumes API
  phrasing_intents:
  - id: getV2Volumes
    intent: List block storage volumes
    question: Which block storage volumes do I have?
  - id: postV2Volumes
    intent: Create a block storage volume
    question: How do I attach an extra block storage volume to a droplet?
  - id: deleteV2Volumes
    intent: Delete a block storage volume
    question: How do I detach and delete a volume I no longer need?
  - id: postV2VolumesActions
    intent: Perform an action on a volume
    question: Can I detach a volume from a droplet with an action?
  - id: getV2VolumesSnapshotsBySnapshotId
    intent: Get a volume snapshot
    question: How do I look up a volume snapshot by its ID?
  - id: deleteV2VolumesSnapshotsBySnapshotId
    intent: Delete a volume snapshot
    question: How do I delete a volume snapshot?
  - id: getV2VolumesByVolumeId
    intent: Get a block storage volume
    question: How do I check the status of one volume?
  - id: deleteV2VolumesByVolumeId
    intent: Detach and delete a volume
    question: How do I detach a volume from a droplet and delete it?
  phrasing_ops: 13
  slug: digital-ocean-volumes-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Vpc Nat Gateways API from Digital Ocean — 2 operation(s) for vpc nat gateways.
  name: Digital Ocean Vpc Nat Gateways API
  phrasing_intents:
  - id: getV2VpcNatGateways
    intent: List VPC NAT gateways
    question: Which NAT gateways exist in my VPC?
  - id: postV2VpcNatGateways
    intent: Create a VPC NAT gateway
    question: How do I create a NAT gateway for my VPC?
  - id: getV2VpcNatGatewaysById
    intent: Get a VPC NAT gateway
    question: What are the details of one NAT gateway?
  - id: putV2VpcNatGatewaysById
    intent: Replace a VPC NAT gateway
    question: How do I replace a VPC NAT gateway?
  - id: deleteV2VpcNatGatewaysById
    intent: Delete a VPC NAT gateway
    question: How do I delete a NAT gateway from my VPC?
  phrasing_ops: 5
  slug: digital-ocean-vpc-nat-gateways-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  conformant_ops: 0
  description: 1-Click applications are pre-built Droplet images or Kubernetes apps with software, features, and configuration details already set up for you. They can be found in the [DigitalOcean Marketplace](http
  name: Digital Ocean 1-Click Applications API
  phrasing_intents:
  - id: oneClicks_list
    intent: List 1-Click applications
    question: Which 1-Click applications can I install on a new Droplet?
  - id: oneClicks_install_kubernetes
    intent: Install 1-Click apps on a Kubernetes cluster
    question: How do I install a WordPress 1-Click app on my Kubernetes cluster?
  phrasing_ops: 2
  slug: digital-ocean-1-click-applications-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: 'The Action Gateway data plane finds and runs tools in a session. These endpoints are the REST forms of the session''s MCP meta tools: - `POST /tools/search` is `action_search`. - `POST /tools/invoke` i'
  name: Digital Ocean Action Gateway Data Plane API
  slug: digital-ocean-action-gateway-data-plane-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: DigitalOcean Agent Platform allows you to create multi-agent workflows to power your AI applications. This allows developers to integrate agents into your AI applications. **Note:** The Agent Inferenc
  name: Digital Ocean Agent Inference API
  slug: digital-ocean-agent-inference-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The API lets you build GPU-powered AI agents with pre-built or custom foundation models, function and agent routes, and RAG pipelines with knowledge bases.
  name: Digital Ocean Agent Platform API
  slug: digital-ocean-agent-platform-api-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: Batch Inference is an asynchronous processing capability designed to help you scale high-volume AI projects more efficiently. Ideal for heavy-duty workloads like large-scale data classification, evalu
  name: Digital Ocean Batch Inference API
  slug: digital-ocean-batch-inference-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: Block storage actions are commands that can be given to a DigitalOcean Block Storage Volume. An example would be detaching or attaching a volume from a Droplet. These requests are made on the `/v2/vol
  name: Digital Ocean Block Storage Actions API
  phrasing_intents:
  - id: volumeActions_post
    intent: Attach a block storage volume by name
    question: Can I attach a block storage volume to a Droplet when I only know the volume's name?
  - id: volumeActions_list
    intent: List actions on a volume
    question: What actions have been run on a block storage volume?
  - id: volumeActions_post_byId
    intent: Attach a block storage volume by ID
    question: How do I attach a block storage volume to a Droplet using the volume's ID?
  - id: volumeActions_get
    intent: Check a volume action
    question: Has a volume attachment action finished?
  phrasing_ops: 4
  slug: digital-ocean-block-storage-actions-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: Content hosted in DigitalOcean's object storage solution, [Spaces](https://docs.digitalocean.com/products/spaces/), can optionally be served by our globally distributed Content Delivery Network (CDN).
  name: Digital Ocean CDN Endpoints API
  phrasing_intents:
  - id: cdn_list_endpoints
    intent: List CDN endpoints
    question: Which CDN endpoints do I have?
  - id: cdn_create_endpoint
    intent: Create a CDN endpoint
    question: How do I serve a Space's content through the CDN?
  - id: cdn_get_endpoint
    intent: Get a CDN endpoint
    question: What origin and TTL does a CDN endpoint use?
  - id: cdn_update_endpoints
    intent: Update a CDN endpoint
    question: How do I change the TTL of an existing CDN endpoint?
  - id: cdn_delete_endpoint
    intent: Delete a CDN endpoint
    question: How do I remove a CDN endpoint I no longer use?
  - id: cdn_purge_cache
    intent: Purge cached files from a CDN endpoint
    question: How do I clear stale files from a CDN endpoint's cache?
  phrasing_ops: 6
  slug: digital-ocean-cdn-endpoints-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: DigitalOcean now supports up to nine additional registries (for a total maximum of 10) per team if your container registry uses the Professional subscription plan. The storage is shared among the regi
  name: Digital Ocean Container Registries API
  slug: digital-ocean-container-registries-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: DigitalOcean offers the ability for you to create a [private container registry](https://docs.digitalocean.com/products/container-registry/) to store your Docker images for use with your Kubernetes cl
  name: Digital Ocean Container Registry API
  phrasing_intents:
  - id: registry_get
    intent: Get Container Registry information
    question: What subscription tier and region is my container registry on?
  - id: registry_create
    intent: Create a container registry
    question: How do I create a container registry to store my Docker images?
  - id: registry_delete
    intent: Delete my container registry
    question: How do I delete my container registry and all its images?
  - id: registry_get_subscription
    intent: Get Container Registry subscription details
    question: What subscription tier is my registry on?
  - id: registry_update_subscription
    intent: Switch my registry's subscription tier
    question: How do I upgrade my registry to a higher storage tier?
  - id: registry_get_dockerCredentials
    intent: Get Docker credentials for my registry
    question: How do I authenticate Docker to push images to my registry?
  - id: registry_validate_name
    intent: Check if a registry name is available
    question: Is a registry name already taken before I create it?
  - id: registry_list_repositories
    intent: List repositories in a registry (legacy)
    question: Which repositories are in my registry using the older repositories list endpoint?
  phrasing_ops: 18
  slug: digital-ocean-container-registry-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: '[Dedicated Inference](https://docs.digitalocean.com/products/agent-platform/dedicated-inference/) delivers scalable production-grade LLM hosting on DigitalOcean. Create, list, get, update, and delete '
  name: Digital Ocean Dedicated Inference API
  slug: digital-ocean-dedicated-inference-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: Domain record resources are used to set or retrieve information about the individual DNS records configured for a domain. This allows you to build and manage DNS zone files by adding and modifying ind
  name: Digital Ocean Domain Records API
  phrasing_intents:
  - id: domains_list_records
    intent: List DNS records for a domain
    question: What A records are configured for my domain?
  - id: domains_create_record
    intent: Add a DNS record to a domain
    question: How do I add an A record pointing my domain to an IP address?
  - id: domains_get_record
    intent: Retrieve one domain record
    question: What type and data does a specific DNS record on my domain have?
  - id: domains_patch_record
    intent: Change some attributes of a domain record
    question: Can I change just the TTL of an existing DNS record?
  - id: domains_update_record
    intent: Replace a domain record's attributes
    question: How do I change the data of an existing DNS record?
  - id: domains_delete_record
    intent: Delete a domain record
    question: How do I remove a DNS record from my domain?
  phrasing_ops: 6
  slug: digital-ocean-domain-records-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: Droplet actions are tasks that can be executed on a Droplet. These can be things like rebooting, resizing, snapshotting, etc. Droplet action requests are generally targeted at one of the "actions" end
  name: Digital Ocean Droplet Actions API
  phrasing_intents:
  - id: dropletActions_list
    intent: List actions taken on a Droplet
    question: What actions have already been run on a Droplet?
  - id: dropletActions_post
    intent: Run an action on a Droplet
    question: How do I reboot a Droplet?
  - id: dropletActions_post_byTag
    intent: Run an action on all Droplets with a tag
    question: Can I reboot every Droplet tagged with a name at once?
  - id: dropletActions_get
    intent: Get one action on a Droplet
    question: Did a specific action on my Droplet succeed?
  phrasing_ops: 4
  slug: digital-ocean-droplet-actions-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: Droplet autoscale pools manage automatic horizontal scaling for your applications based on resource usage (CPU, memory, or both) or a static configuration.
  name: Digital Ocean Droplet Autoscale Pools API
  phrasing_intents:
  - id: autoscalepools_list
    intent: List autoscale pools
    question: Which autoscale pools exist in my team?
  - id: autoscalepools_create
    intent: Create an autoscale pool
    question: How do I create an autoscale pool that scales by CPU?
  - id: autoscalepools_get
    intent: Get an autoscale pool
    question: What scaling config does a given autoscale pool use?
  - id: autoscalepools_update
    intent: Update an autoscale pool
    question: How do I change the scaling config of an existing autoscale pool?
  - id: autoscalepools_delete
    intent: Delete an autoscale pool
    question: How do I delete an autoscale pool without its droplets?
  - id: autoscalepools_delete_dangerous
    intent: Delete an autoscale pool and its droplets
    question: How do I delete an autoscale pool along with all the droplets it created?
  - id: autoscalepools_list_members
    intent: List droplets in an autoscale pool
    question: Which droplets are currently in an autoscale pool?
  - id: autoscalepools_list_history
    intent: List scaling history of a pool
    question: What scaling events has an autoscale pool had?
  phrasing_ops: 8
  slug: digital-ocean-droplet-autoscale-pools-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: As of 16 June 2022, we have renamed the Floating IP product to [Reserved IPs](https://docs.digitalocean.com/reference/api/api-reference/#tag/Reserved-IPs). The Reserved IP product's endpoints function
  name: Digital Ocean Floating IP Actions API
  phrasing_intents:
  - id: floatingIPsAction_list
    intent: List actions on a floating IP
    question: What actions have been run on a floating IP?
  - id: floatingIPsAction_post
    intent: Assign or unassign a floating IP
    question: How do I assign a floating IP to a Droplet?
  - id: floatingIPsAction_get
    intent: Check a floating IP action
    question: Has my floating IP action finished?
  phrasing_ops: 3
  slug: digital-ocean-floating-ip-actions-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: 'DigitalOcean Harness Runtime API under `/v2/harness-runtime`. An environment is a reusable configuration that defines what an agent needs to do work; starting a session from an environment provisions '
  name: Digital Ocean Harness Runtime API
  slug: digital-ocean-harness-runtime-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: 'Persistent workspaces (`/v2/harness-runtime/workspaces`) are sets of files that outlive a session. Attach one by passing `workspace_id` when you create a session from an Environment Config; it mounts '
  name: Digital Ocean Harness Runtime Workspaces [Public Preview] API
  slug: digital-ocean-harness-runtime-workspaces-public-preview-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: Image actions are commands that can be given to a DigitalOcean image. In general, these requests are made on the actions endpoint of a specific image. An image action object is returned. These objects
  name: Digital Ocean Image Actions API
  phrasing_intents:
  - id: imageActions_list
    intent: List actions taken on an image
    question: What actions have been run on a custom image?
  - id: imageActions_post
    intent: Convert an image to a snapshot or transfer it
    question: How do I turn a custom image into a snapshot?
  - id: imageActions_get
    intent: Check the status of an image action
    question: Has a transfer or conversion of my image finished?
  phrasing_ops: 3
  slug: digital-ocean-image-actions-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: NFS actions are tasks that can be executed on an NFS share. These can be things like resizing, snapshotting, etc.
  name: Digital Ocean NFS Actions API
  slug: digital-ocean-nfs-actions-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: Project Resources are resources that can be grouped into your projects. You can group resources (like Droplets, Spaces, load balancers, domains, and floating IPs) in ways that align with the applicati
  name: Digital Ocean Project Resources API
  phrasing_intents:
  - id: projects_list_resources
    intent: List resources in a project
    question: Which Droplets and other resources are in a particular project?
  - id: projects_assign_resources
    intent: Add resources to a project
    question: How do I group existing Droplets into a project?
  - id: projects_list_resources_default
    intent: List resources in the default project
    question: What resources are in my default project?
  - id: projects_assign_resources_default
    intent: Add resources to the default project
    question: How do I move existing resources into my default project?
  phrasing_ops: 4
  slug: digital-ocean-project-resources-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: As of 16 June 2022, we have renamed the [Floating IP](https://docs.digitalocean.com/reference/api/api-reference/#tag/Floating-IPs) product to Reserved IPs. The Reserved IP product's endpoints function
  name: Digital Ocean Reserved IP Actions API
  phrasing_intents:
  - id: reservedIPsActions_list
    intent: List actions on a reserved IP
    question: What actions have been run on a reserved IP address?
  - id: reservedIPsActions_post
    intent: Assign or unassign a reserved IP
    question: How do I assign a reserved IP to a Droplet?
  - id: reservedIPsActions_get
    intent: Check a reserved IP action
    question: Has a reserved IP action finished?
  phrasing_ops: 3
  slug: digital-ocean-reserved-ip-actions-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: Reserved IPv6 actions requests are made on the actions endpoint of a specific reserved IPv6. An action object is returned. These objects hold the current status of the requested action.
  name: Digital Ocean Reserved IPv6 Actions API
  slug: digital-ocean-reserved-ipv6-actions-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: Sandboxes are isolated microVMs that run your code. By sending requests to the `/v2/sandboxes` endpoints, you can create, list, retrieve, pause, resume, fork, roll back, and delete sandboxes; start, l
  name: Digital Ocean Sandboxes API
  slug: digital-ocean-sandboxes-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: DigitalOcean Inference allows access to serverless inference models. You can access models by providing an inference key. **Note:** The Serverless Inference API uses a separate base URL (`https://infe
  name: Digital Ocean Serverless Inference API
  slug: digital-ocean-serverless-inference-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: Spaces keys authenticate requests to DigitalOcean Spaces Buckets. You can create, list, update, or delete Spaces keys by sending requests to to the `/v2/spaces/keys` endpoint.
  name: Digital Ocean Spaces Keys API
  slug: digital-ocean-spaces-keys-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: Manage SSH keys available on your account.
  name: Digital Ocean SSH Keys API
  phrasing_intents:
  - id: sshKeys_list
    intent: List my SSH keys
    question: Which SSH public keys are stored on my DigitalOcean account?
  - id: sshKeys_create
    intent: Add an SSH public key
    question: How do I add a new public SSH key to my account?
  - id: sshKeys_get
    intent: Get an SSH key
    question: How do I look up one SSH key by its ID or fingerprint?
  - id: sshKeys_update
    intent: Rename an SSH key
    question: Can I rename an SSH key I already have?
  - id: sshKeys_delete
    intent: Delete an SSH key
    question: How do I remove an SSH key from my account?
  phrasing_ops: 5
  slug: digital-ocean-ssh-keys-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: Routes control how traffic from resources in VPC subnets reaches destination networks. VPC-scoped routes are read-only, while customer-managed static routes can be added to individual VPC subnets.
  name: Digital Ocean VPC Routes [Public Preview] API
  slug: digital-ocean-vpc-routes-public-preview-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: VPC subnets divide a VPC network into isolated IP ranges. You can create, retrieve, rename, list, and delete subnets within a VPC.
  name: Digital Ocean VPC Subnets [Public Preview] API
  slug: digital-ocean-vpc-subnets-public-preview-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: DigitalOcean Block Storage Volumes provide expanded storage capacity for your Droplets and can be moved between Droplets within a specific region. Volumes function as raw block devices, meaning they a
  name: Digital Ocean Blockstorage API
  phrasing_intents:
  - id: volumes_list
    intent: List block storage volumes
    question: Which block storage volumes do I have?
  - id: volumes_create
    intent: Create a block storage volume
    question: How do I create a new block storage volume?
  - id: volumes_delete_byName
    intent: Delete a block storage volume by name
    question: Can I delete a volume by its name instead of its ID?
  - id: volumeSnapshots_get_byId
    intent: Retrieve a volume snapshot
    question: What are the details of a volume snapshot?
  - id: volumeSnapshots_delete_byId
    intent: Delete a volume snapshot
    question: How do I delete a volume snapshot?
  - id: volumes_get
    intent: Retrieve a block storage volume
    question: What size and status is a block storage volume?
  - id: volumes_delete
    intent: Delete a block storage volume by ID
    question: How do I delete a volume using its ID?
  - id: volumeSnapshots_list
    intent: List snapshots of a volume
    question: Which snapshots exist for a volume?
  phrasing_ops: 9
  slug: digital-ocean-blockstorage-api
- baseURL: https://api.digitalocean.com
  baseurl_source: declared
  description: The Chat Completions API from Digital Ocean — 2 operation(s) for chat completions.
  name: Digital Ocean Chat Completions API
  phrasing_intents:
  - id: postV1ChatCompletions
    intent: Get a chat completion through the v1 endpoint
    question: How do I send a chat completion request to the v1 API?
  - id: postApiV1ChatCompletions
    intent: Get a chat completion through the /api/v1 path
    question: Can I reach the chat completions API through the /api/v1 path?
  phrasing_ops: 2
  slug: digital-ocean-chat-completions-api
artifact_total: 254
collections:
- collection_type: open
  name: DigitalOcean 1-Click Applications API
  slug: open-digital-ocean-1-click-applications-api
- collection_type: open
  name: DigitalOcean Account API
  slug: open-digital-ocean-account-api
- collection_type: open
  name: DigitalOcean Actions API
  slug: open-digital-ocean-actions-api
- collection_type: open
  name: DigitalOcean Apps API
  slug: open-digital-ocean-apps-api
- collection_type: open
  name: DigitalOcean Billing API
  slug: open-digital-ocean-billing-api
- collection_type: open
  name: DigitalOcean Block Storage Actions API
  slug: open-digital-ocean-block-storage-actions-api
- collection_type: open
  name: DigitalOcean Block Storage API
  slug: open-digital-ocean-block-storage-api
- collection_type: open
  name: DigitalOcean CDN Endpoints API
  slug: open-digital-ocean-cdn-endpoints-api
- collection_type: open
  name: DigitalOcean Certificates API
  slug: open-digital-ocean-certificates-api
- collection_type: open
  name: DigitalOcean Container Registry API
  slug: open-digital-ocean-container-registry-api
- collection_type: open
  name: DigitalOcean Databases API
  slug: open-digital-ocean-databases-api
- collection_type: open
  name: DigitalOcean Domain Records API
  slug: open-digital-ocean-domain-records-api
- collection_type: open
  name: DigitalOcean Domains API
  slug: open-digital-ocean-domains-api
- collection_type: open
  name: DigitalOcean Droplet Actions API
  slug: open-digital-ocean-droplet-actions-api
- collection_type: open
  name: DigitalOcean Droplet Autoscale Pools API
  slug: open-digital-ocean-droplet-autoscale-pools-api
- collection_type: open
  name: DigitalOcean Droplets API
  slug: open-digital-ocean-droplets-api
- collection_type: open
  name: DigitalOcean Firewalls API
  slug: open-digital-ocean-firewalls-api
- collection_type: open
  name: DigitalOcean Floating IP Actions API
  slug: open-digital-ocean-floating-ip-actions-api
- collection_type: open
  name: DigitalOcean Floating IPs API
  slug: open-digital-ocean-floating-ips-api
- collection_type: open
  name: DigitalOcean Functions API
  slug: open-digital-ocean-functions-api
- collection_type: open
  name: DigitalOcean Image Actions API
  slug: open-digital-ocean-image-actions-api
- collection_type: open
  name: DigitalOcean Images API
  slug: open-digital-ocean-images-api
- collection_type: open
  name: DigitalOcean Kubernetes API
  slug: open-digital-ocean-kubernetes-api
- collection_type: open
  name: DigitalOcean Load Balancers API
  slug: open-digital-ocean-load-balancers-api
- collection_type: open
  name: DigitalOcean Monitoring API
  slug: open-digital-ocean-monitoring-api
- collection_type: open
  name: DigitalOcean Project Resources API
  slug: open-digital-ocean-project-resources-api
- collection_type: open
  name: DigitalOcean Projects API
  slug: open-digital-ocean-projects-api
- collection_type: open
  name: DigitalOcean Regions API
  slug: open-digital-ocean-regions-api
- collection_type: open
  name: DigitalOcean Reserved IP Actions API
  slug: open-digital-ocean-reserved-ip-actions-api
- collection_type: open
  name: DigitalOcean Reserved IPs API
  slug: open-digital-ocean-reserved-ips-api
- collection_type: open
  name: DigitalOcean Sizes API
  slug: open-digital-ocean-sizes-api
- collection_type: open
  name: DigitalOcean Snapshots API
  slug: open-digital-ocean-snapshots-api
- collection_type: open
  name: DigitalOcean SSH Keys API
  slug: open-digital-ocean-ssh-keys-api
- collection_type: open
  name: DigitalOcean Tags API
  slug: open-digital-ocean-tags-api
- collection_type: open
  name: DigitalOcean Uptime API
  slug: open-digital-ocean-uptime-api
- collection_type: open
  name: DigitalOcean VPC Peerings API
  slug: open-digital-ocean-vpc-peerings-api
- collection_type: open
  name: DigitalOcean VPCs API
  slug: open-digital-ocean-vpcs-api
common:
- group: design
  href: https://artifacts.apis.io/digital-ocean/json-ld/digital-ocean-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/digital-ocean-context.jsonld
- group: design
  href: https://artifacts.apis.io/digital-ocean/data-model/digital-ocean-data-model.yml
  title: ''
  type: DataModel
  url: data-model/digital-ocean-data-model.yml
- group: operate
  href: https://artifacts.apis.io/digital-ocean/changelog/digital-ocean-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/digital-ocean-changelog.yml
- group: design
  href: https://artifacts.apis.io/digital-ocean/conventions/digital-ocean-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/digital-ocean-conventions.yml
- group: design
  href: https://artifacts.apis.io/digital-ocean/conventions/digital-ocean-conventions.yml
  title: ''
  type: Conventions
  url: conventions/digital-ocean-conventions.yml
- group: design
  href: https://artifacts.apis.io/digital-ocean/errors/digital-ocean-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/digital-ocean-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/digital-ocean/agentic-access/digital-ocean-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/digital-ocean-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/digital-ocean/rules/digital-ocean-openapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/digital-ocean-openapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/digital-ocean/vocabulary/digital-ocean-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/digital-ocean-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/digital-ocean/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.digitalocean.com/trust
- group: auth
  href: https://artifacts.apis.io/digital-ocean/authentication/digital-ocean-authentication.yml
  title: ''
  type: Authentication
  url: authentication/digital-ocean-authentication.yml
- group: design
  href: https://artifacts.apis.io/digital-ocean/conformance/digital-ocean-conformance.yml
  title: ''
  type: Conformance
  url: conformance/digital-ocean-conformance.yml
- group: other
  href: https://artifacts.apis.io/digital-ocean/overlays/digital-ocean-1-click-applications-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/digital-ocean-1-click-applications-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/digital-ocean/llms/digital-ocean-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/digital-ocean-llms.txt
- group: agent
  href: https://artifacts.apis.io/digital-ocean/mcp/digital-ocean-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/digital-ocean-mcp.yml
- group: agent
  href: https://artifacts.apis.io/digital-ocean/well-known/digital-ocean-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/digital-ocean-well-known.yml
- group: other
  href: https://artifacts.apis.io/digital-ocean/hosts/digital-ocean-hosts.yml
  title: ''
  type: Hosts
  url: hosts/digital-ocean-hosts.yml
- group: build
  href: https://artifacts.apis.io/digital-ocean/integrations/digital-ocean-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/digital-ocean-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/digital-ocean/vendors/digital-ocean-vendors.yml
  title: ''
  type: Vendors
  url: vendors/digital-ocean-vendors.yml
- group: build
  href: https://artifacts.apis.io/digital-ocean/packages/digital-ocean-packages.yml
  title: ''
  type: SDKs
  url: packages/digital-ocean-packages.yml
- group: build
  href: https://artifacts.apis.io/digital-ocean/packages/digital-ocean-packages.yml
  title: ''
  type: Packages
  url: packages/digital-ocean-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.digitalocean.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.digitalocean.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.digitalocean.com/leadership/executive-management
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.digitalocean.com/products/droplets/getting-started/recommended-gpu-setup/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.digitalocean.com/release-notes
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.digitalocean.com`
- group: auth
  href: https://artifacts.apis.io/digital-ocean/security/digital-ocean-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/digital-ocean-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/digital-ocean/finops/digital-ocean-finops.yml
  title: ''
  type: FinOps
  url: finops/digital-ocean-finops.yml
- group: operate
  href: https://artifacts.apis.io/digital-ocean/rate-limits/digital-ocean-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/digital-ocean-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/digital-ocean/plans/digital-ocean-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/digital-ocean-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.digitalocean.com/
- group: other
  href: https://artifacts.apis.io/digital-ocean/capabilities/digital-ocean-capability-edges.yml
  title: Digital Ocean Business Capability Map
  type: CapabilityMap
  url: capabilities/digital-ocean-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/digitalocean/openapi/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/digitalocean/openapi/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/digitalocean/openapi/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/digital-ocean/security/digital-ocean-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/digital-ocean-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/digital-ocean/security/digital-ocean-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digital-ocean-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/digitalocean
- group: docs
  title: ''
  type: Documentation
  url: https://docs.digitalocean.com/
- group: operate
  title: ''
  type: Support
  url: https://docs.digitalocean.com/support/
- group: other
  title: ''
  type: Developer
  url: https://docs.digitalocean.com/developer-center/
- group: company
  title: ''
  type: Blog
  url: https://blog.digitalocean.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.digitalocean.com/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/digitalocean
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digitalocean.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.digitalocean.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.digitalocean.com/legal/terms-of-service-agreement
- group: learn
  title: ''
  type: Tutorials
  url: https://www.digitalocean.com/community
- group: other
  title: ''
  type: OpenSource
  url: https://docs.digitalocean.com/reference/opensource/
- group: build
  title: ''
  type: Libraries
  url: https://docs.digitalocean.com/reference/libraries/
- group: other
  title: ''
  type: Ideas
  url: https://ideas.digitalocean.com/documentation
- group: start
  title: ''
  type: Signup
  url: https://cloud.digitalocean.com/registrations/new
- group: start
  title: ''
  type: Login
  url: https://cloud.digitalocean.com/login
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.digitalocean.com/llms.txt
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/digitalocean/openapi/blob/8c0c40c521e0682242d5e9dc6fd9e99e16423f8e/.spectral.yml
- group: commercial
  href: https://artifacts.apis.io/digital-ocean/terms/digital-ocean-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/digital-ocean-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/digital-ocean/privacy/digital-ocean-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/digital-ocean-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/digital-ocean/eligibility/digital-ocean-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/digital-ocean-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/digital-ocean/ai-preferences/digital-ocean-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/digital-ocean-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/digital-ocean/data-license/digital-ocean-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/digital-ocean-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/digitalocean/CodexPlugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/digitalocean/agent-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/digitalocean/grokbot-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/digitalocean/marketplace-agents
created: '2024-03-30'
description: DigitalOcean Holdings, Inc. is an American multinational technology company and cloud service provider. The company is headquartered in New York City, New York, US, with 15 globally distributed data centers. DigitalOcean provides developers, startups, and SMBs with cloud infrastructure-as-a-service platforms.
finops:
- has_sources: true
  method: derived
  name: Digital Ocean Finops
  primary_unit: gib
  service_category: ''
  slug: digital-ocean-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/digital-ocean.png
json_schemas:
- name: agent_manifest
  property_count: 4
  slug: digital-ocean-agent-manifest
- name: apiCreateAgentInputPublic
  property_count: 19
  slug: digital-ocean-api-create-agent-input-public
- name: apiCreateKnowledgeBaseInputPublic
  property_count: 10
  slug: digital-ocean-api-create-knowledge-base-input-public
- name: apiCreateModelEvaluationRunInputPublic
  property_count: 15
  slug: digital-ocean-api-create-model-evaluation-run-input-public
- name: apiListModelCatalogOutput
  property_count: 8
  slug: digital-ocean-api-list-model-catalog-output
- name: apiListModelCatalogV2Output
  property_count: 12
  slug: digital-ocean-api-list-model-catalog-v2-output
- name: apiUpdateAgentInputPublic
  property_count: 27
  slug: digital-ocean-api-update-agent-input-public
- name: approval_decision_response
  property_count: 3
  slug: digital-ocean-approval-decision-response
- name: async_invoke_request
  property_count: 3
  slug: digital-ocean-async-invoke-request
- name: autoscale_pool_create
  property_count: 3
  slug: digital-ocean-autoscale-pool-create
- name: batch_create_request
  property_count: 6
  slug: digital-ocean-batch-create-request
- name: BatchFileCreateRequest
  property_count: 1
  slug: digital-ocean-batch-file-create-request
- name: batch_file_create_response
  property_count: 3
  slug: digital-ocean-batch-file-create-response
- name: BatchListResponse
  property_count: 5
  slug: digital-ocean-batch-list-response
- name: BatchResultsResponse
  property_count: 5
  slug: digital-ocean-batch-results-response
- name: batch
  property_count: 19
  slug: digital-ocean-batch
- name: cdn_endpoint
  property_count: 7
  slug: digital-ocean-cdn-endpoint
- name: chat_completion_chunk
  property_count: 6
  slug: digital-ocean-chat-completion-chunk
- name: chat_completion_request
  property_count: 21
  slug: digital-ocean-chat-completion-request
- name: chat_completion_response
  property_count: 6
  slug: digital-ocean-chat-completion-response
- name: create_response_request
  property_count: 13
  slug: digital-ocean-create-response-request
- name: create_response_response
  property_count: 14
  slug: digital-ocean-create-response-response
- name: create_response_stream_response
  property_count: 6
  slug: digital-ocean-create-response-stream-response
- name: create_session_config_request
  property_count: 5
  slug: digital-ocean-create-session-config-request
- name: create_workspace_request
  property_count: 2
  slug: digital-ocean-create-workspace-request
- name: create_workspace_response
  property_count: 1
  slug: digital-ocean-create-workspace-response
- name: dashboard_request
  property_count: 1
  slug: digital-ocean-dashboard-request
- name: dedicated_inference_accelerator
  property_count: 6
  slug: digital-ocean-dedicated-inference-accelerator
- name: dedicated_inference_create_request
  property_count: 2
  slug: digital-ocean-dedicated-inference-create-request
- name: dedicated_inference_gpu_model_configs_response
  property_count: 1
  slug: digital-ocean-dedicated-inference-gpu-model-configs-response
- name: dedicated_inference_sizes_response
  property_count: 2
  slug: digital-ocean-dedicated-inference-sizes-response
- name: dedicated_inference_token_create_request
  property_count: 1
  slug: digital-ocean-dedicated-inference-token-create-request
- name: dedicated_inference_update_request
  property_count: 2
  slug: digital-ocean-dedicated-inference-update-request
- name: domain_record_caa
  property_count: 10
  slug: digital-ocean-domain-record-caa
- name: domain_record_mx
  property_count: 10
  slug: digital-ocean-domain-record-mx
- name: domain_record_ns
  property_count: 10
  slug: digital-ocean-domain-record-ns
- name: domain_record
  property_count: 10
  slug: digital-ocean-domain-record
- name: domain_record_srv
  property_count: 10
  slug: digital-ocean-domain-record-srv
- name: domain_record_txt
  property_count: 10
  slug: digital-ocean-domain-record-txt
- name: droplet_action_change_backup_policy
  property_count: 2
  slug: digital-ocean-droplet-action-change-backup-policy
- name: droplet_action_enable_backups
  property_count: 2
  slug: digital-ocean-droplet-action-enable-backups
- name: droplet_action_rebuild
  property_count: 2
  slug: digital-ocean-droplet-action-rebuild
- name: droplet_action_resize
  property_count: 3
  slug: digital-ocean-droplet-action-resize
- name: droplet_action_restore
  property_count: 2
  slug: digital-ocean-droplet-action-restore
- name: droplet_action
  property_count: 1
  slug: digital-ocean-droplet-action
- name: endpoint_patch
  property_count: 2
  slug: digital-ocean-endpoint-patch
- name: endpoint_publish_response
  property_count: 4
  slug: digital-ocean-endpoint-publish-response
- name: endpoint_version_spec
  property_count: 6
  slug: digital-ocean-endpoint-version-spec
- name: exec_in_sandbox_request
  property_count: 6
  slug: digital-ocean-exec-in-sandbox-request
- name: execute_code_request
  property_count: 1
  slug: digital-ocean-execute-code-request
- name: execute_code_response
  property_count: 5
  slug: digital-ocean-execute-code-response
- name: floating_ip_action_assign
  property_count: 2
  slug: digital-ocean-floating-ip-action-assign
- name: floating_ip_action_unassign
  property_count: 1
  slug: digital-ocean-floating-ip-action-unassign
- name: get_workspace_response
  property_count: 1
  slug: digital-ocean-get-workspace-response
- name: image_action_base
  property_count: 1
  slug: digital-ocean-image-action-base
- name: image_action_transfer
  property_count: 2
  slug: digital-ocean-image-action-transfer
- name: invoke_tools_request
  property_count: 2
  slug: digital-ocean-invoke-tools-request
- name: invoke_tools_response
  property_count: 4
  slug: digital-ocean-invoke-tools-response
- name: key
  property_count: 4
  slug: digital-ocean-key
- name: list_workspaces_response
  property_count: 2
  slug: digital-ocean-list-workspaces-response
- name: log_export_destination_create_request
  property_count: 4
  slug: digital-ocean-log-export-destination-create-request
- name: log_export_destination_test_request
  property_count: 1
  slug: digital-ocean-log-export-destination-test-request
- name: log_export_destination_update_request
  property_count: 4
  slug: digital-ocean-log-export-destination-update-request
- name: log_export_policy_create_request
  property_count: 5
  slug: digital-ocean-log-export-policy-create-request
- name: log_export_policy_update_request
  property_count: 4
  slug: digital-ocean-log-export-policy-update-request
- name: microvm_access_token_create
  property_count: 2
  slug: digital-ocean-microvm-access-token-create
- name: microvm_update
  property_count: 2
  slug: digital-ocean-microvm-update
- name: microvm_url_create
  property_count: 1
  slug: digital-ocean-microvm-url-create
- name: multiregistry_create
  property_count: 4
  slug: digital-ocean-multiregistry-create
- name: nfs_action_attach
  property_count: 3
  slug: digital-ocean-nfs-action-attach
- name: nfs_action_detach
  property_count: 3
  slug: digital-ocean-nfs-action-detach
- name: nfs_action_reassign
  property_count: 3
  slug: digital-ocean-nfs-action-reassign
- name: nfs_action_resize
  property_count: 3
  slug: digital-ocean-nfs-action-resize
- name: nfs_action_snapshot
  property_count: 3
  slug: digital-ocean-nfs-action-snapshot
- name: nfs_action_switch_performance_tier
  property_count: 3
  slug: digital-ocean-nfs-action-switch-performance-tier
- name: oneClicks_create
  property_count: 2
  slug: digital-ocean-one-clicks-create
- name: patch_session_request
  property_count: 4
  slug: digital-ocean-patch-session-request
- name: project_assignment
  property_count: 1
  slug: digital-ocean-project-assignment
- name: provider_credential_create
  property_count: 10
  slug: digital-ocean-provider-credential-create
- name: provider_credential_response
  property_count: 2
  slug: digital-ocean-provider-credential-response
- name: provider_credential_update
  property_count: 7
  slug: digital-ocean-provider-credential-update
- name: purge_cache
  property_count: 1
  slug: digital-ocean-purge-cache
- name: registry_create
  property_count: 4
  slug: digital-ocean-registry-create
- name: registry_run_gc
  property_count: 1
  slug: digital-ocean-registry-run-gc
- name: reserved_ip_action_assign
  property_count: 2
  slug: digital-ocean-reserved-ip-action-assign
- name: reserved_ip_action_unassign
  property_count: 1
  slug: digital-ocean-reserved-ip-action-unassign
- name: reserved_ipv6_action_assign
  property_count: 2
  slug: digital-ocean-reserved-ipv6-action-assign
- name: reserved_ipv6_action_unassign
  property_count: 1
  slug: digital-ocean-reserved-ipv6-action-unassign
- name: route_create
  property_count: 2
  slug: digital-ocean-route-create
- name: route_update
  property_count: 1
  slug: digital-ocean-route-update
- name: sandbox_command_start
  property_count: 6
  slug: digital-ocean-sandbox-command-start
- name: sandbox_create
  property_count: 8
  slug: digital-ocean-sandbox-create
- name: sandbox_exec_start
  property_count: 7
  slug: digital-ocean-sandbox-exec-start
- name: sandbox_exec_stdin
  property_count: 3
  slug: digital-ocean-sandbox-exec-stdin
- name: search_tools_request
  property_count: 4
  slug: digital-ocean-search-tools-request
- name: ssh_key_name
  property_count: 0
  slug: digital-ocean-ssh-key-name
- name: sshKeys
  property_count: 4
  slug: digital-ocean-ssh-keys
- name: stream_event
  property_count: 16
  slug: digital-ocean-stream-event
- name: tags_array
  property_count: 0
  slug: digital-ocean-tags-array
- name: template_create
  property_count: 3
  slug: digital-ocean-template-create
- name: template_update
  property_count: 2
  slug: digital-ocean-template-update
- name: update_endpoint
  property_count: 3
  slug: digital-ocean-update-endpoint
- name: update_registry
  property_count: 1
  slug: digital-ocean-update-registry
- name: validate_registry
  property_count: 1
  slug: digital-ocean-validate-registry
- name: validation_result
  property_count: 8
  slug: digital-ocean-validation-result
- name: volume_action_post_attach
  property_count: 4
  slug: digital-ocean-volume-action-post-attach
- name: volume_action_post_detach
  property_count: 3
  slug: digital-ocean-volume-action-post-detach
- name: volume_action_post_resize
  property_count: 3
  slug: digital-ocean-volume-action-post-resize
- name: volumes_ext4
  property_count: 11
  slug: digital-ocean-volumes-ext4
- name: volumes_xfs
  property_count: 11
  slug: digital-ocean-volumes-xfs
- name: vpc_subnet_create
  property_count: 2
  slug: digital-ocean-vpc-subnet-create
- name: vpc_subnet_update
  property_count: 1
  slug: digital-ocean-vpc-subnet-update
jsonld:
- class_count: 120
  name: Digital Ocean Context
  property_count: 211
  slug: digital-ocean-context
layout: provider
mcp_servers:
- description: Remote MCP server at apps.mcp.digitalocean.com over HTTP.
  name: Digital Ocean MCP Server
  slug: digital-ocean
modified: '2026-05-30'
name: Digital Ocean
nav: Providers
network: true
overview: 'Digital Ocean publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 91 APIs, including Account API, Actions API, Apps API, and 88 more. Tagged areas include Cloud, Compute, Servers, Infrastructure, and Hosting.


  The Digital Ocean catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Digital Ocean''s developer surface includes changelog, authentication, getting-started guide, documentation, support, engineering blog, pricing, and 59 more developer resources.'
plans:
- name: Digital Ocean Plans Pricing
  plan_count: 20
  slug: digital-ocean-plans-pricing
- name: Digital Ocean Price Estimates
  plan_count: 0
  slug: digital-ocean-price-estimates
random_paper: 17
rate_limits:
- limit_count: 8
  name: Digital Ocean Rate Limits
  slug: digital-ocean-rate-limits
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  - ./spectral/ruleset.yml
  name: Digital Ocean — openapi rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: digital-ocean-openapi-spectral-rules
score:
  band: exemplar
  composite: 70.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: base
      contribution: -4.24
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 67.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.69
  coverage:
    artifact_dirs: 46
    catalog_earned: 84.3
    catalog_earned_first_party: 29.0
    catalog_gap: 30.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 23.5
    contract_quality: 65.2
    developer_ergonomics: 57.6
    discoverability: 83.3
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 25.0
  previous_composite: 70.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 97.8
      total: 91
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/digital-ocean/digital-ocean-2026-06-20T180020.png
security:
- kind: authentication
  name: Digital Ocean Authentication
  slug: digital-ocean-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Digital Ocean Domain Security
  slug: digital-ocean-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Digital Ocean Vulnerability Disclosure
  slug: digital-ocean-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
- kind: trust-center
  name: Digital Ocean Trust Center
  slug: digital-ocean-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 2
skills:
- name: digital-ocean-manage-ssh-keys
  slug: digital-ocean-manage-ssh-keys
  url: https://artifacts.apis.io/digital-ocean/skills/digital-ocean-manage-ssh-keys.md
- name: digital-ocean-uptime-create-and-monitor
  slug: digital-ocean-uptime-create-and-monitor
  url: https://artifacts.apis.io/digital-ocean/skills/digital-ocean-uptime-create-and-monitor.md
slug: digital-ocean
tags:
- Cloud
- Compute
- Servers
- Infrastructure
- Hosting
- Platform
- DevOps
website: https://www.digitalocean.com/
---
