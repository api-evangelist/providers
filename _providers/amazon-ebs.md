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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Amazon EBS Agentic Access
  operation_count: 7
  slug: amazon-ebs-agentic-access
  summary_line: 7 operations · 5 acting
api_count: 2
apis:
- baseURL: https://ebs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Amazon EBS Amazon Elastic Block Store (EBS) API API from Amazon EBS — 1 operation(s) for amazon ebs amazon elastic block store (ebs) api.
  name: Amazon EBS Amazon EBS Amazon Elastic Block Store (EBS) API
  phrasing_intents:
  - id: CompleteSnapshot
    intent: Seal and complete an EBS snapshot
    question: How do I finish an EBS snapshot after writing all its blocks?
  - id: StartSnapshot
    intent: Create a new EBS snapshot
    question: How do I create a new Amazon EBS snapshot of a volume?
  - id: ListChangedBlocks
    intent: Compare two snapshots for changed blocks
    question: Which blocks differ between two snapshots of the same volume?
  phrasing_ops: 3
  slug: amazon-ebs-amazon-ebs-amazon-elastic-block-store-ebs-api-api
- baseURL: https://ebs.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Ebs Blocks API from Amazon EBS — 2 operation(s) for ebs blocks.
  name: Amazon EBS Ebs Blocks API
  phrasing_intents:
  - id: GetSnapshotBlock
    intent: Read a block of data from a snapshot
    question: How do I read the raw data stored in one block of an EBS snapshot?
  - id: PutSnapshotBlock
    intent: Write a block of data to a snapshot
    question: How do I write a block of data to an EBS snapshot?
  - id: ListSnapshotBlocks
    intent: List the blocks in a snapshot
    question: Which blocks make up an EBS snapshot?
  phrasing_ops: 3
  slug: amazon-ebs-blocks-api
arazzos:
- description: Snapshot a source volume, confirm it, then create a clone volume from it.
  name: Amazon EBS Clone Volume via Snapshot
  slug: amazon-ebs-clone-volume-via-snapshot-workflow
- description: Detach an EBS volume from its instance, confirm it, then delete it.
  name: Amazon EBS Detach and Delete Volume
  slug: amazon-ebs-detach-and-delete-volume-workflow
- description: Page through EBS volumes and snapshots to build a storage inventory.
  name: Amazon EBS Inventory Volumes and Snapshots
  slug: amazon-ebs-inventory-volumes-and-snapshots-workflow
- description: Create an EBS volume, confirm it is available, then attach it to an instance.
  name: Amazon EBS Provision and Attach Volume
  slug: amazon-ebs-provision-and-attach-volume-workflow
- description: Locate a snapshot, create a volume from it, and attach the volume.
  name: Amazon EBS Restore Volume from Snapshot
  slug: amazon-ebs-restore-volume-from-snapshot-workflow
- description: Take a snapshot of an EBS volume and confirm the snapshot is visible.
  name: Amazon EBS Snapshot and Verify Volume
  slug: amazon-ebs-snapshot-and-verify-volume-workflow
artifact_total: 59
collections:
- collection_type: postman
  name: Amazon EBS Amazon Elastic Block Store (EBS) API
  slug: postman-amazon-ebs
- collection_type: open
  name: Amazon EBS Amazon Elastic Block Store (EBS) Amazon EBS Amazon Elastic Block Store (EBS) API API
  slug: open-amazon-ebs-amazon-ebs-amazon-elastic-block-store-ebs-api-api
- collection_type: open
  name: 'Amazon EBS Amazon Elastic Block Store (EBS) Amazon EBS Amazon Elastic Block Store (EBS) API #AttachVolume API'
  slug: open-amazon-ebs-attachvolume-api
- collection_type: open
  name: 'Amazon EBS Amazon Elastic Block Store (EBS) Amazon EBS Amazon Elastic Block Store (EBS) API #CreateSnapshot API'
  slug: open-amazon-ebs-createsnapshot-api
- collection_type: open
  name: 'Amazon EBS Amazon Elastic Block Store (EBS) Amazon EBS Amazon Elastic Block Store (EBS) API #DeleteVolume API'
  slug: open-amazon-ebs-deletevolume-api
- collection_type: open
  name: 'Amazon EBS Amazon Elastic Block Store (EBS) Amazon EBS Amazon Elastic Block Store (EBS) API #DescribeSnapshots API'
  slug: open-amazon-ebs-describesnapshots-api
- collection_type: open
  name: 'Amazon EBS Amazon Elastic Block Store (EBS) Amazon EBS Amazon Elastic Block Store (EBS) API #DetachVolume API'
  slug: open-amazon-ebs-detachvolume-api
- collection_type: open
  name: Amazon EBS Amazon Elastic Block Store (EBS) API
  slug: open-amazon-ebs
