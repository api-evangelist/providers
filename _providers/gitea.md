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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 39.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 236
  human_in_the_loop: 6
  name: Gitea Agentic Access
  operation_count: 473
  slug: gitea-agentic-access
  summary_line: 473 operations · 236 acting · 6 human-in-the-loop
api_count: 4
apis:
- description: GitHub-Actions-compatible workflow engine embedded in Gitea. The Actions API surface is exposed under the main REST API (/repos/{owner}/{repo}/actions/* and /admin/actions/*) for managing workflows, r
  name: Gitea Actions API
  slug: gitea-actions-api
- description: Multi-format package registry built into Gitea exposing client protocols for 24 ecosystems including Cargo, Composer, Conan, Conda, Container (OCI), CRAN, Debian, Generic, Go, Helm, Maven, npm, NuGet,
  name: Gitea Package Registry
  slug: gitea-package-registry
- description: Outbound HTTP webhook system delivering JSON event payloads for pushes, pull requests, issues, releases, package events, and more. Webhooks are configurable per repository, organization or instance-wi
  name: Gitea Webhooks
  slug: gitea-webhooks
- description: Gitea Cloud management plane for provisioning and operating single-tenant managed Gitea instances. Each provisioned instance exposes the same REST API at /api/v1/. The management plane itself does not
  name: Gitea Cloud Management API
  slug: gitea-cloud-management-api
- baseURL: https://gitea.com/api/v1
  baseurl_source: declared
  description: The admin API from Gitea — 22 operation(s) for admin.
  name: Gitea Admin API
  phrasing_intents:
  - id: listAdminWorkflowJobs
    intent: List all Actions jobs on the instance
    question: As a site admin, which Actions jobs are queued or running across the whole instance?
  - id: getAdminRunners
    intent: List all global Actions runners
    question: Which instance-wide runners are registered on this Gitea server?
  - id: adminCreateRunnerRegistrationToken
    intent: Get a global runner registration token
    question: How do I get a token to register a runner that serves the entire instance?
  - id: getAdminRunner
    intent: Get a global Actions runner
    question: What's the status of a specific instance-wide runner?
  - id: deleteAdminRunner
    intent: Delete a global Actions runner
    question: How do I unregister a shared runner from the whole instance?
  - id: updateAdminRunner
    intent: Enable or disable a global runner
    question: Can I take a shared instance runner out of rotation without deleting it?
  - id: listAdminWorkflowRuns
    intent: List all workflow runs on the instance
    question: Which workflow runs have happened across every repo on the server?
  - id: adminCronList
    intent: List scheduled cron tasks
    question: Which background cron tasks does this Gitea server run, and when did they last run?
  phrasing_ops: 32
  slug: gitea-admin-api
- baseURL: https://gitea.com/api/v1
  baseurl_source: declared
  description: The issue API from Gitea — 34 operation(s) for issue.
  name: Gitea Issue API
  phrasing_intents:
  - id: issueSearchIssues
    intent: Search issues across all my accessible repos
    question: Can I search issues across every Gitea repository I have access to at once?
  - id: issueListIssues
    intent: List a repository's issues
    question: What issues are currently open in a single repository?
  - id: issueCreateIssue
    intent: Open a new issue in a repository
    question: How do I open a new issue in a Gitea repo?
  - id: issueGetRepoComments
    intent: List all issue comments in a repository
    question: Can I pull every issue comment posted anywhere in a repository?
  - id: issueGetComment
    intent: Get a single issue comment
    question: How can I fetch one specific issue comment by its ID?
  - id: issueDeleteComment
    intent: Delete an issue comment by its ID
    question: Can I delete an issue comment using just the repo and comment ID?
  - id: issueEditComment
    intent: Edit the text of an issue comment
    question: Can I change the wording of a comment I already posted on an issue?
  - id: issueListIssueCommentAttachments
    intent: List files attached to an issue comment
    question: Which files are attached to a particular issue comment?
  phrasing_ops: 69
  slug: gitea-issue-api
- baseURL: https://gitea.com/api/v1
  baseurl_source: declared
  description: The miscellaneous API from Gitea — 12 operation(s) for miscellaneous.
  name: Gitea Miscellaneous API
  phrasing_intents:
  - id: listGitignoresTemplates
    intent: List available .gitignore templates
    question: Which .gitignore templates can I pick from when creating a repo?
  - id: getGitignoreTemplateInfo
    intent: Get a .gitignore template's contents
    question: What does a particular .gitignore template actually contain?
  - id: listLabelTemplates
    intent: List available issue label templates
    question: Which issue label sets can I seed a new repository with?
  - id: getLabelTemplateInfo
    intent: Get the labels in a label template
    question: What labels and colors come in a given label template?
  - id: listLicenseTemplates
    intent: List available license templates
    question: Which open source licenses can I choose when creating a repository?
  - id: getLicenseTemplateInfo
    intent: Get a license template's text
    question: What's the full text of a given license template?
  - id: renderMarkdown
    intent: Render Markdown to HTML
    question: How do I preview Markdown as HTML the way Gitea displays it?
  - id: renderMarkdownRaw
    intent: Render a raw Markdown body to HTML
    question: Can I send plain Markdown text as the request body and get HTML back?
  phrasing_ops: 12
  slug: gitea-miscellaneous-api
- baseURL: https://gitea.com/api/v1
  baseurl_source: declared
  description: The notification API from Gitea — 4 operation(s) for notification.
  name: Gitea Notification API
  phrasing_intents:
  - id: notifyGetList
    intent: List my notification threads
    question: What notifications do I have across all my repositories?
  - id: notifyReadList
    intent: Mark all my notifications read, pinned or unread
    question: How do I mark every notification in my inbox as read at once?
  - id: notifyNewAvailable
    intent: Check for unread notifications
    question: Do I have any unread notifications right now?
  - id: notifyGetThread
    intent: Get a notification thread
    question: What is a specific notification about?
  - id: notifyReadThread
    intent: Mark one notification thread read
    question: How do I mark a single notification as read?
  - id: notifyGetRepoList
    intent: List my notifications for one repository
    question: What notifications do I have for a specific repository?
  - id: notifyReadRepoList
    intent: Mark a repository's notifications read
    question: How do I clear all notifications for just one repository?
  phrasing_ops: 7
  slug: gitea-notification-api
- baseURL: https://gitea.com/api/v1
  baseurl_source: declared
  description: The organization API from Gitea — 37 operation(s) for organization.
  name: Gitea Organization API
  phrasing_intents:
  - id: createOrgRepoDeprecated
    intent: Create an org repo via the legacy /org path
    question: Is there an older, deprecated /org endpoint for creating a repository under an organization?
  - id: orgGetAll
    intent: List all organizations on the instance
    question: Which organizations exist on this Gitea server?
  - id: orgCreate
    intent: Create an organization
    question: How do I create a new organization for my team?
  - id: orgGet
    intent: Get an organization's profile
    question: What are the website, location and visibility settings of an organization?
  - id: orgDelete
    intent: Delete an organization
    question: Can I delete an organization I no longer need?
  - id: orgEdit
    intent: Update an organization's profile settings
    question: Can I change an organization's description, website or contact email?
  - id: getOrgWorkflowJobs
    intent: List an organization's Actions workflow jobs
    question: Which Actions jobs are running or queued across an organization?
  - id: getOrgRunners
    intent: List an organization's Actions runners
    question: What self-hosted runners are registered to an organization?
  phrasing_ops: 67
  slug: gitea-organization-api
- baseURL: https://gitea.com/api/v1
  baseurl_source: declared
  description: The package API from Gitea — 7 operation(s) for package.
  name: Gitea Package API
  phrasing_intents:
  - id: listPackages
    intent: List an owner's packages
    question: Which packages has a user or organization published to the registry?
  - id: listPackageVersions
    intent: List all versions of a package
    question: Which versions of a package have been published?
  - id: deletePackage
    intent: Delete a package and all its versions
    question: How do I remove a whole package, every version included?
  - id: getLatestPackageVersion
    intent: Get the latest version of a package
    question: What is the newest published version of a package?
  - id: linkPackage
    intent: Link a package to a repository
    question: How do I connect a package to the repository that builds it?
  - id: unlinkPackage
    intent: Unlink a package from its repository
    question: How do I detach a package from the repository it's linked to?
  - id: getPackage
    intent: Get a specific package version
    question: What are the details of one specific version of a package?
  - id: deletePackageVersion
    intent: Delete one version of a package
    question: How do I delete a single bad release but keep the rest of the package?
  phrasing_ops: 9
  slug: gitea-package-api
- baseURL: https://gitea.com/api/v1
  baseurl_source: declared
  description: The repository API from Gitea — 133 operation(s) for repository.
  name: Gitea Repository API
  phrasing_intents:
  - id: repoMigrate
    intent: Migrate a remote git repository
    question: How do I import an existing repository from another git server into Gitea?
  - id: repoSearch
    intent: Search repositories
    question: What's the way to find repositories matching a keyword across the whole instance?
  - id: repoGet
    intent: Get a repository's details
    question: How can I look up the details of a single repository, like its default branch and visibility?
  - id: repoDelete
    intent: Delete a repository
    question: How do I permanently delete a repository?
  - id: repoEdit
    intent: Change a repository's settings
    question: Can I rename a repository or change its description and website?
  - id: getArtifacts
    intent: List a repository's Actions artifacts
    question: What build artifacts have Actions workflows produced in this repository?
  - id: getArtifact
    intent: Get one Actions artifact
    question: How do I see the metadata of a single workflow artifact, like its size and expiry?
  - id: deleteArtifact
    intent: Delete an Actions artifact
    question: How can I delete a workflow artifact I no longer need to free up storage?
  phrasing_ops: 196
  slug: gitea-repository-api
- baseURL: https://gitea.com/api/v1
  baseurl_source: declared
  description: The settings API from Gitea — 4 operation(s) for settings.
  name: Gitea Settings API
  phrasing_intents:
  - id: getGeneralAPISettings
    intent: Get the instance's API settings
    question: What is the maximum page size the Gitea API allows on this server?
  - id: getGeneralAttachmentSettings
    intent: Get the instance's attachment settings
    question: How large can file attachments be on this server?
  - id: getGeneralRepositorySettings
    intent: Get the instance's repository settings
    question: Are repository mirrors, migrations or forks disabled on this server?
  - id: getGeneralUISettings
    intent: Get the instance's UI settings
    question: What themes and default theme does this Gitea instance offer?
  phrasing_ops: 4
  slug: gitea-settings-api
- baseURL: https://gitea.com/api/v1
  baseurl_source: declared
  description: The user API from Gitea — 48 operation(s) for user.
  name: Gitea User API
  phrasing_intents:
  - id: userGetCurrent
    intent: Get my own Gitea user profile
    question: Which Gitea account is my API token signed in as?
  - id: getUserWorkflowJobs
    intent: List my Actions workflow jobs
    question: What Actions workflow jobs are running across my personal account?
  - id: getUserRunners
    intent: List my user-level Actions runners
    question: Which Actions runners are registered to my personal account?
  - id: userCreateRunnerRegistrationToken
    intent: Get a token to register a personal runner
    question: How do I get a registration token to attach a runner to my own account?
  - id: getUserRunner
    intent: Get one of my user-level runners
    question: What are the details and status of one specific runner on my account?
  - id: deleteUserRunner
    intent: Remove a user-level runner
    question: How can I unregister a runner I no longer use from my personal account?
  - id: updateUserRunner
    intent: Enable or disable a user-level runner
    question: Can I pause one of my personal runners without deleting it?
  - id: getUserWorkflowRuns
    intent: List my Actions workflow runs
    question: Which workflow runs have been triggered across my personal repos?
  phrasing_ops: 76
  slug: gitea-user-api
arazzos:
- description: Create a repository, open a tracking issue in it, and add a kickoff comment.
  name: Gitea Bootstrap Repository With Tracking Issue
  slug: gitea-bootstrap-repo-with-tracking-issue-workflow
- description: Create a feature branch, open a pull request, and merge it.
  name: Gitea Feature Branch To Merged Pull Request
  slug: gitea-branch-pull-request-merge-workflow
- description: Post a closing comment on an issue and then close it.
  name: Gitea Comment And Close Issue
  slug: gitea-comment-and-close-issue-workflow
- description: Create a branch, commit a new file to it, and open a pull request.
  name: Gitea Commit File On New Branch And Open Pull Request
  slug: gitea-commit-file-and-open-pr-workflow
- description: Create a branch and poll until it is retrievable from the repository.
  name: Gitea Create Branch And Await Availability
  slug: gitea-create-branch-and-await-workflow
- description: Create a draft release, attach an asset, then publish the release.
  name: Gitea Draft Then Publish Release
  slug: gitea-draft-then-publish-release-workflow
- description: Create a repository label and apply it to an existing issue.
  name: Gitea Create Label And Apply To Issue
  slug: gitea-label-create-and-apply-workflow
- description: Create a milestone and open an issue assigned to that milestone.
  name: Gitea Create Milestone With Tracked Issue
  slug: gitea-milestone-with-issue-workflow
- description: Confirm a repository is a mirror, trigger a sync, and verify a branch.
  name: Gitea Sync Mirror And Confirm Branch
  slug: gitea-mirror-sync-workflow
- description: Open a pull request and then triage it with assignees and labels.
  name: Gitea Open And Triage Pull Request
  slug: gitea-open-and-triage-pull-request-workflow
- description: Create an organization, add a repository, and create an org-wide label.
  name: Gitea Bootstrap Organization With Shared Label
  slug: gitea-org-bootstrap-with-label-workflow
- description: Create an organization, add a repository to it, and register a webhook.
  name: Gitea Provision Organization Repository With Webhook
  slug: gitea-org-repo-with-webhook-workflow
- description: Create an organization and register an organization-level webhook.
  name: Gitea Create Organization With Webhook
  slug: gitea-org-with-webhook-workflow
- description: Create a release and confirm it by looking it up by its tag.
  name: Gitea Create Release And Verify By Tag
  slug: gitea-release-and-verify-by-tag-workflow
- description: Create a release on a tag and upload a binary asset to it.
  name: Gitea Publish Release With Asset
  slug: gitea-release-with-asset-workflow
- description: Create a repository, create a label in it, and open a pre-labeled issue.
  name: Gitea Create Repository With A Labeled Issue
  slug: gitea-repo-with-labeled-issue-workflow
- description: Create a repository for the authenticated user and register a webhook.
  name: Gitea Create Repository With Webhook
  slug: gitea-repo-with-webhook-workflow
- description: Confirm a repository exists, open an issue in it, and comment on it.
  name: Gitea Report Issue To Existing Repository
  slug: gitea-report-issue-to-existing-repo-workflow
- description: Create a milestone and label, open an issue under them, and apply the label.
  name: Gitea Sprint Issue Setup
  slug: gitea-sprint-issue-setup-workflow
artifact_total: 142
asyncapis:
- description: ''
  name: Gitea Webhooks
  slug: gitea-webhooks
collections:
- collection_type: postman
  name: Gitea API
  slug: postman-gitea-rest-api-openapi-original
- collection_type: postman
  name: Gitea API
  slug: postman-gitea-rest-api
- collection_type: open
  name: Gitea admin API
  slug: open-gitea-admin-api
- collection_type: open
  name: Gitea admin issue API
  slug: open-gitea-issue-api
- collection_type: open
  name: Gitea admin miscellaneous API
  slug: open-gitea-miscellaneous-api
- collection_type: open
  name: Gitea admin notification API
  slug: open-gitea-notification-api
- collection_type: open
  name: Gitea admin organization API
  slug: open-gitea-organization-api
- collection_type: open
  name: Gitea admin package API
  slug: open-gitea-package-api
- collection_type: open
  name: Gitea admin repository API
  slug: open-gitea-repository-api
- collection_type: open
  name: Gitea API
  slug: open-gitea-rest-api
- collection_type: open
  name: Gitea admin settings API
  slug: open-gitea-settings-api
- collection_type: open
  name: Gitea admin user API
  slug: open-gitea-user-api
common:
- group: agent
  href: https://artifacts.apis.io/gitea/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://about.gitea.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://about.gitea.com/privacy-policy
- group: design
  href: https://artifacts.apis.io/gitea/rules/gitea-rules.yml
  title: ''
  type: Spectral
  url: rules/gitea-rules.yml
- group: design
  href: https://artifacts.apis.io/gitea/rules/gitea-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/gitea-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/gitea/rules/gitea-gitea-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/gitea-gitea-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/gitea/asyncapi/gitea-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gitea-webhooks.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://blog.gitea.com/
- group: other
  href: https://artifacts.apis.io/gitea/grpc/gitea-ping-v1-messages.proto
  title: ''
  type: Protobuf
  url: grpc/gitea-ping-v1-messages.proto
- group: other
  href: https://artifacts.apis.io/gitea/hosts/gitea-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gitea-hosts.yml
- group: build
  href: https://artifacts.apis.io/gitea/integrations/gitea-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gitea-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gitea/vendors/gitea-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gitea-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://about.gitea.com/news
- group: start
  title: ''
  type: Login
  url: https://gitea.com/user/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gitea.com/usage/actions/quickstart/
- group: other
  href: https://artifacts.apis.io/gitea/capabilities/gitea-capability-edges.yml
  title: Gitea Business Capability Map
  type: CapabilityMap
  url: capabilities/gitea-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/go-gitea/gitea/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/go-gitea/gitea/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/go-gitea/gitea/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/go-gitea/gitea/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/go-gitea/gitea/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/go-gitea/gitea/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/gitea/agentic-access/gitea-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gitea-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gitea/security/gitea-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gitea-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gitea/security/gitea-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gitea-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gitea/security/gitea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gitea-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gitea/authentication/gitea-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gitea-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gitea/scopes/gitea-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gitea-scopes.yml
- group: build
  href: https://artifacts.apis.io/gitea/packages/gitea-packages.yml
  title: ''
  type: Packages
  url: packages/gitea-packages.yml
- group: agent
  href: https://artifacts.apis.io/gitea/well-known/gitea-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gitea-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gitea/well-known/gitea-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gitea-security.txt
- group: agent
  href: https://artifacts.apis.io/gitea/mcp/gitea-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gitea-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gitea/llms/gitea-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gitea-llms.txt
- group: other
  href: https://artifacts.apis.io/gitea/overlays/gitea-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gitea-rest-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/gitea/grpc/gitea-runner-v1-services.proto
  title: Gitea Actions Runner Service (gRPC)
  type: Protobuf
  url: grpc/gitea-runner-v1-services.proto
- group: other
  href: https://artifacts.apis.io/gitea/grpc/gitea-runner-v1-messages.proto
  title: Gitea Actions Runner Messages (gRPC)
  type: Protobuf
  url: grpc/gitea-runner-v1-messages.proto
- group: other
  href: https://artifacts.apis.io/gitea/grpc/gitea-ping-v1-services.proto
  title: Gitea Ping Service (gRPC)
  type: Protobuf
  url: grpc/gitea-ping-v1-services.proto
- group: design
  href: https://artifacts.apis.io/gitea/conformance/gitea-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gitea-conformance.yml
- group: design
  href: https://artifacts.apis.io/gitea/errors/gitea-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gitea-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gitea/lifecycle/gitea-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gitea-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gitea/conventions/gitea-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gitea-conventions.yml
- group: operate
  href: https://artifacts.apis.io/gitea/changelog/gitea-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gitea-changelog.yml
- group: build
  href: https://artifacts.apis.io/gitea/cli/gitea-cli.yml
  title: Tea CLI command surface
  type: CLI
  url: cli/gitea-cli.yml
- group: design
  href: https://artifacts.apis.io/gitea/data-model/gitea-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gitea-data-model.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/gitea/overview
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-bootstrap-repo-with-tracking-issue-workflow.yml
  title: Gitea Bootstrap Repository With Tracking Issue
  type: Arazzo
  url: arazzo/gitea-bootstrap-repo-with-tracking-issue-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-branch-pull-request-merge-workflow.yml
  title: Gitea Feature Branch To Merged Pull Request
  type: Arazzo
  url: arazzo/gitea-branch-pull-request-merge-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-comment-and-close-issue-workflow.yml
  title: Gitea Comment And Close Issue
  type: Arazzo
  url: arazzo/gitea-comment-and-close-issue-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-commit-file-and-open-pr-workflow.yml
  title: Gitea Commit File On New Branch And Open Pull Request
  type: Arazzo
  url: arazzo/gitea-commit-file-and-open-pr-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-create-branch-and-await-workflow.yml
  title: Gitea Create Branch And Await Availability
  type: Arazzo
  url: arazzo/gitea-create-branch-and-await-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-draft-then-publish-release-workflow.yml
  title: Gitea Draft Then Publish Release
  type: Arazzo
  url: arazzo/gitea-draft-then-publish-release-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-label-create-and-apply-workflow.yml
  title: Gitea Create Label And Apply To Issue
  type: Arazzo
  url: arazzo/gitea-label-create-and-apply-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-milestone-with-issue-workflow.yml
  title: Gitea Create Milestone With Tracked Issue
  type: Arazzo
  url: arazzo/gitea-milestone-with-issue-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-mirror-sync-workflow.yml
  title: Gitea Sync Mirror And Confirm Branch
  type: Arazzo
  url: arazzo/gitea-mirror-sync-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-open-and-triage-pull-request-workflow.yml
  title: Gitea Open And Triage Pull Request
  type: Arazzo
  url: arazzo/gitea-open-and-triage-pull-request-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-org-bootstrap-with-label-workflow.yml
  title: Gitea Bootstrap Organization With Shared Label
  type: Arazzo
  url: arazzo/gitea-org-bootstrap-with-label-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-org-repo-with-webhook-workflow.yml
  title: Gitea Provision Organization Repository With Webhook
  type: Arazzo
  url: arazzo/gitea-org-repo-with-webhook-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-org-with-webhook-workflow.yml
  title: Gitea Create Organization With Webhook
  type: Arazzo
  url: arazzo/gitea-org-with-webhook-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-release-and-verify-by-tag-workflow.yml
  title: Gitea Create Release And Verify By Tag
  type: Arazzo
  url: arazzo/gitea-release-and-verify-by-tag-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-release-with-asset-workflow.yml
  title: Gitea Publish Release With Asset
  type: Arazzo
  url: arazzo/gitea-release-with-asset-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-repo-with-labeled-issue-workflow.yml
  title: Gitea Create Repository With A Labeled Issue
  type: Arazzo
  url: arazzo/gitea-repo-with-labeled-issue-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-repo-with-webhook-workflow.yml
  title: Gitea Create Repository With Webhook
  type: Arazzo
  url: arazzo/gitea-repo-with-webhook-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-report-issue-to-existing-repo-workflow.yml
  title: Gitea Report Issue To Existing Repository
  type: Arazzo
  url: arazzo/gitea-report-issue-to-existing-repo-workflow.yml
- group: design
  href: https://artifacts.apis.io/gitea/arazzo/gitea-sprint-issue-setup-workflow.yml
  title: Gitea Sprint Issue Setup
  type: Arazzo
  url: arazzo/gitea-sprint-issue-setup-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://about.gitea.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gitea.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gitea.com/api/
- group: company
  title: ''
  type: Blog
  url: https://blog.gitea.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/go-gitea
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/go-gitea/gitea
- group: start
  title: ''
  type: Signup
  url: https://cloud.gitea.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://about.gitea.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/gitea/plans/gitea-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gitea-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gitea/rate-limits/gitea-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gitea-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gitea/finops/gitea-finops.yml
  title: ''
  type: FinOps
  url: finops/gitea-finops.yml
- group: operate
  title: ''
  type: Support
  url: https://forum.gitea.com/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://blog.gitea.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gitea.com/
- group: auth
  title: ''
  type: Compliance
  url: https://about.gitea.com/products/cloud
- group: build
  title: Gitea Go SDK
  type: SDKs
  url: https://gitea.com/gitea/go-sdk
- group: build
  title: gitea-js (TypeScript / JavaScript SDK)
  type: SDKs
  url: https://www.npmjs.com/package/gitea-js
- group: build
  title: py-gitea (Python SDK)
  type: SDKs
  url: https://pypi.org/project/py-gitea/
- group: build
  title: Tea CLI
  type: CLI
  url: https://gitea.com/gitea/tea
- group: build
  title: act_runner (Gitea Actions Runner)
  type: CLI
  url: https://gitea.com/gitea/runner
- group: build
  title: Terraform Provider for Gitea
  type: GitHubRepository
  url: https://github.com/go-gitea/terraform-provider-gitea
- group: build
  title: Helm Chart for Gitea
  type: GitHubRepository
  url: https://gitea.com/gitea/helm-gitea
- group: build
  title: Helm Chart for Gitea Actions
  type: GitHubRepository
  url: https://gitea.com/gitea/helm-actions
- group: other
  title: Awesome Gitea (curated list)
  type: Resources
  url: https://gitea.com/gitea/awesome-gitea
- group: other
  title: Gitea Discord Community
  type: Hub
  url: https://discord.gg/gitea
- group: operate
  title: Gitea Community Forum
  type: Forums
  url: https://forum.gitea.com/
- group: design
  href: https://artifacts.apis.io/gitea/rules/gitea-rules.yml
  title: ''
  type: SpectralRules
  url: rules/gitea-rules.yml
- group: design
  href: https://artifacts.apis.io/gitea/json-ld/gitea-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gitea-context.jsonld
- group: design
  href: https://artifacts.apis.io/gitea/vocabulary/gitea-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gitea-vocabulary.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/go-gitea/gitea/blob/76aabbff9f0644743b30882b5910d9e1d818ec2e/.spectral.yaml
- group: commercial
  href: https://artifacts.apis.io/gitea/terms/gitea-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gitea-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/gitea/data-license/gitea-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gitea-data-license.yml
coverage:
  checked: '2026-12-09'
  detail: Docs are served as a JavaScript application requiring rendering to access the OpenAPI spec.
  evidence:
  - status: 200
    url: https://gitea.com/swagger.v1.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-06'
description: Gitea is an open-source, self-hosted Git service and all-in-one DevOps platform written in Go and licensed under the MIT License. It provides Git hosting, code review, team collaboration, an integrated package registry across 24+ formats, issue tracking, project boards, and GitHub-Actions-compatible CI/CD via Gitea Actions. Gitea ships with a comprehensive Swagger 2.0 / OpenAPI-described REST API at /api/v1/ exposing roughly 300 operations across repositories, users, organizations, issues, packages, notifications, admin, and miscellaneous tags. The project is governed by CommitGo, Inc., which also offers Gitea Enterprise (self-managed, with SSO, audit logs and Kubernetes auto-scaling runners) and Gitea Cloud (single-tenant fully-managed hosting in multiple regions).
examples:
- key_count: 3
  name: Gitea Rest Api Admin User Create Example
  slug: gitea-rest-api-admin-user-create-example
- key_count: 2
  name: Gitea Rest Api Branches List Example
  slug: gitea-rest-api-branches-list-example
- key_count: 2
  name: Gitea Rest Api Commits List Example
  slug: gitea-rest-api-commits-list-example
- key_count: 6
  name: Gitea Rest Api Hook Example
  slug: gitea-rest-api-hook-example
- key_count: 3
  name: Gitea Rest Api Issue Create Example
  slug: gitea-rest-api-issue-create-example
- key_count: 12
  name: Gitea Rest Api Issue Example
  slug: gitea-rest-api-issue-example
- key_count: 2
  name: Gitea Rest Api Issues List Example
  slug: gitea-rest-api-issues-list-example
- key_count: 2
  name: Gitea Rest Api Notifications List Example
  slug: gitea-rest-api-notifications-list-example
- key_count: 3
  name: Gitea Rest Api Org Create Example
  slug: gitea-rest-api-org-create-example
- key_count: 2
  name: Gitea Rest Api Org Repos List Example
  slug: gitea-rest-api-org-repos-list-example
- key_count: 7
  name: Gitea Rest Api Package Example
  slug: gitea-rest-api-package-example
- key_count: 2
  name: Gitea Rest Api Packages List Owner Example
  slug: gitea-rest-api-packages-list-owner-example
- key_count: 3
  name: Gitea Rest Api Pull Create Example
  slug: gitea-rest-api-pull-create-example
- key_count: 12
  name: Gitea Rest Api Pullrequest Example
  slug: gitea-rest-api-pullrequest-example
- key_count: 2
  name: Gitea Rest Api Pulls List Example
  slug: gitea-rest-api-pulls-list-example
- key_count: 3
  name: Gitea Rest Api Release Create Example
  slug: gitea-rest-api-release-create-example
- key_count: 9
  name: Gitea Rest Api Release Example
  slug: gitea-rest-api-release-example
- key_count: 2
  name: Gitea Rest Api Repo Get Example
  slug: gitea-rest-api-repo-get-example
- key_count: 3
  name: Gitea Rest Api Repo Update Example
  slug: gitea-rest-api-repo-update-example
- key_count: 18
  name: Gitea Rest Api Repository Example
  slug: gitea-rest-api-repository-example
- key_count: 2
  name: Gitea Rest Api User Get Example
  slug: gitea-rest-api-user-get-example
- key_count: 3
  name: Gitea Rest Api User Repo Create Example
  slug: gitea-rest-api-user-repo-create-example
- key_count: 3
  name: Gitea Rest Api Webhook Create Example
  slug: gitea-rest-api-webhook-create-example
features:
- description: Self-hosted Git remote with HTTPS and SSH transport, granular repository visibility (public, private, internal), and full repository CRUD over the REST API.
  name: Git Repository Hosting
- description: Branch-based pull requests with reviewers, required approvals, status checks, draft state, conflict detection, and inline review comments.
  name: Pull Requests And Code Review
- description: Built-in issue tracker with labels, milestones, assignees, dependencies, and Kanban-style project boards at repo and org scope.
  name: Issue Tracking And Projects
- description: Native, GitHub-Actions-compatible workflow engine driven by the act_runner agent. Supports matrix builds, secrets, and autoscaling runners on Kubernetes (Enterprise).
  name: Gitea Actions CI/CD
- description: Multi-format package registry covering 24 ecosystems including Container (OCI), Maven, npm, NuGet, PyPI, Helm, Cargo, Terraform, and Generic uploads.
  name: Package Registry
- description: Outgoing webhooks for repository, issue, pull request, release, and package events with optional secret signing.
  name: Webhooks And Events
- description: Approximately 300 endpoints under /api/v1/ described by a Swagger 2.0 specification with multiple authentication schemes.
  name: Comprehensive REST API
- description: Supports BasicAuth, personal access tokens, OAuth2 with PKCE, OpenID Connect, LDAP, SMTP, PAM, SAML SSO (Enterprise), and two-factor authentication.
  name: Authentication And SSO
- description: Pluggable storage backend supporting SQLite, MySQL, PostgreSQL, TiDB, and MS SQL.
  name: Multi-Database Storage
- description: Pull and push mirrors plus one-shot migration import from GitHub, GitLab, Bitbucket, Gitea, and other sources.
  name: Mirroring And Migration
finops:
- has_sources: true
  method: derived
  name: Gitea Finops
  primary_unit: user/month
  service_category: ''
  slug: gitea-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gitea.png
integrations:
- description: GitHub-compatible workflow ecosystem; most public Actions run unmodified on Gitea Actions runners.
  name: Gitea Actions / GitHub Actions Marketplace
- description: First-class integration with Drone for repository-driven continuous delivery pipelines.
  name: Drone CI
- description: Webhooks and credentials make Gitea a drop-in source for Jenkins multibranch pipelines.
  name: Jenkins
- description: Official Terraform provider (terraform-provider-gitea) and a Terraform module package registry endpoint.
  name: Terraform
- description: Helm charts and operator-friendly deployment, plus Gitea Enterprise Kubernetes auto-scaling runners.
  name: Kubernetes
- description: GitOps controllers can use a Gitea repository as the source of truth for cluster state.
  name: Argo CD / Flux
- description: Outbound webhook templates for Discord, Slack, and Microsoft Teams notifications.
  name: Discord And Slack
- description: Official command-line client for browsing and managing repositories, issues, pull requests, and releases.
  name: Tea CLI
json_schemas:
- name: Branch
  property_count: 9
  slug: gitea-rest-api-branch
- name: Comment
  property_count: 11
  slug: gitea-rest-api-comment
- name: Commit contains information generated from a Git commit.
  property_count: 10
  slug: gitea-rest-api-commit
- name: Hook
  property_count: 10
  slug: gitea-rest-api-hook
- name: Issue
  property_count: 27
  slug: gitea-rest-api-issue
- name: Label
  property_count: 7
  slug: gitea-rest-api-label
- name: Milestone
  property_count: 10
  slug: gitea-rest-api-milestone
- name: NotificationThread
  property_count: 7
  slug: gitea-rest-api-notificationthread
- name: Organization
  property_count: 11
  slug: gitea-rest-api-organization
- name: Package
  property_count: 9
  slug: gitea-rest-api-package
- name: PullRequest
  property_count: 38
  slug: gitea-rest-api-pullrequest
- name: Release
  property_count: 16
  slug: gitea-rest-api-release
- name: Repository
  property_count: 67
  slug: gitea-rest-api-repository
- name: Tag
  property_count: 6
  slug: gitea-rest-api-tag
- name: Team
  property_count: 9
  slug: gitea-rest-api-team
- name: User
  property_count: 22
  slug: gitea-rest-api-user
json_structures:
- name: Gitea Rest Api Branch Structure
  property_count: 9
  slug: gitea-rest-api-branch-structure
- name: Gitea Rest Api Comment Structure
  property_count: 11
  slug: gitea-rest-api-comment-structure
- name: Gitea Rest Api Commit Structure
  property_count: 10
  slug: gitea-rest-api-commit-structure
- name: Gitea Rest Api Hook Structure
  property_count: 10
  slug: gitea-rest-api-hook-structure
- name: Gitea Rest Api Issue Structure
  property_count: 27
  slug: gitea-rest-api-issue-structure
- name: Gitea Rest Api Label Structure
  property_count: 7
  slug: gitea-rest-api-label-structure
- name: Gitea Rest Api Milestone Structure
  property_count: 10
  slug: gitea-rest-api-milestone-structure
- name: Gitea Rest Api Notificationthread Structure
  property_count: 7
  slug: gitea-rest-api-notificationthread-structure
- name: Gitea Rest Api Organization Structure
  property_count: 11
  slug: gitea-rest-api-organization-structure
- name: Gitea Rest Api Package Structure
  property_count: 9
  slug: gitea-rest-api-package-structure
- name: Gitea Rest Api Pullrequest Structure
  property_count: 38
  slug: gitea-rest-api-pullrequest-structure
- name: Gitea Rest Api Release Structure
  property_count: 16
  slug: gitea-rest-api-release-structure
- name: Gitea Rest Api Repository Structure
  property_count: 67
  slug: gitea-rest-api-repository-structure
- name: Gitea Rest Api Tag Structure
  property_count: 6
  slug: gitea-rest-api-tag-structure
- name: Gitea Rest Api Team Structure
  property_count: 9
  slug: gitea-rest-api-team-structure
- name: Gitea Rest Api User Structure
  property_count: 22
  slug: gitea-rest-api-user-structure
jsonld:
- class_count: 0
  name: Gitea Context
  property_count: 14
  slug: gitea-context
layout: provider
mcp_servers:
- description: Remote MCP server at gitea.com; 23 tools listed.
  name: Gitea MCP Server
  slug: gitea-mcp
modified: '2026-06-20'
name: Gitea
nav: Providers
network: true
overview: 'Gitea publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Admin API, Issue API, Miscellaneous API, and 10 more. Tagged areas include Gitea, Version Control, DevOps, CI/CD, and Code Hosting.


  The Gitea catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Gitea''s developer surface includes getting-started guide, authentication, changelog, CLI, documentation, API reference, engineering blog, and 89 more developer resources.'
plans:
- name: Gitea Plans Pricing
  plan_count: 2
  slug: gitea-plans-pricing
- name: Gitea Price Estimates
  plan_count: 0
  slug: gitea-price-estimates
random_paper: 2
rate_limits:
- limit_count: 5
  name: Gitea Rate Limits
  slug: gitea-rate-limits
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: Gitea — gitea rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: gitea-gitea-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Gitea — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: gitea-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Gitea API Rules
  rule_count: 16
  severity_counts:
    error: 4
    hint: 3
    info: 0
    warn: 9
  slug: gitea-rules
scopes:
- name: Gitea Scopes
  scope_count: 23
  slug: gitea-scopes
  summary_line: 23 scopes
score:
  band: exemplar
  composite: 70.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.18
      facet: regulatory
      mean: 15.1
      score: 36.3
      weight: 0.15
    - against: base
      contribution: 3.8
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 61.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.46
  coverage:
    artifact_dirs: 48
    catalog_earned: 72.5
    catalog_earned_first_party: 8.0
    catalog_gap: 42.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 24.2
    contract_quality: 70.9
    developer_ergonomics: 86.5
    discoverability: 64.3
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 100.0
  previous_composite: 70.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 66.7
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/gitea/gitea-2026-06-20T181832.png
security:
- kind: authentication
  name: Gitea Authentication
  slug: gitea-authentication
  summary_line: apiKey/http · 7 schemes
- kind: domain-security
  name: Gitea Domain Security
  slug: gitea-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Gitea Vulnerability Disclosure
  slug: gitea-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Gitea Trust Center
  slug: gitea-trust-center
  summary_line: trust center published
slug: gitea
solutions:
- description: Free, MIT-licensed self-hosted edition with the complete feature set and unlimited users.
  name: Gitea (Open Source)
- description: Commercial self-hosted edition adding SAML SSO, audit logs, Kubernetes auto-scaling runners, priority SLA support, and installation/upgrade assistance.
  name: Gitea Enterprise
- description: Single-tenant fully-managed Gitea hosted by CommitGo with choice of regions (including a Frankfurt EU region), 24x7 availability, and SOC 2 Type 2 certification.
  name: Gitea Cloud
- description: Stand-alone runner agent for executing Gitea Actions workflows on customer infrastructure.
  name: Gitea Actions Runner (act_runner)
tags:
- Gitea
- Version Control
- DevOps
- CI/CD
- Code Hosting
- Open Source
- Self-Hosted
- Package Registry
- Issue Tracking
- Pull Requests
use_cases:
- description: Run a private Git server inside a corporate or air-gapped network, retaining full data ownership.
  name: Self-Hosted Source Control
- description: Combine Git, Actions, packages, and projects to build an internal developer platform without stitching together multiple SaaS vendors.
  name: Internal Developer Platform
- description: Reuse existing GitHub Actions workflows on a self-hosted or cloud runner without depending on github.com.
  name: GitHub Actions Compatible CI/CD
- description: Use Gitea as a single artifact registry for OCI containers, language packages, and generic binaries.
  name: Multi-Format Artifact Registry
- description: Single-tenant Gitea Cloud regions provide data-residency options for regulated industries and EU customers.
  name: Regulated And Sovereign Hosting
website: https://about.gitea.com/
---
