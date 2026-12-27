---
access_model:
  confidence: high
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
  - rate-limits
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
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 4
  name: AWS CodeBuild Agentic Access
  operation_count: 70
  slug: aws-codebuild-agentic-access
  summary_line: 70 operations · 50 acting · 4 human-in-the-loop
api_count: 14
apis:
- baseURL: https://codebuild.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The AWS CodeBuild API API from AWS CodeBuild — 1 operation(s) for aws codebuild api.
  name: AWS CodeBuild AWS CodeBuild API
  phrasing_intents:
  - id: StartSandbox
    intent: Start a CodeBuild sandbox
    question: How do I launch a sandbox for a CodeBuild project?
  - id: StopSandbox
    intent: Stop a CodeBuild sandbox
    question: How do I stop a running sandbox?
  - id: StartSandboxConnection
    intent: Start a connection to a sandbox
    question: How do I connect to a sandbox?
  phrasing_ops: 3
  slug: aws-codebuild-aws-codebuild-api-api
- baseURL: https://codebuild.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS CodeBuild #X Amz Target=CodeBuild 20161006.DeleteReport… API from AWS CodeBuild — 1 operation(s) for aws codebuild #x amz target=codebuild 20161006.deletereport….'
  name: 'AWS CodeBuild AWS CodeBuild #X Amz Target=CodeBuild 20161006.DeleteReport… API'
  phrasing_intents:
  - id: DeleteReport
    intent: Delete a CodeBuild report
    question: How do I delete a report that was uploaded to CodeBuild?
  phrasing_ops: 1
  slug: aws-codebuild-aws-codebuild-x-amz-target-codebuild-20161006-deletereport-api
- baseURL: https://codebuild.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS CodeBuild #X Amz Target=CodeBuild 20161006.ListBuilds… API from AWS CodeBuild — 1 operation(s) for aws codebuild #x amz target=codebuild 20161006.listbuilds….'
  name: 'AWS CodeBuild AWS CodeBuild #X Amz Target=CodeBuild 20161006.ListBuilds… API'
  phrasing_intents:
  - id: ListBuilds
    intent: List build IDs
    question: Which build IDs have been run in my CodeBuild projects?
  phrasing_ops: 1
  slug: aws-codebuild-aws-codebuild-x-amz-target-codebuild-20161006-listbuilds-api
- baseURL: https://codebuild.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS CodeBuild #X Amz Target=CodeBuild 20161006.ListProjects… API from AWS CodeBuild — 1 operation(s) for aws codebuild #x amz target=codebuild 20161006.listprojects….'
  name: 'AWS CodeBuild AWS CodeBuild #X Amz Target=CodeBuild 20161006.ListProjects… API'
  phrasing_intents:
  - id: ListProjects
    intent: List CodeBuild project names
    question: Which build projects exist in my CodeBuild account?
  phrasing_ops: 1
  slug: aws-codebuild-aws-codebuild-x-amz-target-codebuild-20161006-listprojects-api
- baseURL: https://codebuild.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS CodeBuild #X Amz Target=CodeBuild 20161006.ListReports… API from AWS CodeBuild — 1 operation(s) for aws codebuild #x amz target=codebuild 20161006.listreports….'
  name: 'AWS CodeBuild AWS CodeBuild #X Amz Target=CodeBuild 20161006.ListReports… API'
  phrasing_intents:
  - id: ListReports
    intent: List report ARNs in CodeBuild
    question: Which report ARNs exist in my CodeBuild account?
  phrasing_ops: 1
  slug: aws-codebuild-aws-codebuild-x-amz-target-codebuild-20161006-listreports-api
- baseURL: https://codebuild.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS CodeBuild #X Amz Target=CodeBuild 20161006.RetryBuild… API from AWS CodeBuild — 1 operation(s) for aws codebuild #x amz target=codebuild 20161006.retrybuild….'
  name: 'AWS CodeBuild AWS CodeBuild #X Amz Target=CodeBuild 20161006.RetryBuild… API'
  phrasing_intents:
  - id: RetryBuild
    intent: Restart a failed build
    question: How do I retry a build that failed?
  phrasing_ops: 1
  slug: aws-codebuild-aws-codebuild-x-amz-target-codebuild-20161006-retrybuild-api
- baseURL: https://codebuild.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS CodeBuild #X Amz Target=CodeBuild 20161006.StartBuild… API from AWS CodeBuild — 1 operation(s) for aws codebuild #x amz target=codebuild 20161006.startbuild….'
  name: 'AWS CodeBuild AWS CodeBuild #X Amz Target=CodeBuild 20161006.StartBuild… API'
  phrasing_intents:
  - id: StartBuild
    intent: Start a build run for a project
    question: How do I kick off a build for a CodeBuild project?
  phrasing_ops: 1
  slug: aws-codebuild-aws-codebuild-x-amz-target-codebuild-20161006-startbuild-api
