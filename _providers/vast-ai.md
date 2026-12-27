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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 2
  name: Vast.ai Agentic Access
  operation_count: 89
  slug: vast-ai-agentic-access
  summary_line: 89 operations · 57 acting · 2 human-in-the-loop
api_count: 3
apis:
- description: The Vast.ai REST API is the control plane for the GPU marketplace. It supports searching offers across hosts, renting and managing instances, configuring machines and templates, attaching persistent v
  name: Vast.ai REST API
  slug: rest-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Accounts API from Vast.ai — 13 operation(s) for accounts.
  name: Vast.ai Accounts API
  phrasing_intents:
  - id: postApiV0AuthApikeys
    intent: Create an API key
    question: How do I create a new API key with limited permissions?
  - id: getApiV0AuthApikeys
    intent: List my API keys
    question: Which API keys have I created?
  - id: postApiV0Secrets
    intent: Create an environment variable
    question: How do I store a new secret as an encrypted environment variable?
  - id: deleteUserSecret
    intent: Delete an environment variable
    question: How do I remove a secret from my account?
  - id: getApiV0Secrets
    intent: List my environment variables
    question: What encrypted environment variables do I have stored?
  - id: putApiV0Secrets
    intent: Update an environment variable
    question: How do I change the value of an existing secret?
  - id: postApiV0Ssh
    intent: Add an SSH key to my account
    question: How do I add a new public SSH key to my account?
  - id: getSshKeysUser
    intent: List my SSH keys
    question: Which SSH keys are attached to my account?
  phrasing_ops: 39
  slug: vast-ai-accounts-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Billing API from Vast.ai — 4 operation(s) for billing.
  name: Vast.ai Billing API
  phrasing_intents:
  - id: getApiV0Invoices
    intent: Search invoices
    question: How do I search my invoices by type?
  - id: getApiV0InstancesBalanceById
    intent: Show an instance's deposit
    question: How much deposit is left on an instance?
  - id: getApiV0UsersByUserIdMachineEarnings
    intent: Show a user's machine earnings
    question: How much has each of my machines earned this month?
  - id: getApiV0UsersByUserIdInvoices
    intent: Show a user's billing history
    question: What charges and credits has a user had?
  - id: getApiV0Charges
    intent: Show per-instance charges
    question: How much has each instance cost me?
  - id: getApiV1Invoices
    intent: Show Stripe top-ups, transfers and payouts
    question: Where can I see Stripe top-ups and payouts?
  - id: showCharges
    intent: Show per-instance charges (v0)
    question: Can I see instance charges through the v0 charges endpoint?
  - id: showDeposit
    intent: Show an instance's deposit (v0)
    question: How do I check an instance's deposit balance with the v0 endpoint?
  phrasing_ops: 10
  slug: vast-ai-billing-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Instances API from Vast.ai — 14 operation(s) for instances.
  name: Vast.ai Instances API
  phrasing_intents:
  - id: postApiV0InstancesByIdSsh
    intent: Attach an SSH key to an instance
    question: How do I give myself SSH access to an instance by attaching an SSH key?
  - id: cancelRemoteRsync
    intent: Cancel a remote copy operation
    question: How do I stop a remote copy that is still in progress?
  - id: initiateRemoteRsync
    intent: Copy data between instances or to the local machine
    question: How do I copy a folder from one instance to another over the network?
  - id: deleteApiV0CommandsRclone
    intent: Cancel a remote sync
    question: How do I stop a remote sync that's still in progress?
  - id: postApiV0CommandsRclone
    intent: Copy data to or from a cloud service
    question: How do I copy files from an instance to a cloud storage bucket?
  - id: putApiV0InstancesBidPriceById
    intent: Change an instance's bid price
    question: How do I raise the bid price on an instance I'm running?
  - id: putApiV0AsksById
    intent: Create an instance by accepting an ask
    question: How do I launch a new instance by accepting a provider's ask?
  - id: deleteApiV0InstancesById
    intent: Destroy an instance permanently
    question: How do I delete an instance and all its data for good?
  phrasing_ops: 37
  slug: vast-ai-instances-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Machines API from Vast.ai — 10 operation(s) for machines.
  name: Vast.ai Machines API
  phrasing_intents:
  - id: putApiV0MachinesByMachineIdCancelMaint
    intent: Cancel a machine's scheduled maintenance
    question: How do I stop a maintenance window from running on a machine?
  - id: putApiV0MachinesByMachineIdCleanup
    intent: Clean up a machine's expired contracts
    question: How do I clean up a machine that has expired contracts?
  - id: putApiV0MachinesCreateAsks
    intent: List a machine for rent
    question: How do I list my machine for rent on the marketplace?
  - id: deleteApiV0MachinesByMachineIdDefjob
    intent: Remove a machine's default job
    question: How do I stop background instances running on a machine?
  - id: getApiV0MachinesByMachineIdReports
    intent: Show a machine's recent reports
    question: What problems has a machine reported recently?
  - id: putApiV0MachinesByMachineIdDnotify
    intent: Schedule maintenance on a machine
    question: Can I schedule a maintenance window for my machine?
  - id: putApiV0MachinesCreateBids
    intent: Set a machine's default job
    question: How do I set a background job that runs on a machine?
  - id: putApiV0MachinesByMachineIdMinbid
    intent: Set a machine's minimum bid price
    question: How do I set the minimum bid price for a machine?
  phrasing_ops: 22
  slug: vast-ai-machines-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Network Volumes API from Vast.ai — 4 operation(s) for network volumes.
  name: Vast.ai Network Volumes API
  phrasing_intents:
  - id: postApiV0NetworkDisk
    intent: Add machines to a network disk
    question: How do I attach machines to a network disk so they can share storage?
  - id: putApiV0NetworkVolume
    intent: Create a network volume from an offer
    question: How do I turn a network volume ask into a mounted volume?
  - id: postApiV0NetworkVolume
    intent: List a network disk for rent
    question: How do I rent out space on a network disk as network volumes?
  - id: postApiV0NetworkVolumesSearch
    intent: Search available network volumes
    question: Which network volumes are available to rent?
  - id: postApiV0NetworkVolumeUnlist
    intent: Unlist a network volume
    question: How do I stop renting out a network volume?
  - id: postApiV0NetworkVolumesUnlist
    intent: Unlist a network volume (legacy)
    question: Is there an older endpoint for unlisting a network volume?
  phrasing_ops: 6
  slug: vast-ai-network-volumes-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Search API from Vast.ai — 3 operation(s) for search.
  name: Vast.ai Search API
  phrasing_intents:
  - id: getApiV0Template
    intent: Search GPU templates
    question: Which GPU templates match a search query?
  - id: getApiV0Benchmarks
    intent: Search benchmark results
    question: What benchmark results match a query?
  - id: putApiV0SearchAsks
    intent: Search offers (PUT endpoint)
    question: Can I search offers with the PUT offers search?
  - id: postApiV0Bundles
    intent: Search GPU machine offers
    question: How do I find GPU machines with a given number of GPUs?
  - id: searchTemplates
    intent: Search GPU templates
    question: Can I search GPU templates by filter fields?
  - id: searchBenchmarks
    intent: Search benchmark results
    question: What benchmark results match a query?
  - id: searchOffers
    intent: Search GPU machine offers
    question: How do I find GPU machines with a given number of GPUs?
  phrasing_ops: 7
  slug: vast-ai-search-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Serverless API from Vast.ai — 9 operation(s) for serverless.
  name: Vast.ai Serverless API
  phrasing_intents:
  - id: postApiV0Workergroups
    intent: Create a serverless workergroup
    question: How do I create a workergroup that scales workers for my endpoint?
  - id: getApiV0Workergroups
    intent: List my serverless workergroups
    question: Which workergroups manage my serverless endpoints?
  - id: postApiV0Endptjobs
    intent: Create an auto-scale job endpoint
    question: How do I create a serverless job endpoint that scales workers automatically?
  - id: getApiV0Endptjobs
    intent: List my serverless endpoints
    question: What endpoints have I created for serverless inference?
  - id: deleteApiV0WorkergroupsById
    intent: Delete a serverless workergroup
    question: How do I delete a workergroup I no longer need?
  - id: putApiV0WorkergroupsById
    intent: Update an existing worker group
    question: Can I change the minimum load and GPU RAM of a worker group?
  - id: deleteApiV0EndptjobsById
    intent: Delete a serverless endpoint
    question: How do I delete a serverless endpoint?
  - id: putApiV0EndptjobsById
    intent: Update a job endpoint
    question: How do I change the target utilization of a job endpoint?
  phrasing_ops: 30
  slug: vast-ai-serverless-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Team API from Vast.ai — 9 operation(s) for team.
  name: Vast.ai Team API
  phrasing_intents:
  - id: postApiV0Team
    intent: Create a team from my account
    question: How do I turn my personal Vast.ai account into a team?
  - id: destroyTeam
    intent: Delete a team
    question: How do I delete a team and everything in it?
  - id: postApiV0TeamRole
    intent: Create a team role (v0)
    question: Can I create a custom role with specific permissions for my team?
  - id: deleteApiV0Team
    intent: Delete a team (v0)
    question: How do I delete a team using the v0 endpoint?
  - id: postApiV0Team
    intent: Create a team with defaults
    question: Can I create a team with the default member, manager and owner roles?
  - id: postApiV0TeamInvite
    intent: Invite a team member (v0)
    question: Can I invite someone to my team with a specific role using the v0 invite path?
  - id: deleteApiV0TeamMembersById
    intent: Remove a team member (v0)
    question: How do I remove a member from my team with the v0 endpoint?
  - id: deleteApiV0TeamRolesById
    intent: Remove a team role (v0)
    question: Can I delete a role from my team with the v0 endpoint?
  phrasing_ops: 19
  slug: vast-ai-team-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Templates API from Vast.ai — 1 operation(s) for templates.
  name: Vast.ai Templates API
  phrasing_intents:
  - id: postApiV0Template
    intent: Create a template for launching instances
    question: How do I create a reusable template for launching Vast AI instances with my own Docker image?
  - id: deleteApiV0Template
    intent: Delete a template by numeric ID (v0)
    question: How do I delete a template using its numeric ID in the v0 API?
  - id: putApiV0Template
    intent: Edit a template by hash ID (v0)
    question: How do I edit a template using its hash ID in the v0 API?
  - id: createTemplate
    intent: Create a template (v1)
    question: How do I create a template with a Docker image and environment variables?
  - id: deleteTemplate
    intent: Delete a template by numeric ID (v1)
    question: How do I delete a template using its numeric ID in the v1 API?
  - id: editTemplate
    intent: Edit a template version (v1)
    question: How do I edit a template version and get a new immutable version?
  phrasing_ops: 6
  slug: vast-ai-templates-api
