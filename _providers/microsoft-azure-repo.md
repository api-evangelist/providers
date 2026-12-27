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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: false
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
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Azure Repos Agentic Access
  operation_count: 24
  slug: microsoft-azure-repo-agentic-access
  summary_line: 24 operations · 10 acting
api_count: 1
apis:
- baseURL: https://dev.azure.com/{organization}/{project}/_apis/git
  baseurl_source: declared
  description: Operations for accessing commit details and commit history within a repository, including diffs and changes.
  name: Azure Repos Commits API
  phrasing_intents:
  - id: commits_list
    intent: List commits in a Git repo
    question: Who committed what in my Azure Repos repo last month?
  - id: commits_get
    intent: Get a Git commit by SHA
    question: What did a specific commit in my repo actually change?
  phrasing_ops: 2
  slug: microsoft-azure-repo-commits-api
- baseURL: https://dev.azure.com/{organization}/{project}/_apis/git
  baseurl_source: declared
  description: Operations for retrieving files, folders, and submodules from a repository. Files are blobs, folders are trees.
  name: Azure Repos Items API
  phrasing_intents:
  - id: items_list
    intent: List files and folders in a Git repo
    question: How do I list the files and folders in an Azure Repos Git repository?
  phrasing_ops: 1
  slug: microsoft-azure-repo-items-api
- baseURL: https://dev.azure.com/{organization}/{project}/_apis/git
  baseurl_source: declared
  description: Operations for managing reviewers on pull requests, including adding, removing, and updating reviewer votes.
  name: Azure Repos Pull Request Reviewers API
  phrasing_intents:
  - id: pullRequestReviewers_list
    intent: List reviewers on a pull request
    question: Who is reviewing a particular pull request?
  - id: pullRequestReviewers_createOrUpdate
    intent: Add or update a reviewer on a pull request
    question: How do I add someone as a reviewer on a pull request?
  - id: pullRequestReviewers_delete
    intent: Remove a reviewer from a pull request
    question: How do I take a reviewer off a pull request?
  phrasing_ops: 3
  slug: microsoft-azure-repo-pull-request-reviewers-api
- baseURL: https://dev.azure.com/{organization}/{project}/_apis/git
  baseurl_source: declared
  description: Operations for managing comment threads on pull requests, including creating threads and replying to comments.
  name: Azure Repos Pull Request Threads API
  phrasing_intents:
  - id: pullRequestThreads_list
    intent: List comment threads on a pull request
    question: What comments have been left on a pull request?
  - id: pullRequestThreads_create
    intent: Start a comment thread on a pull request
    question: How do I start a new comment thread on a pull request?
  phrasing_ops: 2
  slug: microsoft-azure-repo-pull-request-threads-api
- baseURL: https://dev.azure.com/{organization}/{project}/_apis/git
  baseurl_source: declared
  description: Operations for creating, retrieving, updating, and completing pull requests. Includes managing reviewers, labels, and merge options.
  name: Azure Repos Pull Requests API
  phrasing_intents:
  - id: pullRequests_list
    intent: List pull requests in a repository
    question: Which pull requests are open in my Azure Repos repository?
  - id: pullRequests_create
    intent: Create a pull request
    question: How do I open a pull request from a feature branch to main?
  - id: pullRequests_get
    intent: Get a pull request
    question: What reviewers have looked at a specific pull request?
  - id: pullRequests_update
    intent: Update a pull request
    question: How do I abandon a pull request I no longer need?
  - id: pullRequestCommits_list
    intent: List commits in a pull request
    question: Which commits are included in a pull request?
  phrasing_ops: 5
  slug: microsoft-azure-repo-pull-requests-api
- baseURL: https://dev.azure.com/{organization}/{project}/_apis/git
  baseurl_source: declared
  description: Operations for listing and creating pushes, which represent one or more commits pushed to a repository branch.
  name: Azure Repos Pushes API
  phrasing_intents:
  - id: pushes_list
    intent: List pushes to a repository
    question: Who pushed to a branch and when?
  - id: pushes_create
    intent: Push commits and ref updates to a repository
    question: How do I push new commits to a branch?
  - id: pushes_get
    intent: Get a push by ID
    question: What commits were in a particular push?
  phrasing_ops: 3
  slug: microsoft-azure-repo-pushes-api
- baseURL: https://dev.azure.com/{organization}/{project}/_apis/git
  baseurl_source: declared
  description: Operations for managing branches and tags (refs) including listing, creating, updating, and deleting refs.
  name: Azure Repos Refs API
  phrasing_intents:
  - id: refs_list
    intent: List branches and tags in a repo
    question: Which branches and tags exist in my Azure Repos repository?
  - id: refs_update
    intent: Create, update or delete branches and tags
    question: How do I create a new branch in an Azure Repos git repo?
  phrasing_ops: 2
  slug: microsoft-azure-repo-refs-api
