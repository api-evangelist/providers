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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 610
  human_in_the_loop: 11
  name: Google Cloud Compute Engine Agentic Access
  operation_count: 1018
  slug: google-cloud-compute-engine-agentic-access
  summary_line: 1018 operations · 610 acting · 11 human-in-the-loop
api_count: 111
apis:
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: Manage persistent disks
  name: Google Cloud Compute Engine Disks API
  phrasing_intents:
  - id: compute.disks.delete
    intent: Delete a persistent disk
    question: How do I permanently delete a persistent disk?
  - id: compute.disks.update
    intent: Update a persistent disk
    question: Can I change a disk's size or IOPS after it's created?
  - id: compute.disks.get
    intent: Get a persistent disk
    question: What is the size and status of a persistent disk in my zone?
  - id: compute.disks.startAsyncReplication
    intent: Start asynchronous replication of a disk
    question: How do I start replicating a disk to a secondary disk asynchronously?
  - id: compute.disks.getIamPolicy
    intent: Get a disk's IAM access policy
    question: Who has access to a particular persistent disk?
  - id: compute.disks.createSnapshot
    intent: Create a snapshot of a disk
    question: How do I take a snapshot of a persistent disk?
  - id: compute.disks.list
    intent: List disks in a zone
    question: Which persistent disks exist in my zone?
  - id: compute.disks.insert
    intent: Create a persistent disk
    question: How do I create a persistent disk from an image or snapshot?
  phrasing_ops: 20
  slug: google-cloud-compute-engine-disks-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: Manage firewall rules
  name: Google Cloud Compute Engine Firewalls API
  phrasing_intents:
  - id: compute.firewalls.patch
    intent: Patch a global firewall rule
    question: How do I change just the allowed ports of a global firewall rule?
  - id: compute.firewalls.delete
    intent: Delete a global firewall rule
    question: How do I delete a global firewall rule?
  - id: compute.firewalls.update
    intent: Replace a global firewall rule
    question: How do I overwrite a global firewall rule with a full new definition?
  - id: compute.firewalls.get
    intent: Get a global firewall rule
    question: How do I see the source ranges and priority of one firewall rule?
  - id: compute.firewalls.list
    intent: List global firewall rules
    question: Which firewall rules exist in my project?
  - id: compute.firewalls.insert
    intent: Create a global firewall rule
    question: How do I allow HTTP traffic from a range of IPs to my project?
  - id: compute.firewalls.testIamPermissions
    intent: Check IAM permissions on a firewall
    question: Does my service account have permission to manage a firewall rule?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-firewalls-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: Manage virtual machine instances
  name: Google Cloud Compute Engine Instances API
  phrasing_intents:
  - id: compute.instances.deleteAccessConfig
    intent: Delete a NIC access config
    question: How do I remove an access config from an instance's network interface?
  - id: compute.instances.attachDisk
    intent: Attach a disk to an instance
    question: How do I attach an existing persistent disk to a running instance?
  - id: compute.instances.reset
    intent: Reset an instance
    question: How do I hard reset a stopped instance without a graceful shutdown?
  - id: compute.instances.updateShieldedInstanceConfig
    intent: Update a Shielded Instance config
    question: How do I enable vTPM on a stopped Shielded Instance?
  - id: compute.instances.updateNetworkInterface
    intent: Update an instance's network interface
    question: How do I change the alias IP ranges on an instance's network interface?
  - id: compute.instances.removeResourcePolicies
    intent: Remove resource policies from an instance
    question: How do I detach a snapshot or backup policy from an instance?
  - id: compute.instances.testIamPermissions
    intent: Check IAM permissions on an instance
    question: Which IAM permissions does my service account have on a specific instance?
  - id: compute.instances.setServiceAccount
    intent: Set the service account on an instance
    question: How do I change the service account and scopes on an existing instance?
  phrasing_ops: 51
  slug: google-cloud-compute-engine-instances-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: Manage VPC networks
  name: Google Cloud Compute Engine Networks API
  phrasing_intents:
  - id: compute.networks.insert
    intent: Create a global network
    question: How do I create a new VPC network in a project?
  - id: compute.networks.list
    intent: List global networks
    question: Which VPC networks exist in my project?
  - id: compute.networks.listPeeringRoutes
    intent: List routes exchanged over peering
    question: What routes does a network peer exchange?
  - id: compute.networks.addPeering
    intent: Add a network peering
    question: How do I peer my VPC network with another network?
  - id: compute.networks.getEffectiveFirewalls
    intent: Get effective firewall rules on a network
    question: What firewall rules apply to a network once all rules are combined?
  - id: compute.networks.requestRemovePeering
    intent: Request to remove a network peering
    question: How do I ask to remove a peering from a network?
  - id: compute.networks.updatePeering
    intent: Update a network peering
    question: How do I change the routes exported or imported on a network peering?
  - id: compute.networks.removePeering
    intent: Remove a network peering
    question: How do I permanently remove a peering from a network?
  phrasing_ops: 13
  slug: google-cloud-compute-engine-networks-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Cloud Compute Engine Addresses API from Google Cloud Compute Engine — 6 operation(s) for cloud compute engine addresses.
  name: Google Cloud Compute Engine Cloud Compute Engine Addresses API
  phrasing_intents:
  - id: compute.addresses.setLabels
    intent: Set labels on an address
    question: How do I tag a regional address with labels?
  - id: compute.addresses.insert
    intent: Reserve a regional address
    question: How do I reserve a static external IP address in a region?
  - id: compute.addresses.list
    intent: List regional addresses
    question: Which static IP addresses are reserved in a region?
  - id: compute.addresses.get
    intent: Get a regional address
    question: What IP address and status does a regional address have?
  - id: compute.addresses.delete
    intent: Delete a regional address
    question: How do I release a reserved regional address?
  - id: compute.addresses.aggregatedList
    intent: List all regional addresses across regions
    question: Which addresses exist across every region in a project?
  - id: compute.addresses.testIamPermissions
    intent: Test IAM permissions on an address
    question: Does my service account have permission to move an address?
  - id: compute.addresses.move
    intent: Move a regional address to another project
    question: How do I move a reserved address to a different project?
  phrasing_ops: 8
  slug: google-cloud-compute-engine-addresses-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Cloud Compute Engine Advice API from Google Cloud Compute Engine — 3 operation(s) for cloud compute engine advice.
  name: Google Cloud Compute Engine Cloud Compute Engine Advice API
  phrasing_intents:
  - id: compute.advice.calendarMode
    intent: Advise on when to create future instances
    question: How do I plan creating VMs with accelerators in a future time window?
  - id: compute.advice.capacity
    intent: Advise on real-time capacity decisions
    question: Which zone should I deploy to to maximize my chances of getting capacity?
  - id: compute.advice.capacityHistory
    intent: Get capacity history for a region
    question: What was the capacity history for a machine type in a region?
  phrasing_ops: 3
  slug: google-cloud-compute-engine-advice-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Cloud Compute Engine Autoscalers API from Google Cloud Compute Engine — 4 operation(s) for cloud compute engine autoscalers.
  name: Google Cloud Compute Engine Cloud Compute Engine Autoscalers API
  phrasing_intents:
  - id: compute.autoscalers.testIamPermissions
    intent: Test IAM permissions on an autoscaler
    question: Which IAM permissions does my account have on a zonal autoscaler?
  - id: compute.autoscalers.update
    intent: Update an autoscaler
    question: How do I change the autoscaling policy of an existing autoscaler?
  - id: compute.autoscalers.list
    intent: List autoscalers in a zone
    question: What autoscalers exist in my zone?
  - id: compute.autoscalers.patch
    intent: Patch an autoscaler
    question: Can I change just the autoscaling policy of an autoscaler without resending the rest?
  - id: compute.autoscalers.insert
    intent: Create an autoscaler
    question: How do I autoscale a managed instance group?
  - id: compute.autoscalers.delete
    intent: Delete an autoscaler
    question: How do I stop autoscaling by deleting an autoscaler?
  - id: compute.autoscalers.get
    intent: Get an autoscaler
    question: What policy and status does a specific autoscaler have?
  - id: compute.autoscalers.aggregatedList
    intent: List autoscalers across all zones
    question: Which autoscalers exist across every zone in my project?
  phrasing_ops: 8
  slug: google-cloud-compute-engine-autoscalers-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Cloud Compute Engine Hosts API from Google Cloud Compute Engine — 3 operation(s) for cloud compute engine hosts.
  name: Google Cloud Compute Engine Cloud Compute Engine Hosts API
  phrasing_intents:
  - id: compute.hosts.getVersion
    intent: Get a host's SBOM version
    question: Which software bill of materials version is running on my dedicated host?
  - id: compute.hosts.get
    intent: Get a dedicated host
    question: What is the status and capacity of a specific dedicated host?
  - id: compute.hosts.list
    intent: List dedicated hosts in a zone
    question: Which dedicated hosts are available in a zone?
  phrasing_ops: 3
  slug: google-cloud-compute-engine-hosts-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Cloud Compute Engine Images API from Google Cloud Compute Engine — 8 operation(s) for cloud compute engine images.
  name: Google Cloud Compute Engine Cloud Compute Engine Images API
  phrasing_intents:
  - id: compute.images.list
    intent: List custom images in a project
    question: Which custom images have I uploaded to my project?
  - id: compute.images.insert
    intent: Create a custom image from a disk or snapshot
    question: How do I upload a custom OS image to my project?
  - id: compute.images.delete
    intent: Delete a custom image
    question: How do I delete a custom image I no longer need?
  - id: compute.images.get
    intent: Get a custom image
    question: What are the details of one custom image?
  - id: compute.images.patch
    intent: Rename an image to a new family
    question: Can I put an existing public image into a new image family?
  - id: compute.images.setIamPolicy
    intent: Replace an image's access policy
    question: How do I replace the IAM policy on an image?
  - id: compute.images.getFromFamily
    intent: Get the latest image from an image family
    question: What is the newest image in a public image family?
  - id: compute.images.getIamPolicy
    intent: Get an image's access policy
    question: What access permissions does a caller have on an image?
  phrasing_ops: 11
  slug: google-cloud-compute-engine-images-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Cloud Compute Engine Interconnects API from Google Cloud Compute Engine — 5 operation(s) for cloud compute engine interconnects.
  name: Google Cloud Compute Engine Cloud Compute Engine Interconnects API
  phrasing_intents:
  - id: compute.interconnects.getDiagnostics
    intent: Get diagnostics for an interconnect
    question: How do I check the diagnostic state of a Cloud Interconnect?
  - id: compute.interconnects.delete
    intent: Delete an interconnect
    question: How do I remove a Cloud Interconnect I no longer use?
  - id: compute.interconnects.patch
    intent: Update an interconnect
    question: How do I change the link type on an existing interconnect?
  - id: compute.interconnects.get
    intent: Get an interconnect
    question: What type and location is a Cloud Interconnect?
  - id: compute.interconnects.getMacsecConfig
    intent: Get MACsec config for an interconnect
    question: What MACsec settings are configured on my interconnect?
  - id: compute.interconnects.insert
    intent: Create an interconnect
    question: How do I create a Cloud Interconnect to my on-premises network?
  - id: compute.interconnects.list
    intent: List interconnects
    question: Which interconnects exist in my project?
  - id: compute.interconnects.setLabels
    intent: Set labels on an interconnect
    question: How do I tag an interconnect with labels?
  phrasing_ops: 8
  slug: google-cloud-compute-engine-interconnects-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Cloud Compute Engine Licenses API from Google Cloud Compute Engine — 5 operation(s) for cloud compute engine licenses.
  name: Google Cloud Compute Engine Cloud Compute Engine Licenses API
  phrasing_intents:
  - id: compute.licenses.setIamPolicy
    intent: Set the IAM policy on a license
    question: How do I replace the access control policy on a license?
  - id: compute.licenses.getIamPolicy
    intent: Get the IAM policy on a license
    question: Who is allowed access to a license?
  - id: compute.licenses.insert
    intent: Create a license
    question: How do I create a new license for a Cloud Marketplace image?
  - id: compute.licenses.list
    intent: List licenses in a project
    question: Which licenses are available in my project?
  - id: compute.licenses.delete
    intent: Delete a license
    question: How do I delete a license I no longer need?
  - id: compute.licenses.update
    intent: Update a license
    question: Can I change the description or coattached licenses on an existing license?
  - id: compute.licenses.get
    intent: Get a license
    question: What are the details of a specific license?
  - id: compute.licenses.testIamPermissions
    intent: Check permissions on a license
    question: Does my service account have the permission to manage a license?
  phrasing_ops: 8
  slug: google-cloud-compute-engine-licenses-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Cloud Compute Engine Projects API from Google Cloud Compute Engine — 14 operation(s) for cloud compute engine projects.
  name: Google Cloud Compute Engine Cloud Compute Engine Projects API
  phrasing_intents:
  - id: compute.projects.setDefaultNetworkTier
    intent: Set the project's default network tier
    question: How do I set the default network tier for all new addresses and instances in a project?
  - id: compute.projects.setCommonInstanceMetadata
    intent: Set common instance metadata for a project
    question: How do I set metadata that applies to every instance in a project?
  - id: compute.projects.getXpnHost
    intent: Get the shared VPC host project
    question: Which shared VPC host project is my project linked to?
  - id: compute.projects.disableXpnResource
    intent: Disable a service project from a shared VPC host
    question: How do I stop a service project from using subnets in my shared VPC host?
  - id: compute.projects.setUsageExportBucket
    intent: Set the usage export bucket for a project
    question: How do I export Compute Engine usage reports to a Cloud Storage bucket?
  - id: compute.projects.enableXpnResource
    intent: Enable a service project on a shared VPC host
    question: How do I let a service project use subnets in my shared VPC host?
  - id: compute.projects.getXpnResources
    intent: List service projects in a shared VPC host
    question: Which service projects are attached to my shared VPC host?
  - id: compute.projects.moveDisk
    intent: Move a persistent disk to another zone
    question: How do I move a persistent disk to a different zone?
  phrasing_ops: 14
  slug: google-cloud-compute-engine-projects-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Cloud Compute Engine Regions API from Google Cloud Compute Engine — 2 operation(s) for cloud compute engine regions.
  name: Google Cloud Compute Engine Cloud Compute Engine Regions API
  phrasing_intents:
  - id: compute.regions.list
    intent: List regions in a project
    question: Which regions are available to my Google Cloud project?
  - id: compute.regions.get
    intent: Get a region
    question: What is the status of a specific region?
  phrasing_ops: 2
  slug: google-cloud-compute-engine-regions-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Cloud Compute Engine Reservations API from Google Cloud Compute Engine — 8 operation(s) for cloud compute engine reservations.
  name: Google Cloud Compute Engine Cloud Compute Engine Reservations API
  phrasing_intents:
  - id: compute.reservations.get
    intent: Get a zonal reservation
    question: What are the details of one reservation in a zone?
  - id: compute.reservations.delete
    intent: Delete a zonal reservation
    question: How do I delete a reservation in a zone?
  - id: compute.reservations.update
    intent: Update a zonal reservation's share settings
    question: Can I change how a zonal reservation is shared?
  - id: compute.reservations.performMaintenance
    intent: Perform maintenance on a zonal reservation
    question: Can I trigger maintenance on a zonal reservation?
  - id: compute.reservations.getIamPolicy
    intent: Get the IAM policy of a zonal reservation
    question: Who has access to a zonal reservation?
  - id: compute.reservations.setIamPolicy
    intent: Set the IAM policy of a zonal reservation
    question: How do I grant access to a zonal reservation?
  - id: compute.reservations.insert
    intent: Create a zonal reservation
    question: How do I reserve CPUs or memory in a zone?
  - id: compute.reservations.list
    intent: List zonal reservations
    question: Which reservations exist in a zone?
  phrasing_ops: 11
  slug: google-cloud-compute-engine-reservations-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Cloud Compute Engine Rollouts API from Google Cloud Compute Engine — 5 operation(s) for cloud compute engine rollouts.
  name: Google Cloud Compute Engine Cloud Compute Engine Rollouts API
  phrasing_intents:
  - id: compute.rollouts.advance
    intent: Advance a rollout to the next wave
    question: How do I move a rollout to its next wave?
  - id: compute.rollouts.pause
    intent: Pause a rollout
    question: How do I temporarily stop a rollout?
  - id: compute.rollouts.cancel
    intent: Cancel a rollout
    question: How do I cancel a rollout that's still in progress?
  - id: compute.rollouts.get
    intent: Get a rollout
    question: What are the details of a specific rollout?
  - id: compute.rollouts.delete
    intent: Delete a rollout
    question: How do I delete a rollout I no longer need?
  - id: compute.rollouts.resume
    intent: Resume a paused rollout
    question: How do I restart a rollout that was paused?
  - id: compute.rollouts.list
    intent: List rollouts in a project
    question: Which rollouts exist in my project?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-rollouts-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Cloud Compute Engine Routers API from Google Cloud Compute Engine — 18 operation(s) for cloud compute engine routers.
  name: Google Cloud Compute Engine Cloud Compute Engine Routers API
  phrasing_intents:
  - id: compute.routers.updateNamedSet
    intent: Create or update a router named set
    question: How do I create a named set of IP ranges for a Cloud Router?
  - id: compute.routers.patchRoutePolicy
    intent: Patch a router route policy
    question: How do I change the terms of a route policy on a Cloud Router?
  - id: compute.routers.deleteRoutePolicy
    intent: Delete a route policy from a router
    question: How do I remove a route policy from a Cloud Router?
  - id: compute.routers.aggregatedList
    intent: List routers across all regions
    question: Which Cloud Routers exist across every region in my project?
  - id: compute.routers.patchNamedSet
    intent: Patch a router named set
    question: How do I add or remove elements from a named set on a router?
  - id: compute.routers.update
    intent: Replace a Cloud Router's configuration
    question: How do I fully replace a Cloud Router's configuration?
  - id: compute.routers.delete
    intent: Delete a Cloud Router
    question: How do I delete a Cloud Router?
  - id: compute.routers.get
    intent: Get a Cloud Router
    question: What BGP peers and NATs does a Cloud Router have?
  phrasing_ops: 22
  slug: google-cloud-compute-engine-routers-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Cloud Compute Engine Routes API from Google Cloud Compute Engine — 3 operation(s) for cloud compute engine routes.
  name: Google Cloud Compute Engine Cloud Compute Engine Routes API
  phrasing_intents:
  - id: compute.routes.delete
    intent: Delete a global route
    question: How do I remove a route from my project's global route table?
  - id: compute.routes.get
    intent: Get a global route
    question: How do I look up a route in my project's global route table?
  - id: compute.routes.list
    intent: List global routes
    question: Which routes are in my project's global route table?
  - id: compute.routes.insert
    intent: Create a global route
    question: How do I add a route to my project's global route table?
  - id: compute.routes.testIamPermissions
    intent: Test IAM permissions on a route
    question: Does my account have permission to manage a specific route?
  phrasing_ops: 5
  slug: google-cloud-compute-engine-routes-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Cloud Compute Engine Snapshots API from Google Cloud Compute Engine — 7 operation(s) for cloud compute engine snapshots.
  name: Google Cloud Compute Engine Cloud Compute Engine Snapshots API
  phrasing_intents:
  - id: compute.snapshots.setLabels
    intent: Set labels on a snapshot
    question: How do I tag a snapshot with labels?
  - id: compute.snapshots.insert
    intent: Create a snapshot from a disk
    question: How do I create a snapshot of a disk?
  - id: compute.snapshots.list
    intent: List snapshots in a project
    question: Which snapshots exist in my project?
  - id: compute.snapshots.get
    intent: Get a snapshot
    question: What is the status and size of a snapshot?
  - id: compute.snapshots.delete
    intent: Delete a snapshot
    question: How do I delete a snapshot?
  - id: compute.snapshots.setIamPolicy
    intent: Replace a snapshot's IAM policy
    question: How do I change who can access a snapshot?
  - id: compute.snapshots.testIamPermissions
    intent: Check permissions on a snapshot
    question: What permissions does my account have on a snapshot?
  - id: compute.snapshots.getIamPolicy
    intent: Get a snapshot's IAM policy
    question: Who has access to a snapshot?
  phrasing_ops: 9
  slug: google-cloud-compute-engine-snapshots-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Cloud Compute Engine Subnetworks API from Google Cloud Compute Engine — 9 operation(s) for cloud compute engine subnetworks.
  name: Google Cloud Compute Engine Cloud Compute Engine Subnetworks API
  phrasing_intents:
  - id: compute.subnetworks.aggregatedList
    intent: List subnetworks across a project
    question: Which subnetworks exist in a project, across all regions and zones?
  - id: compute.subnetworks.expandIpCidrRange
    intent: Expand a subnetwork's IP range
    question: How do I grow the IP address range of an existing subnetwork?
  - id: compute.subnetworks.setPrivateIpGoogleAccess
    intent: Control Private Google Access on a subnetwork
    question: How do I let VMs in a subnetwork reach Google APIs without external IPs?
  - id: compute.subnetworks.listUsable
    intent: List subnetworks usable in a project
    question: Which subnetworks in my project can I actually use for new instances?
  - id: compute.subnetworks.patch
    intent: Update a subnetwork's settings
    question: How do I change the description or enable flow logs on an existing subnetwork?
  - id: compute.subnetworks.get
    intent: Get a subnetwork's details
    question: What IP range and gateway does a specific subnetwork have?
  - id: compute.subnetworks.delete
    intent: Delete a subnetwork
    question: How do I delete a subnetwork I no longer need?
  - id: compute.subnetworks.getIamPolicy
    intent: Get a subnetwork's IAM policy
    question: What IAM permissions are set on a subnetwork?
  phrasing_ops: 12
  slug: google-cloud-compute-engine-subnetworks-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Cloud Compute Engine Zones API from Google Cloud Compute Engine — 2 operation(s) for cloud compute engine zones.
  name: Google Cloud Compute Engine Cloud Compute Engine Zones API
  phrasing_intents:
  - id: compute.zones.list
    intent: List compute zones in a project
    question: Which compute zones are available in my project?
  - id: compute.zones.get
    intent: Get a compute zone
    question: What is the status of one specific zone?
  phrasing_ops: 2
  slug: google-cloud-compute-engine-zones-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The AcceleratorTypes API from Google Cloud Compute Engine — 3 operation(s) for acceleratortypes.
  name: Google Cloud Compute Engine Accelerator Types API
  phrasing_intents:
  - id: compute.acceleratorTypes.get
    intent: Get one accelerator type
    question: What are the details of a specific GPU accelerator type in a zone?
  - id: compute.acceleratorTypes.aggregatedList
    intent: List accelerator types across all zones
    question: Which accelerator types are available across every zone in my project?
  - id: compute.acceleratorTypes.list
    intent: List accelerator types in one zone
    question: What accelerator types can I use in a particular zone?
  phrasing_ops: 3
  slug: google-cloud-compute-engine-acceleratortypes-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The BackendBuckets API from Google Cloud Compute Engine — 10 operation(s) for backendbuckets.
  name: Google Cloud Compute Engine Backend Buckets API
  phrasing_intents:
  - id: compute.backendBuckets.addSignedUrlKey
    intent: Add a key for signed URLs on a backend bucket
    question: How do I let signed URLs access a backend bucket?
  - id: compute.backendBuckets.patch
    intent: Patch a backend bucket's settings
    question: How do I turn on Cloud CDN for a backend bucket without resending everything?
  - id: compute.backendBuckets.delete
    intent: Delete a backend bucket
    question: How do I delete a backend bucket?
  - id: compute.backendBuckets.update
    intent: Replace a backend bucket's settings
    question: How do I replace the whole configuration of a backend bucket?
  - id: compute.backendBuckets.get
    intent: Get a backend bucket
    question: What is configured on a backend bucket?
  - id: compute.backendBuckets.listUsable
    intent: List backend buckets usable in a project
    question: Which backend buckets can I use in my project?
  - id: compute.backendBuckets.deleteSignedUrlKey
    intent: Delete a signed URL key from a backend bucket
    question: How do I revoke a signed URL key on a backend bucket?
  - id: compute.backendBuckets.setIamPolicy
    intent: Set the IAM policy on a backend bucket
    question: How do I change who can access a backend bucket?
  phrasing_ops: 14
  slug: google-cloud-compute-engine-backendbuckets-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The BackendServices API from Google Cloud Compute Engine — 13 operation(s) for backendservices.
  name: Google Cloud Compute Engine Backend Services API
  phrasing_intents:
  - id: compute.backendServices.get
    intent: Get a global backend service
    question: How do I look up a global backend service by name?
  - id: compute.backendServices.patch
    intent: Patch a global backend service
    question: Can I change just the health checks on a backend service without resending everything?
  - id: compute.backendServices.delete
    intent: Delete a global backend service
    question: How do I delete a global backend service?
  - id: compute.backendServices.update
    intent: Update a global backend service
    question: How do I change the health checks on a global backend service?
  - id: compute.backendServices.listUsable
    intent: List backend services usable for load balancers
    question: Which backend services can I use for an Application Load Balancer?
  - id: compute.backendServices.aggregatedList
    intent: List all backend services across regions
    question: What backend services exist in every region of my project?
  - id: compute.backendServices.list
    intent: List global backend services
    question: Which global backend services are in my project?
  - id: compute.backendServices.insert
    intent: Create a global backend service
    question: How do I create a backend service for a global external load balancer?
  phrasing_ops: 17
  slug: google-cloud-compute-engine-backendservices-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The CrossSiteNetworks API from Google Cloud Compute Engine — 2 operation(s) for crosssitenetworks.
  name: Google Cloud Compute Engine Cross Site Networks API
  phrasing_intents:
  - id: compute.crossSiteNetworks.list
    intent: List cross-site networks
    question: Which cross-site networks exist in my project?
  - id: compute.crossSiteNetworks.insert
    intent: Create a cross-site network
    question: How do I create a cross-site network for cross-origin requests?
  - id: compute.crossSiteNetworks.delete
    intent: Delete a cross-site network
    question: How do I delete a cross-site network?
  - id: compute.crossSiteNetworks.patch
    intent: Update a cross-site network
    question: Can I change the description of an existing cross-site network?
  - id: compute.crossSiteNetworks.get
    intent: Get a cross-site network
    question: What is the description of one cross-site network?
  phrasing_ops: 5
  slug: google-cloud-compute-engine-crosssitenetworks-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The DiskTypes API from Google Cloud Compute Engine — 3 operation(s) for disktypes.
  name: Google Cloud Compute Engine Disk Types API
  phrasing_intents:
  - id: compute.diskTypes.aggregatedList
    intent: List disk types across all zones
    question: Which disk types are available across every zone in my project?
  - id: compute.diskTypes.get
    intent: Get one disk type in a zone
    question: What is the description of a specific disk type in a zone?
  - id: compute.diskTypes.list
    intent: List disk types in one zone
    question: What disk types can I use in a particular zone?
  phrasing_ops: 3
  slug: google-cloud-compute-engine-disktypes-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The ExternalVpnGateways API from Google Cloud Compute Engine — 4 operation(s) for externalvpngateways.
  name: Google Cloud Compute Engine External Vpn Gateways API
  phrasing_intents:
  - id: compute.externalVpnGateways.get
    intent: Get an external VPN gateway
    question: What IP addresses and interfaces does a specific external VPN gateway have?
  - id: compute.externalVpnGateways.delete
    intent: Delete an external VPN gateway
    question: How do I remove an external VPN gateway I no longer use?
  - id: compute.externalVpnGateways.testIamPermissions
    intent: Check IAM permissions on an external VPN gateway
    question: Which IAM permissions does my service account have on an external VPN gateway?
  - id: compute.externalVpnGateways.insert
    intent: Create an external VPN gateway
    question: How do I add an external VPN gateway to my project?
  - id: compute.externalVpnGateways.list
    intent: List external VPN gateways
    question: Which external VPN gateways exist in my project?
  - id: compute.externalVpnGateways.setLabels
    intent: Set labels on an external VPN gateway
    question: How do I tag an external VPN gateway with labels?
  phrasing_ops: 6
  slug: google-cloud-compute-engine-externalvpngateways-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The FirewallPolicies API from Google Cloud Compute Engine — 15 operation(s) for firewallpolicies.
  name: Google Cloud Compute Engine Firewall Policies API
  phrasing_intents:
  - id: compute.firewallPolicies.getRule
    intent: Get a rule by priority in a firewall policy
    question: How do I read a single rule from a firewall policy by its priority?
  - id: compute.firewallPolicies.patchRule
    intent: Patch a rule in a firewall policy
    question: How do I change the match or action of one rule in a firewall policy?
  - id: compute.firewallPolicies.getAssociation
    intent: Get a firewall policy association
    question: How do I look up one association on a firewall policy by name?
  - id: compute.firewallPolicies.move
    intent: Move a firewall policy to a folder or organization
    question: How do I move a firewall policy to a different folder or organization?
  - id: compute.firewallPolicies.cloneRules
    intent: Copy rules from one firewall policy to another
    question: How do I copy all the rules from one firewall policy into another?
  - id: compute.firewallPolicies.removeRule
    intent: Remove a rule from a firewall policy
    question: How do I delete a rule from a firewall policy by priority?
  - id: compute.firewallPolicies.insert
    intent: Create a firewall policy
    question: How do I create a new firewall policy in an organization?
  - id: compute.firewallPolicies.list
    intent: List firewall policies in a folder or organization
    question: Which firewall policies are configured in my organization?
  phrasing_ops: 18
  slug: google-cloud-compute-engine-firewallpolicies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The FutureReservations API from Google Cloud Compute Engine — 4 operation(s) for futurereservations.
  name: Google Cloud Compute Engine Future Reservations API
  phrasing_intents:
  - id: compute.futureReservations.insert
    intent: Create a future reservation
    question: How do I reserve VM capacity for a future date?
  - id: compute.futureReservations.list
    intent: List future reservations in a zone
    question: Which future reservations have I reserved for VMs in a zone?
  - id: compute.futureReservations.cancel
    intent: Cancel a future reservation
    question: Can I cancel a future reservation before it delivers?
  - id: compute.futureReservations.get
    intent: Get a future reservation
    question: What are the details of one future reservation?
  - id: compute.futureReservations.delete
    intent: Delete a future reservation
    question: How do I permanently delete a future reservation?
  - id: compute.futureReservations.update
    intent: Update a future reservation
    question: Can I change the description or time window of an existing future reservation?
  - id: compute.futureReservations.aggregatedList
    intent: List future reservations across zones
    question: Can I see all my future reservations across every zone in a project?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-futurereservations-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The GlobalAddresses API from Google Cloud Compute Engine — 5 operation(s) for globaladdresses.
  name: Google Cloud Compute Engine Global Addresses API
  phrasing_intents:
  - id: compute.globalAddresses.get
    intent: Get a global address
    question: How do I look up a global static IP address in my project?
  - id: compute.globalAddresses.delete
    intent: Delete a global address
    question: How do I release a global static IP address I no longer need?
  - id: compute.globalAddresses.insert
    intent: Reserve a global static IP address
    question: How do I reserve a global external IP address for a load balancer?
  - id: compute.globalAddresses.list
    intent: List global addresses
    question: Which global static IP addresses are reserved in my project?
  - id: compute.globalAddresses.move
    intent: Move a global address to another project
    question: How do I move a global address from one project to another?
  - id: compute.globalAddresses.testIamPermissions
    intent: Test IAM permissions on a global address
    question: What permissions does my service account have on a global address?
  - id: compute.globalAddresses.setLabels
    intent: Set labels on a global address
    question: How do I tag a global address with labels?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-globaladdresses-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The GlobalForwardingRules API from Google Cloud Compute Engine — 4 operation(s) for globalforwardingrules.
  name: Google Cloud Compute Engine Global Forwarding Rules API
  phrasing_intents:
  - id: compute.globalForwardingRules.get
    intent: Get a global forwarding rule
    question: How do I look up a global forwarding rule by name?
  - id: compute.globalForwardingRules.delete
    intent: Delete a global forwarding rule
    question: How do I delete a global forwarding rule?
  - id: compute.globalForwardingRules.patch
    intent: Patch a global forwarding rule
    question: Can I change the network tier of a global forwarding rule?
  - id: compute.globalForwardingRules.setLabels
    intent: Set labels on a global forwarding rule
    question: How do I tag a global forwarding rule with labels?
  - id: compute.globalForwardingRules.insert
    intent: Create a global forwarding rule
    question: How do I create a global forwarding rule for an IP address and target?
  - id: compute.globalForwardingRules.list
    intent: List global forwarding rules
    question: Which global forwarding rules exist in my project?
  - id: compute.globalForwardingRules.setTarget
    intent: Change the target of a global forwarding rule
    question: How do I point an existing global forwarding rule at a new target?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-globalforwardingrules-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The GlobalFrontendSettings API from Google Cloud Compute Engine — 1 operation(s) for globalfrontendsettings.
  name: Google Cloud Compute Engine Global Frontend Settings API
  phrasing_intents:
  - id: compute.globalFrontendSettings.get
    intent: Get global frontend billing settings
    question: What billing bundle type are my global frontend settings using?
  - id: compute.globalFrontendSettings.patch
    intent: Change global frontend billing settings
    question: How do I change the billing bundle type for my global frontend settings?
  phrasing_ops: 2
  slug: google-cloud-compute-engine-globalfrontendsettings-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The GlobalNetworkEndpointGroups API from Google Cloud Compute Engine — 5 operation(s) for globalnetworkendpointgroups.
  name: Google Cloud Compute Engine Global Network Endpoint Groups API
  phrasing_intents:
  - id: compute.globalNetworkEndpointGroups.delete
    intent: Delete a global network endpoint group
    question: Can I delete a global network endpoint group that a backend service still references?
  - id: compute.globalNetworkEndpointGroups.get
    intent: Get a global network endpoint group
    question: What type and default port does a global network endpoint group have?
  - id: compute.globalNetworkEndpointGroups.insert
    intent: Create a global network endpoint group
    question: How do I create a global NEG for Cloud Run or App Engine backends?
  - id: compute.globalNetworkEndpointGroups.list
    intent: List global network endpoint groups
    question: Which global network endpoint groups exist in my project?
  - id: compute.globalNetworkEndpointGroups.listNetworkEndpoints
    intent: List endpoints in a global NEG
    question: Which network endpoints are attached to a global network endpoint group?
  - id: compute.globalNetworkEndpointGroups.attachNetworkEndpoints
    intent: Attach endpoints to a global NEG
    question: How do I attach a Cloud Run service to a global network endpoint group?
  - id: compute.globalNetworkEndpointGroups.detachNetworkEndpoints
    intent: Detach endpoints from a global NEG
    question: How do I remove endpoints from a global network endpoint group?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-globalnetworkendpointgroups-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The GlobalOperations API from Google Cloud Compute Engine — 4 operation(s) for globaloperations.
  name: Google Cloud Compute Engine Global Operations API
  phrasing_intents:
  - id: compute.globalOperations.aggregatedList
    intent: List global operations across all scopes
    question: How do I see every global operation across zones and regions in one project?
  - id: compute.globalOperations.list
    intent: List global operations in a project
    question: Which global operations have run in my project?
  - id: compute.globalOperations.delete
    intent: Delete a global operation
    question: Can I delete a global operation that is still running?
  - id: compute.globalOperations.get
    intent: Get a global operation
    question: Has a particular global operation finished?
  - id: compute.globalOperations.wait
    intent: Wait for a global operation to complete
    question: How do I wait for a global operation to finish?
  phrasing_ops: 5
  slug: google-cloud-compute-engine-globaloperations-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The GlobalOrganizationOperations API from Google Cloud Compute Engine — 2 operation(s) for globalorganizationoperations.
  name: Google Cloud Compute Engine Global Organization Operations API
  phrasing_intents:
  - id: compute.globalOrganizationOperations.delete
    intent: Delete a global organization operation
    question: Can I remove an operation record from my organization?
  - id: compute.globalOrganizationOperations.get
    intent: Get a global organization operation
    question: How do I check the status of an operation across my organization?
  - id: compute.globalOrganizationOperations.list
    intent: List global organization operations
    question: Which operations ran across my organization?
  phrasing_ops: 3
  slug: google-cloud-compute-engine-globalorganizationoperations-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The GlobalPublicDelegatedPrefixes API from Google Cloud Compute Engine — 2 operation(s) for globalpublicdelegatedprefixes.
  name: Google Cloud Compute Engine Global Public Delegated Prefixes API
  phrasing_intents:
  - id: compute.globalPublicDelegatedPrefixes.get
    intent: Get a global public delegated prefix
    question: How do I look up a public delegated prefix in my project?
  - id: compute.globalPublicDelegatedPrefixes.delete
    intent: Delete a global public delegated prefix
    question: How do I remove a public delegated prefix I no longer need?
  - id: compute.globalPublicDelegatedPrefixes.patch
    intent: Update a global public delegated prefix
    question: How do I change the description of a public delegated prefix?
  - id: compute.globalPublicDelegatedPrefixes.insert
    intent: Create a global public delegated prefix
    question: How do I delegate an IPv6 prefix to a partner?
  - id: compute.globalPublicDelegatedPrefixes.list
    intent: List global public delegated prefixes
    question: Which public delegated prefixes exist in my project?
  phrasing_ops: 5
  slug: google-cloud-compute-engine-globalpublicdelegatedprefixes-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The GlobalVmExtensionPolicies API from Google Cloud Compute Engine — 4 operation(s) for globalvmextensionpolicies.
  name: Google Cloud Compute Engine Global Vm Extension Policies API
  phrasing_intents:
  - id: compute.globalVmExtensionPolicies.list
    intent: List global VM extension policies
    question: Which global VM extension policies exist in my project?
  - id: compute.globalVmExtensionPolicies.insert
    intent: Create a global VM extension policy
    question: How do I apply a policy to all VMs in a project?
  - id: compute.globalVmExtensionPolicies.aggregatedList
    intent: List VM extension policies across all scopes
    question: Can I see VM extension policies from every scope in one aggregated call?
  - id: compute.globalVmExtensionPolicies.update
    intent: Update a global VM extension policy
    question: How do I change the extension policies on an existing global policy?
  - id: compute.globalVmExtensionPolicies.get
    intent: Get a global VM extension policy
    question: What extension policies does a specific global policy apply?
  - id: compute.globalVmExtensionPolicies.delete
    intent: Purge scoped resources and delete a global policy
    question: How do I remove a global VM extension policy and its scoped resources?
  phrasing_ops: 6
  slug: google-cloud-compute-engine-globalvmextensionpolicies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The HttpHealthChecks API from Google Cloud Compute Engine — 3 operation(s) for httphealthchecks.
  name: Google Cloud Compute Engine HTTP Health Checks API
  phrasing_intents:
  - id: compute.httpHealthChecks.patch
    intent: Patch a global HTTP health check
    question: Can I change just the request path of an HTTP health check without resending the rest?
  - id: compute.httpHealthChecks.delete
    intent: Delete a global HTTP health check
    question: How do I remove an HTTP health check I no longer use?
  - id: compute.httpHealthChecks.update
    intent: Replace a global HTTP health check
    question: How do I change the host or request path of an HTTP health check?
  - id: compute.httpHealthChecks.get
    intent: Get a global HTTP health check
    question: How do I read the host, port and path of an HTTP health check?
  - id: compute.httpHealthChecks.insert
    intent: Create a global HTTP health check
    question: How do I create an HTTP health check for a global load balancer?
  - id: compute.httpHealthChecks.list
    intent: List global HTTP health checks
    question: Which HTTP health checks exist in my project?
  - id: compute.httpHealthChecks.testIamPermissions
    intent: Check IAM permissions on a health check
    question: What permissions does my service account have on an HTTP health check?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-httphealthchecks-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The HttpsHealthChecks API from Google Cloud Compute Engine — 3 operation(s) for httpshealthchecks.
  name: Google Cloud Compute Engine HTTPS Health Checks API
  phrasing_intents:
  - id: compute.httpsHealthChecks.testIamPermissions
    intent: Check which IAM permissions I have on an HTTPS health check
    question: Which permissions do I hold on an HTTPS health check?
  - id: compute.httpsHealthChecks.get
    intent: Get an HTTPS health check
    question: What host, port and path does a particular HTTPS health check use?
  - id: compute.httpsHealthChecks.delete
    intent: Delete an HTTPS health check
    question: How do I delete a global HTTPS health check I no longer use?
  - id: compute.httpsHealthChecks.update
    intent: Replace an HTTPS health check
    question: How do I fully replace an HTTPS health check's settings with a new request body?
  - id: compute.httpsHealthChecks.patch
    intent: Patch an HTTPS health check
    question: Can I change just the timeout or healthy threshold on an HTTPS health check without resending everything?
  - id: compute.httpsHealthChecks.list
    intent: List HTTPS health checks
    question: Which HTTPS health checks exist in my project?
  - id: compute.httpsHealthChecks.insert
    intent: Create an HTTPS health check
    question: How do I create a global HTTPS health check to monitor my backend service?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-httpshealthchecks-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The ImageFamilyViews API from Google Cloud Compute Engine — 1 operation(s) for imagefamilyviews.
  name: Google Cloud Compute Engine Image Family Views API
  phrasing_intents:
  - id: compute.imageFamilyViews.get
    intent: Get the latest image in an image family
    question: Which image is the latest in an image family for a zone?
  phrasing_ops: 1
  slug: google-cloud-compute-engine-imagefamilyviews-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The ImageViews API from Google Cloud Compute Engine — 2 operation(s) for imageviews.
  name: Google Cloud Compute Engine Image Views API
  phrasing_intents:
  - id: compute.imageViews.get
    intent: Get a global image view
    question: How do I look up a global image view in a region?
  - id: compute.imageViews.list
    intent: List image views in a region
    question: Which image views exist in a region?
  phrasing_ops: 2
  slug: google-cloud-compute-engine-imageviews-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The InstanceGroupManagerResizeRequests API from Google Cloud Compute Engine — 3 operation(s) for instancegroupmanagerresizerequests.
  name: Google Cloud Compute Engine Instance Group Manager Resize Requests API
  phrasing_intents:
  - id: compute.instanceGroupManagerResizeRequests.list
    intent: List resize requests for an instance group manager
    question: What resize requests are waiting in my managed instance group?
  - id: compute.instanceGroupManagerResizeRequests.insert
    intent: Queue or start provisioning VMs for an instance group
    question: How do I add VMs to a managed instance group without waiting for the next maintenance window?
  - id: compute.instanceGroupManagerResizeRequests.delete
    intent: Delete an inactive resize request
    question: How do I remove a resize request that never ran?
  - id: compute.instanceGroupManagerResizeRequests.get
    intent: Get a resize request's details
    question: What is the current state of a resize request I queued?
  - id: compute.instanceGroupManagerResizeRequests.cancel
    intent: Cancel a resize request in the queue
    question: How do I stop a resize request that is still queued?
  phrasing_ops: 5
  slug: google-cloud-compute-engine-instancegroupmanagerresizerequests-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The InstanceGroupManagers API from Google Cloud Compute Engine — 21 operation(s) for instancegroupmanagers.
  name: Google Cloud Compute Engine Instance Group Managers API
  phrasing_intents:
  - id: compute.instanceGroupManagers.setTargetPools
    intent: Set target pools for a managed instance group
    question: How do I add or change the target pools instances in a managed group belong to?
  - id: compute.instanceGroupManagers.list
    intent: List managed instance groups in a zone
    question: Which managed instance groups exist in my Compute Engine zone?
  - id: compute.instanceGroupManagers.insert
    intent: Create a managed instance group
    question: How do I create a managed instance group from an instance template?
  - id: compute.instanceGroupManagers.abandonInstances
    intent: Remove instances from a managed group
    question: How do I remove specific instances from a managed instance group without deleting them?
  - id: compute.instanceGroupManagers.updatePerInstanceConfigs
    intent: Set per-instance configs on a managed group
    question: How do I set per-instance configurations for some instances in a managed group?
  - id: compute.instanceGroupManagers.suspendInstances
    intent: Suspend instances in a managed group
    question: How do I suspend running instances in a managed instance group?
  - id: compute.instanceGroupManagers.applyUpdatesToInstances
    intent: Apply updates to selected instances
    question: How do I apply new overrides or versions to selected instances in a managed group?
  - id: compute.instanceGroupManagers.stopInstances
    intent: Stop instances in a managed group
    question: How do I stop running instances in a managed instance group?
  phrasing_ops: 24
  slug: google-cloud-compute-engine-instancegroupmanagers-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The InstanceGroups API from Google Cloud Compute Engine — 8 operation(s) for instancegroups.
  name: Google Cloud Compute Engine Instance Groups API
  phrasing_intents:
  - id: compute.instanceGroups.setNamedPorts
    intent: Set named ports on an instance group
    question: How do I assign port names to an instance group so I can reference them by name?
  - id: compute.instanceGroups.insert
    intent: Create a zonal instance group
    question: How do I create a zonal instance group in a zone?
  - id: compute.instanceGroups.list
    intent: List zonal instance groups
    question: Which zonal instance groups exist in a zone?
  - id: compute.instanceGroups.delete
    intent: Delete a zonal instance group
    question: How do I delete a zonal instance group?
  - id: compute.instanceGroups.get
    intent: Get a zonal instance group
    question: What are the details of a zonal instance group?
  - id: compute.instanceGroups.addInstances
    intent: Add instances to a zonal instance group
    question: How do I add existing instances to a zonal instance group?
  - id: compute.instanceGroups.aggregatedList
    intent: List instance groups across all zones
    question: Which instance groups exist across every zone in my project?
  - id: compute.instanceGroups.testIamPermissions
    intent: Check IAM permissions on an instance group
    question: What permissions does my account have on an instance group?
  phrasing_ops: 10
  slug: google-cloud-compute-engine-instancegroups-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The InstanceSettings API from Google Cloud Compute Engine — 1 operation(s) for instancesettings.
  name: Google Cloud Compute Engine Instance Settings API
  phrasing_intents:
  - id: compute.instanceSettings.get
    intent: Get a zone's instance settings
    question: What instance settings are configured for a zone?
  - id: compute.instanceSettings.patch
    intent: Update a zone's instance settings
    question: How do I change the instance settings of a zone?
  phrasing_ops: 2
  slug: google-cloud-compute-engine-instancesettings-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The InstanceTemplates API from Google Cloud Compute Engine — 6 operation(s) for instancetemplates.
  name: Google Cloud Compute Engine Instance Templates API
  phrasing_intents:
  - id: compute.instanceTemplates.delete
    intent: Delete a global instance template
    question: How do I permanently delete an instance template?
  - id: compute.instanceTemplates.get
    intent: Get a global instance template
    question: How do I view the configuration of one instance template?
  - id: compute.instanceTemplates.getIamPolicy
    intent: Get the IAM policy of an instance template
    question: Who has access to a given instance template?
  - id: compute.instanceTemplates.setIamPolicy
    intent: Set the IAM policy of an instance template
    question: How do I grant a service account permission to an instance template?
  - id: compute.instanceTemplates.aggregatedList
    intent: List instance templates across all regions
    question: Which instance templates exist across every region in my project?
  - id: compute.instanceTemplates.testIamPermissions
    intent: Test IAM permissions on an instance template
    question: Does my service account have the permission to use a particular instance template?
  - id: compute.instanceTemplates.list
    intent: List global instance templates
    question: What instance templates are available in my project?
  - id: compute.instanceTemplates.insert
    intent: Create a global instance template
    question: How do I create an instance template from an existing instance?
  phrasing_ops: 8
  slug: google-cloud-compute-engine-instancetemplates-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The InstantSnapshotGroups API from Google Cloud Compute Engine — 5 operation(s) for instantsnapshotgroups.
  name: Google Cloud Compute Engine Instant Snapshot Groups API
  phrasing_intents:
  - id: compute.instantSnapshotGroups.delete
    intent: Delete an instant snapshot group
    question: How do I delete a zonal instant snapshot group?
  - id: compute.instantSnapshotGroups.get
    intent: Get an instant snapshot group
    question: How do I look up one zonal instant snapshot group by name?
  - id: compute.instantSnapshotGroups.list
    intent: List instant snapshot groups in a zone
    question: Which instant snapshot groups exist in my zone?
  - id: compute.instantSnapshotGroups.insert
    intent: Create an instant snapshot group
    question: How do I create a zonal instant snapshot group?
  - id: compute.instantSnapshotGroups.getIamPolicy
    intent: Get the IAM policy of an instant snapshot group
    question: Who has access to an instant snapshot group?
  - id: compute.instantSnapshotGroups.testIamPermissions
    intent: Test IAM permissions on an instant snapshot group
    question: Does my account have a given permission on an instant snapshot group?
  - id: compute.instantSnapshotGroups.setIamPolicy
    intent: Set the IAM policy of an instant snapshot group
    question: How do I replace the access policy on an instant snapshot group?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-instantsnapshotgroups-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The InstantSnapshots API from Google Cloud Compute Engine — 7 operation(s) for instantsnapshots.
  name: Google Cloud Compute Engine Instant Snapshots API
  phrasing_intents:
  - id: compute.instantSnapshots.insert
    intent: Create an instant snapshot
    question: How do I take a quick snapshot of a disk before I change it?
  - id: compute.instantSnapshots.list
    intent: List instant snapshots in a zone
    question: Which instant snapshots exist in a particular zone?
  - id: compute.instantSnapshots.setLabels
    intent: Set labels on an instant snapshot
    question: Can I tag an instant snapshot so I can find it later?
  - id: compute.instantSnapshots.setIamPolicy
    intent: Replace the IAM policy on an instant snapshot
    question: How do I change who can read or delete an instant snapshot?
  - id: compute.instantSnapshots.delete
    intent: Delete an instant snapshot
    question: How do I delete an instant snapshot I no longer need?
  - id: compute.instantSnapshots.get
    intent: Get an instant snapshot
    question: What disk and status does a specific instant snapshot point to?
  - id: compute.instantSnapshots.getIamPolicy
    intent: Get the IAM policy on an instant snapshot
    question: Which roles can read or delete a given instant snapshot?
  - id: compute.instantSnapshots.aggregatedList
    intent: List instant snapshots across all zones
    question: Can I see every instant snapshot across my whole project in one call?
  phrasing_ops: 9
  slug: google-cloud-compute-engine-instantsnapshots-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The InterconnectAttachmentGroups API from Google Cloud Compute Engine — 6 operation(s) for interconnectattachmentgroups.
  name: Google Cloud Compute Engine Interconnect Attachment Groups API
  phrasing_intents:
  - id: compute.interconnectAttachmentGroups.insert
    intent: Create an interconnect attachment group
    question: How do I group several interconnect attachments into one attachment group?
  - id: compute.interconnectAttachmentGroups.list
    intent: List interconnect attachment groups
    question: Which interconnect attachment groups exist in my project?
  - id: compute.interconnectAttachmentGroups.delete
    intent: Delete an interconnect attachment group
    question: How do I remove an interconnect attachment group?
  - id: compute.interconnectAttachmentGroups.get
    intent: Get an interconnect attachment group
    question: What attachments are in a particular interconnect attachment group?
  - id: compute.interconnectAttachmentGroups.patch
    intent: Update an interconnect attachment group
    question: Can I change the description of an existing interconnect attachment group?
  - id: compute.interconnectAttachmentGroups.setIamPolicy
    intent: Set IAM policy on an interconnect attachment group
    question: How do I grant a user access to an interconnect attachment group?
  - id: compute.interconnectAttachmentGroups.getOperationalStatus
    intent: Get operational status of an interconnect attachment group
    question: Are the interconnect attachments in a group up and operational?
  - id: compute.interconnectAttachmentGroups.testIamPermissions
    intent: Test IAM permissions on an interconnect attachment group
    question: Which permissions does my user have on an interconnect attachment group?
  phrasing_ops: 9
  slug: google-cloud-compute-engine-interconnectattachmentgroups-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The InterconnectAttachments API from Google Cloud Compute Engine — 4 operation(s) for interconnectattachments.
  name: Google Cloud Compute Engine Interconnect Attachments API
  phrasing_intents:
  - id: compute.interconnectAttachments.insert
    intent: Create an interconnect attachment
    question: How do I attach a dedicated interconnect to a Cloud Router?
  - id: compute.interconnectAttachments.list
    intent: List interconnect attachments in a region
    question: Which interconnect attachments exist in a region?
  - id: compute.interconnectAttachments.setLabels
    intent: Set labels on an interconnect attachment
    question: How do I tag an interconnect attachment with labels?
  - id: compute.interconnectAttachments.patch
    intent: Update an interconnect attachment
    question: How do I change the MTU of an existing interconnect attachment?
  - id: compute.interconnectAttachments.get
    intent: Get an interconnect attachment
    question: What are the details of one interconnect attachment?
  - id: compute.interconnectAttachments.delete
    intent: Delete an interconnect attachment
    question: How do I remove an interconnect attachment?
  - id: compute.interconnectAttachments.aggregatedList
    intent: List interconnect attachments across all regions
    question: Which interconnect attachments exist across every region of a project?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-interconnectattachments-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The InterconnectGroups API from Google Cloud Compute Engine — 7 operation(s) for interconnectgroups.
  name: Google Cloud Compute Engine Interconnect Groups API
  phrasing_intents:
  - id: compute.interconnectGroups.list
    intent: List interconnect groups
    question: Which interconnect groups exist in my project?
  - id: compute.interconnectGroups.insert
    intent: Create an interconnect group
    question: How do I group interconnects together for redundancy?
  - id: compute.interconnectGroups.delete
    intent: Delete an interconnect group
    question: How do I remove an interconnect group?
  - id: compute.interconnectGroups.get
    intent: Get an interconnect group
    question: What intent and interconnects does a specific interconnect group have?
  - id: compute.interconnectGroups.patch
    intent: Update an interconnect group
    question: Can I change the description of an interconnect group?
  - id: compute.interconnectGroups.getOperationalStatus
    intent: Get interconnect group operational status
    question: What is the operational status of my interconnect group?
  - id: compute.interconnectGroups.createMembers
    intent: Create redundant interconnects in a group
    question: How do I create interconnects with redundancy by adding them to a group?
  - id: compute.interconnectGroups.testIamPermissions
    intent: Check IAM permissions on an interconnect group
    question: Does my service account have permission to manage an interconnect group?
  phrasing_ops: 10
  slug: google-cloud-compute-engine-interconnectgroups-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The InterconnectLocations API from Google Cloud Compute Engine — 2 operation(s) for interconnectlocations.
  name: Google Cloud Compute Engine Interconnect Locations API
  phrasing_intents:
  - id: compute.interconnectLocations.list
    intent: List interconnect locations
    question: Which interconnect locations can I order a dedicated interconnect from?
  - id: compute.interconnectLocations.get
    intent: Get an interconnect location
    question: What details are available for one interconnect location?
  phrasing_ops: 2
  slug: google-cloud-compute-engine-interconnectlocations-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The InterconnectRemoteLocations API from Google Cloud Compute Engine — 2 operation(s) for interconnectremotelocations.
  name: Google Cloud Compute Engine Interconnect Remote Locations API
  phrasing_intents:
  - id: compute.interconnectRemoteLocations.list
    intent: List interconnect remote locations
    question: Which interconnect remote locations can I peer my dedicated interconnects into?
  - id: compute.interconnectRemoteLocations.get
    intent: Get an interconnect remote location
    question: What details are available for one interconnect remote location?
  phrasing_ops: 2
  slug: google-cloud-compute-engine-interconnectremotelocations-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The LicenseCodes API from Google Cloud Compute Engine — 4 operation(s) for licensecodes.
  name: Google Cloud Compute Engine License Codes API
  phrasing_intents:
  - id: compute.licenseCodes.get
    intent: Get a global license code
    question: What are the details of a license code I can use on Marketplace images?
  - id: compute.licenseCodes.getIamPolicy
    intent: Get the IAM policy of a license code
    question: Who has access to a license code and what roles do they hold?
  - id: compute.licenseCodes.setIamPolicy
    intent: Set the IAM policy of a license code
    question: How do I grant a partner access to a license code?
  - id: compute.licenseCodes.testIamPermissions
    intent: Check permissions on a license code
    question: Which permissions does my service account have on a license code?
  phrasing_ops: 4
  slug: google-cloud-compute-engine-licensecodes-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The MachineImages API from Google Cloud Compute Engine — 6 operation(s) for machineimages.
  name: Google Cloud Compute Engine Machine Images API
  phrasing_intents:
  - id: compute.machineImages.delete
    intent: Delete a machine image
    question: Can I delete a machine image I no longer need?
  - id: compute.machineImages.get
    intent: Get a machine image
    question: How do I look up a machine image by name?
  - id: compute.machineImages.setIamPolicy
    intent: Replace a machine image's IAM policy
    question: How do I change who can access a machine image?
  - id: compute.machineImages.getIamPolicy
    intent: Get a machine image's IAM policy
    question: What access permissions are set on a machine image?
  - id: compute.machineImages.insert
    intent: Create a machine image from an instance
    question: How do I create a machine image from a running instance?
  - id: compute.machineImages.list
    intent: List machine images
    question: Which machine images exist in my project?
  - id: compute.machineImages.testIamPermissions
    intent: Check permissions on a machine image
    question: What permissions does my account have on a machine image?
  - id: compute.machineImages.setLabels
    intent: Set labels on a machine image
    question: How do I tag a machine image with labels?
  phrasing_ops: 8
  slug: google-cloud-compute-engine-machineimages-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The MachineTypes API from Google Cloud Compute Engine — 3 operation(s) for machinetypes.
  name: Google Cloud Compute Engine Machine Types API
  phrasing_intents:
  - id: compute.machineTypes.aggregatedList
    intent: List machine types across all zones
    question: Which machine types are available across every zone in my project?
  - id: compute.machineTypes.list
    intent: List machine types in one zone
    question: What machine types can I use in a specific zone?
  - id: compute.machineTypes.get
    intent: Get a machine type
    question: What are the vCPUs and memory of a specific machine type?
  phrasing_ops: 3
  slug: google-cloud-compute-engine-machinetypes-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The ManagedRulesets API from Google Cloud Compute Engine — 2 operation(s) for managedrulesets.
  name: Google Cloud Compute Engine Managed Rulesets API
  phrasing_intents:
  - id: compute.managedRulesets.list
    intent: List available managed rulesets
    question: Which managed rulesets are available for my project?
  - id: compute.managedRulesets.get
    intent: Get a managed ruleset
    question: What does a specific managed ruleset contain?
  phrasing_ops: 2
  slug: google-cloud-compute-engine-managedrulesets-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The NetworkAttachments API from Google Cloud Compute Engine — 6 operation(s) for networkattachments.
  name: Google Cloud Compute Engine Network Attachments API
  phrasing_intents:
  - id: compute.networkAttachments.getIamPolicy
    intent: Get the IAM policy on a network attachment
    question: What permissions are granted on a regional network attachment?
  - id: compute.networkAttachments.testIamPermissions
    intent: Check IAM permissions on a network attachment
    question: Which permissions does my service account have on a network attachment?
  - id: compute.networkAttachments.patch
    intent: Patch a regional network attachment
    question: How do I change the producer accept lists on an existing network attachment?
  - id: compute.networkAttachments.delete
    intent: Delete a regional network attachment
    question: How do I remove a regional network attachment I no longer need?
  - id: compute.networkAttachments.get
    intent: Get a regional network attachment
    question: How do I look up a regional network attachment by name?
  - id: compute.networkAttachments.list
    intent: List regional network attachments
    question: Which network attachments exist in a single region?
  - id: compute.networkAttachments.insert
    intent: Create a regional network attachment
    question: How do I create a network attachment so producers can connect to my subnets?
  - id: compute.networkAttachments.setIamPolicy
    intent: Set the IAM policy on a network attachment
    question: How do I replace the IAM policy on a network attachment?
  phrasing_ops: 9
  slug: google-cloud-compute-engine-networkattachments-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The NetworkEdgeSecurityServices API from Google Cloud Compute Engine — 3 operation(s) for networkedgesecurityservices.
  name: Google Cloud Compute Engine Network Edge Security Services API
  phrasing_intents:
  - id: compute.networkEdgeSecurityServices.insert
    intent: Create a network edge security service
    question: How do I create a network edge security service in a region?
  - id: compute.networkEdgeSecurityServices.patch
    intent: Update a network edge security service
    question: Can I change the description of an edge security service?
  - id: compute.networkEdgeSecurityServices.delete
    intent: Delete a network edge security service
    question: How do I delete a network edge security service?
  - id: compute.networkEdgeSecurityServices.get
    intent: Get a network edge security service
    question: What security policy is attached to an edge security service?
  - id: compute.networkEdgeSecurityServices.aggregatedList
    intent: List all edge security services in a project
    question: Which network edge security services exist across all regions of my project?
  phrasing_ops: 5
  slug: google-cloud-compute-engine-networkedgesecurityservices-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The NetworkEndpointGroups API from Google Cloud Compute Engine — 7 operation(s) for networkendpointgroups.
  name: Google Cloud Compute Engine Network Endpoint Groups API
  phrasing_intents:
  - id: compute.networkEndpointGroups.detachNetworkEndpoints
    intent: Detach network endpoints from a NEG
    question: How do I remove endpoints from a network endpoint group?
  - id: compute.networkEndpointGroups.aggregatedList
    intent: List NEG across all zones
    question: Which network endpoint groups exist in my project across every zone?
  - id: compute.networkEndpointGroups.list
    intent: List NEGs in one zone
    question: What network endpoint groups are in a single zone?
  - id: compute.networkEndpointGroups.insert
    intent: Create a network endpoint group
    question: How do I create a network endpoint group for my backend services?
  - id: compute.networkEndpointGroups.delete
    intent: Delete a network endpoint group
    question: How do I delete a network endpoint group?
  - id: compute.networkEndpointGroups.get
    intent: Get a network endpoint group
    question: What type and default port does a specific NEG have?
  - id: compute.networkEndpointGroups.attachNetworkEndpoints
    intent: Attach network endpoints to a NEG
    question: How do I add endpoints to a network endpoint group?
  - id: compute.networkEndpointGroups.testIamPermissions
    intent: Check IAM permissions on a NEG
    question: What permissions does my service account have on a network endpoint group?
  phrasing_ops: 9
  slug: google-cloud-compute-engine-networkendpointgroups-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The NetworkFirewallPolicies API from Google Cloud Compute Engine — 18 operation(s) for networkfirewallpolicies.
  name: Google Cloud Compute Engine Network Firewall Policies API
  phrasing_intents:
  - id: compute.networkFirewallPolicies.getAssociation
    intent: Get an association from a firewall policy
    question: How do I look up an association by name on a firewall policy?
  - id: compute.networkFirewallPolicies.removePacketMirroringRule
    intent: Remove a packet mirroring rule from a firewall policy
    question: How do I stop traffic from being mirrored to a collector VPC by removing its rule?
  - id: compute.networkFirewallPolicies.setIamPolicy
    intent: Replace a firewall policy's IAM policy
    question: How do I replace the access control policy on a firewall policy?
  - id: compute.networkFirewallPolicies.patchPacketMirroringRule
    intent: Patch a packet mirroring rule in a firewall policy
    question: How do I change the target forwarding rules of an existing packet mirroring rule?
  - id: compute.networkFirewallPolicies.getIamPolicy
    intent: Get a firewall policy's IAM policy
    question: What access control policy is set on a firewall policy?
  - id: compute.networkFirewallPolicies.insert
    intent: Create a firewall policy
    question: How do I create a new firewall policy in my project?
  - id: compute.networkFirewallPolicies.list
    intent: List firewall policies
    question: Which firewall policies exist in my project?
  - id: compute.networkFirewallPolicies.patchRule
    intent: Patch a firewall rule in a firewall policy
    question: How do I modify an existing firewall policy rule in a project?
  phrasing_ops: 21
  slug: google-cloud-compute-engine-networkfirewallpolicies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The NetworkProfiles API from Google Cloud Compute Engine — 2 operation(s) for networkprofiles.
  name: Google Cloud Compute Engine Network Profiles API
  phrasing_intents:
  - id: compute.networkProfiles.list
    intent: List network profiles in a project
    question: Which network profiles are available to my project?
  - id: compute.networkProfiles.get
    intent: Get a network profile
    question: What are the details of a specific network profile?
  phrasing_ops: 2
  slug: google-cloud-compute-engine-networkprofiles-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The NodeTemplates API from Google Cloud Compute Engine — 6 operation(s) for nodetemplates.
  name: Google Cloud Compute Engine Node Templates API
  phrasing_intents:
  - id: compute.nodeTemplates.list
    intent: List node templates in a region
    question: Which node templates are available in my project's region?
  - id: compute.nodeTemplates.insert
    intent: Create a node template
    question: How do I define a reusable template for nodes with a specific machine type?
  - id: compute.nodeTemplates.getIamPolicy
    intent: Get a node template's IAM policy
    question: What IAM permissions are set on a node template?
  - id: compute.nodeTemplates.delete
    intent: Delete a node template
    question: How do I remove a node template I no longer use?
  - id: compute.nodeTemplates.get
    intent: Get a node template
    question: What node type and disks does a specific node template use?
  - id: compute.nodeTemplates.testIamPermissions
    intent: Test IAM permissions on a node template
    question: Does my account have permission to delete a node template?
  - id: compute.nodeTemplates.aggregatedList
    intent: List node templates across all regions
    question: Which node templates exist across every region of my project?
  - id: compute.nodeTemplates.setIamPolicy
    intent: Set a node template's IAM policy
    question: How do I grant a user permission to manage a node template?
  phrasing_ops: 8
  slug: google-cloud-compute-engine-nodetemplates-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The NodeTypes API from Google Cloud Compute Engine — 3 operation(s) for nodetypes.
  name: Google Cloud Compute Engine Node Types API
  phrasing_intents:
  - id: compute.nodeTypes.aggregatedList
    intent: List node types across all zones
    question: Which node types are available across every zone in my project?
  - id: compute.nodeTypes.get
    intent: Get a node type in a zone
    question: What vCPUs and memory does a specific node type offer?
  - id: compute.nodeTypes.list
    intent: List node types in a zone
    question: What node types can I use in a particular zone?
  phrasing_ops: 3
  slug: google-cloud-compute-engine-nodetypes-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The OrganizationSecurityPolicies API from Google Cloud Compute Engine — 13 operation(s) for organizationsecuritypolicies.
  name: Google Cloud Compute Engine Organization Security Policies API
  phrasing_intents:
  - id: compute.organizationSecurityPolicies.addAssociation
    intent: Add an association to a security policy
    question: How do I attach a folder or project to a Cloud Armor security policy?
  - id: compute.organizationSecurityPolicies.listAssociations
    intent: List associations of a target
    question: Which security policies are attached to a given folder?
  - id: compute.organizationSecurityPolicies.patchRule
    intent: Patch a rule in a security policy
    question: How do I change the action on an existing Cloud Armor rule?
  - id: compute.organizationSecurityPolicies.move
    intent: Move a security policy to a new parent
    question: How do I move a security policy under a different folder or organization?
  - id: compute.organizationSecurityPolicies.delete
    intent: Delete a security policy
    question: How do I remove a Cloud Armor policy from my organization?
  - id: compute.organizationSecurityPolicies.patch
    intent: Patch a security policy's metadata
    question: How do I change the description or labels on a security policy?
  - id: compute.organizationSecurityPolicies.get
    intent: Get a security policy
    question: What rules and associations does a particular security policy contain?
  - id: compute.organizationSecurityPolicies.copyRules
    intent: Copy rules from one policy to another
    question: How do I copy the rules from an existing policy into a new one?
  phrasing_ops: 16
  slug: google-cloud-compute-engine-organizationsecuritypolicies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The PacketMirrorings API from Google Cloud Compute Engine — 4 operation(s) for packetmirrorings.
  name: Google Cloud Compute Engine Packet Mirrorings API
  phrasing_intents:
  - id: compute.packetMirrorings.list
    intent: List packet mirrorings in a region
    question: Which packet mirroring policies exist in my region?
  - id: compute.packetMirrorings.insert
    intent: Create a packet mirroring policy
    question: How do I mirror traffic from a load balancer to a collector instance?
  - id: compute.packetMirrorings.get
    intent: Get a packet mirroring policy
    question: What filter and priority does a specific packet mirroring policy have?
  - id: compute.packetMirrorings.patch
    intent: Update a packet mirroring policy
    question: Can I change the filter on an existing packet mirroring policy?
  - id: compute.packetMirrorings.delete
    intent: Delete a packet mirroring policy
    question: How do I remove a packet mirroring policy I no longer use?
  - id: compute.packetMirrorings.testIamPermissions
    intent: Check IAM permissions on a packet mirroring policy
    question: What permissions does my service account have on a packet mirroring policy?
  - id: compute.packetMirrorings.aggregatedList
    intent: List packet mirrorings across all regions
    question: Which packet mirroring policies exist across every region in my project?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-packetmirrorings-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The PreviewFeatures API from Google Cloud Compute Engine — 2 operation(s) for previewfeatures.
  name: Google Cloud Compute Engine Preview Features API
  phrasing_intents:
  - id: compute.previewFeatures.list
    intent: List preview features in a project
    question: Which preview features are enabled in my project?
  - id: compute.previewFeatures.get
    intent: Get a preview feature's details
    question: What is the activation status of a specific preview feature?
  - id: compute.previewFeatures.update
    intent: Enable or disable a preview feature
    question: How do I turn a preview feature on or off?
  phrasing_ops: 3
  slug: google-cloud-compute-engine-previewfeatures-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The ProjectViews API from Google Cloud Compute Engine — 1 operation(s) for projectviews.
  name: Google Cloud Compute Engine Project Views API
  phrasing_intents:
  - id: compute.projectViews.get
    intent: Get a project's regional views
    question: How do I read a project's regional views?
  phrasing_ops: 1
  slug: google-cloud-compute-engine-projectviews-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The PublicAdvertisedPrefixes API from Google Cloud Compute Engine — 4 operation(s) for publicadvertisedprefixes.
  name: Google Cloud Compute Engine Public Advertised Prefixes API
  phrasing_intents:
  - id: compute.publicAdvertisedPrefixes.get
    intent: Get a public advertised prefix
    question: What IP range does a public advertised prefix cover?
  - id: compute.publicAdvertisedPrefixes.patch
    intent: Update a public advertised prefix
    question: Can I change the IP range of an advertised prefix?
  - id: compute.publicAdvertisedPrefixes.delete
    intent: Delete a public advertised prefix
    question: How do I remove a public advertised prefix I no longer advertise?
  - id: compute.publicAdvertisedPrefixes.list
    intent: List public advertised prefixes
    question: Which public advertised prefixes exist in my project?
  - id: compute.publicAdvertisedPrefixes.insert
    intent: Create a public advertised prefix
    question: How do I advertise my own IP range as a public advertised prefix?
  - id: compute.publicAdvertisedPrefixes.announce
    intent: Announce a public advertised prefix
    question: How do I start advertising an advertised prefix on the public internet?
  - id: compute.publicAdvertisedPrefixes.withdraw
    intent: Withdraw a public advertised prefix
    question: How do I stop advertising an advertised prefix?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-publicadvertisedprefixes-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The PublicDelegatedPrefixes API from Google Cloud Compute Engine — 5 operation(s) for publicdelegatedprefixes.
  name: Google Cloud Compute Engine Public Delegated Prefixes API
  phrasing_intents:
  - id: compute.publicDelegatedPrefixes.insert
    intent: Create a public delegated prefix
    question: How do I delegate a /24 prefix from my project into a region?
  - id: compute.publicDelegatedPrefixes.list
    intent: List public delegated prefixes in a region
    question: Which public delegated prefixes does my project have in a region?
  - id: compute.publicDelegatedPrefixes.aggregatedList
    intent: List delegated prefixes across all regions
    question: What public delegated prefixes exist across every region of my project?
  - id: compute.publicDelegatedPrefixes.patch
    intent: Update a public delegated prefix
    question: Can I change the description of an existing delegated prefix?
  - id: compute.publicDelegatedPrefixes.get
    intent: Get a public delegated prefix
    question: What IP range and status does a delegated prefix have?
  - id: compute.publicDelegatedPrefixes.delete
    intent: Delete a public delegated prefix
    question: How do I remove a delegated prefix from a region?
  - id: compute.publicDelegatedPrefixes.announce
    intent: Announce a public delegated prefix
    question: How do I advertise a delegated prefix so it can be routed?
  - id: compute.publicDelegatedPrefixes.withdraw
    intent: Withdraw a public delegated prefix
    question: How do I stop advertising a delegated prefix?
  phrasing_ops: 8
  slug: google-cloud-compute-engine-publicdelegatedprefixes-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionAutoscalers API from Google Cloud Compute Engine — 3 operation(s) for regionautoscalers.
  name: Google Cloud Compute Engine Region Autoscalers API
  phrasing_intents:
  - id: compute.regionAutoscalers.list
    intent: List autoscalers in a region
    question: Which autoscalers are running in my regional instance group?
  - id: compute.regionAutoscalers.insert
    intent: Create a regional autoscaler
    question: How do I autoscale a managed instance group in a region?
  - id: compute.regionAutoscalers.update
    intent: Replace a regional autoscaler's policy
    question: How do I change the scaling policy of an autoscaler in a region?
  - id: compute.regionAutoscalers.patch
    intent: Patch a regional autoscaler's policy
    question: Can I change just the scaling schedule of an autoscaler without resending the rest?
  - id: compute.regionAutoscalers.get
    intent: Get a regional autoscaler
    question: What scaling policy does a specific regional autoscaler use?
  - id: compute.regionAutoscalers.delete
    intent: Delete a regional autoscaler
    question: How do I stop autoscaling for a regional instance group?
  - id: compute.regionAutoscalers.testIamPermissions
    intent: Check IAM permissions on a regional autoscaler
    question: Which permissions does my service account have on a regional autoscaler?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-regionautoscalers-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionBackendBuckets API from Google Cloud Compute Engine — 6 operation(s) for regionbackendbuckets.
  name: Google Cloud Compute Engine Region Backend Buckets API
  phrasing_intents:
  - id: compute.regionBackendBuckets.insert
    intent: Create a regional backend bucket
    question: How do I point a regional backend bucket at a Cloud Storage bucket?
  - id: compute.regionBackendBuckets.list
    intent: List regional backend buckets
    question: Which regional backend buckets exist in my project?
  - id: compute.regionBackendBuckets.delete
    intent: Delete a regional backend bucket
    question: How do I remove a regional backend bucket I no longer use?
  - id: compute.regionBackendBuckets.patch
    intent: Update a regional backend bucket
    question: Can I change the Cloud CDN settings on an existing regional backend bucket?
  - id: compute.regionBackendBuckets.get
    intent: Get a regional backend bucket
    question: What bucket name and CDN settings does a regional backend bucket have?
  - id: compute.regionBackendBuckets.testIamPermissions
    intent: Check IAM permissions on a regional backend bucket
    question: Which permissions does my service account have on a regional backend bucket?
  - id: compute.regionBackendBuckets.getIamPolicy
    intent: Get the IAM policy on a regional backend bucket
    question: Who has access to a regional backend bucket?
  - id: compute.regionBackendBuckets.listUsable
    intent: List backend buckets usable in a region
    question: Which backend buckets can I use in a region?
  phrasing_ops: 9
  slug: google-cloud-compute-engine-regionbackendbuckets-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionBackendServices API from Google Cloud Compute Engine — 8 operation(s) for regionbackendservices.
  name: Google Cloud Compute Engine Region Backend Services API
  phrasing_intents:
  - id: compute.regionBackendServices.getIamPolicy
    intent: Get the IAM policy of a regional backend service
    question: Who has what access to a regional backend service?
  - id: compute.regionBackendServices.testIamPermissions
    intent: Check permissions on a regional backend service
    question: Does my service account have permission to manage a regional backend service?
  - id: compute.regionBackendServices.setSecurityPolicy
    intent: Set a Cloud Armor security policy on a backend service
    question: How do I protect a regional backend service with Google Cloud Armor?
  - id: compute.regionBackendServices.listUsable
    intent: List backend services usable by regional load balancers
    question: Which regional backend services can I use for an Application Load Balancer?
  - id: compute.regionBackendServices.setIamPolicy
    intent: Set the IAM policy of a regional backend service
    question: How do I change who can access a regional backend service?
  - id: compute.regionBackendServices.patch
    intent: Patch a regional backend service
    question: Can I patch just the health checks of a regional backend service without resending the whole resource?
  - id: compute.regionBackendServices.delete
    intent: Delete a regional backend service
    question: How do I remove a regional backend service?
  - id: compute.regionBackendServices.update
    intent: Update a regional backend service
    question: How do I change the health checks assigned to a regional backend service?
  phrasing_ops: 12
  slug: google-cloud-compute-engine-regionbackendservices-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionCommitments API from Google Cloud Compute Engine — 3 operation(s) for regioncommitments.
  name: Google Cloud Compute Engine Region Commitments API
  phrasing_intents:
  - id: compute.regionCommitments.get
    intent: Get a regional commitment
    question: What are the details of a commitment in a specific region?
  - id: compute.regionCommitments.update
    intent: Renew or change a regional commitment
    question: Can I turn on auto-renew for a commitment before it expires?
  - id: compute.regionCommitments.list
    intent: List commitments in a region
    question: Which commitments are in one region of my project?
  - id: compute.regionCommitments.insert
    intent: Create a regional commitment
    question: How do I buy sustained-use discounts for a region?
  - id: compute.regionCommitments.aggregatedList
    intent: List commitments across all regions
    question: What commitments exist across every region in my project?
  phrasing_ops: 5
  slug: google-cloud-compute-engine-regioncommitments-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionCompositeHealthChecks API from Google Cloud Compute Engine — 5 operation(s) for regioncompositehealthchecks.
  name: Google Cloud Compute Engine Region Composite Health Checks API
  phrasing_intents:
  - id: compute.regionCompositeHealthChecks.testIamPermissions
    intent: Test IAM permissions on a regional composite health check
    question: Which IAM permissions does my account have on a regional composite health check?
  - id: compute.regionCompositeHealthChecks.list
    intent: List regional composite health checks
    question: What regional composite health checks exist in my project's region?
  - id: compute.regionCompositeHealthChecks.insert
    intent: Create a regional composite health check
    question: How do I create a composite health check that combines several health sources?
  - id: compute.regionCompositeHealthChecks.delete
    intent: Delete a regional composite health check
    question: How do I remove a regional composite health check?
  - id: compute.regionCompositeHealthChecks.get
    intent: Get a regional composite health check
    question: What health sources and destination does a regional composite health check use?
  - id: compute.regionCompositeHealthChecks.patch
    intent: Update a regional composite health check
    question: Can I change the health sources of an existing regional composite health check?
  - id: compute.regionCompositeHealthChecks.aggregatedList
    intent: List all regional composite health checks
    question: Which composite health checks do I have across all regions in my project?
  - id: compute.regionCompositeHealthChecks.getHealth
    intent: Get health results of a regional composite health check
    question: What are the latest health results for my regional composite health check?
  phrasing_ops: 8
  slug: google-cloud-compute-engine-regioncompositehealthchecks-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionDisks API from Google Cloud Compute Engine — 15 operation(s) for regiondisks.
  name: Google Cloud Compute Engine Region Disks API
  phrasing_intents:
  - id: compute.regionDisks.bulkInsert
    intent: Bulk create regional disks
    question: How do I create many regional persistent disks at once?
  - id: compute.regionDisks.setIamPolicy
    intent: Replace a disk's access policy
    question: How do I change who can access a regional disk?
  - id: compute.regionDisks.getIamPolicy
    intent: Get a disk's access policy
    question: What permissions are granted on a regional disk?
  - id: compute.regionDisks.removeResourcePolicies
    intent: Remove snapshot policies from a disk
    question: How do I stop automatic snapshots on a regional disk?
  - id: compute.regionDisks.insert
    intent: Create a regional persistent disk
    question: How do I create a regional persistent disk from a snapshot?
  - id: compute.regionDisks.list
    intent: List regional disks in a region
    question: Which regional persistent disks exist in my region?
  - id: compute.regionDisks.createSnapshot
    intent: Take a snapshot of a regional disk
    question: How do I snapshot a regional persistent disk?
  - id: compute.regionDisks.stopGroupAsyncReplication
    intent: Stop replication for a consistency group
    question: How do I stop asynchronous replication for a consistency group of disks?
  phrasing_ops: 18
  slug: google-cloud-compute-engine-regiondisks-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionDiskTypes API from Google Cloud Compute Engine — 2 operation(s) for regiondisktypes.
  name: Google Cloud Compute Engine Region Disk Types API
  phrasing_intents:
  - id: compute.regionDiskTypes.get
    intent: Get a regional disk type
    question: What is the description and settings of one regional disk type?
  - id: compute.regionDiskTypes.list
    intent: List regional disk types
    question: Which regional disk types are available in a region?
  phrasing_ops: 2
  slug: google-cloud-compute-engine-regiondisktypes-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionHealthAggregationPolicies API from Google Cloud Compute Engine — 4 operation(s) for regionhealthaggregationpolicies.
  name: Google Cloud Compute Engine Region Health Aggregation Policies API
  phrasing_intents:
  - id: compute.regionHealthAggregationPolicies.insert
    intent: Create a regional health aggregation policy
    question: How do I create a health aggregation policy for a regional backend service?
  - id: compute.regionHealthAggregationPolicies.list
    intent: List regional health aggregation policies
    question: Which health aggregation policies exist in my project's region?
  - id: compute.regionHealthAggregationPolicies.testIamPermissions
    intent: Check IAM permissions on a regional health policy
    question: What permissions does my account have on a regional health aggregation policy?
  - id: compute.regionHealthAggregationPolicies.patch
    intent: Update a regional health aggregation policy
    question: Can I change the healthy endpoint threshold on an existing regional health policy?
  - id: compute.regionHealthAggregationPolicies.delete
    intent: Delete a regional health aggregation policy
    question: How do I delete a regional health aggregation policy?
  - id: compute.regionHealthAggregationPolicies.get
    intent: Get a regional health aggregation policy
    question: What healthy endpoint threshold does a regional health aggregation policy use?
  - id: compute.regionHealthAggregationPolicies.aggregatedList
    intent: List all health aggregation policies across the project
    question: Which health aggregation policies exist across every region of my project?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-regionhealthaggregationpolicies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionHealthChecks API from Google Cloud Compute Engine — 3 operation(s) for regionhealthchecks.
  name: Google Cloud Compute Engine Region Health Checks API
  phrasing_intents:
  - id: compute.regionHealthChecks.patch
    intent: Patch a regional health check
    question: How do I change just the healthy threshold on a regional health check?
  - id: compute.regionHealthChecks.get
    intent: Get a regional health check
    question: How do I view the settings of one regional health check?
  - id: compute.regionHealthChecks.delete
    intent: Delete a regional health check
    question: How do I remove a regional health check?
  - id: compute.regionHealthChecks.update
    intent: Replace a regional health check
    question: How do I change the timeout on a regional health check?
  - id: compute.regionHealthChecks.list
    intent: List regional health checks
    question: Which regional health checks exist in a region?
  - id: compute.regionHealthChecks.insert
    intent: Create a regional health check
    question: How do I create a regional health check for a load balancer?
  - id: compute.regionHealthChecks.testIamPermissions
    intent: Check IAM permissions on a regional health check
    question: What permissions does my service account have on a regional health check?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-regionhealthchecks-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionHealthCheckServices API from Google Cloud Compute Engine — 4 operation(s) for regionhealthcheckservices.
  name: Google Cloud Compute Engine Region Health Check Services API
  phrasing_intents:
  - id: compute.regionHealthCheckServices.patch
    intent: Update a regional health check service
    question: How do I change the notification endpoints of a regional health check service?
  - id: compute.regionHealthCheckServices.get
    intent: Get a regional health check service
    question: How do I look up a regional health check service by name?
  - id: compute.regionHealthCheckServices.delete
    intent: Delete a regional health check service
    question: How do I remove a regional health check service?
  - id: compute.regionHealthCheckServices.insert
    intent: Create a regional health check service
    question: How do I create a regional health check service that monitors several backend pools?
  - id: compute.regionHealthCheckServices.list
    intent: List regional health check services
    question: Which regional health check services exist in my project?
  - id: compute.regionHealthCheckServices.testIamPermissions
    intent: Check IAM permissions on a regional health check service
    question: Which permissions does my account have on a regional health check service?
  - id: compute.regionHealthCheckServices.aggregatedList
    intent: List all health check services across regions
    question: What regional and global health check services exist across my project?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-regionhealthcheckservices-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionHealthSources API from Google Cloud Compute Engine — 5 operation(s) for regionhealthsources.
  name: Google Cloud Compute Engine Region Health Sources API
  phrasing_intents:
  - id: compute.regionHealthSources.list
    intent: List regional health sources
    question: Which health sources exist for load balancers in a region?
  - id: compute.regionHealthSources.insert
    intent: Create a regional health source
    question: How do I create a health source that monitors backend services in a region?
  - id: compute.regionHealthSources.getHealth
    intent: Get recent health check results for a source
    question: What is the most recent health check result for a regional health source?
  - id: compute.regionHealthSources.patch
    intent: Update a regional health source
    question: Can I change the health aggregation policy on an existing regional health source?
  - id: compute.regionHealthSources.get
    intent: Get a regional health source
    question: What sources and aggregation policy does a regional health source have?
  - id: compute.regionHealthSources.delete
    intent: Delete a regional health source
    question: How do I remove a regional health source I no longer monitor?
  - id: compute.regionHealthSources.testIamPermissions
    intent: Check IAM permissions on a health source
    question: What permissions does my service account have on a regional health source?
  - id: compute.regionHealthSources.aggregatedList
    intent: List all regional health sources across the project
    question: Which health sources exist across every region of my project?
  phrasing_ops: 8
  slug: google-cloud-compute-engine-regionhealthsources-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionInstanceGroupManagerResizeRequests API from Google Cloud Compute Engine — 3 operation(s) for regioninstancegroupmanagerresizerequests.
  name: Google Cloud Compute Engine Region Instance Group Manager Resize Requests API
  phrasing_intents:
  - id: compute.regionInstanceGroupManagerResizeRequests.delete
    intent: Delete an inactive regional resize request
    question: Can I delete a resize request that never started provisioning?
  - id: compute.regionInstanceGroupManagerResizeRequests.get
    intent: Get a regional resize request
    question: What is the state of a resize request my regional group manager issued?
  - id: compute.regionInstanceGroupManagerResizeRequests.list
    intent: List resize requests for a regional group manager
    question: Which resize requests are queued or in progress for my regional group manager?
  - id: compute.regionInstanceGroupManagerResizeRequests.insert
    intent: Queue a regional resize request
    question: How do I scale a regional managed instance group up by a number of instances?
  - id: compute.regionInstanceGroupManagerResizeRequests.cancel
    intent: Cancel a regional resize request
    question: Can I stop a resize request that is still accepted but not yet provisioned?
  phrasing_ops: 5
  slug: google-cloud-compute-engine-regioninstancegroupmanagerresizerequests-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionInstanceGroupManagers API from Google Cloud Compute Engine — 20 operation(s) for regioninstancegroupmanagers.
  name: Google Cloud Compute Engine Region Instance Group Managers API
  phrasing_intents:
  - id: compute.regionInstanceGroupManagers.resize
    intent: Resize a regional managed instance group
    question: How do I scale a regional managed instance group up or down?
  - id: compute.regionInstanceGroupManagers.recreateInstances
    intent: Recreate instances in a regional MIG
    question: How do I force a regional managed instance group to recreate its instances?
  - id: compute.regionInstanceGroupManagers.setTargetPools
    intent: Set target pools for a regional MIG
    question: How do I change which target pools new instances in a regional MIG get assigned to?
  - id: compute.regionInstanceGroupManagers.patchPerInstanceConfigs
    intent: Patch per-instance configs of a regional MIG
    question: How do I update per-instance configurations on a regional managed instance group?
  - id: compute.regionInstanceGroupManagers.deleteInstances
    intent: Delete instances from a regional MIG
    question: How do I remove specific instances from a regional managed instance group?
  - id: compute.regionInstanceGroupManagers.delete
    intent: Delete a regional managed instance group
    question: How do I delete a regional managed instance group and all its instances?
  - id: compute.regionInstanceGroupManagers.get
    intent: Get a regional managed instance group
    question: What is the configuration of a regional managed instance group?
  - id: compute.regionInstanceGroupManagers.patch
    intent: Patch settings of a regional managed instance group
    question: How do I change the update policy or autohealing settings on a regional managed instance group without resending the whole config?
  phrasing_ops: 23
  slug: google-cloud-compute-engine-regioninstancegroupmanagers-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionInstanceGroups API from Google Cloud Compute Engine — 5 operation(s) for regioninstancegroups.
  name: Google Cloud Compute Engine Region Instance Groups API
  phrasing_intents:
  - id: compute.regionInstanceGroups.get
    intent: Get a regional instance group
    question: What are the details of one regional instance group?
  - id: compute.regionInstanceGroups.listInstances
    intent: List instances in a regional group
    question: Which instances are in my regional instance group?
  - id: compute.regionInstanceGroups.list
    intent: List regional instance groups
    question: Which regional instance groups exist in my region?
  - id: compute.regionInstanceGroups.testIamPermissions
    intent: Check IAM permissions on a regional group
    question: What permissions do I have on a regional instance group?
  - id: compute.regionInstanceGroups.setNamedPorts
    intent: Set named ports on a regional group
    question: How do I set named ports on a regional instance group?
  phrasing_ops: 5
  slug: google-cloud-compute-engine-regioninstancegroups-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionInstances API from Google Cloud Compute Engine — 1 operation(s) for regioninstances.
  name: Google Cloud Compute Engine Region Instances API
  phrasing_intents:
  - id: compute.regionInstances.bulkInsert
    intent: Create many instances in a region
    question: How do I spin up a batch of VMs in one region at once?
  phrasing_ops: 1
  slug: google-cloud-compute-engine-regioninstances-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionInstanceTemplates API from Google Cloud Compute Engine — 2 operation(s) for regioninstancetemplates.
  name: Google Cloud Compute Engine Region Instance Templates API
  phrasing_intents:
  - id: compute.regionInstanceTemplates.insert
    intent: Create a regional instance template
    question: How do I create an instance template from a source instance in a region?
  - id: compute.regionInstanceTemplates.list
    intent: List regional instance templates
    question: Which instance templates exist in a region of my project?
  - id: compute.regionInstanceTemplates.get
    intent: Get a regional instance template
    question: What settings does a specific regional instance template have?
  - id: compute.regionInstanceTemplates.delete
    intent: Delete a regional instance template
    question: How do I permanently delete an instance template from a region?
  phrasing_ops: 4
  slug: google-cloud-compute-engine-regioninstancetemplates-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionInstantSnapshotGroups API from Google Cloud Compute Engine — 5 operation(s) for regioninstantsnapshotgroups.
  name: Google Cloud Compute Engine Region Instant Snapshot Groups API
  phrasing_intents:
  - id: compute.regionInstantSnapshotGroups.list
    intent: List regional instant snapshot groups
    question: Which regional instant snapshot groups exist in my Compute Engine region?
  - id: compute.regionInstantSnapshotGroups.insert
    intent: Create a regional instant snapshot group
    question: How do I create a regional instant snapshot group for a consistency group?
  - id: compute.regionInstantSnapshotGroups.getIamPolicy
    intent: Get the IAM policy of a regional instant snapshot group
    question: Who has access to a regional instant snapshot group?
  - id: compute.regionInstantSnapshotGroups.setIamPolicy
    intent: Set the IAM policy of a regional instant snapshot group
    question: How do I grant a user access to a regional instant snapshot group?
  - id: compute.regionInstantSnapshotGroups.testIamPermissions
    intent: Test IAM permissions on a regional instant snapshot group
    question: Does my user have the permission to manage a regional instant snapshot group?
  - id: compute.regionInstantSnapshotGroups.get
    intent: Get a regional instant snapshot group
    question: What is the status of a regional instant snapshot group?
  - id: compute.regionInstantSnapshotGroups.delete
    intent: Delete a regional instant snapshot group
    question: How do I delete a regional instant snapshot group?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-regioninstantsnapshotgroups-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionInstantSnapshots API from Google Cloud Compute Engine — 6 operation(s) for regioninstantsnapshots.
  name: Google Cloud Compute Engine Region Instant Snapshots API
  phrasing_intents:
  - id: compute.regionInstantSnapshots.delete
    intent: Delete an instant snapshot
    question: How do I delete an instant snapshot I no longer need?
  - id: compute.regionInstantSnapshots.get
    intent: Get an instant snapshot
    question: How do I check the status of an instant snapshot in a region?
  - id: compute.regionInstantSnapshots.setLabels
    intent: Set labels on an instant snapshot
    question: How do I tag an instant snapshot with labels?
  - id: compute.regionInstantSnapshots.testIamPermissions
    intent: Check IAM permissions on an instant snapshot
    question: Which permissions does my account have on an instant snapshot?
  - id: compute.regionInstantSnapshots.getIamPolicy
    intent: Get the IAM policy of an instant snapshot
    question: What access control policy is set on an instant snapshot?
  - id: compute.regionInstantSnapshots.list
    intent: List instant snapshots in a region
    question: Which instant snapshots exist in a region?
  - id: compute.regionInstantSnapshots.insert
    intent: Create an instant snapshot from a disk
    question: How do I take an instant snapshot of a disk in a region?
  - id: compute.regionInstantSnapshots.setIamPolicy
    intent: Replace the IAM policy on an instant snapshot
    question: How do I replace the access control policy on an instant snapshot?
  phrasing_ops: 8
  slug: google-cloud-compute-engine-regioninstantsnapshots-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionNetworkEndpointGroups API from Google Cloud Compute Engine — 5 operation(s) for regionnetworkendpointgroups.
  name: Google Cloud Compute Engine Region Network Endpoint Groups API
  phrasing_intents:
  - id: compute.regionNetworkEndpointGroups.listNetworkEndpoints
    intent: List the endpoints in a regional NEG
    question: Which virtual machines and instances are attached to my regional network endpoint group?
  - id: compute.regionNetworkEndpointGroups.delete
    intent: Delete a regional network endpoint group
    question: Can I delete a regional NEG that is still a backend of a backend service?
  - id: compute.regionNetworkEndpointGroups.get
    intent: Get a regional network endpoint group
    question: What type and default port does my regional NEG have?
  - id: compute.regionNetworkEndpointGroups.detachNetworkEndpoints
    intent: Detach endpoints from a regional NEG
    question: How do I detach specific instances from a regional NEG?
  - id: compute.regionNetworkEndpointGroups.list
    intent: List regional network endpoint groups
    question: Which regional NEG exists in my project's region?
  - id: compute.regionNetworkEndpointGroups.insert
    intent: Create a regional network endpoint group
    question: How do I create a regional NEG for Cloud Run or App Engine backends?
  - id: compute.regionNetworkEndpointGroups.attachNetworkEndpoints
    intent: Attach endpoints to a regional NEG
    question: How do I add instances to a regional network endpoint group?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-regionnetworkendpointgroups-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionNetworkFirewallPolicies API from Google Cloud Compute Engine — 15 operation(s) for regionnetworkfirewallpolicies.
  name: Google Cloud Compute Engine Region Network Firewall Policies API
  phrasing_intents:
  - id: compute.regionNetworkFirewallPolicies.addAssociation
    intent: Attach a firewall policy to a network
    question: How do I attach a regional firewall policy to a VPC network?
  - id: compute.regionNetworkFirewallPolicies.patchRule
    intent: Patch a rule in a firewall policy
    question: How do I change the action on a single firewall rule?
  - id: compute.regionNetworkFirewallPolicies.patch
    intent: Update a regional firewall policy
    question: How do I change the description of a regional firewall policy?
  - id: compute.regionNetworkFirewallPolicies.get
    intent: Get a regional firewall policy
    question: What rules and associations does a regional firewall policy contain?
  - id: compute.regionNetworkFirewallPolicies.delete
    intent: Delete a regional firewall policy
    question: How do I delete a regional firewall policy?
  - id: compute.regionNetworkFirewallPolicies.insert
    intent: Create a regional firewall policy
    question: How do I create a regional firewall policy in a region?
  - id: compute.regionNetworkFirewallPolicies.list
    intent: List regional firewall policies
    question: Which regional firewall policies exist in my project?
  - id: compute.regionNetworkFirewallPolicies.getRule
    intent: Get a rule from a regional firewall policy
    question: What does a specific rule in a regional firewall policy look like?
  phrasing_ops: 18
  slug: google-cloud-compute-engine-regionnetworkfirewallpolicies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionNotificationEndpoints API from Google Cloud Compute Engine — 4 operation(s) for regionnotificationendpoints.
  name: Google Cloud Compute Engine Region Notification Endpoints API
  phrasing_intents:
  - id: compute.regionNotificationEndpoints.aggregatedList
    intent: List notification endpoints across all regions
    question: Which notification endpoints exist across every region of my project?
  - id: compute.regionNotificationEndpoints.insert
    intent: Create a notification endpoint in a region
    question: How do I create a notification endpoint that receives regional notifications?
  - id: compute.regionNotificationEndpoints.list
    intent: List notification endpoints in one region
    question: What notification endpoints are set up in a single region?
  - id: compute.regionNotificationEndpoints.testIamPermissions
    intent: Check IAM permissions on a notification endpoint
    question: Which permissions does my service account have on a notification endpoint?
  - id: compute.regionNotificationEndpoints.get
    intent: Get a notification endpoint
    question: What are the settings of one notification endpoint?
  - id: compute.regionNotificationEndpoints.delete
    intent: Delete a notification endpoint
    question: How do I remove a notification endpoint from a region?
  phrasing_ops: 6
  slug: google-cloud-compute-engine-regionnotificationendpoints-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionOperations API from Google Cloud Compute Engine — 3 operation(s) for regionoperations.
  name: Google Cloud Compute Engine Region Operations API
  phrasing_intents:
  - id: compute.regionOperations.list
    intent: List operations in a region
    question: Which operations have run in a Compute Engine region?
  - id: compute.regionOperations.delete
    intent: Delete a region operation
    question: Can I delete an old operation from a region?
  - id: compute.regionOperations.get
    intent: Get a region operation
    question: How do I check the status of one operation in a region?
  - id: compute.regionOperations.wait
    intent: Wait for a region operation to complete
    question: How do I wait for a region operation to finish?
  phrasing_ops: 4
  slug: google-cloud-compute-engine-regionoperations-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionSecurityPolicies API from Google Cloud Compute Engine — 7 operation(s) for regionsecuritypolicies.
  name: Google Cloud Compute Engine Region Security Policies API
  phrasing_intents:
  - id: compute.regionSecurityPolicies.delete
    intent: Delete a regional security policy
    question: How do I delete a regional security policy?
  - id: compute.regionSecurityPolicies.get
    intent: Get a regional security policy
    question: What rules are in a regional security policy?
  - id: compute.regionSecurityPolicies.patch
    intent: Patch a regional security policy
    question: Can I change the description of a regional security policy?
  - id: compute.regionSecurityPolicies.patchRule
    intent: Patch a rule in a regional security policy
    question: Can I change the action of a rule in a regional security policy?
  - id: compute.regionSecurityPolicies.setLabels
    intent: Set labels on a regional security policy
    question: How do I label a regional security policy?
  - id: compute.regionSecurityPolicies.getRule
    intent: Get a rule from a regional security policy
    question: What does a specific rule in a regional security policy match?
  - id: compute.regionSecurityPolicies.insert
    intent: Create a regional security policy
    question: How do I create a regional security policy?
  - id: compute.regionSecurityPolicies.list
    intent: List regional security policies
    question: Which regional security policies exist in a region?
  phrasing_ops: 10
  slug: google-cloud-compute-engine-regionsecuritypolicies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionSnapshots API from Google Cloud Compute Engine — 7 operation(s) for regionsnapshots.
  name: Google Cloud Compute Engine Region Snapshots API
  phrasing_intents:
  - id: compute.regionSnapshots.testIamPermissions
    intent: Check IAM permissions on a regional snapshot
    question: Which IAM permissions does my service account have on a regional snapshot?
  - id: compute.regionSnapshots.setLabels
    intent: Set labels on a regional snapshot
    question: How do I tag a regional snapshot with labels?
  - id: compute.regionSnapshots.updateKmsKey
    intent: Rotate a regional snapshot's customer-managed encryption key
    question: How do I rotate the customer-managed encryption key on a regional snapshot?
  - id: compute.regionSnapshots.get
    intent: Get a regional snapshot
    question: What are the details of a regional snapshot?
  - id: compute.regionSnapshots.delete
    intent: Delete a regional snapshot
    question: How do I delete a regional snapshot?
  - id: compute.regionSnapshots.getIamPolicy
    intent: Get the IAM policy on a regional snapshot
    question: What access control policy is applied to a regional snapshot?
  - id: compute.regionSnapshots.list
    intent: List regional snapshots in a region
    question: Which regional snapshots exist in a region?
  - id: compute.regionSnapshots.insert
    intent: Create a regional snapshot
    question: How do I create a regional snapshot of a disk?
  phrasing_ops: 9
  slug: google-cloud-compute-engine-regionsnapshots-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionSnapshotSettings API from Google Cloud Compute Engine — 1 operation(s) for regionsnapshotsettings.
  name: Google Cloud Compute Engine Region Snapshot Settings API
  phrasing_intents:
  - id: compute.regionSnapshotSettings.patch
    intent: Set a region's snapshot settings
    question: Can I change where regional snapshots are stored?
  - id: compute.regionSnapshotSettings.get
    intent: Get a region's snapshot settings
    question: What storage location are snapshots saved to in a region?
  phrasing_ops: 2
  slug: google-cloud-compute-engine-regionsnapshotsettings-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionSslCertificates API from Google Cloud Compute Engine — 2 operation(s) for regionsslcertificates.
  name: Google Cloud Compute Engine Region Ssl Certificates API
  phrasing_intents:
  - id: compute.regionSslCertificates.insert
    intent: Create a regional SSL certificate
    question: How do I upload a certificate and private key for a regional load balancer?
  - id: compute.regionSslCertificates.list
    intent: List regional SSL certificates
    question: Which SSL certificates are available in a regional load balancer's region?
  - id: compute.regionSslCertificates.get
    intent: Get a regional SSL certificate
    question: What domains and expiry does a regional SSL certificate cover?
  - id: compute.regionSslCertificates.delete
    intent: Delete a regional SSL certificate
    question: How do I remove a regional SSL certificate from a load balancer?
  phrasing_ops: 4
  slug: google-cloud-compute-engine-regionsslcertificates-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionSslPolicies API from Google Cloud Compute Engine — 3 operation(s) for regionsslpolicies.
  name: Google Cloud Compute Engine Region Ssl Policies API
  phrasing_intents:
  - id: compute.regionSslPolicies.list
    intent: List regional SSL policies
    question: Which SSL policies are configured in my project's region?
  - id: compute.regionSslPolicies.insert
    intent: Create a regional SSL policy
    question: How do I create a regional SSL policy for my load balancers?
  - id: compute.regionSslPolicies.listAvailableFeatures
    intent: List features available to custom SSL policies
    question: What features can I enable in a custom regional SSL policy?
  - id: compute.regionSslPolicies.delete
    intent: Delete a regional SSL policy
    question: How do I delete a regional SSL policy?
  - id: compute.regionSslPolicies.get
    intent: Get a regional SSL policy
    question: What rules does a specific regional SSL policy contain?
  - id: compute.regionSslPolicies.patch
    intent: Update a regional SSL policy
    question: How do I change the minimum TLS version of an existing regional SSL policy?
  phrasing_ops: 6
  slug: google-cloud-compute-engine-regionsslpolicies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionTargetHttpProxies API from Google Cloud Compute Engine — 3 operation(s) for regiontargethttpproxies.
  name: Google Cloud Compute Engine Region Target HTTP Proxies API
  phrasing_intents:
  - id: compute.regionTargetHttpProxies.insert
    intent: Create a regional HTTP target proxy
    question: How do I create a regional target HTTP proxy that routes traffic to a URL map?
  - id: compute.regionTargetHttpProxies.list
    intent: List regional HTTP target proxies
    question: Which regional HTTP target proxies exist in my project's region?
  - id: compute.regionTargetHttpProxies.get
    intent: Get a regional HTTP target proxy
    question: What URL map does a specific regional target HTTP proxy point at?
  - id: compute.regionTargetHttpProxies.delete
    intent: Delete a regional HTTP target proxy
    question: How do I delete a regional target HTTP proxy?
  - id: compute.regionTargetHttpProxies.setUrlMap
    intent: Change a regional target proxy's URL map
    question: How do I point an existing regional target HTTP proxy at a different URL map?
  phrasing_ops: 5
  slug: google-cloud-compute-engine-regiontargethttpproxies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionTargetHttpsProxies API from Google Cloud Compute Engine — 4 operation(s) for regiontargethttpsproxies.
  name: Google Cloud Compute Engine Region Target HTTPS Proxies API
  phrasing_intents:
  - id: compute.regionTargetHttpsProxies.patch
    intent: Patch a regional TargetHttpsProxy
    question: Can I change the SSL policy on a regional TargetHttpsProxy?
  - id: compute.regionTargetHttpsProxies.delete
    intent: Delete a regional TargetHttpsProxy
    question: How do I remove a regional TargetHttpsProxy?
  - id: compute.regionTargetHttpsProxies.get
    intent: Get a regional TargetHttpsProxy
    question: What URL maps and SSL certificates are attached to a regional TargetHttpsProxy?
  - id: compute.regionTargetHttpsProxies.list
    intent: List regional TargetHttpsProxies
    question: Which regional TargetHttpsProxies exist in a region?
  - id: compute.regionTargetHttpsProxies.insert
    intent: Create a regional target HTTPS proxy
    question: How do I front a regional URL map with an HTTPS load balancer?
  - id: compute.regionTargetHttpsProxies.setSslCertificates
    intent: Replace a regional TargetHttpsProxy's SSL certificates
    question: How do I rotate the SSL certificates on a regional HTTPS proxy?
  - id: compute.regionTargetHttpsProxies.setUrlMap
    intent: Change a regional TargetHttpsProxy's URL map
    question: How do I point a regional TargetHttpsProxy at a different URL map?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-regiontargethttpsproxies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionTargetTcpProxies API from Google Cloud Compute Engine — 2 operation(s) for regiontargettcpproxies.
  name: Google Cloud Compute Engine Region Target Tcp Proxies API
  phrasing_intents:
  - id: compute.regionTargetTcpProxies.delete
    intent: Delete a regional TCP proxy
    question: How do I remove a regional TCP proxy?
  - id: compute.regionTargetTcpProxies.get
    intent: Get a regional TCP proxy
    question: What backend service does a regional TCP proxy point to?
  - id: compute.regionTargetTcpProxies.list
    intent: List regional TCP proxies
    question: Which regional TCP proxies exist in a region?
  - id: compute.regionTargetTcpProxies.insert
    intent: Create a regional TCP proxy
    question: How do I create a regional TCP proxy that forwards TCP traffic to a backend service?
  phrasing_ops: 4
  slug: google-cloud-compute-engine-regiontargettcpproxies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionUrlMaps API from Google Cloud Compute Engine — 3 operation(s) for regionurlmaps.
  name: Google Cloud Compute Engine Region URL Maps API
  phrasing_intents:
  - id: compute.regionUrlMaps.insert
    intent: Create a regional URL map
    question: How do I create a regional URL map for host and path routing?
  - id: compute.regionUrlMaps.list
    intent: List regional URL maps
    question: Which regional URL maps exist in my project?
  - id: compute.regionUrlMaps.patch
    intent: Patch a regional URL map
    question: Can I change just the host rules of a regional URL map without resending the rest?
  - id: compute.regionUrlMaps.get
    intent: Get a regional URL map
    question: What host and path rules does a regional URL map use?
  - id: compute.regionUrlMaps.delete
    intent: Delete a regional URL map
    question: How do I delete a regional URL map?
  - id: compute.regionUrlMaps.update
    intent: Replace a regional URL map
    question: How do I overwrite a regional URL map with a new set of host rules?
  - id: compute.regionUrlMaps.validate
    intent: Validate a regional URL map
    question: Can I check a regional URL map for errors before creating it?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-regionurlmaps-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RegionZones API from Google Cloud Compute Engine — 1 operation(s) for regionzones.
  name: Google Cloud Compute Engine Region Zones API
  phrasing_intents:
  - id: compute.regionZones.list
    intent: List zones in a region
    question: Which zones are available in a given region of my project?
  phrasing_ops: 1
  slug: google-cloud-compute-engine-regionzones-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The ReliabilityRisks API from Google Cloud Compute Engine — 2 operation(s) for reliabilityrisks.
  name: Google Cloud Compute Engine Reliability Risks API
  phrasing_intents:
  - id: compute.reliabilityRisks.get
    intent: Get a reliability risk
    question: What does a specific reliability risk in my project mean?
  - id: compute.reliabilityRisks.list
    intent: List reliability risks
    question: Which reliability risks are affecting my project?
  phrasing_ops: 2
  slug: google-cloud-compute-engine-reliabilityrisks-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The ReservationBlocks API from Google Cloud Compute Engine — 6 operation(s) for reservationblocks.
  name: Google Cloud Compute Engine Reservation Blocks API
  phrasing_intents:
  - id: compute.reservationBlocks.getIamPolicy
    intent: Get the IAM policy on a reservation block
    question: What access control policy is applied to a reservation block?
  - id: compute.reservationBlocks.setIamPolicy
    intent: Set the IAM policy on a reservation block
    question: How do I change who can access a reservation block?
  - id: compute.reservationBlocks.list
    intent: List reservation blocks in a reservation
    question: Which reservation blocks are in a particular reservation?
  - id: compute.reservationBlocks.performMaintenance
    intent: Perform maintenance on a reservation block
    question: Can I trigger maintenance on a reservation block?
  - id: compute.reservationBlocks.get
    intent: Get a reservation block
    question: What is the state of a specific reservation block?
  - id: compute.reservationBlocks.testIamPermissions
    intent: Test IAM permissions on a reservation block
    question: Which permissions does my account have on a reservation block?
  phrasing_ops: 6
  slug: google-cloud-compute-engine-reservationblocks-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The ReservationSlots API from Google Cloud Compute Engine — 4 operation(s) for reservationslots.
  name: Google Cloud Compute Engine Reservation Slots API
  phrasing_intents:
  - id: compute.reservationSlots.getVersion
    intent: Get SBOM versions of a reservation slot
    question: Which SBOM versions exist for a slot in a reservation sub-block?
  - id: compute.reservationSlots.update
    intent: Update a reservation slot
    question: Can I change the share settings of a slot in a reservation sub-block?
  - id: compute.reservationSlots.get
    intent: Get a reservation slot
    question: What is the status and topology of one slot in a reservation sub-block?
  - id: compute.reservationSlots.getHealth
    intent: Get health of a reservation slot
    question: Is a particular slot in a reservation sub-block healthy?
  - id: compute.reservationSlots.list
    intent: List slots in a reservation sub-block
    question: Which slots are in a reservation sub-block?
  phrasing_ops: 5
  slug: google-cloud-compute-engine-reservationslots-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The ReservationSubBlocks API from Google Cloud Compute Engine — 8 operation(s) for reservationsubblocks.
  name: Google Cloud Compute Engine Reservation Sub Blocks API
  phrasing_intents:
  - id: compute.reservationSubBlocks.list
    intent: List sub-blocks of a reservation block
    question: Which sub-blocks make up a reservation block?
  - id: compute.reservationSubBlocks.getVersion
    intent: Get SBOM versions for a sub-block
    question: Can I get the SBOM versions of a reservation sub-block?
  - id: compute.reservationSubBlocks.reportFaulty
    intent: Report a faulty reservation sub-block
    question: How do I report a faulty sub-block in a reservation block?
  - id: compute.reservationSubBlocks.get
    intent: Get a reservation sub-block
    question: What is the status of one reservation sub-block?
  - id: compute.reservationSubBlocks.setIamPolicy
    intent: Set IAM policy on a sub-block
    question: How do I replace the access policy on a reservation sub-block?
  - id: compute.reservationSubBlocks.testIamPermissions
    intent: Test IAM permissions on a sub-block
    question: Which permissions does a user have on a reservation sub-block?
  - id: compute.reservationSubBlocks.getIamPolicy
    intent: Get IAM policy on a sub-block
    question: What access policy is set on a reservation sub-block?
  - id: compute.reservationSubBlocks.performMaintenance
    intent: Perform maintenance on a sub-block
    question: How do I schedule maintenance on a reservation sub-block?
  phrasing_ops: 8
  slug: google-cloud-compute-engine-reservationsubblocks-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The ResourcePolicies API from Google Cloud Compute Engine — 6 operation(s) for resourcepolicies.
  name: Google Cloud Compute Engine Resource Policies API
  phrasing_intents:
  - id: compute.resourcePolicies.getIamPolicy
    intent: Get the IAM policy of a resource policy
    question: Who has access to a particular resource policy?
  - id: compute.resourcePolicies.patch
    intent: Update a resource policy
    question: Can I change the schedule of an existing resource policy?
  - id: compute.resourcePolicies.delete
    intent: Delete a resource policy
    question: How do I remove a resource policy I no longer use?
  - id: compute.resourcePolicies.get
    intent: Get a resource policy
    question: What schedule and settings does a resource policy have?
  - id: compute.resourcePolicies.list
    intent: List resource policies in a region
    question: Which resource policies exist in my region?
  - id: compute.resourcePolicies.insert
    intent: Create a resource policy
    question: How do I create a snapshot schedule policy for disks?
  - id: compute.resourcePolicies.setIamPolicy
    intent: Replace the IAM policy of a resource policy
    question: How do I replace the access control policy on a resource policy?
  - id: compute.resourcePolicies.testIamPermissions
    intent: Check permissions on a resource policy
    question: Does my service account have permission to manage a resource policy?
  phrasing_ops: 9
  slug: google-cloud-compute-engine-resourcepolicies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The RolloutPlans API from Google Cloud Compute Engine — 2 operation(s) for rolloutplans.
  name: Google Cloud Compute Engine Rollout Plans API
  phrasing_intents:
  - id: compute.rolloutPlans.list
    intent: List rollout plans
    question: Which rollout plans exist in my project?
  - id: compute.rolloutPlans.insert
    intent: Create a rollout plan
    question: How do I create a rollout plan for a new rollout?
  - id: compute.rolloutPlans.delete
    intent: Delete a rollout plan
    question: How do I delete a rollout plan I no longer need?
  - id: compute.rolloutPlans.get
    intent: Get a rollout plan
    question: What waves are in a particular rollout plan?
  phrasing_ops: 4
  slug: google-cloud-compute-engine-rolloutplans-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The ServiceAttachments API from Google Cloud Compute Engine — 6 operation(s) for serviceattachments.
  name: Google Cloud Compute Engine Service Attachments API
  phrasing_intents:
  - id: compute.serviceAttachments.aggregatedList
    intent: List service attachments across all regions
    question: Which service attachments exist in my project, region by region?
  - id: compute.serviceAttachments.setIamPolicy
    intent: Replace the IAM policy on a service attachment
    question: How do I replace the access control policy on a service attachment?
  - id: compute.serviceAttachments.patch
    intent: Patch a service attachment
    question: How do I change the target service of an existing service attachment?
  - id: compute.serviceAttachments.get
    intent: Get a service attachment
    question: What are the details of a specific service attachment?
  - id: compute.serviceAttachments.delete
    intent: Delete a service attachment
    question: How do I delete a service attachment?
  - id: compute.serviceAttachments.testIamPermissions
    intent: Test permissions on a service attachment
    question: What permissions does a user have on a service attachment?
  - id: compute.serviceAttachments.getIamPolicy
    intent: Get the IAM policy of a service attachment
    question: What access control policy is attached to a service attachment?
  - id: compute.serviceAttachments.insert
    intent: Create a service attachment
    question: How do I create a service attachment that forwards to a load-balancing forwarding rule?
  phrasing_ops: 9
  slug: google-cloud-compute-engine-serviceattachments-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The SnapshotSettings API from Google Cloud Compute Engine — 1 operation(s) for snapshotsettings.
  name: Google Cloud Compute Engine Snapshot Settings API
  phrasing_intents:
  - id: compute.snapshotSettings.get
    intent: Get snapshot settings
    question: What storage location are snapshots currently set to in my project?
  - id: compute.snapshotSettings.patch
    intent: Change snapshot settings
    question: How do I change the storage location for snapshots?
  phrasing_ops: 2
  slug: google-cloud-compute-engine-snapshotsettings-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The SslCertificates API from Google Cloud Compute Engine — 3 operation(s) for sslcertificates.
  name: Google Cloud Compute Engine Ssl Certificates API
  phrasing_intents:
  - id: compute.sslCertificates.delete
    intent: Delete an SSL certificate
    question: How do I remove a global SSL certificate?
  - id: compute.sslCertificates.get
    intent: Get an SSL certificate
    question: How do I look up a global SSL certificate by name?
  - id: compute.sslCertificates.aggregatedList
    intent: List SSL certificates across all regions
    question: Which SSL certificates exist across every region and global scope?
  - id: compute.sslCertificates.insert
    intent: Create a global SSL certificate
    question: How do I upload a certificate and private key for a global SSL certificate?
  - id: compute.sslCertificates.list
    intent: List global SSL certificates
    question: What SSL certificates are available in my project's global scope?
  phrasing_ops: 5
  slug: google-cloud-compute-engine-sslcertificates-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The SslPolicies API from Google Cloud Compute Engine — 4 operation(s) for sslpolicies.
  name: Google Cloud Compute Engine Ssl Policies API
  phrasing_intents:
  - id: compute.sslPolicies.list
    intent: List SSL policies in a project
    question: Which SSL policies are configured in my project?
  - id: compute.sslPolicies.insert
    intent: Create a global SSL policy
    question: How do I create a new SSL policy for my load balancers?
  - id: compute.sslPolicies.listAvailableFeatures
    intent: List features available in custom SSL profiles
    question: What features can I choose when creating a custom SSL policy?
  - id: compute.sslPolicies.get
    intent: Get a global SSL policy
    question: What rules does a specific SSL policy contain?
  - id: compute.sslPolicies.delete
    intent: Delete a global SSL policy
    question: How do I delete an SSL policy that's no longer in use?
  - id: compute.sslPolicies.patch
    intent: Update a global SSL policy
    question: How do I change the minimum TLS version of an existing SSL policy?
  - id: compute.sslPolicies.aggregatedList
    intent: List all SSL policies across the project
    question: Which SSL policies exist in my project, including regional ones?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-sslpolicies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The StoragePools API from Google Cloud Compute Engine — 7 operation(s) for storagepools.
  name: Google Cloud Compute Engine Storage Pools API
  phrasing_intents:
  - id: compute.storagePools.delete
    intent: Delete a storage pool
    question: How do I delete a storage pool I no longer use?
  - id: compute.storagePools.update
    intent: Update a storage pool's provisioned capacity
    question: Can I raise a storage pool's provisioned IOPS or throughput?
  - id: compute.storagePools.get
    intent: Get a storage pool
    question: How do I look up one storage pool in a zone?
  - id: compute.storagePools.setIamPolicy
    intent: Set the IAM policy on a storage pool
    question: How do I grant a user access to a storage pool?
  - id: compute.storagePools.testIamPermissions
    intent: Check permissions on a storage pool
    question: Does my service account have read access to a storage pool?
  - id: compute.storagePools.insert
    intent: Create a storage pool
    question: How do I create a new storage pool in a zone?
  - id: compute.storagePools.list
    intent: List storage pools in a zone
    question: Which storage pools exist in my zone?
  - id: compute.storagePools.getIamPolicy
    intent: Get the IAM policy on a storage pool
    question: Who has access to a storage pool?
  phrasing_ops: 10
  slug: google-cloud-compute-engine-storagepools-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The StoragePoolTypes API from Google Cloud Compute Engine — 3 operation(s) for storagepooltypes.
  name: Google Cloud Compute Engine Storage Pool Types API
  phrasing_intents:
  - id: compute.storagePoolTypes.get
    intent: Get a storage pool type
    question: What does a given storage pool type in a zone offer?
  - id: compute.storagePoolTypes.list
    intent: List storage pool types in a zone
    question: Which storage pool types are available in a zone?
  - id: compute.storagePoolTypes.aggregatedList
    intent: List storage pool types across a project
    question: What storage pool types exist across every zone in my project?
  phrasing_ops: 3
  slug: google-cloud-compute-engine-storagepooltypes-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The TargetGrpcProxies API from Google Cloud Compute Engine — 2 operation(s) for targetgrpcproxies.
  name: Google Cloud Compute Engine Target Grpc Proxies API
  phrasing_intents:
  - id: compute.targetGrpcProxies.get
    intent: Get a global gRPC proxy
    question: How do I read a global TargetGrpcProxy resource?
  - id: compute.targetGrpcProxies.delete
    intent: Delete a global gRPC proxy
    question: How do I delete a global TargetGrpcProxy?
  - id: compute.targetGrpcProxies.patch
    intent: Update a global gRPC proxy
    question: How do I change the URL map on an existing gRPC proxy?
  - id: compute.targetGrpcProxies.insert
    intent: Create a global gRPC proxy
    question: How do I create a global TargetGrpcProxy for gRPC routing?
  - id: compute.targetGrpcProxies.list
    intent: List global gRPC proxies
    question: Which gRPC proxies exist in my project?
  phrasing_ops: 5
  slug: google-cloud-compute-engine-targetgrpcproxies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The TargetHttpProxies API from Google Cloud Compute Engine — 4 operation(s) for targethttpproxies.
  name: Google Cloud Compute Engine Target HTTP Proxies API
  phrasing_intents:
  - id: compute.targetHttpProxies.patch
    intent: Change a global HTTP target proxy
    question: Can I change the URL map of a TargetHttpProxy I already have?
  - id: compute.targetHttpProxies.get
    intent: Get a global HTTP proxy
    question: What URL map does a given global TargetHttpProxy use?
  - id: compute.targetHttpProxies.delete
    intent: Delete a global HTTP proxy
    question: How do I remove a global TargetHttpProxy?
  - id: compute.targetHttpProxies.insert
    intent: Create a global HTTP target proxy
    question: How do I create a new global TargetHttpProxy that sends HTTP traffic to a URL map?
  - id: compute.targetHttpProxies.list
    intent: List global HTTP proxies
    question: Which global TargetHttpProxies exist in my project?
  - id: compute.targetHttpProxies.aggregatedList
    intent: List all HTTP proxies across regions
    question: What global and regional TargetHttpProxies exist in my project?
  - id: compute.targetHttpProxies.setUrlMap
    intent: Change the URL map on an HTTP target proxy
    question: Can I point an existing TargetHttpProxy at a different URL map?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-targethttpproxies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The TargetHttpsProxies API from Google Cloud Compute Engine — 8 operation(s) for targethttpsproxies.
  name: Google Cloud Compute Engine Target HTTPS Proxies API
  phrasing_intents:
  - id: compute.targetHttpsProxies.setSslCertificates
    intent: Replace the SSL certificates on a Target HTTPS proxy
    question: How do I switch the SSL certificates on a Target HTTPS proxy?
  - id: compute.targetHttpsProxies.setQuicOverride
    intent: Set the QUIC override for a Target HTTPS proxy
    question: Can I force QUIC connections off on an HTTPS proxy?
  - id: compute.targetHttpsProxies.delete
    intent: Delete a target HTTPS proxy
    question: How do I delete a target HTTPS proxy?
  - id: compute.targetHttpsProxies.patch
    intent: Patch a Target HTTPS proxy
    question: Can I change the keep-alive timeout on an existing Target HTTPS proxy?
  - id: compute.targetHttpsProxies.get
    intent: Get a global Target HTTPS proxy's details
    question: Which certificates and URL map does a global Target HTTPS proxy use?
  - id: compute.targetHttpsProxies.insert
    intent: Create a target HTTPS proxy
    question: How do I create a target HTTPS proxy for a URL map?
  - id: compute.targetHttpsProxies.list
    intent: List target HTTPS proxies
    question: Which target HTTPS proxies exist in my project?
  - id: compute.targetHttpsProxies.setCertificateMap
    intent: Change the Certificate Map on a Target HTTPS proxy
    question: How do I attach a Certificate Manager certificate map to an HTTPS proxy?
  phrasing_ops: 11
  slug: google-cloud-compute-engine-targethttpsproxies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The TargetInstances API from Google Cloud Compute Engine — 5 operation(s) for targetinstances.
  name: Google Cloud Compute Engine Target Instances API
  phrasing_intents:
  - id: compute.targetInstances.get
    intent: Get a target instance
    question: What instance group or instance does a target instance point to?
  - id: compute.targetInstances.delete
    intent: Delete a target instance
    question: How do I remove a target instance from a zone?
  - id: compute.targetInstances.setSecurityPolicy
    intent: Set a security policy on a target instance
    question: How do I attach a Google Cloud Armor security policy to a target instance?
  - id: compute.targetInstances.list
    intent: List target instances in a zone
    question: Which target instances exist in a particular zone?
  - id: compute.targetInstances.insert
    intent: Create a target instance
    question: How do I create a target instance that forwards traffic to a VM?
  - id: compute.targetInstances.testIamPermissions
    intent: Check IAM permissions on a target instance
    question: What permissions does a service account have on a target instance?
  - id: compute.targetInstances.aggregatedList
    intent: List target instances across all zones
    question: Which target instances exist across every zone in a project?
  phrasing_ops: 7
  slug: google-cloud-compute-engine-targetinstances-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The TargetPools API from Google Cloud Compute Engine — 11 operation(s) for targetpools.
  name: Google Cloud Compute Engine Target Pools API
  phrasing_intents:
  - id: compute.targetPools.removeHealthCheck
    intent: Remove a health check from a target pool
    question: How do I take a health check out of a regional target pool?
  - id: compute.targetPools.addInstance
    intent: Add an instance to a target pool
    question: How do I add a VM instance to a regional target pool?
  - id: compute.targetPools.setBackup
    intent: Set a backup pool for a target pool
    question: How do I make a backup pool for a regional target pool?
  - id: compute.targetPools.aggregatedList
    intent: List target pools across a project
    question: Which target pools exist across all regions of my project?
  - id: compute.targetPools.delete
    intent: Delete a regional target pool
    question: How do I delete a target pool from a region?
  - id: compute.targetPools.get
    intent: Get a regional target pool
    question: What health checks and instances does a regional target pool have?
  - id: compute.targetPools.testIamPermissions
    intent: Check IAM permissions on a target pool
    question: Which permissions does my account have on a regional target pool?
  - id: compute.targetPools.list
    intent: List target pools in a region
    question: What target pools exist in one region of my project?
  phrasing_ops: 13
  slug: google-cloud-compute-engine-targetpools-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The TargetSslProxies API from Google Cloud Compute Engine — 8 operation(s) for targetsslproxies.
  name: Google Cloud Compute Engine Target Ssl Proxies API
  phrasing_intents:
  - id: compute.targetSslProxies.insert
    intent: Create a TargetSslProxy
    question: How do I create a TargetSslProxy that terminates SSL for my backend service?
  - id: compute.targetSslProxies.list
    intent: List TargetSslProxy resources
    question: Which SSL proxy resources are configured in my project?
  - id: compute.targetSslProxies.get
    intent: Get a TargetSslProxy
    question: What backend service and certificates does a specific TargetSslProxy use?
  - id: compute.targetSslProxies.delete
    intent: Delete a TargetSslProxy
    question: How do I remove a TargetSslProxy I no longer need?
  - id: compute.targetSslProxies.setSslPolicy
    intent: Set the SSL policy on a TargetSslProxy
    question: How do I change the SSL policy on an existing TargetSslProxy?
  - id: compute.targetSslProxies.setCertificateMap
    intent: Change a TargetSslProxy's certificate map
    question: How do I switch the certificate map on a TargetSslProxy?
  - id: compute.targetSslProxies.testIamPermissions
    intent: Check IAM permissions on a TargetSslProxy
    question: What permissions does my service account have on a TargetSslProxy?
  - id: compute.targetSslProxies.setProxyHeader
    intent: Set the proxy header type on a TargetSslProxy
    question: How do I make a TargetSslProxy send the original client IP in the proxy header?
  phrasing_ops: 10
  slug: google-cloud-compute-engine-targetsslproxies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The TargetTcpProxies API from Google Cloud Compute Engine — 6 operation(s) for targettcpproxies.
  name: Google Cloud Compute Engine Target Tcp Proxies API
  phrasing_intents:
  - id: compute.targetTcpProxies.get
    intent: Get a global TCP proxy
    question: How do I look up a global TargetTcpProxy by name?
  - id: compute.targetTcpProxies.delete
    intent: Delete a global TCP proxy
    question: How do I remove a global TargetTcpProxy?
  - id: compute.targetTcpProxies.insert
    intent: Create a global TCP proxy
    question: How do I create a global TargetTcpProxy for TCP traffic?
  - id: compute.targetTcpProxies.list
    intent: List global TCP proxies
    question: Which global TargetTcpProxies exist in my project?
  - id: compute.targetTcpProxies.aggregatedList
    intent: List all TCP proxies across the project
    question: Which regional and global TargetTcpProxies exist across my project?
  - id: compute.targetTcpProxies.testIamPermissions
    intent: Check IAM permissions on a TCP proxy
    question: What permissions does my account have on a global TargetTcpProxy?
  - id: compute.targetTcpProxies.setProxyHeader
    intent: Set the proxy header type for a TCP proxy
    question: How do I change what proxy header a global TCP proxy sends?
  - id: compute.targetTcpProxies.setBackendService
    intent: Change the backend service of a TCP proxy
    question: Can I point a global TCP proxy at a different backend service?
  phrasing_ops: 8
  slug: google-cloud-compute-engine-targettcpproxies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The TargetVpnGateways API from Google Cloud Compute Engine — 4 operation(s) for targetvpngateways.
  name: Google Cloud Compute Engine Target Vpn Gateways API
  phrasing_intents:
  - id: compute.targetVpnGateways.get
    intent: Get a target VPN gateway
    question: What does a specific target VPN gateway in my region look like?
  - id: compute.targetVpnGateways.delete
    intent: Delete a target VPN gateway
    question: How do I remove a target VPN gateway I no longer need?
  - id: compute.targetVpnGateways.list
    intent: List target VPN gateways in a region
    question: Which target VPN gateways exist in one region?
  - id: compute.targetVpnGateways.insert
    intent: Create a target VPN gateway
    question: How do I create a target VPN gateway in a region?
  - id: compute.targetVpnGateways.setLabels
    intent: Set labels on a target VPN gateway
    question: Can I label a target VPN gateway for cost tracking?
  - id: compute.targetVpnGateways.aggregatedList
    intent: List target VPN gateways across all regions
    question: Can I see every target VPN gateway across all regions at once?
  phrasing_ops: 6
  slug: google-cloud-compute-engine-targetvpngateways-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The VpnGateways API from Google Cloud Compute Engine — 6 operation(s) for vpngateways.
  name: Google Cloud Compute Engine Vpn Gateways API
  phrasing_intents:
  - id: compute.vpnGateways.insert
    intent: Create a VPN gateway
    question: How do I create a VPN gateway for a network?
  - id: compute.vpnGateways.list
    intent: List VPN gateways in a region
    question: Which VPN gateways exist in my project's region?
  - id: compute.vpnGateways.aggregatedList
    intent: List VPN gateways across regions
    question: What VPN gateways exist across all regions of my project?
  - id: compute.vpnGateways.testIamPermissions
    intent: Check IAM permissions on a VPN gateway
    question: Does my service account have permission to manage a VPN gateway?
  - id: compute.vpnGateways.getStatus
    intent: Get the status of a VPN gateway
    question: Is my VPN gateway up and responding?
  - id: compute.vpnGateways.get
    intent: Get a VPN gateway
    question: What network and interfaces does a specific VPN gateway have?
  - id: compute.vpnGateways.delete
    intent: Delete a VPN gateway
    question: How do I remove a VPN gateway I no longer need?
  - id: compute.vpnGateways.setLabels
    intent: Set labels on a VPN gateway
    question: How do I tag a VPN gateway with labels?
  phrasing_ops: 8
  slug: google-cloud-compute-engine-vpngateways-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The WireGroups API from Google Cloud Compute Engine — 2 operation(s) for wiregroups.
  name: Google Cloud Compute Engine Wire Groups API
  phrasing_intents:
  - id: compute.wireGroups.get
    intent: Get a wire group
    question: What wires does a wire group manage?
  - id: compute.wireGroups.delete
    intent: Delete a wire group
    question: How do I remove a wire group?
  - id: compute.wireGroups.patch
    intent: Update a wire group
    question: Can I change the topology of an existing wire group?
  - id: compute.wireGroups.insert
    intent: Create a wire group
    question: How do I create a wire group to bundle several wires?
  - id: compute.wireGroups.list
    intent: List wire groups
    question: Which wire groups exist in my cross-site network?
  phrasing_ops: 5
  slug: google-cloud-compute-engine-wiregroups-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The ZoneOperations API from Google Cloud Compute Engine — 3 operation(s) for zoneoperations.
  name: Google Cloud Compute Engine Zone Operations API
  phrasing_intents:
  - id: compute.zoneOperations.wait
    intent: Wait for a zone operation to complete
    question: How do I wait for a long-running operation in a zone to finish?
  - id: compute.zoneOperations.list
    intent: List zone operations
    question: Which long-running operations are in progress in a zone?
  - id: compute.zoneOperations.get
    intent: Get a zone operation
    question: What is the status of one zone operation?
  - id: compute.zoneOperations.delete
    intent: Delete a zone operation
    question: Can I delete an old zone operation record?
  phrasing_ops: 4
  slug: google-cloud-compute-engine-zoneoperations-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The ZoneVmExtensionPolicies API from Google Cloud Compute Engine — 2 operation(s) for zonevmextensionpolicies.
  name: Google Cloud Compute Engine Zone Vm Extension Policies API
  phrasing_intents:
  - id: compute.zoneVmExtensionPolicies.list
    intent: List zone VM extension policies
    question: Which VM extension policies exist in a zone?
  - id: compute.zoneVmExtensionPolicies.insert
    intent: Create a zone VM extension policy
    question: How do I apply an extension policy to VMs in a zone?
  - id: compute.zoneVmExtensionPolicies.update
    intent: Update a zone VM extension policy
    question: Can I change the instance selectors on a zone VM extension policy?
  - id: compute.zoneVmExtensionPolicies.delete
    intent: Delete a zone VM extension policy
    question: How do I remove a zone VM extension policy?
  - id: compute.zoneVmExtensionPolicies.get
    intent: Get a zone VM extension policy
    question: What instance selectors does a zone VM extension policy use?
  phrasing_ops: 5
  slug: google-cloud-compute-engine-zonevmextensionpolicies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Forwarding Rules API from Google Cloud Compute Engine — 5 operation(s) for forwarding rules.
  name: Google Cloud Compute Engine Forwarding Rules API
  phrasing_intents:
  - id: compute.forwardingRules.setTarget
    intent: Change a forwarding rule's target
    question: How do I point an existing forwarding rule at a different target?
  - id: compute.forwardingRules.aggregatedList
    intent: List forwarding rules across regions
    question: Which forwarding rules exist across all regions of my project?
  - id: compute.forwardingRules.list
    intent: List forwarding rules in a region
    question: What forwarding rules are in a specific region?
  - id: compute.forwardingRules.insert
    intent: Create a forwarding rule
    question: How do I create a forwarding rule that forwards traffic to a backend service?
  - id: compute.forwardingRules.setLabels
    intent: Set labels on a forwarding rule
    question: How do I tag a forwarding rule with labels?
  - id: compute.forwardingRules.delete
    intent: Delete a forwarding rule
    question: How do I delete a forwarding rule?
  - id: compute.forwardingRules.patch
    intent: Change a forwarding rule's network tier
    question: How do I change a forwarding rule's network tier?
  - id: compute.forwardingRules.get
    intent: Get a forwarding rule
    question: What target and IP does a forwarding rule use?
  phrasing_ops: 8
  slug: google-cloud-compute-engine-forwarding-rules-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Health Checks API from Google Cloud Compute Engine — 4 operation(s) for health checks.
  name: Google Cloud Compute Engine Health Checks API
  phrasing_intents:
  - id: compute.healthChecks.delete
    intent: Delete a global health check
    question: How do I remove a global health check I no longer use?
  - id: compute.healthChecks.update
    intent: Replace a health check's full configuration
    question: How do I set a specific timeout and unhealthy threshold on every health check?
  - id: compute.healthChecks.get
    intent: Get a global health check
    question: How do I see the full configuration of one global health check?
  - id: compute.healthChecks.patch
    intent: Patch a health check's settings
    question: How do I raise just the healthy threshold of a health check without resending everything?
  - id: compute.healthChecks.list
    intent: List global health checks
    question: Which global health checks exist in my project?
  - id: compute.healthChecks.insert
    intent: Create a global health check
    question: How do I create a new HTTP health check for my global load balancer?
  - id: compute.healthChecks.testIamPermissions
    intent: Check IAM permissions on a health check
    question: Does my service account have permission to read a specific health check?
  - id: compute.healthChecks.aggregatedList
    intent: List all health checks across regions
    question: Which health checks exist across every region in my project?
  phrasing_ops: 8
  slug: google-cloud-compute-engine-health-checks-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Node Groups API from Google Cloud Compute Engine — 12 operation(s) for node groups.
  name: Google Cloud Compute Engine Node Groups API
  phrasing_intents:
  - id: compute.nodeGroups.testIamPermissions
    intent: Check my permissions on a node group
    question: What permissions do I have on a Compute Engine node group?
  - id: compute.nodeGroups.setNodeTemplate
    intent: Set the node template of a node group
    question: How do I change the node template used by an existing node group?
  - id: compute.nodeGroups.aggregatedList
    intent: List node groups across all zones
    question: Which node groups exist across every zone in my project?
  - id: compute.nodeGroups.list
    intent: List node groups in a zone
    question: What node groups are in a particular zone?
  - id: compute.nodeGroups.insert
    intent: Create a node group
    question: How do I create a node group in a zone?
  - id: compute.nodeGroups.addNodes
    intent: Add nodes to a node group
    question: How do I grow an existing node group by adding more nodes?
  - id: compute.nodeGroups.performMaintenance
    intent: Perform maintenance on node group nodes
    question: How do I trigger maintenance on specific nodes of a node group?
  - id: compute.nodeGroups.deleteNodes
    intent: Delete nodes from a node group
    question: How do I remove specific nodes from a node group?
  phrasing_ops: 15
  slug: google-cloud-compute-engine-node-groups-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Security Policies API from Google Cloud Compute Engine — 9 operation(s) for security policies.
  name: Google Cloud Compute Engine Security Policies API
  phrasing_intents:
  - id: compute.securityPolicies.listPreconfiguredExpressionSets
    intent: List preconfigured WAF expressions
    question: What preconfigured Web Application Firewall expressions are available for security policies?
  - id: compute.securityPolicies.getRule
    intent: Get one rule from a security policy
    question: How do I read a single rule at a given priority in a security policy?
  - id: compute.securityPolicies.patch
    intent: Update a security policy's metadata
    question: Can I change the description or labels on a security policy without touching its rules?
  - id: compute.securityPolicies.get
    intent: List all rules in a security policy
    question: What rules are configured in a global security policy?
  - id: compute.securityPolicies.delete
    intent: Delete a security policy
    question: How do I delete a global security policy?
  - id: compute.securityPolicies.patchRule
    intent: Update a rule in a security policy
    question: Can I change the action or match of a single rule in a security policy?
  - id: compute.securityPolicies.setLabels
    intent: Set labels on a security policy
    question: How do I apply labels to a security policy?
  - id: compute.securityPolicies.aggregatedList
    intent: List all security policies across the project
    question: Which security policies exist across all regions and globally in my project?
  phrasing_ops: 12
  slug: google-cloud-compute-engine-security-policies-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The URL maps API from Google Cloud Compute Engine — 6 operation(s) for url maps.
  name: Google Cloud Compute Engine URL maps API
  phrasing_intents:
  - id: compute.urlMaps.invalidateCache
    intent: Invalidate cached content for a URL map
    question: How do I clear a stale path out of a CDN cache for a load balancer URL map?
  - id: compute.urlMaps.insert
    intent: Create a global URL map
    question: How do I create a global URL map for load balancing?
  - id: compute.urlMaps.list
    intent: List global URL maps
    question: Which global URL maps exist in my project?
  - id: compute.urlMaps.delete
    intent: Delete a global URL map
    question: How do I delete a global URL map?
  - id: compute.urlMaps.update
    intent: Replace a global URL map
    question: How do I overwrite a global URL map with a new definition?
  - id: compute.urlMaps.patch
    intent: Patch a global URL map
    question: Can I change just the host rules of a URL map without resending the whole definition?
  - id: compute.urlMaps.get
    intent: Get a global URL map
    question: What host rules and path matchers does a URL map have?
  - id: compute.urlMaps.testIamPermissions
    intent: Check IAM permissions on a URL map
    question: What permissions does my service account have on a URL map?
  phrasing_ops: 10
  slug: google-cloud-compute-engine-url-maps-api
