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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: JetBrains Agentic Access
  operation_count: 60
  slug: jetbrains-agentic-access
  summary_line: 60 operations · 9 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL_template: https://{instance}.youtrack.cloud/api
  baseurl_source: spec_template
  description: JetBrains Activities API provides access to activity feeds across JetBrains Space, enabling retrieval of recent events, notifications, and user actions for integration with external tools and services
  name: JetBrains Activities API
  phrasing_intents:
  - id: listActivities
    intent: List activity items
    question: What has happened in YouTrack recently?
  phrasing_ops: 1
  slug: jetbrains-activities-api
- baseURL_template: https://{server}/app/rest
  baseurl_source: spec_template
  description: Agent pool management
  name: JetBrains Agent Pools API
  phrasing_intents:
  - id: listAgentPools
    intent: List agent pools
    question: Which agent pools are configured in TeamCity?
  phrasing_ops: 1
  slug: jetbrains-agent-pools-api
- baseURL_template: https://{server}/app/rest
  baseurl_source: spec_template
  description: Build agent management
  name: JetBrains Agents API
  phrasing_intents:
  - id: listAgents
    intent: List build agents
    question: Which build agents are registered with TeamCity?
  - id: getAgent
    intent: Get a build agent
    question: What are the details of one build agent?
  - id: setAgentEnabled
    intent: Enable or disable a build agent
    question: How do I disable a build agent?
  phrasing_ops: 3
  slug: jetbrains-agents-api
- baseURL_template: https://{instance}.youtrack.cloud/api
  baseurl_source: spec_template
  description: Agile board management
  name: JetBrains Agile Boards API
  phrasing_intents:
  - id: listAgileBoards
    intent: List agile boards
    question: Which agile boards exist in my YouTrack instance?
  - id: getAgileBoard
    intent: Get an agile board
    question: What are the details of one agile board?
  phrasing_ops: 2
  slug: jetbrains-agile-boards-api
- baseURL_template: https://{organization}.jetbrains.space/api/http
  baseurl_source: spec_template
  description: HTTP API model and metadata
  name: JetBrains API Model API
  phrasing_intents:
  - id: getHttpApiModel
    intent: Get the HTTP API model
    question: What does the HTTP API model of JetBrains Space describe?
  phrasing_ops: 1
  slug: jetbrains-api-model-api
- baseURL_template: https://{organization}.jetbrains.space/api/http
  baseurl_source: spec_template
  description: Application management
  name: JetBrains Applications API
  phrasing_intents:
  - id: listApplications
    intent: List registered applications
    question: Which applications are registered in my Space instance?
  phrasing_ops: 1
  slug: jetbrains-applications-api
- baseURL_template: https://{organization}.jetbrains.space/api/http
  baseurl_source: spec_template
  description: Automation and CI/CD operations
  name: JetBrains Automation API
  phrasing_intents:
  - id: listAutomationJobs
    intent: List a project's automation jobs
    question: What automation jobs are configured in my project?
  phrasing_ops: 1
  slug: jetbrains-automation-api
- baseURL_template: https://{server}/app/rest
  baseurl_source: spec_template
  description: Build type/configuration management
  name: JetBrains Build Configurations API
  phrasing_intents:
  - id: listBuildTypes
    intent: List build configurations
    question: Which build configurations exist in my TeamCity instance?
  phrasing_ops: 1
  slug: jetbrains-build-configurations-api
- baseURL_template: https://{server}/app/rest
  baseurl_source: spec_template
  description: Build queue management
  name: JetBrains Build Queue API
  phrasing_intents:
  - id: listBuildQueue
    intent: List builds waiting in the queue
    question: Which builds are waiting to run right now?
  - id: triggerBuild
    intent: Trigger a build to run
    question: How do I kick off a build that's not running yet?
  phrasing_ops: 2
  slug: jetbrains-build-queue-api
- baseURL_template: https://{server}/app/rest
  baseurl_source: spec_template
  description: Build execution and results
  name: JetBrains Builds API
  phrasing_intents:
  - id: listBuilds
    intent: List builds matching a locator
    question: How do I see all builds that failed recently?
  - id: getBuild
    intent: Get a specific build
    question: How do I see the details of one build?
  phrasing_ops: 2
  slug: jetbrains-builds-api
