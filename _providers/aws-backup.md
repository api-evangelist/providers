---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 37.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 2
  name: AWS Backup Agentic Access
  operation_count: 121
  slug: aws-backup-agentic-access
  summary_line: 121 operations · 56 acting · 2 human-in-the-loop
api_count: 27
apis:
- description: REST API for centrally configuring and managing AWS Backup including backup plans, backup selections, backup vaults, recovery points, restore jobs, framework reports, audit reports, and the AWS Backup
  name: AWS Backup API
  slug: api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Jobs API from AWS Backup — 2 operation(s) for backup jobs.
  name: AWS Backup Jobs API
  slug: aws-backup-backup-jobs-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Plans API from AWS Backup — 2 operation(s) for backup plans.
  name: AWS Backup Plans API
  slug: aws-backup-backup-plans-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Selections API from AWS Backup — 1 operation(s) for backup selections.
  name: AWS Backup Selections API
  slug: aws-backup-backup-selections-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Vaults API from AWS Backup — 2 operation(s) for backup vaults.
  name: AWS Backup Vaults API
  slug: aws-backup-backup-vaults-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Copy Jobs API from AWS Backup — 1 operation(s) for copy jobs.
  name: AWS Backup Copy Jobs API
  slug: aws-backup-copy-jobs-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Frameworks API from AWS Backup — 1 operation(s) for frameworks.
  name: AWS Backup Frameworks API
  slug: aws-backup-frameworks-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Recovery Points API from AWS Backup — 2 operation(s) for recovery points.
  name: AWS Backup Recovery Points API
  slug: aws-backup-recovery-points-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Report Plans API from AWS Backup — 1 operation(s) for report plans.
  name: AWS Backup Report Plans API
  slug: aws-backup-report-plans-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Restore Jobs API from AWS Backup — 1 operation(s) for restore jobs.
  name: AWS Backup Restore Jobs API
  slug: aws-backup-restore-jobs-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Tags API from AWS Backup — 1 operation(s) for tags.
  name: AWS Backup Tags API
  slug: aws-backup-tags-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Access Policy API from AWS Backup — 1 operation(s) for backup access policy.
  name: AWS Backup Backup Access Policy API
  slug: aws-backup-access-policy-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Audit API from AWS Backup — 9 operation(s) for backup audit.
  name: AWS Backup Backup Audit API
  slug: aws-backup-audit-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Backup Access Point API from AWS Backup — 6 operation(s) for backup backup access point.
  name: AWS Backup Backup Backup Access Point API
  slug: aws-backup-backup-access-point-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Legal Holds API from AWS Backup — 2 operation(s) for backup legal holds.
  name: AWS Backup Backup Legal Holds API
  slug: aws-backup-legal-holds-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Notification Configuration API from AWS Backup — 1 operation(s) for backup notification configuration.
  name: AWS Backup Backup Notification Configuration API
  slug: aws-backup-notification-configuration-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Operations API from AWS Backup — 19 operation(s) for backup operations.
  name: AWS Backup Backup Operations API
  slug: aws-backup-operations-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Resources API from AWS Backup — 3 operation(s) for backup resources.
  name: AWS Backup Backup Resources API
  slug: aws-backup-resources-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Restore Access Backup Vaults API from AWS Backup — 3 operation(s) for backup restore access backup vaults.
  name: AWS Backup Backup Restore Access Backup Vaults API
  slug: aws-backup-restore-access-backup-vaults-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Restore Testing API from AWS Backup — 3 operation(s) for backup restore testing.
  name: AWS Backup Backup Restore Testing API
  slug: aws-backup-restore-testing-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Scan API from AWS Backup — 4 operation(s) for backup scan.
  name: AWS Backup Backup Scan API
  slug: aws-backup-scan-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Selections API from AWS Backup — 3 operation(s) for backup selections.
  name: AWS Backup Backup Selections API
  slug: aws-backup-selections-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Tiering Configurations API from AWS Backup — 2 operation(s) for backup tiering configurations.
  name: AWS Backup Backup Tiering Configurations API
  slug: aws-backup-tiering-configurations-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Export Search Jobs API from AWS Backup — 2 operation(s) for backup export search jobs.
  name: AWS Backup Backup Export Search Jobs API
  slug: aws-backup-export-search-jobs-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Gateway API from AWS Backup — 6 operation(s) for backup gateway.
  name: AWS Backup Backup Gateway API
  slug: aws-backup-gateway-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Hypervisor API from AWS Backup — 4 operation(s) for backup hypervisor.
  name: AWS Backup Backup Hypervisor API
  slug: aws-backup-hypervisor-api
