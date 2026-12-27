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
  band: agent-aware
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
    idempotency: false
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
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 6
  name: Amazon Audit Manager Agentic Access
  operation_count: 62
  slug: amazon-audit-manager-agentic-access
  summary_line: 62 operations · 31 acting · 6 human-in-the-loop
api_count: 12
apis:
- baseURL: https://auditmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing compliance assessments
  name: Amazon Audit Manager Assessments API
  slug: amazon-audit-manager-assessments-api
- baseURL: https://auditmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing compliance controls
  name: Amazon Audit Manager Controls API
  slug: amazon-audit-manager-controls-api
- baseURL: https://auditmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing audit evidence
  name: Amazon Audit Manager Evidence API
  slug: amazon-audit-manager-evidence-api
- baseURL: https://auditmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing compliance frameworks
  name: Amazon Audit Manager Frameworks API
  slug: amazon-audit-manager-frameworks-api
- baseURL: https://auditmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for generating assessment reports
  name: Amazon Audit Manager Reports API
  slug: amazon-audit-manager-reports-api
- baseURL: https://auditmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for configuring Audit Manager settings
  name: Amazon Audit Manager Settings API
  slug: amazon-audit-manager-settings-api
- baseURL: https://auditmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Audit Manager Account API from Amazon Audit Manager — 6 operation(s) for audit manager account.
  name: Amazon Audit Manager Audit Manager Account API
  slug: amazon-audit-manager-account-api
- baseURL: https://auditmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Audit Manager Assessmentframeworksharerequests API from Amazon Audit Manager — 2 operation(s) for audit manager assessmentframeworksharerequests.
  name: Amazon Audit Manager Audit Manager Assessmentframeworksharerequests API
  slug: amazon-audit-manager-assessmentframeworksharerequests-api
- baseURL: https://auditmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Audit Manager Delegations API from Amazon Audit Manager — 2 operation(s) for audit manager delegations.
  name: Amazon Audit Manager Audit Manager Delegations API
  slug: amazon-audit-manager-delegations-api
- baseURL: https://auditmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Audit Manager Insights API from Amazon Audit Manager — 6 operation(s) for audit manager insights.
  name: Amazon Audit Manager Audit Manager Insights API
  slug: amazon-audit-manager-insights-api
- baseURL: https://auditmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Audit Manager Operations API from Amazon Audit Manager — 18 operation(s) for audit manager operations.
  name: Amazon Audit Manager Audit Manager Operations API
  slug: amazon-audit-manager-operations-api
- baseURL: https://auditmanager.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Audit Manager Tags API from Amazon Audit Manager — 1 operation(s) for audit manager tags.
  name: Amazon Audit Manager Audit Manager Tags API
  slug: amazon-audit-manager-tags-api
artifact_total: 277
collections:
- collection_type: open
  name: Amazon Audit Manager Assessments API
  slug: open-amazon-audit-manager-assessments-api
- collection_type: open
  name: Amazon Audit Manager Assessments Controls API
  slug: open-amazon-audit-manager-controls-api
- collection_type: open
  name: Amazon Audit Manager Assessments Evidence API
  slug: open-amazon-audit-manager-evidence-api
- collection_type: open
  name: Amazon Audit Manager Assessments Frameworks API
  slug: open-amazon-audit-manager-frameworks-api
- collection_type: open
  name: Amazon Audit Manager Assessments Reports API
  slug: open-amazon-audit-manager-reports-api
- collection_type: open
  name: Amazon Audit Manager Assessments Settings API
  slug: open-amazon-audit-manager-settings-api
common:
- group: operate
  href: https://artifacts.apis.io/amazon-audit-manager/rate-limits/amazon-audit-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-audit-manager-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-audit-manager/plans/amazon-audit-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-audit-manager-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/amazon-audit-manager/rules/amazon-audit-manager-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-audit-manager-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-audit-manager/rules/amazon-audit-manager-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-audit-manager-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-audit-manager/rules/amazon-audit-manager-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-audit-manager-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-audit-manager/json-ld/amazon-audit-manager-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-audit-manager-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-audit-manager/vocabulary/amazon-audit-manager-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-audit-manager-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-audit-manager/data-model/amazon-audit-manager-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-audit-manager-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-audit-manager/cli/amazon-audit-manager-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-audit-manager-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/audit-manager/latest/userguide/audit-manager-availability-change.html
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: design
  href: https://artifacts.apis.io/amazon-audit-manager/lifecycle/amazon-audit-manager-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-audit-manager-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-audit-manager/errors/amazon-audit-manager-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-audit-manager-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-audit-manager/conformance/amazon-audit-manager-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-audit-manager-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-audit-manager/llms/amazon-audit-manager-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-audit-manager-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-audit-manager/llms/amazon-audit-manager-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-audit-manager-api-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-audit-manager/well-known/amazon-audit-manager-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-audit-manager-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-audit-manager/well-known/amazon-audit-manager-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-audit-manager-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-audit-manager/hosts/amazon-audit-manager-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-audit-manager-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-audit-manager/vendors/amazon-audit-manager-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-audit-manager-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-audit-manager/packages/amazon-audit-manager-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-audit-manager-packages.yml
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
  href: https://artifacts.apis.io/amazon-audit-manager/security/amazon-audit-manager-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-audit-manager-trust-center.yml
