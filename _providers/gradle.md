---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://develocity.example.com/api
  baseurl_source: declared
  description: Endpoints related to Develocity authentication and authorization. The permissions required for these endpoints vary. Consult the endpoint descriptions.
  name: Gradle Auth API
  phrasing_intents:
  - id: RevokeSigningKeys
    intent: Revoke auth token signing keys
    question: How do I rotate the auth token signing keys and invalidate all existing tokens?
  - id: CreateAccessToken
    intent: Create a short-lived access token
    question: How do I generate a short-lived access token for a CI job?
  phrasing_ops: 2
  slug: gradle-auth-api
- baseURL: https://develocity.example.com/api
  baseurl_source: declared
  description: Endpoints related to configuring the Build Cache nodes of the Develocity instance. To access these endpoints the user requires the `Configure Build Caching` permission.
  name: Gradle BuildCache API
  phrasing_intents:
  - id: GetBuildCacheNode
    intent: View a build cache node's config
    question: Is a particular build cache node enabled and how is its replication set up?
  - id: CreateOrUpdateBuildCacheNode
    intent: Create or update a build cache node
    question: How do I turn on a new build cache node for my builds?
  - id: InitiatePurgeOfBuildCacheNode
    intent: Purge all entries from a build cache node
    question: How do I clear every cached entry from a build cache node?
  - id: RegenerateSecretOfBuildCacheNode
    intent: Rotate a build cache node's secret
    question: How do I rotate the secret on a build cache node so old builds stop connecting?
  phrasing_ops: 4
  slug: gradle-buildcache-api
- baseURL: https://develocity.example.com/api
  baseurl_source: declared
  description: Endpoints related to retrieving details of a build from the Develocity instance. To access these endpoints the user requires the `Access build data via the API` permission.
  name: Gradle Builds API
  phrasing_intents:
  - id: GetBuilds
    intent: List build scans
    question: Which builds have been processed by Develocity?
  - id: GetBuild
    intent: Get common attributes of a build
    question: What common attributes were recorded for a build scan?
  - id: GetBazelAttributes
    intent: Get Bazel attributes of a build
    question: What attributes were recorded for a Bazel build?
  - id: GetBazelCriticalPath
    intent: Get the Bazel critical path
    question: Which tasks form the critical path of a Bazel build?
  - id: GetGradleArtifactTransformExecutions
    intent: List Gradle artifact transform executions
    question: Which artifact transform executions ran in a Gradle build?
  - id: GetGradleAttributes
    intent: Get Gradle attributes of a build
    question: What attributes were recorded for a Gradle build?
  - id: GetGradleBuildCachePerformance
    intent: Get Gradle build cache performance
    question: How much of a Gradle build's work came from the build cache?
  - id: GetGradleBuildProfileOverview
    intent: Get a Gradle build's performance profile overview
    question: What does the performance profile overview of a Gradle build show?
  phrasing_ops: 35
  slug: gradle-builds-api
- baseURL: https://develocity.example.com/api
  baseurl_source: declared
  description: Endpoints for comparing two builds to identify differences in work unit inputs, dependencies, and other dimensions. To access these endpoints the user requires the `Access build data via the API` perm
  name: Gradle Comparison API
  phrasing_intents:
  - id: GetComparisonInputs
    intent: Get full input differences between builds
    question: What changed in each work unit between two builds?
  - id: GetComparisonSummary
    intent: Summarize differences between builds
    question: Which build dimensions differ between two builds?
  phrasing_ops: 2
  slug: gradle-comparison-api
- baseURL: https://develocity.example.com/api
  baseurl_source: declared
  description: 'Endpoints related to retrieving details about failures of builds from the Develocity instance. To access these endpoints the user requires the `Access build data via the API` permission. **<mark>Beta:'
  name: Gradle Failures API
  phrasing_intents:
  - id: GetBuildFailures
    intent: Get the failures of a build
    question: Which Gradle, Maven and npm failures happened in a build?
  - id: GetFailureGroups
    intent: List failure groups
    question: What failure groups are defined for my builds?
  phrasing_ops: 2
  slug: gradle-failures-api
- baseURL: https://develocity.example.com/api
  baseurl_source: declared
  description: Endpoints related to the Develocity installation and its state.
  name: Gradle Meta API
  phrasing_intents:
  - id: GetVersion
    intent: Get the Develocity version
    question: Which version of Develocity is running?
  phrasing_ops: 1
  slug: gradle-meta-api