- baseURL: https://compute.googleapis.com
  baseurl_source: declared
  description: The Vpn Tunnels API from Google Cloud Compute Engine — 4 operation(s) for vpn tunnels.
  name: Google Cloud Compute Engine Vpn Tunnels API
  phrasing_intents:
  - id: compute.vpnTunnels.setLabels
    intent: Set labels on a VPN tunnel
    question: How do I tag a Cloud VPN tunnel with labels?
  - id: compute.vpnTunnels.get
    intent: Get a VPN tunnel
    question: What are the details of a Cloud VPN tunnel?
  - id: compute.vpnTunnels.delete
    intent: Delete a VPN tunnel
    question: How do I delete a Cloud VPN tunnel?
  - id: compute.vpnTunnels.list
    intent: List VPN tunnels in a region
    question: Which Cloud VPN tunnels exist in my region?
  - id: compute.vpnTunnels.insert
    intent: Create a Cloud VPN tunnel
    question: How do I create a Cloud VPN tunnel?
  - id: compute.vpnTunnels.aggregatedList
    intent: List VPN tunnels across all regions
    question: Can I list every Cloud VPN tunnel across all regions at once?
  phrasing_ops: 6
  slug: google-cloud-compute-engine-vpn-tunnels-api
artifact_total: 316
collections:
- collection_type: postman
  name: Google Cloud Compute Engine Google Compute Engine Disks API
  slug: postman-google-cloud-compute-engine-disks-api