common:
- group: design
  href: https://artifacts.apis.io/amazon-ebs/rules/amazon-ebs-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ebs-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ebs/rules/amazon-ebs-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ebs-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ebs/rules/amazon-ebs-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-ebs-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ebs/vocabulary/amazon-ebs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-ebs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-ebs/data-model/amazon-ebs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-ebs-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-ebs/cli/amazon-ebs-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-ebs-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-ebs/conventions/amazon-ebs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-ebs-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-ebs/conventions/amazon-ebs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-ebs-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-ebs/lifecycle/amazon-ebs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-ebs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-ebs/errors/amazon-ebs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-ebs-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amazon-ebs/errors/amazon-ebs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-ebs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-ebs/conformance/amazon-ebs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-ebs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-ebs/llms/amazon-ebs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-ebs-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-ebs/well-known/amazon-ebs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-ebs-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-ebs/well-known/amazon-ebs-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-ebs-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-ebs/well-known/amazon-ebs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-ebs-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-ebs/hosts/amazon-ebs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-ebs-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-ebs/integrations/amazon-ebs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-ebs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-ebs/vendors/amazon-ebs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-ebs-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-ebs/packages/amazon-ebs-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-ebs-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-ebs/packages/amazon-ebs-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-ebs-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-ebs/plans/amazon-ebs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-ebs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-ebs/rate-limits/amazon-ebs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-ebs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-ebs/finops/amazon-ebs-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-ebs-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-ebs/capabilities/amazon-ebs-capability-edges.yml
  title: Amazon EBS Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-ebs-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/ebs/
- group: agent
  href: https://artifacts.apis.io/amazon-ebs/agentic-access/amazon-ebs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-ebs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ebs/security/amazon-ebs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-ebs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ebs/security/amazon-ebs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-ebs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ebs/security/amazon-ebs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-ebs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-ebs/authentication/amazon-ebs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-ebs-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-ebs/overview
- group: design
  href: https://artifacts.apis.io/amazon-ebs/arazzo/amazon-ebs-clone-volume-via-snapshot-workflow.yml
  title: Amazon EBS Clone Volume via Snapshot
  type: Arazzo
  url: arazzo/amazon-ebs-clone-volume-via-snapshot-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ebs/arazzo/amazon-ebs-detach-and-delete-volume-workflow.yml
  title: Amazon EBS Detach and Delete Volume
  type: Arazzo
  url: arazzo/amazon-ebs-detach-and-delete-volume-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ebs/arazzo/amazon-ebs-inventory-volumes-and-snapshots-workflow.yml
  title: Amazon EBS Inventory Volumes and Snapshots
  type: Arazzo
  url: arazzo/amazon-ebs-inventory-volumes-and-snapshots-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ebs/arazzo/amazon-ebs-provision-and-attach-volume-workflow.yml
  title: Amazon EBS Provision and Attach Volume
  type: Arazzo
  url: arazzo/amazon-ebs-provision-and-attach-volume-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ebs/arazzo/amazon-ebs-restore-volume-from-snapshot-workflow.yml
  title: Amazon EBS Restore Volume from Snapshot
  type: Arazzo
  url: arazzo/amazon-ebs-restore-volume-from-snapshot-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-ebs/arazzo/amazon-ebs-snapshot-and-verify-volume-workflow.yml
  title: Amazon EBS Snapshot and Verify Volume
  type: Arazzo
  url: arazzo/amazon-ebs-snapshot-and-verify-volume-workflow.yml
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
  href: https://artifacts.apis.io/amazon-ebs/rules/amazon-ebs-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-ebs-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-ebs/vocabulary/amazon-ebs-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-ebs-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-ebs/terms/amazon-ebs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-ebs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-ebs/privacy/amazon-ebs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-ebs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-ebs/compliance/amazon-ebs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-ebs-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-ebs/eligibility/amazon-ebs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-ebs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-ebs/ai-preferences/amazon-ebs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-ebs-ai-preferences.yml
created: '2024-01-15'
description: Amazon Elastic Block Store (EBS) provides persistent block storage volumes for use with Amazon EC2 instances. EBS volumes are highly available and reliable storage volumes that can be attached to any running instance in the same Availability Zone, offering consistent and low-latency performance for workloads that require persistent storage.
examples:
- key_count: 3
  name: Amazon EBS Volume Example
  slug: amazon-ebs-volume-example
- key_count: 2
  name: Ebs Openapi Describe Volumes Result Example
  slug: ebs-openapi-describe-volumes-result-example
- key_count: 3
  name: Ebs Openapi Volume Example
  slug: ebs-openapi-volume-example
features:
- description: Choose from gp3, gp2, io2, io1, st1, sc1, and io2 Block Express volumes optimized for different workloads.
  name: Multiple Volume Types
- description: Point-in-time backups stored in Amazon S3 for disaster recovery, migration, and data sharing.
  name: EBS Snapshots
- description: AES-256 encryption at rest and in transit using AWS KMS customer-managed or AWS-managed keys.
  name: Encryption
