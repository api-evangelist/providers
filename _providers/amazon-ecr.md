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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 1
  name: Amazon ECR Agentic Access
  operation_count: 62
  slug: amazon-ecr-agentic-access
  summary_line: 62 operations · 49 acting · 1 human-in-the-loop
api_count: 10
apis:
- baseURL: https://api.ecr.amazonaws.com
  baseurl_source: declared
  description: The Amazon ECR Amazon Elastic Container Registry (ECR) API API from Amazon ECR — 1 operation(s) for amazon ecr amazon elastic container registry (ecr) api.
  name: Amazon ECR Amazon ECR Amazon Elastic Container Registry (ECR) API
  phrasing_intents:
  - id: BatchGetImage
    intent: Get a repository image's manifest
    question: How do I fetch the manifest of a tagged image in a repository?
  - id: ListImages
    intent: List image IDs in a repository
    question: Which images are tagged versus untagged in my repository?
  - id: PutImage
    intent: Push an image manifest to a repository
    question: How do I upload a new image manifest to a repository?
  - id: CreateRepository
    intent: Create a repository
    question: How do I create a new image repository?
  - id: DeleteRepository
    intent: Delete a repository
    question: How do I delete a repository that still has images in it?
  - id: DescribeRepositories
    intent: Describe image repositories
    question: What repositories exist in my registry?
  phrasing_ops: 6
  slug: amazon-ecr-amazon-ecr-amazon-elastic-container-registry-ecr-api-api
- baseURL: https://api.ecr.amazonaws.com
  baseurl_source: declared
  description: The Ecr Lifecycle Policy API from Amazon ECR — 3 operation(s) for ecr lifecycle policy.
  name: Amazon ECR Ecr Lifecycle Policy API
  phrasing_intents:
  - id: DeleteLifecyclePolicy
    intent: Delete a repository's lifecycle policy
    question: How do I remove the image cleanup policy from a repository?
  - id: GetLifecyclePolicy
    intent: Get a repository's lifecycle policy
    question: What cleanup rules are applied to my ECR repository?
  - id: PutLifecyclePolicy
    intent: Set or update a repository's lifecycle policy
    question: How do I keep only the latest few images in a repository?
  phrasing_ops: 3
  slug: amazon-ecr-lifecycle-policy-api
- baseURL: https://api.ecr.amazonaws.com
  baseurl_source: declared
  description: The Ecr Operations API from Amazon ECR — 29 operation(s) for ecr operations.
  name: Amazon ECR Ecr Operations API
  phrasing_intents:
  - id: CompleteLayerUpload
    intent: Complete an image layer upload
    question: How do I tell ECR the image layer upload finished?
  - id: InitiateLayerUpload
    intent: Start an image layer upload
    question: How do I start uploading a new image layer?
  - id: UploadLayerPart
    intent: Upload an image layer part
    question: How do I upload a chunk of an image layer?
  - id: BatchCheckLayerAvailability
    intent: Check whether image layers already exist
    question: How do I find out which image layers have already been uploaded?
  - id: BatchDeleteImage
    intent: Delete images from a repository
    question: How do I delete an image by tag or digest?
  - id: DescribeImages
    intent: List images in a repository
    question: What images are in my ECR repository?
  - id: BatchGetRepositoryScanningConfiguration
    intent: Get scanning settings for repositories
    question: Which repositories have image scanning configured?
  - id: DescribeImageReplicationStatus
    intent: Check replication status of an image
    question: Has my image been replicated to the destination region?
  phrasing_ops: 35
  slug: amazon-ecr-operations-api
- baseURL: https://api.ecr.amazonaws.com
  baseurl_source: declared
  description: The Ecr Pull Through Cache Rule API from Amazon ECR — 5 operation(s) for ecr pull through cache rule.
  name: Amazon ECR Ecr Pull Through Cache Rule API
  phrasing_intents:
  - id: CreatePullThroughCacheRule
    intent: Create a pull through cache rule
    question: How do I cache images from a public registry into my private ECR registry?
  - id: DeletePullThroughCacheRule
    intent: Delete a pull through cache rule
    question: How do I stop caching images from an upstream registry?
  - id: DescribePullThroughCacheRules
    intent: List pull through cache rules
    question: Which repositories in my registry are using pull through caching?
  - id: UpdatePullThroughCacheRule
    intent: Update a pull through cache rule
    question: How do I change the credentials used for a pull through cache rule?
  - id: ValidatePullThroughCacheRule
    intent: Validate a pull through cache rule
    question: How do I check that a cached registry rule can still authenticate?
  phrasing_ops: 5
  slug: amazon-ecr-pull-through-cache-rule-api