- baseURL: https://console.vast.ai/api/v0
  baseurl_source: declared
  description: The Volumes API from Vast.ai — 4 operation(s) for volumes.
  name: Vast.ai Volumes API
  phrasing_intents:
  - id: deleteApiV0Volumes
    intent: Delete a volume by ID
    question: How do I delete a volume by its ID?
  - id: rentVolume
    intent: Rent a new volume
    question: How do I rent a new persistent volume?
  - id: listVolumes
    intent: List my rented volumes
    question: Which persistent volumes have I rented?
  - id: putApiV0Volumes
    intent: Rent a new volume (legacy)
    question: Can I still rent a volume with the legacy volumes endpoint?
  - id: getApiV0Volumes
    intent: List my rented volumes (legacy)
    question: Is there an older endpoint that lists my rented volumes?
  - id: deleteApiV0Volumes
    intent: Delete a volume by ID (legacy)
    question: Can I still delete a volume by ID with the legacy volumes endpoint?
  - id: postApiV0VolumesSearch
    intent: Search available volumes
    question: What volumes are currently available to rent?
  - id: postApiV0VolumesUnlist
    intent: Unlist a volume from the marketplace
    question: How do I take my volume off the marketplace?
  phrasing_ops: 10
  slug: vast-ai-volumes-api