- baseURL: https://backup.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Backup Search Jobs API from AWS Backup — 2 operation(s) for backup search jobs.
  name: AWS Backup Backup Search Jobs API
  slug: aws-backup-search-jobs-api
artifact_total: 187
collections:
- collection_type: open
  name: AWS Backup Backup Jobs API
  slug: open-aws-backup-backup-jobs-api
- collection_type: open
  name: AWS Backup Backup Jobs Backup Plans API
  slug: open-aws-backup-backup-plans-api
- collection_type: open
  name: AWS Backup Backup Jobs Backup Selections API
  slug: open-aws-backup-backup-selections-api
- collection_type: open
  name: AWS Backup Backup Jobs Backup Vaults API
  slug: open-aws-backup-backup-vaults-api
- collection_type: open
  name: AWS Backup Backup Jobs Copy Jobs API
  slug: open-aws-backup-copy-jobs-api
- collection_type: open
  name: AWS Backup Backup Jobs Frameworks API
  slug: open-aws-backup-frameworks-api
- collection_type: open
  name: AWS Backup Backup Jobs Recovery Points API
  slug: open-aws-backup-recovery-points-api
- collection_type: open
  name: AWS Backup Backup Jobs Report Plans API
  slug: open-aws-backup-report-plans-api
- collection_type: open
  name: AWS Backup Backup Jobs Restore Jobs API
  slug: open-aws-backup-restore-jobs-api
- collection_type: open
  name: AWS Backup Backup Jobs Tags API
  slug: open-aws-backup-tags-api
- collection_type: open
  name: AWS Backup API
  slug: open-aws-backup
common:
- group: operate
  href: https://artifacts.apis.io/aws-backup/rate-limits/aws-backup-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aws-backup-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aws-backup/plans/aws-backup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aws-backup-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aws-backup/rules/aws-backup-rules.yml
  title: ''
  type: Spectral
  url: rules/aws-backup-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-backup/json-ld/aws-backup-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-backup-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-backup/vocabulary/aws-backup-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aws-backup-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aws-backup/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aws-backup/data-model/aws-backup-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aws-backup-data-model.yml
- group: build
  href: https://artifacts.apis.io/aws-backup/cli/aws-backup-cli.yml
  title: ''
  type: CLI
  url: cli/aws-backup-cli.yml
- group: operate
  href: https://artifacts.apis.io/aws-backup/changelog/aws-backup-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aws-backup-changelog.yml
- group: design
  href: https://artifacts.apis.io/aws-backup/conventions/aws-backup-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aws-backup-conventions.yml
- group: design
  href: https://artifacts.apis.io/aws-backup/conventions/aws-backup-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aws-backup-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: design
  href: https://artifacts.apis.io/aws-backup/lifecycle/aws-backup-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aws-backup-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aws-backup/errors/aws-backup-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aws-backup-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aws-backup/conformance/aws-backup-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aws-backup-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aws-backup/llms/aws-backup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aws-backup-llms.txt
- group: auth
  href: https://artifacts.apis.io/aws-backup/well-known/aws-backup-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aws-backup-security.txt
- group: agent
  href: https://artifacts.apis.io/aws-backup/well-known/aws-backup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aws-backup-well-known.yml
- group: other
  href: https://artifacts.apis.io/aws-backup/hosts/aws-backup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aws-backup-hosts.yml
- group: other
  href: https://artifacts.apis.io/aws-backup/vendors/aws-backup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aws-backup-vendors.yml