- group: other
  href: https://artifacts.apis.io/amazon-audit-manager/capabilities/amazon-audit-manager-capability-edges.yml
  title: Amazon Audit Manager Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-audit-manager-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/audit-manager/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/audit-manager/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/audit-manager/latest/userguide/what-is.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/audit-manager/latest/APIReference/Welcome.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/audit-manager/latest/userguide/getting-started.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.aws.amazon.com/audit-manager/latest/userguide/doc-history.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: agent
  href: https://artifacts.apis.io/amazon-audit-manager/mcp/amazon-audit-manager-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-audit-manager-mcp.yml
- group: other
  href: https://artifacts.apis.io/amazon-audit-manager/overlays/amazon-audit-manager-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-audit-manager-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-audit-manager/agentic-access/amazon-audit-manager-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-audit-manager-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-audit-manager/security/amazon-audit-manager-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-audit-manager-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-audit-manager/security/amazon-audit-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-audit-manager-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-audit-manager/authentication/amazon-audit-manager-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-audit-manager-authentication.yml
created: '2026-03-16'
description: AWS Audit Manager helps you continuously audit your AWS usage to simplify how you assess risk and compliance with regulations and industry standards.
examples:
- key_count: 3
  name: Audit Manager Assessment Control Example
  slug: audit-manager-assessment-control-example
- key_count: 3
  name: Audit Manager Assessment Control Set Example
  slug: audit-manager-assessment-control-set-example
- key_count: 3
  name: Audit Manager Assessment Example
  slug: audit-manager-assessment-example
- key_count: 3
  name: Audit Manager Assessment Framework Example
  slug: audit-manager-assessment-framework-example
- key_count: 3
  name: Audit Manager Assessment Framework Metadata Example
  slug: audit-manager-assessment-framework-metadata-example
- key_count: 3
  name: Audit Manager Assessment Metadata Example
  slug: audit-manager-assessment-metadata-example
- key_count: 3
  name: Audit Manager Assessment Metadata Item Example
  slug: audit-manager-assessment-metadata-item-example
- key_count: 3
  name: Audit Manager Assessment Report Example
  slug: audit-manager-assessment-report-example
- key_count: 3
  name: Audit Manager Assessment Report Metadata Example
  slug: audit-manager-assessment-report-metadata-example
- key_count: 3
  name: Audit Manager Assessment Reports Destination Example
  slug: audit-manager-assessment-reports-destination-example
- key_count: 3
  name: Audit Manager Aws Account Example
  slug: audit-manager-aws-account-example
- key_count: 3
  name: Audit Manager Aws Service Example
  slug: audit-manager-aws-service-example
- key_count: 3
  name: Audit Manager Control Comment Example
  slug: audit-manager-control-comment-example
- key_count: 3
  name: Audit Manager Control Example
  slug: audit-manager-control-example
- key_count: 3
  name: Audit Manager Control Mapping Source Example
  slug: audit-manager-control-mapping-source-example
- key_count: 3
  name: Audit Manager Control Metadata Example
  slug: audit-manager-control-metadata-example
- key_count: 3
  name: Audit Manager Control Set Example
  slug: audit-manager-control-set-example
- key_count: 3
  name: Audit Manager Create Assessment Framework Control Example
  slug: audit-manager-create-assessment-framework-control-example
- key_count: 3
  name: Audit Manager Create Assessment Framework Control Set Example
  slug: audit-manager-create-assessment-framework-control-set-example
- key_count: 3
  name: Audit Manager Create Assessment Framework Request Example
  slug: audit-manager-create-assessment-framework-request-example
