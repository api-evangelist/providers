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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    pagination_ratio: paginated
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
  score: 25.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Codecov Agentic Access
  operation_count: 35
  slug: codecov-agentic-access
  summary_line: 35 operations · 1 acting
api_count: 1
apis:
- description: Codecov API documentation and reference
  name: Codecov API
  slug: codecov-api
- baseURL: https://api.codecov.io/api/v2/
  baseurl_source: declared
  description: The Branches API from Codecov — 2 operation(s) for branches.
  name: Codecov Branches API
  phrasing_intents:
  - id: repos_branches_list
    intent: List a repository's branches
    question: Which branches exist in my repository?
  - id: repos_branches_retrieve
    intent: Get a branch's details
    question: What commit is the head of a specific branch?
  phrasing_ops: 2
  slug: codecov-branches-api
- baseURL: https://api.codecov.io/api/v2/
  baseurl_source: declared
  description: The Commits API from Codecov — 3 operation(s) for commits.
  name: Codecov Commits API
  phrasing_intents:
  - id: repos_commits_list
    intent: List a repository's commits
    question: How do I see every commit pushed to a repo?
  - id: repos_commits_retrieve
    intent: Get a single commit
    question: What are the details of one commit by its SHA?
  - id: repos_commits_uploads_list
    intent: List uploads for a commit
    question: Which coverage uploads were sent for a particular commit?
  phrasing_ops: 3
  slug: codecov-commits-api
- baseURL: https://api.codecov.io/api/v2/
  baseurl_source: declared
  description: The Comparison API from Codecov — 6 operation(s) for comparison.
  name: Codecov Comparison API
  phrasing_intents:
  - id: repos_compare_retrieve
    intent: Compare two commits or a pull request
    question: How do I compare two commits in a pull request?
  - id: repos_compare_components_retrieve
    intent: Compare coverage components
    question: How do I compare coverage components between two commits?
  - id: repos_compare_file_retrieve
    intent: Compare a single file
    question: How do I compare one file between two commits?
  - id: repos_compare_flags_retrieve
    intent: Compare coverage flags
    question: How do I compare coverage flags between two commits?
  - id: repos_compare_impacted_files_retrieve
    intent: List files affected by a change
    question: Which files were touched by a pull request?
  - id: repos_compare_segments_retrieve
    intent: Compare only changed segments of a file
    question: Can I see only the changed lines of a file, not the whole file?
  phrasing_ops: 6
  slug: codecov-comparison-api
- baseURL: https://api.codecov.io/api/v2/
  baseurl_source: declared
  description: The Components API from Codecov — 1 operation(s) for components.
  name: Codecov Components API
  phrasing_intents:
  - id: repos_components_list
    intent: List coverage components for a repo
    question: What coverage components exist for a repository?
  phrasing_ops: 1
  slug: codecov-components-api
- baseURL: https://api.codecov.io/api/v2/
  baseurl_source: declared
  description: The Coverage API from Codecov — 5 operation(s) for coverage.
  name: Codecov Coverage API
  phrasing_intents:
  - id: repos_coverage_list
    intent: Get a coverage trend over time
    question: How has my coverage trended over the last month?
  - id: repos_file_report_retrieve
    intent: Get coverage for one file
    question: How much of a single file is covered by my tests?
  - id: repos_report_retrieve
    intent: Get line-by-line coverage for a commit
    question: How do I see which lines hit, missed or partially hit in my code?
  - id: repos_report_tree_retrieve
    intent: Get a hierarchical coverage report
    question: Can I see coverage totals rolled up by folder?
  - id: repos_totals_retrieve
    intent: Get coverage totals for a commit
    question: What is my overall coverage percentage for a commit?
  phrasing_ops: 5
  slug: codecov-coverage-api
- baseURL: https://api.codecov.io/api/v2/
  baseurl_source: declared
  description: The Evaluations API from Codecov — 2 operation(s) for evaluations.
  name: Codecov Evaluations API
  phrasing_intents:
  - id: repos_evals_compare_retrieve
    intent: Compare test evaluations between commits
    question: How do I compare test coverage evaluations between two commits?
  - id: repos_evals_summary_retrieve
    intent: Summarize test evaluations for a commit
    question: What does the evaluation summary look like for a specific commit?
  phrasing_ops: 2
  slug: codecov-evaluations-api