- collection_type: postman
  name: Google Cloud Compute Engine Google Compute Engine Disks Firewalls API
  slug: postman-google-cloud-compute-engine-firewalls-api
- collection_type: postman
  name: Google Cloud Compute Engine Google Compute Engine Disks Instances API
  slug: postman-google-cloud-compute-engine-instances-api
- collection_type: postman
  name: Google Cloud Compute Engine Google Compute Engine Disks Networks API
  slug: postman-google-cloud-compute-engine-networks-api
- collection_type: open
  name: Google Cloud Compute Engine Google Compute Engine API
  slug: open-compute
- collection_type: open
  name: Google Cloud Compute Engine Google Compute Engine Disks API
  slug: open-google-cloud-compute-engine-disks-api
- collection_type: open
  name: Google Cloud Compute Engine Google Compute Engine Disks Firewalls API
  slug: open-google-cloud-compute-engine-firewalls-api
- collection_type: open
  name: Google Cloud Compute Engine Google Compute Engine Disks Instances API
  slug: open-google-cloud-compute-engine-instances-api
- collection_type: open
  name: Google Cloud Compute Engine Google Compute Engine Disks Networks API
  slug: open-google-cloud-compute-engine-networks-api
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-compute-engine/rules/google-cloud-compute-engine-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-compute-engine-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-compute-engine/rules/google-cloud-compute-engine-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-compute-engine-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-compute-engine/json-ld/google-cloud-compute-engine-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-compute-engine-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-compute-engine/vocabulary/google-cloud-compute-engine-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-compute-engine-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-compute-engine/data-model/google-cloud-compute-engine-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-compute-engine-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-compute-engine/cli/google-cloud-compute-engine-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-compute-engine-cli.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.cloud.google.com/compute/docs/release-notes
- group: design
  href: https://artifacts.apis.io/google-cloud-compute-engine/lifecycle/google-cloud-compute-engine-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-compute-engine-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-compute-engine/errors/google-cloud-compute-engine-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-compute-engine-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-compute-engine/conformance/google-cloud-compute-engine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-compute-engine-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-compute-engine/llms/google-cloud-compute-engine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-compute-engine-llms.txt
