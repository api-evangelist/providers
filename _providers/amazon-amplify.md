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
  band: agent-aware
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: Amazon Amplify Agentic Access
  operation_count: 37
  slug: amazon-amplify-agentic-access
  summary_line: 37 operations · 22 acting · 1 human-in-the-loop
api_count: 8
apis:
- baseURL: https://amplify.amazonaws.com
  baseurl_source: declared
  description: The Apps API from Amazon Amplify — 4 operation(s) for apps.
  name: Amazon Amplify Apps API
  phrasing_intents:
  - id: CreateApp
    intent: Create an Amplify app
    question: How do I create a new Amplify app from a GitHub repo?
  - id: ListApps
    intent: List Amplify apps
    question: Which Amplify apps do I have?
  - id: DeleteApp
    intent: Delete an Amplify app
    question: How do I delete an Amplify app I no longer need?
  - id: GetApp
    intent: Get an Amplify app
    question: What is configured on a specific Amplify app?
  - id: UpdateApp
    intent: Update an Amplify app
    question: Can I change the description or platform of an existing Amplify app?
  - id: CreateBranch
    intent: Create a branch on an app
    question: How do I create a new branch on an existing Amplify app?
  - id: ListBranches
    intent: List branches of an app
    question: What branches exist under one of my Amplify apps?
  - id: CreateDomainAssociation
    intent: Associate a custom domain with an app
    question: How do I point a custom domain at my Amplify app?
  phrasing_ops: 9
  slug: amazon-amplify-apps-api
- baseURL: https://amplify.amazonaws.com
  baseurl_source: declared
  description: The Amplify Backendenvironments API from Amazon Amplify — 2 operation(s) for amplify backendenvironments.
  name: Amazon Amplify Amplify Backendenvironments API
  phrasing_intents:
  - id: CreateBackendEnvironment
    intent: Create a backend environment
    question: How do I create a new backend environment for my app?
  - id: ListBackendEnvironments
    intent: List backend environments of an app
    question: Which backend environments exist for my Amplify app?
  - id: DeleteBackendEnvironment
    intent: Delete a backend environment
    question: How do I delete a backend environment from my app?
  - id: GetBackendEnvironment
    intent: Get a backend environment
    question: What are the details of a specific backend environment?
  phrasing_ops: 4
  slug: amazon-amplify-backendenvironments-api
- baseURL: https://amplify.amazonaws.com
  baseurl_source: declared
  description: The Amplify Branches API from Amazon Amplify — 2 operation(s) for amplify branches.
  name: Amazon Amplify Amplify Branches API
  phrasing_intents:
  - id: CreateBranch
    intent: Create a branch in an Amplify app
    question: How do I create a new branch for a staging or preview environment?
  - id: ListBranches
    intent: List branches of an Amplify app
    question: Which branches exist in my Amplify app?
  - id: DeleteBranch
    intent: Delete a branch from an Amplify app
    question: How do I delete a preview branch I no longer need?
  - id: GetBranch
    intent: Get a branch of an Amplify app
    question: What stage and framework is a particular branch on?
  - id: UpdateBranch
    intent: Update a branch of an Amplify app
    question: How do I change the environment variables on an existing branch?
  phrasing_ops: 5
  slug: amazon-amplify-branches-api
- baseURL: https://amplify.amazonaws.com
  baseurl_source: declared
  description: The Amplify Domains API from Amazon Amplify — 2 operation(s) for amplify domains.
  name: Amazon Amplify Amplify Domains API
  phrasing_intents:
  - id: CreateDomainAssociation
    intent: Associate a custom domain with an app
    question: How do I point a custom domain at my Amplify app?
  - id: ListDomainAssociations
    intent: List a custom domain association
    question: Which custom domains are attached to my Amplify app?
  - id: DeleteDomainAssociation
    intent: Remove a custom domain association
    question: How do I stop using a custom domain on my app?
  - id: GetDomainAssociation
    intent: Get a custom domain association
    question: What are the settings of one custom domain on my app?
  - id: UpdateDomainAssociation
    intent: Update a custom domain association
    question: How do I change the certificate settings of a custom domain?
  phrasing_ops: 5
  slug: amazon-amplify-domains-api