- baseURL: https://dev.azure.com/{organization}/{project}/_apis/git
  baseurl_source: declared
  description: Operations for managing Git repositories including creating, listing, updating, and deleting repositories within a project.
  name: Azure Repos Repositories API
  phrasing_intents:
  - id: repositories_list
    intent: List Git repositories in a project
    question: Which Git repositories exist in my Azure DevOps project?
  - id: repositories_create
    intent: Create a Git repository
    question: How do I create a new Git repository in a project?
  - id: repositories_get
    intent: Get a Git repository
    question: What is the default branch and clone URL of a repository?
  - id: repositories_update
    intent: Rename a repository or change its default branch
    question: Can I rename an existing repository?
  - id: repositories_delete
    intent: Delete a Git repository
    question: Is deleting a repository reversible?
  phrasing_ops: 5
  slug: microsoft-azure-repo-repositories-api
- baseURL: https://dev.azure.com/{organization}/{project}/_apis/git
  baseurl_source: declared
  description: Operations for retrieving branch statistics such as commit counts ahead and behind relative to the default branch.
  name: Azure Repos Stats API
  phrasing_intents:
  - id: stats_list
    intent: Get branch commit statistics
    question: How many commits are ahead or behind each branch compared to the default branch?
  phrasing_ops: 1
  slug: microsoft-azure-repo-stats-api
artifact_total: 42
collections:
- collection_type: open
  name: Azure Repos Git API
  slug: open-azure-repo-git-api
- collection_type: open
  name: Azure Repos Git Commits API
  slug: open-microsoft-azure-repo-commits-api
- collection_type: open
  name: Azure Repos Git Commits Items API
  slug: open-microsoft-azure-repo-items-api
- collection_type: open
  name: Azure Repos Git Commits Pull Request Threads API
  slug: open-microsoft-azure-repo-pull-request-threads-api
- collection_type: open
  name: Azure Repos Git Commits Pull Requests API
  slug: open-microsoft-azure-repo-pull-requests-api
- collection_type: open
  name: Azure Repos Git Commits Pushes API
  slug: open-microsoft-azure-repo-pushes-api
- collection_type: open
  name: Azure Repos Git Commits Refs API
  slug: open-microsoft-azure-repo-refs-api
- collection_type: open
  name: Azure Repos Git Commits Repositories API
  slug: open-microsoft-azure-repo-repositories-api
- collection_type: open
  name: Azure Repos Git Commits Stats API
  slug: open-microsoft-azure-repo-stats-api
common:
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-repo/well-known/microsoft-azure-repo-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-repo-www-security.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/community
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-repo/rate-limits/microsoft-azure-repo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-repo-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-repo/rules/microsoft-azure-repo-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-repo-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-repo/json-ld/microsoft-azure-repo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-repo-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-repo/vocabulary/microsoft-azure-repo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-repo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-repo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-repo/data-model/microsoft-azure-repo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-repo-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-repo/cli/microsoft-azure-repo-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-repo-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-repo/conventions/microsoft-azure-repo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-repo-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-repo/errors/microsoft-azure-repo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-repo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-repo/conformance/microsoft-azure-repo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-repo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-repo/llms/microsoft-azure-repo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-repo-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-azure-repo/mcp/microsoft-azure-repo-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-azure-repo-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-repo/mcp/microsoft-azure-repo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-azure-repo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-repo/well-known/microsoft-azure-repo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-repo-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-repo/hosts/microsoft-azure-repo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-repo-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-repo/vendors/microsoft-azure-repo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-repo-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-repo/packages/microsoft-azure-repo-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-repo-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-repo/plans/microsoft-azure-repo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-repo-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-repo/finops/microsoft-azure-repo-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-repo-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-repo/capabilities/microsoft-azure-repo-capability-edges.yml
  title: Azure Repos Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-repo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-repo/agentic-access/microsoft-azure-repo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-repo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-repo/security/microsoft-azure-repo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-repo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-repo/security/microsoft-azure-repo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-repo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-repo/authentication/microsoft-azure-repo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-repo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-repo/scopes/microsoft-azure-repo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-repo-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://learn.microsoft.com/en-us/azure/devops/repos/?view=azure-devops
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.microsoft.com/en-us/azure/devops/repos/get-started/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/devops/repos/git/?view=azure-devops
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/azure/devops/integrate/get-started/authentication/authentication-guidance?view=azure-devops
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/devops/azure-devops-services/
- group: operate
  title: ''
  type: RateLimits
  url: https://learn.microsoft.com/en-us/azure/devops/integrate/concepts/rate-limits
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dev.azure.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/azure/devops/release-notes/features-timeline-released
- group: company
  title: ''
  type: Blog
  url: https://devblogs.microsoft.com/devops/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/devops/