- group: build
  href: https://artifacts.apis.io/aws-backup/packages/aws-backup-packages.yml
  title: ''
  type: SDKs
  url: packages/aws-backup-packages.yml
- group: build
  href: https://artifacts.apis.io/aws-backup/packages/aws-backup-packages.yml
  title: ''
  type: Packages
  url: packages/aws-backup-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.amazon.com/terms-and-agreements
- group: operate
  title: ''
  type: Support
  url: https://console.aws.amazon.com/support/home/?nc1=f_dr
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
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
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
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: other
  href: https://artifacts.apis.io/aws-backup/capabilities/aws-backup-capability-edges.yml
  title: AWS Backup Business Capability Map
  type: CapabilityMap
  url: capabilities/aws-backup-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aws-backup/agentic-access/aws-backup-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aws-backup-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aws-backup/security/aws-backup-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aws-backup-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aws-backup/security/aws-backup-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aws-backup-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aws-backup/security/aws-backup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aws-backup-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aws-backup/authentication/aws-backup-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aws-backup-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/backup/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/aws-backup/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/backup/pricing/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: other
  href: https://artifacts.apis.io/aws-backup/compliance/aws-backup-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aws-backup-compliance.yml
created: '2026-05-11'
description: AWS Backup is a fully managed, policy-based data protection service that centralizes and automates backup of data across AWS services including EBS volumes, EC2 instances, RDS databases, DynamoDB tables, EFS file systems, FSx file systems, Storage Gateway volumes, S3, and on-premises data via the AWS Backup gateway. The AWS Backup API allows programmatic management of backup plans, vaults, recovery points, restore jobs, and cross-account, cross-Region copies, authenticated with AWS Signature Version 4 (SigV4).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aws-backup.png
json_schemas:
- name: AssociateGatewayToServerInput
  property_count: 2
  slug: aws-backup-associate-gateway-to-server-input
- name: BackupGatewayUntagResourceInput
  property_count: 2
  slug: aws-backup-backup-gateway-untag-resource-input
- name: CancelLegalHoldInput
  property_count: 3
  slug: aws-backup-cancel-legal-hold-input
- name: CreateBackupAccessPointRequest
  property_count: 5
  slug: aws-backup-create-backup-access-point-request
- name: CreateBackupPlanInput
  property_count: 3
  slug: aws-backup-create-backup-plan-input
- name: CreateBackupPlanOutput
  property_count: 5
  slug: aws-backup-create-backup-plan-output
- name: CreateBackupSelectionInput
  property_count: 3
  slug: aws-backup-create-backup-selection-input
- name: CreateBackupSelectionOutput
  property_count: 3
  slug: aws-backup-create-backup-selection-output
- name: CreateBackupVaultInput
  property_count: 4
  slug: aws-backup-create-backup-vault-input
- name: CreateBackupVaultOutput
  property_count: 3
  slug: aws-backup-create-backup-vault-output
- name: CreateFrameworkInput
  property_count: 5
  slug: aws-backup-create-framework-input
- name: CreateFrameworkOutput
  property_count: 2
  slug: aws-backup-create-framework-output
- name: CreateGatewayInput
  property_count: 4
  slug: aws-backup-create-gateway-input
- name: CreateLegalHoldInput
  property_count: 5
  slug: aws-backup-create-legal-hold-input
- name: CreateLegalHoldOutput
  property_count: 7
  slug: aws-backup-create-legal-hold-output
- name: CreateLogicallyAirGappedBackupVaultInput
  property_count: 6
  slug: aws-backup-create-logically-air-gapped-backup-vault-input
- name: CreateReportPlanInput
  property_count: 6
  slug: aws-backup-create-report-plan-input
- name: CreateReportPlanOutput
  property_count: 3
  slug: aws-backup-create-report-plan-output
- name: CreateRestoreAccessBackupVaultInput
  property_count: 5
  slug: aws-backup-create-restore-access-backup-vault-input
- name: CreateRestoreAccessBackupVaultOutput
  property_count: 4
  slug: aws-backup-create-restore-access-backup-vault-output
