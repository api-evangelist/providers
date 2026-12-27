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
    agent_skills: documented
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
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 2
  name: Amazon CodeCommit Agentic Access
  operation_count: 80
  slug: amazon-codecommit-agentic-access
  summary_line: 80 operations · 53 acting · 2 human-in-the-loop
api_count: 11
apis:
- description: AWS CodeCommit API provides operations for repositories, commits, branches, and pull requests.
  name: CodeCommit API
  slug: codecommit-api
- baseURL: https://codecommit.amazonaws.com
  baseurl_source: declared
  description: The Codecommit Approval Rule Template API from Amazon CodeCommit — 8 operation(s) for codecommit approval rule template.
  name: Amazon CodeCommit Codecommit Approval Rule Template API
  slug: amazon-codecommit-approval-rule-template-api
- baseURL: https://codecommit.amazonaws.com
  baseurl_source: declared
  description: The Codecommit Branch API from Amazon CodeCommit — 3 operation(s) for codecommit branch.
  name: Amazon CodeCommit Codecommit Branch API
  slug: amazon-codecommit-branch-api
- baseURL: https://codecommit.amazonaws.com
  baseurl_source: declared
  description: The Codecommit Comment API from Amazon CodeCommit — 4 operation(s) for codecommit comment.
  name: Amazon CodeCommit Codecommit Comment API
  slug: amazon-codecommit-comment-api
- baseURL: https://codecommit.amazonaws.com
  baseurl_source: declared
  description: The Codecommit Commit API from Amazon CodeCommit — 3 operation(s) for codecommit commit.
  name: Amazon CodeCommit Codecommit Commit API
  slug: amazon-codecommit-commit-api
- baseURL: https://codecommit.amazonaws.com
  baseurl_source: declared
  description: The Codecommit File API from Amazon CodeCommit — 3 operation(s) for codecommit file.
  name: Amazon CodeCommit Codecommit File API
  slug: amazon-codecommit-file-api
- baseURL: https://codecommit.amazonaws.com
  baseurl_source: declared
  description: The Codecommit Merge Conflict API from Amazon CodeCommit — 3 operation(s) for codecommit merge conflict.
  name: Amazon CodeCommit Codecommit Merge Conflict API
  slug: amazon-codecommit-merge-conflict-api
- baseURL: https://codecommit.amazonaws.com
  baseurl_source: declared
  description: The Codecommit Operations API from Amazon CodeCommit — 44 operation(s) for codecommit operations.
  name: Amazon CodeCommit Codecommit Operations API
  slug: amazon-codecommit-operations-api
- baseURL: https://codecommit.amazonaws.com
  baseurl_source: declared
  description: The Codecommit Pull Request API from Amazon CodeCommit — 3 operation(s) for codecommit pull request.
  name: Amazon CodeCommit Codecommit Pull Request API
  slug: amazon-codecommit-pull-request-api
- baseURL: https://codecommit.amazonaws.com
  baseurl_source: declared
  description: The Codecommit Repository API from Amazon CodeCommit — 6 operation(s) for codecommit repository.
  name: Amazon CodeCommit Codecommit Repository API
  slug: amazon-codecommit-repository-api
- baseURL: https://codecommit.amazonaws.com
  baseurl_source: declared
  description: The Codecommit Repository Trigger API from Amazon CodeCommit — 3 operation(s) for codecommit repository trigger.
  name: Amazon CodeCommit Codecommit Repository Trigger API
  slug: amazon-codecommit-repository-trigger-api
artifact_total: 81
common:
- group: agent
  href: https://artifacts.apis.io/amazon-codecommit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-codecommit/conventions/amazon-codecommit-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-codecommit-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-codecommit/conventions/amazon-codecommit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-codecommit-conventions.yml
