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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: verified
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
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Amazon CodeGuru Reviewer Agentic Access
  operation_count: 14
  slug: amazon-codeguru-reviewer-agentic-access
  summary_line: 14 operations · 6 acting
api_count: 4
apis:
- baseURL: https://codeguru-reviewer.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Associations API from Amazon CodeGuru Reviewer — 2 operation(s) for associations.
  name: Amazon CodeGuru Reviewer Associations API
  phrasing_intents:
  - id: AssociateRepository
    intent: Associate a repository with CodeGuru Reviewer
    question: How do I connect a CodeCommit repository so CodeGuru Reviewer reviews its pull requests?
  - id: ListRepositoryAssociations
    intent: List repositories associated with CodeGuru Reviewer
    question: Which CodeCommit or CodeStar Connections repositories are associated with CodeGuru Reviewer?
  - id: DescribeRepositoryAssociation
    intent: Get a repository association
    question: What state is a particular repository association in?
  - id: DisassociateRepository
    intent: Remove a repository association
    question: How do I stop CodeGuru Reviewer from reviewing a repository?
  phrasing_ops: 4
  slug: amazon-codeguru-reviewer-associations-api
- baseURL: https://codeguru-reviewer.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Codereviews API from Amazon CodeGuru Reviewer — 3 operation(s) for codereviews.
  name: Amazon CodeGuru Reviewer Codereviews API
  phrasing_intents:
  - id: CreateCodeReview
    intent: Start a repository analysis code review
    question: How do I analyze all the code in a branch with CodeGuru Reviewer?
  - id: ListCodeReviews
    intent: List CodeGuru Reviewer code reviews
    question: Which code reviews have I created in the last 90 days?
  - id: DescribeCodeReview
    intent: Get a code review's status and metadata
    question: What is the status of a code review I started?
  - id: ListRecommendations
    intent: List recommendations for a completed code review
    question: What recommendations did CodeGuru Reviewer find in a completed code review?
  phrasing_ops: 4
  slug: amazon-codeguru-reviewer-codereviews-api
- baseURL: https://codeguru-reviewer.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Feedback API from Amazon CodeGuru Reviewer — 3 operation(s) for feedback.
  name: Amazon CodeGuru Reviewer Feedback API
  phrasing_intents:
  - id: ListRecommendationFeedback
    intent: List feedback on recommendations across users
    question: What feedback have different reviewers given on recommendations in a code review?
  - id: PutRecommendationFeedback
    intent: Record a reviewer's feedback on a recommendation
    question: How do I tell CodeGuru Reviewer whether a recommendation was helpful?
  - id: getFeedbackByCodeReviewArn
    intent: Get one reviewer's feedback on a recommendation
    question: Did a reviewer like or dislike a specific recommendation?
  phrasing_ops: 3
  slug: amazon-codeguru-reviewer-feedback-api
- baseURL: https://codeguru-reviewer.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon CodeGuru Reviewer — 2 operation(s) for tags.
  name: Amazon CodeGuru Reviewer Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a repository association
    question: Which tags are attached to my CodeGuru Reviewer repository association?
  - id: TagResource
    intent: Tag a repository association
    question: How do I label a repository association in CodeGuru Reviewer?
  - id: UntagResource
    intent: Remove tags from a repository association
    question: How do I remove a tag from a repository association?
  phrasing_ops: 3
  slug: amazon-codeguru-reviewer-tags-api
artifact_total: 336
collections:
- collection_type: postman
  name: Amazon CodeGuru Reviewer Associations API
  slug: postman-amazon-codeguru-reviewer-associations-api
- collection_type: postman
  name: Amazon CodeGuru Reviewer Associations Codereviews API
  slug: postman-amazon-codeguru-reviewer-codereviews-api
- collection_type: postman
  name: Amazon CodeGuru Reviewer Associations Codereviews#Type API
  slug: postman-amazon-codeguru-reviewer-codereviews-type-api
- collection_type: postman
  name: Amazon CodeGuru Reviewer Associations Feedback API
  slug: postman-amazon-codeguru-reviewer-feedback-api
- collection_type: postman
  name: Amazon CodeGuru Reviewer Associations Tags API
  slug: postman-amazon-codeguru-reviewer-tags-api
common:
- group: commercial
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/plans/amazon-codeguru-reviewer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-codeguru-reviewer-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/rate-limits/amazon-codeguru-reviewer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-codeguru-reviewer-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/rules/amazon-codeguru-reviewer-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-codeguru-reviewer-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/rules/amazon-codeguru-reviewer-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-codeguru-reviewer-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/rules/amazon-codeguru-reviewer-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-codeguru-reviewer-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/vocabulary/amazon-codeguru-reviewer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-codeguru-reviewer-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/data-model/amazon-codeguru-reviewer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-codeguru-reviewer-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: other
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/hosts/amazon-codeguru-reviewer-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/amazon-codeguru-reviewer-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/vendors/amazon-codeguru-reviewer-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/amazon-codeguru-reviewer-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/packages/amazon-codeguru-reviewer-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-codeguru-reviewer-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://console.aws.amazon.com/support/home/?nc1=f_dr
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
  type: Pricing
  url: https://aws.amazon.com/codeguru/reviewer/pricing/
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
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: other
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/capabilities/amazon-codeguru-reviewer-capability-edges.yml
  title: Amazon CodeGuru Reviewer Business Capability Map
  type: X-CapabilityMap
  url: capabilities/amazon-codeguru-reviewer-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/codeguru/reviewer/
- group: agent
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/mcp/amazon-codeguru-reviewer-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-codeguru-reviewer-mcp.yml
- group: other
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/overlays/amazon-codeguru-reviewer-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-codeguru-reviewer-openapi-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-codeguru-reviewer/overview
- group: agent
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/agentic-access/amazon-codeguru-reviewer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-codeguru-reviewer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/security/amazon-codeguru-reviewer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-codeguru-reviewer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/security/amazon-codeguru-reviewer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-codeguru-reviewer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/security/amazon-codeguru-reviewer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-codeguru-reviewer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/authentication/amazon-codeguru-reviewer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-codeguru-reviewer-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/codeguru/latest/reviewer-ug/welcome.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/devops/
- group: start
  title: ''
  type: SignUp
  url: https://portal.aws.amazon.com/gp/aws/developer/registration/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/rules/amazon-codeguru-reviewer-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-codeguru-reviewer-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/vocabulary/amazon-codeguru-reviewer-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-codeguru-reviewer-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/json-ld/amazon-codeguru-reviewer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-codeguru-reviewer-context.jsonld
