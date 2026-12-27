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
  band: agent-aware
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: TeamCity Agentic Access
  operation_count: 55
  slug: teamcity-agentic-access
  summary_line: 55 operations · 16 acting
api_count: 1
apis:
- baseURL: https://teamcity.example.com/app/rest
  baseurl_source: declared
  description: Manage agent pools
  name: TeamCity Agent Pools API
  phrasing_intents:
  - id: getAllAgentPools
    intent: List agent pools
    question: Which agent pools are configured in TeamCity?
  - id: createAgentPool
    intent: Create an agent pool
    question: How do I create a new pool of build agents?
  - id: getAgentPool
    intent: Get an agent pool
    question: What are the details of one agent pool?
  - id: deleteAgentPool
    intent: Delete an agent pool
    question: How do I remove an agent pool I no longer use?
  phrasing_ops: 4
  slug: teamcity-agent-pools-api
- baseURL: https://teamcity.example.com/app/rest
  baseurl_source: declared
  description: Manage build agents
  name: TeamCity Agents API
  phrasing_intents:
  - id: getAllAgents
    intent: List all build agents
    question: Which build agents are registered with TeamCity?
  - id: getAgent
    intent: Get a build agent
    question: How do I see the details of one build agent?
  - id: getAgentEnabledStatus
    intent: Check if an agent is enabled
    question: Is a particular agent enabled?
  - id: setAgentEnabledStatus
    intent: Enable or disable an agent
    question: How do I disable a build agent?
  - id: getAgentAuthorizedStatus
    intent: Check if an agent is authorized
    question: Is a build agent authorized?
  - id: setAgentAuthorizedStatus
    intent: Authorize or unauthorize an agent
    question: How do I authorize a new build agent?
  phrasing_ops: 6
  slug: teamcity-agents-api
- baseURL: https://teamcity.example.com/app/rest
  baseurl_source: declared
  description: Query audit log entries
  name: TeamCity Audit API
  phrasing_intents:
  - id: getAuditEvents
    intent: List audit log events
    question: Who changed what in TeamCity recently?
  phrasing_ops: 1
  slug: teamcity-audit-api
- baseURL: https://teamcity.example.com/app/rest
  baseurl_source: declared
  description: Manage build configurations (build types)
  name: TeamCity Build Configurations API
  phrasing_intents:
  - id: getAllBuildTypes
    intent: List all build configurations
    question: Which build configurations exist in my TeamCity setup?
  - id: getBuildType
    intent: Get a build configuration
    question: How do I see the settings of one build configuration?
  - id: getBuildTypeBuilds
    intent: List builds of a build configuration
    question: Which builds ran against a given build configuration?
  - id: getBuildTypeParameters
    intent: List parameters of a build configuration
    question: Which parameters are defined on a build configuration?
  phrasing_ops: 4
  slug: teamcity-build-configurations-api
- baseURL: https://teamcity.example.com/app/rest
  baseurl_source: declared
  description: Manage the build queue
  name: TeamCity Build Queue API
  phrasing_intents:
  - id: getBuildQueue
    intent: List the build queue
    question: What builds are waiting in the TeamCity queue right now?
  - id: triggerBuild
    intent: Trigger a build
    question: How do I kick off a new build of a build configuration?
  phrasing_ops: 2
  slug: teamcity-build-queue-api
- baseURL: https://teamcity.example.com/app/rest
  baseurl_source: declared
  description: Trigger, query, and manage builds
  name: TeamCity Builds API
  phrasing_intents:
  - id: getAllBuilds
    intent: List builds matching a locator
    question: Which builds match a particular build configuration?
  - id: getBuild
    intent: Get a build's details
    question: What is the status and duration of a specific build?
  - id: getBuildTags
    intent: List tags on a build
    question: What tags have been set on a build?
  - id: setBuildTags
    intent: Set tags on a build
    question: How do I replace the tags on a build?
  - id: getBuildArtifacts
    intent: List a build's artifacts
    question: What files were produced by a build?
  - id: getBuildStatistics
    intent: Get statistics for a build
    question: What statistics are available for a build?
  - id: getBuildProblems
    intent: List problems found in a build
    question: Which problems did a build encounter?
  - id: getBuildTests
    intent: List test results of a build
    question: Which tests failed in a build?
  phrasing_ops: 9
  slug: teamcity-builds-api