- group: agent
  href: https://artifacts.apis.io/amazon-codecommit/agentic-access/amazon-codecommit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-codecommit-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/amazon-codecommit/rate-limits/amazon-codecommit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-codecommit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-codecommit/plans/amazon-codecommit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-codecommit-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/amazon-codecommit/rules/amazon-codecommit-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-codecommit-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codecommit/json-ld/amazon-codecommit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-codecommit-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-codecommit/vocabulary/amazon-codecommit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-codecommit-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-codecommit/data-model/amazon-codecommit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-codecommit-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-codecommit/cli/amazon-codecommit-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-codecommit-cli.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: design
  href: https://artifacts.apis.io/amazon-codecommit/lifecycle/amazon-codecommit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-codecommit-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-codecommit/errors/amazon-codecommit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-codecommit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-codecommit/conformance/amazon-codecommit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-codecommit-conformance.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codecommit/authentication/amazon-codecommit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-codecommit-authentication.yml
- group: other
  href: https://artifacts.apis.io/amazon-codecommit/capabilities/amazon-codecommit-capability-edges.yml
  title: Amazon CodeCommit Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-codecommit-capability-edges.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: agent
  href: https://artifacts.apis.io/amazon-codecommit/llms/amazon-codecommit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-codecommit-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-codecommit/well-known/amazon-codecommit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-codecommit-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-codecommit/well-known/amazon-codecommit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-codecommit-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-codecommit/hosts/amazon-codecommit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-codecommit-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-codecommit/vendors/amazon-codecommit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-codecommit-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-codecommit/packages/amazon-codecommit-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-codecommit-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-codecommit/packages/amazon-codecommit-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-codecommit-packages.yml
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
  url: https://console.aws.amazon.com/console/home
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
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: auth
  href: https://artifacts.apis.io/amazon-codecommit/security/amazon-codecommit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-codecommit-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codecommit/security/amazon-codecommit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-codecommit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codecommit/security/amazon-codecommit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-codecommit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/codecommit/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/codecommit/latest/userguide/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/codecommit/latest/APIReference/
- group: start
  title: ''
  type: GettingStarted
  url: https://aws.amazon.com/codecommit/getting-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/codecommit/pricing/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/aws/category/developer-tools/
- group: other
  href: https://artifacts.apis.io/amazon-codecommit/privacy/amazon-codecommit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-codecommit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-codecommit/compliance/amazon-codecommit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-codecommit-compliance.yml
coverage:
  checked: '2026-10-13'
  detail: API reference pages are rendered via JavaScript and no OpenAPI spec is publicly available.
  evidence:
  - status: 200
    url: https://docs.aws.amazon.com/cli/latest/reference/codecommit/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-12'
description: Amazon CodeCommit is a fully managed source control service that hosts secure Git repositories. It enables developers to store and version code in the AWS cloud, integrates with other AWS services, provides fine‑grained access control, and supports pull requests, code reviews, and automated CI/CD pipelines. As part of the Amazon Web Services suite, CodeCommit offers high availability, encryption at rest and in transit, and scalable performance for teams of any size.
finops:
- has_sources: true
  method: derived
  name: Amazon CodeCommit Finops
  primary_unit: seat
  service_category: ''
  slug: amazon-codecommit-finops
  template: false
json_schemas:
- name: BatchAssociateApprovalRuleTemplateWithRepositoriesInput
  property_count: 2
  slug: amazon-codecommit-batch-associate-approval-rule-template-with-repositories-input
- name: BatchAssociateApprovalRuleTemplateWithRepositoriesOutput
  property_count: 2
  slug: amazon-codecommit-batch-associate-approval-rule-template-with-repositories-output
- name: BatchDescribeMergeConflictsInput
  property_count: 10
  slug: amazon-codecommit-batch-describe-merge-conflicts-input
- name: BatchDescribeMergeConflictsOutput
  property_count: 6
  slug: amazon-codecommit-batch-describe-merge-conflicts-output
- name: BatchDisassociateApprovalRuleTemplateFromRepositoriesInput
  property_count: 2
  slug: amazon-codecommit-batch-disassociate-approval-rule-template-from-repositories-input
- name: BatchDisassociateApprovalRuleTemplateFromRepositoriesOutput
  property_count: 2
  slug: amazon-codecommit-batch-disassociate-approval-rule-template-from-repositories-output
- name: BatchGetCommitsInput
  property_count: 2
  slug: amazon-codecommit-batch-get-commits-input
