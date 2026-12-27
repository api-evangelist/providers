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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 208
  human_in_the_loop: 10
  name: Nodus Compute Agentic Access
  operation_count: 421
  slug: nodus-compute-agentic-access
  summary_line: 421 operations · 208 acting · 10 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The agentgroups API from Nodus Compute, for agentgroups.
  name: Nodus Compute Agentgroups API
  slug: nodus-compute-agentgroups-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The agentruns API from Nodus Compute, for agentruns.
  name: Nodus Compute Agentruns API
  slug: nodus-compute-agentruns-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The agents API from Nodus Compute, for agents.
  name: Nodus Compute Agents API
  slug: nodus-compute-agents-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The apps API from Nodus Compute, for apps.
  name: Nodus Compute Apps API
  slug: nodus-compute-apps-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The Assets API from Nodus Compute, for assets.
  name: Nodus Compute Assets API
  slug: nodus-compute-assets-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The attempts API from Nodus Compute, for attempts.
  name: Nodus Compute Attempts API
  slug: nodus-compute-attempts-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The Benchmarks API from Nodus Compute, for benchmarks.
  name: Nodus Compute Benchmarks API
  slug: nodus-compute-benchmarks-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The budgets API from Nodus Compute, for budgets.
  name: Nodus Compute Budgets API
  slug: nodus-compute-budgets-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: Read-only cloud inventory, usage, spending, and guided AWS setup. Connecting does not enroll execution capacity.
  name: Nodus Compute Cloud observation API
  slug: nodus-compute-cloud-observation-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The Compute API from Nodus Compute, for compute.
  name: Nodus Compute Compute API
  slug: nodus-compute-compute-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The creditgrants API from Nodus Compute, for creditgrants.
  name: Nodus Compute Creditgrants API
  slug: nodus-compute-creditgrants-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The enrollmenttokens API from Nodus Compute, for enrollmenttokens.
  name: Nodus Compute Enrollmenttokens API
  slug: nodus-compute-enrollmenttokens-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The environments API from Nodus Compute, for environments.
  name: Nodus Compute Environments API
  slug: nodus-compute-environments-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The functioncalls API from Nodus Compute, for functioncalls.
  name: Nodus Compute Functioncalls API
  slug: nodus-compute-functioncalls-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The functions API from Nodus Compute, for functions.
  name: Nodus Compute Functions API
  slug: nodus-compute-functions-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The images API from Nodus Compute, for images.
  name: Nodus Compute Images API
  slug: nodus-compute-images-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The inferenceendpoints API from Nodus Compute, for inferenceendpoints.
  name: Nodus Compute Inferenceendpoints API
  slug: nodus-compute-inferenceendpoints-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The jobs API from Nodus Compute, for jobs.
  name: Nodus Compute Jobs API
  slug: nodus-compute-jobs-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The Managed agents API from Nodus Compute, for managed agents.
  name: Nodus Compute Managed agents API
  slug: nodus-compute-managed-agents-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: Account-qualified text and function-tool model access billed to Nodus credits.
  name: Nodus Compute Managed models API
  slug: nodus-compute-managed-models-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The marketplacecontracts API from Nodus Compute, for marketplacecontracts.
  name: Nodus Compute Marketplacecontracts API
  slug: nodus-compute-marketplacecontracts-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The marketplaceentries API from Nodus Compute, for marketplaceentries.
  name: Nodus Compute Marketplaceentries API
  slug: nodus-compute-marketplaceentries-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The Me API from Nodus Compute, for me.
  name: Nodus Compute Me API
  slug: nodus-compute-me-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The models API from Nodus Compute, for models.
  name: Nodus Compute Models API
  slug: nodus-compute-models-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The nodes API from Nodus Compute, for nodes.
  name: Nodus Compute Nodes API
  slug: nodus-compute-nodes-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The offerings API from Nodus Compute, for offerings.
  name: Nodus Compute Offerings API
  slug: nodus-compute-offerings-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The Operations API from Nodus Compute, for operations.
  name: Nodus Compute Operations API
  slug: nodus-compute-operations-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The pipelines API from Nodus Compute, for pipelines.
  name: Nodus Compute Pipelines API
  slug: nodus-compute-pipelines-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The poolactions API from Nodus Compute, for poolactions.
  name: Nodus Compute Poolactions API
  slug: nodus-compute-poolactions-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: Saved GPU research projects with replaceable compute, browser VS Code, JupyterLab and desktop SSH. Availability requires an enabled deployment and qualified runtime configuration.
  name: Nodus Compute Research workspaces API
  slug: nodus-compute-research-workspaces-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The reservedhosts API from Nodus Compute, for reservedhosts.
  name: Nodus Compute Reservedhosts API
  slug: nodus-compute-reservedhosts-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The RL API from Nodus Compute, for rl.
  name: Nodus Compute RL API
  slug: nodus-compute-rl-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The SSH keys API from Nodus Compute, for ssh keys.
  name: Nodus Compute SSH keys API
  slug: nodus-compute-ssh-keys-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The startupprofilebindings API from Nodus Compute, for startupprofilebindings.
  name: Nodus Compute Startupprofilebindings API
  slug: nodus-compute-startupprofilebindings-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The startupprofiles API from Nodus Compute, for startupprofiles.
  name: Nodus Compute Startupprofiles API
  slug: nodus-compute-startupprofiles-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The sweeps API from Nodus Compute, for sweeps.
  name: Nodus Compute Sweeps API
  slug: nodus-compute-sweeps-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The topups API from Nodus Compute, for topups.
  name: Nodus Compute Topups API
  slug: nodus-compute-topups-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The volumes API from Nodus Compute, for volumes.
  name: Nodus Compute Volumes API
  slug: nodus-compute-volumes-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The webhookendpoints API from Nodus Compute, for webhookendpoints.
  name: Nodus Compute Webhookendpoints API
  slug: nodus-compute-webhookendpoints-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The Webhooks API from Nodus Compute, for webhooks.
  name: Nodus Compute Webhooks API
  slug: nodus-compute-webhooks-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The Workloads API from Nodus Compute, for workloads.
  name: Nodus Compute Workloads API
  slug: nodus-compute-workloads-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The Billing Account API from Nodus Compute, for billing account.
  name: Nodus Compute Billing Account API
  slug: nodus-compute-billing-account-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The Cloud Accounts API from Nodus Compute, for cloud accounts.
  name: Nodus Compute Cloud Accounts API
  slug: nodus-compute-cloud-accounts-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The Connections API from Nodus Compute, for connections.
  name: Nodus Compute Connections API
  slug: nodus-compute-connections-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The Pools API from Nodus Compute, for pools.
  name: Nodus Compute Pools API
  slug: nodus-compute-pools-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The Sandboxes API from Nodus Compute, for sandboxes.
  name: Nodus Compute Sandboxes API
  slug: nodus-compute-sandboxes-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The Secrets API from Nodus Compute, for secrets.
  name: Nodus Compute Secrets API
  slug: nodus-compute-secrets-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The Service Accounts API from Nodus Compute, for service accounts.
  name: Nodus Compute Service Accounts API
  slug: nodus-compute-service-accounts-api