- group: build
  href: https://artifacts.apis.io/google-cloud-compute-engine/mcp/google-cloud-compute-engine-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-cloud-compute-engine-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-compute-engine/mcp/google-cloud-compute-engine-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-cloud-compute-engine-mcp.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-compute-engine/well-known/google-cloud-compute-engine-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-compute-engine-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-compute-engine/well-known/google-cloud-compute-engine-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-compute-engine-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-compute-engine/hosts/google-cloud-compute-engine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-compute-engine-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-compute-engine/packages/google-cloud-compute-engine-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-compute-engine-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-compute-engine/packages/google-cloud-compute-engine-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-compute-engine-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S639346758:1794446615702397
- group: commercial
  href: https://artifacts.apis.io/google-cloud-compute-engine/plans/google-cloud-compute-engine-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-compute-engine-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-compute-engine/rate-limits/google-cloud-compute-engine-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-compute-engine-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-compute-engine/finops/google-cloud-compute-engine-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-compute-engine-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-compute-engine/capabilities/google-cloud-compute-engine-capability-edges.yml
  title: Google Cloud Compute Engine Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-compute-engine-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-compute-engine/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-compute-engine/agentic-access/google-cloud-compute-engine-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-compute-engine-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-compute-engine/security/google-cloud-compute-engine-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-compute-engine-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-compute-engine/security/google-cloud-compute-engine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-compute-engine-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-compute-engine/authentication/google-cloud-compute-engine-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-compute-engine-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-compute-engine/scopes/google-cloud-compute-engine-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-compute-engine-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/compute
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/compute/docs/quickstart-linux
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/compute/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/compute/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/compute/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/compute/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-compute-engine/json-ld/compute-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/compute-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-compute-engine/terms/google-cloud-compute-engine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-compute-engine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-compute-engine/eligibility/google-cloud-compute-engine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-compute-engine-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-compute-engine/data-license/google-cloud-compute-engine-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-compute-engine-data-license.yml
created: '2026-03-13'
description: Google Cloud Compute Engine delivers virtual machines running in Google's innovative data centers and worldwide fiber network. Compute Engine VMs boot quickly, come with persistent disk storage, and deliver consistent performance. It offers predefined and custom machine types, preemptible VMs, and sole-tenant nodes for specialized workloads.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Compute Engine Finops
  primary_unit: ''
  service_category: ''
  slug: google-cloud-compute-engine-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-compute-engine.png
