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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: ZenML Agentic Access
  operation_count: 25
  slug: zenml-agentic-access
  summary_line: 25 operations · 7 acting
api_count: 1
apis:
- description: The ZenML Pro REST API extends the OSS API with managed control-plane features for teams, including organization and tenant management, role-based access control, audit logs, and enterprise governance
  name: ZenML Pro REST API
  slug: zenml-pro-api
- baseURL: https://your-zenml-server.example.com/api/v1
  baseurl_source: spec
  description: Artifact metadata and versions produced by pipeline runs
  name: ZenML Artifacts API
  phrasing_intents:
  - id: listArtifacts
    intent: List artifacts
    question: What artifacts are stored in my ZenML server?
  - id: getArtifact
    intent: Get an artifact
    question: How do I fetch one artifact by its ID?
  phrasing_ops: 2
  slug: zenml-artifacts-api
- baseURL: https://your-zenml-server.example.com/api/v1
  baseurl_source: spec
  description: Authentication and token management
  name: ZenML Auth API
  phrasing_intents:
  - id: login
    intent: Log in and get an access token
    question: How do I authenticate to the ZenML server and get a token?
  - id: getCurrentUser
    intent: Get the user I'm logged in as
    question: Which user am I authenticated as on the ZenML server?
  phrasing_ops: 2
  slug: zenml-auth-api
- baseURL: https://your-zenml-server.example.com/api/v1
  baseurl_source: spec
  description: Pipeline deployments
  name: ZenML Deployments API
  phrasing_intents:
  - id: listDeployments
    intent: List pipeline deployments
    question: Which pipeline deployments are available on my ZenML server?
  phrasing_ops: 1
  slug: zenml-deployments-api
- baseURL: https://your-zenml-server.example.com/api/v1
  baseurl_source: spec
  description: Registered models and their versions
  name: ZenML Models API
  phrasing_intents:
  - id: listModels
    intent: List models
    question: Which models are registered in my model registry?
  - id: createModel
    intent: Register a model
    question: How do I register a new model in the model registry?
  - id: listModelVersions
    intent: List versions of a model
    question: What versions exist for a particular model?
  phrasing_ops: 3
  slug: zenml-models-api
- baseURL: https://your-zenml-server.example.com/api/v1
  baseurl_source: spec
  description: Pipeline run instances and their steps
  name: ZenML Pipeline Runs API
  phrasing_intents:
  - id: listPipelineRuns
    intent: List pipeline runs
    question: Which pipeline runs have been executed in my ZenML deployment?
  - id: getPipelineRun
    intent: Get a pipeline run
    question: How do I see the details of one pipeline run?
  phrasing_ops: 2
  slug: zenml-pipeline-runs-api
- baseURL: https://your-zenml-server.example.com/api/v1
  baseurl_source: spec
  description: ML pipeline definitions
  name: ZenML Pipelines API
  phrasing_intents:
  - id: listPipelines
    intent: List pipelines
    question: Which pipelines are defined in my project?
  - id: createPipeline
    intent: Create a pipeline
    question: How do I define a new pipeline with a spec?
  - id: getPipeline
    intent: Get a pipeline
    question: What spec does a pipeline have?
  - id: deletePipeline
    intent: Delete a pipeline
    question: How do I remove a pipeline?
  phrasing_ops: 4
  slug: zenml-pipelines-api
- baseURL: https://your-zenml-server.example.com/api/v1
  baseurl_source: spec
  description: Project workspaces
  name: ZenML Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects
    question: Which projects exist in my ZenML deployment?
  phrasing_ops: 1
  slug: zenml-projects-api
- baseURL: https://your-zenml-server.example.com/api/v1
  baseurl_source: spec
  description: Scheduled pipeline runs
  name: ZenML Schedules API
  phrasing_intents:
  - id: listSchedules
    intent: List pipeline schedules
    question: Which pipelines are scheduled to run?
  phrasing_ops: 1
  slug: zenml-schedules-api