- baseURL: https://api.ecr.amazonaws.com
  baseurl_source: declared
  description: The Ecr Pull Time Update Exclusion API from Amazon ECR — 3 operation(s) for ecr pull time update exclusion.
  name: Amazon ECR Ecr Pull Time Update Exclusion API
  phrasing_intents:
  - id: DeregisterPullTimeUpdateExclusion
    intent: Remove a principal from the pull time exclusion
    question: How do I stop excluding a principal from having its image pull time recorded?
  - id: ListPullTimeUpdateExclusions
    intent: List principals excluded from pull time recording
    question: Which IAM principals are excluded from having their image pull times recorded?
  - id: RegisterPullTimeUpdateExclusion
    intent: Exclude a principal from pull time recording
    question: How do I prevent Amazon ECR from recording the pull time of a particular principal?
  phrasing_ops: 3
  slug: amazon-ecr-pull-time-update-exclusion-api
- baseURL: https://api.ecr.amazonaws.com
  baseurl_source: declared
  description: The Ecr Registry Policy API from Amazon ECR — 3 operation(s) for ecr registry policy.
  name: Amazon ECR Ecr Registry Policy API
  phrasing_intents:
  - id: DeleteRegistryPolicy
    intent: Delete the registry permissions policy
    question: How do I remove the permissions policy from my ECR registry?
  - id: GetRegistryPolicy
    intent: Get the registry permissions policy
    question: What permissions policy is applied to my ECR registry?
  - id: PutRegistryPolicy
    intent: Set the registry permissions policy
    question: How do I allow another AWS account to pull images from my registry?
  phrasing_ops: 3
  slug: amazon-ecr-registry-policy-api
- baseURL: https://api.ecr.amazonaws.com
  baseurl_source: declared
  description: The Ecr Replication Backfill API from Amazon ECR — 3 operation(s) for ecr replication backfill.
  name: Amazon ECR Ecr Replication Backfill API
  phrasing_intents:
  - id: ListReplicationBackfills
    intent: List replication backfills for a registry
    question: Which replication backfills have run on my registry and what is their progress?
  - id: StartReplicationBackfill
    intent: Start a replication backfill to a destination
    question: How do I replicate all existing images in a registry to a destination region?
  - id: StopReplicationBackfill
    intent: Stop an in-progress replication backfill
    question: How do I stop a replication backfill that is still running?
  phrasing_ops: 3
  slug: amazon-ecr-replication-backfill-api
- baseURL: https://api.ecr.amazonaws.com
  baseurl_source: declared
  description: The Ecr Repository Creation Template API from Amazon ECR — 4 operation(s) for ecr repository creation template.
  name: Amazon ECR Ecr Repository Creation Template API
  phrasing_intents:
  - id: CreateRepositoryCreationTemplate
    intent: Create a repository creation template
    question: How do I define default settings for repositories ECR creates on my behalf?
  - id: DeleteRepositoryCreationTemplate
    intent: Delete a repository creation template
    question: How do I remove a repository creation template I no longer need?
  - id: DescribeRepositoryCreationTemplates
    intent: Describe repository creation templates
    question: What default settings do my repository creation templates define?
  - id: UpdateRepositoryCreationTemplate
    intent: Update a repository creation template
    question: How do I change the default lifecycle policy on an existing creation template?
  phrasing_ops: 4
  slug: amazon-ecr-repository-creation-template-api