- baseURL: https://amplify.amazonaws.com
  baseurl_source: declared
  description: The Amplify Jobs API from Amazon Amplify — 2 operation(s) for amplify jobs.
  name: Amazon Amplify Amplify Jobs API
  phrasing_intents:
  - id: DeleteJob
    intent: Delete a branch job
    question: How do I remove a job from an Amplify branch?
  - id: GetJob
    intent: Get a branch job
    question: What is the status of a specific job on an Amplify branch?
  - id: ListJobs
    intent: List jobs on a branch
    question: Which jobs have run on a branch?
  - id: StartJob
    intent: Start a branch job
    question: How do I trigger a new build or release on a branch?
  phrasing_ops: 4
  slug: amazon-amplify-jobs-api
- baseURL: https://amplify.amazonaws.com
  baseurl_source: declared
  description: The Amplify Operations API from Amazon Amplify — 6 operation(s) for amplify operations.
  name: Amazon Amplify Amplify Operations API
  phrasing_intents:
  - id: CreateDeployment
    intent: Create a deployment for a manually deployed app
    question: How do I start a deployment for an app that isn't connected to a Git repo?
  - id: StartDeployment
    intent: Start a deployment for a manually deployed app
    question: How do I kick off a deployment that was created without a Git repo?
  - id: GenerateAccessLogs
    intent: Get a presigned URL for access logs
    question: Where can I download the access logs for my Amplify app?
  - id: GetArtifactUrl
    intent: Get the URL for a build artifact
    question: How do I download a specific artifact from a build?
  - id: ListArtifacts
    intent: List end-to-end test artifacts for a job
    question: Where are the Cypress test artifacts for a job?
  - id: StopJob
    intent: Stop a running job on a branch
    question: How do I cancel a build or test job that's in progress?
  phrasing_ops: 6
  slug: amazon-amplify-operations-api
- baseURL: https://amplify.amazonaws.com
  baseurl_source: declared
  description: The Amplify Tags API from Amazon Amplify — 1 operation(s) for amplify tags.
  name: Amazon Amplify Amplify Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on an Amplify resource
    question: What tags are applied to an Amplify app or branch?
  - id: TagResource
    intent: Tag an Amplify resource
    question: How do I tag an Amplify app with a key and value?
  - id: UntagResource
    intent: Remove tags from an Amplify resource
    question: How do I remove a tag from an Amplify app?
  phrasing_ops: 3
  slug: amazon-amplify-tags-api
- baseURL: https://amplify.amazonaws.com
  baseurl_source: declared
  description: The Amplify Webhooks API from Amazon Amplify — 2 operation(s) for amplify webhooks.
  name: Amazon Amplify Amplify Webhooks API
  phrasing_intents:
  - id: CreateWebhook
    intent: Create a webhook on an app
    question: How do I get notified by webhook when a branch is deployed?
  - id: ListWebhooks
    intent: List an app's webhooks
    question: Which webhooks are configured on my Amplify app?
  - id: DeleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook from my app?
  - id: GetWebhook
    intent: Get a webhook
    question: What branch and description does a webhook have?
  - id: UpdateWebhook
    intent: Update a webhook
    question: Can I change the branch a webhook listens to?
  phrasing_ops: 5
  slug: amazon-amplify-webhooks-api
artifact_total: 109
collections:
- collection_type: open
  name: Amazon Amplify REST Apps API
  slug: open-amazon-amplify-apps-api
common:
- group: commercial
  href: https://artifacts.apis.io/amazon-amplify/finops/amazon-amplify-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-amplify-finops.yml
- group: operate
  href: https://artifacts.apis.io/amazon-amplify/rate-limits/amazon-amplify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-amplify-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amazon-amplify/rules/amazon-amplify-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-amplify-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-amplify/rules/amazon-amplify-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-amplify-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-amplify/rules/amazon-amplify-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-amplify-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-amplify/vocabulary/amazon-amplify-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-amplify-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-amplify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-amplify/data-model/amazon-amplify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-amplify-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-amplify/cli/amazon-amplify-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-amplify-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-amplify/changelog/amazon-amplify-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-amplify-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-amplify/conventions/amazon-amplify-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-amplify-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/amplify/latest/userguide/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: other
  href: https://artifacts.apis.io/amazon-amplify/hosts/amazon-amplify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-amplify-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-amplify/vendors/amazon-amplify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-amplify-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-amplify/plans/amazon-amplify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-amplify-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-amplify/capabilities/amazon-amplify-capability-edges.yml
  title: Amazon Amplify Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-amplify-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-amplify/overview
- group: other
  href: https://artifacts.apis.io/amazon-amplify/overlays/amazon-amplify-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-amplify-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-amplify/agentic-access/amazon-amplify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-amplify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-amplify/security/amazon-amplify-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-amplify-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-amplify/security/amazon-amplify-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-amplify-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-amplify/security/amazon-amplify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-amplify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-amplify/authentication/amazon-amplify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-amplify-authentication.yml
