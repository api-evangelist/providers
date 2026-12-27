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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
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
  score: 35.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The apps API from Replicated — 17 operation(s) for apps.
  name: Replicated Apps API
  phrasing_intents:
  - id: createApp
    intent: Create an app
    question: How do I create a new app for my team?
  - id: getAppProperties
    intent: Get an app's details
    question: What metadata and channels does an app have?
  - id: deleteApp
    intent: Delete an app
    question: How do I delete an app and all its resources?
  - id: setBuiltinLicenseFieldOverride
    intent: Override a built-in license field
    question: How do I override a built-in license field with a custom value?
  - id: deleteBuiltinLicenseFieldOverride
    intent: Remove a built-in license field override
    question: How do I clear an override on a built-in license field?
  - id: listBuiltinLicenseFields
    intent: List built-in license fields with overrides
    question: Which built-in license fields does my app have, with overrides applied?
  - id: deleteBuiltinLicenseFieldsOverrides
    intent: Clear all built-in license field overrides
    question: How do I clear every built-in license field override and revert to defaults?
  - id: listAppCustomerInstances
    intent: Export customer instances for an app
    question: How do I export all customer instances of an app as CSV or JSON?
  phrasing_ops: 23
  slug: replicated-apps-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The channelReleases API from Replicated — 7 operation(s) for channelreleases.
  name: Replicated Channel Releases API
  phrasing_intents:
  - id: channelReleaseAirgapBundleURL
    intent: Get an airgap bundle download URL
    question: Where do I download the airgap bundle for the active release on a channel?
  - id: channelReleaseAirgapBuild
    intent: Build an airgap bundle for a release
    question: How do I build an airgap bundle for a release in a channel?
  - id: channelReleaseAirgapCancel
    intent: Cancel an airgap build
    question: Can I stop an airgap bundle build that is still in progress?
  - id: channelReleaseAirgapStatus
    intent: Check an airgap build's status
    question: Is the airgap bundle build for a release finished yet?
  - id: getChannelReleaseInstallCommands
    intent: Get install commands for a release
    question: What install commands does a specific channel release need?
  - id: updateChannelRelease
    intent: Update a channel release's properties
    question: How do I change the version label or release notes on a channel release?
  - id: listChannelReleases
    intent: List releases for an app channel
    question: Which releases exist in a channel, and what are their statuses?
  phrasing_ops: 7
  slug: replicated-channelreleases-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The channels API from Replicated — 7 operation(s) for channels.
  name: Replicated Channels API
  phrasing_intents:
  - id: createChannel
    intent: Create a channel for an app
    question: How do I create a new channel for my KOTS app?
  - id: getChannelProperties
    intent: Get a channel's details
    question: What are the properties of a specific channel?
  - id: updateChannel
    intent: Replace a channel's properties
    question: How do I rename an existing channel or change its description?
  - id: archiveChannel
    intent: Archive a channel
    question: How do I archive a channel so it can't receive new releases?
  - id: patchChannel
    intent: Partially update a channel
    question: Can I change just a channel's icon without resending everything?
  - id: getChannelAdoptionReport
    intent: Get a channel's version adoption report
    question: How quickly are customers upgrading to new releases in a channel?
  - id: deleteChannel
    intent: Permanently delete a channel
    question: How do I permanently remove a channel from the database?
  - id: getEmbeddedClusterRelease
    intent: Download an embedded cluster release
    question: How do I download the embedded cluster release for a channel?
  phrasing_ops: 10
  slug: replicated-channels-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The clusterAddons API from Replicated — 3 operation(s) for clusteraddons.
  name: Replicated Cluster Addons API
  phrasing_intents:
  - id: listClusterAddons
    intent: List addons on a cluster
    question: Which addons are installed on my cluster?
  - id: createClusterAddonObjectStore
    intent: Add an object store addon to a cluster
    question: How do I add an S3-style object store to a cluster?
  - id: deleteClusterAddon
    intent: Remove an addon from a cluster
    question: How do I remove an addon from a cluster?
  phrasing_ops: 3
  slug: replicated-clusteraddons-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The clusters API from Replicated — 18 operation(s) for clusters.
  name: Replicated Clusters API
  phrasing_intents:
  - id: listClusterUsage
    intent: List cluster version usage
    question: Which Kubernetes versions are my customers running?
  - id: createCluster
    intent: Create a test cluster
    question: How do I spin up a test cluster for a customer?
  - id: getClusterFilters
    intent: List filters for test clusters
    question: What filters can I apply when listing test clusters?
  - id: listClusterQuotas
    intent: List cluster quotas
    question: What cluster quotas are set on my account?
  - id: getClusterStats
    intent: Get test cluster stats
    question: How many test clusters do I have?
  - id: listClusterVersions
    intent: List test cluster versions
    question: Which test cluster versions are available?
  - id: getCluster
    intent: Get a test cluster
    question: How do I see the details of one test cluster?
  - id: deleteCluster
    intent: Delete a test cluster
    question: How do I tear down a test cluster?
  phrasing_ops: 19
  slug: replicated-clusters-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The cmx API from Replicated — 5 operation(s) for cmx.
  name: Replicated Cmx API
  phrasing_intents:
  - id: listCMXHistory
    intent: List CMX usage history
    question: Who has used CMX on my VMs and clusters recently?
  - id: listCMXQuotas
    intent: List CMX quotas
    question: What CMX quotas are set for my account?
  - id: getCMXStats
    intent: Get CMX usage stats
    question: How much CMX have I used overall?
  - id: getUserPublicKeys
    intent: List public keys for the authenticated user
    question: Which SSH public keys are on file for my user?
  - id: addUserPublicKey
    intent: Add a public key for the authenticated user
    question: How do I add an SSH public key to my user?
  - id: deleteUserPublicKey
    intent: Delete a public key for the authenticated user
    question: How do I remove an SSH public key from my user?
  phrasing_ops: 6
  slug: replicated-cmx-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The customers API from Replicated — 11 operation(s) for customers.
  name: Replicated Customers API
  phrasing_intents:
  - id: downloadLicense
    intent: Download a customer's license as YAML
    question: How do I get the YAML license file for a customer's KOTS install?
  - id: listAppCustomers
    intent: List customers for an app
    question: Which customers have licenses for a given app?
  - id: listPendingTrials
    intent: List trial signups for an app
    question: Who has signed up for a trial of my app?
  - id: createCustomer
    intent: Create a customer and license
    question: How do I create a new customer with a license for my app?
  - id: getCustomerEntitlements
    intent: Get a customer's entitlements
    question: What entitlements are assigned to a customer?
  - id: getCustomer
    intent: Get a customer's details
    question: What metadata and license does a customer have?
  - id: updateCustomer
    intent: Replace a customer's details and license
    question: How do I change a customer's license type and expiration?
  - id: deleteCustomer
    intent: Permanently delete a customer
    question: Can I permanently delete a customer's data?
  phrasing_ops: 14
  slug: replicated-customers-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The enterprisePortal API from Replicated — 27 operation(s) for enterpriseportal.
  name: Replicated Enterprise Portal API
  phrasing_intents:
  - id: getEnterprisePortalAccess
    intent: Get the app's download portal access settings
    question: Is the download portal enabled for my app?
  - id: updateEnterprisePortalAccess
    intent: Update the app's download portal access settings
    question: How do I disable the download portal for my app?
  - id: getEnterprisePortalBranding
    intent: Get the app's enterprise portal branding
    question: What logo and colors are shown in my app's enterprise portal?
  - id: updateEnterprisePortalBranding
    intent: Update the app's enterprise portal branding
    question: How do I change the logo and colors in my enterprise portal?
  - id: acknowledgeContentTemplateUpdates
    intent: Mark enterprise portal content updates as reviewed
    question: How do I clear the pending content template update notice for the current user?
  - id: updateEnterprisePortalContentSettings
    intent: Update enterprise portal content settings
    question: How do I hide unmatched content versions in the enterprise portal?
  - id: createContentVersionPin
    intent: Pin a release version to an enterprise portal branch
    question: How do I pin a release version label to an existing content branch?
  - id: deleteContentVersion
    intent: Delete an enterprise portal content version
    question: How do I remove a content version and its pages from the enterprise portal?
  phrasing_ops: 36
  slug: replicated-enterpriseportal-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The externalRegistries API from Replicated — 6 operation(s) for externalregistries.
  name: Replicated External Registries API
  phrasing_intents:
  - id: listExternalRegistries
    intent: List external registries
    question: Which external registries are configured for my team?
  - id: createExternalRegistry
    intent: Add an external registry
    question: How do I add a private registry so apps can pull images from it?
  - id: getECRIAMConfig
    intent: Get ECR IAM config
    question: How does my team pull from ECR using OIDC?
  - id: externalRegistryLogs
    intent: Get external registry logs
    question: Where can I see the logs for an external registry?
  - id: testExternalRegistry
    intent: Test an external registry
    question: How do I test pulling an image from an external registry before saving it?
  - id: updateExternalRegistry
    intent: Update an external registry
    question: How do I change the endpoint or username of an external registry?
  - id: deleteExternalRegistry
    intent: Delete an external registry
    question: How do I remove an external registry?
  phrasing_ops: 7
  slug: replicated-externalregistries-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The instances API from Replicated — 10 operation(s) for instances.
  name: Replicated Instances API
  phrasing_intents:
  - id: getCustomerInstanceRunningImages
    intent: List images running on a customer instance
    question: Which container images are currently running on a customer's instance?
  - id: getCustomerInstanceScan
    intent: Get security scan summaries for an instance
    question: What security vulnerabilities have been found across the images in a customer instance?
  - id: triggerCustomerInstanceScan
    intent: Trigger a security scan for an image
    question: How do I get a security scan run on an image that has no SBOM?
  - id: getCustomerInstanceTags
    intent: Get tags on a customer instance
    question: What tags are applied to a customer's instance?
  - id: updateCustomerInstanceTags
    intent: Set or remove tags on an instance
    question: How do I tag a customer instance for filtering?
  - id: listCustomerInstances
    intent: List a customer's instances
    question: Which instances has a customer deployed for my app?
  - id: getInstanceTagSchema
    intent: Get the tag schema for an app
    question: What tag keys and values exist across all instances of an app?
  - id: getCustomerInstancesTagsBulk
    intent: Get tags for several instances
    question: Can I fetch the tags for a batch of customer instances in one call?
  phrasing_ops: 11
  slug: replicated-instances-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The networks API from Replicated — 3 operation(s) for networks.
  name: Replicated Networks API
  phrasing_intents:
  - id: getNetwork
    intent: Get a test network
    question: What is the status of a test network?
  - id: updateNetwork
    intent: Update a test network's policy or report collection
    question: Can I change the policy or report collection settings of a test network?
  - id: listNetworks
    intent: List test networks
    question: Which test networks exist?
  phrasing_ops: 3
  slug: replicated-networks-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The notifications API from Replicated — 10 operation(s) for notifications.
  name: Replicated Notifications API
  phrasing_intents:
  - id: resendVerificationEmail
    intent: Resend a verification email to a user
    question: How do I get a user's verification email resent?
  - id: verifyEmail
    intent: Verify an email address with a code
    question: How do I confirm an email address using the verification code?
  - id: retryNotificationEvent
    intent: Retry a failed notification event
    question: How do I retry a notification event that failed?
  - id: searchNotificationEventTypes
    intent: Search notification event types
    question: What event types can I subscribe to?
  - id: listNotificationEvents
    intent: List notification delivery events
    question: Which notifications failed to deliver?
  - id: createNotificationSubscription
    intent: Create a notification subscription
    question: How do I subscribe an email address to notifications?
  - id: getNotificationSubscription
    intent: Get a notification subscription
    question: What events and webhook does a notification subscription send?
  - id: updateNotificationSubscription
    intent: Update a notification subscription
    question: How do I change the webhook URL of an existing subscription?
  phrasing_ops: 12
  slug: replicated-notifications-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The policy API from Replicated — 3 operation(s) for policy.
  name: Replicated Policy API
  phrasing_intents:
  - id: listPolicies
    intent: List RBAC policies
    question: Which role-based access policies are defined in my team?
  - id: createPolicy
    intent: Create an RBAC policy
    question: How do I define a new role-based access policy?
  - id: getPolicy
    intent: Get an RBAC policy
    question: What does a particular RBAC policy define?
  - id: updatePolicy
    intent: Update an RBAC policy
    question: How do I change the definition of an existing RBAC policy?
  - id: deletePolicy
    intent: Delete an RBAC policy
    question: How do I remove a role-based access policy?
  phrasing_ops: 5
  slug: replicated-policy-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The registry API from Replicated — 1 operation(s) for registry.
  name: Replicated Registry API
  phrasing_intents:
  - id: getRegistryEgressSummary
    intent: Summarize registry egress totals
    question: How much registry egress has my app used?
  phrasing_ops: 1
  slug: replicated-registry-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The releases API from Replicated — 13 operation(s) for releases.
  name: Replicated Releases API
  phrasing_intents:
  - id: demoteChannelRelease
    intent: Demote a release from a channel
    question: How do I stop new installations from picking a release by demoting it from a channel?
  - id: unDemoteChannelRelease
    intent: Restore a demoted release to a channel
    question: How do I bring a demoted release back into a channel?
  - id: createRelease
    intent: Create a new release for an app
    question: How do I create a new release for my Kots app?
  - id: draftRelease
    intent: Draft a release for an app
    question: How do I start a new release draft for an app?
  - id: getRelease
    intent: Get an app release by sequence
    question: What spec and status does a particular release have?
  - id: updateRelease
    intent: Update a release's spec
    question: How do I change the spec of a release that hasn't been promoted yet?
  - id: reportCompatibilityResult
    intent: Report compatibility test results for a release
    question: How do I record that a release passed or failed compatibility testing?
  - id: getReleaseExposure
    intent: Count instances and customers running a release
    question: How many customers are running a particular release?
  phrasing_ops: 14
  slug: replicated-releases-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The team API from Replicated — 11 operation(s) for team.
  name: Replicated Team API
  phrasing_intents:
  - id: listAppImages
    intent: List registry images for an app
    question: Which registry images are published for my app?
  - id: deleteAppImages
    intent: Delete registry images for an app
    question: How do I remove old registry images from an app?
  - id: getTeam
    intent: Get the current team
    question: Which team am I signed in to?
  - id: updateTeamDefaultApp
    intent: Set or clear the team's default app
    question: How do I make one app the default for my team?
  - id: createInvite
    intent: Invite a user to the team
    question: How do I invite a teammate to my team?
  - id: deleteInvite
    intent: Delete a pending team invite
    question: How do I withdraw a pending team invite?
  - id: updatePendingInvite
    intent: Update a pending team invite
    question: Can I change the permissions on an invite that hasn't been accepted yet?
  - id: getTeamMember
    intent: Get a team member
    question: What are the details of a specific team member?
  phrasing_ops: 12
  slug: replicated-team-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The telemetry API from Replicated — 3 operation(s) for telemetry.
  name: Replicated Telemetry API
  phrasing_intents:
  - id: postCliTelemetryError
    intent: Record a failed CLI command's error
    question: How do I log a detailed error from a failed CLI command?
  - id: postCliTelemetryEvent
    intent: Record a CLI command execution
    question: How do I log a CLI command's exit code and duration?
  - id: postCliTelemetryStats
    intent: Record CLI stats for a command run
    question: How can I count Helm charts and manifests a CLI command processed?
  phrasing_ops: 3
  slug: replicated-telemetry-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The user API from Replicated — 2 operation(s) for user.
  name: Replicated User API
  phrasing_intents:
  - id: createUserApiToken
    intent: Create an API token for the current user
    question: How do I generate an API token for my own account?
  - id: removeUserApiToken
    intent: Delete an API token
    question: How do I revoke an API token I created?
  - id: listUserApiTokens
    intent: List API tokens for the current user
    question: Which API tokens have I created?
  phrasing_ops: 3
  slug: replicated-user-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The vmAddons API from Replicated — 1 operation(s) for vmaddons.
  name: Replicated vmAddons API
  phrasing_intents:
  - id: deleteVMAddon
    intent: Remove an addon from a VM
    question: How do I remove an addon from a VM?
  phrasing_ops: 1
  slug: replicated-vmaddons-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The vms API from Replicated — 8 operation(s) for vms.
  name: Replicated Vms API
  phrasing_intents:
  - id: createVM
    intent: Create a test VM
    question: How do I spin up a disposable test VM for a demo?
  - id: listVMVersions
    intent: List test VM versions
    question: Which test VM versions are available?
  - id: getVM
    intent: Get a test VM
    question: What instance type and disk size does a test VM have?
  - id: deleteVM
    intent: Delete a test VM
    question: How do I tear down a test VM?
  - id: createVMPort
    intent: Expose a port on a test VM
    question: How do I expose a port on a test VM so I can reach it?
  - id: listVMPorts
    intent: List exposed ports on a test VM
    question: Which ports are exposed on a test VM?
  - id: updateVMTags
    intent: Update tags on a test VM
    question: How do I retag a test VM?
  - id: updateVMTTL
    intent: Update a test VM's TTL
    question: How do I extend how long a test VM stays alive?
  phrasing_ops: 9
  slug: replicated-vms-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The Custom Hostnames API from Replicated — 4 operation(s) for custom hostnames.
  name: Replicated Custom Hostnames API
  phrasing_intents:
  - id: createCustomHostname
    intent: Add a custom hostname to an app
    question: How do I point my own domain at the download portal for an app?
  - id: deleteCustomHostname
    intent: Remove a custom hostname from an app
    question: How do I stop using a custom hostname on an app?
  - id: setDefaultHostname
    intent: Make a custom hostname the default
    question: How do I make a custom hostname the default for a channel?
  - id: unsetDefaultHostname
    intent: Stop using a custom hostname as the default
    question: How do I stop the default custom hostname from being used?
  - id: listCustomHostnames
    intent: List an app's custom hostnames
    question: Which custom hostnames are configured for an app?
  phrasing_ops: 5
  slug: replicated-custom-hostnames-api