- baseURL_template: https://{server}/app/rest
  baseurl_source: spec_template
  description: VCS change tracking
  name: JetBrains Changes API
  phrasing_intents:
  - id: listChanges
    intent: List VCS changes
    question: What changes have been committed to my TeamCity projects?
  phrasing_ops: 1
  slug: jetbrains-changes-api
- baseURL_template: https://{organization}.jetbrains.space/api/http
  baseurl_source: spec_template
  description: Chat and messaging operations
  name: JetBrains Chats API
  phrasing_intents:
  - id: listChannels
    intent: List chat channels
    question: Which chat channels exist in my Space?
  - id: sendMessage
    intent: Send a message to a chat channel
    question: How do I send a message to a chat channel?
  phrasing_ops: 2
  slug: jetbrains-chats-api
- baseURL_template: https://{instance}.youtrack.cloud/hub/api/rest
  baseurl_source: spec_template
  description: User group management
  name: JetBrains Groups API
  phrasing_intents:
  - id: listUserGroups
    intent: List user groups
    question: Which user groups exist in my Hub instance?
  phrasing_ops: 1
  slug: jetbrains-groups-api
- baseURL_template: https://{instance}.youtrack.cloud/api
  baseurl_source: spec_template
  description: Issue management operations
  name: JetBrains Issues API
  phrasing_intents:
  - id: listIssues
    intent: Find issues matching a query
    question: How do I find issues that match a search query?
  - id: createIssue
    intent: Create a new issue
    question: How do I create a bug report issue?
  - id: getIssue
    intent: Get an issue's details
    question: How do I read the details of one issue?
  - id: updateIssue
    intent: Update an existing issue
    question: How do I change the status of an existing issue?
  - id: deleteIssue
    intent: Delete an issue
    question: How do I delete an issue?
  - id: listIssueComments
    intent: List comments on an issue
    question: What comments have been left on an issue?
  - id: addIssueComment
    intent: Comment on an issue
    question: How do I add a comment to an issue?
  phrasing_ops: 7
  slug: jetbrains-issues-api
- baseURL_template: https://{instance}.youtrack.cloud/api
  baseurl_source: spec_template
  description: The IssueTags API from JetBrains — 1 operation(s) for issuetags.
  name: JetBrains IssueTags API
  phrasing_intents:
  - id: listIssueTags
    intent: List issue tags
    question: What tags are defined on my issues?
  phrasing_ops: 1
  slug: jetbrains-issuetags-api
- baseURL: https://plugins.jetbrains.com
  baseurl_source: spec
  description: License checking operations
  name: JetBrains Licenses API
  phrasing_intents:
  - id: checkPluginLicense
    intent: Check a plugin's license status
    question: Is a particular plugin licensed for my IDE?
  phrasing_ops: 1
  slug: jetbrains-licenses-api
- baseURL_template: https://{organization}.jetbrains.space/api/http
  baseurl_source: spec_template
  description: Package repository operations
  name: JetBrains Packages API
  phrasing_intents:
  - id: listPackageRepositories
    intent: List package repositories in a project
    question: Which package repositories exist in my project?
  phrasing_ops: 1
  slug: jetbrains-packages-api
- baseURL_template: https://{instance}.youtrack.cloud/hub/api/rest
  baseurl_source: spec_template
  description: Permission management
  name: JetBrains Permissions API
  phrasing_intents:
  - id: listPermissions
    intent: List all permissions
    question: What permissions are available in JetBrains Hub?
  phrasing_ops: 1
  slug: jetbrains-permissions-api
- baseURL: https://plugins.jetbrains.com
  baseurl_source: spec
  description: Plugin download operations
  name: JetBrains Plugin Download API
  phrasing_intents:
  - id: downloadPlugin
    intent: Download a plugin version
    question: How do I download a specific version of a plugin?
  phrasing_ops: 1
  slug: jetbrains-plugin-download-api
- baseURL: https://plugins.jetbrains.com
  baseurl_source: spec
  description: Plugin upload operations
  name: JetBrains Plugin Upload API
  phrasing_intents:
  - id: uploadPlugin
    intent: Upload a plugin or update
    question: How do I publish a new plugin to the JetBrains Marketplace?
  phrasing_ops: 1
  slug: jetbrains-plugin-upload-api