- baseURL: https://codebuild.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS CodeBuild #X Amz Target=CodeBuild 20161006.StopBuild API API from AWS CodeBuild — 1 operation(s) for aws codebuild #x amz target=codebuild 20161006.stopbuild api.'
  name: 'AWS CodeBuild AWS CodeBuild #X Amz Target=CodeBuild 20161006.StopBuild API'
  phrasing_intents:
  - id: StopBuild
    intent: Stop a running build
    question: How do I stop a build that is running in CodeBuild?
  phrasing_ops: 1
  slug: aws-codebuild-aws-codebuild-x-amz-target-codebuild-20161006-stopbuild-api-api
- baseURL: https://codebuild.us-east-1.amazonaws.com
  baseurl_source: declared
  description: 'The AWS CodeBuild #X Amz Target=CodeBuild… API from AWS CodeBuild — 38 operation(s) for aws codebuild #x amz target=codebuild….'
  name: 'AWS CodeBuild AWS CodeBuild #X Amz Target=CodeBuild… API'
  phrasing_intents:
  - id: BatchDeleteBuilds
    intent: Delete several builds at once
    question: Can I delete many builds in one call?
  - id: BatchGetBuilds
    intent: Get several builds
    question: Can I fetch information about many builds in one call?
  - id: ListBuildsForProject
    intent: List builds for a project
    question: Which builds have run for a given project?
  - id: BatchGetBuildBatches
    intent: Get several batch builds at once
    question: Can I fetch details for a batch of build batches in one call?
  - id: ListBuildBatches
    intent: List build batches
    question: Which build batches have been run?
  - id: ListBuildBatchesForProject
    intent: List build batches for a project
    question: Which build batches belong to a particular project?
  - id: BatchGetProjects
    intent: Get several build projects
    question: Can I fetch information about many build projects in one call?
  - id: CreateProject
    intent: Create a build project
    question: How do I create a new build project?
  phrasing_ops: 38
  slug: aws-codebuild-aws-codebuild-x-amz-target-codebuild-api
- baseURL: https://codebuild.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for starting, stopping, and viewing builds
  name: AWS CodeBuild Builds API
  phrasing_intents:
  - id: BatchDeleteBuilds
    intent: Delete several builds at once
    question: How do I delete a batch of builds I no longer need?
  - id: BatchGetBuilds
    intent: Get several builds at once
    question: Can I fetch information about multiple builds in a single call?
  - id: ListBuilds
    intent: List all build IDs
    question: How do I get a list of every build ID in my account?
  - id: ListBuildsForProject
    intent: List builds for one project
    question: Which builds have run on a particular project?
  - id: StartBuild
    intent: Start a build with overrides
    question: How do I kick off a build with a different source version than the project defines?
  - id: StopBuild
    intent: Stop a running build
    question: How do I stop a build that's running too long?
  phrasing_ops: 6
  slug: aws-codebuild-builds-api
- baseURL: https://codebuild.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing build projects
  name: AWS CodeBuild Projects API
  phrasing_intents:
  - id: BatchGetProjects
    intent: Get several build projects at once
    question: Can I fetch information about multiple CodeBuild projects in one call?
  - id: CreateProject
    intent: Create a build project
    question: How do I create a new build project with a source, environment and artifacts?
  - id: DeleteProject
    intent: Delete a build project
    question: How do I delete a build project I no longer need?
  - id: ListProjects
    intent: List build projects
    question: Which build projects exist in my account?
  - id: UpdateProject
    intent: Update a build project's settings
    question: Can I change the source or environment of an existing build project?
  phrasing_ops: 5
  slug: aws-codebuild-projects-api
- baseURL: https://codebuild.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Codebuild Command Execution API from AWS CodeBuild — 3 operation(s) for codebuild command execution.
  name: AWS CodeBuild Codebuild Command Execution API
  phrasing_intents:
  - id: BatchGetCommandExecutions
    intent: Get several command executions
    question: How do I fetch the results of several command executions at once?
  - id: ListCommandExecutionsForSandbox
    intent: List command executions in a sandbox
    question: Which commands have been run in a sandbox?
  - id: StartCommandExecution
    intent: Run a command in a sandbox
    question: How do I run a shell command inside a CodeBuild sandbox?
  phrasing_ops: 3
  slug: aws-codebuild-command-execution-api
