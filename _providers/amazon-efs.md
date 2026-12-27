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
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Amazon EFS Agentic Access
  operation_count: 31
  slug: amazon-efs-agentic-access
  summary_line: 31 operations · 20 acting
api_count: 6
apis:
- baseURL: https://elasticfilesystem.amazonaws.com
  baseurl_source: declared
  description: The Mount Targets API from Amazon EFS — 1 operation(s) for mount targets.
  name: Amazon EFS Mount Targets API
  phrasing_intents:
  - id: CreateMountTarget
    intent: Create a mount target for a file system
    question: How do I mount an EFS file system on EC2 instances in a subnet?
  - id: DescribeMountTargets
    intent: List mount targets for a file system
    question: Which mount targets exist for my EFS file system?
  - id: DeleteMountTarget
    intent: Delete a mount target
    question: How do I remove a mount target so EC2 instances can no longer access the file system over it?
  phrasing_ops: 3
  slug: amazon-efs-mount-targets-api
- baseURL: https://elasticfilesystem.amazonaws.com
  baseurl_source: declared
  description: The Filesystems API from Amazon EFS — 2 operation(s) for filesystems.
  name: Amazon EFS Filesystems API
  phrasing_intents:
  - id: CreateFileSystem
    intent: Create an EFS file system
    question: How do I create a new EFS file system with a creation token?
  - id: DescribeFileSystems
    intent: List or describe EFS file systems
    question: Which EFS file systems do I own in this region?
  - id: DeleteFileSystem
    intent: Delete an EFS file system
    question: How do I permanently delete an EFS file system?
  - id: UpdateFileSystem
    intent: Change a file system's throughput mode
    question: How do I change the throughput mode of an existing file system?
  - id: DescribeReplicationConfigurations
    intent: List EFS replication configurations
    question: Which file systems have replication configurations?
  phrasing_ops: 5
  slug: amazon-efs-filesystems-api
- baseURL: https://elasticfilesystem.amazonaws.com
  baseurl_source: declared
  description: The Efs Access Points API from Amazon EFS — 2 operation(s) for efs access points.
  name: Amazon EFS Efs Access Points API
  phrasing_intents:
  - id: CreateAccessPoint
    intent: Create an EFS access point
    question: How do I create an access point so applications connect through a user and group?
  - id: DescribeAccessPoints
    intent: List or describe EFS access points
    question: How do I see all access points on an EFS file system?
  - id: DeleteAccessPoint
    intent: Delete an EFS access point
    question: How do I remove an access point so new clients can't connect?
  phrasing_ops: 3
  slug: amazon-efs-access-points-api
- baseURL: https://elasticfilesystem.amazonaws.com
  baseurl_source: declared
  description: The Efs Operations API from Amazon EFS — 9 operation(s) for efs operations.
  name: Amazon EFS Efs Operations API
  phrasing_intents:
  - id: CreateReplicationConfiguration
    intent: Replicate an EFS file system
    question: How do I set up replication from one EFS file system to another?
  - id: DeleteReplicationConfiguration
    intent: Stop replicating an EFS file system
    question: How do I end replication from a source file system?
  - id: CreateTags
    intent: Tag an EFS file system
    question: How do I add tags to an EFS file system?
  - id: DeleteTags
    intent: Remove tags from an EFS file system
    question: How do I remove tags from an EFS file system?
  - id: DescribeAccountPreferences
    intent: Get account preferences for EFS
    question: Which EFS resource ID format is my account set to use?
  - id: PutAccountPreferences
    intent: Set EFS resource ID format
    question: Can I choose between long and short EFS resource IDs?
  - id: DescribeBackupPolicy
    intent: Get a file system's backup policy
    question: Is automatic backup turned on for my EFS file system?
  - id: PutBackupPolicy
    intent: Turn automatic backup on or off
    question: How do I start automatic backups for a file system?
  phrasing_ops: 14
  slug: amazon-efs-operations-api
- baseURL: https://elasticfilesystem.amazonaws.com
  baseurl_source: declared
  description: The Efs Policy API from Amazon EFS — 1 operation(s) for efs policy.
  name: Amazon EFS Efs Policy API
  phrasing_intents:
  - id: DeleteFileSystemPolicy
    intent: Remove a file system's access policy
    question: How do I reset a file system's policy back to the default?
  - id: DescribeFileSystemPolicy
    intent: Get a file system's access policy
    question: What access policy is attached to my EFS file system?
  - id: PutFileSystemPolicy
    intent: Set a file system's access policy
    question: How do I attach a resource-based policy to an EFS file system?
  phrasing_ops: 3
  slug: amazon-efs-policy-api