- description: Dynamically modify volume size, performance, and type without detaching from instances.
  name: Elastic Volumes
- description: Automate snapshot creation, retention, deletion, and cross-account sharing with policy-based management.
  name: Data Lifecycle Manager
- description: Attach a single io2 volume to up to 16 EC2 instances simultaneously for high availability.
  name: Multi-Attach
finops:
- has_sources: true
  method: derived
  name: Amazon EBS Finops
  primary_unit: dsu-hour per snapshot per availability zone
  service_category: ''
  slug: amazon-ebs-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Attach EBS volumes to EC2 instances in the same Availability Zone for persistent storage.
  name: Amazon EC2
- description: Automate snapshot management and cross-account data sharing policies.
  name: Amazon Data Lifecycle Manager
- description: Centralized backup management for EBS volumes with configurable retention and compliance.
  name: AWS Backup
- description: Manage encryption keys for EBS volumes and snapshots.
  name: AWS Key Management Service
- description: Monitor EBS volume performance metrics including IOPS, throughput, and latency.
  name: Amazon CloudWatch
json_schemas:
- name: GetSnapshotBlockRequest
  property_count: 3
  slug: amazon-ebs-get-snapshot-block-request
- name: GetSnapshotBlockResponse
  property_count: 4
  slug: amazon-ebs-get-snapshot-block-response
- name: ListSnapshotBlocksRequest
  property_count: 4
  slug: amazon-ebs-list-snapshot-blocks-request
- name: ListSnapshotBlocksResponse
  property_count: 5
  slug: amazon-ebs-list-snapshot-blocks-response
- name: PutSnapshotBlockRequest
  property_count: 7
  slug: amazon-ebs-put-snapshot-block-request
- name: PutSnapshotBlockResponse
  property_count: 2
  slug: amazon-ebs-put-snapshot-block-response
- name: Amazon EBS Volume
  property_count: 14
  slug: amazon-ebs-volume
- name: DescribeVolumesResult
  property_count: 2
  slug: ebs-openapi-describe-volumes-result
- name: Volume
  property_count: 13
  slug: ebs-openapi-volume
json_structures:
- name: Amazon EBS Volume Structure
  property_count: 14
  slug: amazon-ebs-volume-structure
- name: Ebs Openapi Describe Volumes Result Structure
  property_count: 2
  slug: ebs-openapi-describe-volumes-result-structure
- name: Ebs Openapi Volume Structure
  property_count: 13
  slug: ebs-openapi-volume-structure
jsonld:
- class_count: 3
  name: Amazon Ebs Context
  property_count: 24
  slug: amazon-ebs-context
layout: provider
modified: '2026-09-16'
name: Amazon EBS
nav: Providers
network: true
overview: 'Amazon EBS is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Amazon EBS Amazon Elastic Block Store (EBS) API and Ebs Blocks API. Tagged areas include Amazon Web Services, Block Storage, EBS, EC2, and Snapshots.


  The Amazon EBS catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon EBS''s developer surface includes CLI, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 59 more developer resources.'
plans:
- name: Amazon EBS Plans Pricing
  plan_count: 2
  slug: amazon-ebs-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 6
  name: Amazon EBS Rate Limits
  slug: amazon-ebs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon EBS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-ebs-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Amazon EBS API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: amazon-ebs-rules
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Amazon EBS API Rules
  rule_count: 33
  severity_counts:
    error: 11
    hint: 0
    info: 5
    warn: 17
  slug: amazon-ebs-spectral-rules
score:
  band: exemplar
  composite: 76.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 73.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.53
  coverage:
    artifact_dirs: 48
    catalog_earned: 78.0
    catalog_earned_first_party: 20.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 83.0
    developer_ergonomics: 80.2
    discoverability: 71.4
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 76.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-ebs/amazon-ebs-2026-06-20T171636.png
security:
- kind: authentication
  name: Amazon EBS Authentication
  slug: amazon-ebs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon EBS Domain Security
  slug: amazon-ebs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon EBS Vulnerability Disclosure
  slug: amazon-ebs-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon EBS Trust Center
  slug: amazon-ebs-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-ebs
tags:
- Amazon Web Services
- Block Storage
- EBS
- EC2
- Snapshots
- Storage
- Volumes
use_cases:
- description: High-performance persistent storage for MySQL, PostgreSQL, Oracle, and SQL Server databases.
  name: Relational Databases
- description: Low-latency block storage for MongoDB, Cassandra, and other NoSQL workloads.
  name: NoSQL Databases
- description: SAN workload migration for I/O-intensive SAP, Oracle, and other enterprise applications.
  name: Enterprise Applications
- description: Resizable storage for Hadoop, Spark, and other big data cluster deployments.
  name: Big Data Analytics
- description: OS and application boot volumes for all EC2 instance types.
  name: Boot Volumes
website: https://aws.amazon.com/ebs/
---