- group: build
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/packages/amazon-codeguru-reviewer-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-codeguru-reviewer-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/well-known/amazon-codeguru-reviewer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-codeguru-reviewer-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/well-known/amazon-codeguru-reviewer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-codeguru-reviewer-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/llms/amazon-codeguru-reviewer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-codeguru-reviewer-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/devops/tag/amazon-codeguru-reviewer/feed/
- group: commercial
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/terms/amazon-codeguru-reviewer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-codeguru-reviewer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/privacy/amazon-codeguru-reviewer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-codeguru-reviewer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/compliance/amazon-codeguru-reviewer-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-codeguru-reviewer-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/eligibility/amazon-codeguru-reviewer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-codeguru-reviewer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-codeguru-reviewer/ai-preferences/amazon-codeguru-reviewer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-codeguru-reviewer-ai-preferences.yml
created: '2026-03-16'
description: Amazon CodeGuru Reviewer is an automated code review service that uses machine learning and AWS best practices to identify security vulnerabilities, bugs, and hard-to-detect issues in your Java and Python code. It provides intelligent recommendations to help improve code quality and find defects that may be difficult to detect through manual code reviews.
examples:
- key_count: 4
  name: Amazon CodeGuru Reviewer Associate Repository Request Example
  slug: amazon-codeguru-reviewer-associate-repository-request-example
- key_count: 2
  name: Amazon CodeGuru Reviewer Associate Repository Response Example
  slug: amazon-codeguru-reviewer-associate-repository-response-example
- key_count: 2
  name: Amazon CodeGuru Reviewer Branch Diff Source Code Type Example
  slug: amazon-codeguru-reviewer-branch-diff-source-code-type-example
- key_count: 2
  name: Amazon CodeGuru Reviewer Code Artifacts Example
  slug: amazon-codeguru-reviewer-code-artifacts-example
- key_count: 1
  name: Amazon CodeGuru Reviewer Code Commit Repository Example
  slug: amazon-codeguru-reviewer-code-commit-repository-example
- key_count: 8
  name: Amazon CodeGuru Reviewer Code Review Example
  slug: amazon-codeguru-reviewer-code-review-example
- key_count: 8
  name: Amazon CodeGuru Reviewer Code Review Summary Example
  slug: amazon-codeguru-reviewer-code-review-summary-example
- key_count: 2
  name: Amazon CodeGuru Reviewer Code Review Type Example
  slug: amazon-codeguru-reviewer-code-review-type-example
- key_count: 3
  name: Amazon CodeGuru Reviewer Commit Diff Source Code Type Example
  slug: amazon-codeguru-reviewer-commit-diff-source-code-type-example
- key_count: 4
  name: Amazon CodeGuru Reviewer Create Code Review Request Example
  slug: amazon-codeguru-reviewer-create-code-review-request-example
- key_count: 1
  name: Amazon CodeGuru Reviewer Create Code Review Response Example
  slug: amazon-codeguru-reviewer-create-code-review-response-example
- key_count: 0
  name: Amazon CodeGuru Reviewer Describe Code Review Request Example
  slug: amazon-codeguru-reviewer-describe-code-review-request-example
- key_count: 1
  name: Amazon CodeGuru Reviewer Describe Code Review Response Example
  slug: amazon-codeguru-reviewer-describe-code-review-response-example
- key_count: 0
  name: Amazon CodeGuru Reviewer Describe Recommendation Feedback Request Example
  slug: amazon-codeguru-reviewer-describe-recommendation-feedback-request-example
- key_count: 1
  name: Amazon CodeGuru Reviewer Describe Recommendation Feedback Response Example
  slug: amazon-codeguru-reviewer-describe-recommendation-feedback-response-example
- key_count: 0
  name: Amazon CodeGuru Reviewer Describe Repository Association Request Example
  slug: amazon-codeguru-reviewer-describe-repository-association-request-example
- key_count: 2
  name: Amazon CodeGuru Reviewer Describe Repository Association Response Example
  slug: amazon-codeguru-reviewer-describe-repository-association-response-example
- key_count: 0
  name: Amazon CodeGuru Reviewer Disassociate Repository Request Example
  slug: amazon-codeguru-reviewer-disassociate-repository-request-example
- key_count: 2
  name: Amazon CodeGuru Reviewer Disassociate Repository Response Example
  slug: amazon-codeguru-reviewer-disassociate-repository-response-example
- key_count: 2
  name: Amazon CodeGuru Reviewer Event Info Example
  slug: amazon-codeguru-reviewer-event-info-example
- key_count: 2
  name: Amazon CodeGuru Reviewer Kms Key Details Example
  slug: amazon-codeguru-reviewer-kms-key-details-example
- key_count: 0
  name: Amazon CodeGuru Reviewer List Code Reviews Request Example
  slug: amazon-codeguru-reviewer-list-code-reviews-request-example
- key_count: 2
  name: Amazon CodeGuru Reviewer List Code Reviews Response Example
  slug: amazon-codeguru-reviewer-list-code-reviews-response-example
- key_count: 0
  name: Amazon CodeGuru Reviewer List Recommendation Feedback Request Example
  slug: amazon-codeguru-reviewer-list-recommendation-feedback-request-example
- key_count: 2
  name: Amazon CodeGuru Reviewer List Recommendation Feedback Response Example
  slug: amazon-codeguru-reviewer-list-recommendation-feedback-response-example
- key_count: 0
  name: Amazon CodeGuru Reviewer List Recommendations Request Example
  slug: amazon-codeguru-reviewer-list-recommendations-request-example
- key_count: 2
  name: Amazon CodeGuru Reviewer List Recommendations Response Example
  slug: amazon-codeguru-reviewer-list-recommendations-response-example
- key_count: 0
  name: Amazon CodeGuru Reviewer List Repository Associations Request Example
  slug: amazon-codeguru-reviewer-list-repository-associations-request-example