- baseURL: https://api.codecov.io/api/v2/
  baseurl_source: declared
  description: The Flags API from Codecov — 2 operation(s) for flags.
  name: Codecov Flags API
  phrasing_intents:
  - id: repos_flags_list
    intent: List flags on a repository
    question: What flags are set up on my repository?
  - id: repos_flags_coverage_list
    intent: Get a flag's coverage trend
    question: How has a flag's coverage changed over time?
  phrasing_ops: 2
  slug: codecov-flags-api
- baseURL: https://api.codecov.io/api/v2/
  baseurl_source: declared
  description: The Pulls API from Codecov — 2 operation(s) for pulls.
  name: Codecov Pulls API
  phrasing_intents:
  - id: repos_pulls_list
    intent: List a repository's pull requests
    question: What pull requests have been opened against a repository?
  - id: repos_pulls_retrieve
    intent: Get a pull request
    question: How do I see the details of one pull request?
  phrasing_ops: 2
  slug: codecov-pulls-api
- baseURL: https://api.codecov.io/api/v2/
  baseurl_source: declared
  description: The Repos API from Codecov — 3 operation(s) for repos.
  name: Codecov Repos API
  phrasing_intents:
  - id: repos_list
    intent: List a user's repositories
    question: Which repositories does a user have on a Git service?
  - id: repos_retrieve
    intent: Get a repository's details
    question: What are the details of one repository?
  - id: repos_config_retrieve
    intent: Get a repository's configuration
    question: What configuration does a repository use?
  phrasing_ops: 3
  slug: codecov-repos-api
- baseURL: https://api.codecov.io/api/v2/
  baseurl_source: declared
  description: The Test Analytics API from Codecov — 1 operation(s) for test analytics.
  name: Codecov Test Analytics API
  phrasing_intents:
  - id: repos_test_analytics_list
    intent: List a repository's test analytics
    question: Which tests in my repository take the longest to run?
  phrasing_ops: 1
  slug: codecov-test-analytics-api
- baseURL: https://api.codecov.io/api/v2/
  baseurl_source: declared
  description: The Test Results API from Codecov — 2 operation(s) for test results.
  name: Codecov Test Results API
  phrasing_intents:
  - id: repos_test_results_list
    intent: List a repository's test results
    question: Which tests failed in a commit on my repo?
  - id: repos_test_results_retrieve
    intent: Get one test result
    question: What happened in a specific test run?
  phrasing_ops: 2
  slug: codecov-test-results-api
- baseURL: https://api.codecov.io/api/v2/
  baseurl_source: declared
  description: The Users API from Codecov — 5 operation(s) for users.
  name: Codecov Users API
  phrasing_intents:
  - id: root_list
    intent: List owners on a Git service
    question: Which owners on GitHub or GitLab does my user have access to?
  - id: root_retrieve
    intent: Get an owner on a Git service
    question: What details are stored for one owner on a Git service?
  - id: user_sessions_list
    intent: List login sessions for an owner
    question: Who has logged in to my organization and when?
  - id: users_list
    intent: List users in an owner's organization
    question: Which users are in my organization?
  - id: users_retrieve
    intent: Get a user in an owner's organization
    question: What are the details of one user in my organization?
  - id: users_partial_update
    intent: Activate or deactivate an organization user
    question: Can I deactivate a user who left the organization?
  phrasing_ops: 6
  slug: codecov-users-api
artifact_total: 52
common:
- group: other
  href: https://artifacts.apis.io/codecov/capabilities/codecov-capability-edges.yml
  title: Codecov Business Capability Map
  type: CapabilityMap
  url: capabilities/codecov-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/codecov/well-known/codecov-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codecov-status-security.txt
- group: agent
  href: https://artifacts.apis.io/codecov/agentic-access/codecov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codecov-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/codecov/plans/codecov-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codecov-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/codecov/rules/codecov-rules.yml
  title: ''
  type: Spectral
  url: rules/codecov-rules.yml