- baseURL: https://your-zenml-server.example.com/api/v1
  baseurl_source: spec
  description: Encrypted secret storage
  name: ZenML Secrets API
  phrasing_intents:
  - id: listSecrets
    intent: List secrets
    question: What secrets are stored on the ZenML server?
  - id: createSecret
    intent: Create a secret
    question: How do I store a password or API key as a secret?
  phrasing_ops: 2
  slug: zenml-secrets-api
- baseURL: https://your-zenml-server.example.com/api/v1
  baseurl_source: spec
  description: Connectors to external infrastructure providers
  name: ZenML Service Connectors API
  phrasing_intents:
  - id: listServiceConnectors
    intent: List service connectors
    question: Which service connectors are available for my pipelines?
  phrasing_ops: 1
  slug: zenml-service-connectors-api
- baseURL: https://your-zenml-server.example.com/api/v1
  baseurl_source: spec
  description: Individual stack components such as orchestrators, artifact stores, and experiment trackers
  name: ZenML Stack Components API
  phrasing_intents:
  - id: listStackComponents
    intent: List stack components
    question: Which stack components are configured in my ZenML deployment?
  phrasing_ops: 1
  slug: zenml-stack-components-api
- baseURL: https://your-zenml-server.example.com/api/v1
  baseurl_source: spec
  description: ZenML stacks and their components
  name: ZenML Stacks API
  phrasing_intents:
  - id: listStacks
    intent: List stacks
    question: What stacks are available in my ZenML deployment?
  - id: createStack
    intent: Create a stack
    question: How do I create a new stack with a model deployer and a secret store?
  - id: getStack
    intent: Get a stack
    question: What components make up a particular stack?
  - id: deleteStack
    intent: Delete a stack
    question: How do I delete a stack I no longer use?
  phrasing_ops: 4
  slug: zenml-stacks-api
- baseURL: https://your-zenml-server.example.com/api/v1
  baseurl_source: spec
  description: User accounts
  name: ZenML Users API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the current authenticated user
    question: Who am I logged in as on this ZenML server?
  - id: listUsers
    intent: List users in the ZenML server
    question: Which users exist on this ZenML server?
  phrasing_ops: 2
  slug: zenml-users-api
arazzos:
- description: Walk from a named pipeline to its run history and drill into the most recent run.
  name: ZenML Audit Pipeline Runs
  slug: zenml-audit-pipeline-runs-workflow
- description: Exchange credentials for a token, confirm the session identity, and list pipelines.
  name: ZenML Authenticate and List Pipelines
  slug: zenml-authenticate-and-list-pipelines-workflow
- description: Identify the caller, resolve a project workspace, register a pipeline, and confirm it.
  name: ZenML Bootstrap Project Pipeline
  slug: zenml-bootstrap-project-pipeline-workflow
- description: Select a pipeline run, confirm it succeeded, and inspect an artifact produced in the deployment.
  name: ZenML Inspect Run Artifacts
  slug: zenml-inspect-run-artifacts-workflow
- description: Pick a stack, read its component wiring, and cross-reference the component catalog.
  name: ZenML Inspect Stack Topology
  slug: zenml-inspect-stack-topology-workflow
- description: Find the latest run of a pipeline, poll its status to completion, and branch on success or failure.
  name: ZenML Monitor Pipeline Run
  slug: zenml-monitor-pipeline-run-workflow
- description: Resolve a project, register a new pipeline in it, and confirm the pipeline was created.
  name: ZenML Provision Pipeline
  slug: zenml-provision-pipeline-workflow
- description: Confirm the caller identity, create a scoped secret, and confirm it appears in the secret store.
  name: ZenML Provision Secret
  slug: zenml-provision-secret-workflow
- description: Register a new model in the model control plane and enumerate its versions.
  name: ZenML Register Model
  slug: zenml-register-model-workflow
- description: Discover available stack components, assemble them into a new stack, and confirm the stack was created.
  name: ZenML Register Stack
  slug: zenml-register-stack-workflow
- description: Select a pipeline deployment, resolve its pipeline, and read the latest run it produced.
  name: ZenML Trace Deployment Runs
  slug: zenml-trace-deployment-runs-workflow