- baseURL: https://codebuild.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Codebuild Fleet API from AWS CodeBuild — 5 operation(s) for codebuild fleet.
  name: AWS CodeBuild Codebuild Fleet API
  phrasing_intents:
  - id: BatchGetFleets
    intent: Get several compute fleets
    question: How do I look up several CodeBuild fleets by name at once?
  - id: CreateFleet
    intent: Create a compute fleet
    question: How do I create a fleet of CodeBuild machines for my builds?
  - id: DeleteFleet
    intent: Delete a compute fleet
    question: How do I delete a CodeBuild fleet I no longer need?
  - id: ListFleets
    intent: List compute fleets
    question: Which CodeBuild fleets exist in my account?
  - id: UpdateFleet
    intent: Update a compute fleet
    question: How do I change the base capacity of an existing fleet?
  phrasing_ops: 5
  slug: aws-codebuild-fleet-api
- baseURL: https://codebuild.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Codebuild Sandboxe API from AWS CodeBuild — 3 operation(s) for codebuild sandboxe.
  name: AWS CodeBuild Codebuild Sandboxe API
  phrasing_intents:
  - id: BatchGetSandboxes
    intent: Get sandbox status
    question: What is the status of my sandbox?
  - id: ListSandboxes
    intent: List sandboxes
    question: Which sandboxes do I have?
  - id: ListSandboxesForProject
    intent: List sandboxes for a project
    question: Which sandboxes belong to a project?
  phrasing_ops: 3
  slug: aws-codebuild-sandboxe-api
artifact_total: 75
collections:
- collection_type: open
  name: AWS CodeBuild AWS CodeBuild API API
  slug: open-aws-codebuild-aws-codebuild-api-api
- collection_type: open
  name: AWS CodeBuild API
  slug: open-aws-codebuild
common:
- group: design
  href: https://artifacts.apis.io/aws-codebuild/conventions/aws-codebuild-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aws-codebuild-conventions.yml
- group: design
  href: https://artifacts.apis.io/aws-codebuild/conventions/aws-codebuild-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aws-codebuild-conventions.yml
- group: design
  href: https://artifacts.apis.io/aws-codebuild/lifecycle/aws-codebuild-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aws-codebuild-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/aws-codebuild/finops/aws-codebuild-finops.yml
  title: ''
  type: FinOps
  url: finops/aws-codebuild-finops.yml
- group: operate
  href: https://artifacts.apis.io/aws-codebuild/rate-limits/aws-codebuild-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aws-codebuild-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/aws-codebuild/rules/aws-codebuild-rules.yml
  title: ''
  type: Spectral
  url: rules/aws-codebuild-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-codebuild/json-ld/aws-codebuild-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-codebuild-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-codebuild/vocabulary/aws-codebuild-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aws-codebuild-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aws-codebuild/data-model/aws-codebuild-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aws-codebuild-data-model.yml
- group: build
  href: https://artifacts.apis.io/aws-codebuild/cli/aws-codebuild-cli.yml
  title: ''
  type: CLI
  url: cli/aws-codebuild-cli.yml
- group: operate
  href: https://artifacts.apis.io/aws-codebuild/changelog/aws-codebuild-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aws-codebuild-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/aws-codebuild/errors/aws-codebuild-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aws-codebuild-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aws-codebuild/conformance/aws-codebuild-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aws-codebuild-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aws-codebuild/llms/aws-codebuild-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aws-codebuild-llms.txt
- group: auth
  href: https://artifacts.apis.io/aws-codebuild/well-known/aws-codebuild-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aws-codebuild-security.txt
- group: auth
  href: https://artifacts.apis.io/aws-codebuild/well-known/aws-codebuild-builder-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aws-codebuild-builder-security.txt
- group: agent
  href: https://artifacts.apis.io/aws-codebuild/well-known/aws-codebuild-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aws-codebuild-well-known.yml
- group: other
  href: https://artifacts.apis.io/aws-codebuild/hosts/aws-codebuild-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aws-codebuild-hosts.yml
- group: other
  href: https://artifacts.apis.io/aws-codebuild/vendors/aws-codebuild-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aws-codebuild-vendors.yml