- baseURL: https://plugins.jetbrains.com
  baseurl_source: spec
  conformant_ops: 0
  description: Plugin listing and search
  name: JetBrains Plugins API
  phrasing_intents:
  - id: listPlugins
    intent: List plugins compatible with an IDE build
    question: Which plugins work with a given IDE build?
  - id: getPlugin
    intent: Get details of one plugin
    question: What are the details of a specific plugin?
  - id: searchPlugins
    intent: Search plugins by keyword
    question: How do I find plugins by keyword?
  phrasing_ops: 3
  slug: jetbrains-plugins-api
- baseURL_template: https://{instance}.youtrack.cloud/hub/api/rest
  baseurl_source: spec_template
  description: Project management
  name: JetBrains Projects API
  phrasing_intents:
  - id: listProjects
    intent: List Hub projects
    question: Which Hub projects exist in my account?
  - id: createProject
    intent: Create a Hub project
    question: How do I create a new project in Hub?
  - id: getProject
    intent: Get a Hub project
    question: What are the details of a Hub project?
  - id: getProjectsByProjectLocator
    intent: Get a project by locator
    question: How do I get details for one project in TeamCity?
  - id: getAdminProjects
    intent: List all projects (admin)
    question: As an admin, how do I list every project?
  - id: getAdminProjectsByProjectId
    intent: Get a project as admin
    question: Can an admin fetch a project by its ID?
  phrasing_ops: 6
  slug: jetbrains-projects-api
- baseURL_template: https://{instance}.youtrack.cloud/hub/api/rest
  baseurl_source: spec_template
  description: Role management
  name: JetBrains Roles API
  phrasing_intents:
  - id: listRoles
    intent: List roles defined in Hub
    question: Which roles are defined in JetBrains Hub?
  phrasing_ops: 1
  slug: jetbrains-roles-api
- baseURL_template: https://{instance}.youtrack.cloud/api
  baseurl_source: spec_template
  description: Saved search query management
  name: JetBrains Saved Queries API
  phrasing_intents:
  - id: listSavedQueries
    intent: List saved search queries
    question: Which saved queries have I stored for searching issues?
  phrasing_ops: 1
  slug: jetbrains-saved-queries-api
- baseURL_template: https://{server}/app/rest
  baseurl_source: spec_template
  description: Server information and metadata
  name: JetBrains Server API
  phrasing_intents:
  - id: getServerInfo
    intent: Get TeamCity server information
    question: Which version of TeamCity is running on my server?
  - id: getSwaggerSpec
    intent: Get the TeamCity REST API specification
    question: Where can I download the full OpenAPI specification for the TeamCity REST API?
  phrasing_ops: 2
  slug: jetbrains-server-api
- baseURL_template: https://{instance}.youtrack.cloud/hub/api/rest
  baseurl_source: spec_template
  description: The Services API from JetBrains — 1 operation(s) for services.
  name: JetBrains Services API
  phrasing_intents:
  - id: listServices
    intent: List connected services
    question: Which services are connected to my Hub?
  phrasing_ops: 1
  slug: jetbrains-services-api
- baseURL_template: https://{organization}.jetbrains.space/api/http
  baseurl_source: spec_template
  description: Team and member management
  name: JetBrains Team Directory API
  phrasing_intents:
  - id: listTeamMembers
    intent: List team member profiles
    question: Who are the people in my organization's team directory?
  - id: listTeams
    intent: List teams in the organization
    question: Which teams exist in my organization?
  phrasing_ops: 2
  slug: jetbrains-team-directory-api
- baseURL_template: https://{server}/app/rest
  baseurl_source: spec_template
  description: Test result tracking
  name: JetBrains Tests API
  phrasing_intents:
  - id: listTestOccurrences
    intent: List test results across builds
    question: Which tests failed across my builds?
  phrasing_ops: 1
  slug: jetbrains-tests-api
- baseURL_template: https://{instance}.youtrack.cloud/hub/api/rest
  baseurl_source: spec_template
  description: User management
  name: JetBrains Users API
  phrasing_intents:
  - id: listUsers
    intent: List Hub users
    question: Which users exist in our Hub instance?
  - id: getUser
    intent: Get a Hub user
    question: What details are stored for a specific Hub user?
  - id: getCurrentUser
    intent: Get the current user
    question: Who am I authenticated as in Hub?
  phrasing_ops: 3
  slug: jetbrains-users-api