- baseURL: https://console.vast.ai
  baseurl_source: declared
  description: The Notifications API from Vast.ai, for notifications.
  name: Vast.ai Notifications API
  phrasing_intents:
  - id: listNotificationTypes
    intent: List notification types and channels
    question: Which notification types can I subscribe to and what channels do they support?
  - id: getNotificationPreferences
    intent: Get my notification preferences
    question: Which notification channels are set for each notification type?
  - id: updateNotificationPreferences
    intent: Replace my notification preferences
    question: How do I change which channels my notifications go to?
  - id: listNotificationWebhooks
    intent: List my notification webhooks
    question: Which webhooks are set up to receive my notifications?
  - id: createNotificationWebhook
    intent: Create a notification webhook
    question: How do I send notifications to my own server when something happens?
  - id: updateNotificationWebhook
    intent: Update a notification webhook
    question: Can I change the URL or event types of an existing webhook?
  - id: deleteNotificationWebhook
    intent: Delete a notification webhook
    question: How do I stop notifications from being delivered to a webhook URL?
  - id: rotateNotificationWebhookSecret
    intent: Rotate a webhook's signing secret
    question: What do I do if my webhook secret is leaked?
  phrasing_ops: 9
  slug: vast-ai-notifications-api
artifact_total: 50
collections:
- collection_type: open
  name: Vast.ai Accounts API
  slug: open-vast-ai-accounts-api