- group: build
  href: https://artifacts.apis.io/aws-codebuild/packages/aws-codebuild-packages.yml
  title: ''
  type: Packages
  url: packages/aws-codebuild-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.amazon.com/terms-and-agreements
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.amazon.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/aws-codebuild/plans/aws-codebuild-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aws-codebuild-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/aws-codebuild/capabilities/aws-codebuild-capability-edges.yml
  title: AWS CodeBuild Business Capability Map
  type: CapabilityMap
  url: capabilities/aws-codebuild-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aws-codebuild/agentic-access/aws-codebuild-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aws-codebuild-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aws-codebuild/security/aws-codebuild-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aws-codebuild-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aws-codebuild/security/aws-codebuild-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aws-codebuild-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aws-codebuild/security/aws-codebuild-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aws-codebuild-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aws-codebuild/authentication/aws-codebuild-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aws-codebuild-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/codebuild/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/codebuild/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/codebuild/latest/APIReference/Welcome.html
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/codebuild/pricing/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv.html
- group: other
  title: ''
  type: Endpoints
  url: https://docs.aws.amazon.com/general/latest/gr/codebuild.html
- group: build
  title: ''
  type: CLI
  url: https://docs.aws.amazon.com/cli/latest/reference/codebuild/
- group: build
  title: ''
  type: SDKs
  url: https://aws.amazon.com/tools/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: other
  href: https://artifacts.apis.io/aws-codebuild/compliance/aws-codebuild-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aws-codebuild-compliance.yml
created: '2026-05-11'
description: AWS CodeBuild is a fully managed continuous integration build service that compiles source code, runs unit tests, and produces deployable artifacts. It eliminates the need to provision, manage, and scale build servers by providing prepackaged build environments for popular languages and tools, and scales automatically to meet peak build requests. The CodeBuild API uses AWS Signature Version 4 (SigV4) authentication and is accessed via SDKs, the AWS CLI, or direct HTTPS calls to regional service endpoints.
finops:
- has_sources: true
  method: derived
  name: AWS CodeBuild Finops
  primary_unit: build minutes
  service_category: ''
  slug: aws-codebuild-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aws-codebuild.png
json_schemas:
- name: BatchDeleteBuildsOutput
  property_count: 2
  slug: aws-codebuild-batch-delete-builds-output
- name: BatchGetCommandExecutionsInput
  property_count: 2
  slug: aws-codebuild-batch-get-command-executions-input
- name: BatchGetCommandExecutionsOutput
  property_count: 2
  slug: aws-codebuild-batch-get-command-executions-output
- name: BatchGetFleetsInput
  property_count: 1
  slug: aws-codebuild-batch-get-fleets-input
- name: BatchGetFleetsOutput
  property_count: 2
  slug: aws-codebuild-batch-get-fleets-output
- name: BatchGetProjectsInput
  property_count: 1
  slug: aws-codebuild-batch-get-projects-input
- name: BatchGetProjectsOutput
  property_count: 2
  slug: aws-codebuild-batch-get-projects-output
- name: BatchGetSandboxesInput
  property_count: 1
  slug: aws-codebuild-batch-get-sandboxes-input
- name: BatchGetSandboxesOutput
  property_count: 2
  slug: aws-codebuild-batch-get-sandboxes-output
- name: CreateFleetInput
  property_count: 12
  slug: aws-codebuild-create-fleet-input
- name: CreateProjectInput
  property_count: 22
  slug: aws-codebuild-create-project-input
- name: CreateWebhookInput
  property_count: 7
  slug: aws-codebuild-create-webhook-input
- name: DeleteReportInput
  property_count: 1
  slug: aws-codebuild-delete-report-input
- name: DeleteReportOutput
  property_count: 0
  slug: aws-codebuild-delete-report-output
- name: ImportSourceCredentialsInput
  property_count: 5
  slug: aws-codebuild-import-source-credentials-input
- name: ListBuildsForProjectInput
  property_count: 3
  slug: aws-codebuild-list-builds-for-project-input
- name: ListBuildsForProjectOutput
  property_count: 2
  slug: aws-codebuild-list-builds-for-project-output
- name: ListBuildsInput
  property_count: 2
  slug: aws-codebuild-list-builds-input
- name: ListBuildsOutput
  property_count: 2
  slug: aws-codebuild-list-builds-output
- name: ListCommandExecutionsForSandboxInput
  property_count: 4
  slug: aws-codebuild-list-command-executions-for-sandbox-input
- name: ListCommandExecutionsForSandboxOutput
  property_count: 2
  slug: aws-codebuild-list-command-executions-for-sandbox-output
- name: ListFleetsInput
  property_count: 4
  slug: aws-codebuild-list-fleets-input
- name: ListFleetsOutput
  property_count: 2
  slug: aws-codebuild-list-fleets-output
- name: ListProjectsInput
  property_count: 3
  slug: aws-codebuild-list-projects-input
- name: ListProjectsOutput
  property_count: 2
  slug: aws-codebuild-list-projects-output