- name: BatchGetCommitsOutput
  property_count: 2
  slug: amazon-codecommit-batch-get-commits-output
- name: BatchGetRepositoriesOutput
  property_count: 3
  slug: amazon-codecommit-batch-get-repositories-output
- name: CreateApprovalRuleTemplateInput
  property_count: 3
  slug: amazon-codecommit-create-approval-rule-template-input
- name: CreateBranchInput
  property_count: 3
  slug: amazon-codecommit-create-branch-input
- name: CreateCommitInput
  property_count: 10
  slug: amazon-codecommit-create-commit-input
- name: CreateCommitOutput
  property_count: 5
  slug: amazon-codecommit-create-commit-output
- name: CreatePullRequestInput
  property_count: 4
  slug: amazon-codecommit-create-pull-request-input
- name: CreatePullRequestOutput
  property_count: 1
  slug: amazon-codecommit-create-pull-request-output
- name: CreateRepositoryInput
  property_count: 4
  slug: amazon-codecommit-create-repository-input
- name: CreateUnreferencedMergeCommitInput
  property_count: 11
  slug: amazon-codecommit-create-unreferenced-merge-commit-input
- name: DeleteBranchInput
  property_count: 2
  slug: amazon-codecommit-delete-branch-input
- name: DeleteBranchOutput
  property_count: 1
  slug: amazon-codecommit-delete-branch-output
- name: DeleteFileInput
  property_count: 8
  slug: amazon-codecommit-delete-file-input
- name: DeleteFileOutput
  property_count: 4
  slug: amazon-codecommit-delete-file-output
- name: DescribeMergeConflictsInput
  property_count: 9
  slug: amazon-codecommit-describe-merge-conflicts-input
- name: DescribeMergeConflictsOutput
  property_count: 6
  slug: amazon-codecommit-describe-merge-conflicts-output
- name: GetBranchInput
  property_count: 2
  slug: amazon-codecommit-get-branch-input
- name: GetBranchOutput
  property_count: 1
  slug: amazon-codecommit-get-branch-output
- name: GetCommentInput
  property_count: 1
  slug: amazon-codecommit-get-comment-input
- name: GetCommentsForComparedCommitInput
  property_count: 5
  slug: amazon-codecommit-get-comments-for-compared-commit-input
- name: GetCommentsForComparedCommitOutput
  property_count: 2
  slug: amazon-codecommit-get-comments-for-compared-commit-output
- name: GetCommentsForPullRequestInput
  property_count: 6
  slug: amazon-codecommit-get-comments-for-pull-request-input
- name: GetCommentsForPullRequestOutput
  property_count: 2
  slug: amazon-codecommit-get-comments-for-pull-request-output
- name: GetCommitInput
  property_count: 2
  slug: amazon-codecommit-get-commit-input
- name: GetCommitOutput
  property_count: 1
  slug: amazon-codecommit-get-commit-output
- name: GetDifferencesInput
  property_count: 7
  slug: amazon-codecommit-get-differences-input
- name: GetFileInput
  property_count: 3
  slug: amazon-codecommit-get-file-input
- name: GetFileOutput
  property_count: 6
  slug: amazon-codecommit-get-file-output
- name: GetMergeConflictsInput
  property_count: 8
  slug: amazon-codecommit-get-merge-conflicts-input
- name: GetMergeConflictsOutput
  property_count: 6
  slug: amazon-codecommit-get-merge-conflicts-output
- name: GetPullRequestInput
  property_count: 1
  slug: amazon-codecommit-get-pull-request-input
- name: GetPullRequestOutput
  property_count: 1
  slug: amazon-codecommit-get-pull-request-output
- name: GetRepositoryTriggersInput
  property_count: 1
  slug: amazon-codecommit-get-repository-triggers-input
- name: GetRepositoryTriggersOutput
  property_count: 2
  slug: amazon-codecommit-get-repository-triggers-output
- name: ListApprovalRuleTemplatesOutput
  property_count: 2
  slug: amazon-codecommit-list-approval-rule-templates-output
- name: ListPullRequestsInput
  property_count: 5
  slug: amazon-codecommit-list-pull-requests-input
