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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Terraform Agentic Access
  operation_count: 48
  slug: terraform-agentic-access
  summary_line: 48 operations · 23 acting
api_count: 2
apis:
- baseURL: https://registry.terraform.io
  baseurl_source: contract
  conformant_ops: 1
  description: Browse and search Terraform modules in the public registry
  name: Terraform Modules API
  phrasing_intents:
  - id: ListModules
    intent: List modules in the registry
    question: Which Terraform modules are available in the registry?
  - id: ListModulesByNamespace
    intent: List modules from one namespace
    question: What modules has a particular user or organization published?
  - id: SearchModules
    intent: Search modules by keyword
    question: How do I find a module by keyword?
  - id: GetModuleLatestVersions
    intent: Get the latest version of a module
    question: What is the latest version of a module across all providers?
  - id: GetModuleLatestVersion
    intent: Get a module's latest version for one provider
    question: What is the latest version of a module for a specific provider?
  - id: ListModuleVersions
    intent: List versions of a module for a provider
    question: Which versions of a module are available for one provider?
  - id: GetModuleVersion
    intent: Get a module version's details
    question: What does a specific module version contain?
  - id: DownloadModuleLatestVersion
    intent: Download a module's latest version
    question: How do I download the latest version of a module?
  phrasing_ops: 10
  slug: terraform-modules-api
- baseURL: https://app.terraform.io/api/v2
  baseurl_source: declared
  description: Manage HCP Terraform organizations
  name: Terraform Organizations API
  phrasing_intents:
  - id: ListOrganizations
    intent: List organizations
    question: Which Terraform Cloud organizations can I access?
  - id: CreateOrganization
    intent: Create an organization
    question: How do I create a new Terraform organization?
  - id: GetOrganization
    intent: Get an organization
    question: What are the details of one organization?
  - id: UpdateOrganization
    intent: Update an organization
    question: Can I change an organization's settings after creating it?
  - id: DeleteOrganization
    intent: Delete an organization
    question: How do I destroy an organization?
  phrasing_ops: 5
  slug: terraform-organizations-api
- baseURL: https://app.terraform.io/api/v2
  baseurl_source: declared
  description: Manage Sentinel and OPA policies
  name: Terraform Policies API
  phrasing_intents:
  - id: ListPolicies
    intent: List Sentinel and OPA policies
    question: Which Sentinel and OPA policies exist in my organization?
  - id: CreatePolicy
    intent: Create a Sentinel or OPA policy
    question: How do I create a new Sentinel or OPA policy?
  - id: GetPolicy
    intent: Get a policy's details
    question: What is the definition of a specific policy?
  - id: DeletePolicy
    intent: Delete a policy
    question: How do I delete a Sentinel or OPA policy?
  phrasing_ops: 4
  slug: terraform-policies-api
- baseURL: https://app.terraform.io/api/v2
  baseurl_source: declared
  description: Manage projects within organizations
  name: Terraform Projects API
  phrasing_intents:
  - id: ListProjects
    intent: List Terraform projects in an organization
    question: Which Terraform projects exist in my organization?
  - id: CreateProject
    intent: Create a Terraform project
    question: How do I create a new Terraform project?
  - id: GetProject
    intent: Get a Terraform project
    question: What are the details of a specific Terraform project?
  - id: UpdateProject
    intent: Update a Terraform project
    question: Can I rename an existing Terraform project?
  - id: DeleteProject
    intent: Delete a Terraform project
    question: How do I delete a Terraform project?
  phrasing_ops: 5
  slug: terraform-projects-api
- baseURL: https://app.terraform.io/api/v2
  baseurl_source: declared
  description: Manage Terraform runs and plan/apply lifecycle
  name: Terraform Runs API
  phrasing_intents:
  - id: CreateRun
    intent: Start a Terraform run in a workspace
    question: How do I kick off a new Terraform run for a workspace?
  - id: GetRun
    intent: Get details of a Terraform run
    question: What is the status of a specific Terraform run?
  - id: ApplyRun
    intent: Apply a paused Terraform run
    question: How do I apply a Terraform run that is waiting for confirmation?
  - id: DiscardRun
    intent: Discard a Terraform run before it is applied
    question: How do I throw away a Terraform run I no longer want?
  - id: CancelRun
    intent: Cancel a running Terraform run
    question: How do I stop a Terraform run that is in progress?
  - id: ListWorkspaceRuns
    intent: List runs for a workspace
    question: Which Terraform runs have run in a workspace?
  phrasing_ops: 6
  slug: terraform-runs-api