- baseURL: https://api.replicated.com/vendor/v3
  baseurl_source: declared
  description: The support Bundle API from Replicated — 14 operation(s) for support bundle.
  name: Replicated support Bundle API
  phrasing_intents:
  - id: getSupportBundleCommand
    intent: Get a command to collect an app's support bundle
    question: How do I collect a support bundle for an app from the command line?
  - id: getSupportBundleUploadURL
    intent: Get a presigned URL to upload a support bundle
    question: How do I upload a support bundle to Replicated?
  - id: getSupportBundle
    intent: Get a support bundle's analysis results
    question: What insights and file tree does a support bundle analysis return?
  - id: deleteSupportBundle
    intent: Delete a support bundle
    question: How do I permanently remove a support bundle?
  - id: analyzeSupportBundle
    intent: Re-run analysis on a support bundle
    question: Can I re-trigger the analysis of a support bundle I already uploaded?
  - id: downloadSupportBundle
    intent: Download a support bundle
    question: How do I download a support bundle I uploaded?
  - id: getEvents
    intent: Get Kubernetes events from a support bundle
    question: What Kubernetes events were recorded in a support bundle?
  - id: getFiles
    intent: Get specific files from a support bundle
    question: How do I extract logs or config files from a support bundle?
  phrasing_ops: 15
  slug: replicated-support-bundle-api
