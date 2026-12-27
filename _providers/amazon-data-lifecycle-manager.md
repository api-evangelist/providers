---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Amazon Data Lifecycle Manager Agentic Access
  operation_count: 8
  slug: amazon-data-lifecycle-manager-agentic-access
  summary_line: 8 operations · 5 acting
api_count: 2
apis:
- baseURL: https://dlm.amazonaws.com
  baseurl_source: declared
  description: Operations for managing EBS snapshot and AMI lifecycle policies
  name: Amazon Data Lifecycle Manager Lifecycle Policies API
  phrasing_intents:
  - id: CreateLifecyclePolicy
    intent: Create a data lifecycle policy
    question: How do I create a policy that snapshots EBS volumes automatically?
  - id: GetLifecyclePolicies
    intent: List data lifecycle policies
    question: Which EBS snapshot lifecycle policies are configured in my account?
  - id: DeleteLifecyclePolicy
    intent: Delete a lifecycle policy
    question: How do I stop a lifecycle policy from running?
  - id: GetLifecyclePolicy
    intent: Get a lifecycle policy
    question: What does a specific lifecycle policy do and how is it configured?
  - id: UpdateLifecyclePolicy
    intent: Update a lifecycle policy
    question: Can I change the schedule of an existing lifecycle policy?
  phrasing_ops: 5
  slug: amazon-data-lifecycle-manager-lifecycle-policies-api
- baseURL: https://dlm.amazonaws.com
  baseurl_source: declared
  description: Operations for managing resource tags
  name: Amazon Data Lifecycle Manager Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a resource
    question: Which tags are attached to a Data Lifecycle Manager resource?
  - id: TagResource
    intent: Tag a resource
    question: How do I tag a Data Lifecycle Manager resource with a key and value?
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove a tag key from a resource?
  phrasing_ops: 3
  slug: amazon-data-lifecycle-manager-tags-api
arazzos:
- description: Retrieve a lifecycle policy, delete it, and confirm it no longer appears in the list.
  name: Amazon Data Lifecycle Manager Decommission Policy
  slug: amazon-data-lifecycle-manager-decommission-policy-workflow
- description: Disable a lifecycle policy and confirm the state change by reading it back.
  name: Amazon Data Lifecycle Manager Disable Policy
  slug: amazon-data-lifecycle-manager-disable-policy-workflow
- description: Create an EBS snapshot lifecycle policy, read it back, and confirm it in the policy list.
  name: Amazon Data Lifecycle Manager Provision Policy
  slug: amazon-data-lifecycle-manager-provision-policy-workflow
- description: Read a policy, re-enable and rewrite its snapshot schedule, then confirm the change.
  name: Amazon Data Lifecycle Manager Reconfigure Schedule
  slug: amazon-data-lifecycle-manager-reconfigure-schedule-workflow
- description: Add tags to a DLM resource and confirm them by listing the resource's tags.
  name: Amazon Data Lifecycle Manager Tag Policy Resource
  slug: amazon-data-lifecycle-manager-tag-policy-resource-workflow
- description: Remove tags from a DLM resource and confirm removal by listing the resource's tags.
  name: Amazon Data Lifecycle Manager Untag Policy Resource
  slug: amazon-data-lifecycle-manager-untag-policy-resource-workflow
artifact_total: 89
collections:
- collection_type: postman
  name: Amazon Data Lifecycle Manager API
  slug: postman-amazon-data-lifecycle-manager
- collection_type: open
  name: Amazon Data Lifecycle Manager Lifecycle Policies API
  slug: open-amazon-data-lifecycle-manager-lifecycle-policies-api
- collection_type: open
  name: Amazon Data Lifecycle Manager Lifecycle Policies Tags API
  slug: open-amazon-data-lifecycle-manager-tags-api
- collection_type: open
  name: Amazon Data Lifecycle Manager API
  slug: open-amazon-data-lifecycle-manager