- baseURL: https://teamcity.example.com/app/rest
  baseurl_source: declared
  description: Query VCS changes
  name: TeamCity Changes API
  phrasing_intents:
  - id: getAllChanges
    intent: List VCS changes
    question: What VCS changes have been committed to my builds?
  - id: getChange
    intent: Get one VCS change
    question: How do I see the details of a single VCS change?
  phrasing_ops: 2
  slug: teamcity-changes-api
- baseURL: https://teamcity.example.com/app/rest
  baseurl_source: declared
  description: Manage cloud profiles and instances
  name: TeamCity Cloud API
  phrasing_intents:
  - id: getAllCloudProfiles
    intent: List cloud profiles
    question: Which cloud profiles are configured for my TeamCity Cloud account?
  - id: getAllCloudInstances
    intent: List cloud instances
    question: What cloud instances are running on my TeamCity Cloud account?
  phrasing_ops: 2
  slug: teamcity-cloud-api
- baseURL: https://teamcity.example.com/app/rest
  baseurl_source: declared
  description: Manage build and test investigations
  name: TeamCity Investigations API
  phrasing_intents:
  - id: getAllInvestigations
    intent: List investigations
    question: Which builds are currently under investigation?
  phrasing_ops: 1
  slug: teamcity-investigations-api
- baseURL: https://teamcity.example.com/app/rest
  baseurl_source: declared
  description: Manage test mutes
  name: TeamCity Mutes API
  phrasing_intents:
  - id: getAllMutes
    intent: List muted tests and problems
    question: Which tests or build problems are currently muted?
  - id: createMute
    intent: Mute a test or build problem
    question: How do I mute a test that keeps failing?
  phrasing_ops: 2
  slug: teamcity-mutes-api
- baseURL: https://teamcity.example.com/app/rest
  baseurl_source: declared
  description: Query build problems
  name: TeamCity Problems API
  phrasing_intents:
  - id: getAllProblemOccurrences
    intent: List build problem occurrences
    question: What build problems have occurred across my TeamCity server?
  phrasing_ops: 1
  slug: teamcity-problems-api
- baseURL: https://teamcity.example.com/app/rest
  baseurl_source: declared
  description: Manage TeamCity projects
  name: TeamCity Projects API
  phrasing_intents:
  - id: getAllProjects
    intent: List all projects
    question: Which projects exist on my TeamCity server?
  - id: createProject
    intent: Create a project
    question: How do I create a new project on TeamCity?
  - id: getProject
    intent: Get a project's details
    question: What are the details of one project?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project from TeamCity?
  - id: getProjectParameters
    intent: List a project's parameters
    question: What parameters are defined on a project?
  - id: getProjectBuildTypes
    intent: List a project's build configurations
    question: Which build configurations belong to a project?
  phrasing_ops: 6
  slug: teamcity-projects-api
- baseURL: https://teamcity.example.com/app/rest
  baseurl_source: declared
  description: Server information and configuration
  name: TeamCity Server API
  phrasing_intents:
  - id: getServerInfo
    intent: Get TeamCity server version and build
    question: Which version and build of TeamCity is my server on?
  - id: getServerPlugins
    intent: List installed server plugins
    question: What plugins are installed on my TeamCity server?
  phrasing_ops: 2
  slug: teamcity-server-api
- baseURL: https://teamcity.example.com/app/rest
  baseurl_source: declared
  description: Query test results
  name: TeamCity Tests API
  phrasing_intents:
  - id: getAllTestOccurrences
    intent: List test occurrences
    question: Which test runs failed in my builds?
  - id: getAllTests
    intent: List tests
    question: What tests are defined in my project?
  phrasing_ops: 2
  slug: teamcity-tests-api
- baseURL: https://teamcity.example.com/app/rest
  baseurl_source: declared
  description: Manage user groups
  name: TeamCity User Groups API
  phrasing_intents:
  - id: getAllUserGroups
    intent: List user groups
    question: Which user groups exist in TeamCity?
  - id: createUserGroup
    intent: Create a user group
    question: How do I create a new user group?
  phrasing_ops: 2
  slug: teamcity-user-groups-api
- baseURL: https://teamcity.example.com/app/rest
  baseurl_source: declared
  description: Manage users and user groups
  name: TeamCity Users API
  phrasing_intents:
  - id: getAllUsers
    intent: List all TeamCity users
    question: Who are all the users in my TeamCity server?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to TeamCity?
  - id: getUser
    intent: Get a user
    question: What are the details of a specific user?
  - id: updateUser
    intent: Update a user
    question: How do I change an existing user's email or roles?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from TeamCity?
  phrasing_ops: 5
  slug: teamcity-users-api