- group: design
  href: https://artifacts.apis.io/codecov/json-ld/codecov-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/codecov-context.jsonld
- group: design
  href: https://artifacts.apis.io/codecov/vocabulary/codecov-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/codecov-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/codecov/data-model/codecov-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codecov-data-model.yml
- group: build
  href: https://artifacts.apis.io/codecov/cli/codecov-cli.yml
  title: ''
  type: CLI
  url: cli/codecov-cli.yml
- group: operate
  href: https://artifacts.apis.io/codecov/changelog/codecov-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/codecov-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://about.codecov.io/security/
- group: auth
  href: https://artifacts.apis.io/codecov/authentication/codecov-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codecov-authentication.yml
- group: design
  href: https://artifacts.apis.io/codecov/lifecycle/codecov-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codecov-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codecov/conformance/codecov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codecov-conformance.yml
- group: agent
  href: https://artifacts.apis.io/codecov/llms/codecov-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codecov-llms.txt
- group: auth
  href: https://artifacts.apis.io/codecov/well-known/codecov-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codecov-security.txt
- group: auth
  href: https://artifacts.apis.io/codecov/well-known/codecov-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codecov-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/codecov/well-known/codecov-community-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codecov-community-security.txt
- group: auth
  href: https://artifacts.apis.io/codecov/well-known/codecov-codecov-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codecov-codecov-security.txt
- group: agent
  href: https://artifacts.apis.io/codecov/well-known/codecov-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codecov-well-known.yml
- group: other
  href: https://artifacts.apis.io/codecov/hosts/codecov-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codecov-hosts.yml
- group: other
  href: https://artifacts.apis.io/codecov/vendors/codecov-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codecov-vendors.yml
- group: build
  href: https://artifacts.apis.io/codecov/packages/codecov-packages.yml
  title: ''
  type: SDKs
  url: packages/codecov-packages.yml
- group: build
  href: https://artifacts.apis.io/codecov/packages/codecov-packages.yml
  title: ''
  type: Packages
  url: packages/codecov-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://about.codecov.io/terms-and-conditions/
- group: auth
  title: ''
  type: Security
  url: https://about.codecov.io/security/
- group: company
  title: ''
  type: Newsroom
  url: https://about.codecov.io/company/press/
- group: other
  title: ''
  type: Leadership
  url: https://about.codecov.io/team/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/enterprise
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.codecov.com/favicon.ico?v=abdcd22a3c3a
- group: auth
  href: https://artifacts.apis.io/codecov/security/codecov-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/codecov-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/codecov/security/codecov-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codecov-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/codecov/security/codecov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codecov-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://about.codecov.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.codecov.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.codecov.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.codecov.com/docs/quick-start
- group: company
  title: ''
  type: Blog
  url: https://about.codecov.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://about.codecov.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://about.codecov.io/sign-up/
- group: operate
  title: ''
  type: Support
  url: https://about.codecov.io/contact/
- group: operate
  title: ''
  type: Status
  url: https://status.codecov.com/
- group: other
  href: https://artifacts.apis.io/codecov/compliance/codecov-compliance.yml
  title: ''
  type: Attestations
  url: compliance/codecov-compliance.yml
coverage:
  checked: '2026-10-27'
  detail: No OpenAPI or other machine‑readable contract was found on the documented docs host.
  evidence:
  - status: 404
    url: https://docs.codecov.com/openapi.json
  - status: 429
    url: https://docs.codecov.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: Codecov provides a code coverage testing and insights platform that helps development teams improve code quality. It offers AI‑generated unit tests, pull‑request reviews, and detailed coverage analytics across multiple languages and CI systems. The service includes integrations with GitHub, GitLab, Bitbucket, Sentry, and many other tools, plus enterprise features like custom dashboards, security scanning, and support options. Codecov aims to make testing faster and more reliable, enabling faster releases and higher software quality.
finops:
- has_sources: true
  method: derived
  name: Codecov Finops
  primary_unit: seat
  service_category: ''
  slug: codecov-finops
  template: false