- baseURL: https://api.ecr.amazonaws.com
  baseurl_source: declared
  description: The Ecr Repository Policy API from Amazon ECR — 3 operation(s) for ecr repository policy.
  name: Amazon ECR Ecr Repository Policy API
  phrasing_intents:
  - id: DeleteRepositoryPolicy
    intent: Delete a repository's access policy
    question: How do I remove the policy that controls who can pull or push to a repository?
  - id: GetRepositoryPolicy
    intent: Get a repository's access policy
    question: What access permissions are set on a repository?
  - id: SetRepositoryPolicy
    intent: Set a repository's access policy
    question: How do I restrict who can pull images from a repository?
  phrasing_ops: 3
  slug: amazon-ecr-repository-policy-api
- baseURL: https://api.ecr.amazonaws.com
  baseurl_source: declared
  description: The Ecr Signing Configuration API from Amazon ECR — 3 operation(s) for ecr signing configuration.
  name: Amazon ECR Ecr Signing Configuration API
  phrasing_intents:
  - id: DeleteSigningConfiguration
    intent: Delete the registry's signing configuration
    question: How do I stop automatic signing of images pushed to my registry?
  - id: GetSigningConfiguration
    intent: Get the registry's signing configuration
    question: What signing rules are currently set up for my registry?
  - id: PutSigningConfiguration
    intent: Create or update the registry's signing configuration
    question: How do I set up automatic signing of pushed images with a signer profile?
  phrasing_ops: 3
  slug: amazon-ecr-signing-configuration-api
arazzos:
- description: Inventory a repository's images, then delete it with a force branch when images remain.
  name: Amazon ECR Decommission Repository
  slug: amazon-ecr-decommission-repository-workflow
- description: Describe a repository, create it only when missing, then seed it with an image manifest.
  name: Amazon ECR Ensure Repository and Seed Image
  slug: amazon-ecr-ensure-repository-and-seed-image-workflow
- description: Describe a repository, list its image IDs with pagination, and fetch image detail.
  name: Amazon ECR Image Inventory
  slug: amazon-ecr-image-inventory-workflow
- description: Create a container repository, confirm it exists, and inspect its current images.
  name: Amazon ECR Provision Repository
  slug: amazon-ecr-provision-repository-workflow
- description: Confirm a repository exists, put an image manifest, then read the image back.
  name: Amazon ECR Publish Image
  slug: amazon-ecr-publish-image-workflow
- description: Page through every repository in a registry following the DescribeRepositories token loop.
  name: Amazon ECR Registry Audit
  slug: amazon-ecr-registry-audit-workflow
artifact_total: 119
collections:
- collection_type: postman
  name: Amazon ECR Amazon Elastic Container Registry (ECR) API
  slug: postman-amazon-ecr
- collection_type: open
  name: Amazon ECR Amazon Elastic Container Registry (ECR) Amazon ECR Amazon Elastic Container Registry (ECR) API API
  slug: open-amazon-ecr-amazon-ecr-amazon-elastic-container-registry-ecr-api-api
- collection_type: open
  name: 'Amazon ECR Amazon Elastic Container Registry (ECR) Amazon ECR Amazon Elastic Container Registry (ECR) API #BatchGetImage API'
  slug: open-amazon-ecr-batchgetimage-api
- collection_type: open
  name: 'Amazon ECR Amazon Elastic Container Registry (ECR) Amazon ECR Amazon Elastic Container Registry (ECR) API #DeleteRepository API'
  slug: open-amazon-ecr-deleterepository-api
- collection_type: open
  name: 'Amazon ECR Amazon Elastic Container Registry (ECR) Amazon ECR Amazon Elastic Container Registry (ECR) API #DescribeRepositories API'
  slug: open-amazon-ecr-describerepositories-api
- collection_type: open
  name: 'Amazon ECR Amazon Elastic Container Registry (ECR) Amazon ECR Amazon Elastic Container Registry (ECR) API #ListImages API'
  slug: open-amazon-ecr-listimages-api
- collection_type: open
  name: 'Amazon ECR Amazon Elastic Container Registry (ECR) Amazon ECR Amazon Elastic Container Registry (ECR) API #PutImage API'
  slug: open-amazon-ecr-putimage-api
- collection_type: open
  name: Amazon ECR Amazon Elastic Container Registry (ECR) API
  slug: open-amazon-ecr