- baseURL: https://teamcity.example.com/app/rest
  baseurl_source: declared
  description: Manage version control system roots
  name: TeamCity VCS Roots API
  phrasing_intents:
  - id: getAllVcsRoots
    intent: List all VCS roots
    question: Which version control roots are configured in TeamCity?
  - id: createVcsRoot
    intent: Create a VCS root
    question: How do I add a new Git repository as a VCS root?
  - id: getVcsRoot
    intent: Get a VCS root
    question: What URL and settings does a particular VCS root use?
  - id: deleteVcsRoot
    intent: Delete a VCS root
    question: How do I remove a VCS root I no longer use?
  phrasing_ops: 4
  slug: teamcity-vcs-roots-api
artifact_total: 100
collections:
- collection_type: postman
  name: TeamCity REST Agent Pools API
  slug: postman-teamcity-agent-pools-api
- collection_type: postman
  name: TeamCity REST Agent Pools Agents API
  slug: postman-teamcity-agents-api
- collection_type: postman
  name: TeamCity REST Agent Pools Audit API
  slug: postman-teamcity-audit-api
- collection_type: postman
  name: TeamCity REST Agent Pools Build Configurations API
  slug: postman-teamcity-build-configurations-api
- collection_type: postman
  name: TeamCity REST Agent Pools Build Queue API
  slug: postman-teamcity-build-queue-api
- collection_type: postman
  name: TeamCity REST Agent Pools Builds API
  slug: postman-teamcity-builds-api
- collection_type: postman
  name: TeamCity REST Agent Pools Changes API
  slug: postman-teamcity-changes-api
- collection_type: postman
  name: TeamCity REST Agent Pools Cloud API
  slug: postman-teamcity-cloud-api
- collection_type: postman
  name: TeamCity REST Agent Pools Investigations API
  slug: postman-teamcity-investigations-api
- collection_type: postman
  name: TeamCity REST Agent Pools Mutes API
  slug: postman-teamcity-mutes-api
- collection_type: postman
  name: TeamCity REST Agent Pools Problems API
  slug: postman-teamcity-problems-api
- collection_type: postman
  name: TeamCity REST Agent Pools Projects API
  slug: postman-teamcity-projects-api
- collection_type: postman
  name: TeamCity REST Agent Pools Server API
  slug: postman-teamcity-server-api
- collection_type: postman
  name: TeamCity REST Agent Pools Tests API
  slug: postman-teamcity-tests-api
- collection_type: postman
  name: TeamCity REST Agent Pools User Groups API
  slug: postman-teamcity-user-groups-api
- collection_type: postman
  name: TeamCity REST Agent Pools Users API
  slug: postman-teamcity-users-api
- collection_type: postman
  name: TeamCity REST Agent Pools VCS Roots API
  slug: postman-teamcity-vcs-roots-api
- collection_type: open
  name: TeamCity REST Agent Pools API
  slug: open-teamcity-agent-pools-api
- collection_type: open
  name: TeamCity REST Agent Pools Agents API
  slug: open-teamcity-agents-api
- collection_type: open
  name: TeamCity REST Agent Pools Audit API
  slug: open-teamcity-audit-api
- collection_type: open
  name: TeamCity REST Agent Pools Build Configurations API
  slug: open-teamcity-build-configurations-api
- collection_type: open
  name: TeamCity REST Agent Pools Build Queue API
  slug: open-teamcity-build-queue-api
- collection_type: open
  name: TeamCity REST Agent Pools Builds API
  slug: open-teamcity-builds-api
- collection_type: open
  name: TeamCity REST Agent Pools Changes API
  slug: open-teamcity-changes-api
- collection_type: open
  name: TeamCity REST Agent Pools Cloud API
  slug: open-teamcity-cloud-api
- collection_type: open
  name: TeamCity REST Agent Pools Investigations API
  slug: open-teamcity-investigations-api
- collection_type: open
  name: TeamCity REST Agent Pools Mutes API
  slug: open-teamcity-mutes-api
- collection_type: open
  name: TeamCity REST Agent Pools Problems API
  slug: open-teamcity-problems-api
- collection_type: open
  name: TeamCity REST Agent Pools Projects API
  slug: open-teamcity-projects-api
