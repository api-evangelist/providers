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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_registry_listing: listed
    mcp_server: templated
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Azure Pipelines Agentic Access
  operation_count: 20
  slug: microsoft-azure-pipelines-agentic-access
  summary_line: 20 operations · 6 acting
api_count: 2
apis:
- description: REST API for managing build definitions, queuing builds, and retrieving build results, artifacts, tags, and logs. Supports the full lifecycle of continuous integration builds in Azure DevOps, includin
  name: Azure Pipelines Build REST API
  slug: azure-pipelines-build-rest-api
- description: REST API for managing release definitions, creating and tracking releases, and configuring deployment approvals. Enables programmatic control of the continuous delivery process including defining rele
  name: Azure Pipelines Release REST API
  slug: azure-pipelines-release-rest-api
- description: REST API for managing pipeline approvals and checks on resources such as environments, service connections, agent pools, variable groups, and secure files. Provides the ability to create and modify ch
  name: Azure Pipelines Approvals and Checks REST API
  slug: azure-pipelines-approvals-and-checks-rest-api
- baseURL: https://dev.azure.com/{organization}/{project}/_apis
  baseurl_source: declared
  description: Operations for listing and retrieving artifacts produced by pipeline runs including compiled outputs, test results, and published files.
  name: Azure Pipelines Artifacts API
  phrasing_intents:
  - id: listRunArtifacts
    intent: List artifacts from a pipeline run
    question: Which compiled binaries or test results did a pipeline run publish?
  phrasing_ops: 1
  slug: microsoft-azure-pipelines-artifacts-api
- baseURL: https://dev.azure.com/{organization}/{project}/_apis
  baseurl_source: declared
  description: Operations for listing and retrieving build artifacts including compiled binaries, test results, and other published output files.
  name: Azure Pipelines Build Artifacts API
  phrasing_intents:
  - id: listBuildArtifacts
    intent: List artifacts published by a build
    question: Which binaries or packages did a build publish?
  - id: getBuildArtifact
    intent: Get a named artifact from a build
    question: Where do I download a specific file from a build?
  phrasing_ops: 2
  slug: microsoft-azure-pipelines-build-artifacts-api
- baseURL: https://dev.azure.com/{organization}/{project}/_apis
  baseurl_source: declared
  description: Operations for creating, listing, retrieving, and updating build pipeline definitions that specify how builds are executed.
  name: Azure Pipelines Build Definitions API
  phrasing_intents:
  - id: listBuildDefinitions
    intent: List build definitions
    question: Which build definitions exist in my Azure DevOps project?
  - id: getBuildDefinition
    intent: Get a build definition
    question: How do I see the full configuration of one build definition?
  phrasing_ops: 2
  slug: microsoft-azure-pipelines-build-definitions-api
- baseURL: https://dev.azure.com/{organization}/{project}/_apis
  baseurl_source: declared
  description: Operations for managing tags on builds for categorization, filtering, and retention policy purposes.
  name: Azure Pipelines Build Tags API
  phrasing_intents:
  - id: listBuildTags
    intent: List tags on a build
    question: Which tags are attached to a particular build?
  - id: addBuildTag
    intent: Add a tag to a build
    question: How do I tag a build so I can filter it later?
  - id: deleteBuildTag
    intent: Remove a tag from a build
    question: Can I take a tag off a build?
  phrasing_ops: 3
  slug: microsoft-azure-pipelines-build-tags-api
- baseURL: https://dev.azure.com/{organization}/{project}/_apis
  baseurl_source: declared
  description: Operations for queuing, listing, retrieving, and updating builds including filtering by status, result, branch, and definition.
  name: Azure Pipelines Builds API
  phrasing_intents:
  - id: listBuilds
    intent: List builds
    question: Which builds failed in my pipeline recently?
  - id: getBuild
    intent: Get a build
    question: What is the status and result of a specific build?
  - id: updateBuild
    intent: Update a build's properties
    question: Can I change the build number or keep-forever flag on a build?
  - id: deleteBuild
    intent: Move a build to the recycle bin
    question: Can I delete a build so it can be restored later?
  phrasing_ops: 4
  slug: microsoft-azure-pipelines-builds-api