- key_count: 2
  name: Amazon CodeGuru Reviewer List Repository Associations Response Example
  slug: amazon-codeguru-reviewer-list-repository-associations-response-example
- key_count: 0
  name: Amazon CodeGuru Reviewer List Tags For Resource Request Example
  slug: amazon-codeguru-reviewer-list-tags-for-resource-request-example
- key_count: 1
  name: Amazon CodeGuru Reviewer List Tags For Resource Response Example
  slug: amazon-codeguru-reviewer-list-tags-for-resource-response-example
- key_count: 3
  name: Amazon CodeGuru Reviewer Metrics Example
  slug: amazon-codeguru-reviewer-metrics-example
- key_count: 3
  name: Amazon CodeGuru Reviewer Metrics Summary Example
  slug: amazon-codeguru-reviewer-metrics-summary-example
- key_count: 3
  name: Amazon CodeGuru Reviewer Put Recommendation Feedback Request Example
  slug: amazon-codeguru-reviewer-put-recommendation-feedback-request-example
- key_count: 0
  name: Amazon CodeGuru Reviewer Put Recommendation Feedback Response Example
  slug: amazon-codeguru-reviewer-put-recommendation-feedback-response-example
- key_count: 6
  name: Amazon CodeGuru Reviewer Recommendation Feedback Example
  slug: amazon-codeguru-reviewer-recommendation-feedback-example
- key_count: 3
  name: Amazon CodeGuru Reviewer Recommendation Feedback Summary Example
  slug: amazon-codeguru-reviewer-recommendation-feedback-summary-example
- key_count: 8
  name: Amazon CodeGuru Reviewer Recommendation Summary Example
  slug: amazon-codeguru-reviewer-recommendation-summary-example
- key_count: 2
  name: Amazon CodeGuru Reviewer Repository Analysis Example
  slug: amazon-codeguru-reviewer-repository-analysis-example
- key_count: 8
  name: Amazon CodeGuru Reviewer Repository Association Example
  slug: amazon-codeguru-reviewer-repository-association-example
- key_count: 8
  name: Amazon CodeGuru Reviewer Repository Association Summary Example
  slug: amazon-codeguru-reviewer-repository-association-summary-example
- key_count: 4
  name: Amazon CodeGuru Reviewer Repository Example
  slug: amazon-codeguru-reviewer-repository-example
- key_count: 1
  name: Amazon CodeGuru Reviewer Repository Head Source Code Type Example
  slug: amazon-codeguru-reviewer-repository-head-source-code-type-example
- key_count: 4
  name: Amazon CodeGuru Reviewer Request Metadata Example
  slug: amazon-codeguru-reviewer-request-metadata-example
- key_count: 5
  name: Amazon CodeGuru Reviewer Rule Metadata Example
  slug: amazon-codeguru-reviewer-rule-metadata-example
- key_count: 2
  name: Amazon CodeGuru Reviewer S3 Bucket Repository Example
  slug: amazon-codeguru-reviewer-s3-bucket-repository-example
- key_count: 2
  name: Amazon CodeGuru Reviewer S3 Repository Details Example
  slug: amazon-codeguru-reviewer-s3-repository-details-example
- key_count: 2
  name: Amazon CodeGuru Reviewer S3 Repository Example
  slug: amazon-codeguru-reviewer-s3-repository-example
- key_count: 5
  name: Amazon CodeGuru Reviewer Source Code Type Example
  slug: amazon-codeguru-reviewer-source-code-type-example
- key_count: 0
  name: Amazon CodeGuru Reviewer Tag Map Example
  slug: amazon-codeguru-reviewer-tag-map-example
- key_count: 1
  name: Amazon CodeGuru Reviewer Tag Resource Request Example
  slug: amazon-codeguru-reviewer-tag-resource-request-example
- key_count: 0
  name: Amazon CodeGuru Reviewer Tag Resource Response Example
  slug: amazon-codeguru-reviewer-tag-resource-response-example
- key_count: 3
  name: Amazon CodeGuru Reviewer Third Party Source Repository Example
  slug: amazon-codeguru-reviewer-third-party-source-repository-example
- key_count: 0
  name: Amazon CodeGuru Reviewer Untag Resource Request Example
  slug: amazon-codeguru-reviewer-untag-resource-request-example
- key_count: 0
  name: Amazon CodeGuru Reviewer Untag Resource Response Example
  slug: amazon-codeguru-reviewer-untag-resource-response-example
features:
- description: Automatically analyze code changes in pull requests and provide recommendations for bugs, security vulnerabilities, and code quality issues.
  name: Automated Code Review
- description: Detect security vulnerabilities including OWASP Top 10, input validation issues, encryption problems, and AWS API security best practices.
  name: Security Analysis
- description: Analyze Java and Python code with language-specific recommendations based on AWS best practices.
  name: Java and Python Support
- description: Connect CodeGuru Reviewer to GitHub, GitHub Enterprise, Bitbucket, CodeCommit, and S3 repositories.
  name: Repository Association
- description: Automatically trigger code reviews on new pull requests and post recommendations as inline comments.
  name: Pull Request Integration
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-codeguru-reviewer.png
integrations:
- description: Associate GitHub repositories for automated code reviews on pull requests.
  name: GitHub
- description: Connect self-hosted GitHub Enterprise repositories for automated code review.
  name: GitHub Enterprise
- description: Integrate with Bitbucket repositories for pull request code reviews.
  name: Bitbucket
- description: Analyze CodeCommit repositories and pull requests natively.
  name: AWS CodeCommit
- description: Associate S3 buckets for one-time code analysis.
  name: Amazon S3
- description: Combine code review recommendations with profiling insights for comprehensive code quality.
  name: Amazon CodeGuru Profiler
json_schemas:
- name: AnalysisType
  property_count: 0
  slug: amazon-codeguru-reviewer-analysis-type
- name: AnalysisTypes
  property_count: 0
  slug: amazon-codeguru-reviewer-analysis-types
- name: Arn
  property_count: 0
  slug: amazon-codeguru-reviewer-arn
- name: AssociateRepositoryRequest
  property_count: 4
  slug: amazon-codeguru-reviewer-associate-repository-request