- key_count: 3
  name: Audit Manager Create Assessment Framework Response Example
  slug: audit-manager-create-assessment-framework-response-example
- key_count: 3
  name: Audit Manager Create Assessment Report Request Example
  slug: audit-manager-create-assessment-report-request-example
- key_count: 3
  name: Audit Manager Create Assessment Report Response Example
  slug: audit-manager-create-assessment-report-response-example
- key_count: 3
  name: Audit Manager Create Assessment Request Example
  slug: audit-manager-create-assessment-request-example
- key_count: 3
  name: Audit Manager Create Assessment Response Example
  slug: audit-manager-create-assessment-response-example
- key_count: 3
  name: Audit Manager Create Control Mapping Source Example
  slug: audit-manager-create-control-mapping-source-example
- key_count: 3
  name: Audit Manager Create Control Request Example
  slug: audit-manager-create-control-request-example
- key_count: 3
  name: Audit Manager Create Control Response Example
  slug: audit-manager-create-control-response-example
- key_count: 3
  name: Audit Manager Delegation Example
  slug: audit-manager-delegation-example
- key_count: 3
  name: Audit Manager Delete Assessment Framework Response Example
  slug: audit-manager-delete-assessment-framework-response-example
- key_count: 3
  name: Audit Manager Delete Assessment Response Example
  slug: audit-manager-delete-assessment-response-example
- key_count: 3
  name: Audit Manager Delete Control Response Example
  slug: audit-manager-delete-control-response-example
- key_count: 3
  name: Audit Manager Evidence Example
  slug: audit-manager-evidence-example
- key_count: 3
  name: Audit Manager Evidence Folder Example
  slug: audit-manager-evidence-folder-example
- key_count: 3
  name: Audit Manager Framework Example
  slug: audit-manager-framework-example
- key_count: 3
  name: Audit Manager Framework Metadata Example
  slug: audit-manager-framework-metadata-example
- key_count: 3
  name: Audit Manager Get Assessment Framework Response Example
  slug: audit-manager-get-assessment-framework-response-example
- key_count: 3
  name: Audit Manager Get Assessment Response Example
  slug: audit-manager-get-assessment-response-example
- key_count: 3
  name: Audit Manager Get Control Response Example
  slug: audit-manager-get-control-response-example
- key_count: 3
  name: Audit Manager Get Evidence Folders By Assessment Control Response Example
  slug: audit-manager-get-evidence-folders-by-assessment-control-response-example
- key_count: 3
  name: Audit Manager Get Settings Response Example
  slug: audit-manager-get-settings-response-example
- key_count: 3
  name: Audit Manager List Assessment Frameworks Response Example
  slug: audit-manager-list-assessment-frameworks-response-example
- key_count: 3
  name: Audit Manager List Assessment Reports Response Example
  slug: audit-manager-list-assessment-reports-response-example
- key_count: 3
  name: Audit Manager List Assessments Response Example
  slug: audit-manager-list-assessments-response-example
- key_count: 3
  name: Audit Manager List Controls Response Example
  slug: audit-manager-list-controls-response-example
- key_count: 3
  name: Audit Manager List Evidence Response Example
  slug: audit-manager-list-evidence-response-example
- key_count: 3
  name: Audit Manager Resource Example
  slug: audit-manager-resource-example
- key_count: 3
  name: Audit Manager Role Example
  slug: audit-manager-role-example
- key_count: 3
  name: Audit Manager Scope Example
  slug: audit-manager-scope-example
- key_count: 3
  name: Audit Manager Settings Example
  slug: audit-manager-settings-example
- key_count: 3
  name: Audit Manager Source Keyword Example
  slug: audit-manager-source-keyword-example
- key_count: 3
  name: Audit Manager Update Assessment Framework Control Set Example
  slug: audit-manager-update-assessment-framework-control-set-example
- key_count: 3
  name: Audit Manager Update Assessment Framework Request Example
  slug: audit-manager-update-assessment-framework-request-example
- key_count: 3
  name: Audit Manager Update Assessment Framework Response Example
  slug: audit-manager-update-assessment-framework-response-example
- key_count: 3
  name: Audit Manager Update Assessment Request Example
  slug: audit-manager-update-assessment-request-example
- key_count: 3
  name: Audit Manager Update Assessment Response Example
  slug: audit-manager-update-assessment-response-example
- key_count: 3
  name: Audit Manager Update Assessment Status Request Example
  slug: audit-manager-update-assessment-status-request-example