- group: build
  href: https://artifacts.apis.io/amazon-amplify/packages/amazon-amplify-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-amplify-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-amplify/well-known/amazon-amplify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-amplify-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-amplify/well-known/amazon-amplify-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-amplify-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-amplify/mcp/amazon-amplify-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-amplify-mcp.yml
- group: agent
  href: https://artifacts.apis.io/amazon-amplify/llms/amazon-amplify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-amplify-llms.txt
- group: design
  href: https://artifacts.apis.io/amazon-amplify/conformance/amazon-amplify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-amplify-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-amplify/lifecycle/amazon-amplify-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-amplify-lifecycle.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/amplify/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/amplify/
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
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/mobile/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws-amplify
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/amplify/
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
- group: operate
  title: ''
  type: Status
  url: https://health.aws.amazon.com/health/status
- group: other
  title: ''
  type: KnowledgeCenter
  url: https://repost.aws/knowledge-center
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/aws-amplify
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-amplify/rules/amazon-amplify-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-amplify-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-amplify/vocabulary/amazon-amplify-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-amplify-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-amplify/terms/amazon-amplify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-amplify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-amplify/compliance/amazon-amplify-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-amplify-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-amplify/eligibility/amazon-amplify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-amplify-eligibility.yml
created: '2024-01-15'
description: AWS Amplify is a set of tools and services for building secure, scalable full-stack applications powered by AWS. It provides frontend and mobile developers with a complete workflow for building, deploying, and hosting cloud-powered applications.
examples:
- key_count: 10
  name: Amazon Amplify App Example
  slug: amazon-amplify-app-example
- key_count: 6
  name: Amazon Amplify Branch Example
  slug: amazon-amplify-branch-example
- key_count: 5
  name: Amazon Amplify Createapprequest Example
  slug: amazon-amplify-createapprequest-example
- key_count: 1
  name: Amazon Amplify Createappresult Example
  slug: amazon-amplify-createappresult-example
- key_count: 3
  name: Amazon Amplify Createbranchrequest Example
  slug: amazon-amplify-createbranchrequest-example
- key_count: 2
  name: Amazon Amplify Createdomainassociationrequest Example
  slug: amazon-amplify-createdomainassociationrequest-example
- key_count: 1
  name: Amazon Amplify Getappresult Example
  slug: amazon-amplify-getappresult-example
- key_count: 2
  name: Amazon Amplify Listappsresult Example
  slug: amazon-amplify-listappsresult-example
- key_count: 3
  name: Amazon Amplify Productionbranch Example
  slug: amazon-amplify-productionbranch-example
- key_count: 2
  name: Amazon Amplify Updateapprequest Example
  slug: amazon-amplify-updateapprequest-example
features:
- description: Create, update, and delete Amplify apps connected to Git repositories with automated build and deployment settings.
  name: App Management
- description: Manage feature branches and environments with independent build configurations, environment variables, and preview URLs.
  name: Branch Management
- description: Trigger and monitor deployments across branches with build history, logs, and status tracking.
  name: Deployment Automation
- description: Associate custom domains with Amplify apps and manage SSL certificates and subdomain routing configurations.
  name: Domain Association
- description: Manage AWS backend environments linked to Amplify applications for full-stack cloud resource provisioning.
  name: Backend Environment Management
finops:
- has_sources: true
  method: derived
  name: Amazon Amplify Finops
  primary_unit: build minute
  service_category: ''
  slug: amazon-amplify-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-amplify.png
integrations:
- description: Connect Amplify apps to AWS CodeCommit repositories for source code hosting and automated deployments.
  name: AWS CodeCommit
- description: Link Amplify deployments to GitHub repositories with automatic builds triggered on pull requests and branch merges.
  name: GitHub
- description: Amplify hosting uses CloudFront for global CDN distribution of static assets and dynamic content.
  name: AWS CloudFront
- description: Configure custom domains for Amplify apps using Route 53 DNS management and SSL certificate provisioning.
  name: AWS Route 53
json_schemas:
- name: App
  property_count: 10
  slug: amazon-amplify-app
- name: Branch
  property_count: 6
  slug: amazon-amplify-branch
- name: CreateBackendEnvironmentRequest
  property_count: 4
  slug: amazon-amplify-create-backend-environment-request
- name: CreateBackendEnvironmentResult
  property_count: 1
  slug: amazon-amplify-create-backend-environment-result