- name: AssociateRepositoryResponse
  property_count: 2
  slug: amazon-codeguru-reviewer-associate-repository-response
- name: AssociationArn
  property_count: 0
  slug: amazon-codeguru-reviewer-association-arn
- name: AssociationId
  property_count: 0
  slug: amazon-codeguru-reviewer-association-id
- name: BranchDiffSourceCodeType
  property_count: 2
  slug: amazon-codeguru-reviewer-branch-diff-source-code-type
- name: BranchName
  property_count: 0
  slug: amazon-codeguru-reviewer-branch-name
- name: BuildArtifactsObjectKey
  property_count: 0
  slug: amazon-codeguru-reviewer-build-artifacts-object-key
- name: ClientRequestToken
  property_count: 0
  slug: amazon-codeguru-reviewer-client-request-token
- name: CodeArtifacts
  property_count: 2
  slug: amazon-codeguru-reviewer-code-artifacts
- name: CodeCommitRepository
  property_count: 1
  slug: amazon-codeguru-reviewer-code-commit-repository
- name: CodeReviewName
  property_count: 0
  slug: amazon-codeguru-reviewer-code-review-name
- name: CodeReview
  property_count: 16
  slug: amazon-codeguru-reviewer-code-review
- name: CodeReviewSummaries
  property_count: 0
  slug: amazon-codeguru-reviewer-code-review-summaries
- name: CodeReviewSummary
  property_count: 12
  slug: amazon-codeguru-reviewer-code-review-summary
- name: CodeReviewType
  property_count: 2
  slug: amazon-codeguru-reviewer-code-review-type
- name: CommitDiffSourceCodeType
  property_count: 3
  slug: amazon-codeguru-reviewer-commit-diff-source-code-type
- name: CommitId
  property_count: 0
  slug: amazon-codeguru-reviewer-commit-id
- name: ConfigFileState
  property_count: 0
  slug: amazon-codeguru-reviewer-config-file-state
- name: ConnectionArn
  property_count: 0
  slug: amazon-codeguru-reviewer-connection-arn
- name: CreateCodeReviewRequest
  property_count: 4
  slug: amazon-codeguru-reviewer-create-code-review-request
- name: CreateCodeReviewResponse
  property_count: 1
  slug: amazon-codeguru-reviewer-create-code-review-response
- name: DescribeCodeReviewRequest
  property_count: 0
  slug: amazon-codeguru-reviewer-describe-code-review-request
- name: DescribeCodeReviewResponse
  property_count: 1
  slug: amazon-codeguru-reviewer-describe-code-review-response
- name: DescribeRecommendationFeedbackRequest
  property_count: 0
  slug: amazon-codeguru-reviewer-describe-recommendation-feedback-request
- name: DescribeRecommendationFeedbackResponse
  property_count: 1
  slug: amazon-codeguru-reviewer-describe-recommendation-feedback-response
- name: DescribeRepositoryAssociationRequest
  property_count: 0
  slug: amazon-codeguru-reviewer-describe-repository-association-request
- name: DescribeRepositoryAssociationResponse
  property_count: 2
  slug: amazon-codeguru-reviewer-describe-repository-association-response
- name: DisassociateRepositoryRequest
  property_count: 0
  slug: amazon-codeguru-reviewer-disassociate-repository-request
- name: DisassociateRepositoryResponse
  property_count: 2
  slug: amazon-codeguru-reviewer-disassociate-repository-response
- name: EncryptionOption
  property_count: 0
  slug: amazon-codeguru-reviewer-encryption-option
- name: EventInfo
  property_count: 2
  slug: amazon-codeguru-reviewer-event-info
- name: EventName
  property_count: 0
  slug: amazon-codeguru-reviewer-event-name
- name: EventState
  property_count: 0
  slug: amazon-codeguru-reviewer-event-state
- name: FilePath
  property_count: 0
  slug: amazon-codeguru-reviewer-file-path
- name: FindingsCount
  property_count: 0
  slug: amazon-codeguru-reviewer-findings-count
- name: JobState
  property_count: 0
  slug: amazon-codeguru-reviewer-job-state
- name: JobStates
  property_count: 0
  slug: amazon-codeguru-reviewer-job-states
- name: KMSKeyDetails
  property_count: 2
  slug: amazon-codeguru-reviewer-kms-key-details
- name: KMSKeyId
  property_count: 0
  slug: amazon-codeguru-reviewer-kms-key-id
- name: LineNumber
  property_count: 0
  slug: amazon-codeguru-reviewer-line-number
- name: LinesOfCodeCount
  property_count: 0
  slug: amazon-codeguru-reviewer-lines-of-code-count
- name: ListCodeReviewsMaxResults
  property_count: 0
  slug: amazon-codeguru-reviewer-list-code-reviews-max-results
- name: ListCodeReviewsRequest
  property_count: 0
  slug: amazon-codeguru-reviewer-list-code-reviews-request
- name: ListCodeReviewsResponse
  property_count: 2
  slug: amazon-codeguru-reviewer-list-code-reviews-response
- name: ListRecommendationFeedbackRequest
  property_count: 0
  slug: amazon-codeguru-reviewer-list-recommendation-feedback-request
- name: ListRecommendationFeedbackResponse
  property_count: 2
  slug: amazon-codeguru-reviewer-list-recommendation-feedback-response
- name: ListRecommendationsMaxResults
  property_count: 0
  slug: amazon-codeguru-reviewer-list-recommendations-max-results
- name: ListRecommendationsRequest
  property_count: 0
  slug: amazon-codeguru-reviewer-list-recommendations-request
- name: ListRecommendationsResponse
  property_count: 2
  slug: amazon-codeguru-reviewer-list-recommendations-response
- name: ListRepositoryAssociationsRequest
  property_count: 0
  slug: amazon-codeguru-reviewer-list-repository-associations-request
- name: ListRepositoryAssociationsResponse
  property_count: 2
  slug: amazon-codeguru-reviewer-list-repository-associations-response
- name: ListTagsForResourceRequest
  property_count: 0
  slug: amazon-codeguru-reviewer-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-codeguru-reviewer-list-tags-for-resource-response