- baseURL: https://app.terraform.io/api/v2
  baseurl_source: declared
  description: Manage workspace state versions
  name: Terraform State Versions API
  phrasing_intents:
  - id: ListStateVersions
    intent: List a workspace's state versions
    question: What state versions exist for my Terraform Cloud workspace?
  - id: CreateStateVersion
    intent: Upload a new state version
    question: How do I upload a new state file to a workspace?
  - id: GetStateVersion
    intent: Get a state version
    question: What is stored in a particular state version?
  phrasing_ops: 3
  slug: terraform-state-versions-api
- baseURL: https://app.terraform.io/api/v2
  baseurl_source: declared
  description: Manage teams and memberships
  name: Terraform Teams API
  phrasing_intents:
  - id: ListTeams
    intent: List teams in an organization
    question: Which teams exist in my Terraform Cloud organization?
  - id: CreateTeam
    intent: Create a team in an organization
    question: How do I create a new team for my organization?
  - id: GetTeam
    intent: Get a team's details
    question: What are the details of a specific team?
  - id: DeleteTeam
    intent: Delete a team
    question: How do I delete a team from my organization?
  phrasing_ops: 4
  slug: terraform-teams-api
- baseURL: https://app.terraform.io/api/v2
  baseurl_source: declared
  description: Manage workspace and variable sets
  name: Terraform Variables API
  phrasing_intents:
  - id: ListWorkspaceVariables
    intent: List a workspace's variables
    question: What variables are set on my Terraform Cloud workspace?
  - id: CreateWorkspaceVariable
    intent: Create a variable in a workspace
    question: How do I add a new variable to a Terraform Cloud workspace?
  - id: UpdateWorkspaceVariable
    intent: Update a workspace variable
    question: How do I change an existing variable in a workspace?
  - id: DeleteWorkspaceVariable
    intent: Delete a variable from a workspace
    question: How do I remove a variable from a Terraform Cloud workspace?
  phrasing_ops: 4
  slug: terraform-variables-api
- baseURL: https://app.terraform.io/api/v2
  baseurl_source: declared
  description: Manage infrastructure workspaces
  name: Terraform Workspaces API
  phrasing_intents:
  - id: ListWorkspaces
    intent: List workspaces in an organization
    question: Which Terraform workspaces exist in my organization?
  - id: CreateWorkspace
    intent: Create a workspace
    question: How do I create a new Terraform workspace?
  - id: GetWorkspace
    intent: Get a workspace
    question: What are the settings of one workspace?
  - id: UpdateWorkspace
    intent: Update a workspace's settings
    question: Can I change the settings of an existing workspace?
  - id: DeleteWorkspace
    intent: Destroy a workspace and its contents
    question: How do I permanently delete a workspace?
  - id: LockWorkspace
    intent: Lock a workspace to prevent runs
    question: How do I stop runs from running in a workspace?
  - id: UnlockWorkspace
    intent: Unlock a locked workspace
    question: How do I allow runs to run in a locked workspace again?
  phrasing_ops: 7
  slug: terraform-workspaces-api
arazzos:
- description: List everything a namespace publishes, then read the flagship module's versions and download metrics.
  name: Terraform Audit a Namespace's Published Modules
  slug: terraform-audit-namespace-modules-workflow
- description: Sweep an organization for its projects, workspaces, teams, and policies in one pass.
  name: Terraform Audit an Organization's Full Inventory
  slug: terraform-audit-organization-inventory-workflow
- description: Locate an in-flight run on a workspace, cancel it, and unlock the workspace.
  name: Terraform Find and Cancel a Stuck Run
  slug: terraform-cancel-stuck-run-workflow
- description: Queue a destroy run, apply it, then delete the emptied workspace.
  name: Terraform Destroy Infrastructure and Delete the Workspace
  slug: terraform-destroy-workspace-workflow
- description: Search the public registry for a module, read its latest version, and check its versions and download counts.
  name: Terraform Discover a Registry Module and Vet It
  slug: terraform-discover-module-workflow