json_schemas:
- name: Google Compute Engine Instance
  property_count: 10
  slug: compute-instance
- name: AcceleratorTypeAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-accelerator-type-aggregated-list
- name: AcceleratorTypeList
  property_count: 6
  slug: google-cloud-compute-engine-accelerator-type-list
- name: AcceleratorType
  property_count: 10
  slug: google-cloud-compute-engine-accelerator-type
- name: AddressAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-address-aggregated-list
- name: AddressList
  property_count: 6
  slug: google-cloud-compute-engine-address-list
- name: Address
  property_count: 21
  slug: google-cloud-compute-engine-address
- name: AutoscalerAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-autoscaler-aggregated-list
- name: AutoscalerList
  property_count: 6
  slug: google-cloud-compute-engine-autoscaler-list
- name: Autoscaler
  property_count: 14
  slug: google-cloud-compute-engine-autoscaler
- name: BackendBucketAggregatedList
  property_count: 6
  slug: google-cloud-compute-engine-backend-bucket-aggregated-list
- name: BackendBucketList
  property_count: 6
  slug: google-cloud-compute-engine-backend-bucket-list
- name: BackendBucketListUsable
  property_count: 6
  slug: google-cloud-compute-engine-backend-bucket-list-usable
- name: BackendBucket
  property_count: 16
  slug: google-cloud-compute-engine-backend-bucket
