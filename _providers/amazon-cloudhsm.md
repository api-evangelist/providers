---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Amazon CloudHSM Agentic Access
  operation_count: 36
  slug: amazon-cloudhsm-agentic-access
  summary_line: 36 operations · 28 acting
api_count: 9
apis:
- description: API for creating and managing CloudHSM clusters and HSM instances for dedicated hardware-based cryptographic key management.
  name: Amazon CloudHSM API
  slug: amazon-cloudhsm-api
- baseURL: https://cloudhsm.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudhsm Hapg API from Amazon CloudHSM — 5 operation(s) for cloudhsm hapg.
  name: Amazon CloudHSM Cloudhsm Hapg API
  phrasing_intents:
  - id: CreateHapg
    intent: Create a high-availability partition group
    question: How do I create a high-availability partition group for my CloudHSM cluster?
  - id: DeleteHapg
    intent: Delete a high-availability partition group
    question: How do I delete a high-availability partition group?
  - id: DescribeHapg
    intent: Describe a high-availability partition group
    question: What HSMs and status does a high-availability partition group have?
  - id: ListHapgs
    intent: List high-availability partition groups
    question: Which high-availability partition groups exist in my account?
  - id: ModifyHapg
    intent: Modify a high-availability partition group
    question: How do I rename an existing high-availability partition group?
  phrasing_ops: 5
  slug: amazon-cloudhsm-hapg-api
- baseURL: https://cloudhsm.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudhsm Hsm API from Amazon CloudHSM — 5 operation(s) for cloudhsm hsm.
  name: Amazon CloudHSM Cloudhsm Hsm API
  phrasing_intents:
  - id: CreateHsm
    intent: Provision an uninitialized HSM instance
    question: How do I provision a new HSM in my VPC for key storage?
  - id: DeleteHsm
    intent: Delete an HSM instance
    question: How do I remove an HSM I no longer need?
  - id: DescribeHsm
    intent: Get information about an HSM
    question: What is the status and IP of a specific HSM?
  - id: ListHsms
    intent: List all HSMs I provisioned
    question: Which HSM instances have I provisioned?
  - id: ModifyHsm
    intent: Modify an existing HSM
    question: How do I move an existing HSM to a different subnet?
  phrasing_ops: 5
  slug: amazon-cloudhsm-hsm-api
- baseURL: https://cloudhsm.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudhsm Luna Client API from Amazon CloudHSM — 5 operation(s) for cloudhsm luna client.
  name: Amazon CloudHSM Cloudhsm Luna Client API
  phrasing_intents:
  - id: CreateLunaClient
    intent: Create a CloudHSM Classic client
    question: How do I install a new certificate on my HSM client?
  - id: DeleteLunaClient
    intent: Delete a CloudHSM Classic client
    question: How do I remove an HSM client I no longer use?
  - id: DescribeLunaClient
    intent: Describe a CloudHSM Classic client
    question: What certificate and status does a client have?
  - id: ListLunaClients
    intent: List CloudHSM Classic clients
    question: Which HSM clients do I have?
  - id: ModifyLunaClient
    intent: Replace a client's certificate
    question: How do I rotate the certificate on an existing client?
  phrasing_ops: 5
  slug: amazon-cloudhsm-luna-client-api
- baseURL: https://cloudhsm.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudhsm Operations API from Amazon CloudHSM — 2 operation(s) for cloudhsm operations.
  name: Amazon CloudHSM Cloudhsm Operations API
  phrasing_intents:
  - id: CopyBackupToRegion
    intent: Copy a cluster backup to another region
    question: Can I copy a CloudHSM cluster backup to a different AWS region?
  - id: InitializeCluster
    intent: Claim a CloudHSM cluster with its certificate
    question: How do I claim a CloudHSM cluster after signing its certificate?
  - id: GetConfig
    intent: Get client configuration files for partition groups
    question: How do I get the configuration files to connect to my high availability partition groups?
  - id: ListAvailableZones
    intent: List Availability Zones with CloudHSM capacity
    question: Which Availability Zones have capacity for new CloudHSM Classic hardware?
  - id: ModifyBackupAttributes
    intent: Set whether a backup expires
    question: Can I make a backup never expire?
  - id: TagResource
    intent: Tag a CloudHSM cluster
    question: How do I tag a CloudHSM cluster?
  - id: UntagResource
    intent: Remove tags from a CloudHSM cluster
    question: How do I remove tags from a CloudHSM cluster?
  phrasing_ops: 7
  slug: amazon-cloudhsm-operations-api