- description: Lock a workspace, read its current state serial, upload a new state version, and unlock.
  name: Terraform Push a New State Version Under Lock
  slug: terraform-migrate-state-version-workflow
- description: Check whether a policy already exists in an organization, create it if not, and read it back.
  name: Terraform Onboard a Sentinel or OPA Policy
  slug: terraform-onboard-policy-workflow
- description: Create a project in an organization, place a workspace in it, and list the project's workspaces.
  name: Terraform Onboard a Project and Its First Workspace
  slug: terraform-onboard-project-workflow
- description: Check an organization's teams for a name, create the team if missing, and read it back.
  name: Terraform Onboard a Team into an Organization
  slug: terraform-onboard-team-workflow
- description: Compare a module's latest version against the version you intend to pin, then resolve that exact version's download source.
  name: Terraform Pin a Module to a Specific Version and Resolve Its Source
  slug: terraform-pin-module-version-workflow
- description: Queue a run, poll the plan to completion, then confirm or throw it away.
  name: Terraform Plan a Run and Apply or Discard It
  slug: terraform-plan-and-apply-run-workflow
- description: Verify an organization, create a workspace, seed its variables, and read it back.
  name: Terraform Provision a Workspace with Initial Variables
  slug: terraform-provision-workspace-workflow
- description: Set a workspace variable to a value whether or not it already exists.
  name: Terraform Upsert a Workspace Variable
  slug: terraform-upsert-workspace-variable-workflow
artifact_total: 50
collections:
- collection_type: open
  name: HCP Terraform API
  slug: open-hcp-terraform
- collection_type: open
  name: HCP Terraform Modules API
  slug: open-terraform-modules-api
- collection_type: open
  name: HCP Terraform Modules Organizations API
  slug: open-terraform-organizations-api
- collection_type: open
  name: HCP Terraform Modules Policies API
  slug: open-terraform-policies-api
- collection_type: open
  name: HCP Terraform Modules Projects API
  slug: open-terraform-projects-api
- collection_type: open
  name: Terraform Registry API
  slug: open-terraform-registry
- collection_type: open
  name: HCP Terraform Modules Runs API
  slug: open-terraform-runs-api
- collection_type: open
  name: HCP Terraform Modules State Versions API
  slug: open-terraform-state-versions-api
- collection_type: open
  name: HCP Terraform Modules Teams API
  slug: open-terraform-teams-api
- collection_type: open
  name: HCP Terraform Modules Variables API
  slug: open-terraform-variables-api
- collection_type: open
  name: HCP Terraform Modules Workspaces API
  slug: open-terraform-workspaces-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/terraform/overview
- group: commercial
  href: https://artifacts.apis.io/terraform/plans/terraform-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/terraform-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/terraform/rate-limits/terraform-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/terraform-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/terraform/finops/terraform-finops.yml
  title: ''
  type: FinOps
  url: finops/terraform-finops.yml
- group: other
  href: https://artifacts.apis.io/terraform/capabilities/terraform-capability-edges.yml
  title: Terraform Business Capability Map
  type: CapabilityMap
  url: capabilities/terraform-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/terraform/agentic-access/terraform-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/terraform-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/terraform/security/terraform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terraform-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/terraform/authentication/terraform-authentication.yml
  title: ''
  type: Authentication
  url: authentication/terraform-authentication.yml
- group: build
  href: https://artifacts.apis.io/terraform/packages/terraform-packages.yml
  title: ''
  type: Packages
  url: packages/terraform-packages.yml
- group: agent
  href: https://artifacts.apis.io/terraform/well-known/terraform-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/terraform-well-known.yml
- group: agent
  href: https://artifacts.apis.io/terraform/mcp/terraform-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/terraform-mcp.yml
- group: agent
  href: https://artifacts.apis.io/terraform/llms/terraform-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/terraform-llms.txt
- group: other
  href: https://artifacts.apis.io/terraform/overlays/terraform-hcp-terraform-overlay.yaml
  title: HCP Terraform API Overlay
  type: Overlay
  url: overlays/terraform-hcp-terraform-overlay.yaml
- group: other
  href: https://artifacts.apis.io/terraform/overlays/terraform-terraform-registry-overlay.yaml
  title: Terraform Registry API Overlay
  type: Overlay
  url: overlays/terraform-terraform-registry-overlay.yaml