- collection_type: open
  name: TeamCity REST API
  slug: open-teamcity-rest-api
- collection_type: open
  name: TeamCity REST Agent Pools Server API
  slug: open-teamcity-server-api
- collection_type: open
  name: TeamCity REST Agent Pools Tests API
  slug: open-teamcity-tests-api
- collection_type: open
  name: TeamCity REST Agent Pools User Groups API
  slug: open-teamcity-user-groups-api
- collection_type: open
  name: TeamCity REST Agent Pools Users API
  slug: open-teamcity-users-api
- collection_type: open
  name: TeamCity REST Agent Pools VCS Roots API
  slug: open-teamcity-vcs-roots-api
common:
- group: operate
  href: https://artifacts.apis.io/teamcity/rate-limits/teamcity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/teamcity-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/teamcity/finops/teamcity-finops.yml
  title: ''
  type: FinOps
  url: finops/teamcity-finops.yml
- group: commercial
  href: https://artifacts.apis.io/teamcity/plans/teamcity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teamcity-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.jetbrains.com/
- group: other
  href: https://artifacts.apis.io/teamcity/capabilities/teamcity-capability-edges.yml
  title: TeamCity Business Capability Map
  type: CapabilityMap
  url: capabilities/teamcity-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/JetBrains/teamcity-rest-client/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/JetBrains/teamcity-rest-client/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/JetBrains/teamcity-rest-client/blob/master/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/teamcity/overview
- group: agent
  href: https://artifacts.apis.io/teamcity/agentic-access/teamcity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teamcity-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/teamcity/security/teamcity-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/teamcity-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/teamcity/security/teamcity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teamcity-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/teamcity/authentication/teamcity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teamcity-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jetbrains
- group: start
  title: ''
  type: GettingStarted
  url: https://www.jetbrains.com/help/teamcity/getting-started-with-teamcity.html
- group: docs
  title: ''
  type: Documentation
  url: https://www.jetbrains.com/help/teamcity/teamcity-documentation.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jetbrains.com/teamcity/buy/
- group: company
  title: ''
  type: Blog
  url: https://blog.jetbrains.com/teamcity/
- group: other
  title: ''
  type: X
  url: https://twitter.com/teamcity
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JetBrains
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/JetBrains/teamcity-rest-client
- group: operate
  title: ''
  type: StatusPage
  url: https://teamcity-support.jetbrains.com/hc/en-us/categories/200595559-Known-Issues
- group: other
  title: ''
  type: Marketplace
  url: https://plugins.jetbrains.com/teamcity
- group: operate
  title: ''
  type: Support
  url: https://www.jetbrains.com/support/teamcity/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.jetbrains.com/help/teamcity/what-s-new-in-teamcity.html
- group: build
  title: TeamCity CLI
  type: CLI
  url: https://github.com/JetBrains/teamcity-cli
- group: build
  title: TeamCity REST Client (Kotlin)
  type: SDKs
  url: https://github.com/JetBrains/teamcity-rest-client
- group: build
  title: Terraform Provider for TeamCity
  type: SDKs
  url: https://github.com/JetBrains/terraform-provider-teamcity
created: '2024-01-01'
description: JetBrains TeamCity is a powerful continuous integration and deployment server that helps development teams build, test, and deploy software efficiently. TeamCity provides a comprehensive REST API for automating CI/CD workflows, managing projects, build configurations, agents, and infrastructure.
features:
- description: Define multi-stage build pipelines with dependencies and parallel execution.
  name: Build Pipelines
- description: Create complex build chains with snapshot and artifact dependencies between configurations.
  name: Build Chains
- description: Automatically detect and build feature branches from VCS repositories.
  name: Branch Building
- description: Reusable build configuration templates for standardizing pipeline patterns.
  name: Build Templates
- description: Run builds with local code changes before committing to the repository.
  name: Personal Builds
- description: Dynamically provision build agents in the cloud for elastic scaling.
  name: Cloud Agents
- description: Define build configurations as code using Kotlin DSL.
  name: Kotlin DSL Configuration
- description: Track test history across builds and automatically detect flaky tests.
  name: Test History and Flaky Tests
- description: Assign responsibility for failing builds and tests to team members.
  name: Investigation Management
- description: Cache build dependencies and artifacts for faster subsequent builds.
  name: Build Cache
- description: Aggregate results from multiple build configurations into a single view.
  name: Composite Builds
- description: Complete audit logging of all administrative actions and configuration changes.
  name: Audit Trail