- baseURL: https://cloudhsm.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudhsm Tag API from Amazon CloudHSM — 3 operation(s) for cloudhsm tag.
  name: Amazon CloudHSM Cloudhsm Tag API
  phrasing_intents:
  - id: AddTagsToResource
    intent: Tag a CloudHSM resource
    question: How do I tag a CloudHSM cluster or HSM with key-value tags?
  - id: ListTagsForResource
    intent: List tags on a CloudHSM resource
    question: What tags are attached to a CloudHSM cluster?
  - id: RemoveTagsFromResource
    intent: Untag a CloudHSM resource
    question: How do I remove tags from a CloudHSM cluster?
  - id: ListTags
    intent: List tags on a CloudHSM cluster
    question: Which tags are on my CloudHSM cluster?
  phrasing_ops: 4
  slug: amazon-cloudhsm-tag-api
- baseURL: https://cloudhsm.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudhsm Backup API from Amazon CloudHSM — 3 operation(s) for cloudhsm backup.
  name: Amazon CloudHSM Cloudhsm Backup API
  phrasing_intents:
  - id: DeleteBackup
    intent: Delete a CloudHSM backup
    question: How do I delete a CloudHSM backup?
  - id: DescribeBackups
    intent: List CloudHSM backups
    question: Which CloudHSM backups do I own?
  - id: RestoreBackup
    intent: Restore a CloudHSM backup
    question: How do I restore a CloudHSM backup that is pending deletion?
  phrasing_ops: 3
  slug: amazon-cloudhsm-backup-api
- baseURL: https://cloudhsm.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudhsm Cluster API from Amazon CloudHSM — 4 operation(s) for cloudhsm cluster.
  name: Amazon CloudHSM Cloudhsm Cluster API
  phrasing_intents:
  - id: CreateCluster
    intent: Create a CloudHSM cluster
    question: How do I create a new hardware security module cluster?
  - id: DeleteCluster
    intent: Delete a CloudHSM cluster
    question: How do I delete a CloudHSM cluster?
  - id: DescribeClusters
    intent: List CloudHSM clusters
    question: Which CloudHSM clusters do I have?
  - id: ModifyCluster
    intent: Change a CloudHSM cluster's HSM type
    question: How do I change the HSM type of an existing cluster?
  phrasing_ops: 4
  slug: amazon-cloudhsm-cluster-api
- baseURL: https://cloudhsm.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Cloudhsm Resource Policy API from Amazon CloudHSM — 3 operation(s) for cloudhsm resource policy.
  name: Amazon CloudHSM Cloudhsm Resource Policy API
  phrasing_intents:
  - id: DeleteResourcePolicy
    intent: Delete a CloudHSM resource policy
    question: How do I stop sharing a CloudHSM cluster by removing its resource policy?
  - id: GetResourcePolicy
    intent: Get a CloudHSM resource policy
    question: What resource policy is attached to my CloudHSM cluster?
  - id: PutResourcePolicy
    intent: Attach a resource policy to a CloudHSM resource
    question: How do I allow another account to restore a backup of my CloudHSM cluster?
  phrasing_ops: 3
  slug: amazon-cloudhsm-resource-policy-api
