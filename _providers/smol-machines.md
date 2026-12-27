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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 5
  name: Smol Machines Agentic Access
  operation_count: 82
  slug: smol-machines-agentic-access
  summary_line: 82 operations · 49 acting · 5 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  description: Long-running app deployments
  name: Smol Machines Apps API
  phrasing_intents:
  - id: app_list
    intent: List deployed apps
    question: Which apps are deployed on my smolvm cluster?
  - id: app_deploy
    intent: Deploy an app
    question: How do I deploy a new app to my cluster?
  - id: app_get
    intent: Get an app's details
    question: What are the current settings of a deployed app?
  - id: app_destroy
    intent: Delete an app
    question: How do I delete an app from my cluster?
  - id: app_logs
    intent: Get an app's logs
    question: Where can I read the logs of a deployed app?
  - id: app_promote
    intent: Promote an app to production
    question: How do I promote a deployed app to production?
  - id: app_redeploy
    intent: Redeploy an app
    question: How do I redeploy an app to pick up new configuration?
  - id: app_scale
    intent: Scale an app
    question: How do I scale an app up or down?
  phrasing_ops: 8
  slug: smol-machines-apps-api
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  description: Self-service account and metering
  name: Smol Machines Billing API
  phrasing_intents:
  - id: account_get
    intent: Get my billing account
    question: What billing account is my API key tied to?
  - id: billing_meters
    intent: List billing meters
    question: Which usage meters are available for billing?
  phrasing_ops: 2
  slug: smol-machines-billing-api
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  description: Container management within sandboxes
  name: Smol Machines Containers API
  phrasing_intents:
  - id: list_containers
    intent: List containers in a sandbox
    question: Which containers are running in my sandbox?
  - id: create_container
    intent: Create a container in a sandbox
    question: How do I run a container inside a sandbox?
  - id: delete_container
    intent: Delete a container from a sandbox
    question: How do I remove a container from a sandbox?
  - id: exec_in_container
    intent: Run a command inside a container
    question: Can I run a shell command inside a container without logging in?
  - id: start_container
    intent: Start a container
    question: How do I start a container that is stopped?
  - id: stop_container
    intent: Stop a container
    question: How do I stop a running container?
  phrasing_ops: 6
  slug: smol-machines-containers-api
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  description: Command execution in sandboxes
  name: Smol Machines Execution API
  phrasing_intents:
  - id: exec_command
    intent: Run a command directly in a sandbox
    question: How do I run a shell command inside a sandbox's VM?
  - id: run_command
    intent: Run a command in a temporary image overlay
    question: How do I run a command against an image without creating a sandbox?
  phrasing_ops: 2
  slug: smol-machines-execution-api
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  conformant_ops: 0
  description: Health, probes, and metrics
  name: Smol Machines Health API
  phrasing_intents:
  - id: health_check
    intent: Check the service is up
    question: Is the service up and responding?
  - id: livez
    intent: Check liveness
    question: Is the service alive and accepting requests?
  - id: metrics
    intent: Get service metrics
    question: Where do I get the service's metrics?
  - id: readyz
    intent: Check readiness
    question: Is the service ready to serve traffic?
  phrasing_ops: 4
  slug: smol-machines-health-api
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  description: OCI image management
  name: Smol Machines Images API
  phrasing_intents:
  - id: list_images
    intent: List images in a sandbox
    question: Which images are available in my sandbox?
  - id: pull_image
    intent: Pull an image into a sandbox
    question: How do I pull a container image into a sandbox?
  phrasing_ops: 2
  slug: smol-machines-images-api
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  description: Log streaming
  name: Smol Machines Logs API
  phrasing_intents:
  - id: stream_logs
    intent: Stream a sandbox's console logs
    question: How do I watch the console output of a running sandbox in real time?
  phrasing_ops: 1
  slug: smol-machines-logs-api
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  description: First-class machine lifecycle and exec
  name: Smol Machines API
  phrasing_intents:
  - id: machine_list
    intent: List running machines
    question: Which machines are running on my smolvm cluster?
  - id: machine_create
    intent: Deploy a new machine
    question: How do I deploy a new machine from a source image?
  - id: machine_get
    intent: Get a machine's details
    question: What resources and status does a particular machine have?
  - id: machine_delete
    intent: Delete a machine
    question: How do I permanently remove a machine?
  - id: machine_code
    intent: Run code in a machine
    question: Can I run a code snippet in a machine without opening a shell?
  - id: machine_events
    intent: List a machine's events
    question: What has happened to a machine over time?
  - id: machine_exec
    intent: Run a command in a machine
    question: How do I run a shell command in a machine?
  - id: machine_file_download
    intent: Download a machine's files
    question: Can I download a machine's files for a backup?
  phrasing_ops: 15
  slug: smol-machines-machines-api
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  description: Persistent microVM management
  name: Smol Machines MicroVMs API
  phrasing_intents:
  - id: list_microvms
    intent: List microvms
    question: Which microvms are running on my account?
  - id: create_microvm
    intent: Create a microvm
    question: How do I spin up a new microvm with a given name?
  - id: get_microvm
    intent: Get a microvm's status
    question: Is my microvm running, stopped or in error?
  - id: delete_microvm
    intent: Delete a microvm
    question: How do I delete a microvm I no longer need?
  - id: exec_microvm
    intent: Run a command inside a microvm
    question: Can I run a shell command inside a microvm?
  - id: start_microvm
    intent: Start a microvm
    question: How do I start a stopped microvm?
  - id: stop_microvm
    intent: Stop a microvm
    question: How do I stop a running microvm?
  phrasing_ops: 7
  slug: smol-machines-microvms-api
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  description: Cluster node enrollment and status
  name: Smol Machines Nodes API
  phrasing_intents:
  - id: node_list
    intent: List compute nodes in the cluster
    question: Which compute nodes are in my smolvm cluster?
  - id: node_register
    intent: Register a new compute node
    question: How do I add a new compute node to the cluster?
  - id: node_credential_revoke
    intent: Revoke a node's credentials
    question: How do I revoke a compute node's credentials?
  - id: node_drain
    intent: Drain a compute node
    question: How do I drain a node so no new VMs land on it?
  - id: node_heartbeat
    intent: Send a node heartbeat
    question: How do I tell the cluster a node is still alive?
  phrasing_ops: 5
  slug: smol-machines-nodes-api
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  description: Async operations
  name: Smol Machines Operations API
  phrasing_intents:
  - id: operation_list
    intent: List operations on the cluster
    question: What operations have been run on my smolvm cluster?
  - id: operation_get
    intent: Get an operation
    question: How do I look up one operation by id?
  phrasing_ops: 2
  slug: smol-machines-operations-api
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  description: Quota + rate + budget plans
  name: Smol Machines Plans API
  phrasing_intents:
  - id: plan_list
    intent: List compute plans
    question: What compute plans are available for my smolvm cluster?
  - id: plan_create
    intent: Create a compute plan
    question: How do I cap how many machines a plan can run?
  phrasing_ops: 2
  slug: smol-machines-plans-api
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  description: Warm machine pools
  name: Smol Machines Pools API
  phrasing_intents:
  - id: pool_list
    intent: List machine pools
    question: Which machine pools are available to run VMs?
  - id: pool_create
    intent: Create a machine pool
    question: How do I create a pool of VMs with a specific image?
  - id: pool_claim
    intent: Claim a machine pool
    question: How do I claim a pool so I can run VMs in it?
  phrasing_ops: 3
  slug: smol-machines-pools-api
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  description: Sandbox lifecycle management
  name: Smol Machines Sandboxes API
  slug: smol-machines-sandboxes-api
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  description: Customer accounts (product-backend)
  name: Smol Machines Tenants API
  phrasing_intents:
  - id: tenant_list
    intent: List tenants
    question: Which tenants are running on my cluster?
  - id: tenant_create
    intent: Create a tenant
    question: How do I create a new tenant account?
  - id: tenant_get
    intent: Get a tenant
    question: What plan and status does a tenant have?
  - id: tenant_update
    intent: Update a tenant
    question: How do I change a tenant's plan?
  - id: tenant_reactivate
    intent: Reactivate a suspended tenant
    question: How do I bring a suspended tenant back online?
  - id: tenant_suspend
    intent: Suspend a tenant
    question: How do I suspend a tenant?
  phrasing_ops: 6
  slug: smol-machines-tenants-api
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  description: Node join tokens
  name: Smol Machines Tokens API
  phrasing_intents:
  - id: token_list
    intent: List machine tokens
    question: Which machine tokens exist in my smolvm cluster?
  - id: token_create
    intent: Create a machine token
    question: How do I issue a new token for a machine to join the cluster?
  - id: token_delete
    intent: Delete a machine token
    question: How do I revoke a machine token by its prefix?
  phrasing_ops: 3
  slug: smol-machines-tokens-api
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  description: Usage and billing
  name: Smol Machines Usage API
  phrasing_intents:
  - id: usage_query
    intent: Query usage across the cluster
    question: How much CPU and memory are my machines using across the cluster?
  phrasing_ops: 1
  slug: smol-machines-usage-api
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  description: Persistent volumes
  name: Smol Machines Volumes API
  phrasing_intents:
  - id: volume_list
    intent: List volumes
    question: Which volumes exist in my cluster?
  - id: volume_create
    intent: Create a volume
    question: How do I create a new volume for a machine?
  - id: volume_get
    intent: Get a volume
    question: What size and node is a particular volume on?
  - id: volume_delete
    intent: Delete a volume
    question: How do I delete a volume I no longer use?
  phrasing_ops: 4
  slug: smol-machines-volumes-api
