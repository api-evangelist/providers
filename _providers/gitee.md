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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Gitee Agentic Access
  operation_count: 41
  slug: gitee-agentic-access
  summary_line: 41 operations · 14 acting
api_count: 1
apis:
- baseURL: https://gitee.com/api/v5
  baseurl_source: declared
  description: Gitee Enterprise Edition - enterprises, members, weekly reports.
  name: Gitee Enterprises API
  phrasing_intents:
  - id: listUserEnterprises
    intent: List enterprises a user belongs to
    question: Which Gitee enterprises does the authenticated user belong to?
  - id: getEnterprise
    intent: Get an enterprise
    question: How do I look up one enterprise by its path?
  - id: listEnterpriseMembers
    intent: List members of an enterprise
    question: Who are the members of an enterprise?
  - id: addEnterpriseMember
    intent: Add or invite a member to an enterprise
    question: How do I invite a user to join an enterprise?
  phrasing_ops: 4
  slug: gitee-enterprises-api
- baseURL: https://gitee.com/api/v5
  baseurl_source: declared
  description: Code snippets (gists) and their comments.
  name: Gitee Gists API
  phrasing_intents:
  - id: listGists
    intent: List my gists
    question: Which code snippets have I shared on Gitee?
  - id: createGist
    intent: Create a gist
    question: How do I save a code snippet as a gist?
  - id: getGist
    intent: Get a gist
    question: How do I view one gist's code?
  - id: deleteGist
    intent: Delete a gist
    question: How do I delete a gist I no longer need?
  phrasing_ops: 4
  slug: gitee-gists-api
- baseURL: https://gitee.com/api/v5
  baseurl_source: declared
  description: Issue tracking - issues, comments, labels, milestones.
  name: Gitee Issues API
  phrasing_intents:
  - id: listRepoIssues
    intent: List a repository's issues
    question: What issues are open in a repository?
  - id: createIssue
    intent: Open an issue in a repository
    question: How do I open a bug report in a repo?
  - id: updateIssue
    intent: Close or edit an issue
    question: How do I close an issue I opened?
  - id: listIssueComments
    intent: List comments on an issue
    question: What comments have been left on an issue?
  - id: createIssueComment
    intent: Comment on an issue
    question: How do I comment on an issue?
  - id: listRepoLabels
    intent: List a repository's labels
    question: What labels are used in a repository?
  - id: listMilestones
    intent: List a repository's milestones
    question: What milestones are set for a repository?
  phrasing_ops: 7
  slug: gitee-issues-api
- baseURL: https://gitee.com/api/v5
  baseurl_source: declared
  description: Organizations and their members.
  name: Gitee Organizations API
  phrasing_intents:
  - id: listUserOrgs
    intent: List organizations a user belongs to
    question: Which organizations does the signed-in user belong to?
  - id: getOrg
    intent: Get an organization
    question: How do I look up an organization's details by its path?
  - id: listOrgMembers
    intent: List members of an organization
    question: Who are the members of a given organization?
  phrasing_ops: 3
  slug: gitee-organizations-api
- baseURL: https://gitee.com/api/v5
  baseurl_source: declared
  description: Pull requests - create, review, merge, and inspect changes.
  name: Gitee Pull Requests API
  phrasing_intents:
  - id: listPullRequests
    intent: List a repository's pull requests
    question: Which pull requests are open in my repository?
  - id: createPullRequest
    intent: Open a pull request
    question: How do I open a pull request from a feature branch to main?
  - id: getPullRequest
    intent: Get a pull request
    question: What is the status of a specific pull request?
  - id: isPullRequestMerged
    intent: Check whether a pull request was merged
    question: Has a particular pull request been merged into the target branch?
  - id: mergePullRequest
    intent: Merge a pull request
    question: How do I merge a pull request into the target branch?
  - id: listPullRequestFiles
    intent: List files changed in a pull request
    question: Which files were changed in a pull request?
  phrasing_ops: 6
  slug: gitee-pull-requests-api
- baseURL: https://gitee.com/api/v5
  baseurl_source: declared
  description: Repositories and their contents - branches, tags, commits, contents, forks.
  name: Gitee Repositories API
  phrasing_intents:
  - id: listUserRepos
    intent: List my repositories
    question: Which repositories do I own or have access to?
  - id: createUserRepo
    intent: Create a repository
    question: How do I create a new repository for myself?
  - id: getRepo
    intent: Get a repository
    question: What are the settings of a specific repository?
  - id: updateRepo
    intent: Update a repository's settings
    question: How do I rename a repository or change its privacy?
  - id: listBranches
    intent: List a repository's branches
    question: Which branches exist in a repository?
  - id: createBranch
    intent: Create a branch
    question: How do I create a new branch in a repository?
  - id: listTags
    intent: List a repository's tags
    question: What tags exist in a repository?
  - id: listCommits
    intent: List a repository's commits
    question: Who committed what and when in a repository?
  phrasing_ops: 8
  slug: gitee-repositories-api