- group: design
  href: https://artifacts.apis.io/terraform/conformance/terraform-conformance.yml
  title: ''
  type: Conformance
  url: conformance/terraform-conformance.yml
- group: design
  href: https://artifacts.apis.io/terraform/errors/terraform-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/terraform-problem-types.yml
- group: design
  href: https://artifacts.apis.io/terraform/lifecycle/terraform-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/terraform-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/terraform/conventions/terraform-conventions.yml
  title: ''
  type: Conventions
  url: conventions/terraform-conventions.yml
- group: operate
  href: https://artifacts.apis.io/terraform/changelog/terraform-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/terraform-changelog.yml
- group: build
  href: https://artifacts.apis.io/terraform/cli/terraform-cli.yml
  title: ''
  type: CLI
  url: cli/terraform-cli.yml
- group: design
  href: https://artifacts.apis.io/terraform/data-model/terraform-data-model.yml
  title: ''
  type: DataModel
  url: data-model/terraform-data-model.yml
- group: auth
  href: https://artifacts.apis.io/terraform/security/terraform-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/terraform-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/terraform/security/terraform-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/terraform-trust-center.yml
- group: start
  title: HashiCorp Developer Portal
  type: Portal
  url: https://developer.hashicorp.com/terraform
- group: other
  title: Terraform GitHub Organization
  type: Repository
  url: https://github.com/hashicorp/terraform
- group: start
  title: Terraform Registry
  type: Portal
  url: https://registry.terraform.io
- group: start
  title: HCP Terraform
  type: Portal
  url: https://app.terraform.io
- group: operate
  title: Terraform Changelog
  type: ChangeLog
  url: https://github.com/hashicorp/terraform/blob/main/CHANGELOG.md
- group: operate
  title: Terraform Community Forum
  type: Forums
  url: https://discuss.hashicorp.com/c/terraform-core
- group: other
  title: Terraform GitHub CLI
  type: Repository
  url: https://github.com/hashicorp/terraform
- group: build
  title: Terraform CDK
  type: SDKs
  url: https://github.com/hashicorp/terraform-cdk
- group: build
  title: Terraform Go SDK
  type: SDKs
  url: https://github.com/hashicorp/go-tfe
- group: company
  title: ''
  type: Blog
  url: https://www.hashicorp.com/en/blog
- group: design
  href: https://artifacts.apis.io/terraform/arazzo/terraform-provision-workspace-workflow.yml
  title: Terraform Provision a Workspace with Initial Variables
  type: Arazzo
  url: arazzo/terraform-provision-workspace-workflow.yml
- group: design
  href: https://artifacts.apis.io/terraform/arazzo/terraform-plan-and-apply-run-workflow.yml
  title: Terraform Plan a Run and Apply or Discard It
  type: Arazzo
  url: arazzo/terraform-plan-and-apply-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/terraform/arazzo/terraform-destroy-workspace-workflow.yml
  title: Terraform Destroy Infrastructure and Delete the Workspace
  type: Arazzo
  url: arazzo/terraform-destroy-workspace-workflow.yml
- group: design
  href: https://artifacts.apis.io/terraform/arazzo/terraform-upsert-workspace-variable-workflow.yml
  title: Terraform Upsert a Workspace Variable
  type: Arazzo
  url: arazzo/terraform-upsert-workspace-variable-workflow.yml
- group: design
  href: https://artifacts.apis.io/terraform/arazzo/terraform-cancel-stuck-run-workflow.yml
  title: Terraform Find and Cancel a Stuck Run
  type: Arazzo
  url: arazzo/terraform-cancel-stuck-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/terraform/arazzo/terraform-migrate-state-version-workflow.yml
  title: Terraform Push a New State Version Under Lock
  type: Arazzo
  url: arazzo/terraform-migrate-state-version-workflow.yml
- group: design
  href: https://artifacts.apis.io/terraform/arazzo/terraform-onboard-project-workflow.yml
  title: Terraform Onboard a Project and Its First Workspace
  type: Arazzo
  url: arazzo/terraform-onboard-project-workflow.yml