- baseURL: https://develocity.example.com/api
  baseurl_source: declared
  description: 'Endpoints related to the management of project-level access control in Develocity. To access these endpoints the user requires the `Administer Projects` permission. **<mark>Beta:</mark> _The Projects '
  name: Gradle Projects API
  phrasing_intents:
  - id: ListProjectGroups
    intent: List project groups
    question: Which project groups are configured for project-level access control?
  - id: GetProjectGroup
    intent: Get a project group
    question: How do I look up one project group by its ID?
  - id: CreateOrUpdateProjectGroup
    intent: Create or update a project group
    question: How do I create a project group for access control?
  - id: DeleteProjectGroup
    intent: Delete a project group
    question: How do I remove a project group?
  - id: ListProjects
    intent: List access control projects
    question: Which projects are configured for project-level access control?
  - id: GetProject
    intent: Get an access control project
    question: How do I look up one access control project by its ID?
  - id: CreateOrUpdateProject
    intent: Create or update an access control project
    question: How do I create an access control project?
  phrasing_ops: 7
  slug: gradle-projects-api
- baseURL: https://develocity.example.com/api
  baseurl_source: declared
  description: Endpoints related to the management of Test Distribution resources. To access these endpoints the user requires the `Admin` permission.
  name: Gradle TestDistribution API
  phrasing_intents:
  - id: ListTestDistributionAgentPools
    intent: List test distribution agent pools
    question: Which agent pools are configured for test distribution?
  - id: CreateTestDistributionAgentPool
    intent: Create a test distribution agent pool
    question: How do I create a new pool of test distribution agents?
  - id: GetTestDistributionAgentPool
    intent: View a test distribution agent pool
    question: What capabilities and size does a particular test distribution pool have?
  - id: CreateOrUpdateTestDistributionAgentPool
    intent: Create or update a test distribution agent pool
    question: How do I create a test distribution agent pool if it doesn't exist?
  - id: DeleteTestDistributionAgentPool
    intent: Delete a test distribution agent pool
    question: How do I remove a test distribution agent pool?
  - id: ListTestDistributionAgentPoolRegistrationKeys
    intent: List registration keys for an agent pool
    question: Which registration keys exist for a test distribution agent pool?
  - id: GenerateTestDistributionAgentPoolRegistrationKey
    intent: Generate a registration key for an agent pool
    question: How do I generate a new registration key for test distribution agents?
  - id: GetTestDistributionAgentPoolRegistrationKey
    intent: Get an agent pool registration key
    question: What does a specific test distribution registration key contain?
  phrasing_ops: 11
  slug: gradle-testdistribution-api
- baseURL: https://develocity.example.com/api
  baseurl_source: declared
  description: Endpoints related to retrieving details of tests of the Develocity instance. To access these endpoints the user requires the `Access build data via the API` permission. The Develocity installation als
  name: Gradle Tests API
  phrasing_intents:
  - id: GetBuildTests
    intent: Get test results for a build
    question: Which tests ran in a particular build?
  - id: GetTestCases
    intent: List test cases in a container
    question: What test cases were run in a container?
  - id: GetTestContainers
    intent: List test containers
    question: Which test containers were run in a build?
  phrasing_ops: 3
  slug: gradle-tests-api
artifact_total: 29
collections:
- collection_type: open
  name: Develocity Auth API
  slug: open-gradle-auth-api
- collection_type: open
  name: Develocity Auth BuildCache API
  slug: open-gradle-buildcache-api
- collection_type: open
  name: Develocity Auth Builds API
  slug: open-gradle-builds-api
- collection_type: open
  name: Develocity Auth Comparison API
  slug: open-gradle-comparison-api
- collection_type: open
  name: Auth Develocity API
  slug: open-gradle-develocity-api
- collection_type: open
  name: Develocity Auth Failures API
  slug: open-gradle-failures-api
- collection_type: open
  name: Develocity Auth GradleEnterprise API
  slug: open-gradle-gradleenterprise-api
- collection_type: open
  name: Develocity Auth Meta API
  slug: open-gradle-meta-api
- collection_type: open
  name: Develocity Auth Projects API
  slug: open-gradle-projects-api
- collection_type: open
  name: Develocity Auth TestDistribution API
  slug: open-gradle-testdistribution-api
- collection_type: open
  name: Develocity Auth Tests API
  slug: open-gradle-tests-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/gradle/overview
- group: other
  href: https://artifacts.apis.io/gradle/capabilities/gradle-capability-edges.yml
  title: Gradle Business Capability Map
  type: CapabilityMap
  url: capabilities/gradle-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.develocity.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.develocity.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.develocity.ai/2026.2/reference/develocity-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.develocity.ai/2026.2/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://gradle.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gradle
- group: operate
  title: ''
  type: Support
  url: https://community.gradle.org/
- group: start
  title: ''
  type: SignUp
  url: https://scans.gradle.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gradle.com/help/legal-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gradle.com/legal/privacy/
- group: docs
  href: https://artifacts.apis.io/gradle/openapi/_original/gradle-develocity-openapi.yaml
  title: ''
  type: OpenAPI
  url: openapi/_original/gradle-develocity-openapi.yaml
- group: agent
  href: https://artifacts.apis.io/gradle/llms/gradle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gradle-llms.txt
- group: build
  href: https://artifacts.apis.io/gradle/packages/gradle-packages.yml
  title: ''
  type: Packages
  url: packages/gradle-packages.yml