- baseURL: https://gitee.com/api/v5
  baseurl_source: declared
  description: Search across repositories, issues, and users.
  name: Gitee Search API
  phrasing_intents:
  - id: searchRepositories
    intent: Search repositories
    question: How do I find public repositories on Gitee with a certain keyword?
  - id: searchIssues
    intent: Search issues across repositories
    question: How do I find issues across all my repos with a keyword?
  - id: searchUsers
    intent: Search users
    question: How do I find a developer's profile on Gitee by name?
  phrasing_ops: 3
  slug: gitee-search-api
- baseURL: https://gitee.com/api/v5
  baseurl_source: declared
  description: The authenticated user, keys, followers, and following.
  name: Gitee Users API
  phrasing_intents:
  - id: getAuthenticatedUser
    intent: Get my own user profile
    question: How do I see my own profile on Gitee?
  - id: listUserKeys
    intent: List my SSH public keys
    question: Which SSH public keys are registered on my account?
  - id: createUserKey
    intent: Add an SSH public key to my account
    question: How do I add a new SSH public key so I can clone repositories over SSH?
  phrasing_ops: 3
  slug: gitee-users-api
- baseURL: https://gitee.com/api/v5
  baseurl_source: declared
  description: Repository WebHooks (outbound HTTP event callbacks).
  name: Gitee Webhooks API
  phrasing_intents:
  - id: listRepoHooks
    intent: List a repository's webhooks
    question: Which webhooks are configured on my repository?
  - id: createRepoHook
    intent: Create a repository webhook
    question: How do I get Gitee notifications sent to my own endpoint?
  - id: testRepoHook
    intent: Send a test delivery to a webhook
    question: Can I check that my webhook endpoint is receiving events?
  phrasing_ops: 3
  slug: gitee-webhooks-api
artifact_total: 44
collections:
- collection_type: open
  name: Gitee Open API v5 (core subset) Enterprises API
  slug: open-gitee-enterprises-api
- collection_type: open
  name: Gitee Open API v5 (core subset) Enterprises Gists API
  slug: open-gitee-gists-api
- collection_type: open
  name: Gitee Open API v5 (core subset) Enterprises Issues API
  slug: open-gitee-issues-api
- collection_type: open
  name: Gitee Open API v5 (core subset) Enterprises Organizations API
  slug: open-gitee-organizations-api
- collection_type: open
  name: Gitee Open API v5 (core subset) Enterprises Pull Requests API
  slug: open-gitee-pull-requests-api
- collection_type: open
  name: Gitee Open API v5 (core subset) Enterprises Repositories API
  slug: open-gitee-repositories-api
- collection_type: open
  name: Gitee Open API v5 (core subset) Enterprises Search API
  slug: open-gitee-search-api
- collection_type: open
  name: Gitee Open API v5 (core subset) Enterprises Users API
  slug: open-gitee-users-api
- collection_type: open
  name: Gitee Open API v5 (core subset) Enterprises Webhooks API
  slug: open-gitee-webhooks-api
- collection_type: open
  name: Gitee Open API v5 (core subset)
  slug: open-gitee
common:
- group: agent
  href: https://artifacts.apis.io/gitee/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/gitee/mcp/gitee-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gitee-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/gitee/vendors/gitee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gitee-vendors.yml
- group: design
  href: https://artifacts.apis.io/gitee/rules/gitee-rules.yml
  title: ''
  type: Spectral
  url: rules/gitee-rules.yml
- group: design
  href: https://artifacts.apis.io/gitee/json-ld/gitee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gitee-context.jsonld
- group: design
  href: https://artifacts.apis.io/gitee/vocabulary/gitee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gitee-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gitee/data-model/gitee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gitee-data-model.yml
- group: design
  href: https://artifacts.apis.io/gitee/errors/gitee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gitee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gitee/conformance/gitee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gitee-conformance.yml
- group: other
  href: https://artifacts.apis.io/gitee/overlays/gitee-enterprises-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gitee-enterprises-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gitee/llms/gitee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gitee-llms.txt
- group: agent
  href: https://artifacts.apis.io/gitee/mcp/gitee-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gitee-mcp.yml
- group: other
  href: https://artifacts.apis.io/gitee/hosts/gitee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gitee-hosts.yml
- group: build
  href: https://artifacts.apis.io/gitee/integrations/gitee-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gitee-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/gitee/packages/gitee-packages.yml
  title: ''
  type: SDKs
  url: packages/gitee-packages.yml
- group: build
  href: https://artifacts.apis.io/gitee/packages/gitee-packages.yml
  title: ''
  type: Packages
  url: packages/gitee-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gitee.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.gitee.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.gitee.com/enterprise/quickstart/%E4%B8%AA%E4%BA%BA%E8%B4%A6%E5%8F%B7%E5%8D%87%E7%BA%A7%E4%B8%BA%E4%BC%81%E4%B8%9A%E8%B4%A6%E6%88%B7
- group: auth
  href: https://artifacts.apis.io/gitee/scopes/gitee-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gitee-scopes.yml
- group: company
  title: ''
  type: Blog
  url: https://gitee.com/blog/