artifact_total: 78
asyncapis:
- description: ''
  name: Replicated Notifications Webhooks
  slug: replicated-notifications-webhooks
collections:
- collection_type: postman
  name: Vendor API V3 apps API
  slug: postman-replicated-apps-api
- collection_type: postman
  name: Vendor API V3 apps channelReleases API
  slug: postman-replicated-channelreleases-api
- collection_type: postman
  name: Vendor API V3 apps channels API
  slug: postman-replicated-channels-api
- collection_type: postman
  name: Vendor API V3 apps clusterAddons API
  slug: postman-replicated-clusteraddons-api
- collection_type: postman
  name: Vendor API V3 apps clusters API
  slug: postman-replicated-clusters-api
- collection_type: postman
  name: Vendor API V3 apps cmx API
  slug: postman-replicated-cmx-api
- collection_type: postman
  name: Vendor API V3 apps customers API
  slug: postman-replicated-customers-api
- collection_type: postman
  name: Vendor API V3 apps customHostnames API
  slug: postman-replicated-customhostnames-api
- collection_type: postman
  name: Vendor API V3 apps enterprisePortal API
  slug: postman-replicated-enterpriseportal-api
- collection_type: postman
  name: Vendor API V3 apps externalRegistries API
  slug: postman-replicated-externalregistries-api