- name: CreateRestoreTestingPlanInput
  property_count: 3
  slug: aws-backup-create-restore-testing-plan-input
- name: CreateRestoreTestingPlanOutput
  property_count: 3
  slug: aws-backup-create-restore-testing-plan-output
- name: CreateRestoreTestingSelectionInput
  property_count: 3
  slug: aws-backup-create-restore-testing-selection-input
- name: CreateRestoreTestingSelectionOutput
  property_count: 4
  slug: aws-backup-create-restore-testing-selection-output
- name: CreateTieringConfigurationInput
  property_count: 3
  slug: aws-backup-create-tiering-configuration-input
- name: CreateTieringConfigurationOutput
  property_count: 3
  slug: aws-backup-create-tiering-configuration-output
- name: DeleteBackupPlanOutput
  property_count: 4
  slug: aws-backup-delete-backup-plan-output
- name: DeleteBackupVaultAccessPolicyInput
  property_count: 1
  slug: aws-backup-delete-backup-vault-access-policy-input
- name: DeleteBackupVaultNotificationsInput
  property_count: 1
  slug: aws-backup-delete-backup-vault-notifications-input
- name: DeleteGatewayInput
  property_count: 1
  slug: aws-backup-delete-gateway-input
- name: DeleteHypervisorInput
  property_count: 1
  slug: aws-backup-delete-hypervisor-input
- name: DeleteHypervisorOutput
  property_count: 1
  slug: aws-backup-delete-hypervisor-output
- name: DescribeBackupAccessPointResponse
  property_count: 11
  slug: aws-backup-describe-backup-access-point-response
- name: DescribeBackupJobInput
  property_count: 1
  slug: aws-backup-describe-backup-job-input
- name: DescribeBackupJobOutput
  property_count: 32
  slug: aws-backup-describe-backup-job-output
- name: DescribeBackupVaultInput
  property_count: 2
  slug: aws-backup-describe-backup-vault-input
- name: DescribeBackupVaultOutput
  property_count: 17
  slug: aws-backup-describe-backup-vault-output
- name: DescribeCopyJobInput
  property_count: 1
  slug: aws-backup-describe-copy-job-input
- name: DescribeCopyJobOutput
  property_count: 1
  slug: aws-backup-describe-copy-job-output
- name: DescribeProtectedResourceOutput
  property_count: 9
  slug: aws-backup-describe-protected-resource-output
- name: DescribeRecoveryPointInput
  property_count: 3
  slug: aws-backup-describe-recovery-point-input
- name: DescribeRecoveryPointOutput
  property_count: 29
  slug: aws-backup-describe-recovery-point-output
- name: DescribeRestoreJobOutput
  property_count: 23
  slug: aws-backup-describe-restore-job-output
- name: DescribeScanJobOutput
  property_count: 22
  slug: aws-backup-describe-scan-job-output
- name: DisassociateGatewayFromServerInput
  property_count: 1
  slug: aws-backup-disassociate-gateway-from-server-input
- name: GetBackupPlanOutput
  property_count: 10
  slug: aws-backup-get-backup-plan-output
- name: GetBackupSelectionOutput
  property_count: 5
  slug: aws-backup-get-backup-selection-output
- name: GetBackupVaultAccessPolicyInput
  property_count: 1
  slug: aws-backup-get-backup-vault-access-policy-input
- name: GetBackupVaultAccessPolicyOutput
  property_count: 3
  slug: aws-backup-get-backup-vault-access-policy-output
- name: GetBackupVaultNotificationsInput
  property_count: 1
  slug: aws-backup-get-backup-vault-notifications-input
- name: GetBackupVaultNotificationsOutput
  property_count: 4
  slug: aws-backup-get-backup-vault-notifications-output
- name: GetHypervisorInput
  property_count: 1
  slug: aws-backup-get-hypervisor-input
- name: GetLegalHoldOutput
  property_count: 10
  slug: aws-backup-get-legal-hold-output
- name: GetPITRMalwareScanResultsInput
  property_count: 4
  slug: aws-backup-get-pitrmalware-scan-results-input