- baseURL: https://elasticfilesystem.amazonaws.com
  baseurl_source: declared
  description: The Efs Resource Tags API from Amazon EFS — 1 operation(s) for efs resource tags.
  name: Amazon EFS Efs Resource Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on an EFS resource
    question: What tags are attached to an EFS file system or access point?
  - id: TagResource
    intent: Tag an EFS resource
    question: How do I add a tag to an EFS file system or access point?
  - id: UntagResource
    intent: Remove tags from an EFS resource
    question: How do I remove a tag from an EFS file system or access point?
  phrasing_ops: 3
  slug: amazon-efs-resource-tags-api
arazzos:
- description: Confirm a file system has no mount targets, then delete the file system.
  name: Amazon EFS Decommission File System
  slug: amazon-efs-decommission-file-system-workflow
- description: Look up a file system by creation token and create it only if it does not already exist.
  name: Amazon EFS Find or Create File System
  slug: amazon-efs-find-or-create-file-system-workflow
- description: Describe a file system and enumerate its mount targets to audit its network topology.
  name: Amazon EFS Inspect File System Topology
  slug: amazon-efs-inspect-file-system-topology-workflow
- description: Create a file system, wait until available, then attach mount targets in two Availability Zones.
  name: Amazon EFS Multi-AZ Mount Targets
  slug: amazon-efs-multi-az-mount-targets-workflow
- description: Create an EFS file system, wait for it to become available, then attach a mount target.
  name: Amazon EFS Provision File System
  slug: amazon-efs-provision-file-system-workflow
- description: Verify a file system is available, create a mount target, then poll until the mount target is available.
  name: Amazon EFS Provision Mount Target
  slug: amazon-efs-provision-mount-target-workflow
artifact_total: 74
collections:
- collection_type: postman
  name: Amazon EFS Amazon Elastic File System (EFS) API
  slug: postman-amazon-efs
- collection_type: open
  name: Amazon EFS Amazon Elastic File System (EFS) 2015 02 01 API
  slug: open-amazon-efs-2015-02-01-api
- collection_type: open
  name: Amazon EFS Amazon Elastic File System (EFS) API
  slug: open-amazon-efs
common:
- group: design
  href: https://artifacts.apis.io/amazon-efs/rules/amazon-efs-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-efs-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-efs/rules/amazon-efs-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-efs-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-efs/rules/amazon-efs-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-efs-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-efs/vocabulary/amazon-efs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-efs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-efs/data-model/amazon-efs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-efs-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-efs/cli/amazon-efs-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-efs-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-efs/conventions/amazon-efs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-efs-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-efs/conventions/amazon-efs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-efs-conventions.yml
- group: operate
  href: https://artifacts.apis.io/amazon-efs/lifecycle/amazon-efs-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/amazon-efs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-efs/lifecycle/amazon-efs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-efs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-efs/errors/amazon-efs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-efs-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-efs/errors/amazon-efs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-efs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-efs/conformance/amazon-efs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-efs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-efs/llms/amazon-efs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-efs-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-efs/well-known/amazon-efs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-efs-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-efs/well-known/amazon-efs-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-efs-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-efs/well-known/amazon-efs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-efs-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-efs/hosts/amazon-efs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-efs-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-efs/vendors/amazon-efs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-efs-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-efs/packages/amazon-efs-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-efs-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-efs/packages/amazon-efs-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-efs-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-efs/plans/amazon-efs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-efs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-efs/rate-limits/amazon-efs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-efs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-efs/finops/amazon-efs-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-efs-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-efs/capabilities/amazon-efs-capability-edges.yml
  title: Amazon EFS Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-efs-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/efs/
- group: agent
  href: https://artifacts.apis.io/amazon-efs/agentic-access/amazon-efs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-efs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-efs/security/amazon-efs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-efs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-efs/security/amazon-efs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-efs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-efs/security/amazon-efs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-efs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-efs/authentication/amazon-efs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-efs-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-efs/overview