- baseURL_template: https://{server}/app/rest
  baseurl_source: spec_template
  description: Version control system root management
  name: JetBrains VCS Roots API
  phrasing_intents:
  - id: listVcsRoots
    intent: List version control roots
    question: Which VCS roots are configured in TeamCity?
  phrasing_ops: 1
  slug: jetbrains-vcs-roots-api
- baseURL_template: https://{instance}.youtrack.cloud/api
  baseurl_source: spec_template
  description: Time tracking and work item management
  name: JetBrains Work Items API
  phrasing_intents:
  - id: listWorkItems
    intent: List work items logged on an issue
    question: How do I see the time spent on a specific issue?
  phrasing_ops: 1
  slug: jetbrains-work-items-api
- baseURL_template: https://{instance}.youtrack.cloud/hub/api/rest
  baseurl_source: spec_template
  description: OAuth2 client management
  name: JetBrains O Auth2 API
  phrasing_intents:
  - id: listOAuth2Clients
    intent: List OAuth2 clients registered in Hub
    question: Which OAuth2 clients are registered in my Hub instance?
  phrasing_ops: 1
  slug: jetbrains-oauth2-api
- baseURL_template: https://{organization}.jetbrains.space/api/http
  baseurl_source: spec_template
  description: Code review operations
  name: JetBrains Codereviews API
  phrasing_intents:
  - id: listCodeReviews
    intent: List code reviews in a project
    question: Which code reviews exist in my project?
  phrasing_ops: 1
  slug: jetbrains-codereviews-api
artifact_total: 91
collections:
- collection_type: open
  name: JetBrains Hub REST Activities API
  slug: open-jetbrains-activities-api
- collection_type: open
  name: JetBrains Hub REST Activities Agent Pools API
  slug: open-jetbrains-agent-pools-api
- collection_type: open
  name: JetBrains Hub REST Activities Agents API
  slug: open-jetbrains-agents-api
- collection_type: open
  name: JetBrains Hub REST Activities Agile Boards API
  slug: open-jetbrains-agile-boards-api
- collection_type: open
  name: JetBrains Hub REST Activities API Model API
  slug: open-jetbrains-api-model-api
- collection_type: open
  name: JetBrains Hub REST Activities Applications API
  slug: open-jetbrains-applications-api
- collection_type: open
  name: JetBrains Hub REST Activities Automation API
  slug: open-jetbrains-automation-api
- collection_type: open
  name: JetBrains Hub REST Activities Build Configurations API
  slug: open-jetbrains-build-configurations-api
- collection_type: open
  name: JetBrains Hub REST Activities Build Queue API
  slug: open-jetbrains-build-queue-api
- collection_type: open
  name: JetBrains Hub REST Activities Builds API
  slug: open-jetbrains-builds-api
- collection_type: open
  name: JetBrains Hub REST Activities Changes API
  slug: open-jetbrains-changes-api
- collection_type: open
  name: JetBrains Hub REST Activities Chats API
  slug: open-jetbrains-chats-api
- collection_type: open
  name: JetBrains Hub REST Activities Groups API
  slug: open-jetbrains-groups-api
- collection_type: open
  name: JetBrains Hub REST API
  slug: open-jetbrains-hub
- collection_type: open
  name: JetBrains Hub REST Activities Issues API
  slug: open-jetbrains-issues-api
- collection_type: open
  name: JetBrains Hub REST Activities IssueTags API
  slug: open-jetbrains-issuetags-api
- collection_type: open
  name: JetBrains Hub REST Activities Licenses API
  slug: open-jetbrains-licenses-api
- collection_type: open
  name: JetBrains Marketplace API
  slug: open-jetbrains-marketplace
- collection_type: open
  name: JetBrains Hub REST Activities OAuth2 API
  slug: open-jetbrains-oauth2-api
- collection_type: open
  name: JetBrains Hub REST Activities Packages API
  slug: open-jetbrains-packages-api
- collection_type: open
  name: JetBrains Hub REST Activities Permissions API
  slug: open-jetbrains-permissions-api
- collection_type: open
  name: JetBrains Hub REST Activities Plugin Download API
  slug: open-jetbrains-plugin-download-api
- collection_type: open
  name: JetBrains Hub REST Activities Plugin Upload API
  slug: open-jetbrains-plugin-upload-api
- collection_type: open
  name: JetBrains Hub REST Activities Plugins API
  slug: open-jetbrains-plugins-api
