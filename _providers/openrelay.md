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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'OpenAI-compatible chat completions API (POST /v1/chat/completions) and, for supporting models, an Anthropic-compatible Messages API (POST /v1/messages). Drop-in: point the official OpenAI SDKs at the '
  name: OpenRelay Inference API
  slug: openrelay-inference-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: 'The signed-in user: profile, memberships, and first-time onboarding.'
  name: OpenRelay Account API
  phrasing_intents:
  - id: getMe
    intent: Get my user profile and org memberships
    question: Which organizations do I belong to, and what is my profile?
  - id: listMyInvites
    intent: List pending organization invites
    question: Do I have any pending invites to organizations?
  - id: acceptOrgInvite
    intent: Accept an organization invite
    question: How do I accept an invite to an organization?
  - id: declineOrgInvite
    intent: Decline an organization invite
    question: Can I decline an organization invite without joining?
  - id: updateProfile
    intent: Update my user profile
    question: Can I change my full name or avatar?
  - id: bootstrap
    intent: Create my profile and first organization
    question: How do I onboard as a new user with a first organization?
  - id: whoami
    intent: Who am I and which org am I acting in?
    question: Which principal am I calling as, and which org does my request act in?
  phrasing_ops: 7
  slug: openrelay-account-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Programmatic access keys (vl_…) used to authenticate with this API.
  name: OpenRelay API Keys API
  phrasing_intents:
  - id: listOrgApiKeys
    intent: List an organization's API keys
    question: Which API keys exist for my organization?
  - id: createOrgApiKey
    intent: Create an API key for an organization
    question: How do I generate a new API key for my organization?
  - id: revokeOrgApiKey
    intent: Revoke an organization API key
    question: How do I revoke an API key my organization issued?
  phrasing_ops: 3
  slug: openrelay-api-keys-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: 'Batch inference jobs: submit a JSONL file of requests, poll status, and download results at a discounted rate. Served by the inference endpoint (inference.openrelay.inc). Batch access is enabled per o'
  name: OpenRelay Batches API
  phrasing_intents:
  - id: listBatches
    intent: List batch inference jobs
    question: Which batch inference jobs have I submitted?
  - id: createBatch
    intent: Submit a batch inference job
    question: How do I send a large number of requests to an endpoint in one batch?
  - id: getBatch
    intent: Get a batch inference job
    question: What is the status of a batch I submitted?
  - id: cancelBatch
    intent: Cancel a running batch
    question: Can I stop a batch that is still running?
  phrasing_ops: 4
  slug: openrelay-batches-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Prepaid balance, saved cards, deposits, and auto-recharge.
  name: OpenRelay Billing API
  phrasing_intents:
  - id: getAutoRecharge
    intent: Read the auto-recharge policy
    question: What auto-recharge amount and threshold does my org have?
  - id: updateAutoRecharge
    intent: Set the auto-recharge policy
    question: How do I top up my balance automatically when it drops below a threshold?
  - id: getBalance
    intent: Check the org balance and recent transactions
    question: How much money is left in my org's prepaid balance?
  - id: createBillingDeposit
    intent: Charge the saved card to top up balance
    question: How do I add money to my org's prepaid balance?
  - id: listBillingPaymentMethods
    intent: List saved cards
    question: Which cards are saved on my org's account?
  - id: deleteBillingPaymentMethod
    intent: Remove a saved card
    question: How do I remove a card from my org's saved payment methods?
  - id: createBillingSetupIntent
    intent: Start saving a card
    question: How do I add a new card to my org's account?
  phrasing_ops: 7
  slug: openrelay-billing-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: 'Public catalog: GPU models, availability, pricing, templates, and locations.'
  name: OpenRelay Catalog API
  phrasing_intents:
  - id: getGpuAvailability
    intent: Check live GPU availability per model
    question: Which GPU models are available right now for deploying VMs?
  - id: listGpuModels
    intent: Browse the GPU model catalog
    question: What GPU models can I deploy VMs on?
  - id: listLocations
    intent: List regions and locations
    question: In which regions can I deploy GPU VMs?
  - id: listModels
    intent: Browse the model catalog
    question: Which OpenAI-compatible models are in the catalog?
  - id: getPricing
    intent: Get GPU and CPU pricing
    question: How much does GPU VM deployment cost?
  - id: listVmTemplates
    intent: Browse the VM template catalog
    question: What VM templates are available for GPU deployments?
  phrasing_ops: 6
  slug: openrelay-catalog-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Autoscaling inference clusters that serve a container image behind an endpoint.
  name: OpenRelay Clusters API
  phrasing_intents:
  - id: getCluster
    intent: Get a cluster's status and endpoints
    question: Is my cluster up and what endpoints does it expose?
  - id: getClusterDetail
    intent: Get a cluster with its replicas and GPU model
    question: Which GPU model and how many replicas does my cluster have?
  - id: restartCluster
    intent: Restart a cluster
    question: How do I restart a cluster that stopped responding?
  - id: scaleCluster
    intent: Scale a cluster's replica count
    question: Can I add more replicas to a cluster?
  - id: stopCluster
    intent: Stop a cluster
    question: Can I stop a cluster temporarily without deleting it?
  - id: terminateCluster
    intent: Terminate a cluster
    question: How do I permanently delete a cluster?
  - id: listOrgClusters
    intent: List an organization's clusters
    question: Which clusters does my organization have?
  - id: createCluster
    intent: Create a cluster
    question: How do I create a GPU cluster with a container image?
  phrasing_ops: 8
  slug: openrelay-clusters-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Input and result files for the Batch API (JSONL, up to 200 MB and 50,000 records). Served by the inference endpoint (inference.openrelay.inc).
  name: OpenRelay Files API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a JSONL file for batch input
    question: How do I send a JSONL file of requests for the batch API?
  - id: presignFileUpload
    intent: Get a signed URL to upload a JSONL file
    question: Can a browser upload a JSONL file directly to storage without going through the API?
  - id: getFile
    intent: Get a file's metadata
    question: What is the status of a file I uploaded?
  - id: completeFileUpload
    intent: Register a presigned upload
    question: How do I finish a file upload after the PUT to the signed URL succeeds?
  - id: getFileContent
    intent: Download a file's raw JSONL content
    question: Where do I get the raw JSONL lines of a batch result file?
  phrasing_ops: 5
  slug: openrelay-files-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  conformant_ops: 1
  description: Machine-to-machine endpoints used by platform infrastructure. Not part of the public API.
  name: OpenRelay Internal API
  phrasing_intents:
  - id: getHealth
    intent: Check the control plane liveness
    question: Is the OpenRelay control plane up?
  - id: enrollNode
    intent: Enroll a node with a provisioning token
    question: How do I register a new GPU node using a provisioning token?
  phrasing_ops: 2
  slug: openrelay-internal-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Organizations and their members. Most resources are scoped to an org.
  name: OpenRelay Organizations API
  phrasing_intents:
  - id: createOrg
    intent: Create an organization
    question: How do I create a new organization and become its owner?
  - id: getOrg
    intent: Get an organization
    question: What are the details of one organization?
  - id: updateOrg
    intent: Update an organization
    question: Can I change an organization's name or billing email?
  - id: listOrgInvites
    intent: List pending invites to an organization
    question: Who is still waiting to join my organization?
  - id: revokeOrgInvite
    intent: Revoke a pending invite to an organization
    question: Can I cancel an invite I sent to someone?
  - id: listOrgMembers
    intent: List members of an organization
    question: Who are the members of my organization?
  - id: addOrgMember
    intent: Invite a member to an organization
    question: How do I invite someone to my organization?
  - id: removeOrgMember
    intent: Remove a member from an organization
    question: Can I remove someone from my organization?
  phrasing_ops: 9
  slug: openrelay-organizations-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: 'For GPU providers: applications, nodes, provisioning tokens, and earnings.'
  name: OpenRelay Provider API
  phrasing_intents:
  - id: applyForProvider
    intent: Apply to become a provider
    question: How do I apply to become a GPU provider on OpenRelay?
  - id: getProviderEarnings
    intent: Get provider earnings
    question: How much has my organization earned as a provider?
  - id: listProviderNodes
    intent: List provider nodes
    question: Which GPU nodes does my provider organization run?
  - id: updateProviderNode
    intent: Set a provider node's lifecycle status
    question: How do I drain a provider node so no new placements go to it?
  - id: getProviderStats
    intent: Get provider node and token stats
    question: What are my provider's node and token usage stats?
  - id: getProviderStatus
    intent: Check provider application status
    question: Is my organization a provider yet?
  - id: listProvisioningTokens
    intent: List provisioning tokens
    question: Which provisioning tokens exist for my provider organization?
  - id: generateProvisioningToken
    intent: Generate a provisioning token
    question: How do I generate a one-time token for enrolling nodes?
  phrasing_ops: 10
  slug: openrelay-provider-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Private container-registry credentials for pulling images.
  name: OpenRelay Registry Credentials API
  phrasing_intents:
  - id: listOrgRegistryCredentials
    intent: List an organization's registry credentials
    question: Which container registry credentials are stored for my organization?
  - id: createOrgRegistryCredential
    intent: Add a container registry credential
    question: How do I add a Docker registry login so I can pull images?
  - id: deleteOrgRegistryCredential
    intent: Delete a registry credential
    question: How do I remove a registry credential from my organization?
  phrasing_ops: 3
  slug: openrelay-registry-credentials-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Managed GitHub Actions runner pools.
  name: OpenRelay Runners API
  phrasing_intents:
  - id: listRunnerPools
    intent: List runner pools with usage
    question: Which runner pools exist in my OpenRelay organization?
  - id: createRunnerPool
    intent: Create a runner pool
    question: How do I create a runner pool for my GitHub organization?
  - id: getRunnerConnectUrl
    intent: Get the GitHub connect URL for runner pools
    question: How do I connect my GitHub organization to runner pools?
  - id: listRunnerInstallations
    intent: List GitHub installations a user can connect
    question: Which GitHub organizations can I connect to runner pools?
  - id: deleteRunnerPool
    intent: Delete or drain a runner pool
    question: How do I delete a runner pool?
  - id: getRunnerPool
    intent: Get a runner pool with usage
    question: How much usage does a specific runner pool have?
  - id: listRunnerJobs
    intent: List jobs in a runner pool
    question: What jobs have run on a runner pool?
  - id: getRunnerJobMetrics
    intent: Get runner pool job metrics and cost
    question: How have runner jobs performed over the last 30 days?
  phrasing_ops: 9
  slug: openrelay-runners-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Point-in-time VM snapshots and forking new VMs from them.
  name: OpenRelay Snapshots API
  phrasing_intents:
  - id: listOrgSnapshots
    intent: List an organization's VM snapshots
    question: Which VM snapshots exist in my organization?
  - id: forkVm
    intent: Fork a VM from a snapshot
    question: How do I spin up a new VM from an existing snapshot?
  - id: deleteSnapshot
    intent: Delete a snapshot
    question: How do I delete a VM snapshot I no longer need?
  - id: createVmSnapshot
    intent: Create a snapshot of a VM
    question: How do I take a snapshot of a running VM?
  phrasing_ops: 4
  slug: openrelay-snapshots-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Org-level SSH public keys that can be attached to VMs.
  name: OpenRelay SSH Keys API
  phrasing_intents:
  - id: listOrgSshKeys
    intent: List an organization's SSH public keys
    question: Which SSH public keys are registered for my organization?
  - id: createOrgSshKey
    intent: Add an SSH public key to an organization
    question: How do I add a new SSH public key so I can deploy to my organization?
  - id: deleteOrgSshKey
    intent: Delete an SSH public key from an organization
    question: How do I remove an SSH public key from my organization?
  phrasing_ops: 3
  slug: openrelay-ssh-keys-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Move resources between organizations you belong to.
  name: OpenRelay Transfers API
  phrasing_intents:
  - id: initiateTransfer
    intent: Transfer a resource to another org
    question: How do I move a GPU VM or cluster to another organization?
  - id: listIncomingTransfers
    intent: List pending incoming transfers
    question: Which resource transfers are waiting for me to accept?
  - id: listOutgoingTransfers
    intent: List outgoing transfers
    question: What transfers have I sent out?
  - id: getTransferPendingCount
    intent: Count pending incoming transfers
    question: How many incoming transfers are still pending?
  - id: listTransferTargetOrgs
    intent: List orgs I can transfer to
    question: Which organizations can I transfer resources to?
  - id: acceptTransfer
    intent: Accept an incoming transfer
    question: How do I accept a resource transfer I received?
  - id: cancelTransfer
    intent: Cancel an outgoing transfer
    question: Can I cancel a transfer I sent out?
  - id: rejectTransfer
    intent: Reject an incoming transfer
    question: How do I turn down a resource transfer I received?
  phrasing_ops: 8
  slug: openrelay-transfers-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Current-period usage and cost breakdowns.
  name: OpenRelay Usage API
  phrasing_intents:
  - id: getCurrentUsage
    intent: Get current-month GPU usage
    question: How much has my organization used this month?
  phrasing_ops: 1
  slug: openrelay-usage-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Subscribe to platform events with signed HTTP callbacks.
  name: OpenRelay Webhooks API
  phrasing_intents:
  - id: listOrgWebhooks
    intent: List an organization's webhooks
    question: Which webhooks are configured for my organization?
  - id: createOrgWebhook
    intent: Create a webhook for an organization
    question: How do I send OpenRelay events to my own endpoint?
  - id: deleteOrgWebhook
    intent: Delete an organization webhook
    question: How do I stop a webhook from receiving events?
  - id: updateOrgWebhook
    intent: Update an organization webhook
    question: Can I change the URL or events of an existing webhook?
  - id: listOrgWebhookDeliveries
    intent: List recent delivery attempts for a webhook
    question: Did my webhook receive the events I sent?
  - id: regenerateOrgWebhookSecret
    intent: Regenerate a webhook's signing secret
    question: How do I rotate the signing secret of a webhook?
  - id: toggleOrgWebhook
    intent: Enable or disable a webhook
    question: Can I temporarily pause a webhook without deleting it?
  phrasing_ops: 7
  slug: openrelay-webhooks-api