- baseURL: https://dev.azure.com/{organization}/{project}/_apis
  baseurl_source: declared
  description: Operations for retrieving pipeline run execution logs for debugging, auditing, and monitoring purposes.
  name: Azure Pipelines Logs API
  phrasing_intents:
  - id: listLogs
    intent: List logs from a pipeline run
    question: What output did each job and stage produce in a pipeline run?
  - id: getLog
    intent: Get the content of one pipeline run log
    question: How do I read the output from a single task in a failed pipeline run?
  phrasing_ops: 2
  slug: microsoft-azure-pipelines-logs-api
- baseURL: https://dev.azure.com/{organization}/{project}/_apis
  baseurl_source: declared
  description: Operations for managing YAML-based pipeline definitions including creating, listing, and retrieving pipeline configurations.
  name: Azure Pipelines API
  phrasing_intents:
  - id: listPipelines
    intent: List YAML pipelines in a project
    question: Which CI/CD pipelines are defined in my Azure DevOps project?
  - id: createPipeline
    intent: Create a YAML pipeline
    question: How do I add a new CI/CD pipeline from a YAML file in my repo?
  - id: getPipeline
    intent: Get a pipeline definition
    question: What repository and folder does a pipeline come from?
  phrasing_ops: 3
  slug: microsoft-azure-pipelines-pipelines-api
- baseURL: https://dev.azure.com/{organization}/{project}/_apis
  baseurl_source: declared
  description: Operations for triggering, monitoring, and retrieving pipeline run executions including run state, result, and parameters.
  name: Azure Pipelines Runs API
  phrasing_intents:
  - id: listRuns
    intent: List a pipeline's runs
    question: Which runs have executed a pipeline over time?
  - id: runPipeline
    intent: Trigger a pipeline run
    question: How do I kick off a new execution of a YAML pipeline?
  - id: getRun
    intent: Get a pipeline run's status
    question: Is a particular pipeline run finished yet?
  phrasing_ops: 3
  slug: microsoft-azure-pipelines-runs-api
artifact_total: 48
collections:
- collection_type: postman
  name: Azure Pipelines Build REST Artifacts API
  slug: postman-microsoft-azure-pipelines-artifacts-api
- collection_type: postman
  name: Azure Pipelines Build REST Artifacts Build Artifacts API
  slug: postman-microsoft-azure-pipelines-build-artifacts-api
- collection_type: postman
  name: Azure Pipelines Build REST Artifacts Build Definitions API
  slug: postman-microsoft-azure-pipelines-build-definitions-api
- collection_type: postman
  name: Azure Pipelines Build REST Artifacts Build Tags API
  slug: postman-microsoft-azure-pipelines-build-tags-api
- collection_type: postman
  name: Azure Pipelines Build REST Artifacts Builds API
  slug: postman-microsoft-azure-pipelines-builds-api
- collection_type: postman
  name: Azure Pipelines Build REST Artifacts Logs API
  slug: postman-microsoft-azure-pipelines-logs-api
- collection_type: postman
  name: Azure Build REST Artifacts Pipelines API
  slug: postman-microsoft-azure-pipelines-pipelines-api
- collection_type: postman
  name: Azure Pipelines Build REST Artifacts Runs API
  slug: postman-microsoft-azure-pipelines-runs-api
- collection_type: open
  name: Azure Pipelines Build REST API
  slug: open-azure-pipelines-build-api
- collection_type: open
  name: Azure Pipelines REST API
  slug: open-azure-pipelines-rest-api
- collection_type: open
  name: Azure Pipelines Build REST Artifacts API
  slug: open-microsoft-azure-pipelines-artifacts-api
- collection_type: open
  name: Azure Pipelines Build REST Artifacts Build Artifacts API
  slug: open-microsoft-azure-pipelines-build-artifacts-api