common:
- group: design
  href: https://artifacts.apis.io/amazon-ecr/rules/amazon-ecr-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ecr-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecr/rules/amazon-ecr-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ecr-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecr/rules/amazon-ecr-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ecr-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecr/vocabulary/amazon-ecr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-ecr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecr/data-model/amazon-ecr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-ecr-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-ecr/cli/amazon-ecr-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-ecr-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecr/conventions/amazon-ecr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-ecr-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecr/lifecycle/amazon-ecr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-ecr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecr/errors/amazon-ecr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-ecr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecr/conformance/amazon-ecr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-ecr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-ecr/llms/amazon-ecr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-ecr-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-ecr/well-known/amazon-ecr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-ecr-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-ecr/well-known/amazon-ecr-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-ecr-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-ecr/well-known/amazon-ecr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-ecr-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-ecr/hosts/amazon-ecr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-ecr-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-ecr/integrations/amazon-ecr-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-ecr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-ecr/vendors/amazon-ecr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-ecr-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-ecr/packages/amazon-ecr-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-ecr-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-ecr/packages/amazon-ecr-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-ecr-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/cli/latest/reference/ecr/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: commercial
  href: https://artifacts.apis.io/amazon-ecr/plans/amazon-ecr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-ecr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-ecr/rate-limits/amazon-ecr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-ecr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-ecr/finops/amazon-ecr-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-ecr-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/ecr/
- group: agent
  href: https://artifacts.apis.io/amazon-ecr/agentic-access/amazon-ecr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-ecr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ecr/security/amazon-ecr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-ecr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ecr/security/amazon-ecr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-ecr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ecr/security/amazon-ecr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-ecr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ecr/authentication/amazon-ecr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-ecr-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-ecr/overview
- group: design
  href: https://artifacts.apis.io/amazon-ecr/arazzo/amazon-ecr-decommission-repository-workflow.yml
  title: Amazon ECR Decommission Repository
  type: Arazzo
  url: arazzo/amazon-ecr-decommission-repository-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecr/arazzo/amazon-ecr-ensure-repository-and-seed-image-workflow.yml
  title: Amazon ECR Ensure Repository and Seed Image
  type: Arazzo
  url: arazzo/amazon-ecr-ensure-repository-and-seed-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecr/arazzo/amazon-ecr-image-inventory-workflow.yml
  title: Amazon ECR Image Inventory
  type: Arazzo
  url: arazzo/amazon-ecr-image-inventory-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecr/arazzo/amazon-ecr-provision-repository-workflow.yml
  title: Amazon ECR Provision Repository
  type: Arazzo
  url: arazzo/amazon-ecr-provision-repository-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecr/arazzo/amazon-ecr-publish-image-workflow.yml
  title: Amazon ECR Publish Image
  type: Arazzo
  url: arazzo/amazon-ecr-publish-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecr/arazzo/amazon-ecr-registry-audit-workflow.yml
  title: Amazon ECR Registry Audit
  type: Arazzo
  url: arazzo/amazon-ecr-registry-audit-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/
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
  url: https://aws.amazon.com/support/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aws.amazon.com/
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
  url: https://stackoverflow.com/questions/tagged/amazon-web-services
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-ecr/rules/amazon-ecr-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-ecr-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ecr/vocabulary/amazon-ecr-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-ecr-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-ecr/terms/amazon-ecr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-ecr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-ecr/privacy/amazon-ecr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-ecr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-ecr/compliance/amazon-ecr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-ecr-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-ecr/eligibility/amazon-ecr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-ecr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-ecr/ai-preferences/amazon-ecr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-ecr-ai-preferences.yml
created: '2024-01-15'
description: Amazon Elastic Container Registry (ECR) is a fully managed container registry that makes it easy to store, manage, share, and deploy container images and artifacts. ECR eliminates the need to operate your own container repositories or worry about scaling the underlying infrastructure, and integrates with Amazon ECS and Amazon EKS for simplified development to production workflows.
examples:
- key_count: 3
  name: Amazon ECR Repository Example
  slug: amazon-ecr-repository-example