- name: CreateBranchRequest
  property_count: 21
  slug: amazon-amplify-create-branch-request
- name: CreateDeploymentRequest
  property_count: 3
  slug: amazon-amplify-create-deployment-request
- name: CreateDeploymentResult
  property_count: 3
  slug: amazon-amplify-create-deployment-result
- name: CreateDomainAssociationRequest
  property_count: 7
  slug: amazon-amplify-create-domain-association-request
- name: CreateWebhookRequest
  property_count: 3
  slug: amazon-amplify-create-webhook-request
- name: CreateAppRequest
  property_count: 5
  slug: amazon-amplify-createapprequest
- name: CreateAppResult
  property_count: 1
  slug: amazon-amplify-createappresult
- name: CreateBranchRequest
  property_count: 3
  slug: amazon-amplify-createbranchrequest
- name: CreateDomainAssociationRequest
  property_count: 2
  slug: amazon-amplify-createdomainassociationrequest
- name: DeleteBackendEnvironmentRequest
  property_count: 2
  slug: amazon-amplify-delete-backend-environment-request
- name: DeleteBranchRequest
  property_count: 2
  slug: amazon-amplify-delete-branch-request
- name: DeleteDomainAssociationRequest
  property_count: 2
  slug: amazon-amplify-delete-domain-association-request
- name: DeleteJobRequest
  property_count: 3
  slug: amazon-amplify-delete-job-request
- name: DeleteJobResult
  property_count: 1
  slug: amazon-amplify-delete-job-result
- name: DeleteWebhookRequest
  property_count: 1
  slug: amazon-amplify-delete-webhook-request
- name: GenerateAccessLogsRequest
  property_count: 4
  slug: amazon-amplify-generate-access-logs-request
- name: GetBackendEnvironmentRequest
  property_count: 2
  slug: amazon-amplify-get-backend-environment-request
- name: GetBranchRequest
  property_count: 2
  slug: amazon-amplify-get-branch-request
- name: GetDomainAssociationRequest
  property_count: 2
  slug: amazon-amplify-get-domain-association-request
- name: GetJobRequest
  property_count: 3
  slug: amazon-amplify-get-job-request
- name: GetWebhookRequest
  property_count: 1
  slug: amazon-amplify-get-webhook-request
- name: GetAppResult
  property_count: 1
  slug: amazon-amplify-getappresult
- name: ListArtifactsRequest
  property_count: 5
  slug: amazon-amplify-list-artifacts-request
- name: ListArtifactsResult
  property_count: 2
  slug: amazon-amplify-list-artifacts-result
- name: ListBackendEnvironmentsRequest
  property_count: 4
  slug: amazon-amplify-list-backend-environments-request
- name: ListBackendEnvironmentsResult
  property_count: 2
  slug: amazon-amplify-list-backend-environments-result
- name: ListBranchesRequest
  property_count: 3
  slug: amazon-amplify-list-branches-request
- name: ListBranchesResult
  property_count: 2
  slug: amazon-amplify-list-branches-result
- name: ListDomainAssociationsRequest
  property_count: 3
  slug: amazon-amplify-list-domain-associations-request
- name: ListDomainAssociationsResult
  property_count: 2
  slug: amazon-amplify-list-domain-associations-result
- name: ListJobsRequest
  property_count: 4
  slug: amazon-amplify-list-jobs-request
- name: ListJobsResult
  property_count: 2
  slug: amazon-amplify-list-jobs-result
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-amplify-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-amplify-list-tags-for-resource-response
- name: ListWebhooksRequest
  property_count: 3
  slug: amazon-amplify-list-webhooks-request
- name: ListWebhooksResult
  property_count: 2
  slug: amazon-amplify-list-webhooks-result
- name: ListAppsResult
  property_count: 2
  slug: amazon-amplify-listappsresult
- name: ProductionBranch
  property_count: 3
  slug: amazon-amplify-productionbranch
- name: StartDeploymentRequest
  property_count: 5
  slug: amazon-amplify-start-deployment-request
- name: StartJobRequest
  property_count: 8
  slug: amazon-amplify-start-job-request
- name: TagResourceRequest
  property_count: 2
  slug: amazon-amplify-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-amplify-tag-resource-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-amplify-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-amplify-untag-resource-response
- name: UpdateBranchRequest
  property_count: 20
  slug: amazon-amplify-update-branch-request
- name: UpdateDomainAssociationRequest
  property_count: 7
  slug: amazon-amplify-update-domain-association-request
