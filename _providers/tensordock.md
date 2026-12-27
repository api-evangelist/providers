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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 3
  name: TensorDock Agentic Access
  operation_count: 33
  slug: tensordock-agentic-access
  summary_line: 33 operations · 17 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://dashboard.tensordock.com
  baseurl_source: spec
  description: The current TensorDock Instances API (v2) at https://dashboard.tensordock.com/api/v2/instances for creating, listing, inspecting, starting, stopping, modifying, and deleting GPU and CPU virtual machin
  name: TensorDock Instances API
  phrasing_intents:
  - id: listInstances
    intent: List my instances
    question: Which GPU and CPU instances does my organization have running?
  - id: createInstance
    intent: Create a new instance
    question: How do I spin up a new GPU or CPU instance?
  - id: getInstance
    intent: Get an instance's details
    question: What are the current settings of one of my instances?
  - id: deleteInstance
    intent: Delete an instance
    question: How do I permanently delete an instance and release its resources?
  - id: startInstance
    intent: Start a stopped instance
    question: How do I power on an instance that is currently stopped?
  - id: stopInstance
    intent: Stop a running instance
    question: How do I shut down a running instance?
  - id: modifyInstance
    intent: Change an instance's resources
    question: How do I add more RAM or storage to an existing instance?
  phrasing_ops: 7
  slug: tensordock-instances-api