finops:
- has_sources: true
  method: derived
  name: TeamCity Finops
  primary_unit: server license
  service_category: ''
  slug: teamcity-finops
  template: false
image: https://www.jetbrains.com/teamcity/img/teamcity-logo.svg
integrations:
- description: Pull request building, commit status publishing, and webhook triggers from GitHub.
  name: GitHub
- description: Integration with GitLab repositories for VCS operations and merge request builds.
  name: GitLab
- description: Bitbucket Cloud and Server integration for source code and pull request builds.
  name: Bitbucket
- description: Build and push Docker images as part of CI/CD pipelines.
  name: Docker
- description: Deploy to Kubernetes clusters and use Kubernetes pods as build agents.
  name: Kubernetes
- description: AWS S3 artifact storage, EC2/ECS cloud agents, and CodeDeploy integration.
  name: AWS
- description: Azure cloud agents, Azure DevOps integration, and Azure deployment targets.
  name: Azure
- description: Link builds to Jira issues and track deployments.
  name: Jira
- description: Build notifications and status updates via Slack channels.
  name: Slack
- description: Manage TeamCity infrastructure as code using the official Terraform provider.
  name: Terraform
- description: Secure secrets management integration with HashiCorp Vault.
  name: HashiCorp Vault
- description: Single sign-on authentication via SAML identity providers like Okta and OneLogin.
  name: SAML SSO
- description: NuGet package feed hosting and dependency resolution.
  name: NuGet
- description: Maven build runner and artifact repository integration.
  name: Maven
- description: Gradle build runner with build cache and configuration cache support.
  name: Gradle
- description: Bazel build system support via the TeamCity Bazel plugin.
  name: Bazel
json_schemas:
- name: TeamCity REST API JSON Schema
  property_count: 0
  slug: teamcity-rest-api
jsonld:
- class_count: 0
  name: Teamcity Rest Api Context
  property_count: 9
  slug: teamcity-rest-api
layout: provider
modified: '2026-05-19'
name: TeamCity
nav: Providers
network: true
overview: 'TeamCity publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Agent Pools API, Agents API, Audit API, and 14 more. Tagged areas include Build Automation, CI/CD, Continuous Integration, Deployment, and Developer Tools.


  The TeamCity catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TeamCity''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, support, changelog, and 21 more developer resources.'
plans:
- name: TeamCity Plans Pricing
  plan_count: 5
  slug: teamcity-plans-pricing
- name: TeamCity Price Estimates
  plan_count: 0
  slug: teamcity-price-estimates
random_paper: 24
rate_limits:
- limit_count: 5
  name: TeamCity Rate Limits
  slug: teamcity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: TeamCity — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: teamcity-jsonschema-spectral-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: base
      contribution: -2.33
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.72
  coverage:
    artifact_dirs: 28
    catalog_earned: 68.7
    catalog_earned_first_party: 12.0
    catalog_gap: 46.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 9.8
    contract_quality: 60.1
    developer_ergonomics: 64.0
    discoverability: 66.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 25.0
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 17
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/teamcity/teamcity-2026-06-20T194957.png
security:
- kind: authentication
  name: TeamCity Authentication
  slug: teamcity-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: TeamCity Domain Security
  slug: teamcity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TeamCity Vulnerability Disclosure
  slug: teamcity-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: teamcity
tags:
- Build Automation
- CI/CD
- Continuous Integration
- Deployment
- Developer Tools
- DevOps
- Testing
use_cases:
- description: Automatically build and test code on every commit or pull request.
  name: Continuous Integration
- description: Deploy applications to staging and production environments automatically.
  name: Continuous Deployment
- description: Build and test across Linux, Windows, and macOS using diverse agent pools.
  name: Multi-Platform Builds
- description: Manage CI/CD for monorepos with selective triggering based on changed paths.
  name: Monorepo CI
- description: Orchestrate build and deploy pipelines for microservices architectures.
  name: Microservices Pipelines
- description: Manage release branches, versioning, and deployment gates.
  name: Release Management
- description: Validate Terraform, Kubernetes, and other IaC configurations in CI pipelines.
  name: Infrastructure as Code Testing
- description: Build, test, and distribute mobile applications for iOS and Android.
  name: Mobile App CI/CD
- description: Maintain audit trails and enforce build policies for regulatory compliance.
  name: Compliance and Audit
website: https://www.jetbrains.com/
---