- name: LongDescription
  property_count: 0
  slug: amazon-codeguru-reviewer-long-description
- name: MaxResults
  property_count: 0
  slug: amazon-codeguru-reviewer-max-results
- name: Metrics
  property_count: 3
  slug: amazon-codeguru-reviewer-metrics
- name: MetricsSummary
  property_count: 3
  slug: amazon-codeguru-reviewer-metrics-summary
- name: Name
  property_count: 0
  slug: amazon-codeguru-reviewer-name
- name: Names
  property_count: 0
  slug: amazon-codeguru-reviewer-names
- name: NextToken
  property_count: 0
  slug: amazon-codeguru-reviewer-next-token
- name: NotFoundException
  property_count: 0
  slug: amazon-codeguru-reviewer-not-found-exception
- name: Owner
  property_count: 0
  slug: amazon-codeguru-reviewer-owner
- name: Owners
  property_count: 0
  slug: amazon-codeguru-reviewer-owners
- name: ProviderType
  property_count: 0
  slug: amazon-codeguru-reviewer-provider-type
- name: ProviderTypes
  property_count: 0
  slug: amazon-codeguru-reviewer-provider-types
- name: PullRequestId
  property_count: 0
  slug: amazon-codeguru-reviewer-pull-request-id
- name: PutRecommendationFeedbackRequest
  property_count: 3
  slug: amazon-codeguru-reviewer-put-recommendation-feedback-request
- name: PutRecommendationFeedbackResponse
  property_count: 0
  slug: amazon-codeguru-reviewer-put-recommendation-feedback-response
- name: Reaction
  property_count: 0
  slug: amazon-codeguru-reviewer-reaction
- name: Reactions
  property_count: 0
  slug: amazon-codeguru-reviewer-reactions
- name: RecommendationCategory
  property_count: 0
  slug: amazon-codeguru-reviewer-recommendation-category
- name: RecommendationFeedback
  property_count: 6
  slug: amazon-codeguru-reviewer-recommendation-feedback
- name: RecommendationFeedbackSummaries
  property_count: 0
  slug: amazon-codeguru-reviewer-recommendation-feedback-summaries
- name: RecommendationFeedbackSummary
  property_count: 3
  slug: amazon-codeguru-reviewer-recommendation-feedback-summary
- name: RecommendationId
  property_count: 0
  slug: amazon-codeguru-reviewer-recommendation-id
- name: RecommendationIds
  property_count: 0
  slug: amazon-codeguru-reviewer-recommendation-ids
- name: RecommendationSummaries
  property_count: 0
  slug: amazon-codeguru-reviewer-recommendation-summaries
- name: RecommendationSummary
  property_count: 8
  slug: amazon-codeguru-reviewer-recommendation-summary
- name: RepositoryAnalysis
  property_count: 2
  slug: amazon-codeguru-reviewer-repository-analysis
- name: RepositoryAssociation
  property_count: 12
  slug: amazon-codeguru-reviewer-repository-association
- name: RepositoryAssociationState
  property_count: 0
  slug: amazon-codeguru-reviewer-repository-association-state
- name: RepositoryAssociationStates
  property_count: 0
  slug: amazon-codeguru-reviewer-repository-association-states
- name: RepositoryAssociationSummaries
  property_count: 0
  slug: amazon-codeguru-reviewer-repository-association-summaries
- name: RepositoryAssociationSummary
  property_count: 8
  slug: amazon-codeguru-reviewer-repository-association-summary
- name: RepositoryHeadSourceCodeType
  property_count: 1
  slug: amazon-codeguru-reviewer-repository-head-source-code-type
- name: RepositoryNames
  property_count: 0
  slug: amazon-codeguru-reviewer-repository-names
- name: Repository
  property_count: 4
  slug: amazon-codeguru-reviewer-repository
- name: RequestId
  property_count: 0
  slug: amazon-codeguru-reviewer-request-id
- name: RequestMetadata
  property_count: 4
  slug: amazon-codeguru-reviewer-request-metadata
- name: Requester
  property_count: 0
  slug: amazon-codeguru-reviewer-requester
- name: RuleId
  property_count: 0
  slug: amazon-codeguru-reviewer-rule-id
- name: RuleMetadata
  property_count: 5
  slug: amazon-codeguru-reviewer-rule-metadata
- name: RuleName
  property_count: 0
  slug: amazon-codeguru-reviewer-rule-name
- name: RuleTag
  property_count: 0
  slug: amazon-codeguru-reviewer-rule-tag
- name: RuleTags
  property_count: 0
  slug: amazon-codeguru-reviewer-rule-tags
- name: S3BucketName
  property_count: 0
  slug: amazon-codeguru-reviewer-s3-bucket-name
- name: S3BucketRepository
  property_count: 2
  slug: amazon-codeguru-reviewer-s3-bucket-repository
- name: S3RepositoryDetails
  property_count: 2
  slug: amazon-codeguru-reviewer-s3-repository-details
- name: S3Repository
  property_count: 2
  slug: amazon-codeguru-reviewer-s3-repository
- name: Severity
  property_count: 0
  slug: amazon-codeguru-reviewer-severity
- name: ShortDescription
  property_count: 0
  slug: amazon-codeguru-reviewer-short-description
- name: SourceCodeArtifactsObjectKey
  property_count: 0
  slug: amazon-codeguru-reviewer-source-code-artifacts-object-key
- name: SourceCodeType
  property_count: 5
  slug: amazon-codeguru-reviewer-source-code-type
- name: StateReason
  property_count: 0
  slug: amazon-codeguru-reviewer-state-reason
- name: TagKeyList
  property_count: 0
  slug: amazon-codeguru-reviewer-tag-key-list
- name: TagKey
  property_count: 0
  slug: amazon-codeguru-reviewer-tag-key
- name: TagMap
  property_count: 0
  slug: amazon-codeguru-reviewer-tag-map
- name: TagResourceRequest
  property_count: 1
  slug: amazon-codeguru-reviewer-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-codeguru-reviewer-tag-resource-response
- name: TagValue
  property_count: 0
  slug: amazon-codeguru-reviewer-tag-value
- name: Text
  property_count: 0
  slug: amazon-codeguru-reviewer-text