- key_count: 3
  name: Audit Manager Update Assessment Status Response Example
  slug: audit-manager-update-assessment-status-response-example
- key_count: 3
  name: Audit Manager Update Control Request Example
  slug: audit-manager-update-control-request-example
- key_count: 3
  name: Audit Manager Update Control Response Example
  slug: audit-manager-update-control-response-example
- key_count: 3
  name: Audit Manager Update Settings Request Example
  slug: audit-manager-update-settings-request-example
- key_count: 3
  name: Audit Manager Update Settings Response Example
  slug: audit-manager-update-settings-response-example
features:
- Continuous compliance monitoring with automated evidence collection
- Pre-built frameworks for SOC 2, PCI DSS, HIPAA, GDPR, and more
- Custom framework and control creation for internal policies
- Automated evidence collection from AWS Config, Security Hub, and CloudTrail
- Evidence folder organization by control and control set
- Assessment delegation to process owners and resource owners
- Assessment report generation in PDF format
- Multi-account support through AWS Organizations
- Evidence finder for cross-assessment evidence search
- Integration with AWS Security Hub for security findings
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-audit-manager.png
integrations:
- AWS Config
- AWS Security Hub
- AWS CloudTrail
- AWS IAM
- Amazon S3
- Amazon SNS
- AWS Organizations
- AWS KMS
- Amazon CloudWatch
- AWS Systems Manager
json_schemas:
- name: BatchCreateDelegationByAssessmentRequest
  property_count: 2
  slug: amazon-audit-manager-batch-create-delegation-by-assessment-request
- name: BatchCreateDelegationByAssessmentResponse
  property_count: 2
  slug: amazon-audit-manager-batch-create-delegation-by-assessment-response
- name: BatchDeleteDelegationByAssessmentRequest
  property_count: 2
  slug: amazon-audit-manager-batch-delete-delegation-by-assessment-request
- name: BatchDeleteDelegationByAssessmentResponse
  property_count: 1
  slug: amazon-audit-manager-batch-delete-delegation-by-assessment-response
- name: DeleteAssessmentFrameworkShareRequest
  property_count: 2
  slug: amazon-audit-manager-delete-assessment-framework-share-request
- name: DeleteAssessmentFrameworkShareResponse
  property_count: 0
  slug: amazon-audit-manager-delete-assessment-framework-share-response
- name: GetAccountStatusResponse
  property_count: 1
  slug: amazon-audit-manager-get-account-status-response
- name: GetChangeLogsRequest
  property_count: 5
  slug: amazon-audit-manager-get-change-logs-request
- name: GetDelegationsRequest
  property_count: 2
  slug: amazon-audit-manager-get-delegations-request
- name: GetDelegationsResponse
  property_count: 2
  slug: amazon-audit-manager-get-delegations-response
- name: GetEvidenceFoldersByAssessmentControlRequest
  property_count: 5
  slug: amazon-audit-manager-get-evidence-folders-by-assessment-control-request
- name: GetOrganizationAdminAccountResponse
  property_count: 2
  slug: amazon-audit-manager-get-organization-admin-account-response
- name: ListAssessmentControlInsightsByControlDomainRequest
  property_count: 4
  slug: amazon-audit-manager-list-assessment-control-insights-by-control-domain-request
- name: ListAssessmentControlInsightsByControlDomainResponse
  property_count: 2
  slug: amazon-audit-manager-list-assessment-control-insights-by-control-domain-response
- name: ListAssessmentFrameworkShareRequestsRequest
  property_count: 3
  slug: amazon-audit-manager-list-assessment-framework-share-requests-request
- name: ListAssessmentFrameworkShareRequestsResponse
  property_count: 2
  slug: amazon-audit-manager-list-assessment-framework-share-requests-response
- name: ListControlDomainInsightsByAssessmentRequest
  property_count: 3
  slug: amazon-audit-manager-list-control-domain-insights-by-assessment-request
- name: ListControlDomainInsightsByAssessmentResponse
  property_count: 2
  slug: amazon-audit-manager-list-control-domain-insights-by-assessment-response
- name: ListControlInsightsByControlDomainRequest
  property_count: 3
  slug: amazon-audit-manager-list-control-insights-by-control-domain-request
- name: ListControlInsightsByControlDomainResponse
  property_count: 2
  slug: amazon-audit-manager-list-control-insights-by-control-domain-response
- name: ListKeywordsForDataSourceRequest
  property_count: 3
  slug: amazon-audit-manager-list-keywords-for-data-source-request
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-audit-manager-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-audit-manager-list-tags-for-resource-response
- name: RegisterAccountRequest
  property_count: 2
  slug: amazon-audit-manager-register-account-request