- collection_type: open
  name: Azure Pipelines Build REST Artifacts Build Definitions API
  slug: open-microsoft-azure-pipelines-build-definitions-api
- collection_type: open
  name: Azure Pipelines Build REST Artifacts Build Tags API
  slug: open-microsoft-azure-pipelines-build-tags-api
- collection_type: open
  name: Azure Pipelines Build REST Artifacts Builds API
  slug: open-microsoft-azure-pipelines-builds-api
- collection_type: open
  name: Azure Pipelines Build REST Artifacts Logs API
  slug: open-microsoft-azure-pipelines-logs-api
- collection_type: open
  name: Azure Build REST Artifacts Pipelines API
  slug: open-microsoft-azure-pipelines-pipelines-api
- collection_type: open
  name: Azure Pipelines Build REST Artifacts Runs API
  slug: open-microsoft-azure-pipelines-runs-api
common:
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-pipelines/well-known/microsoft-azure-pipelines-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-pipelines-www-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: design
  href: https://artifacts.apis.io/microsoft-azure-pipelines/rules/microsoft-azure-pipelines-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-pipelines-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-pipelines/json-ld/microsoft-azure-pipelines-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-pipelines-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-pipelines/vocabulary/microsoft-azure-pipelines-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-pipelines-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-pipelines/data-model/microsoft-azure-pipelines-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-pipelines-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-pipelines/cli/microsoft-azure-pipelines-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-pipelines-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-pipelines/conventions/microsoft-azure-pipelines-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-pipelines-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/azure/devops/integrate/concepts/rest-api-versioning
- group: design
  href: https://artifacts.apis.io/microsoft-azure-pipelines/lifecycle/microsoft-azure-pipelines-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-pipelines-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-pipelines/errors/microsoft-azure-pipelines-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-pipelines-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-pipelines/conformance/microsoft-azure-pipelines-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-pipelines-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-pipelines/llms/microsoft-azure-pipelines-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-pipelines-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-azure-pipelines/mcp/microsoft-azure-pipelines-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-azure-pipelines-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-pipelines/mcp/microsoft-azure-pipelines-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-azure-pipelines-mcp.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-pipelines/well-known/microsoft-azure-pipelines-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-pipelines-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-pipelines/hosts/microsoft-azure-pipelines-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-pipelines-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-pipelines/integrations/microsoft-azure-pipelines-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-azure-pipelines-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-pipelines/vendors/microsoft-azure-pipelines-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-pipelines-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-pipelines/packages/microsoft-azure-pipelines-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-azure-pipelines-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-pipelines/packages/microsoft-azure-pipelines-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-pipelines-packages.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-pipelines/plans/microsoft-azure-pipelines-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-pipelines-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-pipelines/rate-limits/microsoft-azure-pipelines-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-pipelines-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-pipelines/finops/microsoft-azure-pipelines-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-pipelines-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-pipelines/capabilities/microsoft-azure-pipelines-capability-edges.yml
  title: Azure Pipelines Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-pipelines-capability-edges.yml
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/MicrosoftDocs/.github/blob/main/CODE_OF_CONDUCT.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azure-pipelines/overview
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-pipelines/agentic-access/microsoft-azure-pipelines-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-pipelines-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-pipelines/security/microsoft-azure-pipelines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-pipelines-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-pipelines/authentication/microsoft-azure-pipelines-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-pipelines-authentication.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/devops/pipelines/get-started/what-is-azure-pipelines
- group: start
  title: ''
  type: Portal
  url: https://dev.azure.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/devops/azure-devops-services/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dev.azure.com/
- group: company
  title: ''
  type: Blog
  url: https://devblogs.microsoft.com/devops/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/devops/pipelines/
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/devops
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/products/devops
- group: start
  title: ''
  type: Login
  url: https://dev.azure.com/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/devops/
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/azure/devops/release-notes/features-timeline-released
- group: build
  title: ''
  type: Client Libraries
  url: https://learn.microsoft.com/en-us/azure/devops/integrate/concepts/dotnet-client-libraries