- collection_type: postman
  name: Vendor API V3 apps instances API
  slug: postman-replicated-instances-api
- collection_type: postman
  name: Vendor API V3 apps networks API
  slug: postman-replicated-networks-api
- collection_type: postman
  name: Vendor API V3 apps notifications API
  slug: postman-replicated-notifications-api
- collection_type: postman
  name: Vendor API V3 apps policy API
  slug: postman-replicated-policy-api
- collection_type: postman
  name: Vendor API V3 apps registry API
  slug: postman-replicated-registry-api
- collection_type: postman
  name: Vendor API V3 apps releases API
  slug: postman-replicated-releases-api
- collection_type: postman
  name: Vendor API V3 apps supportBundle API
  slug: postman-replicated-supportbundle-api
- collection_type: postman
  name: Vendor API V3 apps team API
  slug: postman-replicated-team-api
- collection_type: postman
  name: Vendor API V3 apps telemetry API
  slug: postman-replicated-telemetry-api
- collection_type: postman
  name: Vendor API V3 apps user API
  slug: postman-replicated-user-api
- collection_type: postman
  name: Vendor API V3 apps vmAddons API
  slug: postman-replicated-vmaddons-api
- collection_type: postman
  name: Vendor API V3 apps vms API
  slug: postman-replicated-vms-api