- name: RegisterAccountResponse
  property_count: 1
  slug: amazon-audit-manager-register-account-response
- name: RegisterOrganizationAdminAccountRequest
  property_count: 1
  slug: amazon-audit-manager-register-organization-admin-account-request
- name: RegisterOrganizationAdminAccountResponse
  property_count: 2
  slug: amazon-audit-manager-register-organization-admin-account-response
- name: StartAssessmentFrameworkShareRequest
  property_count: 4
  slug: amazon-audit-manager-start-assessment-framework-share-request
- name: TagResourceRequest
  property_count: 2
  slug: amazon-audit-manager-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-audit-manager-tag-resource-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-audit-manager-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-audit-manager-untag-resource-response
- name: UpdateAssessmentControlSetStatusRequest
  property_count: 4
  slug: amazon-audit-manager-update-assessment-control-set-status-request
- name: UpdateAssessmentFrameworkShareRequest
  property_count: 3
  slug: amazon-audit-manager-update-assessment-framework-share-request
- name: UpdateAssessmentFrameworkShareResponse
  property_count: 1
  slug: amazon-audit-manager-update-assessment-framework-share-response
- name: ValidateAssessmentReportIntegrityResponse
  property_count: 5
  slug: amazon-audit-manager-validate-assessment-report-integrity-response
- name: AssessmentControl
  property_count: 0
  slug: audit-manager-assessment-control
- name: AssessmentControlSet
  property_count: 0
  slug: audit-manager-assessment-control-set
- name: AssessmentFrameworkMetadata
  property_count: 0
  slug: audit-manager-assessment-framework-metadata
- name: AssessmentFramework
  property_count: 0
  slug: audit-manager-assessment-framework
- name: AssessmentMetadataItem
  property_count: 0
  slug: audit-manager-assessment-metadata-item
- name: AssessmentMetadata
  property_count: 0
  slug: audit-manager-assessment-metadata
- name: AssessmentReportMetadata
  property_count: 0
  slug: audit-manager-assessment-report-metadata
- name: AssessmentReport
  property_count: 0
  slug: audit-manager-assessment-report
- name: AssessmentReportsDestination
  property_count: 0
  slug: audit-manager-assessment-reports-destination
- name: Assessment
  property_count: 0
  slug: audit-manager-assessment
- name: AWSAccount
  property_count: 0
  slug: audit-manager-aws-account
- name: AWSService
  property_count: 0
  slug: audit-manager-aws-service
- name: ControlComment
  property_count: 0
  slug: audit-manager-control-comment
- name: ControlMappingSource
  property_count: 0
  slug: audit-manager-control-mapping-source
- name: ControlMetadata
  property_count: 0
  slug: audit-manager-control-metadata
- name: Control
  property_count: 0
  slug: audit-manager-control
- name: ControlSet
  property_count: 0
  slug: audit-manager-control-set
- name: CreateAssessmentFrameworkControl
  property_count: 0
  slug: audit-manager-create-assessment-framework-control
- name: CreateAssessmentFrameworkControlSet
  property_count: 0
  slug: audit-manager-create-assessment-framework-control-set
- name: CreateAssessmentFrameworkRequest
  property_count: 0
  slug: audit-manager-create-assessment-framework-request
- name: CreateAssessmentFrameworkResponse
  property_count: 0
  slug: audit-manager-create-assessment-framework-response
- name: CreateAssessmentReportRequest
  property_count: 0
  slug: audit-manager-create-assessment-report-request
- name: CreateAssessmentReportResponse
  property_count: 0
  slug: audit-manager-create-assessment-report-response
- name: CreateAssessmentRequest
  property_count: 0
  slug: audit-manager-create-assessment-request
- name: CreateAssessmentResponse
  property_count: 0
  slug: audit-manager-create-assessment-response
- name: CreateControlMappingSource
  property_count: 0
  slug: audit-manager-create-control-mapping-source
- name: CreateControlRequest
  property_count: 0
  slug: audit-manager-create-control-request
- name: CreateControlResponse
  property_count: 0
  slug: audit-manager-create-control-response
- name: Delegation
  property_count: 0
  slug: audit-manager-delegation
- name: DeleteAssessmentFrameworkResponse
  property_count: 0
  slug: audit-manager-delete-assessment-framework-response