- name: GetPITRMalwareScanResultsOutput
  property_count: 5
  slug: aws-backup-get-pitrmalware-scan-results-output
- name: GetRecoveryPointIndexDetailsOutput
  property_count: 9
  slug: aws-backup-get-recovery-point-index-details-output
- name: GetRestoreTestingInferredMetadataInput
  property_count: 3
  slug: aws-backup-get-restore-testing-inferred-metadata-input
- name: GetSearchJobInput
  property_count: 1
  slug: aws-backup-get-search-job-input
- name: GetSearchJobOutput
  property_count: 12
  slug: aws-backup-get-search-job-output
- name: GetSearchResultExportJobOutput
  property_count: 8
  slug: aws-backup-get-search-result-export-job-output
- name: ListBackupAccessPointsByRecoveryPointRequest
  property_count: 3
  slug: aws-backup-list-backup-access-points-by-recovery-point-request
- name: ListBackupAccessPointsByRecoveryPointResponse
  property_count: 2
  slug: aws-backup-list-backup-access-points-by-recovery-point-response
- name: ListBackupAccessPointsByResourceResponse
  property_count: 2
  slug: aws-backup-list-backup-access-points-by-resource-response
- name: ListBackupAccessPointsResponse
  property_count: 2
  slug: aws-backup-list-backup-access-points-response
- name: ListBackupJobSummariesInput
  property_count: 7
  slug: aws-backup-list-backup-job-summaries-input
- name: ListBackupJobsInput
  property_count: 13
  slug: aws-backup-list-backup-jobs-input
- name: ListBackupJobsOutput
  property_count: 2
  slug: aws-backup-list-backup-jobs-output
- name: ListBackupPlansInput
  property_count: 3
  slug: aws-backup-list-backup-plans-input
- name: ListBackupSelectionsInput
  property_count: 3
  slug: aws-backup-list-backup-selections-input
- name: ListBackupSelectionsOutput
  property_count: 2
  slug: aws-backup-list-backup-selections-output
- name: ListBackupVaultsInput
  property_count: 4
  slug: aws-backup-list-backup-vaults-input
- name: ListBackupVaultsOutput
  property_count: 2
  slug: aws-backup-list-backup-vaults-output
- name: ListCopyJobSummariesInput
  property_count: 7
  slug: aws-backup-list-copy-job-summaries-input
- name: ListCopyJobsInput
  property_count: 14
  slug: aws-backup-list-copy-jobs-input
- name: ListCopyJobsOutput
  property_count: 2
  slug: aws-backup-list-copy-jobs-output
- name: ListFrameworksInput
  property_count: 2
  slug: aws-backup-list-frameworks-input
- name: ListFrameworksOutput
  property_count: 2
  slug: aws-backup-list-frameworks-output
- name: ListGatewaysInput
  property_count: 2
  slug: aws-backup-list-gateways-input
- name: ListGatewaysOutput
  property_count: 2
  slug: aws-backup-list-gateways-output
- name: ListHypervisorsInput
  property_count: 2
  slug: aws-backup-list-hypervisors-input
- name: ListHypervisorsOutput
  property_count: 2
  slug: aws-backup-list-hypervisors-output
- name: ListIndexedRecoveryPointsInput
  property_count: 7
  slug: aws-backup-list-indexed-recovery-points-input
- name: ListLegalHoldsInput
  property_count: 2
  slug: aws-backup-list-legal-holds-input
- name: ListLegalHoldsOutput
  property_count: 2
  slug: aws-backup-list-legal-holds-output
- name: ListProtectedResourcesByBackupVaultInput
  property_count: 4
  slug: aws-backup-list-protected-resources-by-backup-vault-input
- name: ListProtectedResourcesByBackupVaultOutput
  property_count: 2
  slug: aws-backup-list-protected-resources-by-backup-vault-output
- name: ListProtectedResourcesInput
  property_count: 2
  slug: aws-backup-list-protected-resources-input