- name: BackendServiceAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-backend-service-aggregated-list
- name: BackendServiceList
  property_count: 6
  slug: google-cloud-compute-engine-backend-service-list
- name: BackendServiceListUsable
  property_count: 6
  slug: google-cloud-compute-engine-backend-service-list-usable
- name: BackendService
  property_count: 52
  slug: google-cloud-compute-engine-backend-service
- name: CalendarModeAdviceRequest
  property_count: 1
  slug: google-cloud-compute-engine-calendar-mode-advice-request
- name: CalendarModeAdviceResponse
  property_count: 1
  slug: google-cloud-compute-engine-calendar-mode-advice-response
- name: CapacityAdviceRequest
  property_count: 4
  slug: google-cloud-compute-engine-capacity-advice-request
- name: CapacityAdviceResponse
  property_count: 1
  slug: google-cloud-compute-engine-capacity-advice-response
- name: CapacityHistoryRequest
  property_count: 3
  slug: google-cloud-compute-engine-capacity-history-request
- name: CapacityHistoryResponse
  property_count: 4
  slug: google-cloud-compute-engine-capacity-history-response
- name: CrossSiteNetworkList
  property_count: 8
  slug: google-cloud-compute-engine-cross-site-network-list
- name: CrossSiteNetwork
  property_count: 6
  slug: google-cloud-compute-engine-cross-site-network