- baseURL: https://api.smolmachines.com
  baseurl_source: declared
  description: API key management
  name: Smol Machines API Keys API
  phrasing_intents:
  - id: apikey_list
    intent: List API keys
    question: Which API keys have been issued to my account?
  - id: apikey_create
    intent: Create an API key
    question: How do I generate a new API key for my account?
  - id: apikey_delete
    intent: Revoke an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 3
  slug: smol-machines-api-keys-api
artifact_total: 48
collections:
- collection_type: open
  name: smolfleet apikeys API
  slug: open-smol-machines-apikeys-api
- collection_type: open
  name: smolfleet apikeys apps API
  slug: open-smol-machines-apps-api
- collection_type: open
  name: smolfleet apikeys billing API
  slug: open-smol-machines-billing-api
- collection_type: open
  name: smolfleet apikeys Containers API
  slug: open-smol-machines-containers-api
- collection_type: open
  name: smolfleet apikeys Execution API
  slug: open-smol-machines-execution-api
- collection_type: open
  name: smolfleet apikeys health API
  slug: open-smol-machines-health-api
- collection_type: open
  name: smolfleet apikeys Images API
  slug: open-smol-machines-images-api
- collection_type: open
  name: smolfleet apikeys Logs API
  slug: open-smol-machines-logs-api