- key_count: 1
  name: Ecr Openapi Create Repository Response Example
  slug: ecr-openapi-create-repository-response-example
- key_count: 2
  name: Ecr Openapi Describe Repositories Response Example
  slug: ecr-openapi-describe-repositories-response-example
- key_count: 3
  name: Ecr Openapi Repository Example
  slug: ecr-openapi-repository-example
features:
- description: Eliminate the need to operate your own container repositories or worry about scaling infrastructure.
  name: Fully Managed Registry
- description: Automated vulnerability assessment via Amazon Inspector integration for continuous image security.
  name: Image Vulnerability Scanning
- description: Automatically expire and delete images based on rules to reduce storage costs.
  name: Lifecycle Policies
- description: Replicate images to registries in other AWS accounts and regions for availability.
  name: Cross-Account Replication
- description: Store and manage OCI-compliant artifacts including Helm charts and SBOMs.
  name: OCI Artifact Support
- description: Sign and verify container images automatically without additional infrastructure.
  name: Image Signing
- description: Cache upstream public registry images in ECR for reduced egress costs and improved availability.
  name: Pull Through Cache
finops:
- has_sources: true
  method: derived
  name: Amazon ECR Finops
  primary_unit: gb
  service_category: ''
  slug: amazon-ecr-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Natively integrated with ECS for pulling container images to run tasks and services.
  name: Amazon ECS
- description: Authenticate and pull container images from ECR for Kubernetes workloads.
  name: Amazon EKS
- description: Continuous vulnerability scanning of images stored in ECR for security compliance.
  name: Amazon Inspector
- description: Build and push container images to ECR as part of CI/CD build processes.
  name: AWS CodeBuild
- description: Resource-based policies control who can push, pull, and manage images in ECR.
  name: AWS IAM
json_schemas:
- name: CreatePullThroughCacheRuleRequest
  property_count: 7
  slug: amazon-ecr-create-pull-through-cache-rule-request
- name: CreatePullThroughCacheRuleResponse
  property_count: 8
  slug: amazon-ecr-create-pull-through-cache-rule-response
- name: CreateRepositoryCreationTemplateRequest
  property_count: 10
  slug: amazon-ecr-create-repository-creation-template-request
- name: CreateRepositoryCreationTemplateResponse
  property_count: 2
  slug: amazon-ecr-create-repository-creation-template-response
- name: DeleteLifecyclePolicyRequest
  property_count: 2
  slug: amazon-ecr-delete-lifecycle-policy-request
- name: DeleteLifecyclePolicyResponse
  property_count: 4
  slug: amazon-ecr-delete-lifecycle-policy-response
- name: DeletePullThroughCacheRuleResponse
  property_count: 7
  slug: amazon-ecr-delete-pull-through-cache-rule-response
- name: DeleteRegistryPolicyRequest
  property_count: 0
  slug: amazon-ecr-delete-registry-policy-request
- name: DeleteRegistryPolicyResponse
  property_count: 2
  slug: amazon-ecr-delete-registry-policy-response
- name: DeleteRepositoryCreationTemplateResponse
  property_count: 2
  slug: amazon-ecr-delete-repository-creation-template-response
- name: DeleteRepositoryPolicyRequest
  property_count: 2
  slug: amazon-ecr-delete-repository-policy-request
- name: DeleteRepositoryPolicyResponse
  property_count: 3
  slug: amazon-ecr-delete-repository-policy-response
- name: DeleteSigningConfigurationRequest
  property_count: 0
  slug: amazon-ecr-delete-signing-configuration-request
- name: DeleteSigningConfigurationResponse
  property_count: 2
  slug: amazon-ecr-delete-signing-configuration-response
- name: DeregisterPullTimeUpdateExclusionRequest
  property_count: 1
  slug: amazon-ecr-deregister-pull-time-update-exclusion-request
- name: DeregisterPullTimeUpdateExclusionResponse
  property_count: 1
  slug: amazon-ecr-deregister-pull-time-update-exclusion-response
- name: DescribeImageTagsRequest
  property_count: 4
  slug: amazon-ecr-describe-image-tags-request
- name: DescribeImagesRequest
  property_count: 6
  slug: amazon-ecr-describe-images-request