- description: Resolve a schedule, find the run it produced for its pipeline, and read that run.
  name: ZenML Track Scheduled Pipeline
  slug: zenml-track-scheduled-pipeline-workflow
artifact_total: 62
collections:
- collection_type: postman
  name: ZenML OSS REST API
  slug: postman-zenml
- collection_type: open
  name: ZenML OSS REST Artifacts API
  slug: open-zenml-artifacts-api
- collection_type: open
  name: ZenML OSS REST Artifacts Auth API
  slug: open-zenml-auth-api
- collection_type: open
  name: ZenML OSS REST Artifacts Deployments API
  slug: open-zenml-deployments-api
- collection_type: open
  name: ZenML OSS REST Artifacts Models API
  slug: open-zenml-models-api
- collection_type: open
  name: ZenML OSS REST Artifacts Pipeline Runs API
  slug: open-zenml-pipeline-runs-api
- collection_type: open
  name: ZenML OSS REST Artifacts Pipelines API
  slug: open-zenml-pipelines-api
- collection_type: open
  name: ZenML OSS REST Artifacts Projects API
  slug: open-zenml-projects-api
- collection_type: open
  name: ZenML OSS REST Artifacts Schedules API
  slug: open-zenml-schedules-api
- collection_type: open
  name: ZenML OSS REST Artifacts Secrets API
  slug: open-zenml-secrets-api
- collection_type: open
  name: ZenML OSS REST Artifacts Service Connectors API
  slug: open-zenml-service-connectors-api
- collection_type: open
  name: ZenML OSS REST Artifacts Stack Components API
  slug: open-zenml-stack-components-api
- collection_type: open
  name: ZenML OSS REST Artifacts Stacks API
  slug: open-zenml-stacks-api
- collection_type: open
  name: ZenML OSS REST Artifacts Users API
  slug: open-zenml-users-api
- collection_type: open
  name: ZenML OSS REST API
  slug: open-zenml
common:
- group: commercial
  href: https://artifacts.apis.io/zenml/plans/zenml-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zenml-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zenml/rate-limits/zenml-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zenml-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zenml/finops/zenml-finops.yml
  title: ''
  type: FinOps
  url: finops/zenml-finops.yml
- group: other
  href: https://artifacts.apis.io/zenml/capabilities/zenml-capability-edges.yml
  title: ZenML Business Capability Map
  type: CapabilityMap
  url: capabilities/zenml-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.zenml.io/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/zenml-io/zenml/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/zenml-io/zenml/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/zenml-io/zenml/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/zenml-io/zenml/blob/main/CODE-OF-CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/zenml-io/zenml/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/zenml-io/zenml/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/zenml/agentic-access/zenml-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zenml-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zenml/security/zenml-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenml-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zenml/authentication/zenml-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zenml-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/zenml/overview
- group: design
  href: https://artifacts.apis.io/zenml/arazzo/zenml-audit-pipeline-runs-workflow.yml
  title: ZenML Audit Pipeline Runs
  type: Arazzo
  url: arazzo/zenml-audit-pipeline-runs-workflow.yml
- group: design
  href: https://artifacts.apis.io/zenml/arazzo/zenml-authenticate-and-list-pipelines-workflow.yml
  title: ZenML Authenticate and List Pipelines
  type: Arazzo
  url: arazzo/zenml-authenticate-and-list-pipelines-workflow.yml
- group: design
  href: https://artifacts.apis.io/zenml/arazzo/zenml-bootstrap-project-pipeline-workflow.yml
  title: ZenML Bootstrap Project Pipeline
  type: Arazzo
  url: arazzo/zenml-bootstrap-project-pipeline-workflow.yml
- group: design
  href: https://artifacts.apis.io/zenml/arazzo/zenml-inspect-run-artifacts-workflow.yml
  title: ZenML Inspect Run Artifacts
  type: Arazzo
  url: arazzo/zenml-inspect-run-artifacts-workflow.yml