- baseURL: https://inference.openrelay.inc/v1
  baseurl_source: declared
  description: 'GPU virtual machines: lifecycle, disks, SSH access, and console links.'
  name: OpenRelay V Ms API
  phrasing_intents:
  - id: listOrgVms
    intent: List an organization's VMs
    question: Which GPU VMs are running in my organization?
  - id: createVm
    intent: Create a GPU VM
    question: How do I spin up a GPU VM for inference?
  - id: getVm
    intent: Get a VM
    question: What is the status of a particular VM?
  - id: getVmBurn
    intent: Read a VM's live burn rate
    question: How much is a running VM costing me right now?
  - id: getVmDetail
    intent: Get a VM's GPU and pricing info
    question: Which GPU model and price does a VM use?
  - id: rebootVm
    intent: Reboot a VM (beta)
    question: Can I reboot a VM from the control plane?
  - id: resizeVmDisk
    intent: Resize a stopped VM's disk
    question: How do I resize a VM's disk after stopping it?
  - id: restartVm
    intent: Restart a VM
    question: How do I restart a VM without terminating it?
  phrasing_ops: 14
  slug: openrelay-vms-api
artifact_total: 49
asyncapis:
- description: ''
  name: Openrelay Webhooks
  slug: openrelay-webhooks
collections:
- collection_type: open
  name: OpenRelay Account API
  slug: open-openrelay-account-api