- baseURL: https://dashboard.tensordock.com
  baseurl_source: spec
  description: The TensorDock Secrets API (v2) for managing SSH keys and generic secrets that are encrypted at rest and in transit and can be attached to instances at deploy time. Two secret types are supported — `S
  name: TensorDock Secrets API
  phrasing_intents:
  - id: listSecrets
    intent: List my organization's secrets
    question: Which SSH keys and generic secrets does my organization have registered?
  - id: createSecret
    intent: Create an SSH key or generic secret
    question: How do I register a new SSH key for my organization?
  - id: getSecret
    intent: Get a secret's details
    question: Can I look up one secret by its ID?
  - id: deleteSecret
    intent: Delete a secret
    question: How do I permanently remove a secret?
  phrasing_ops: 4
  slug: tensordock-secrets-api
- baseURL: https://marketplace.tensordock.com
  baseurl_source: spec
  description: Verify and list API authorization pairs
  name: TensorDock Authorization API
  phrasing_intents:
  - id: testAuthorization
    intent: Test an API key and token pair
    question: Is my API key and token pair still valid?
  - id: listAuthorizations
    intent: List all registered authorizations
    question: Which API key and token pairs has my organization registered?
  phrasing_ops: 2
  slug: tensordock-authorization-api
- baseURL: https://marketplace.tensordock.com
  baseurl_source: spec
  description: Retrieve balance, revenue, and monthly summaries
  name: TensorDock Billing API
  phrasing_intents:
  - id: retrieveBalance
    intent: Check the organization's account balance
    question: What is my current TensorDock balance?
  - id: retrieveRevenue
    intent: Get a hosting provider's revenue history
    question: What has my hosting provider account earned from TensorDock?
  - id: retrieveMonthlySummary
    intent: Get a monthly billing summary
    question: What does my organization's monthly billing summary look like?
  phrasing_ops: 3
  slug: tensordock-billing-api
- baseURL: https://marketplace.tensordock.com
  baseurl_source: spec
  description: Deploy, scale, terminate, and inspect containers
  name: TensorDock Containers API
  phrasing_intents:
  - id: deployContainer
    intent: Deploy a container on the GPU marketplace
    question: How do I deploy a container on TensorDock's GPU marketplace?
  - id: scaleContainer
    intent: Scale a container's replicas
    question: How do I scale an existing container deployment up or down?
  - id: terminateContainer
    intent: Terminate a container deployment
    question: How do I stop and terminate a running container?
  - id: listContainerReplicas
    intent: List the replicas of a container
    question: Which replica details are running for my container?
  phrasing_ops: 4
  slug: tensordock-containers-api
- baseURL: https://marketplace.tensordock.com
  baseurl_source: spec
  description: Discover available hostnodes and GPU/CPU configurations
  name: TensorDock Hostnodes API
  phrasing_intents:
  - id: listHostnodes
    intent: List GPU hostnodes with specs and pricing
    question: Which GPU hostnodes are available for deploying a model?
  - id: getHostnode
    intent: Get a hostnode's specs and pricing
    question: What specs does a particular hostnode have?
  phrasing_ops: 2
  slug: tensordock-hostnodes-api
- baseURL: https://marketplace.tensordock.com
  baseurl_source: spec
  description: Deploy and inspect pre-configured Instant VMs
  name: TensorDock Instant VMs API
  phrasing_intents:
  - id: deployInstantVm
    intent: Deploy an Instant VM
    question: How do I spin up a pre-configured Instant VM in under 30 seconds?
  - id: listInstantVms
    intent: List Instant VM templates and prices
    question: Which Instant VM templates are available and how much do they cost per hour?
  phrasing_ops: 2
  slug: tensordock-instant-vms-api
- baseURL: https://marketplace.tensordock.com
  baseurl_source: spec
  description: Validate spot instance pricing for new and existing instances
  name: TensorDock Spot API
  phrasing_intents:
  - id: validateSpotNew
    intent: Check a new spot instance bid price
    question: Will a bid at a given price actually get me a new spot instance?
  - id: validateSpotExisting
    intent: Check a bid on an existing spot instance
    question: Will a new bid on my existing spot instance actually win?
  phrasing_ops: 2
  slug: tensordock-spot-api
- baseURL: https://marketplace.tensordock.com
  baseurl_source: spec
  description: Deploy, list, start, stop, modify, and delete virtual machines
  name: TensorDock Virtual Machines API
  phrasing_intents:
  - id: deployVirtualMachine
    intent: Deploy a GPU or CPU virtual machine
    question: How do I spin up a new GPU VM on a chosen hostnode?
  - id: listVirtualMachines
    intent: List my organization's virtual machines
    question: Which GPU VMs does my organization have access to?
  - id: getVirtualMachine
    intent: Get details of one virtual machine
    question: What are the details of a specific VM by its server UUID?
  - id: startVirtualMachine
    intent: Start a stopped virtual machine
    question: How do I power on a VM that's stopped?
  - id: stopVirtualMachine
    intent: Stop a running virtual machine
    question: How do I shut down a running VM?
  - id: modifyVirtualMachine
    intent: Change a VM's vCPU, RAM or GPU count
    question: Can I add more RAM or GPUs to a VM that's already running?
  - id: deleteVirtualMachine
    intent: Delete a virtual machine permanently
    question: How do I permanently delete a VM and release its resources?
  phrasing_ops: 7
  slug: tensordock-virtual-machines-api
artifact_total: 71
collections:
- collection_type: postman
  name: TensorDock Instances API
  slug: postman-tensordock-instances-api
- collection_type: postman
  name: TensorDock Instances Secrets API
  slug: postman-tensordock-secrets-api
- collection_type: open
  name: TensorDock Marketplace Authorization API
  slug: open-tensordock-authorization-api
- collection_type: open
  name: TensorDock Marketplace Billing API
  slug: open-tensordock-billing-api
- collection_type: open
  name: TensorDock Marketplace Containers API
  slug: open-tensordock-containers-api
- collection_type: open
  name: TensorDock Marketplace Hostnodes API
  slug: open-tensordock-hostnodes-api
- collection_type: open
  name: TensorDock Instances API
  slug: open-tensordock-instances-api
- collection_type: open
  name: TensorDock Marketplace Instant VMs API
  slug: open-tensordock-instant-vms-api
- collection_type: open
  name: TensorDock Instances Secrets API
  slug: open-tensordock-secrets-api
- collection_type: open
  name: TensorDock Marketplace Spot API
  slug: open-tensordock-spot-api
- collection_type: open
  name: TensorDock Marketplace Virtual Machines API
  slug: open-tensordock-virtual-machines-api
common:
- group: other
  href: https://artifacts.apis.io/tensordock/overlays/tensordock-authorization-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tensordock-authorization-api-phrasing-overlay.yaml
- group: design
  href: https://artifacts.apis.io/tensordock/rules/tensordock-rules.yml
  title: ''
  type: Spectral
  url: rules/tensordock-rules.yml
- group: design
  href: https://artifacts.apis.io/tensordock/rules/tensordock-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tensordock-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tensordock/vocabulary/tensordock-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tensordock-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tensordock/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tensordock/data-model/tensordock-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tensordock-data-model.yml
- group: design
  href: https://artifacts.apis.io/tensordock/errors/tensordock-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tensordock-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tensordock/conformance/tensordock-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tensordock-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tensordock/llms/tensordock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tensordock-llms.txt
- group: agent
  href: https://artifacts.apis.io/tensordock/well-known/tensordock-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tensordock-well-known.yml
- group: other
  href: https://artifacts.apis.io/tensordock/hosts/tensordock-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tensordock-hosts.yml
- group: other
  href: https://artifacts.apis.io/tensordock/vendors/tensordock-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tensordock-vendors.yml
- group: build
  href: https://artifacts.apis.io/tensordock/packages/tensordock-packages.yml
  title: ''
  type: Packages
  url: packages/tensordock-packages.yml
- group: start
  title: ''
  type: Login
  url: https://console.tensordock.com/login
- group: company
  title: ''
  type: Website
  url: https://www.tensordock.com/
- group: other
  href: https://artifacts.apis.io/tensordock/capabilities/tensordock-capability-edges.yml
  title: TensorDock Business Capability Map
  type: CapabilityMap
  url: capabilities/tensordock-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tensordock/overview
- group: agent
  href: https://artifacts.apis.io/tensordock/agentic-access/tensordock-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tensordock-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tensordock/security/tensordock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tensordock-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tensordock/authentication/tensordock-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tensordock-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.tensordock.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tensordock.com
- group: docs
  title: API Documentation
  type: Documentation
  url: https://dashboard.tensordock.com/api/docs
- group: docs
  title: Postman API Documentation
  type: Documentation
  url: https://documenter.getpostman.com/view/20973002/2s8YzMYRDc
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://dashboard.tensordock.com/api/docs/getting-started
- group: start
  title: TensorDock Dashboard
  type: Console
  url: https://dashboard.tensordock.com
- group: start
  title: Deploy GPU VM
  type: Sandbox
  url: https://dashboard.tensordock.com/deploy
- group: start
  title: Deploy CPU VM
  type: Sandbox
  url: https://dashboard.tensordock.com/deploy_cpu
- group: start
  title: API Keys
  type: Signup
  url: https://dashboard.tensordock.com/api
- group: company
  title: TensorDock Blog
  type: Blog
  url: https://blog.tensordock.com
- group: auth
  title: Security and Reliability
  type: TrustCenter
  url: https://tensordock.com/security
- group: docs
  title: Legal Information
  type: Documentation
  url: https://docs.tensordock.com/legal-information/legal-information
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.tensordock.com/legal-information/terms-of-service-tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.tensordock.com/legal-information/tensordock-privacy-policy
- group: commercial
  title: Acceptable Use Policy
  type: TermsOfService
  url: https://docs.tensordock.com/legal-information/acceptable-use-policy-aup
- group: docs
  title: Downtime Compensation
  type: Documentation
  url: https://docs.tensordock.com/legal-information/downtime-compensation
- group: docs
  title: Taxes, VAT, GST
  type: Documentation
  url: https://docs.tensordock.com/legal-information/taxes-vat-gst
- group: operate
  title: Support
  type: Support
  url: https://marketplace.tensordock.com/support
- group: operate
  title: FAQ
  type: Support
  url: https://marketplace.tensordock.com/faq
- group: operate
  title: User Suggestions
  type: Forums
  url: https://tensordock.userjot.com/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/TensorDock
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/tensordock
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCsCAK6krPmRe3Y7Hp5QHXQg
- group: operate
  title: TensorDock Discord
  type: Forums
  url: https://discord.gg/Xyzjjuj6zf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tensordock
- group: build
  title: Rust API Wrapper
  type: SDKs
  url: https://github.com/tensordock/tensordock-rs
- group: build
  title: Unofficial Python SDK
  type: SDKs
  url: https://pypi.org/project/tensordock/
- group: build
  title: Whitelabel Storefront Template
  type: Tools
  url: https://github.com/tensordock/dashboard-frontend-template
- group: build
  title: WireGuard Manager
  type: Tools
  url: https://github.com/tensordock/wireguard-manager
- group: build
  title: TensorBlog
  type: Tools
  url: https://github.com/tensordock/tensorblog
- group: build
  title: Hosting Install Scripts
  type: Tools
  url: https://github.com/tensordock/hosting-install
- group: docs
  title: Introduction to Core Compute VMs
  type: Documentation
  url: https://docs.tensordock.com/virtual-machines/introduction-to-core-compute-vms
- group: docs
  title: Spot Instances
  type: Documentation
  url: https://docs.tensordock.com/virtual-machines/spot-instances
- group: docs
  title: cloud-init
  type: Documentation
  url: https://docs.tensordock.com/virtual-machines/cloud-init
- group: docs
  title: SSH Access Guide
  type: Documentation
  url: https://docs.tensordock.com/virtual-machines/how-to-ssh-into-your-instance
- group: docs
  title: RDP Access Guide
  type: Documentation
  url: https://docs.tensordock.com/virtual-machines/how-to-rdp-into-your-instance
- group: docs
  title: Whitelabel Overview
  type: Documentation
  url: https://docs.tensordock.com/whitelabel/overview
- group: docs
  title: Setting Up a Storefront
  type: Documentation
  url: https://docs.tensordock.com/whitelabel/setting-up-a-storefront
- group: start
  title: Become a Host
  type: Signup
  url: https://www.tensordock.com/host.html
- group: commercial
  href: https://artifacts.apis.io/tensordock/plans/tensordock-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tensordock-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tensordock/rate-limits/tensordock-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tensordock-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tensordock/finops/tensordock-finops.yml
  title: ''
  type: FinOps
  url: finops/tensordock-finops.yml
- group: commercial
  title: Pricing
  type: Pricing
  url: https://marketplace.tensordock.com
- group: commercial
  href: https://artifacts.apis.io/tensordock/terms/tensordock-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tensordock-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tensordock/privacy/tensordock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tensordock-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tensordock/eligibility/tensordock-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tensordock-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tensordock/ai-preferences/tensordock-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tensordock-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tensordock/data-license/tensordock-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tensordock-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: TensorDock’s documentation site returns HTML shells and 404 for OpenAPI endpoints, preventing machine‑readable contract discovery.
  evidence:
  - status: 404
    url: https://docs.tensordock.com/api/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25'
description: TensorDock operates a global GPU cloud marketplace that connects independent hardware hosts with customers needing affordable on-demand and spot GPU compute. The platform exposes two REST APIs — the original Marketplace API (v0) at marketplace.tensordock.com and the newer Instances API (v2) at dashboard.tensordock.com — to deploy, manage, and scale virtual machines across 100+ locations in 20+ countries with 42+ GPU models ranging from consumer RTX cards to H100 SXM5. TensorDock targets AI startups, researchers, rendering shops, and gaming services that need cost-effective compute (advertised at up to 80% less than hyperscalers) without quotas or long-term commitments.
examples:
- key_count: 2
  name: TensorDock Create Instance Example
  slug: tensordock-create-instance-example
- key_count: 2
  name: TensorDock Create Secret Example
  slug: tensordock-create-secret-example
- key_count: 2
  name: TensorDock List Hostnodes Example
  slug: tensordock-list-hostnodes-example
- key_count: 2
  name: TensorDock List Instances Example
  slug: tensordock-list-instances-example
- key_count: 2
  name: TensorDock Spot Validate New Example
  slug: tensordock-spot-validate-new-example
features:
- GPU marketplace aggregating 30,000+ GPUs across 100+ locations in 20+ countries
- 42+ NVIDIA GPU models from consumer (RTX 3090/4090/5090) to data center (H100 SXM5, A100, V100, L40S, L4, RTX 6000 Ada, A6000)
- Per-microsecond billing with pay-as-you-go and reserved pricing on request
- On-demand virtual machines with KVM virtualization, root access, and dedicated GPU passthrough
- Spot/interruptible instances with custom bid pricing and soft-validate APIs
- Instant VMs (beta) with sub-30-second deployment from pre-configured templates
- Container deployment, scaling, and termination endpoints
- CPU-only Compute VMs from $0.012/vCPU/hour for transcoding and batch jobs
- Windows 10 and Linux (Ubuntu, Debian, CentOS) images plus custom cloud-init support
- Whitelabel storefront product for resellers and managed cloud providers
- Two REST APIs — Marketplace v0 (api_key + api_token, form parameters) and Instances v2 (Bearer token, JSON:API envelope)
- Secrets API (v2) with SSHKEY and GENERIC/SECRET types, encrypted at rest and in transit
- Hostnode discovery API listing all available GPU/CPU configurations per location
- 99.99% uptime SLA per host with agent-based monitoring and downtime compensation policy
- SSH access revoked from hosts and active monitoring for tenant isolation
- Postman collection covering Authorization, Hostnodes, Virtual Machines, Spot validation, Containers, and Billing endpoint groups
- Rust client wrapper (tensordock-rs) and community Python SDK
- 100 requests per minute per organization on the v2 API
- Customer balance, revenue, and monthly summary endpoints for host operators
finops:
- has_sources: true
  method: derived
  name: TensorDock Finops
  primary_unit: hour
  service_category: ''
  slug: tensordock-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tensordock.png
json_schemas:
- name: AuthCredentials
  property_count: 2
  slug: tensordock-auth-credentials
- name: ContainerDeployRequest
  property_count: 9
  slug: tensordock-container-deploy-request
- name: CreateSecretRequest
  property_count: 1
  slug: tensordock-create-secret-request
- name: DeployRequest
  property_count: 19
  slug: tensordock-deploy-request
- name: DeployResponse
  property_count: 3
  slug: tensordock-deploy-response
- name: HostnodeMap
  property_count: 0
  slug: tensordock-hostnode-map
- name: TensorDock Hostnode
  property_count: 5
  slug: tensordock-hostnode
- name: TensorDock Instance
  property_count: 1
  slug: tensordock-instance
- name: InstantDeployRequest
  property_count: 5
  slug: tensordock-instant-deploy-request
- name: ModifyRequest
  property_count: 7
  slug: tensordock-modify-request
- name: SecretListResponse
  property_count: 1
  slug: tensordock-secret-list-response
- name: SecretResponse
  property_count: 1
  slug: tensordock-secret-response
- name: SpotValidationResponse
  property_count: 4
  slug: tensordock-spot-validation-response
- name: SuccessResponse
  property_count: 2
  slug: tensordock-success-response
- name: VirtualMachine
  property_count: 8
  slug: tensordock-virtual-machine
jsonld:
- class_count: 0
  name: Tensordock Context
  property_count: 9
  slug: tensordock-context
layout: provider
modified: '2026-05-25'
name: TensorDock
nav: Providers
network: true
overview: 'TensorDock publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Instances API, Secrets API, Authorization API, and 6 more. Tagged areas include GPU, Cloud, Marketplace, Compute, and Virtual Machines.


  The TensorDock catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  TensorDock''s developer surface includes authentication, developer portal, documentation, getting-started guide, developer console, sandbox, signup flow, and 61 more developer resources.'
plans:
- name: TensorDock Plans Pricing
  plan_count: 5
  slug: tensordock-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: TensorDock Rate Limits
  slug: tensordock-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TensorDock — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tensordock-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: TensorDock API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 5
  slug: tensordock-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.48
  coverage:
    artifact_dirs: 42
    catalog_earned: 72.0
    catalog_earned_first_party: 12.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 64.6
    developer_ergonomics: 65.7
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tensordock/tensordock-2026-06-20T195118.png
security:
- kind: authentication
  name: TensorDock Authentication
  slug: tensordock-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TensorDock Domain Security
  slug: tensordock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: tensordock-billing-overview
  slug: tensordock-billing-overview
  url: https://artifacts.apis.io/tensordock/skills/tensordock-billing-overview.md
- name: tensordock-create-and-start-instance
  slug: tensordock-create-and-start-instance
  url: https://artifacts.apis.io/tensordock/skills/tensordock-create-and-start-instance.md
- name: tensordock-verify-and-list-authorizations
  slug: tensordock-verify-and-list-authorizations
  url: https://artifacts.apis.io/tensordock/skills/tensordock-verify-and-list-authorizations.md
slug: tensordock
tags:
- GPU
- Cloud
- Marketplace
- Compute
- Virtual Machines
- Artificial Intelligence
- Machine Learning
- Bare Metal
- Spot Instances
- Containers
website: https://www.tensordock.com/
---