- collection_type: open
  name: smolfleet apikeys machines API
  slug: open-smol-machines-machines-api
- collection_type: open
  name: smolfleet apikeys MicroVMs API
  slug: open-smol-machines-microvms-api
- collection_type: open
  name: smolfleet apikeys nodes API
  slug: open-smol-machines-nodes-api
- collection_type: open
  name: smolfleet apikeys operations API
  slug: open-smol-machines-operations-api
- collection_type: open
  name: smolfleet apikeys plans API
  slug: open-smol-machines-plans-api
- collection_type: open
  name: smolfleet apikeys pools API
  slug: open-smol-machines-pools-api
- collection_type: open
  name: smolfleet apikeys Sandboxes API
  slug: open-smol-machines-sandboxes-api
- collection_type: open
  name: smolfleet apikeys tenants API
  slug: open-smol-machines-tenants-api
- collection_type: open
  name: smolfleet apikeys tokens API
  slug: open-smol-machines-tokens-api
- collection_type: open
  name: smolfleet apikeys usage API
  slug: open-smol-machines-usage-api
- collection_type: open
  name: smolfleet apikeys volumes API
  slug: open-smol-machines-volumes-api
common:
- group: commercial
  href: https://artifacts.apis.io/smol-machines/plans/smol-machines-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smol-machines-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/smol-machines/capabilities/smol-machines-capability-edges.yml
  title: Smol Machines Business Capability Map
  type: CapabilityMap
  url: capabilities/smol-machines-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.smolmachines.com/
- group: other
  href: https://artifacts.apis.io/smol-machines/overlays/smol-machines-smolfleet-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/smol-machines-smolfleet-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/smol-machines/authentication/smol-machines-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smol-machines-authentication.yml
- group: auth
  href: https://artifacts.apis.io/smol-machines/security/smol-machines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smol-machines-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/smol-machines/agentic-access/smol-machines-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smol-machines-agentic-access.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://smolmachines.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://smolmachines.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://smolmachines.com/docs/cloud-api
- group: start
  title: ''
  type: GettingStarted
  url: https://smolmachines.com/docs/quickstart
- group: start
  title: ''
  type: Quickstart
  url: https://smolmachines.com/docs/cloud-quickstart
- group: start
  title: ''
  type: SignUp
  url: https://smolmachines.com/console
- group: commercial
  title: ''
  type: Pricing
  url: https://smolmachines.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smolmachines.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smolmachines.com/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://smolmachines.com/engineering
- group: operate
  title: ''
  type: StatusPage
  url: https://smolmachines.com/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smol-machines
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/E5r8rEWY9J
- group: start
  title: ''
  type: Registry
  url: https://smolmachines.com/registry
- group: docs
  href: https://artifacts.apis.io/smol-machines/openapi/_original/smol-machines-smolfleet-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/smol-machines-smolfleet-openapi.json
- group: docs
  href: https://artifacts.apis.io/smol-machines/openapi/_original/smol-machines-smolvm-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/smol-machines-smolvm-openapi.json
- group: agent
  href: https://artifacts.apis.io/smol-machines/llms/smol-machines-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smol-machines-llms.txt