- name: ThirdPartySourceRepository
  property_count: 3
  slug: amazon-codeguru-reviewer-third-party-source-repository
- name: TimeStamp
  property_count: 0
  slug: amazon-codeguru-reviewer-time-stamp
- name: Type
  property_count: 0
  slug: amazon-codeguru-reviewer-type
- name: UntagResourceRequest
  property_count: 0
  slug: amazon-codeguru-reviewer-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-codeguru-reviewer-untag-resource-response
- name: UserId
  property_count: 0
  slug: amazon-codeguru-reviewer-user-id
- name: UserIds
  property_count: 0
  slug: amazon-codeguru-reviewer-user-ids
- name: VendorName
  property_count: 0
  slug: amazon-codeguru-reviewer-vendor-name
json_structures:
- name: Amazon CodeGuru Reviewer Analysis Type Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-analysis-type-structure
- name: Amazon CodeGuru Reviewer Analysis Types Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-analysis-types-structure
- name: Amazon CodeGuru Reviewer Arn Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-arn-structure
- name: Amazon CodeGuru Reviewer Associate Repository Request Structure
  property_count: 4
  slug: amazon-codeguru-reviewer-associate-repository-request-structure
- name: Amazon CodeGuru Reviewer Associate Repository Response Structure
  property_count: 2
  slug: amazon-codeguru-reviewer-associate-repository-response-structure
- name: Amazon CodeGuru Reviewer Association Arn Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-association-arn-structure
- name: Amazon CodeGuru Reviewer Association Id Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-association-id-structure
- name: Amazon CodeGuru Reviewer Branch Diff Source Code Type Structure
  property_count: 2
  slug: amazon-codeguru-reviewer-branch-diff-source-code-type-structure
- name: Amazon CodeGuru Reviewer Branch Name Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-branch-name-structure
- name: Amazon CodeGuru Reviewer Build Artifacts Object Key Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-build-artifacts-object-key-structure
- name: Amazon CodeGuru Reviewer Client Request Token Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-client-request-token-structure
- name: Amazon CodeGuru Reviewer Code Artifacts Structure
  property_count: 2
  slug: amazon-codeguru-reviewer-code-artifacts-structure
- name: Amazon CodeGuru Reviewer Code Commit Repository Structure
  property_count: 1
  slug: amazon-codeguru-reviewer-code-commit-repository-structure
- name: Amazon CodeGuru Reviewer Code Review Name Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-code-review-name-structure
- name: Amazon CodeGuru Reviewer Code Review Structure
  property_count: 16
  slug: amazon-codeguru-reviewer-code-review-structure
- name: Amazon CodeGuru Reviewer Code Review Summaries Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-code-review-summaries-structure
- name: Amazon CodeGuru Reviewer Code Review Summary Structure
  property_count: 12
  slug: amazon-codeguru-reviewer-code-review-summary-structure
- name: Amazon CodeGuru Reviewer Code Review Type Structure
  property_count: 2
  slug: amazon-codeguru-reviewer-code-review-type-structure
- name: Amazon CodeGuru Reviewer Commit Diff Source Code Type Structure
  property_count: 3
  slug: amazon-codeguru-reviewer-commit-diff-source-code-type-structure
- name: Amazon CodeGuru Reviewer Commit Id Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-commit-id-structure
- name: Amazon CodeGuru Reviewer Config File State Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-config-file-state-structure
- name: Amazon CodeGuru Reviewer Connection Arn Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-connection-arn-structure
- name: Amazon CodeGuru Reviewer Create Code Review Request Structure
  property_count: 4
  slug: amazon-codeguru-reviewer-create-code-review-request-structure
- name: Amazon CodeGuru Reviewer Create Code Review Response Structure
  property_count: 1
  slug: amazon-codeguru-reviewer-create-code-review-response-structure
- name: Amazon CodeGuru Reviewer Describe Code Review Request Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-describe-code-review-request-structure
- name: Amazon CodeGuru Reviewer Describe Code Review Response Structure
  property_count: 1
  slug: amazon-codeguru-reviewer-describe-code-review-response-structure
- name: Amazon CodeGuru Reviewer Describe Recommendation Feedback Request Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-describe-recommendation-feedback-request-structure
- name: Amazon CodeGuru Reviewer Describe Recommendation Feedback Response Structure
  property_count: 1
  slug: amazon-codeguru-reviewer-describe-recommendation-feedback-response-structure
- name: Amazon CodeGuru Reviewer Describe Repository Association Request Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-describe-repository-association-request-structure
- name: Amazon CodeGuru Reviewer Describe Repository Association Response Structure
  property_count: 2
  slug: amazon-codeguru-reviewer-describe-repository-association-response-structure
- name: Amazon CodeGuru Reviewer Disassociate Repository Request Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-disassociate-repository-request-structure
- name: Amazon CodeGuru Reviewer Disassociate Repository Response Structure
  property_count: 2
  slug: amazon-codeguru-reviewer-disassociate-repository-response-structure
- name: Amazon CodeGuru Reviewer Encryption Option Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-encryption-option-structure
- name: Amazon CodeGuru Reviewer Event Info Structure
  property_count: 2
  slug: amazon-codeguru-reviewer-event-info-structure
- name: Amazon CodeGuru Reviewer Event Name Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-event-name-structure
- name: Amazon CodeGuru Reviewer Event State Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-event-state-structure
- name: Amazon CodeGuru Reviewer File Path Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-file-path-structure
- name: Amazon CodeGuru Reviewer Findings Count Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-findings-count-structure
- name: Amazon CodeGuru Reviewer Job State Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-job-state-structure
- name: Amazon CodeGuru Reviewer Job States Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-job-states-structure
- name: Amazon CodeGuru Reviewer Kms Key Details Structure
  property_count: 2
  slug: amazon-codeguru-reviewer-kms-key-details-structure
- name: Amazon CodeGuru Reviewer Kms Key Id Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-kms-key-id-structure
- name: Amazon CodeGuru Reviewer Line Number Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-line-number-structure
- name: Amazon CodeGuru Reviewer Lines Of Code Count Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-lines-of-code-count-structure
- name: Amazon CodeGuru Reviewer List Code Reviews Max Results Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-list-code-reviews-max-results-structure
- name: Amazon CodeGuru Reviewer List Code Reviews Request Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-list-code-reviews-request-structure
- name: Amazon CodeGuru Reviewer List Code Reviews Response Structure
  property_count: 2
  slug: amazon-codeguru-reviewer-list-code-reviews-response-structure