- collection_type: open
  name: JetBrains Hub REST Activities Projects API
  slug: open-jetbrains-projects-api
- collection_type: open
  name: JetBrains Hub REST Activities Roles API
  slug: open-jetbrains-roles-api
- collection_type: open
  name: JetBrains Hub REST Activities Saved Queries API
  slug: open-jetbrains-saved-queries-api
- collection_type: open
  name: JetBrains Hub REST Activities Server API
  slug: open-jetbrains-server-api
- collection_type: open
  name: JetBrains Hub REST Activities Services API
  slug: open-jetbrains-services-api
- collection_type: open
  name: JetBrains Space HTTP API
  slug: open-jetbrains-space
- collection_type: open
  name: JetBrains Hub REST Activities Team Directory API
  slug: open-jetbrains-team-directory-api
- collection_type: open
  name: JetBrains TeamCity REST API
  slug: open-jetbrains-teamcity
- collection_type: open
  name: JetBrains Hub REST Activities Tests API
  slug: open-jetbrains-tests-api
- collection_type: open
  name: JetBrains Hub REST Activities Users API
  slug: open-jetbrains-users-api
- collection_type: open
  name: JetBrains Hub REST Activities VCS Roots API
  slug: open-jetbrains-vcs-roots-api
- collection_type: open
  name: JetBrains Hub REST Activities Work Items API
  slug: open-jetbrains-work-items-api
- collection_type: open
  name: JetBrains YouTrack REST API
  slug: open-jetbrains-youtrack
common:
- group: commercial
  href: https://artifacts.apis.io/jetbrains/finops/jetbrains-finops.yml
  title: ''
  type: FinOps
  url: finops/jetbrains-finops.yml
- group: operate
  href: https://artifacts.apis.io/jetbrains/rate-limits/jetbrains-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jetbrains-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/jetbrains/rules/jetbrains-rules.yml
  title: ''
  type: Spectral
  url: rules/jetbrains-rules.yml
- group: design
  href: https://artifacts.apis.io/jetbrains/rules/jetbrains-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/jetbrains-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/jetbrains/vocabulary/jetbrains-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jetbrains-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jetbrains/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jetbrains/conformance/jetbrains-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jetbrains-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jetbrains/llms/jetbrains-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jetbrains-llms.txt
- group: auth
  href: https://artifacts.apis.io/jetbrains/well-known/jetbrains-youtrack-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jetbrains-youtrack-security.txt
- group: auth
  href: https://artifacts.apis.io/jetbrains/well-known/jetbrains-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jetbrains-status-security.txt
- group: auth
  href: https://artifacts.apis.io/jetbrains/well-known/jetbrains-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jetbrains-security.txt
- group: auth
  href: https://artifacts.apis.io/jetbrains/well-known/jetbrains-jetbrains-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jetbrains-jetbrains-security.txt
- group: auth
  href: https://artifacts.apis.io/jetbrains/well-known/jetbrains-hub-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jetbrains-hub-security.txt
- group: agent
  href: https://artifacts.apis.io/jetbrains/well-known/jetbrains-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jetbrains-well-known.yml
- group: other
  href: https://artifacts.apis.io/jetbrains/hosts/jetbrains-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jetbrains-hosts.yml
- group: other
  href: https://artifacts.apis.io/jetbrains/vendors/jetbrains-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jetbrains-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.jetbrains.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.jetbrains.com/teamcity/signup/cloud-enterprise/
- group: auth
  title: ''
  type: Security
  url: https://blog.jetbrains.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jetbrains.com/legal/docs/privacy/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.jetbrains.com/youtrack/features/onboarding_pack.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jetbrains.com/store/?section=commercial&billing=yearly
- group: commercial
  href: https://artifacts.apis.io/jetbrains/plans/jetbrains-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jetbrains-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.jetbrains.com/
- group: other
  href: https://artifacts.apis.io/jetbrains/capabilities/jetbrains-capability-edges.yml
  title: JetBrains Business Capability Map
  type: CapabilityMap
  url: capabilities/jetbrains-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jetbrains/agentic-access/jetbrains-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jetbrains-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jetbrains/security/jetbrains-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jetbrains-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jetbrains/security/jetbrains-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jetbrains-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jetbrains/authentication/jetbrains-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jetbrains-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jetbrains
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jetbrains
- group: docs
  title: JetBrains Documentation
  type: Documentation
  url: https://www.jetbrains.com/help/