- collection_type: open
  name: OpenRelay Account API Keys API
  slug: open-openrelay-api-keys-api
- collection_type: open
  name: OpenRelay Account Batches API
  slug: open-openrelay-batches-api
- collection_type: open
  name: OpenRelay Account Billing API
  slug: open-openrelay-billing-api
- collection_type: open
  name: OpenRelay Account Catalog API
  slug: open-openrelay-catalog-api
- collection_type: open
  name: OpenRelay Account Clusters API
  slug: open-openrelay-clusters-api
- collection_type: open
  name: OpenRelay Account Files API
  slug: open-openrelay-files-api
- collection_type: open
  name: OpenRelay Account Internal API
  slug: open-openrelay-internal-api
- collection_type: open
  name: OpenRelay Account Organizations API
  slug: open-openrelay-organizations-api
- collection_type: open
  name: OpenRelay Account Provider API
  slug: open-openrelay-provider-api
- collection_type: open
  name: OpenRelay Account Registry Credentials API
  slug: open-openrelay-registry-credentials-api
- collection_type: open
  name: OpenRelay Account Runners API
  slug: open-openrelay-runners-api
- collection_type: open
  name: OpenRelay Account Snapshots API
  slug: open-openrelay-snapshots-api
- collection_type: open
  name: OpenRelay Account SSH Keys API
  slug: open-openrelay-ssh-keys-api