- group: design
  href: https://artifacts.apis.io/terraform/arazzo/terraform-onboard-policy-workflow.yml
  title: Terraform Onboard a Sentinel or OPA Policy
  type: Arazzo
  url: arazzo/terraform-onboard-policy-workflow.yml
- group: design
  href: https://artifacts.apis.io/terraform/arazzo/terraform-onboard-team-workflow.yml
  title: Terraform Onboard a Team into an Organization
  type: Arazzo
  url: arazzo/terraform-onboard-team-workflow.yml
- group: design
  href: https://artifacts.apis.io/terraform/arazzo/terraform-audit-organization-inventory-workflow.yml
  title: Terraform Audit an Organization's Full Inventory
  type: Arazzo
  url: arazzo/terraform-audit-organization-inventory-workflow.yml
- group: design
  href: https://artifacts.apis.io/terraform/arazzo/terraform-discover-module-workflow.yml
  title: Terraform Discover a Registry Module and Vet It
  type: Arazzo
  url: arazzo/terraform-discover-module-workflow.yml
- group: design
  href: https://artifacts.apis.io/terraform/arazzo/terraform-pin-module-version-workflow.yml
  title: Terraform Pin a Module to a Specific Version and Resolve Its Source
  type: Arazzo
  url: arazzo/terraform-pin-module-version-workflow.yml
- group: design
  href: https://artifacts.apis.io/terraform/arazzo/terraform-audit-namespace-modules-workflow.yml
  title: Terraform Audit a Namespace's Published Modules
  type: Arazzo
  url: arazzo/terraform-audit-namespace-modules-workflow.yml
created: '2026-03-16'
description: HashiCorp Terraform is an open-source infrastructure-as-code tool that enables teams to define, provision, and manage cloud infrastructure using a declarative configuration language (HCL). HCP Terraform and Terraform Enterprise expose a comprehensive REST API for automating workspace management, runs, state, policies, and access control.
examples:
- key_count: 2
  name: Hcp Terraform Create Run Example
  slug: hcp-terraform-create-run-example
- key_count: 2
  name: Hcp Terraform List Workspaces Example
  slug: hcp-terraform-list-workspaces-example
finops:
- has_sources: false
  method: generated
  name: Terraform Finops
  primary_unit: request
  service_category: API
  slug: terraform-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/terraform.png
json_schemas:
- name: Terraform Run
  property_count: 4
  slug: terraform-run
- name: Terraform Workspace
  property_count: 4
  slug: terraform-workspace
json_structures:
- name: Terraform Workspace Structure
  property_count: 0
  slug: terraform-workspace-structure
jsonld:
- class_count: 33
  name: Terraform Context
  property_count: 0
  slug: terraform-context
layout: provider
mcp_servers:
- description: 'HashiCorp publishes an official open-source Terraform MCP server that exposes the Terraform Registry APIs and HCP Terraform / Terraform Enterprise workspace operations to AI agents. It is self-hosted '
  name: Terraform MCP Server
  slug: terraform
modified: '2026-06-20'
name: Terraform
nav: Providers
network: true
overview: 'Terraform publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Modules API, Organizations API, Policies API, and 6 more. Tagged areas include Infrastructure as Code, Cloud Infrastructure, DevOps, Open Source, and HashiCorp.


  The Terraform catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Terraform''s developer surface includes authentication, changelog, CLI, developer portal, engineering blog, and 41 more developer resources.'
plans:
- name: Terraform Plans Pricing
  plan_count: 3
  slug: terraform-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Terraform Rate Limits
  slug: terraform-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Terraform — hcp terraform rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 8
  slug: hcp-terraform-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Terraform — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: terraform-jsonschema-spectral-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.77
  coverage:
    artifact_dirs: 35
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 66.1
    developer_ergonomics: 54.7
    discoverability: 65.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/terraform/terraform-2026-06-20T195132.png
security:
- kind: authentication
  name: Terraform Authentication
  slug: terraform-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Terraform Domain Security
  slug: terraform-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Terraform Vulnerability Disclosure
  slug: terraform-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Terraform Trust Center
  slug: terraform-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, ISO 27017, ISO 27018
slug: terraform
tags:
- Infrastructure as Code
- Cloud Infrastructure
- DevOps
- Open Source
- HashiCorp
website: https://developer.hashicorp.com/terraform
---