- name: Amazon CodeGuru Reviewer List Recommendation Feedback Request Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-list-recommendation-feedback-request-structure
- name: Amazon CodeGuru Reviewer List Recommendation Feedback Response Structure
  property_count: 2
  slug: amazon-codeguru-reviewer-list-recommendation-feedback-response-structure
- name: Amazon CodeGuru Reviewer List Recommendations Max Results Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-list-recommendations-max-results-structure
- name: Amazon CodeGuru Reviewer List Recommendations Request Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-list-recommendations-request-structure
- name: Amazon CodeGuru Reviewer List Recommendations Response Structure
  property_count: 2
  slug: amazon-codeguru-reviewer-list-recommendations-response-structure
- name: Amazon CodeGuru Reviewer List Repository Associations Request Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-list-repository-associations-request-structure
- name: Amazon CodeGuru Reviewer List Repository Associations Response Structure
  property_count: 2
  slug: amazon-codeguru-reviewer-list-repository-associations-response-structure
- name: Amazon CodeGuru Reviewer List Tags For Resource Request Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-list-tags-for-resource-request-structure
- name: Amazon CodeGuru Reviewer List Tags For Resource Response Structure
  property_count: 1
  slug: amazon-codeguru-reviewer-list-tags-for-resource-response-structure
- name: Amazon CodeGuru Reviewer Long Description Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-long-description-structure
- name: Amazon CodeGuru Reviewer Max Results Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-max-results-structure
- name: Amazon CodeGuru Reviewer Metrics Structure
  property_count: 3
  slug: amazon-codeguru-reviewer-metrics-structure
- name: Amazon CodeGuru Reviewer Metrics Summary Structure
  property_count: 3
  slug: amazon-codeguru-reviewer-metrics-summary-structure
- name: Amazon CodeGuru Reviewer Name Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-name-structure
- name: Amazon CodeGuru Reviewer Names Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-names-structure
- name: Amazon CodeGuru Reviewer Next Token Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-next-token-structure
- name: Amazon CodeGuru Reviewer Not Found Exception Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-not-found-exception-structure
- name: Amazon CodeGuru Reviewer Owner Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-owner-structure
- name: Amazon CodeGuru Reviewer Owners Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-owners-structure
- name: Amazon CodeGuru Reviewer Provider Type Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-provider-type-structure
- name: Amazon CodeGuru Reviewer Provider Types Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-provider-types-structure
- name: Amazon CodeGuru Reviewer Pull Request Id Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-pull-request-id-structure
- name: Amazon CodeGuru Reviewer Put Recommendation Feedback Request Structure
  property_count: 3
  slug: amazon-codeguru-reviewer-put-recommendation-feedback-request-structure
- name: Amazon CodeGuru Reviewer Put Recommendation Feedback Response Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-put-recommendation-feedback-response-structure
- name: Amazon CodeGuru Reviewer Reaction Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-reaction-structure
- name: Amazon CodeGuru Reviewer Reactions Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-reactions-structure
- name: Amazon CodeGuru Reviewer Recommendation Category Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-recommendation-category-structure
- name: Amazon CodeGuru Reviewer Recommendation Feedback Structure
  property_count: 6
  slug: amazon-codeguru-reviewer-recommendation-feedback-structure
- name: Amazon CodeGuru Reviewer Recommendation Feedback Summaries Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-recommendation-feedback-summaries-structure
- name: Amazon CodeGuru Reviewer Recommendation Feedback Summary Structure
  property_count: 3
  slug: amazon-codeguru-reviewer-recommendation-feedback-summary-structure
- name: Amazon CodeGuru Reviewer Recommendation Id Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-recommendation-id-structure
- name: Amazon CodeGuru Reviewer Recommendation Ids Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-recommendation-ids-structure
- name: Amazon CodeGuru Reviewer Recommendation Summaries Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-recommendation-summaries-structure
- name: Amazon CodeGuru Reviewer Recommendation Summary Structure
  property_count: 8
  slug: amazon-codeguru-reviewer-recommendation-summary-structure
- name: Amazon CodeGuru Reviewer Repository Analysis Structure
  property_count: 2
  slug: amazon-codeguru-reviewer-repository-analysis-structure
- name: Amazon CodeGuru Reviewer Repository Association State Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-repository-association-state-structure
- name: Amazon CodeGuru Reviewer Repository Association States Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-repository-association-states-structure
- name: Amazon CodeGuru Reviewer Repository Association Structure
  property_count: 12
  slug: amazon-codeguru-reviewer-repository-association-structure
- name: Amazon CodeGuru Reviewer Repository Association Summaries Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-repository-association-summaries-structure
- name: Amazon CodeGuru Reviewer Repository Association Summary Structure
  property_count: 8
  slug: amazon-codeguru-reviewer-repository-association-summary-structure
- name: Amazon CodeGuru Reviewer Repository Head Source Code Type Structure
  property_count: 1
  slug: amazon-codeguru-reviewer-repository-head-source-code-type-structure
- name: Amazon CodeGuru Reviewer Repository Names Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-repository-names-structure
- name: Amazon CodeGuru Reviewer Repository Structure
  property_count: 4
  slug: amazon-codeguru-reviewer-repository-structure
- name: Amazon CodeGuru Reviewer Request Id Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-request-id-structure
- name: Amazon CodeGuru Reviewer Request Metadata Structure
  property_count: 4
  slug: amazon-codeguru-reviewer-request-metadata-structure
- name: Amazon CodeGuru Reviewer Requester Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-requester-structure
- name: Amazon CodeGuru Reviewer Rule Id Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-rule-id-structure
- name: Amazon CodeGuru Reviewer Rule Metadata Structure
  property_count: 5
  slug: amazon-codeguru-reviewer-rule-metadata-structure
- name: Amazon CodeGuru Reviewer Rule Name Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-rule-name-structure
- name: Amazon CodeGuru Reviewer Rule Tag Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-rule-tag-structure
- name: Amazon CodeGuru Reviewer Rule Tags Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-rule-tags-structure
- name: Amazon CodeGuru Reviewer S3 Bucket Name Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-s3-bucket-name-structure
- name: Amazon CodeGuru Reviewer S3 Bucket Repository Structure
  property_count: 2
  slug: amazon-codeguru-reviewer-s3-bucket-repository-structure