common:
- group: design
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/rules/amazon-data-lifecycle-manager-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-data-lifecycle-manager-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/rules/amazon-data-lifecycle-manager-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-data-lifecycle-manager-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/rules/amazon-data-lifecycle-manager-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-data-lifecycle-manager-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/vocabulary/amazon-data-lifecycle-manager-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-data-lifecycle-manager-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/data-model/amazon-data-lifecycle-manager-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-data-lifecycle-manager-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/cli/amazon-data-lifecycle-manager-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-data-lifecycle-manager-cli.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/conventions/amazon-data-lifecycle-manager-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-data-lifecycle-manager-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/lifecycle/amazon-data-lifecycle-manager-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-data-lifecycle-manager-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/errors/amazon-data-lifecycle-manager-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-data-lifecycle-manager-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/conformance/amazon-data-lifecycle-manager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-data-lifecycle-manager-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/llms/amazon-data-lifecycle-manager-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-data-lifecycle-manager-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/well-known/amazon-data-lifecycle-manager-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-data-lifecycle-manager-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/well-known/amazon-data-lifecycle-manager-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-data-lifecycle-manager-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/hosts/amazon-data-lifecycle-manager-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-data-lifecycle-manager-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/vendors/amazon-data-lifecycle-manager-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-data-lifecycle-manager-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/packages/amazon-data-lifecycle-manager-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-data-lifecycle-manager-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/packages/amazon-data-lifecycle-manager-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-data-lifecycle-manager-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/ebs/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/plans/amazon-data-lifecycle-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-data-lifecycle-manager-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/rate-limits/amazon-data-lifecycle-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-data-lifecycle-manager-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/finops/amazon-data-lifecycle-manager-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-data-lifecycle-manager-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/ebs/data-lifecycle-manager/
- group: agent
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/agentic-access/amazon-data-lifecycle-manager-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-data-lifecycle-manager-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/security/amazon-data-lifecycle-manager-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-data-lifecycle-manager-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/security/amazon-data-lifecycle-manager-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-data-lifecycle-manager-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/security/amazon-data-lifecycle-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-data-lifecycle-manager-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/authentication/amazon-data-lifecycle-manager-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-data-lifecycle-manager-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-data-lifecycle-manager/overview
- group: design
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/arazzo/amazon-data-lifecycle-manager-decommission-policy-workflow.yml
  title: Amazon Data Lifecycle Manager Decommission Policy
  type: Arazzo
  url: arazzo/amazon-data-lifecycle-manager-decommission-policy-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/arazzo/amazon-data-lifecycle-manager-disable-policy-workflow.yml
  title: Amazon Data Lifecycle Manager Disable Policy
  type: Arazzo
  url: arazzo/amazon-data-lifecycle-manager-disable-policy-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/arazzo/amazon-data-lifecycle-manager-provision-policy-workflow.yml
  title: Amazon Data Lifecycle Manager Provision Policy
  type: Arazzo
  url: arazzo/amazon-data-lifecycle-manager-provision-policy-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/arazzo/amazon-data-lifecycle-manager-reconfigure-schedule-workflow.yml
  title: Amazon Data Lifecycle Manager Reconfigure Schedule
  type: Arazzo
  url: arazzo/amazon-data-lifecycle-manager-reconfigure-schedule-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/arazzo/amazon-data-lifecycle-manager-tag-policy-resource-workflow.yml
  title: Amazon Data Lifecycle Manager Tag Policy Resource
  type: Arazzo
  url: arazzo/amazon-data-lifecycle-manager-tag-policy-resource-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/arazzo/amazon-data-lifecycle-manager-untag-policy-resource-workflow.yml
  title: Amazon Data Lifecycle Manager Untag Policy Resource
  type: Arazzo
  url: arazzo/amazon-data-lifecycle-manager-untag-policy-resource-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/ebs/data-lifecycle-manager/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/ebs/data-lifecycle-manager/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/dlm/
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
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/ec2/v2/home#Lifecycle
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
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/rules/amazon-data-lifecycle-manager-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-data-lifecycle-manager-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/vocabulary/amazon-data-lifecycle-manager-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-data-lifecycle-manager-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/terms/amazon-data-lifecycle-manager-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-data-lifecycle-manager-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/compliance/amazon-data-lifecycle-manager-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-data-lifecycle-manager-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/eligibility/amazon-data-lifecycle-manager-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-data-lifecycle-manager-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-data-lifecycle-manager/ai-preferences/amazon-data-lifecycle-manager-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-data-lifecycle-manager-ai-preferences.yml
created: '2026-03-16'
description: Amazon Data Lifecycle Manager provides an automated way to manage the lifecycle of your AWS resources. Using lifecycle policies, you can automate the creation, retention, and deletion of Amazon EBS snapshots and EBS-backed AMIs, reducing storage costs and simplifying backup management. Policies target EBS volumes and EC2 instances using tags, execute on configurable schedules, and apply flexible retention rules based on count or age.
examples:
- key_count: 4
  name: Create Lifecycle Policy Request Example
  slug: create-lifecycle-policy-request-example
- key_count: 1
  name: Create Lifecycle Policy Response Example
  slug: create-lifecycle-policy-response-example
- key_count: 3
  name: Create Rule Example
  slug: create-rule-example
- key_count: 3
  name: Error Example
  slug: error-example
- key_count: 1
  name: Get Lifecycle Policies Response Example
  slug: get-lifecycle-policies-response-example
- key_count: 1
  name: Get Lifecycle Policy Response Example
  slug: get-lifecycle-policy-response-example