- name: DeleteAssessmentResponse
  property_count: 0
  slug: audit-manager-delete-assessment-response
- name: DeleteControlResponse
  property_count: 0
  slug: audit-manager-delete-control-response
- name: EvidenceFolder
  property_count: 0
  slug: audit-manager-evidence-folder
- name: Evidence
  property_count: 0
  slug: audit-manager-evidence
- name: FrameworkMetadata
  property_count: 0
  slug: audit-manager-framework-metadata
- name: Framework
  property_count: 0
  slug: audit-manager-framework
- name: GetAssessmentFrameworkResponse
  property_count: 0
  slug: audit-manager-get-assessment-framework-response
- name: GetAssessmentResponse
  property_count: 0
  slug: audit-manager-get-assessment-response
- name: GetControlResponse
  property_count: 0
  slug: audit-manager-get-control-response
- name: GetEvidenceFoldersByAssessmentControlResponse
  property_count: 0
  slug: audit-manager-get-evidence-folders-by-assessment-control-response
- name: GetSettingsResponse
  property_count: 0
  slug: audit-manager-get-settings-response
- name: ListAssessmentFrameworksResponse
  property_count: 0
  slug: audit-manager-list-assessment-frameworks-response
- name: ListAssessmentReportsResponse
  property_count: 0
  slug: audit-manager-list-assessment-reports-response
- name: ListAssessmentsResponse
  property_count: 0
  slug: audit-manager-list-assessments-response
- name: ListControlsResponse
  property_count: 0
  slug: audit-manager-list-controls-response
- name: ListEvidenceResponse
  property_count: 0
  slug: audit-manager-list-evidence-response
- name: Resource
  property_count: 0
  slug: audit-manager-resource
- name: Role
  property_count: 0
  slug: audit-manager-role
- name: Scope
  property_count: 0
  slug: audit-manager-scope
- name: Settings
  property_count: 0
  slug: audit-manager-settings
- name: SourceKeyword
  property_count: 0
  slug: audit-manager-source-keyword
- name: UpdateAssessmentFrameworkControlSet
  property_count: 0
  slug: audit-manager-update-assessment-framework-control-set
- name: UpdateAssessmentFrameworkRequest
  property_count: 0
  slug: audit-manager-update-assessment-framework-request
- name: UpdateAssessmentFrameworkResponse
  property_count: 0
  slug: audit-manager-update-assessment-framework-response
- name: UpdateAssessmentRequest
  property_count: 0
  slug: audit-manager-update-assessment-request
- name: UpdateAssessmentResponse
  property_count: 0
  slug: audit-manager-update-assessment-response
- name: UpdateAssessmentStatusRequest
  property_count: 0
  slug: audit-manager-update-assessment-status-request
- name: UpdateAssessmentStatusResponse
  property_count: 0
  slug: audit-manager-update-assessment-status-response
- name: UpdateControlRequest
  property_count: 0
  slug: audit-manager-update-control-request
- name: UpdateControlResponse
  property_count: 0
  slug: audit-manager-update-control-response
- name: UpdateSettingsRequest
  property_count: 0
  slug: audit-manager-update-settings-request
- name: UpdateSettingsResponse
  property_count: 0
  slug: audit-manager-update-settings-response
json_structures:
- name: Audit Manager Assessment Control Set Structure
  property_count: 0
  slug: audit-manager-assessment-control-set-structure
- name: Audit Manager Assessment Control Structure
  property_count: 0
  slug: audit-manager-assessment-control-structure
- name: Audit Manager Assessment Framework Metadata Structure
  property_count: 0
  slug: audit-manager-assessment-framework-metadata-structure
- name: Audit Manager Assessment Framework Structure
  property_count: 0
  slug: audit-manager-assessment-framework-structure
- name: Audit Manager Assessment Metadata Item Structure
  property_count: 0
  slug: audit-manager-assessment-metadata-item-structure
- name: Audit Manager Assessment Metadata Structure
  property_count: 0
  slug: audit-manager-assessment-metadata-structure
- name: Audit Manager Assessment Report Metadata Structure
  property_count: 0
  slug: audit-manager-assessment-report-metadata-structure
- name: Audit Manager Assessment Report Structure
  property_count: 0
  slug: audit-manager-assessment-report-structure
- name: Audit Manager Assessment Reports Destination Structure
  property_count: 0
  slug: audit-manager-assessment-reports-destination-structure
- name: Audit Manager Assessment Structure
  property_count: 0
  slug: audit-manager-assessment-structure