- name: ListPullRequestsOutput
  property_count: 2
  slug: amazon-codecommit-list-pull-requests-output
- name: ListRepositoriesForApprovalRuleTemplateInput
  property_count: 3
  slug: amazon-codecommit-list-repositories-for-approval-rule-template-input
- name: ListRepositoriesForApprovalRuleTemplateOutput
  property_count: 2
  slug: amazon-codecommit-list-repositories-for-approval-rule-template-output
- name: ListRepositoriesInput
  property_count: 3
  slug: amazon-codecommit-list-repositories-input
- name: ListRepositoriesOutput
  property_count: 2
  slug: amazon-codecommit-list-repositories-output
- name: MergeBranchesBySquashInput
  property_count: 11
  slug: amazon-codecommit-merge-branches-by-squash-input
- name: MergeBranchesByThreeWayInput
  property_count: 11
  slug: amazon-codecommit-merge-branches-by-three-way-input
- name: MergePullRequestBySquashInput
  property_count: 10
  slug: amazon-codecommit-merge-pull-request-by-squash-input
- name: MergePullRequestByThreeWayInput
  property_count: 10
  slug: amazon-codecommit-merge-pull-request-by-three-way-input
- name: PutFileInput
  property_count: 9
  slug: amazon-codecommit-put-file-input
- name: PutFileOutput
  property_count: 3
  slug: amazon-codecommit-put-file-output
- name: PutRepositoryTriggersInput
  property_count: 2
  slug: amazon-codecommit-put-repository-triggers-input
- name: PutRepositoryTriggersOutput
  property_count: 1
  slug: amazon-codecommit-put-repository-triggers-output
- name: TestRepositoryTriggersInput
  property_count: 2
  slug: amazon-codecommit-test-repository-triggers-input
- name: TestRepositoryTriggersOutput
  property_count: 2
  slug: amazon-codecommit-test-repository-triggers-output
- name: UpdateCommentInput
  property_count: 2
  slug: amazon-codecommit-update-comment-input
jsonld:
- class_count: 120
  name: Amazon Codecommit Context
  property_count: 142
  slug: amazon-codecommit-context
layout: provider
modified: '2026-10-12'
name: Amazon CodeCommit
nav: Providers
network: true
overview: 'Amazon CodeCommit is listed with 11 APIs on the [APIs.io](https://apis.io/) network, including Codecommit Approval Rule Template API, Codecommit Branch API, Codecommit Comment API, and 8 more. Tagged areas include Company, Version Control, Amazon Web Services, and Cloud.


  The Amazon CodeCommit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Amazon CodeCommit''s developer surface includes CLI, authentication, signup flow, sandbox, documentation, API reference, getting-started guide, and 38 more developer resources.'
plans:
- name: Amazon CodeCommit Plans Pricing
  plan_count: 3
  slug: amazon-codecommit-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Amazon CodeCommit Rate Limits
  slug: amazon-codecommit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Amazon CodeCommit API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 2
  slug: amazon-codecommit-rules
score:
  band: exemplar
  composite: 73.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.64
  coverage:
    artifact_dirs: 38
    catalog_earned: 81.8
    catalog_earned_first_party: 20.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 81.5
    developer_ergonomics: 80.8
    discoverability: 78.6
    operational_transparency: 47.6
  previous_composite: 73.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-codecommit/amazon-codecommit-2026-11-03T120800.png
security:
- kind: authentication
  name: Amazon CodeCommit Authentication
  slug: amazon-codecommit-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon CodeCommit Domain Security
  slug: amazon-codecommit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon CodeCommit Vulnerability Disclosure
  slug: amazon-codecommit-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon CodeCommit Trust Center
  slug: amazon-codecommit-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 1
skills:
- name: amazon-codecommit-open-pull-request
  slug: amazon-codecommit-open-pull-request
  url: https://artifacts.apis.io/amazon-codecommit/skills/amazon-codecommit-open-pull-request.md
slug: amazon-codecommit
tags:
- Company
- Version Control
- Amazon Web Services
- Cloud
website: https://aws.amazon.com/codecommit/
---