- group: build
  href: https://artifacts.apis.io/gradle/packages/gradle-packages.yml
  title: ''
  type: SDKs
  url: packages/gradle-packages.yml
- group: agent
  href: https://artifacts.apis.io/gradle/mcp/gradle-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gradle-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gradle/well-known/gradle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gradle-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gradle/well-known/gradle-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gradle-security.txt
- group: auth
  href: https://artifacts.apis.io/gradle/authentication/gradle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gradle-authentication.yml
- group: design
  href: https://artifacts.apis.io/gradle/conventions/gradle-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gradle-conventions.yml
- group: design
  href: https://artifacts.apis.io/gradle/errors/gradle-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gradle-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gradle/conformance/gradle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gradle-conformance.yml
- group: auth
  href: https://artifacts.apis.io/gradle/security/gradle-trust-center.yml
  title: ''
  type: Compliance
  url: security/gradle-trust-center.yml
- group: design
  href: https://artifacts.apis.io/gradle/data-model/gradle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gradle-data-model.yml
- group: other
  href: https://artifacts.apis.io/gradle/overlays/gradle-develocity-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gradle-develocity-overlay.yaml
- group: design
  href: https://artifacts.apis.io/gradle/lifecycle/gradle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gradle-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gradle.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.develocity.ai/2026.2/miscellaneous/
- group: operate
  href: https://artifacts.apis.io/gradle/changelog/gradle-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gradle-changelog.yml
- group: build
  href: https://artifacts.apis.io/gradle/cli/gradle-cli.yml
  title: ''
  type: CLI
  url: cli/gradle-cli.yml
- group: auth
  href: https://artifacts.apis.io/gradle/security/gradle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gradle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gradle/security/gradle-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gradle-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/gradle/.github/blob/master/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/gradle/security/gradle-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gradle-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/gradle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/gradle/terms/gradle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gradle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gradle/privacy/gradle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gradle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gradle/eligibility/gradle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gradle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gradle/ai-preferences/gradle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gradle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gradle/data-license/gradle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gradle-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gradle/gradle-skills
created: '2026-07-17'
description: Gradle Inc. (Gradle Technologies) is the company behind the open-source Gradle Build Tool, downloaded more than 25 million times a month across the Java, JVM, Android, Kotlin, C/C++, and native ecosystems, and Develocity (formerly Gradle Enterprise), its commercial Developer Productivity Engineering platform. Develocity adds Build Scan, Build Cache, Predictive Test Selection, and Test Distribution to accelerate and stabilize builds and tests. The Develocity API is a JSON REST API, described with OpenAPI, that provides programmatic access to build data, failures, tests, projects, project groups, Build Cache node configuration, Test Distribution agent pools, and short-lived access tokens on a self-hosted Develocity instance. Founded in 2009 and headquartered in San Francisco with offices in Berlin and Melbourne, Gradle raised a $27M Series C led by Triangle Peak Partners.
image: https://assets.gradle.com/logo/develocity-logo.svg
layout: provider
mcp_servers:
- description: Develocity ships official Model Context Protocol servers that give AI agents access to Develocity build data and analytics. Because Develocity is self-hosted, the MCP server is exposed on the customer
  name: Gradle MCP Server
  slug: gradle-mcp-yml
modified: '2026-07-19'
name: Gradle
nav: Providers
network: true
overview: 'Gradle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Auth API, BuildCache API, Builds API, and 6 more. Tagged areas include Company, Developer Tools, Build Automation, Developer Productivity, and CI/CD.


  The Gradle catalog on APIs.io includes 1 Spectral governance ruleset.


  Gradle''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 35 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Gradle API Rules
  rule_count: 73
  severity_counts:
    error: 62
    hint: 0
    info: 3
    warn: 8
  slug: gradle-rules
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 58.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.8
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 65.2
    developer_ergonomics: 75.0
    discoverability: 71.7
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 62.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/gradle/gradle-2026-07-25T220203.png
security:
- kind: authentication
  name: Gradle Authentication
  slug: gradle-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Gradle Domain Security
  slug: gradle-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Gradle Vulnerability Disclosure
  slug: gradle-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Gradle Trust Center
  slug: gradle-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2
skill_count: 3
skills:
- name: Inspect a build and its performance
  slug: gradle-inspect-build
  url: https://artifacts.apis.io/gradle/skills/gradle-inspect-build.md
- name: Manage Test Distribution agent pools
  slug: gradle-manage-test-distribution
  url: https://artifacts.apis.io/gradle/skills/gradle-manage-test-distribution.md
- name: Triage build failures
  slug: gradle-triage-failures
  url: https://artifacts.apis.io/gradle/skills/gradle-triage-failures.md
slug: gradle
tags:
- Company
- Developer Tools
- Build Automation
- Developer Productivity
- CI/CD
- Build Analytics
- Testing
- DevOps
- Java
- Build Cache
website: https://docs.develocity.ai/
---