- name: Audit Manager Aws Account Structure
  property_count: 0
  slug: audit-manager-aws-account-structure
- name: Audit Manager Aws Service Structure
  property_count: 0
  slug: audit-manager-aws-service-structure
- name: Audit Manager Control Comment Structure
  property_count: 0
  slug: audit-manager-control-comment-structure
- name: Audit Manager Control Mapping Source Structure
  property_count: 0
  slug: audit-manager-control-mapping-source-structure
- name: Audit Manager Control Metadata Structure
  property_count: 0
  slug: audit-manager-control-metadata-structure
- name: Audit Manager Control Set Structure
  property_count: 0
  slug: audit-manager-control-set-structure
- name: Audit Manager Control Structure
  property_count: 0
  slug: audit-manager-control-structure
- name: Audit Manager Create Assessment Framework Control Set Structure
  property_count: 0
  slug: audit-manager-create-assessment-framework-control-set-structure
- name: Audit Manager Create Assessment Framework Control Structure
  property_count: 0
  slug: audit-manager-create-assessment-framework-control-structure
- name: Audit Manager Create Assessment Framework Request Structure
  property_count: 0
  slug: audit-manager-create-assessment-framework-request-structure
- name: Audit Manager Create Assessment Framework Response Structure
  property_count: 0
  slug: audit-manager-create-assessment-framework-response-structure
- name: Audit Manager Create Assessment Report Request Structure
  property_count: 0
  slug: audit-manager-create-assessment-report-request-structure
- name: Audit Manager Create Assessment Report Response Structure
  property_count: 0
  slug: audit-manager-create-assessment-report-response-structure
- name: Audit Manager Create Assessment Request Structure
  property_count: 0
  slug: audit-manager-create-assessment-request-structure
- name: Audit Manager Create Assessment Response Structure
  property_count: 0
  slug: audit-manager-create-assessment-response-structure
- name: Audit Manager Create Control Mapping Source Structure
  property_count: 0
  slug: audit-manager-create-control-mapping-source-structure
- name: Audit Manager Create Control Request Structure
  property_count: 0
  slug: audit-manager-create-control-request-structure
- name: Audit Manager Create Control Response Structure
  property_count: 0
  slug: audit-manager-create-control-response-structure
- name: Audit Manager Delegation Structure
  property_count: 0
  slug: audit-manager-delegation-structure
- name: Audit Manager Delete Assessment Framework Response Structure
  property_count: 0
  slug: audit-manager-delete-assessment-framework-response-structure
- name: Audit Manager Delete Assessment Response Structure
  property_count: 0
  slug: audit-manager-delete-assessment-response-structure
- name: Audit Manager Delete Control Response Structure
  property_count: 0
  slug: audit-manager-delete-control-response-structure
- name: Audit Manager Evidence Folder Structure
  property_count: 0
  slug: audit-manager-evidence-folder-structure
- name: Audit Manager Evidence Structure
  property_count: 0
  slug: audit-manager-evidence-structure
- name: Audit Manager Framework Metadata Structure
  property_count: 0
  slug: audit-manager-framework-metadata-structure
- name: Audit Manager Framework Structure
  property_count: 0
  slug: audit-manager-framework-structure
- name: Audit Manager Get Assessment Framework Response Structure
  property_count: 0
  slug: audit-manager-get-assessment-framework-response-structure
- name: Audit Manager Get Assessment Response Structure
  property_count: 0
  slug: audit-manager-get-assessment-response-structure
- name: Audit Manager Get Control Response Structure
  property_count: 0
  slug: audit-manager-get-control-response-structure
- name: Audit Manager Get Evidence Folders By Assessment Control Response Structure
  property_count: 0
  slug: audit-manager-get-evidence-folders-by-assessment-control-response-structure
- name: Audit Manager Get Settings Response Structure
  property_count: 0
  slug: audit-manager-get-settings-response-structure
- name: Audit Manager List Assessment Frameworks Response Structure
  property_count: 0
  slug: audit-manager-list-assessment-frameworks-response-structure
- name: Audit Manager List Assessment Reports Response Structure
  property_count: 0
  slug: audit-manager-list-assessment-reports-response-structure
- name: Audit Manager List Assessments Response Structure
  property_count: 0
  slug: audit-manager-list-assessments-response-structure
- name: Audit Manager List Controls Response Structure
  property_count: 0
  slug: audit-manager-list-controls-response-structure
- name: Audit Manager List Evidence Response Structure
  property_count: 0
  slug: audit-manager-list-evidence-response-structure