- collection_type: open
  name: Vendor API V3 apps API
  slug: open-replicated-apps-api
- collection_type: open
  name: Vendor API V3 apps channelReleases API
  slug: open-replicated-channelreleases-api
- collection_type: open
  name: Vendor API V3 apps channels API
  slug: open-replicated-channels-api
- collection_type: open
  name: Vendor API V3 apps clusterAddons API
  slug: open-replicated-clusteraddons-api
- collection_type: open
  name: Vendor API V3 apps clusters API
  slug: open-replicated-clusters-api
- collection_type: open
  name: Vendor API V3 apps cmx API
  slug: open-replicated-cmx-api
- collection_type: open
  name: Vendor API V3 apps customers API
  slug: open-replicated-customers-api
- collection_type: open
  name: Vendor API V3 apps customHostnames API
  slug: open-replicated-customhostnames-api
- collection_type: open
  name: Vendor API V3 apps enterprisePortal API
  slug: open-replicated-enterpriseportal-api
- collection_type: open
  name: Vendor API V3 apps externalRegistries API
  slug: open-replicated-externalregistries-api
- collection_type: open
  name: Vendor API V3 apps instances API
  slug: open-replicated-instances-api
- collection_type: open
  name: Vendor API V3 apps networks API
  slug: open-replicated-networks-api