- group: build
  href: https://artifacts.apis.io/smol-machines/packages/smol-machines-packages.yml
  title: ''
  type: Packages
  url: packages/smol-machines-packages.yml
- group: build
  href: https://artifacts.apis.io/smol-machines/packages/smol-machines-packages.yml
  title: ''
  type: SDKs
  url: packages/smol-machines-packages.yml
- group: build
  href: https://artifacts.apis.io/smol-machines/cli/smol-machines-cli.yml
  title: ''
  type: CLI
  url: cli/smol-machines-cli.yml
- group: agent
  href: https://artifacts.apis.io/smol-machines/mcp/smol-machines-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/smol-machines-mcp.yml
- group: agent
  href: https://artifacts.apis.io/smol-machines/well-known/smol-machines-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smol-machines-well-known.yml
- group: design
  href: https://artifacts.apis.io/smol-machines/conformance/smol-machines-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smol-machines-conformance.yml
- group: design
  href: https://artifacts.apis.io/smol-machines/errors/smol-machines-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smol-machines-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smol-machines/lifecycle/smol-machines-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/smol-machines-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/smol-machines/conventions/smol-machines-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smol-machines-conventions.yml
- group: operate
  href: https://artifacts.apis.io/smol-machines/changelog/smol-machines-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/smol-machines-changelog.yml
- group: design
  href: https://artifacts.apis.io/smol-machines/data-model/smol-machines-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smol-machines-data-model.yml
- group: agent
  href: https://artifacts.apis.io/smol-machines/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/smol-machines/terms/smol-machines-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smol-machines-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smol-machines/privacy/smol-machines-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smol-machines-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smol-machines/eligibility/smol-machines-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smol-machines-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/smol-machines/smolvm
created: '2026-07-17'
description: Smol Machines (smol machines, inc.) is a Y Combinator-backed developer infrastructure company building portable, self-contained Linux microVMs. Its open-source `smolvm` engine and `smol` CLI (both Rust, Apache-2.0) boot hardware-isolated virtual machines from any OCI image in under 200ms — on a laptop, in the smolfleet cloud, or self-hosted — with no daemon and no Docker. The same Machine API runs locally as an in-process microVM or against the hosted smolfleet control plane at api.smolmachines.com, so teams sandbox untrusted code and AI-agent workloads, ship stateful `.smolmachine` artifacts, and deploy machines across a cluster without changing a line. Node and Python SDKs (`smolmachines`), a local REST API, and a cloud REST API are all public.
finops:
- has_sources: true
  method: derived
  name: Smol Machines Finops
  primary_unit: monthly fee
  service_category: ''
  slug: smol-machines-finops
  template: false
image: https://smolmachines.com/install.sh
layout: provider
modified: '2026-09-16'
name: Smol Machines
nav: Providers
network: true
overview: 'Smol Machines publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Apps API, Billing API, Containers API, and 16 more. Tagged areas include Company, MicroVM, Sandbox, Virtualization, and Developer Tools.


  The Smol Machines catalog on APIs.io includes 1 Spectral governance ruleset.


  Smol Machines'' developer surface includes authentication, documentation, API reference, getting-started guide, quickstart, signup flow, pricing, and 33 more developer resources.'
plans:
- name: Smol Machines Plans Pricing
  plan_count: 9
  slug: smol-machines-plans-pricing
- name: Smol Machines Price Estimates
  plan_count: 0
  slug: smol-machines-price-estimates
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Smol Machines API Rules
  rule_count: 53
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 11
  slug: smol-machines-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.48
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 48.6
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 56.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 68.4
      derived: 0
      marker_coverage: 68.4
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/smol-machines/smol-machines-2026-08-17T081934.png
security:
- kind: authentication
  name: Smol Machines Authentication
  slug: smol-machines-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Smol Machines Domain Security
  slug: smol-machines-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Deploy and scale an app on smolfleet
  slug: smol-machines-deploy-and-scale-app
  url: https://artifacts.apis.io/smol-machines/skills/smol-machines-deploy-and-scale-app.md
- name: Sandbox and run code on the local smolvm API
  slug: smol-machines-local-sandbox-exec
  url: https://artifacts.apis.io/smol-machines/skills/smol-machines-local-sandbox-exec.md
- name: Run untrusted code in a cloud microVM
  slug: smol-machines-run-untrusted-code-cloud
  url: https://artifacts.apis.io/smol-machines/skills/smol-machines-run-untrusted-code-cloud.md
slug: smol-machines
tags:
- Company
- MicroVM
- Sandbox
- Virtualization
- Developer Tools
- Infrastructure
- AI Agents
- Code Execution
- Containers
- Cloud
website: https://www.smolmachines.com/
---