- group: design
  href: https://artifacts.apis.io/zenml/arazzo/zenml-inspect-stack-topology-workflow.yml
  title: ZenML Inspect Stack Topology
  type: Arazzo
  url: arazzo/zenml-inspect-stack-topology-workflow.yml
- group: design
  href: https://artifacts.apis.io/zenml/arazzo/zenml-monitor-pipeline-run-workflow.yml
  title: ZenML Monitor Pipeline Run
  type: Arazzo
  url: arazzo/zenml-monitor-pipeline-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/zenml/arazzo/zenml-provision-pipeline-workflow.yml
  title: ZenML Provision Pipeline
  type: Arazzo
  url: arazzo/zenml-provision-pipeline-workflow.yml
- group: design
  href: https://artifacts.apis.io/zenml/arazzo/zenml-provision-secret-workflow.yml
  title: ZenML Provision Secret
  type: Arazzo
  url: arazzo/zenml-provision-secret-workflow.yml
- group: design
  href: https://artifacts.apis.io/zenml/arazzo/zenml-register-model-workflow.yml
  title: ZenML Register Model
  type: Arazzo
  url: arazzo/zenml-register-model-workflow.yml
- group: design
  href: https://artifacts.apis.io/zenml/arazzo/zenml-register-stack-workflow.yml
  title: ZenML Register Stack
  type: Arazzo
  url: arazzo/zenml-register-stack-workflow.yml
- group: design
  href: https://artifacts.apis.io/zenml/arazzo/zenml-trace-deployment-runs-workflow.yml
  title: ZenML Trace Deployment Runs
  type: Arazzo
  url: arazzo/zenml-trace-deployment-runs-workflow.yml
- group: design
  href: https://artifacts.apis.io/zenml/arazzo/zenml-track-scheduled-pipeline-workflow.yml
  title: ZenML Track Scheduled Pipeline
  type: Arazzo
  url: arazzo/zenml-track-scheduled-pipeline-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zenml
- group: start
  title: ZenML - The AI Control Plane
  type: Portal
  url: https://www.zenml.io/
- group: docs
  title: ZenML Documentation
  type: Documentation
  url: https://docs.zenml.io/
- group: start
  title: Get Started with ZenML
  type: GettingStarted
  url: https://docs.zenml.io/getting-started/installation
- group: operate
  title: ZenML Server & SDK Changelog
  type: ChangeLog
  url: https://docs.zenml.io/changelog/server-sdk
- group: build
  title: ZenML GitHub Repository
  type: GitHubRepository
  url: https://github.com/zenml-io/zenml
- group: build
  title: ZenML GitHub Organization
  type: GitHubOrganization
  url: https://github.com/zenml-io
- group: commercial
  title: ZenML Pro - Managed MLOps
  type: Pricing
  url: https://www.zenml.io/pro
- group: build
  title: ZenML Integrations
  type: Integrations
  url: https://www.zenml.io/integrations
- group: company
  title: ZenML Blog
  type: Blog
  url: https://www.zenml.io/blog
- group: operate
  title: ZenML Status Page
  type: StatusPage
  url: https://status.zenml.io/
- group: other
  title: ZenML Careers
  type: Resources
  url: https://www.zenml.io/careers
- group: commercial
  title: ZenML Terms of Service
  type: TermsOfService
  url: https://www.zenml.io/terms-of-service
- group: commercial
  title: ZenML Privacy Policy
  type: PrivacyPolicy
  url: https://www.zenml.io/privacy-policy
- group: build
  title: ZenML on PyPI
  type: SDKs
  url: https://pypi.org/project/zenml/
- group: build
  title: ZenML Python SDK Reference
  type: SDKs
  url: https://docs.zenml.io/sdk-reference
- group: operate
  title: ZenML Releases
  type: ReleaseNotes
  url: https://github.com/zenml-io/zenml/releases
- group: design
  href: https://artifacts.apis.io/zenml/json-ld/zenml-context.jsonld
  title: ZenML JSON-LD Context
  type: JSONLD
  url: json-ld/zenml-context.jsonld