- collection_type: open
  name: OpenRelay Account Transfers API
  slug: open-openrelay-transfers-api
- collection_type: open
  name: OpenRelay Account Usage API
  slug: open-openrelay-usage-api
- collection_type: open
  name: OpenRelay Account VMs API
  slug: open-openrelay-vms-api
- collection_type: open
  name: OpenRelay Account Webhooks API
  slug: open-openrelay-webhooks-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://openrelay.inc/blog/feed.xml
- group: commercial
  href: https://artifacts.apis.io/openrelay/plans/openrelay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openrelay-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.openrelay.inc/
- group: other
  href: https://artifacts.apis.io/openrelay/capabilities/openrelay-capability-edges.yml
  title: OpenRelay Business Capability Map
  type: CapabilityMap
  url: capabilities/openrelay-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/openrelay/overlays/openrelay-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/openrelay-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.openrelay.inc
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openrelay.inc
- group: docs
  title: ''
  type: APIReference
  url: https://docs.openrelay.inc/docs/account/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.openrelay.inc/docs/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://app.openrelay.inc/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://openrelay.inc/pricing
- group: company
  title: ''
  type: Blog
  url: https://openrelay.inc/blog
- group: operate
  title: ''
  type: Support
  url: https://forum.openrelay.inc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenRelayInc
- group: operate
  title: ''
  type: StatusPage
  url: https://openrelay.inc/status
- group: operate
  href: https://artifacts.apis.io/openrelay/changelog/openrelay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openrelay-changelog.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openrelay.inc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openrelay.inc/privacy
- group: auth
  href: https://artifacts.apis.io/openrelay/authentication/openrelay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openrelay-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openrelay/security/openrelay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openrelay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openrelay/security/openrelay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openrelay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openrelay/security/openrelay-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/openrelay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openrelay/conformance/openrelay-conformance.yml
  title: ''
  type: Compliance
  url: conformance/openrelay-conformance.yml
- group: design
  href: https://artifacts.apis.io/openrelay/conformance/openrelay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openrelay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openrelay/well-known/openrelay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openrelay-well-known.yml
- group: agent
  href: https://artifacts.apis.io/openrelay/mcp/openrelay-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openrelay-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openrelay/llms/openrelay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openrelay-llms.txt
- group: build
  href: https://artifacts.apis.io/openrelay/cli/openrelay-cli.yml
  title: ''
  type: CLI
  url: cli/openrelay-cli.yml
- group: build
  href: https://artifacts.apis.io/openrelay/packages/openrelay-packages.yml
  title: ''
  type: Packages
  url: packages/openrelay-packages.yml
- group: design
  href: https://artifacts.apis.io/openrelay/lifecycle/openrelay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openrelay-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openrelay/conventions/openrelay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openrelay-conventions.yml