- collection_type: open
  name: Vendor API V3 apps notifications API
  slug: open-replicated-notifications-api
- collection_type: open
  name: Vendor API V3 apps policy API
  slug: open-replicated-policy-api
- collection_type: open
  name: Vendor API V3 apps registry API
  slug: open-replicated-registry-api
- collection_type: open
  name: Vendor API V3 apps releases API
  slug: open-replicated-releases-api
- collection_type: open
  name: Vendor API V3 apps supportBundle API
  slug: open-replicated-supportbundle-api
- collection_type: open
  name: Vendor API V3 apps team API
  slug: open-replicated-team-api
- collection_type: open
  name: Vendor API V3 apps telemetry API
  slug: open-replicated-telemetry-api
- collection_type: open
  name: Vendor API V3 apps user API
  slug: open-replicated-user-api
- collection_type: open
  name: Vendor API V3 apps vmAddons API
  slug: open-replicated-vmaddons-api
- collection_type: open
  name: Vendor API V3 apps vms API
  slug: open-replicated-vms-api
common:
- group: commercial
  href: https://artifacts.apis.io/replicated/plans/replicated-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/replicated-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.replicated.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/replicated/capabilities/replicated-capability-edges.yml
  title: Replicated Business Capability Map
  type: CapabilityMap
  url: capabilities/replicated-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/replicated/overlays/replicated-vendor-api-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/replicated-vendor-api-v3-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/replicated/overview