- name: ListReportsInput
  property_count: 4
  slug: aws-codebuild-list-reports-input
- name: ListReportsOutput
  property_count: 2
  slug: aws-codebuild-list-reports-output
- name: ListSandboxesForProjectInput
  property_count: 4
  slug: aws-codebuild-list-sandboxes-for-project-input
- name: ListSandboxesForProjectOutput
  property_count: 2
  slug: aws-codebuild-list-sandboxes-for-project-output
- name: ListSandboxesInput
  property_count: 3
  slug: aws-codebuild-list-sandboxes-input
- name: ListSandboxesOutput
  property_count: 2
  slug: aws-codebuild-list-sandboxes-output
- name: RetryBuildInput
  property_count: 2
  slug: aws-codebuild-retry-build-input
- name: RetryBuildOutput
  property_count: 1
  slug: aws-codebuild-retry-build-output
- name: StartBuildBatchInput
  property_count: 31
  slug: aws-codebuild-start-build-batch-input
- name: StartBuildInput
  property_count: 34
  slug: aws-codebuild-start-build-input
- name: StartBuildOutput
  property_count: 1
  slug: aws-codebuild-start-build-output
- name: StartCommandExecutionInput
  property_count: 3
  slug: aws-codebuild-start-command-execution-input
- name: StartCommandExecutionOutput
  property_count: 1
  slug: aws-codebuild-start-command-execution-output
- name: StartSandboxConnectionInput
  property_count: 1
  slug: aws-codebuild-start-sandbox-connection-input
- name: StartSandboxConnectionOutput
  property_count: 1
  slug: aws-codebuild-start-sandbox-connection-output
- name: StartSandboxInput
  property_count: 2
  slug: aws-codebuild-start-sandbox-input
- name: StartSandboxOutput
  property_count: 1
  slug: aws-codebuild-start-sandbox-output
- name: StopBuildInput
  property_count: 1
  slug: aws-codebuild-stop-build-input
- name: StopBuildOutput
  property_count: 1
  slug: aws-codebuild-stop-build-output
- name: StopSandboxInput
  property_count: 1
  slug: aws-codebuild-stop-sandbox-input
- name: StopSandboxOutput
  property_count: 1
  slug: aws-codebuild-stop-sandbox-output
- name: UpdateFleetInput
  property_count: 12
  slug: aws-codebuild-update-fleet-input
- name: UpdateProjectInput
  property_count: 22
  slug: aws-codebuild-update-project-input
- name: UpdateWebhookInput
  property_count: 6
  slug: aws-codebuild-update-webhook-input
jsonld:
- class_count: 120
  name: Aws Codebuild Context
  property_count: 234
  slug: aws-codebuild-context
layout: provider
modified: '2026-09-16'
name: AWS CodeBuild
nav: Providers
network: true
overview: 'AWS CodeBuild is listed with 14 APIs on the [APIs.io](https://apis.io/) network, including AWS CodeBuild API, AWS CodeBuild #X Amz Target=CodeBuild 20161006.DeleteReport… API, AWS CodeBuild #X Amz Target=CodeBuild 20161006.ListBuilds… API, and 11 more. Tagged areas include Amazon Web Services, Builds, CI/CD, Continuous Integration, and Developer Tools.


  The AWS CodeBuild catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AWS CodeBuild''s developer surface includes CLI, changelog, signup flow, sandbox, getting-started guide, authentication, documentation, and 41 more developer resources.'
plans:
- name: AWS CodeBuild Plans Pricing
  plan_count: 4
  slug: aws-codebuild-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: AWS CodeBuild Rate Limits
  slug: aws-codebuild-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: AWS CodeBuild API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 2
  slug: aws-codebuild-rules
score:
  band: exemplar
  composite: 76.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 73.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.96
  coverage:
    artifact_dirs: 41
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 80.8
    developer_ergonomics: 76.7
    discoverability: 91.1
    operational_transparency: 71.4
  previous_composite: 76.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aws-codebuild/aws-codebuild-2026-06-20T172754.png
security:
- kind: authentication
  name: AWS CodeBuild Authentication
  slug: aws-codebuild-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AWS CodeBuild Domain Security
  slug: aws-codebuild-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AWS CodeBuild Vulnerability Disclosure
  slug: aws-codebuild-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: AWS CodeBuild Trust Center
  slug: aws-codebuild-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: aws-codebuild
tags:
- Amazon Web Services
- Builds
- CI/CD
- Continuous Integration
- Developer Tools
- DevOps
website: https://aws.amazon.com/codebuild/
---