- group: start
  title: ''
  type: Console
  url: https://dev.azure.com
- group: start
  title: ''
  type: Signup
  url: https://learn.microsoft.com/en-us/azure/devops/repos/get-started/sign-up-invite-teammates?view=azure-devops
- group: agent
  title: ''
  type: MCPServerURL
  url: https://mcp.dev.azure.com/{organization}
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/microsoft/azure-devops-mcp
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/services/devops/repos/
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/azure/devops/integrate/concepts/dotnet-client-libraries?view=azure-devops
- group: operate
  title: ''
  type: Community
  url: https://developercommunity.visualstudio.com/AzureDevOps
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/azure-devops
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@AzureDevOps
created: '2024-01-01'
description: Azure Repos is a set of version control tools that you can use to manage your code. Whether your software project is large or small, using version control as soon as possible is a good idea.
finops:
- has_sources: true
  method: derived
  name: Azure Repos Finops
  primary_unit: user
  service_category: ''
  slug: microsoft-azure-repo-finops
  template: false
image: https://docs.microsoft.com/en-us/azure/devops/repos/media/index/repos.svg
json_schemas:
- name: GitBranchStats
  property_count: 5
  slug: microsoft-azure-repo-git-branch-stats
- name: GitCommitRef
  property_count: 13
  slug: microsoft-azure-repo-git-commit-ref
- name: GitItem
  property_count: 9
  slug: microsoft-azure-repo-git-item
- name: GitPullRequestCommentThread
  property_count: 7
  slug: microsoft-azure-repo-git-pull-request-comment-thread
- name: GitPullRequestCompletionOptions
  property_count: 8
  slug: microsoft-azure-repo-git-pull-request-completion-options
- name: GitPullRequest
  property_count: 32
  slug: microsoft-azure-repo-git-pull-request
- name: GitPush
  property_count: 7
  slug: microsoft-azure-repo-git-push
- name: GitRef
  property_count: 8
  slug: microsoft-azure-repo-git-ref
- name: GitRefUpdateResult
  property_count: 6
  slug: microsoft-azure-repo-git-ref-update-result
- name: GitRepository
  property_count: 14
  slug: microsoft-azure-repo-git-repository
- name: IdentityRefWithVote
  property_count: 13
  slug: microsoft-azure-repo-identity-ref-with-vote
jsonld:
- class_count: 19
  name: Microsoft Azure Repo Context
  property_count: 111
  slug: microsoft-azure-repo-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.dev.azure.com requiring OAuth; 11 tools listed.
  name: Azure DevOps MCP Server
  slug: azure-devops-mcp-server
modified: '2026-05-19'
name: Azure Repos
nav: Providers
network: true
overview: 'Azure Repos publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Commits API, Items API, Pull Request Reviewers API, and 6 more. Tagged areas include Developer Tools, DevOps, Version Control, Repositories, and TFVC.


  The Azure Repos catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Repos'' developer surface includes CLI, authentication, developer portal, getting-started guide, documentation, pricing, changelog, and 42 more developer resources.'
plans:
- name: Azure Repos Plans Pricing
  plan_count: 8
  slug: microsoft-azure-repo-plans-pricing
- name: Azure Repos Price Estimates
  plan_count: 0
  slug: microsoft-azure-repo-price-estimates
random_paper: 21
rate_limits:
- limit_count: 3
  name: Azure Repos Rate Limits
  slug: microsoft-azure-repo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Azure Repos API Rules
  rule_count: 74
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 6
  slug: microsoft-azure-repo-rules
scopes:
- name: Azure Repos Scopes
  scope_count: 3
  slug: microsoft-azure-repo-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 65.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.76
  coverage:
    artifact_dirs: 37
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 77.6
    developer_ergonomics: 80.8
    discoverability: 70.0
    operational_transparency: 50.0
  previous_composite: 70.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-azure-repo/microsoft-azure-repo-2026-06-20T185433.png
security:
- kind: authentication
  name: Azure Repos Authentication
  slug: microsoft-azure-repo-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Azure Repos Domain Security
  slug: microsoft-azure-repo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Repos Vulnerability Disclosure
  slug: microsoft-azure-repo-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: open-pull-request
  slug: microsoft-azure-repo-open-pull-request
  url: https://artifacts.apis.io/microsoft-azure-repo/skills/microsoft-azure-repo-open-pull-request.md
slug: microsoft-azure-repo
tags:
- Developer Tools
- DevOps
- Version Control
- Repositories
- TFVC
website: https://azure.microsoft.com/en-us/services/devops/repos/
---