- group: company
  title: ''
  type: Website
  url: https://replicated.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.replicated.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.replicated.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.replicated.com/reference/vendor-api-using
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.replicated.com/vendor/quick-start
- group: operate
  title: ''
  type: Support
  url: https://community.replicated.com
- group: company
  title: ''
  type: Blog
  url: https://www.replicated.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/replicatedhq
- group: commercial
  title: ''
  type: Pricing
  url: https://replicated.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://vendor.replicated.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://replicated.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://replicated.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.replicated.com
- group: operate
  href: https://artifacts.apis.io/replicated/changelog/replicated-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/replicated-changelog.yml
- group: auth
  href: https://artifacts.apis.io/replicated/authentication/replicated-authentication.yml
  title: ''
  type: Authentication
  url: authentication/replicated-authentication.yml
- group: build
  href: https://artifacts.apis.io/replicated/packages/replicated-packages.yml
  title: ''
  type: Packages
  url: packages/replicated-packages.yml
- group: build
  href: https://artifacts.apis.io/replicated/packages/replicated-packages.yml
  title: ''
  type: SDKs
  url: packages/replicated-packages.yml
- group: build
  href: https://artifacts.apis.io/replicated/cli/replicated-cli.yml
  title: ''
  type: CLI
  url: cli/replicated-cli.yml
- group: agent
  href: https://artifacts.apis.io/replicated/mcp/replicated-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/replicated-mcp.yml
- group: agent
  href: https://artifacts.apis.io/replicated/llms/replicated-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/replicated-llms.txt
- group: agent
  href: https://artifacts.apis.io/replicated/well-known/replicated-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/replicated-well-known.yml
- group: auth
  href: https://artifacts.apis.io/replicated/well-known/replicated-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/replicated-security.txt
- group: design
  href: https://artifacts.apis.io/replicated/conventions/replicated-conventions.yml
  title: ''
  type: Conventions
  url: conventions/replicated-conventions.yml
- group: design
  href: https://artifacts.apis.io/replicated/errors/replicated-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/replicated-problem-types.yml
- group: design
  href: https://artifacts.apis.io/replicated/lifecycle/replicated-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/replicated-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/replicated/lifecycle/replicated-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/replicated-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/replicated/conformance/replicated-conformance.yml
  title: ''
  type: Conformance
  url: conformance/replicated-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.replicated.com/security