- name: Amazon CodeGuru Reviewer S3 Repository Details Structure
  property_count: 2
  slug: amazon-codeguru-reviewer-s3-repository-details-structure
- name: Amazon CodeGuru Reviewer S3 Repository Structure
  property_count: 2
  slug: amazon-codeguru-reviewer-s3-repository-structure
- name: Amazon CodeGuru Reviewer Severity Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-severity-structure
- name: Amazon CodeGuru Reviewer Short Description Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-short-description-structure
- name: Amazon CodeGuru Reviewer Source Code Artifacts Object Key Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-source-code-artifacts-object-key-structure
- name: Amazon CodeGuru Reviewer Source Code Type Structure
  property_count: 5
  slug: amazon-codeguru-reviewer-source-code-type-structure
- name: Amazon CodeGuru Reviewer State Reason Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-state-reason-structure
- name: Amazon CodeGuru Reviewer Tag Key List Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-tag-key-list-structure
- name: Amazon CodeGuru Reviewer Tag Key Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-tag-key-structure
- name: Amazon CodeGuru Reviewer Tag Map Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-tag-map-structure
- name: Amazon CodeGuru Reviewer Tag Resource Request Structure
  property_count: 1
  slug: amazon-codeguru-reviewer-tag-resource-request-structure
- name: Amazon CodeGuru Reviewer Tag Resource Response Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-tag-resource-response-structure
- name: Amazon CodeGuru Reviewer Tag Value Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-tag-value-structure
- name: Amazon CodeGuru Reviewer Text Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-text-structure
- name: Amazon CodeGuru Reviewer Third Party Source Repository Structure
  property_count: 3
  slug: amazon-codeguru-reviewer-third-party-source-repository-structure
- name: Amazon CodeGuru Reviewer Time Stamp Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-time-stamp-structure
- name: Amazon CodeGuru Reviewer Type Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-type-structure
- name: Amazon CodeGuru Reviewer Untag Resource Request Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-untag-resource-request-structure
- name: Amazon CodeGuru Reviewer Untag Resource Response Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-untag-resource-response-structure
- name: Amazon CodeGuru Reviewer User Id Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-user-id-structure
- name: Amazon CodeGuru Reviewer User Ids Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-user-ids-structure
- name: Amazon CodeGuru Reviewer Vendor Name Structure
  property_count: 0
  slug: amazon-codeguru-reviewer-vendor-name-structure
jsonld:
- class_count: 40
  name: Amazon Codeguru Reviewer Context
  property_count: 78
  slug: amazon-codeguru-reviewer-context
layout: provider
modified: '2026-09-16'
name: Amazon CodeGuru Reviewer
nav: Providers
network: true
overview: 'Amazon CodeGuru Reviewer is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Associations API, Codereviews API, Feedback API, and 1 more. Tagged areas include Amazon, Amazon Web Services, Code Review, Security, and DevOps.


  The Amazon CodeGuru Reviewer catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon CodeGuru Reviewer''s developer surface includes support, sandbox, pricing, getting-started guide, authentication, documentation, engineering blog, and 42 more developer resources.'
plans:
- name: Amazon CodeGuru Reviewer Plans Pricing
  plan_count: 2
  slug: amazon-codeguru-reviewer-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 4
  name: Amazon CodeGuru Reviewer Rate Limits
  slug: amazon-codeguru-reviewer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon CodeGuru Reviewer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-codeguru-reviewer-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Amazon CodeGuru Reviewer API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: amazon-codeguru-reviewer-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Amazon CodeGuru Reviewer API Rules
  rule_count: 16
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 10
  slug: amazon-codeguru-reviewer-spectral-rules
score:
  band: exemplar
  composite: 74.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 72.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.23
  coverage:
    artifact_dirs: 44
    catalog_earned: 89.0
    catalog_earned_first_party: 20.0
    catalog_gap: 26.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 45.5
    contract_quality: 78.3
    developer_ergonomics: 75.7
    discoverability: 80.4
    operational_transparency: 57.1
  previous_composite: 74.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-codeguru-reviewer/amazon-codeguru-reviewer-2026-07-25T200004.png
security:
- kind: authentication
  name: Amazon CodeGuru Reviewer Authentication
  slug: amazon-codeguru-reviewer-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon CodeGuru Reviewer Domain Security
  slug: amazon-codeguru-reviewer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon CodeGuru Reviewer Vulnerability Disclosure
  slug: amazon-codeguru-reviewer-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon CodeGuru Reviewer Trust Center
  slug: amazon-codeguru-reviewer-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: amazon-codeguru-reviewer-associate-repository-workflow
  slug: amazon-codeguru-reviewer-associate-repository-workflow
  url: https://artifacts.apis.io/amazon-codeguru-reviewer/skills/amazon-codeguru-reviewer-associate-repository-workflow.md
- name: amazon-codeguru-reviewer-codereviews-create-and-get-recommen
  slug: amazon-codeguru-reviewer-codereviews-create-and-get-recommen
  url: https://artifacts.apis.io/amazon-codeguru-reviewer/skills/amazon-codeguru-reviewer-codereviews-create-and-get-recommen.md
- name: amazon-codeguru-reviewer-manage-tags
  slug: amazon-codeguru-reviewer-manage-tags
  url: https://artifacts.apis.io/amazon-codeguru-reviewer/skills/amazon-codeguru-reviewer-manage-tags.md
slug: amazon-codeguru-reviewer
tags:
- Amazon
- Amazon Web Services
- Code Review
- Security
- DevOps
- Machine Learning
- Developer Tools
use_cases:
- description: Automatically detect security issues in code changes before they reach production, reducing security review burden on developers.
  name: Security Vulnerability Detection
- description: Enforce code quality standards across the organization with consistent, automated review feedback on every pull request.
  name: Automated Code Quality Enforcement
- description: Help developers identify and fix common coding errors and anti-patterns earlier in the development cycle.
  name: Developer Productivity
website: https://aws.amazon.com/codeguru/reviewer/
---