- collection_type: open
  name: Vast.ai Accounts Billing API
  slug: open-vast-ai-billing-api
- collection_type: open
  name: Vast.ai Accounts Instances API
  slug: open-vast-ai-instances-api
- collection_type: open
  name: Vast.ai Accounts Machines API
  slug: open-vast-ai-machines-api
- collection_type: open
  name: Vast.ai Accounts Network Volumes API
  slug: open-vast-ai-network-volumes-api
- collection_type: open
  name: Vast.ai Accounts Search API
  slug: open-vast-ai-search-api
- collection_type: open
  name: Vast.ai Accounts Serverless API
  slug: open-vast-ai-serverless-api
- collection_type: open
  name: Vast.ai Accounts Team API
  slug: open-vast-ai-team-api
- collection_type: open
  name: Vast.ai Accounts Templates API
  slug: open-vast-ai-templates-api
- collection_type: open
  name: Vast.ai Accounts Volumes API
  slug: open-vast-ai-volumes-api
- collection_type: open
  name: Vast.ai API
  slug: open-vast-ai
common:
- group: design
  href: https://artifacts.apis.io/vast-ai/rules/vast-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/vast-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/vast-ai/json-ld/vast-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vast-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/vast-ai/vocabulary/vast-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vast-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vast-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vast-ai/data-model/vast-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vast-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/vast-ai/cli/vast-ai-cli.yml
  title: ''
  type: CLI
  url: cli/vast-ai-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://vast.ai/compliance
- group: design
  href: https://artifacts.apis.io/vast-ai/errors/vast-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vast-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vast-ai/conformance/vast-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vast-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vast-ai/llms/vast-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vast-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/vast-ai/a2a/vast-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vast-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vast-ai/mcp/vast-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vast-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vast-ai/well-known/vast-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vast-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vast-ai/hosts/vast-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vast-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/vast-ai/integrations/vast-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/vast-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vast-ai/vendors/vast-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vast-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/vast-ai/packages/vast-ai-packages.yml
  title: ''
  type: Packages
  url: packages/vast-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vast.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vast.ai/guides/get-started/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.vast.ai/api-reference/introduction
- group: operate
  href: https://artifacts.apis.io/vast-ai/rate-limits/vast-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vast-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vast-ai/finops/vast-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/vast-ai-finops.yml
- group: commercial
  href: https://artifacts.apis.io/vast-ai/plans/vast-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vast-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/vast-ai/capabilities/vast-ai-capability-edges.yml
  title: Vast.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/vast-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vast-ai/agentic-access/vast-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vast-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vast-ai/security/vast-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vast-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vast-ai/security/vast-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vast-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vast-ai/authentication/vast-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vast-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://vast.ai
- group: other
  title: ''
  type: Developer
  url: https://docs.vast.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vast.ai
- group: start
  title: ''
  type: Portal
  url: https://cloud.vast.ai
- group: start
  title: ''
  type: Signup
  url: https://cloud.vast.ai/create
- group: start
  title: ''
  type: Login
  url: https://cloud.vast.ai/login
- group: commercial
  title: ''
  type: Pricing
  url: https://vast.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://vast.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vast.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vast.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://vast.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vast-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vast-ai
- group: build
  title: vastai CLI
  type: CLI
  url: https://github.com/vast-ai/vast-cli
- group: build
  title: Vast.ai Python SDK
  type: SDKs
  url: https://github.com/vast-ai/vast-sdk
- group: build
  title: Vast.ai Base Image
  type: Examples
  url: https://github.com/vast-ai/base-image