- group: design
  href: https://artifacts.apis.io/replicated/data-model/replicated-data-model.yml
  title: ''
  type: DataModel
  url: data-model/replicated-data-model.yml
- group: auth
  href: https://artifacts.apis.io/replicated/security/replicated-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/replicated-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/replicated/security/replicated-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/replicated-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.replicated.com/security
- group: auth
  href: https://artifacts.apis.io/replicated/security/replicated-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/replicated-trust-center.yml
- group: design
  href: https://artifacts.apis.io/replicated/asyncapi/replicated-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/replicated-notifications-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/replicated/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/replicated/terms/replicated-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/replicated-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/replicated/privacy/replicated-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/replicated-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/replicated/compliance/replicated-compliance.yml
  title: ''
  type: Attestations
  url: compliance/replicated-compliance.yml
- group: other
  href: https://artifacts.apis.io/replicated/eligibility/replicated-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/replicated-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/replicated/data-license/replicated-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/replicated-data-license.yml
created: '2026-07-17'
description: Replicated is a commercial software distribution platform that lets independent software vendors (ISVs) deliver and manage modern applications into complex, customer-controlled environments — including on-prem, self-hosted, and air-gapped networks with little or no outbound internet access. The platform spans the Vendor Portal, the Replicated CLI, Embedded Cluster and KOTS installers, the Enterprise Portal for end customers, a proxy registry, the Compatibility Matrix (CMX) for ephemeral test clusters/VMs, preflight checks, support bundles, and instance telemetry. Its Vendor API v3 (api.replicated.com/vendor/v3) exposes 217 operations across apps, channels, releases, customers, licenses, clusters, VMs, registries, and event notifications, secured with token auth. Replicated is backed by Amplify Partners and is SOC 2 / CSA STAR attested.
finops:
- has_sources: true
  method: derived
  name: Replicated Finops
  primary_unit: platform + license
  service_category: ''
  slug: replicated-finops
  template: false
image: https://www.replicated.com/images/replicated-logo.png
layout: provider
modified: '2026-10-06'
name: Replicated
nav: Providers
network: true
overview: 'Replicated publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Apps API, Channel Releases API, Channels API, and 19 more. Tagged areas include Company, Developer Tools, Software Distribution, Kubernetes, and On-Premises.


  The Replicated catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Replicated''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 38 more developer resources.'
plans:
- name: Replicated Plans Pricing
  plan_count: 4
  slug: replicated-plans-pricing
- name: Replicated Price Estimates
  plan_count: 0
  slug: replicated-price-estimates
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Replicated API Rules
  rule_count: 59
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 13
  slug: replicated-rules
score:
  band: exemplar
  composite: 71.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 65.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.46
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 58.4
    developer_ergonomics: 75.0
    discoverability: 73.2
    operational_transparency: 57.1
  previous_composite: 71.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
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
    score: 33.3
screenshot: https://apis.io/screenshots/replicated/replicated-2026-08-17T081526.png
security:
- kind: authentication
  name: Replicated Authentication
  slug: replicated-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Replicated Domain Security
  slug: replicated-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Replicated Vulnerability Disclosure
  slug: replicated-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Replicated Trust Center
  slug: replicated-trust-center
  summary_line: SOC 2, CSA STAR
skill_count: 3
skills:
- name: Provision a Compatibility Matrix (CMX) cluster
  slug: replicated-cmx-cluster
  url: https://artifacts.apis.io/replicated/skills/replicated-cmx-cluster.md
- name: Create a Replicated customer and download its license
  slug: replicated-customer-license
  url: https://artifacts.apis.io/replicated/skills/replicated-customer-license.md
- name: Create and promote a Replicated release
  slug: replicated-release-and-promote
  url: https://artifacts.apis.io/replicated/skills/replicated-release-and-promote.md
slug: replicated
tags:
- Company
- Developer Tools
- Software Distribution
- Kubernetes
- On-Premises
- Application Delivery
- Air Gap
- Licensing
website: https://replicated.com
---