- name: DescribePullThroughCacheRulesRequest
  property_count: 4
  slug: amazon-ecr-describe-pull-through-cache-rules-request
- name: DescribeReplicationBackfillResultsRequest
  property_count: 5
  slug: amazon-ecr-describe-replication-backfill-results-request
- name: DescribeReplicationBackfillResultsResponse
  property_count: 10
  slug: amazon-ecr-describe-replication-backfill-results-response
- name: DescribeRepositoryCreationTemplatesRequest
  property_count: 3
  slug: amazon-ecr-describe-repository-creation-templates-request
- name: DescribeRepositoryCreationTemplatesResponse
  property_count: 3
  slug: amazon-ecr-describe-repository-creation-templates-response
- name: GetLifecyclePolicyPreviewRequest
  property_count: 6
  slug: amazon-ecr-get-lifecycle-policy-preview-request
- name: GetLifecyclePolicyRequest
  property_count: 2
  slug: amazon-ecr-get-lifecycle-policy-request
- name: GetLifecyclePolicyResponse
  property_count: 4
  slug: amazon-ecr-get-lifecycle-policy-response
- name: GetRegistryPolicyRequest
  property_count: 0
  slug: amazon-ecr-get-registry-policy-request
- name: GetRegistryPolicyResponse
  property_count: 2
  slug: amazon-ecr-get-registry-policy-response
- name: GetRepositoryPolicyRequest
  property_count: 2
  slug: amazon-ecr-get-repository-policy-request
- name: GetRepositoryPolicyResponse
  property_count: 3
  slug: amazon-ecr-get-repository-policy-response
- name: GetSigningConfigurationRequest
  property_count: 0
  slug: amazon-ecr-get-signing-configuration-request
- name: GetSigningConfigurationResponse
  property_count: 2
  slug: amazon-ecr-get-signing-configuration-response
- name: ListImageReferrersRequest
  property_count: 6
  slug: amazon-ecr-list-image-referrers-request
- name: ListPullTimeUpdateExclusionsRequest
  property_count: 2
  slug: amazon-ecr-list-pull-time-update-exclusions-request
- name: ListPullTimeUpdateExclusionsResponse
  property_count: 2
  slug: amazon-ecr-list-pull-time-update-exclusions-response
- name: ListReplicationBackfillsRequest
  property_count: 3
  slug: amazon-ecr-list-replication-backfills-request
- name: ListReplicationBackfillsResponse
  property_count: 3
  slug: amazon-ecr-list-replication-backfills-response
- name: PutLifecyclePolicyRequest
  property_count: 3
  slug: amazon-ecr-put-lifecycle-policy-request
- name: PutLifecyclePolicyResponse
  property_count: 3
  slug: amazon-ecr-put-lifecycle-policy-response
- name: PutRegistryPolicyRequest
  property_count: 1
  slug: amazon-ecr-put-registry-policy-request
- name: PutRegistryPolicyResponse
  property_count: 2
  slug: amazon-ecr-put-registry-policy-response
- name: PutSigningConfigurationRequest
  property_count: 1
  slug: amazon-ecr-put-signing-configuration-request
- name: PutSigningConfigurationResponse
  property_count: 1
  slug: amazon-ecr-put-signing-configuration-response
- name: RegisterPullTimeUpdateExclusionRequest
  property_count: 1
  slug: amazon-ecr-register-pull-time-update-exclusion-request
- name: RegisterPullTimeUpdateExclusionResponse
  property_count: 2
  slug: amazon-ecr-register-pull-time-update-exclusion-response
- name: Amazon ECR Repository
  property_count: 12
  slug: amazon-ecr-repository
- name: SetRepositoryPolicyRequest
  property_count: 4
  slug: amazon-ecr-set-repository-policy-request
- name: SetRepositoryPolicyResponse
  property_count: 3
  slug: amazon-ecr-set-repository-policy-response
- name: StartReplicationBackfillRequest
  property_count: 2
  slug: amazon-ecr-start-replication-backfill-request
- name: StartReplicationBackfillResponse
  property_count: 5
  slug: amazon-ecr-start-replication-backfill-response