- group: operate
  title: ''
  type: Community
  url: https://developercommunity.visualstudio.com/AzureDevOps
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MicrosoftDocs
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/azure-devops
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.visualstudio.com/azuredevops
- group: build
  title: ''
  type: CLI
  url: https://github.com/Azure/azure-devops-cli-extension
- group: docs
  title: ''
  type: Task Reference
  url: https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-pipelines/deprecation/microsoft-azure-pipelines-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-azure-pipelines-deprecation-policy.yml
created: '2024'
description: Azure Pipelines is a cloud service that you can use to automatically build and test your code project and make it available to other users. It works with just about any language or project type.
finops:
- has_sources: true
  method: derived
  name: Azure Pipelines Finops
  primary_unit: parallel job
  service_category: ''
  slug: microsoft-azure-pipelines-finops
  template: false
image: https://azure.microsoft.com/svghandler/devops/?width=600&height=315
json_schemas:
- name: BuildArtifact
  property_count: 3
  slug: microsoft-azure-pipelines-build-artifact
- name: BuildDefinitionReference
  property_count: 10
  slug: microsoft-azure-pipelines-build-definition-reference
- name: Build
  property_count: 28
  slug: microsoft-azure-pipelines-build
- name: CreatePipelineParameters
  property_count: 3
  slug: microsoft-azure-pipelines-create-pipeline-parameters
- name: Log
  property_count: 6
  slug: microsoft-azure-pipelines-log
- name: PipelineArtifact
  property_count: 3
  slug: microsoft-azure-pipelines-pipeline-artifact
- name: Pipeline
  property_count: 7
  slug: microsoft-azure-pipelines-pipeline
- name: RunPipelineParameters
  property_count: 4
  slug: microsoft-azure-pipelines-run-pipeline-parameters
- name: Run
  property_count: 12
  slug: microsoft-azure-pipelines-run
jsonld:
- class_count: 15
  name: Microsoft Azure Pipelines Context
  property_count: 63
  slug: microsoft-azure-pipelines-context
layout: provider
mcp_servers:
- description: Microsoft ships the Azure DevOps MCP Server, generally available as a hosted remote server at https://mcp.dev.azure.com/{organization} and as the local stdio npm package @azure-devops/mcp. Its pipelin
  name: Azure DevOps MCP Server (Pipelines toolset)
  slug: azure-devops-mcp-server-pipelines-toolset
modified: '2026-09-16'
name: Azure Pipelines
nav: Providers
network: true
overview: 'Azure Pipelines publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Artifacts API, Build Artifacts API, Build Definitions API, and 8 more. Tagged areas include Automation, Builds, CI/CD, Deployment, and DevOps.


  The Azure Pipelines catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Pipelines'' developer surface includes CLI, authentication, getting-started guide, developer portal, pricing, engineering blog, documentation, and 44 more developer resources.'
plans:
- name: Azure Pipelines Plans Pricing
  plan_count: 7
  slug: microsoft-azure-pipelines-plans-pricing
- name: Azure Pipelines Price Estimates
  plan_count: 0
  slug: microsoft-azure-pipelines-price-estimates
random_paper: 32
rate_limits:
- limit_count: 1
  name: Azure Pipelines Rate Limits
  slug: microsoft-azure-pipelines-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Azure Pipelines API Rules
  rule_count: 73
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 6
  slug: microsoft-azure-pipelines-rules
score:
  band: strong
  composite: 65.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.44
  coverage:
    artifact_dirs: 37
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 66.3
    discoverability: 70.0
    operational_transparency: 73.8
  previous_composite: 65.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/microsoft-azure-pipelines/microsoft-azure-pipelines-2026-06-20T185430.png
security:
- kind: authentication
  name: Azure Pipelines Authentication
  slug: microsoft-azure-pipelines-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Azure Pipelines Domain Security
  slug: microsoft-azure-pipelines-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: microsoft-azure-pipelines
tags:
- Automation
- Builds
- CI/CD
- Deployment
- DevOps
- Pipelines
website: https://azure.microsoft.com/en-us/products/devops
---