- group: other
  title: ''
  type: GPUs
  url: ''
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.vast.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/vast-ai/terms/vast-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vast-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vast-ai/privacy/vast-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vast-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vast-ai/compliance/vast-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vast-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/vast-ai/eligibility/vast-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vast-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vast-ai/ai-preferences/vast-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vast-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vast-ai/data-license/vast-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vast-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vast-ai/vast-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vast-ai/vast-codex-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vast-ai/vast-cursor-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://vast.ai/.well-known/agent-skills/index.json
created: '2026-05-23'
description: Vast.ai is a decentralized GPU marketplace that matches buyers with 40+ datacenters and individual hosts renting out NVIDIA GPUs at market prices. It exposes a REST API, Python SDK, and vastai CLI for searching GPU offers, renting instances, attaching persistent volumes, and running serverless workloads across 68+ GPU types including H100, H200, B200, A100, and consumer RTX cards.
features:
- description: Market-driven matching of buyers with 40+ datacenters and individual hosts across 68+ GPU types.
  name: GPU Marketplace
- description: Per-second-billed GPU rentals with guaranteed uptime, with no minimum hours.
  name: On-Demand Instances
- description: Fault-tolerant workloads priced 50%+ cheaper than on-demand with potential preemption.
  name: Interruptible Instances
- description: Up to 50% discounts on 1, 3, or 6-month commitments for stable workloads.
  name: Reserved Capacity
- description: Serverless GPU workers built on the pyworker agent for autoscaling inference.
  name: Serverless Endpoints
- description: Pre-configured instance templates for fast launching of common workloads.
  name: Templates
finops:
- has_sources: true
  method: derived
  name: Vast.ai Finops
  primary_unit: ''
  service_category: ''
  slug: vast-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vast-ai.png
integrations:
- description: Bring-your-own Docker image support across all rental instances.
  name: Docker
- description: Direct SSH access to rented instances for development and orchestration.
  name: SSH
json_schemas:
- name: Instance
  property_count: 36
  slug: vast-ai-instance
- name: SimpleBooleanSuccessResponse
  property_count: 1
  slug: vast-ai-simple-boolean-success-response
- name: SuccessResponse
  property_count: 2
  slug: vast-ai-success-response
- name: Template
  property_count: 3
  slug: vast-ai-template
- name: VolumeOffer
  property_count: 33
  slug: vast-ai-volume-offer
- name: Volume
  property_count: 21
  slug: vast-ai-volume
jsonld:
- class_count: 7
  name: Vast Ai Context
  property_count: 73
  slug: vast-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.vast.ai over HTTP; 3 tools listed.
  name: Vast.ai MCP Server
  slug: vast-ai
modified: '2026-05-23'
name: Vast.ai
nav: Providers
network: true
overview: 'Vast.ai publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Accounts API, Billing API, Instances API, and 9 more. Tagged areas include Artificial Intelligence, Cloud, Compute, GPU, and Machine Learning.


  The Vast.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vast.ai''s developer surface includes CLI, getting-started guide, API reference, authentication, documentation, developer portal, signup flow, and 48 more developer resources.'
plans:
- name: Vast.ai Plans Pricing
  plan_count: 3
  slug: vast-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: Vast.ai Rate Limits
  slug: vast-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Vast.ai API Rules
  rule_count: 63
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 14
  slug: vast-ai-rules
score:
  band: exemplar
  composite: 69.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.65
  coverage:
    artifact_dirs: 44
    catalog_earned: 79.8
    catalog_earned_first_party: 12.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 76.8
    developer_ergonomics: 73.8
    discoverability: 90.0
    operational_transparency: 23.8
  previous_composite: 69.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vast-ai/vast-ai-2026-06-20T200827.png
security:
- kind: authentication
  name: Vast.ai Authentication
  slug: vast-ai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Vast.ai Domain Security
  slug: vast-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vast.ai Trust Center
  slug: vast-ai-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA
skill_count: 3
skills:
- name: vast-ai-create-manage-instance
  slug: vast-ai-create-manage-instance
  url: https://artifacts.apis.io/vast-ai/skills/vast-ai-create-manage-instance.md
- name: vast-ai-create-subaccount
  slug: vast-ai-create-subaccount
  url: https://artifacts.apis.io/vast-ai/skills/vast-ai-create-subaccount.md
- name: vast-ai-volumes-rent-and-manage
  slug: vast-ai-volumes-rent-and-manage
  url: https://artifacts.apis.io/vast-ai/skills/vast-ai-volumes-rent-and-manage.md
slug: vast-ai
tags:
- Artificial Intelligence
- Cloud
- Compute
- GPU
- Machine Learning
- Marketplace
- Serverless
website: https://vast.ai
---