artifact_total: 81
common:
- group: agent
  href: https://artifacts.apis.io/amazon-cloudhsm/agentic-access/amazon-cloudhsm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-cloudhsm-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/amazon-cloudhsm/rate-limits/amazon-cloudhsm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-cloudhsm-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudhsm/rules/amazon-cloudhsm-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloudhsm-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudhsm/rules/amazon-cloudhsm-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-cloudhsm-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudhsm/json-ld/amazon-cloudhsm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-cloudhsm-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-cloudhsm/vocabulary/amazon-cloudhsm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-cloudhsm-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudhsm/data-model/amazon-cloudhsm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-cloudhsm-data-model.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/cloudhsm/latest/userguide/
- group: other
  href: https://artifacts.apis.io/amazon-cloudhsm/hosts/amazon-cloudhsm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-cloudhsm-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudhsm/vendors/amazon-cloudhsm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-cloudhsm-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-cloudhsm/packages/amazon-cloudhsm-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-cloudhsm-packages.yml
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
- group: auth
  href: https://artifacts.apis.io/amazon-cloudhsm/authentication/amazon-cloudhsm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-cloudhsm-authentication.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudhsm/capabilities/amazon-cloudhsm-capability-edges.yml
  title: Amazon CloudHSM Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-cloudhsm-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudhsm/security/amazon-cloudhsm-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-cloudhsm-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudhsm/security/amazon-cloudhsm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-cloudhsm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudhsm/security/amazon-cloudhsm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-cloudhsm-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/cloudhsm/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/cloudhsm/latest/APIReference/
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
  url: https://aws.amazon.com/blogs/security/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/cloudhsm/
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/aws-cloudhsm
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-cloudhsm/rules/amazon-cloudhsm-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-cloudhsm-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudhsm/vocabulary/amazon-cloudhsm-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-cloudhsm-vocabulary.yaml
- group: build
  href: https://artifacts.apis.io/amazon-cloudhsm/packages/amazon-cloudhsm-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-cloudhsm-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-cloudhsm/well-known/amazon-cloudhsm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-cloudhsm-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-cloudhsm/well-known/amazon-cloudhsm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-cloudhsm-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-cloudhsm/mcp/amazon-cloudhsm-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-cloudhsm-mcp.yml
- group: agent
  href: https://artifacts.apis.io/amazon-cloudhsm/llms/amazon-cloudhsm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-cloudhsm-llms.txt
- group: design
  href: https://artifacts.apis.io/amazon-cloudhsm/conformance/amazon-cloudhsm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-cloudhsm-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudhsm/errors/amazon-cloudhsm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-cloudhsm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-cloudhsm/lifecycle/amazon-cloudhsm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-cloudhsm-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-cloudhsm/terms/amazon-cloudhsm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-cloudhsm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudhsm/privacy/amazon-cloudhsm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-cloudhsm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudhsm/compliance/amazon-cloudhsm-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-cloudhsm-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-cloudhsm/eligibility/amazon-cloudhsm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-cloudhsm-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-cloudhsm/ai-preferences/amazon-cloudhsm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-cloudhsm-ai-preferences.yml
created: '2026-03-16'
description: AWS CloudHSM is a cloud-based hardware security module (HSM) that enables you to manage cryptographic keys on dedicated FIPS 140-2 Level 3 validated, single-tenant HSM instances running within your own VPC for regulatory compliance and data security.
features:
- description: Dedicated single-tenant HSM instances meeting the highest FIPS validation levels.
  name: FIPS 140-2 Level 3 Validated
- description: Complete control over cryptographic keys with no AWS access to key material.
  name: Full Key Control
- description: Add or remove HSMs from clusters as needed, paying only for active resources hourly.
  name: Elastic Capacity
- description: Multi-AZ HSM clusters provide redundancy and automatic failover.
  name: High Availability
- description: Supports PKCS#11, Java JCE, and Microsoft CNG APIs for application integration.
  name: Industry-Standard APIs
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-cloudhsm.png
integrations:
- description: Use CloudHSM keys for Oracle TDE and SQL Server TDE in RDS.
  name: Amazon RDS
- description: Use CloudHSM as a custom key store for AWS KMS operations.
  name: AWS KMS
- description: HSM instances run inside your VPC for network isolation.
  name: Amazon VPC
- description: Control access to HSM cluster management operations.
  name: AWS IAM