- group: design
  href: https://artifacts.apis.io/amazon-efs/arazzo/amazon-efs-decommission-file-system-workflow.yml
  title: Amazon EFS Decommission File System
  type: Arazzo
  url: arazzo/amazon-efs-decommission-file-system-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-efs/arazzo/amazon-efs-find-or-create-file-system-workflow.yml
  title: Amazon EFS Find or Create File System
  type: Arazzo
  url: arazzo/amazon-efs-find-or-create-file-system-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-efs/arazzo/amazon-efs-inspect-file-system-topology-workflow.yml
  title: Amazon EFS Inspect File System Topology
  type: Arazzo
  url: arazzo/amazon-efs-inspect-file-system-topology-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-efs/arazzo/amazon-efs-multi-az-mount-targets-workflow.yml
  title: Amazon EFS Multi-AZ Mount Targets
  type: Arazzo
  url: arazzo/amazon-efs-multi-az-mount-targets-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-efs/arazzo/amazon-efs-provision-file-system-workflow.yml
  title: Amazon EFS Provision File System
  type: Arazzo
  url: arazzo/amazon-efs-provision-file-system-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-efs/arazzo/amazon-efs-provision-mount-target-workflow.yml
  title: Amazon EFS Provision Mount Target
  type: Arazzo
  url: arazzo/amazon-efs-provision-mount-target-workflow.yml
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
  href: https://artifacts.apis.io/amazon-efs/rules/amazon-efs-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-efs-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-efs/vocabulary/amazon-efs-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-efs-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-efs/terms/amazon-efs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-efs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-efs/compliance/amazon-efs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-efs-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-efs/eligibility/amazon-efs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-efs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-efs/ai-preferences/amazon-efs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-efs-ai-preferences.yml
created: '2024-01-15'
description: Amazon Elastic File System (EFS) provides a simple, serverless, set-and-forget elastic file system for use with AWS cloud services and on-premises resources. EFS is built to scale on demand to petabytes without disrupting applications, growing and shrinking automatically as you add and remove files.
examples:
- key_count: 3
  name: Amazon EFS Filesystem Example
  slug: amazon-efs-filesystem-example
- key_count: 3
  name: Efs Openapi Describe File Systems Response Example
  slug: efs-openapi-describe-file-systems-response-example
- key_count: 3
  name: Efs Openapi File System Example
  slug: efs-openapi-file-system-example
- key_count: 3
  name: Efs Openapi Mount Target Example
  slug: efs-openapi-mount-target-example
features:
- description: Automatically grows and shrinks as you add and remove files with no provisioning required.
  name: Elastic Scalability
- description: Standard, Infrequent Access, and Archive storage classes with automatic lifecycle management.
  name: Multiple Storage Classes
- description: Data automatically replicated across multiple Availability Zones for 99.999999999% durability.
  name: Multi-AZ Replication
- description: Thousands of EC2 instances and Lambda functions can access the same file system simultaneously.
  name: Concurrent Access
- description: Application-specific entry points with customized directory access and POSIX permissions.
  name: EFS Access Points
- description: Centralized backup management for EFS file systems with policy-based retention.
  name: AWS Backup Integration
finops:
- has_sources: true
  method: derived
  name: Amazon EFS Finops
  primary_unit: gb
  service_category: ''
  slug: amazon-efs-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Mount EFS file systems on EC2 instances using the NFS protocol.
  name: Amazon EC2
- description: Provide persistent shared storage for ECS tasks with EFS volume drivers.
  name: Amazon ECS
- description: Use the Amazon EFS CSI driver to mount EFS file systems as Kubernetes persistent volumes.
  name: Amazon EKS
- description: Access EFS file systems from Lambda functions for shared data storage and large model loading.
  name: AWS Lambda
- description: Automated backup of EFS file systems with centralized policy management.
  name: AWS Backup
json_schemas:
- name: AccessPointDescription
  property_count: 10
  slug: amazon-efs-access-point-description
- name: CreateAccessPointRequest
  property_count: 5
  slug: amazon-efs-create-access-point-request
- name: DeleteAccessPointRequest
  property_count: 1
  slug: amazon-efs-delete-access-point-request
- name: DeleteFileSystemPolicyRequest
  property_count: 1
  slug: amazon-efs-delete-file-system-policy-request
- name: DeleteReplicationConfigurationRequest
  property_count: 2
  slug: amazon-efs-delete-replication-configuration-request
- name: DescribeAccessPointsRequest
  property_count: 4
  slug: amazon-efs-describe-access-points-request
- name: DescribeAccessPointsResponse
  property_count: 2
  slug: amazon-efs-describe-access-points-response