- baseURL: https://api.nodus-compute.ai
  baseurl_source: declared
  description: The Workspaces API from Nodus Compute, for workspaces.
  name: Nodus Compute Workspaces API
  slug: nodus-compute-workspaces-api
artifact_total: 68
common:
- group: agent
  href: https://artifacts.apis.io/nodus-compute/agentic-access/nodus-compute-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nodus-compute-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nodus-compute/rate-limits/nodus-compute-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nodus-compute-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nodus-compute/plans/nodus-compute-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nodus-compute-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nodus-compute/rules/nodus-compute-rules.yml
  title: ''
  type: Spectral
  url: rules/nodus-compute-rules.yml
- group: design
  href: https://artifacts.apis.io/nodus-compute/json-ld/nodus-compute-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nodus-compute-context.jsonld
- group: design
  href: https://artifacts.apis.io/nodus-compute/vocabulary/nodus-compute-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nodus-compute-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nodus-compute/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nodus-compute/data-model/nodus-compute-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nodus-compute-data-model.yml
- group: build
  href: https://artifacts.apis.io/nodus-compute/cli/nodus-compute-cli.yml
  title: ''
  type: CLI
  url: cli/nodus-compute-cli.yml
- group: operate
  href: https://artifacts.apis.io/nodus-compute/changelog/nodus-compute-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nodus-compute-changelog.yml
- group: design
  href: https://artifacts.apis.io/nodus-compute/conventions/nodus-compute-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nodus-compute-conventions.yml
- group: design
  href: https://artifacts.apis.io/nodus-compute/conventions/nodus-compute-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nodus-compute-conventions.yml
- group: design
  href: https://artifacts.apis.io/nodus-compute/lifecycle/nodus-compute-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nodus-compute-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nodus-compute/errors/nodus-compute-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nodus-compute-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nodus-compute/errors/nodus-compute-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nodus-compute-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nodus-compute/conformance/nodus-compute-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nodus-compute-conformance.yml
- group: other
  href: https://artifacts.apis.io/nodus-compute/overlays/nodus-compute-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nodus-compute-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nodus-compute/llms/nodus-compute-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nodus-compute-llms.txt
- group: build
  href: https://artifacts.apis.io/nodus-compute/mcp/nodus-compute-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nodus-compute-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nodus-compute/mcp/nodus-compute-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nodus-compute-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nodus-compute/well-known/nodus-compute-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nodus-compute-well-known.yml
- group: other
  href: https://artifacts.apis.io/nodus-compute/hosts/nodus-compute-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nodus-compute-hosts.yml