- description: Audit HSM management API calls via CloudTrail.
  name: AWS CloudTrail
json_schemas:
- name: AddTagsToResourceRequest
  property_count: 2
  slug: amazon-cloudhsm-add-tags-to-resource-request
- name: CopyBackupToRegionRequest
  property_count: 3
  slug: amazon-cloudhsm-copy-backup-to-region-request
- name: CreateClusterRequest
  property_count: 7
  slug: amazon-cloudhsm-create-cluster-request
- name: CreateClusterResponse
  property_count: 1
  slug: amazon-cloudhsm-create-cluster-response
- name: CreateHsmRequest
  property_count: 8
  slug: amazon-cloudhsm-create-hsm-request
- name: CreateLunaClientRequest
  property_count: 2
  slug: amazon-cloudhsm-create-luna-client-request
- name: DeleteBackupRequest
  property_count: 1
  slug: amazon-cloudhsm-delete-backup-request
- name: DeleteBackupResponse
  property_count: 1
  slug: amazon-cloudhsm-delete-backup-response
- name: DeleteClusterRequest
  property_count: 1
  slug: amazon-cloudhsm-delete-cluster-request
- name: DeleteHapgRequest
  property_count: 1
  slug: amazon-cloudhsm-delete-hapg-request
- name: DeleteResourcePolicyRequest
  property_count: 1
  slug: amazon-cloudhsm-delete-resource-policy-request
- name: DeleteResourcePolicyResponse
  property_count: 2
  slug: amazon-cloudhsm-delete-resource-policy-response
- name: DescribeBackupsRequest
  property_count: 5
  slug: amazon-cloudhsm-describe-backups-request
- name: DescribeBackupsResponse
  property_count: 2
  slug: amazon-cloudhsm-describe-backups-response
- name: DescribeClustersRequest
  property_count: 3
  slug: amazon-cloudhsm-describe-clusters-request
- name: DescribeClustersResponse
  property_count: 2
  slug: amazon-cloudhsm-describe-clusters-response
- name: DescribeHapgRequest
  property_count: 1
  slug: amazon-cloudhsm-describe-hapg-request
- name: DescribeHapgResponse
  property_count: 9
  slug: amazon-cloudhsm-describe-hapg-response
- name: DescribeHsmRequest
  property_count: 2
  slug: amazon-cloudhsm-describe-hsm-request
- name: DescribeHsmResponse
  property_count: 21
  slug: amazon-cloudhsm-describe-hsm-response
- name: DescribeLunaClientRequest
  property_count: 2
  slug: amazon-cloudhsm-describe-luna-client-request
- name: DescribeLunaClientResponse
  property_count: 5
  slug: amazon-cloudhsm-describe-luna-client-response
- name: GetConfigRequest
  property_count: 3
  slug: amazon-cloudhsm-get-config-request
- name: GetResourcePolicyRequest
  property_count: 1
  slug: amazon-cloudhsm-get-resource-policy-request
- name: GetResourcePolicyResponse
  property_count: 1
  slug: amazon-cloudhsm-get-resource-policy-response
- name: InitializeClusterRequest
  property_count: 3
  slug: amazon-cloudhsm-initialize-cluster-request
- name: InitializeClusterResponse
  property_count: 2
  slug: amazon-cloudhsm-initialize-cluster-response
- name: ListHapgsRequest
  property_count: 1
  slug: amazon-cloudhsm-list-hapgs-request
- name: ListHapgsResponse
  property_count: 2
  slug: amazon-cloudhsm-list-hapgs-response
- name: ListHsmsRequest
  property_count: 1
  slug: amazon-cloudhsm-list-hsms-request
- name: ListHsmsResponse
  property_count: 2
  slug: amazon-cloudhsm-list-hsms-response
- name: ListLunaClientsRequest
  property_count: 1
  slug: amazon-cloudhsm-list-luna-clients-request