- name: ListProtectedResourcesOutput
  property_count: 2
  slug: aws-backup-list-protected-resources-output
- name: ListRecoveryPointsByBackupVaultInput
  property_count: 10
  slug: aws-backup-list-recovery-points-by-backup-vault-input
- name: ListRecoveryPointsByResourceInput
  property_count: 4
  slug: aws-backup-list-recovery-points-by-resource-input
- name: ListRecoveryPointsByResourceOutput
  property_count: 2
  slug: aws-backup-list-recovery-points-by-resource-output
- name: ListReportPlansInput
  property_count: 2
  slug: aws-backup-list-report-plans-input
- name: ListReportPlansOutput
  property_count: 2
  slug: aws-backup-list-report-plans-output
- name: ListRestoreAccessBackupVaultsInput
  property_count: 3
  slug: aws-backup-list-restore-access-backup-vaults-input
- name: ListRestoreAccessBackupVaultsOutput
  property_count: 2
  slug: aws-backup-list-restore-access-backup-vaults-output
- name: ListRestoreJobsByProtectedResourceInput
  property_count: 6
  slug: aws-backup-list-restore-jobs-by-protected-resource-input
- name: ListRestoreJobsByProtectedResourceOutput
  property_count: 2
  slug: aws-backup-list-restore-jobs-by-protected-resource-output
- name: ListRestoreJobsInput
  property_count: 11
  slug: aws-backup-list-restore-jobs-input
- name: ListRestoreJobsOutput
  property_count: 2
  slug: aws-backup-list-restore-jobs-output
- name: ListRestoreTestingPlansInput
  property_count: 2
  slug: aws-backup-list-restore-testing-plans-input
- name: ListRestoreTestingPlansOutput
  property_count: 2
  slug: aws-backup-list-restore-testing-plans-output
- name: ListRestoreTestingSelectionsInput
  property_count: 3
  slug: aws-backup-list-restore-testing-selections-input
- name: ListRestoreTestingSelectionsOutput
  property_count: 2
  slug: aws-backup-list-restore-testing-selections-output
- name: ListScanJobsInput
  property_count: 12
  slug: aws-backup-list-scan-jobs-input
- name: ListScanJobsOutput
  property_count: 2
  slug: aws-backup-list-scan-jobs-output
- name: ListSearchJobsInput
  property_count: 3
  slug: aws-backup-list-search-jobs-input
- name: ListSearchJobsOutput
  property_count: 2
  slug: aws-backup-list-search-jobs-output
- name: ListSearchResultExportJobsInput
  property_count: 4
  slug: aws-backup-list-search-result-export-jobs-input
- name: ListTagsForResourceInput
  property_count: 1
  slug: aws-backup-list-tags-for-resource-input
- name: ListTagsForResourceOutput
  property_count: 2
  slug: aws-backup-list-tags-for-resource-output
- name: ListTagsInput
  property_count: 3
  slug: aws-backup-list-tags-input
- name: ListTagsOutput
  property_count: 2
  slug: aws-backup-list-tags-output
- name: ListTieringConfigurationsInput
  property_count: 2
  slug: aws-backup-list-tiering-configurations-input
- name: ListTieringConfigurationsOutput
  property_count: 2
  slug: aws-backup-list-tiering-configurations-output
- name: PutBackupVaultAccessPolicyInput
  property_count: 2
  slug: aws-backup-put-backup-vault-access-policy-input
- name: PutBackupVaultLockConfigurationInput
  property_count: 4
  slug: aws-backup-put-backup-vault-lock-configuration-input
- name: PutBackupVaultNotificationsInput
  property_count: 3
  slug: aws-backup-put-backup-vault-notifications-input
- name: RevokeRestoreAccessBackupVaultInput
  property_count: 3
  slug: aws-backup-revoke-restore-access-backup-vault-input
- name: StartBackupJobInput
  property_count: 11
  slug: aws-backup-start-backup-job-input
- name: StartBackupJobOutput
  property_count: 4
  slug: aws-backup-start-backup-job-output
- name: StartCopyJobInput
  property_count: 6
  slug: aws-backup-start-copy-job-input