- name: UpdateWebhookRequest
  property_count: 3
  slug: amazon-amplify-update-webhook-request
- name: UpdateAppRequest
  property_count: 2
  slug: amazon-amplify-updateapprequest
json_structures:
- name: Amazon Amplify App Structure
  property_count: 0
  slug: amazon-amplify-app-structure
- name: Amazon Amplify Branch Structure
  property_count: 0
  slug: amazon-amplify-branch-structure
- name: Amazon Amplify Createapprequest Structure
  property_count: 0
  slug: amazon-amplify-createapprequest-structure
- name: Amazon Amplify Createappresult Structure
  property_count: 0
  slug: amazon-amplify-createappresult-structure
- name: Amazon Amplify Createbranchrequest Structure
  property_count: 0
  slug: amazon-amplify-createbranchrequest-structure
- name: Amazon Amplify Createdomainassociationrequest Structure
  property_count: 0
  slug: amazon-amplify-createdomainassociationrequest-structure
- name: Amazon Amplify Getappresult Structure
  property_count: 0
  slug: amazon-amplify-getappresult-structure
- name: Amazon Amplify Listappsresult Structure
  property_count: 0
  slug: amazon-amplify-listappsresult-structure
- name: Amazon Amplify Productionbranch Structure
  property_count: 0
  slug: amazon-amplify-productionbranch-structure
- name: Amazon Amplify Updateapprequest Structure
  property_count: 0
  slug: amazon-amplify-updateapprequest-structure
jsonld:
- class_count: 0
  name: Amazon Amplify Context
  property_count: 10
  slug: amazon-amplify-context
layout: provider
modified: '2026-06-20'
name: Amazon Amplify
nav: Providers
network: true
overview: 'Amazon Amplify is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Apps API, Amplify Backendenvironments API, Amplify Branches API, and 5 more. Tagged areas include Amazon Web Services, Frontend, Full-Stack, Hosting, and Mobile Development.


  The Amazon Amplify catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Amplify''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, support, and 49 more developer resources.'
plans:
- name: Amazon Amplify Plans Pricing
  plan_count: 9
  slug: amazon-amplify-plans-pricing
- name: Amazon Amplify Price Estimates
  plan_count: 0
  slug: amazon-amplify-price-estimates
random_paper: 5
rate_limits:
- limit_count: 10
  name: Amazon Amplify Rate Limits
  slug: amazon-amplify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Amplify — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-amplify-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Amazon Amplify API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: amazon-amplify-rules
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Amazon Amplify API Rules
  rule_count: 14
  severity_counts:
    error: 5
    hint: 0
    info: 2
    warn: 7
  slug: amazon-amplify-spectral-rules
score:
  band: exemplar
  composite: 78.7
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
    base: 76.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.66
  coverage:
    artifact_dirs: 47
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 83.0
    developer_ergonomics: 75.0
    discoverability: 80.4
    operational_transparency: 78.6
  previous_composite: 78.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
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
screenshot: https://apis.io/screenshots/amazon-amplify/amazon-amplify-2026-07-25T195912.png
security:
- kind: authentication
  name: Amazon Amplify Authentication
  slug: amazon-amplify-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Amplify Domain Security
  slug: amazon-amplify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Amplify Vulnerability Disclosure
  slug: amazon-amplify-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Amplify Trust Center
  slug: amazon-amplify-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: amazon-amplify-deploy-branch
  slug: amazon-amplify-deploy-branch
  url: https://artifacts.apis.io/amazon-amplify/skills/amazon-amplify-deploy-branch.md
- name: amazon-amplify-manual-deploy
  slug: amazon-amplify-manual-deploy
  url: https://artifacts.apis.io/amazon-amplify/skills/amazon-amplify-manual-deploy.md
slug: amazon-amplify
tags:
- Amazon Web Services
- Frontend
- Full-Stack
- Hosting
- Mobile Development
- Web Applications
use_cases:
- description: Automate build and deployment workflows for frontend apps by programmatically managing Amplify apps and branch deployments.
  name: CI/CD Pipeline Automation
- description: Manage development, staging, and production environments as separate branches with independent configurations.
  name: Multi-Environment Management
- description: Provision and configure Amplify hosting environments as part of infrastructure-as-code pipelines using the REST API.
  name: Infrastructure as Code
- description: Integrate Amplify app management into internal developer portals for self-service application deployment and hosting.
  name: Developer Portal Integration
website: https://aws.amazon.com/amplify/
---