- group: other
  href: https://artifacts.apis.io/nodus-compute/vendors/nodus-compute-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nodus-compute-vendors.yml
- group: build
  href: https://artifacts.apis.io/nodus-compute/packages/nodus-compute-packages.yml
  title: ''
  type: SDKs
  url: packages/nodus-compute-packages.yml
- group: build
  href: https://artifacts.apis.io/nodus-compute/packages/nodus-compute-packages.yml
  title: ''
  type: Packages
  url: packages/nodus-compute-packages.yml
- group: auth
  href: https://artifacts.apis.io/nodus-compute/authentication/nodus-compute-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nodus-compute-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nodus-compute/security/nodus-compute-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nodus-compute-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nodus-compute.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nodus-compute.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.nodus-compute.ai/docs/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.nodus-compute.ai/docs/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://www.nodus-compute.ai/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.nodus-compute.ai/changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nodus-compute.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://console.nodus-compute.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nodus-compute.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nodus-compute.ai/privacy/
- group: auth
  title: ''
  type: Security
  url: https://www.nodus-compute.ai/security/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nodus-compute
created: '2026-12-23'
description: Nodus Compute is a GPU compute platform for AI workloads — training, fine-tuning, reinforcement learning, agent sandboxes and inference — that places user code on compatible GPUs and handles execution. It offers BYOCompute (run jobs on your own machines first), Liquid Capacity (lend idle GPUs and earn credits), and Reserved Compute (dedicated GPUs and clusters), and publishes research on runtimes, scheduling and multi-tenant RL.
image: https://www.nodus-compute.ai/og.png
json_schemas:
- name: CloudAccount
  property_count: 5
  slug: nodus-compute-cloud-account
- name: LiquidBillingSummary
  property_count: 12
  slug: nodus-compute-liquid-billing-summary
- name: NativeAccessRequest
  property_count: 6
  slug: nodus-compute-native-access-request
- name: NativeAccessStatus
  property_count: 9
  slug: nodus-compute-native-access-status
- name: NodeRetirement
  property_count: 8
  slug: nodus-compute-node-retirement
- name: WorkspaceSharing
  property_count: 14
  slug: nodus-compute-workspace-sharing
jsonld:
- class_count: 120
  name: Nodus Compute Context
  property_count: 415
  slug: nodus-compute-context
layout: provider
mcp_servers:
- description: Nodus runs one MCP server. The hosted endpoint is streamable HTTP with OAuth sign-in from the client's browser; the local `nodus mcp` command is launched by the client over stdio and acts with the ope
  name: Nodus Compute MCP Server
  slug: nodus
modified: '2026-12-24'
name: Nodus Compute
nav: Providers
network: true
overview: 'Nodus Compute publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 49 APIs, including Agentgroups API, Agentruns API, Agents API, and 46 more. Tagged areas include Company, GPU Compute, AI Infrastructure, Model Training, and Reinforcement Learning.


  The Nodus Compute catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nodus Compute''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 32 more developer resources.'
plans:
- name: Nodus Compute Plans Pricing
  plan_count: 22
  slug: nodus-compute-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 8
  name: Nodus Compute Rate Limits
  slug: nodus-compute-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Nodus Compute API Rules
  rule_count: 48
  severity_counts:
    error: 27
    hint: 0
    info: 4
    warn: 17
  slug: nodus-compute-rules
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.1
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 63.8
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 89.8
      total: 49
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Nodus Compute Authentication
  slug: nodus-compute-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nodus Compute Domain Security
  slug: nodus-compute-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: call-a-remote-function
  slug: nodus-compute-call-a-remote-function
  url: https://artifacts.apis.io/nodus-compute/skills/nodus-compute-call-a-remote-function.md
- name: cap-spending-with-a-budget
  slug: nodus-compute-cap-spending-with-a-budget
  url: https://artifacts.apis.io/nodus-compute/skills/nodus-compute-cap-spending-with-a-budget.md
- name: deploy-an-inference-endpoint
  slug: nodus-compute-deploy-an-inference-endpoint
  url: https://artifacts.apis.io/nodus-compute/skills/nodus-compute-deploy-an-inference-endpoint.md
- name: run-a-training-job
  slug: nodus-compute-run-a-training-job
  url: https://artifacts.apis.io/nodus-compute/skills/nodus-compute-run-a-training-job.md
- name: spin-up-a-sandbox
  slug: nodus-compute-spin-up-a-sandbox
  url: https://artifacts.apis.io/nodus-compute/skills/nodus-compute-spin-up-a-sandbox.md
slug: nodus-compute
tags:
- Company
- GPU Compute
- AI Infrastructure
- Model Training
- Reinforcement Learning
- Inference
- Agent Sandboxes
- Reserved Compute
- BYOCompute
- Y Combinator
website: https://www.nodus-compute.ai/
---