- name: DeprecationStatus
  property_count: 5
  slug: google-cloud-compute-engine-deprecation-status
- name: DiskTypeAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-disk-type-aggregated-list
- name: DiskTypeList
  property_count: 6
  slug: google-cloud-compute-engine-disk-type-list
- name: DiskType
  property_count: 11
  slug: google-cloud-compute-engine-disk-type
- name: ExternalVpnGatewayList
  property_count: 7
  slug: google-cloud-compute-engine-external-vpn-gateway-list
- name: ExternalVpnGateway
  property_count: 11
  slug: google-cloud-compute-engine-external-vpn-gateway
- name: FirewallPolicyAssociation
  property_count: 6
  slug: google-cloud-compute-engine-firewall-policy-association
- name: FirewallPolicyList
  property_count: 5
  slug: google-cloud-compute-engine-firewall-policy-list
- name: FirewallPolicyRule
  property_count: 17
  slug: google-cloud-compute-engine-firewall-policy-rule
- name: FirewallPolicy
  property_count: 17
  slug: google-cloud-compute-engine-firewall-policy
- name: ForwardingRuleAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-forwarding-rule-aggregated-list
- name: ForwardingRuleList
  property_count: 6
  slug: google-cloud-compute-engine-forwarding-rule-list
- name: ForwardingRule
  property_count: 39
  slug: google-cloud-compute-engine-forwarding-rule