- name: Audit Manager Resource Structure
  property_count: 0
  slug: audit-manager-resource-structure
- name: Audit Manager Role Structure
  property_count: 0
  slug: audit-manager-role-structure
- name: Audit Manager Scope Structure
  property_count: 0
  slug: audit-manager-scope-structure
- name: Audit Manager Settings Structure
  property_count: 0
  slug: audit-manager-settings-structure
- name: Audit Manager Source Keyword Structure
  property_count: 0
  slug: audit-manager-source-keyword-structure
- name: Audit Manager Update Assessment Framework Control Set Structure
  property_count: 0
  slug: audit-manager-update-assessment-framework-control-set-structure
- name: Audit Manager Update Assessment Framework Request Structure
  property_count: 0
  slug: audit-manager-update-assessment-framework-request-structure
- name: Audit Manager Update Assessment Framework Response Structure
  property_count: 0
  slug: audit-manager-update-assessment-framework-response-structure
- name: Audit Manager Update Assessment Request Structure
  property_count: 0
  slug: audit-manager-update-assessment-request-structure
- name: Audit Manager Update Assessment Response Structure
  property_count: 0
  slug: audit-manager-update-assessment-response-structure
- name: Audit Manager Update Assessment Status Request Structure
  property_count: 0
  slug: audit-manager-update-assessment-status-request-structure
- name: Audit Manager Update Assessment Status Response Structure
  property_count: 0
  slug: audit-manager-update-assessment-status-response-structure
- name: Audit Manager Update Control Request Structure
  property_count: 0
  slug: audit-manager-update-control-request-structure
- name: Audit Manager Update Control Response Structure
  property_count: 0
  slug: audit-manager-update-control-response-structure
- name: Audit Manager Update Settings Request Structure
  property_count: 0
  slug: audit-manager-update-settings-request-structure
- name: Audit Manager Update Settings Response Structure
  property_count: 0
  slug: audit-manager-update-settings-response-structure
jsonld:
- class_count: 6
  name: Amazon Audit Manager Context
  property_count: 0
  slug: amazon-audit-manager-context
layout: provider
modified: '2026-09-16'
name: Amazon Audit Manager
nav: Providers
network: true
overview: 'Amazon Audit Manager is listed with 12 APIs on the [APIs.io](https://apis.io/) network, including Assessments API, Controls API, Evidence API, and 9 more. Tagged areas include Amazon Audit Manager, Compliance, Audit, Risk Management, and Amazon Web Services.


  The Amazon Audit Manager catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Audit Manager''s developer surface includes CLI, support, signup flow, sandbox, pricing, documentation, API reference, and 38 more developer resources.'
plans:
- name: Amazon Audit Manager Plans Pricing
  plan_count: 2
  slug: amazon-audit-manager-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 6
  name: Amazon Audit Manager Rate Limits
  slug: amazon-audit-manager-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Amazon Audit Manager — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: amazon-audit-manager-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Amazon Audit Manager API Rules
  rule_count: 60
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 4
  slug: amazon-audit-manager-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Amazon Audit Manager API Rules
  rule_count: 23
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 11
  slug: amazon-audit-manager-spectral-rules
score:
  band: exemplar
  composite: 72.1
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
    base: 69.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.13
  coverage:
    artifact_dirs: 33
    catalog_earned: 76.5
    catalog_earned_first_party: 20.0
    catalog_gap: 38.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 86.7
    developer_ergonomics: 76.7
    discoverability: 71.4
    operational_transparency: 78.6
  previous_composite: 72.1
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
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-audit-manager/amazon-audit-manager-2026-07-25T195931.png
security:
- kind: authentication
  name: Amazon Audit Manager Authentication
  slug: amazon-audit-manager-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Audit Manager Domain Security
  slug: amazon-audit-manager-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Audit Manager Vulnerability Disclosure
  slug: amazon-audit-manager-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Audit Manager Trust Center
  slug: amazon-audit-manager-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-audit-manager
tags:
- Amazon Audit Manager
- Compliance
- Audit
- Risk Management
- Amazon Web Services
use_cases:
- Automate SOC 2 compliance evidence collection
- Prepare for PCI DSS and HIPAA audits with continuous monitoring
- Build custom compliance frameworks for internal policies
- Delegate control reviews to business process owners
- Generate audit-ready reports for external auditors
- Monitor compliance posture across multiple AWS accounts
website: https://aws.amazon.com/audit-manager/
---