- key_count: 5
  name: Lifecycle Policy Example
  slug: lifecycle-policy-example
- key_count: 4
  name: Lifecycle Policy Summary Example
  slug: lifecycle-policy-summary-example
- key_count: 1
  name: List Tags For Resource Response Example
  slug: list-tags-for-resource-response-example
- key_count: 3
  name: Policy Details Example
  slug: policy-details-example
- key_count: 1
  name: Retain Rule Example
  slug: retain-rule-example
- key_count: 4
  name: Schedule Example
  slug: schedule-example
- key_count: 2
  name: Tag Example
  slug: tag-example
- key_count: 1
  name: Tag Resource Request Example
  slug: tag-resource-request-example
- key_count: 2
  name: Update Lifecycle Policy Request Example
  slug: update-lifecycle-policy-request-example
features:
- description: Automatically create, copy, and delete EBS snapshots on configurable schedules using tag-based targeting of volumes across AWS accounts.
  name: EBS Snapshot Automation
- description: Automate the creation and deregistration of Amazon Machine Images from EC2 instances on schedules to maintain a library of AMIs.
  name: AMI Lifecycle Management
- description: Retain snapshots by count (keep the last N) or by age (keep for N days/weeks/months/years), automatically deleting older snapshots.
  name: Flexible Retention Rules
- description: Target EBS volumes or EC2 instances using resource tags for policy scope, enabling granular backup control without managing resource lists.
  name: Tag-Based Targeting
- description: Configure schedules to copy snapshots to other AWS regions for disaster recovery and geographic redundancy automatically.
  name: Cross-Region Copy
- description: Enable fast snapshot restore on snapshots created by DLM policies to dramatically reduce EBS volume initialization time.
  name: Fast Snapshot Restore
- description: Trigger snapshot sharing and copying workflows in response to CloudWatch Events for cross-account snapshot automation.
  name: Event-Based Policies
finops:
- has_sources: true
  method: derived
  name: Amazon Data Lifecycle Manager Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-data-lifecycle-manager-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-data-lifecycle-manager.png
integrations:
- description: Native integration with Amazon EBS for snapshot creation, retention, and deletion of volumes across the AWS account.
  name: Amazon EBS
- description: Target EC2 instances with IMAGE_MANAGEMENT policies to automate AMI creation from running or stopped instances.
  name: Amazon EC2
- description: Event-based DLM policies are triggered by Amazon CloudWatch Events for cross-account snapshot sharing scenarios.
  name: Amazon CloudWatch
- description: Complementary to DLM, AWS Backup provides centralized backup management across multiple AWS services including EBS, RDS, and DynamoDB.
  name: AWS Backup
- description: DLM uses IAM execution roles to assume permissions for creating and deleting snapshots on behalf of the lifecycle policy.
  name: AWS IAM
- description: Cross-account snapshot sharing policies use AWS Organizations to share EBS snapshots with member accounts automatically.
  name: AWS Organizations
json_schemas:
- name: Create Lifecycle Policy Request
  property_count: 5
  slug: create-lifecycle-policy-request
- name: Create Lifecycle Policy Response
  property_count: 1
  slug: create-lifecycle-policy-response
- name: Create Rule
  property_count: 4
  slug: create-rule
- name: Error
  property_count: 3
  slug: error
- name: Get Lifecycle Policies Response
  property_count: 1
  slug: get-lifecycle-policies-response
- name: Get Lifecycle Policy Response
  property_count: 1
  slug: get-lifecycle-policy-response
- name: Lifecycle Policy
  property_count: 7
  slug: lifecycle-policy
- name: Lifecycle Policy Summary
  property_count: 5
  slug: lifecycle-policy-summary
- name: List Tags for Resource Response
  property_count: 1
  slug: list-tags-for-resource-response
- name: Policy Details
  property_count: 4
  slug: policy-details
- name: Retain Rule
  property_count: 3
  slug: retain-rule
- name: Schedule
  property_count: 5
  slug: schedule
- name: Tag Resource Request
  property_count: 1
  slug: tag-resource-request
- name: Tag
  property_count: 2
  slug: tag
- name: Update Lifecycle Policy Request
  property_count: 4
  slug: update-lifecycle-policy-request
json_structures:
- name: Create Lifecycle Policy Request Structure
  property_count: 0
  slug: create-lifecycle-policy-request-structure
- name: Create Lifecycle Policy Response Structure
  property_count: 0
  slug: create-lifecycle-policy-response-structure
- name: Create Rule Structure
  property_count: 0
  slug: create-rule-structure
- name: Error Structure
  property_count: 0
  slug: error-structure
- name: Get Lifecycle Policies Response Structure
  property_count: 0
  slug: get-lifecycle-policies-response-structure