- name: ListLunaClientsResponse
  property_count: 2
  slug: amazon-cloudhsm-list-luna-clients-response
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-cloudhsm-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-cloudhsm-list-tags-for-resource-response
- name: ListTagsRequest
  property_count: 3
  slug: amazon-cloudhsm-list-tags-request
- name: ListTagsResponse
  property_count: 2
  slug: amazon-cloudhsm-list-tags-response
- name: ModifyBackupAttributesRequest
  property_count: 2
  slug: amazon-cloudhsm-modify-backup-attributes-request
- name: ModifyClusterRequest
  property_count: 3
  slug: amazon-cloudhsm-modify-cluster-request
- name: ModifyHapgRequest
  property_count: 3
  slug: amazon-cloudhsm-modify-hapg-request
- name: ModifyHsmRequest
  property_count: 6
  slug: amazon-cloudhsm-modify-hsm-request
- name: ModifyLunaClientRequest
  property_count: 2
  slug: amazon-cloudhsm-modify-luna-client-request
- name: PutResourcePolicyRequest
  property_count: 2
  slug: amazon-cloudhsm-put-resource-policy-request
- name: PutResourcePolicyResponse
  property_count: 2
  slug: amazon-cloudhsm-put-resource-policy-response
- name: RemoveTagsFromResourceRequest
  property_count: 2
  slug: amazon-cloudhsm-remove-tags-from-resource-request
- name: RestoreBackupRequest
  property_count: 1
  slug: amazon-cloudhsm-restore-backup-request
- name: RestoreBackupResponse
  property_count: 1
  slug: amazon-cloudhsm-restore-backup-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-cloudhsm-untag-resource-request
jsonld:
- class_count: 79
  name: Amazon Cloudhsm Context
  property_count: 97
  slug: amazon-cloudhsm-context
layout: provider
modified: '2026-06-20'
name: Amazon CloudHSM
nav: Providers
network: true
overview: 'Amazon CloudHSM is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Cloudhsm Hapg API, Cloudhsm Hsm API, Cloudhsm Luna Client API, and 6 more. Tagged areas include Amazon Web Services, CloudHSM, Security, Cryptography, and HSM.


  The Amazon CloudHSM catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Amazon CloudHSM''s developer surface includes getting-started guide, authentication, developer portal, documentation, support, engineering blog, developer console, and 42 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 5
  name: Amazon CloudHSM Rate Limits
  slug: amazon-cloudhsm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon CloudHSM API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: amazon-cloudhsm-rules
- authorship: unmarked
  effective_rule_count: 19
  extends: []
  name: Amazon CloudHSM API Rules
  rule_count: 19
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 6
  slug: amazon-cloudhsm-spectral-rules
score:
  band: exemplar
  composite: 72.1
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
    base: 69.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.14
  coverage:
    artifact_dirs: 37
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 81.5
    developer_ergonomics: 79.1
    discoverability: 80.4
    operational_transparency: 64.3
  previous_composite: 72.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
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
screenshot: https://apis.io/screenshots/amazon-cloudhsm/amazon-cloudhsm-2026-07-25T195946.png
security:
- kind: authentication
  name: Amazon CloudHSM Authentication
  slug: amazon-cloudhsm-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon CloudHSM Domain Security
  slug: amazon-cloudhsm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon CloudHSM Vulnerability Disclosure
  slug: amazon-cloudhsm-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon CloudHSM Trust Center
  slug: amazon-cloudhsm-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-cloudhsm
tags:
- Amazon Web Services
- CloudHSM
- Security
- Cryptography
- HSM
- Compliance
use_cases:
- description: Protect sensitive data with hardware-backed encryption keys.
  name: Data Encryption
- description: Manage SSL/TLS certificates and private keys in dedicated HSMs.
  name: SSL/TLS Offloading
- description: Secure private CA keys for organizations issuing their own certificates.
  name: Certificate Authority
- description: Support transparent data encryption (TDE) for Oracle and SQL Server databases.
  name: Database Encryption
- description: Meet PCI DSS, HIPAA, and other regulatory requirements for key management.
  name: Regulatory Compliance
website: https://aws.amazon.com/cloudhsm/
---