- name: StartCopyJobOutput
  property_count: 3
  slug: aws-backup-start-copy-job-output
- name: StartRestoreJobInput
  property_count: 6
  slug: aws-backup-start-restore-job-input
- name: StartScanJobInput
  property_count: 9
  slug: aws-backup-start-scan-job-input
- name: StartSearchJobInput
  property_count: 6
  slug: aws-backup-start-search-job-input
- name: StartSearchJobOutput
  property_count: 3
  slug: aws-backup-start-search-job-output
- name: StartSearchResultExportJobInput
  property_count: 5
  slug: aws-backup-start-search-result-export-job-input
- name: TagResourceInput
  property_count: 2
  slug: aws-backup-tag-resource-input
- name: UntagResourceRequest
  property_count: 2
  slug: aws-backup-untag-resource-request
- name: UpdateBackupPlanOutput
  property_count: 6
  slug: aws-backup-update-backup-plan-output
- name: UpdateHypervisorInput
  property_count: 6
  slug: aws-backup-update-hypervisor-input
- name: UpdateRecoveryPointIndexSettingsOutput
  property_count: 4
  slug: aws-backup-update-recovery-point-index-settings-output
- name: UpdateRecoveryPointLifecycleInput
  property_count: 3
  slug: aws-backup-update-recovery-point-lifecycle-input
- name: UpdateRegionSettingsInput
  property_count: 2
  slug: aws-backup-update-region-settings-input
- name: UpdateRestoreTestingPlanOutput
  property_count: 4
  slug: aws-backup-update-restore-testing-plan-output
- name: UpdateRestoreTestingSelectionOutput
  property_count: 5
  slug: aws-backup-update-restore-testing-selection-output
- name: UpdateTieringConfigurationInput
  property_count: 2
  slug: aws-backup-update-tiering-configuration-input
- name: UpdateTieringConfigurationOutput
  property_count: 4
  slug: aws-backup-update-tiering-configuration-output
jsonld:
- class_count: 120
  name: Aws Backup Context
  property_count: 193
  slug: aws-backup-context
layout: provider
modified: '2026-09-16'
name: AWS Backup
nav: Providers
network: true
overview: 'AWS Backup is listed with 27 APIs on the [APIs.io](https://apis.io/) network, including Jobs API, Plans API, Selections API, and 24 more. Tagged areas include Backup, Data Protection, Disaster Recovery, Amazon Web Services, and Managed Service.


  The AWS Backup catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AWS Backup''s developer surface includes CLI, changelog, support, signup flow, sandbox, getting-started guide, authentication, and 37 more developer resources.'
plans:
- name: AWS Backup Plans Pricing
  plan_count: 1
  slug: aws-backup-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 7
  name: AWS Backup Rate Limits
  slug: aws-backup-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: AWS Backup API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: aws-backup-rules
score:
  band: exemplar
  composite: 72.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.24
  coverage:
    artifact_dirs: 35
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 82.0
    developer_ergonomics: 71.5
    discoverability: 91.1
    operational_transparency: 71.4
  previous_composite: 72.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 26
    mcp: derived
    skills: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/aws-backup/aws-backup-2026-06-20T172742.png
security:
- kind: authentication
  name: AWS Backup Authentication
  slug: aws-backup-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AWS Backup Domain Security
  slug: aws-backup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AWS Backup Vulnerability Disclosure
  slug: aws-backup-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: AWS Backup Trust Center
  slug: aws-backup-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: aws-backup-on-demand-backup
  slug: aws-backup-on-demand-backup
  url: https://artifacts.apis.io/aws-backup/skills/aws-backup-on-demand-backup.md
- name: aws-backup-restore-recovery-point
  slug: aws-backup-restore-recovery-point
  url: https://artifacts.apis.io/aws-backup/skills/aws-backup-restore-recovery-point.md
slug: aws-backup
tags:
- Backup
- Data Protection
- Disaster Recovery
- Amazon Web Services
- Managed Service
- Compliance
website: https://aws.amazon.com/backup/
---