- name: Get Lifecycle Policy Response Structure
  property_count: 0
  slug: get-lifecycle-policy-response-structure
- name: Lifecycle Policy Structure
  property_count: 0
  slug: lifecycle-policy-structure
- name: Lifecycle Policy Summary Structure
  property_count: 0
  slug: lifecycle-policy-summary-structure
- name: List Tags For Resource Response Structure
  property_count: 0
  slug: list-tags-for-resource-response-structure
- name: Policy Details Structure
  property_count: 0
  slug: policy-details-structure
- name: Retain Rule Structure
  property_count: 0
  slug: retain-rule-structure
- name: Schedule Structure
  property_count: 0
  slug: schedule-structure
- name: Tag Resource Request Structure
  property_count: 0
  slug: tag-resource-request-structure
- name: Tag Structure
  property_count: 0
  slug: tag-structure
- name: Update Lifecycle Policy Request Structure
  property_count: 0
  slug: update-lifecycle-policy-request-structure
jsonld:
- class_count: 0
  name: Amazon Data Lifecycle Manager Context
  property_count: 34
  slug: amazon-data-lifecycle-manager-context
layout: provider
modified: '2026-09-16'
name: Amazon Data Lifecycle Manager
nav: Providers
network: true
overview: 'Amazon Data Lifecycle Manager is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Lifecycle Policies API and Tags API. Tagged areas include Amazon Web Services, Backup, EBS Snapshots, Lifecycle Management, and Storage.


  The Amazon Data Lifecycle Manager catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Data Lifecycle Manager''s developer surface includes CLI, pricing, getting-started guide, authentication, developer portal, documentation, support, and 51 more developer resources.'
plans:
- name: Amazon Data Lifecycle Manager Plans Pricing
  plan_count: 0
  slug: amazon-data-lifecycle-manager-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Amazon Data Lifecycle Manager Rate Limits
  slug: amazon-data-lifecycle-manager-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Data Lifecycle Manager — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-data-lifecycle-manager-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Amazon Data Lifecycle Manager API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: amazon-data-lifecycle-manager-rules
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Amazon Data Lifecycle Manager API Rules
  rule_count: 27
  severity_counts:
    error: 13
    hint: 0
    info: 3
    warn: 11
  slug: amazon-data-lifecycle-manager-spectral-rules
score:
  band: exemplar
  composite: 68.6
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
    base: 66.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.59
  coverage:
    artifact_dirs: 47
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 83.0
    developer_ergonomics: 79.7
    discoverability: 85.7
    operational_transparency: 35.7
  previous_composite: 68.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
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
screenshot: https://apis.io/screenshots/amazon-data-lifecycle-manager/amazon-data-lifecycle-manager-2026-06-20T171613.png
security:
- kind: authentication
  name: Amazon Data Lifecycle Manager Authentication
  slug: amazon-data-lifecycle-manager-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Data Lifecycle Manager Domain Security
  slug: amazon-data-lifecycle-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Data Lifecycle Manager Vulnerability Disclosure
  slug: amazon-data-lifecycle-manager-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Data Lifecycle Manager Trust Center
  slug: amazon-data-lifecycle-manager-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: manage-snapshot-policy
  slug: amazon-data-lifecycle-manager-manage-snapshot-policy
  url: https://artifacts.apis.io/amazon-data-lifecycle-manager/skills/amazon-data-lifecycle-manager-manage-snapshot-policy.md
- name: tag-policy
  slug: amazon-data-lifecycle-manager-tag-policy
  url: https://artifacts.apis.io/amazon-data-lifecycle-manager/skills/amazon-data-lifecycle-manager-tag-policy.md
slug: amazon-data-lifecycle-manager
tags:
- Amazon Web Services
- Backup
- EBS Snapshots
- Lifecycle Management
- Storage
- Automation
- Compliance
use_cases:
- description: Schedule daily EBS volume snapshots with automated retention of the last 7 or 30 days of backups without manual intervention.
  name: Automated Daily Backups
- description: Meet regulatory backup retention requirements by defining long-term retention policies (monthly/yearly) for compliance snapshots.
  name: Compliance and Audit Retention
- description: Automatically copy EBS snapshots to secondary AWS regions to enable cross-region disaster recovery with minimal RTO and RPO.
  name: Disaster Recovery
- description: Automate the creation of hardened EC2 AMI images from approved instances and manage their lifecycle for deployment fleets.
  name: Golden AMI Pipeline
- description: Reduce EBS snapshot storage costs by automatically deleting outdated snapshots based on configurable age or count retention rules.
  name: Storage Cost Optimization
website: https://aws.amazon.com/ebs/data-lifecycle-manager/
---