- name: FutureReservation
  property_count: 31
  slug: google-cloud-compute-engine-future-reservation
- name: FutureReservationsAggregatedListResponse
  property_count: 8
  slug: google-cloud-compute-engine-future-reservations-aggregated-list-response
- name: FutureReservationsListResponse
  property_count: 8
  slug: google-cloud-compute-engine-future-reservations-list-response
- name: GlobalAddressesMoveRequest
  property_count: 2
  slug: google-cloud-compute-engine-global-addresses-move-request
- name: GlobalFrontendSettingsPatchResponse
  property_count: 1
  slug: google-cloud-compute-engine-global-frontend-settings-patch-response
- name: GlobalFrontendSettings
  property_count: 7
  slug: google-cloud-compute-engine-global-frontend-settings
- name: GlobalNetworkEndpointGroupsAttachEndpointsRequest
  property_count: 1
  slug: google-cloud-compute-engine-global-network-endpoint-groups-attach-endpoints-request
- name: GlobalNetworkEndpointGroupsDetachEndpointsRequest
  property_count: 1
  slug: google-cloud-compute-engine-global-network-endpoint-groups-detach-endpoints-request
- name: GlobalSetLabelsRequest
  property_count: 2
  slug: google-cloud-compute-engine-global-set-labels-request
- name: GlobalSetPolicyRequest
  property_count: 3
  slug: google-cloud-compute-engine-global-set-policy-request
- name: GlobalVmExtensionPolicyList
  property_count: 8
  slug: google-cloud-compute-engine-global-vm-extension-policy-list
- name: GlobalVmExtensionPolicyRolloutOperationRolloutInput
  property_count: 4
  slug: google-cloud-compute-engine-global-vm-extension-policy-rollout-operation-rollout-input
- name: GlobalVmExtensionPolicy
  property_count: 13
  slug: google-cloud-compute-engine-global-vm-extension-policy
- name: HealthCheckList
  property_count: 6
  slug: google-cloud-compute-engine-health-check-list
- name: HealthCheck
  property_count: 21
  slug: google-cloud-compute-engine-health-check
- name: HealthChecksAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-health-checks-aggregated-list
- name: Host
  property_count: 11
  slug: google-cloud-compute-engine-host
- name: HostsGetVersionRequest
  property_count: 1
  slug: google-cloud-compute-engine-hosts-get-version-request
- name: HostsListResponse
  property_count: 8
  slug: google-cloud-compute-engine-hosts-list-response
- name: HttpHealthCheckList
  property_count: 6
  slug: google-cloud-compute-engine-http-health-check-list
- name: HttpHealthCheck
  property_count: 13
  slug: google-cloud-compute-engine-http-health-check
- name: HttpsHealthCheckList
  property_count: 6
  slug: google-cloud-compute-engine-https-health-check-list
- name: HttpsHealthCheck
  property_count: 13
  slug: google-cloud-compute-engine-https-health-check
- name: ImageFamilyView
  property_count: 1
  slug: google-cloud-compute-engine-image-family-view
- name: ImageList
  property_count: 6
  slug: google-cloud-compute-engine-image-list
- name: Image
  property_count: 35
  slug: google-cloud-compute-engine-image
- name: ImageView
  property_count: 1
  slug: google-cloud-compute-engine-image-view
- name: ImageViewsListResponse
  property_count: 8
  slug: google-cloud-compute-engine-image-views-list-response
- name: InstanceGroupAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-instance-group-aggregated-list
- name: InstanceGroupList
  property_count: 6
  slug: google-cloud-compute-engine-instance-group-list
- name: InstanceGroupManagerAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-instance-group-manager-aggregated-list
- name: InstanceGroupManagerList
  property_count: 6
  slug: google-cloud-compute-engine-instance-group-manager-list
- name: InstanceGroupManagerResizeRequest
  property_count: 14
  slug: google-cloud-compute-engine-instance-group-manager-resize-request
- name: InstanceGroupManagerResizeRequestsListResponse
  property_count: 6
  slug: google-cloud-compute-engine-instance-group-manager-resize-requests-list-response
- name: InstanceGroupManager
  property_count: 33
  slug: google-cloud-compute-engine-instance-group-manager
- name: InstanceGroupManagersApplyUpdatesRequest
  property_count: 4
  slug: google-cloud-compute-engine-instance-group-managers-apply-updates-request
- name: InstanceGroupManagersListPerInstanceConfigsResp
  property_count: 3
  slug: google-cloud-compute-engine-instance-group-managers-list-per-instance-configs-resp
- name: InstanceGroup
  property_count: 13
  slug: google-cloud-compute-engine-instance-group
- name: InstanceGroupsListInstances
  property_count: 6
  slug: google-cloud-compute-engine-instance-groups-list-instances
- name: InstanceGroupsSetNamedPortsRequest
  property_count: 2
  slug: google-cloud-compute-engine-instance-groups-set-named-ports-request
- name: InstanceSettings
  property_count: 4
  slug: google-cloud-compute-engine-instance-settings
- name: InstanceTemplateAggregatedList
  property_count: 6
  slug: google-cloud-compute-engine-instance-template-aggregated-list
- name: InstanceTemplateList
  property_count: 6
  slug: google-cloud-compute-engine-instance-template-list
- name: InstanceTemplate
  property_count: 10
  slug: google-cloud-compute-engine-instance-template
- name: InstantSnapshotAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-instant-snapshot-aggregated-list
- name: InstantSnapshotGroup
  property_count: 12
  slug: google-cloud-compute-engine-instant-snapshot-group
- name: InstantSnapshotList
  property_count: 6
  slug: google-cloud-compute-engine-instant-snapshot-list
- name: InstantSnapshot
  property_count: 22
  slug: google-cloud-compute-engine-instant-snapshot
- name: InterconnectAttachmentAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-interconnect-attachment-aggregated-list
- name: InterconnectAttachmentGroup
  property_count: 12
  slug: google-cloud-compute-engine-interconnect-attachment-group
- name: InterconnectAttachmentGroupsGetOperationalStatusResponse
  property_count: 2
  slug: google-cloud-compute-engine-interconnect-attachment-groups-get-operational-status-response
- name: InterconnectAttachmentGroupsListResponse
  property_count: 8
  slug: google-cloud-compute-engine-interconnect-attachment-groups-list-response
- name: InterconnectAttachmentList
  property_count: 6
  slug: google-cloud-compute-engine-interconnect-attachment-list
- name: InterconnectAttachment
  property_count: 47
  slug: google-cloud-compute-engine-interconnect-attachment
- name: InterconnectGroup
  property_count: 11
  slug: google-cloud-compute-engine-interconnect-group
- name: InterconnectGroupsListResponse
  property_count: 8
  slug: google-cloud-compute-engine-interconnect-groups-list-response
- name: InterconnectList
  property_count: 6
  slug: google-cloud-compute-engine-interconnect-list
- name: InterconnectLocationList
  property_count: 6
  slug: google-cloud-compute-engine-interconnect-location-list
- name: InterconnectLocation
  property_count: 20
  slug: google-cloud-compute-engine-interconnect-location
- name: InterconnectRemoteLocation
  property_count: 21
  slug: google-cloud-compute-engine-interconnect-remote-location
- name: Interconnect
  property_count: 38
  slug: google-cloud-compute-engine-interconnect
- name: InterconnectsGetDiagnosticsResponse
  property_count: 1
  slug: google-cloud-compute-engine-interconnects-get-diagnostics-response
- name: InterconnectsGetMacsecConfigResponse
  property_count: 2
  slug: google-cloud-compute-engine-interconnects-get-macsec-config-response
- name: LicenseCode
  property_count: 19
  slug: google-cloud-compute-engine-license-code
- name: License
  property_count: 22
  slug: google-cloud-compute-engine-license
- name: LicensesListResponse
  property_count: 5
  slug: google-cloud-compute-engine-licenses-list-response
- name: ListInstantSnapshotGroups
  property_count: 8
  slug: google-cloud-compute-engine-list-instant-snapshot-groups
- name: MachineImageList
  property_count: 6
  slug: google-cloud-compute-engine-machine-image-list
- name: MachineImage
  property_count: 21
  slug: google-cloud-compute-engine-machine-image
- name: MachineTypeAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-machine-type-aggregated-list
- name: MachineTypeList
  property_count: 6
  slug: google-cloud-compute-engine-machine-type-list
- name: MachineType
  property_count: 17
  slug: google-cloud-compute-engine-machine-type
- name: ManagedRulesetList
  property_count: 4
  slug: google-cloud-compute-engine-managed-ruleset-list
- name: ManagedRuleset
  property_count: 8
  slug: google-cloud-compute-engine-managed-ruleset
- name: NetworkAttachmentAggregatedList
  property_count: 6
  slug: google-cloud-compute-engine-network-attachment-aggregated-list
- name: NetworkAttachmentList
  property_count: 6
  slug: google-cloud-compute-engine-network-attachment-list
- name: NetworkAttachment
  property_count: 15
  slug: google-cloud-compute-engine-network-attachment
- name: NetworkEdgeSecurityServiceAggregatedList
  property_count: 8
  slug: google-cloud-compute-engine-network-edge-security-service-aggregated-list
- name: NetworkEdgeSecurityService
  property_count: 10
  slug: google-cloud-compute-engine-network-edge-security-service
- name: NetworkEndpointGroupAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-network-endpoint-group-aggregated-list
- name: NetworkEndpointGroupList
  property_count: 6
  slug: google-cloud-compute-engine-network-endpoint-group-list
- name: NetworkEndpointGroup
  property_count: 19
  slug: google-cloud-compute-engine-network-endpoint-group
- name: NetworkEndpointGroupsListEndpointsRequest
  property_count: 1
  slug: google-cloud-compute-engine-network-endpoint-groups-list-endpoints-request
- name: NetworkEndpointGroupsListNetworkEndpoints
  property_count: 5
  slug: google-cloud-compute-engine-network-endpoint-groups-list-network-endpoints
- name: NetworkFirewallPolicyAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-network-firewall-policy-aggregated-list
- name: NetworkProfile
  property_count: 10
  slug: google-cloud-compute-engine-network-profile
- name: NetworkProfilesListResponse
  property_count: 8
  slug: google-cloud-compute-engine-network-profiles-list-response
- name: NodeGroupAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-node-group-aggregated-list
- name: NodeGroupList
  property_count: 6
  slug: google-cloud-compute-engine-node-group-list
- name: NodeGroup
  property_count: 17
  slug: google-cloud-compute-engine-node-group
- name: NodeGroupsListNodes
  property_count: 6
  slug: google-cloud-compute-engine-node-groups-list-nodes
- name: NodeTemplateAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-node-template-aggregated-list
- name: NodeTemplateList
  property_count: 6
  slug: google-cloud-compute-engine-node-template-list
- name: NodeTemplate
  property_count: 16
  slug: google-cloud-compute-engine-node-template
- name: NodeTypeAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-node-type-aggregated-list
- name: NodeTypeList
  property_count: 6
  slug: google-cloud-compute-engine-node-type-list
- name: NodeType
  property_count: 13
  slug: google-cloud-compute-engine-node-type
- name: OperationAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-operation-aggregated-list
- name: OperationList
  property_count: 6
  slug: google-cloud-compute-engine-operation-list
- name: Operation
  property_count: 28
  slug: google-cloud-compute-engine-operation
- name: OrganizationSecurityPoliciesListAssociationsResponse
  property_count: 2
  slug: google-cloud-compute-engine-organization-security-policies-list-associations-response
- name: PacketMirroringAggregatedList
  property_count: 7
  slug: google-cloud-compute-engine-packet-mirroring-aggregated-list
- name: PacketMirroringList
  property_count: 6
  slug: google-cloud-compute-engine-packet-mirroring-list
- name: PacketMirroring
  property_count: 13
  slug: google-cloud-compute-engine-packet-mirroring
- name: Policy
  property_count: 4
  slug: google-cloud-compute-engine-policy
- name: PreviewFeatureList
  property_count: 7
  slug: google-cloud-compute-engine-preview-feature-list
- name: PreviewFeature
  property_count: 9
  slug: google-cloud-compute-engine-preview-feature
- name: Project
  property_count: 15
  slug: google-cloud-compute-engine-project
- name: ProjectView
  property_count: 1
  slug: google-cloud-compute-engine-project-view
- name: PublicDelegatedPrefixList
  property_count: 6
  slug: google-cloud-compute-engine-public-delegated-prefix-list
- name: PublicDelegatedPrefix
  property_count: 18
  slug: google-cloud-compute-engine-public-delegated-prefix
- name: RegionAddressesMoveRequest
  property_count: 2
  slug: google-cloud-compute-engine-region-addresses-move-request
- name: RegionSetLabelsRequest
  property_count: 2
  slug: google-cloud-compute-engine-region-set-labels-request
- name: RegionSetPolicyRequest
  property_count: 3
  slug: google-cloud-compute-engine-region-set-policy-request
- name: SecurityPolicyAssociation
  property_count: 7
  slug: google-cloud-compute-engine-security-policy-association
- name: SecurityPolicyList
  property_count: 5
  slug: google-cloud-compute-engine-security-policy-list
- name: SecurityPolicyRule
  property_count: 11
  slug: google-cloud-compute-engine-security-policy-rule
- name: SecurityPolicy
  property_count: 20
  slug: google-cloud-compute-engine-security-policy
- name: TargetReference
  property_count: 1
  slug: google-cloud-compute-engine-target-reference
- name: TestPermissionsRequest
  property_count: 1
  slug: google-cloud-compute-engine-test-permissions-request
- name: TestPermissionsResponse
  property_count: 1
  slug: google-cloud-compute-engine-test-permissions-response
- name: VmExtensionPolicyAggregatedListResponse
  property_count: 8
  slug: google-cloud-compute-engine-vm-extension-policy-aggregated-list-response
- name: XpnHostList
  property_count: 6
  slug: google-cloud-compute-engine-xpn-host-list
- name: ZoneSetPolicyRequest
  property_count: 3
  slug: google-cloud-compute-engine-zone-set-policy-request
jsonld:
- class_count: 11
  name: Compute Context
  property_count: 3
  slug: compute-context
- class_count: 120
  name: Google Cloud Compute Engine Context
  property_count: 297
  slug: google-cloud-compute-engine-context
layout: provider
mcp_servers:
- description: Remote MCP server at compute.googleapis.com requiring OAuth; 29 tools listed.
  name: Google Cloud Compute Engine remote MCP server
  slug: google-cloud-compute-engine-remote-mcp-server
modified: '2026-05-19'
name: Google Cloud Compute Engine
nav: Providers
network: true
overview: 'Google Cloud Compute Engine publishes 111 API contracts, indexed on the [APIs.io](https://apis.io/) network as 131 APIs, including Disks API, Firewalls API, Instances API, and 128 more. Tagged areas include Compute, Google Cloud, Infrastructure-as-a-Service, Infrastructure, and Virtual Machines.


  The Google Cloud Compute Engine catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Cloud Compute Engine''s developer surface includes CLI, sandbox, authentication, developer portal, getting-started guide, documentation, pricing, and 40 more developer resources.'
plans:
- name: Google Cloud Compute Engine Plans Pricing
  plan_count: 0
  slug: google-cloud-compute-engine-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: Google Cloud Compute Engine Rate Limits
  slug: google-cloud-compute-engine-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Compute Engine — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-compute-engine-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Google Cloud Compute Engine API Rules
  rule_count: 65
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 7
  slug: google-cloud-compute-engine-rules
scopes:
- name: Google Cloud Compute Engine Scopes
  scope_count: 6
  slug: google-cloud-compute-engine-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.07
  coverage:
    artifact_dirs: 41
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 82.9
    developer_ergonomics: 70.9
    discoverability: 90.0
    operational_transparency: 64.3
  previous_composite: 67.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 131
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-compute-engine/google-cloud-compute-engine-2026-06-20T182054.png
security:
- kind: authentication
  name: Google Cloud Compute Engine Authentication
  slug: google-cloud-compute-engine-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Compute Engine Domain Security
  slug: google-cloud-compute-engine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Compute Engine Vulnerability Disclosure
  slug: google-cloud-compute-engine-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-compute-engine
tags:
- Compute
- Google Cloud
- Infrastructure-as-a-Service
- Infrastructure
- Virtual Machines
website: https://www.google.com/
---