- group: design
  href: https://artifacts.apis.io/openrelay/errors/openrelay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openrelay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openrelay/data-model/openrelay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openrelay-data-model.yml
- group: design
  href: https://artifacts.apis.io/openrelay/asyncapi/openrelay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/openrelay-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/openrelay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/openrelay/terms/openrelay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openrelay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openrelay/privacy/openrelay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openrelay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/openrelay/eligibility/openrelay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openrelay-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/openrelay/data-license/openrelay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openrelay-data-license.yml
created: '2026-07-17'
description: 'OpenRelay is a Y Combinator-backed distributed GPU cloud for production AI inference — "the CDN of inference." It runs a global mesh of GPUs (RTX 4090/5090, A100, H100) that teams reach through a single API: rent dedicated GPU VMs with SSH and persistent volumes, stand up autoscaling inference clusters behind an endpoint, or call hosted open models via an OpenAI-compatible (and Anthropic Messages-compatible) API. Anyone can also join as a provider and earn on idle compute. The control-plane REST API (api.openrelay.inc) manages orgs, VMs, clusters, snapshots, billing, usage, transfers, provider nodes, batches, files, and webhooks, and is fully driveable from the first-party `orl` CLI — which also ships an official MCP server for agents. Traffic reroutes across healthy nodes in milliseconds, with pricing OpenRelay claims is up to 90% cheaper than the hyperscalers.'
finops:
- has_sources: true
  method: derived
  name: OpenRelay Finops
  primary_unit: gpu-hour
  service_category: ''
  slug: openrelay-finops
  template: false
image: https://openrelay.inc/og-image.png
layout: provider
mcp_servers:
- description: 'Official Model Context Protocol server shipped inside the OpenRelay CLI (orl). It exposes the entire OpenRelay control-plane REST API to Claude and other MCP clients as tools, executing "as you" with '
  name: OpenRelay MCP Server
  slug: openrelay-mcp-server
modified: '2026-10-06'
name: OpenRelay
nav: Providers
network: true
overview: 'OpenRelay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account API, API Keys API, Batches API, and 16 more. Tagged areas include Company, GPU, Inference, Artificial Intelligence, and Machine Learning.


  The OpenRelay catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  OpenRelay''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, support, and 32 more developer resources.'
plans:
- name: OpenRelay Plans Pricing
  plan_count: 4
  slug: openrelay-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: OpenRelay API Rules
  rule_count: 60
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 9
  slug: openrelay-rules
score:
  band: strong
  composite: 60.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.29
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
    contract_governance: 18.2
    contract_quality: 57.6
    developer_ergonomics: 57.6
    discoverability: 71.7
    operational_transparency: 40.5
  previous_composite: 60.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openrelay/openrelay-2026-08-07T190635.png
security:
- kind: authentication
  name: OpenRelay Authentication
  slug: openrelay-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OpenRelay Domain Security
  slug: openrelay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: OpenRelay Vulnerability Disclosure
  slug: openrelay-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 4
skills:
- name: Deploy a GPU VM
  slug: openrelay-deploy-gpu-vm
  url: https://artifacts.apis.io/openrelay/skills/openrelay-deploy-gpu-vm.md
- name: Manage API keys and webhooks
  slug: openrelay-manage-api-keys-and-webhooks
  url: https://artifacts.apis.io/openrelay/skills/openrelay-manage-api-keys-and-webhooks.md
- name: Run a batch inference job
  slug: openrelay-run-batch-inference
  url: https://artifacts.apis.io/openrelay/skills/openrelay-run-batch-inference.md
- name: Run an autoscaling inference cluster
  slug: openrelay-run-inference-cluster
  url: https://artifacts.apis.io/openrelay/skills/openrelay-run-inference-cluster.md
slug: openrelay
tags:
- Company
- GPU
- Inference
- Artificial Intelligence
- Machine Learning
- Cloud Compute
- Infrastructure
- OpenAI-Compatible
- GPU Cloud
- LLM
website: https://www.openrelay.inc/
---