- group: company
  title: JetBrains Blog
  type: Blog
  url: https://blog.jetbrains.com/
- group: operate
  title: JetBrains Support
  type: Support
  url: https://www.jetbrains.com/support/
- group: operate
  title: JetBrains Issue Tracker
  type: Issues
  url: https://youtrack.jetbrains.com/
- group: other
  href: https://artifacts.apis.io/jetbrains/privacy/jetbrains-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jetbrains-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/thinkrail
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/rider-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/youtrack-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/datalore-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/teamcity-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/kotlin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/ideavim
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/koog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/go-modern-guidelines
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/godot-support
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/roer
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/phpstorm-claude-marketplace
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/junie
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/sbt-structure
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/context
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jetbrains/hexana
created: '2025-01-01'
description: JetBrains is a software development company that provides integrated development environments, CI/CD tools, issue tracking, and team collaboration platforms for software developers. Their product suite includes IntelliJ IDEA, TeamCity, YouTrack, Space, Hub, and the JetBrains Marketplace, all of which offer APIs for programmatic integration and automation of development workflows.
finops:
- has_sources: true
  method: derived
  name: JetBrains Finops
  primary_unit: user
  service_category: ''
  slug: jetbrains-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jetbrains.png
json_schemas:
- name: JetBrains TeamCity Build Agent
  property_count: 9
  slug: build-agent
- name: JetBrains TeamCity Build
  property_count: 12
  slug: build
- name: JetBrains YouTrack Issue
  property_count: 11
  slug: issue
- name: JetBrains Marketplace Plugin
  property_count: 10
  slug: plugin
- name: JetBrains Project
  property_count: 6
  slug: project
- name: JetBrains User
  property_count: 7
  slug: user
json_structures:
- name: JetBrains Structure
  property_count: 0
  slug: jetbrains-structure
jsonld:
- class_count: 11
  name: Jetbrains Context
  property_count: 7
  slug: jetbrains-context
layout: provider
modified: '2026-05-19'
name: JetBrains
nav: Providers
network: true
overview: 'JetBrains publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Activities API, Agent Pools API, Agents API, and 30 more. Tagged areas include CI/CD, Developer Tools, IDE, JetBrains, and IDEs.


  The JetBrains catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  JetBrains'' developer surface includes signup flow, getting-started guide, pricing, authentication, documentation, engineering blog, support, and 46 more developer resources.'
plans:
- name: JetBrains Plans Pricing
  plan_count: 14
  slug: jetbrains-plans-pricing
- name: JetBrains Price Estimates
  plan_count: 0
  slug: jetbrains-price-estimates
random_paper: 2
rate_limits:
- limit_count: 4
  name: JetBrains Rate Limits
  slug: jetbrains-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: JetBrains — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: jetbrains-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: JetBrains API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 2
  slug: jetbrains-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.25
  coverage:
    artifact_dirs: 35
    catalog_earned: 79.0
    catalog_earned_first_party: 12.0
    catalog_gap: 36.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 66.5
    developer_ergonomics: 41.3
    discoverability: 80.4
    operational_transparency: 35.7
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jetbrains/jetbrains-2026-06-20T183725.png
security:
- kind: authentication
  name: JetBrains Authentication
  slug: jetbrains-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: JetBrains Domain Security
  slug: jetbrains-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: JetBrains Vulnerability Disclosure
  slug: jetbrains-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: jetbrains-build-queue-trigger-and-list
  slug: jetbrains-build-queue-trigger-and-list
  url: https://artifacts.apis.io/jetbrains/skills/jetbrains-build-queue-trigger-and-list.md
- name: jetbrains-chats-send-message
  slug: jetbrains-chats-send-message
  url: https://artifacts.apis.io/jetbrains/skills/jetbrains-chats-send-message.md
- name: jetbrains-create-issue-with-comment
  slug: jetbrains-create-issue-with-comment
  url: https://artifacts.apis.io/jetbrains/skills/jetbrains-create-issue-with-comment.md
slug: jetbrains
tags:
- CI/CD
- Developer Tools
- IDE
- JetBrains
- IDEs
- Continuous Integration
- Project Management
- Code Quality
- Data Science
- AI Coding - CI/CD - Developer Tools - IDE - JetBrains
website: https://www.jetbrains.com/
---