- group: other
  href: https://artifacts.apis.io/zenml/vocabulary/zenml-vocabulary.yml
  title: ZenML Vocabulary
  type: Resources
  url: vocabulary/zenml-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/zenml/rules/zenml-rules.yml
  title: ZenML Spectral Rules
  type: Resources
  url: rules/zenml-rules.yml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/zenml-io/mcp-zenml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://www.zenml.io/blog/introducing-zenml-agent-skills-let-ai-upgrade-your-mlops-setup-in-minutes
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.zenml.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/zenml/terms/zenml-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zenml-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zenml/privacy/zenml-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zenml-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zenml/eligibility/zenml-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zenml-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zenml/ai-preferences/zenml-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zenml-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zenml/data-license/zenml-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zenml-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zenml-io/kitaru-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zenml-io/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zenml-io/kitaru
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zenml-io/deep-research
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zenml-io/kura
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zenml-io/kitaru-evals-in-the-wild
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.zenml.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://zenml.io/.well-known/agent-skills/index.json
created: '2025-02-08'
description: ZenML is an open-source MLOps and LLMOps framework that unifies machine learning and generative AI workflows through a single orchestration, versioning, and governance layer. It provides a Python SDK, CLI, REST API, and server for managing pipelines, stacks, artifacts, models, and deployments across any infrastructure backend, with 60+ integrations spanning orchestrators, ML frameworks, GenAI tools, cloud storage, and experiment tracking platforms.
examples:
- key_count: 2
  name: ZenML Create Stack Example
  slug: zenml-create-stack-example
- key_count: 2
  name: ZenML Get Pipeline Run Example
  slug: zenml-get-pipeline-run-example
- key_count: 2
  name: ZenML List Pipelines Example
  slug: zenml-list-pipelines-example
finops:
- has_sources: true
  method: derived
  name: ZenML Finops
  primary_unit: ''
  service_category: ''
  slug: zenml-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zenml.png
json_schemas:
- name: ZenML Artifact
  property_count: 8
  slug: zenml-artifact
- name: ZenML Model
  property_count: 10
  slug: zenml-model
- name: ZenML Pipeline Run
  property_count: 9
  slug: zenml-pipeline-run
- name: ZenML Pipeline
  property_count: 9
  slug: zenml-pipeline
- name: ZenML Stack
  property_count: 6
  slug: zenml-stack
json_structures:
- name: ZenML Pipeline Run Structure
  property_count: 7
  slug: zenml-pipeline-run-structure
- name: ZenML Pipeline Structure
  property_count: 8
  slug: zenml-pipeline-structure
jsonld:
- class_count: 23
  name: Zenml Context
  property_count: 3
  slug: zenml-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at docs.zenml.io over HTTP; 4 tools listed.
  name: ZenML MCP Server
  slug: zenml
modified: '2026-05-19'
name: ZenML
nav: Providers
network: true
overview: 'ZenML publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Artifacts API, Auth API, Deployments API, and 11 more. Tagged areas include Artificial Intelligence, Machine Learning, MLOps, LLMOps, and Pipelines.


  The ZenML catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  ZenML''s developer surface includes authentication, developer portal, documentation, getting-started guide, changelog, pricing, engineering blog, and 56 more developer resources.'
plans:
- name: ZenML Plans Pricing
  plan_count: 1
  slug: zenml-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: ZenML Rate Limits
  slug: zenml-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ZenML — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: zenml-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: ZenML API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 3
  slug: zenml-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: base
      contribution: 3.9
      facet: open_source
      score: 93.7
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.02
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 8.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 57.4
    contract_governance: 13.6
    contract_quality: 61.2
    developer_ergonomics: 65.6
    discoverability: 66.7
    operational_transparency: 50.0
  open_source:
    applies: true
    score: 93.7
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zenml/zenml-2026-06-20T201813.png
security:
- kind: authentication
  name: ZenML Authentication
  slug: zenml-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ZenML Domain Security
  slug: zenml-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zenml
tags:
- Artificial Intelligence
- Machine Learning
- MLOps
- LLMOps
- Pipelines
- Open Source
- Python
website: https://www.zenml.io/
---