image: https://about.codecov.io/wp-content/uploads/2022/04/0433_SocialCard_LinkedIn-100-1.jpg
json_schemas:
- name: BranchDetail
  property_count: 3
  slug: codecov-branch-detail
- name: CommitDetail
  property_count: 10
  slug: codecov-commit-detail
- name: Comparison
  property_count: 7
  slug: codecov-comparison
- name: ComponentComparison
  property_count: 5
  slug: codecov-component-comparison
- name: Component
  property_count: 3
  slug: codecov-component
- name: CoverageReport
  property_count: 3
  slug: codecov-coverage-report
- name: FileComparison
  property_count: 6
  slug: codecov-file-comparison
- name: FileReport
  property_count: 5
  slug: codecov-file-report
- name: FlagComparison
  property_count: 4
  slug: codecov-flag-comparison
- name: ImpactedFileSegments
  property_count: 1
  slug: codecov-impacted-file-segments
- name: ImpactedFilesComparison
  property_count: 8
  slug: codecov-impacted-files-comparison
- name: Owner
  property_count: 3
  slug: codecov-owner
- name: PaginatedBranchList
  property_count: 4
  slug: codecov-paginated-branch-list
- name: PaginatedCommitList
  property_count: 4
  slug: codecov-paginated-commit-list
- name: PaginatedCommitUploadsList
  property_count: 4
  slug: codecov-paginated-commit-uploads-list
- name: PaginatedFlagList
  property_count: 4
  slug: codecov-paginated-flag-list
- name: PaginatedMeasurementList
  property_count: 4
  slug: codecov-paginated-measurement-list
- name: PaginatedOwnerList
  property_count: 4
  slug: codecov-paginated-owner-list
- name: PaginatedPullList
  property_count: 4
  slug: codecov-paginated-pull-list
- name: PaginatedRepoList
  property_count: 4
  slug: codecov-paginated-repo-list
- name: PaginatedTestrunList
  property_count: 4
  slug: codecov-paginated-testrun-list
- name: PaginatedUserList
  property_count: 4
  slug: codecov-paginated-user-list
- name: PaginatedUserSessionList
  property_count: 4
  slug: codecov-paginated-user-session-list
- name: PatchedUserUpdateActivation
  property_count: 1
  slug: codecov-patched-user-update-activation
- name: Pull
  property_count: 9
  slug: codecov-pull
- name: RepoConfig
  property_count: 2
  slug: codecov-repo-config
- name: Repo
  property_count: 9
  slug: codecov-repo
- name: Testrun
  property_count: 17
  slug: codecov-testrun
- name: Tree
  property_count: 7
  slug: codecov-tree
- name: User
  property_count: 6
  slug: codecov-user
jsonld:
- class_count: 48
  name: Codecov Context
  property_count: 99
  slug: codecov-context
layout: provider
modified: '2026-10-26'
name: Codecov
nav: Providers
network: true
overview: 'Codecov publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Branches API, Commits API, Comparison API, and 10 more. Tagged areas include Company, Code Coverage, CI/CD, DevOps, and Testing.


  The Codecov catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Codecov''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 36 more developer resources.'
plans:
- name: Codecov Plans Pricing
  plan_count: 4
  slug: codecov-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Codecov API Rules
  rule_count: 53
  severity_counts:
    error: 42
    hint: 0
    info: 5
    warn: 6
  slug: codecov-rules
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.18
  coverage:
    artifact_dirs: 34
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 58.1
    discoverability: 78.6
    operational_transparency: 28.6
  previous_composite: 61.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/codecov/codecov-2026-11-03T124730.png
security:
- kind: authentication
  name: Codecov Authentication
  slug: codecov-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Codecov Domain Security
  slug: codecov-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Codecov Vulnerability Disclosure
  slug: codecov-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Codecov Trust Center
  slug: codecov-trust-center
  summary_line: SOC 2
slug: codecov
tags:
- Company
- Code Coverage
- CI/CD
- DevOps
- Testing
- Analytics
website: https://about.codecov.io/
---