- name: DescribeFileSystemPolicyRequest
  property_count: 1
  slug: amazon-efs-describe-file-system-policy-request
- name: DescribeTagsRequest
  property_count: 3
  slug: amazon-efs-describe-tags-request
- name: FileSystemPolicyDescription
  property_count: 2
  slug: amazon-efs-file-system-policy-description
- name: FileSystemProtectionDescription
  property_count: 1
  slug: amazon-efs-file-system-protection-description
- name: Amazon EFS FileSystem
  property_count: 17
  slug: amazon-efs-filesystem
- name: ListTagsForResourceRequest
  property_count: 3
  slug: amazon-efs-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 2
  slug: amazon-efs-list-tags-for-resource-response
- name: PutFileSystemPolicyRequest
  property_count: 3
  slug: amazon-efs-put-file-system-policy-request
- name: PutLifecycleConfigurationRequest
  property_count: 2
  slug: amazon-efs-put-lifecycle-configuration-request
- name: ReplicationConfigurationDescription
  property_count: 7
  slug: amazon-efs-replication-configuration-description
- name: TagResourceRequest
  property_count: 2
  slug: amazon-efs-tag-resource-request
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-efs-untag-resource-request
- name: UpdateFileSystemProtectionRequest
  property_count: 2
  slug: amazon-efs-update-file-system-protection-request
- name: DescribeFileSystemsResponse
  property_count: 3
  slug: efs-openapi-describe-file-systems-response
- name: FileSystem
  property_count: 15
  slug: efs-openapi-file-system
- name: MountTarget
  property_count: 9
  slug: efs-openapi-mount-target
json_structures:
- name: Amazon EFS Filesystem Structure
  property_count: 17
  slug: amazon-efs-filesystem-structure
- name: Efs Openapi Describe File Systems Response Structure
  property_count: 3
  slug: efs-openapi-describe-file-systems-response-structure
- name: Efs Openapi File System Structure
  property_count: 15
  slug: efs-openapi-file-system-structure
- name: Efs Openapi Mount Target Structure
  property_count: 9
  slug: efs-openapi-mount-target-structure
jsonld:
- class_count: 4
  name: Amazon Efs Context
  property_count: 30
  slug: amazon-efs-context
layout: provider
modified: '2026-09-16'
name: Amazon EFS
nav: Providers
network: true
overview: 'Amazon EFS is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Mount Targets API, Filesystems API, Efs Access Points API, and 3 more. Tagged areas include Amazon Web Services, EFS, Elastic File System, File Storage, and NFS.


  The Amazon EFS catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon EFS''s developer surface includes CLI, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 58 more developer resources.'
plans:
- name: Amazon EFS Plans Pricing
  plan_count: 3
  slug: amazon-efs-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 6
  name: Amazon EFS Rate Limits
  slug: amazon-efs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon EFS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-efs-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Amazon EFS API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: amazon-efs-rules
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Amazon EFS API Rules
  rule_count: 34
  severity_counts:
    error: 11
    hint: 0
    info: 4
    warn: 19
  slug: amazon-efs-spectral-rules
score:
  band: exemplar
  composite: 79.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 76.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.93
  coverage:
    artifact_dirs: 46
    catalog_earned: 85.0
    catalog_earned_first_party: 24.0
    catalog_gap: 30.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 86.7
    developer_ergonomics: 80.2
    discoverability: 76.8
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 79.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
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
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-efs/amazon-efs-2026-06-20T171636.png
security:
- kind: authentication
  name: Amazon EFS Authentication
  slug: amazon-efs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon EFS Domain Security
  slug: amazon-efs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon EFS Vulnerability Disclosure
  slug: amazon-efs-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon EFS Trust Center
  slug: amazon-efs-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-efs
tags:
- Amazon Web Services
- EFS
- Elastic File System
- File Storage
- NFS
- Serverless
- Storage
use_cases:
- description: Persistent shared storage for containerized applications running on ECS or EKS.
  name: Containerized Application Storage
- description: Shared training data storage accessible simultaneously by multiple compute instances.
  name: Machine Learning
- description: Shared file storage for web servers and CMS platforms requiring concurrent file access.
  name: Content Management
- description: Centralized code and configuration storage accessible by development teams and CI/CD pipelines.
  name: DevOps and Code Sharing
- description: High-throughput shared storage for analytics workloads requiring parallel data access.
  name: Big Data Analytics
website: https://aws.amazon.com/efs/
---