- group: other
  href: https://artifacts.apis.io/gitee/capabilities/gitee-capability-edges.yml
  title: Gitee Business Capability Map
  type: CapabilityMap
  url: capabilities/gitee-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gitee/agentic-access/gitee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gitee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gitee/security/gitee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gitee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gitee/authentication/gitee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gitee-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://gitee.com
- group: docs
  title: ''
  type: Documentation
  url: https://gitee.com/api/v5/swagger
- group: start
  title: ''
  type: SignUp
  url: https://gitee.com/signup
- group: auth
  title: ''
  type: OAuth
  url: https://gitee.com/api/v5/oauth_doc
- group: commercial
  href: https://artifacts.apis.io/gitee/plans/gitee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gitee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gitee/rate-limits/gitee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gitee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gitee/finops/gitee-finops.yml
  title: ''
  type: FinOps
  url: finops/gitee-finops.yml
coverage:
  checked: '2026-12-09'
  detail: OpenAPI endpoint redirects (302) and no spec is published; docs lack machine-readable spec.
  evidence:
  - status: 302
    url: https://api.gitee.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-12'
description: Gitee (码云) is a major China-based Git hosting and DevOps platform operated by OSChina / Shenzhen Oschina (开源中国). It provides code hosting, pull requests, issue tracking, gists, organizations, and enterprise DevOps workflows for millions of developers and repositories. Gitee exposes a documented REST API v5 at https://gitee.com/api/v5 (live Swagger at https://gitee.com/api/v5/swagger) covering repositories, issues, pull requests, users, organizations, gists, enterprises, webhooks, and search. Requests authenticate with a personal access token (access_token query parameter or Authorization header) or via OAuth2. Gitee offers a free personal tier plus paid Enterprise editions.
finops:
- has_sources: true
  method: generated
  name: Gitee Finops
  primary_unit: ''
  service_category: Developer Tools and DevOps
  slug: gitee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gitee.png
json_schemas:
- name: Branch
  property_count: 3
  slug: gitee-branch
- name: Gist
  property_count: 6
  slug: gitee-gist
- name: Issue
  property_count: 7
  slug: gitee-issue
- name: Organization
  property_count: 4
  slug: gitee-organization
- name: PullRequest
  property_count: 9
  slug: gitee-pull-request
- name: RepositoryInput
  property_count: 5
  slug: gitee-repository-input
- name: Repository
  property_count: 11
  slug: gitee-repository
- name: SshKeyInput
  property_count: 2
  slug: gitee-ssh-key-input
- name: SshKey
  property_count: 4
  slug: gitee-ssh-key
- name: User
  property_count: 6
  slug: gitee-user
- name: WebhookInput
  property_count: 5
  slug: gitee-webhook-input
- name: Webhook
  property_count: 7
  slug: gitee-webhook
jsonld:
- class_count: 11
  name: Gitee Context
  property_count: 36
  slug: gitee-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.gitee.com over HTTP; 25 tools listed.
  name: Gitee MCP Server
  slug: gitee
modified: '2026-10-06'
name: Gitee
nav: Providers
network: true
overview: 'Gitee publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Enterprises API, Gists API, Issues API, and 6 more. Tagged areas include Code Hosting, Version Control, Git Hosting, Repositories, and Pull Requests.


  The Gitee catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gitee''s developer surface includes support, getting-started guide, engineering blog, authentication, documentation, signup flow, and 26 more developer resources.'
plans:
- name: Gitee Plans Pricing
  plan_count: 4
  slug: gitee-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Gitee Rate Limits
  slug: gitee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Gitee API Rules
  rule_count: 65
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 5
  slug: gitee-rules
scopes:
- name: Gitee Scopes
  scope_count: 11
  slug: gitee-scopes
  summary_line: 11 scopes · authorizationCode
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 15.1
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.98
  coverage:
    artifact_dirs: 32
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 20.2
    contract_governance: 22.0
    contract_quality: 63.1
    developer_ergonomics: 56.4
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 43.0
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
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gitee/gitee-2026-07-25T215849.png
security:
- kind: authentication
  name: Gitee Authentication
  slug: gitee-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Gitee Domain Security
  slug: gitee-domain-security
  summary_line: DNSSEC · DMARC
skill_count: 3
skills:
- name: gitee-create-issue-with-comment
  slug: gitee-create-issue-with-comment
  url: https://artifacts.apis.io/gitee/skills/gitee-create-issue-with-comment.md
- name: gitee-create-repo-and-list-branches
  slug: gitee-create-repo-and-list-branches
  url: https://artifacts.apis.io/gitee/skills/gitee-create-repo-and-list-branches.md
- name: gitee-webhooks-setup
  slug: gitee-webhooks-setup
  url: https://artifacts.apis.io/gitee/skills/gitee-webhooks-setup.md
slug: gitee
tags:
- Code Hosting
- Version Control
- Git Hosting
- Repositories
- Pull Requests
- Issue Tracking
- DevOps
- Open Source
- China
website: https://gitee.com
---