- name: StopReplicationBackfillRequest
  property_count: 2
  slug: amazon-ecr-stop-replication-backfill-request
- name: StopReplicationBackfillResponse
  property_count: 5
  slug: amazon-ecr-stop-replication-backfill-response
- name: UpdatePullThroughCacheRuleRequest
  property_count: 4
  slug: amazon-ecr-update-pull-through-cache-rule-request
- name: UpdateRepositoryCreationTemplateRequest
  property_count: 10
  slug: amazon-ecr-update-repository-creation-template-request
- name: ValidatePullThroughCacheRuleResponse
  property_count: 8
  slug: amazon-ecr-validate-pull-through-cache-rule-response
- name: CreateRepositoryResponse
  property_count: 1
  slug: ecr-openapi-create-repository-response
- name: DescribeRepositoriesResponse
  property_count: 2
  slug: ecr-openapi-describe-repositories-response
- name: Repository
  property_count: 8
  slug: ecr-openapi-repository
json_structures:
- name: Amazon ECR Repository Structure
  property_count: 12
  slug: amazon-ecr-repository-structure
- name: Ecr Openapi Create Repository Response Structure
  property_count: 1
  slug: ecr-openapi-create-repository-response-structure
- name: Ecr Openapi Describe Repositories Response Structure
  property_count: 2
  slug: ecr-openapi-describe-repositories-response-structure
- name: Ecr Openapi Repository Structure
  property_count: 8
  slug: ecr-openapi-repository-structure
jsonld:
- class_count: 4
  name: Amazon Ecr Context
  property_count: 22
  slug: amazon-ecr-context
layout: provider
modified: '2026-09-16'
name: Amazon ECR
nav: Providers
network: true
overview: 'Amazon ECR is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Amazon ECR Amazon Elastic Container Registry (ECR) API, Ecr Lifecycle Policy API, Ecr Operations API, and 7 more. Tagged areas include Amazon Web Services, Container Images, Container Registry, Containers, and Docker.


  The Amazon ECR catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon ECR''s developer surface includes CLI, API reference, getting-started guide, authentication, developer portal, documentation, support, and 57 more developer resources.'
plans:
- name: Amazon ECR Plans Pricing
  plan_count: 4
  slug: amazon-ecr-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 8
  name: Amazon ECR Rate Limits
  slug: amazon-ecr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon ECR — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-ecr-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Amazon ECR API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 2
  slug: amazon-ecr-rules
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Amazon ECR API Rules
  rule_count: 33
  severity_counts:
    error: 11
    hint: 0
    info: 5
    warn: 17
  slug: amazon-ecr-spectral-rules
score:
  band: exemplar
  composite: 77.8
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
    base: 75.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.82
  coverage:
    artifact_dirs: 47
    catalog_earned: 85.0
    catalog_earned_first_party: 24.0
    catalog_gap: 30.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 83.0
    developer_ergonomics: 80.2
    discoverability: 76.8
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 77.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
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
screenshot: https://apis.io/screenshots/amazon-ecr/amazon-ecr-2026-06-20T171634.png
security:
- kind: authentication
  name: Amazon ECR Authentication
  slug: amazon-ecr-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon ECR Domain Security
  slug: amazon-ecr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon ECR Vulnerability Disclosure
  slug: amazon-ecr-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon ECR Trust Center
  slug: amazon-ecr-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-ecr
tags:
- Amazon Web Services
- Container Images
- Container Registry
- Containers
- Docker
- ECR
- OCI
use_cases:
- description: Store container images in ECR and deploy to ECS or EKS as part of automated pipelines.
  name: CI/CD Pipeline Integration
- description: Automated vulnerability scanning and image signing for security-compliant container deployments.
  name: Security and Compliance
- description: Replicate images across regions for low-latency pulls and improved resilience.
  name: Multi-Region Deployments
- description: Store Helm charts as OCI artifacts for Kubernetes application deployment management.
  name: Helm Chart Repository
- description: Manage image retention policies to keep registries clean and reduce storage costs.
  name: Image Lifecycle Management
website: https://aws.amazon.com/ecr/
---
