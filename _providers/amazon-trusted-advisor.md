---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: partial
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Amazon Trusted Advisor Agentic Access
  operation_count: 34
  slug: amazon-trusted-advisor-agentic-access
  summary_line: 34 operations · 24 acting
api_count: 17
apis:
- baseURL: https://support.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The AddAttachmentsToSet API from Amazon Trusted Advisor — 1 operation(s) for addattachmentstoset.
  name: Amazon Trusted Advisor AddAttachmentsToSet API
  phrasing_intents:
  - id: AddAttachmentsToSet
    intent: Add attachments to a case attachment set
    question: How do I attach files to a case communication?
  phrasing_ops: 1
  slug: amazon-trusted-advisor-addattachmentstoset-api
- baseURL: https://support.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The AddCommunicationToCase API from Amazon Trusted Advisor — 1 operation(s) for addcommunicationtocase.
  name: Amazon Trusted Advisor AddCommunicationToCase API
  phrasing_intents:
  - id: AddCommunicationToCase
    intent: Add a communication to a support case
    question: How do I send a message to AWS Support on an existing case?
  phrasing_ops: 1
  slug: amazon-trusted-advisor-addcommunicationtocase-api
- baseURL: https://support.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The CreateCase API from Amazon Trusted Advisor — 1 operation(s) for createcase.
  name: Amazon Trusted Advisor CreateCase API
  phrasing_intents:
  - id: CreateCase
    intent: Open a support case
    question: How do I open a support case through the API?
  phrasing_ops: 1
  slug: amazon-trusted-advisor-createcase-api
- baseURL: https://support.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The DescribeAttachment API from Amazon Trusted Advisor — 1 operation(s) for describeattachment.
  name: Amazon Trusted Advisor DescribeAttachment API
  phrasing_intents:
  - id: DescribeAttachment
    intent: Get a case attachment
    question: How do I download a screenshot or log attached to a support case?
  phrasing_ops: 1
  slug: amazon-trusted-advisor-describeattachment-api
- baseURL: https://support.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The DescribeCases API from Amazon Trusted Advisor — 1 operation(s) for describecases.
  name: Amazon Trusted Advisor DescribeCases API
  phrasing_intents:
  - id: DescribeCases
    intent: Get support cases
    question: How do I look up my AWS Support cases by ID?
  phrasing_ops: 1
  slug: amazon-trusted-advisor-describecases-api
- baseURL: https://support.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The DescribeCommunications API from Amazon Trusted Advisor — 1 operation(s) for describecommunications.
  name: Amazon Trusted Advisor DescribeCommunications API
  phrasing_intents:
  - id: DescribeCommunications
    intent: Get communications for support cases
    question: How do I read the messages AWS sent on my support cases?
  phrasing_ops: 1
  slug: amazon-trusted-advisor-describecommunications-api
- baseURL: https://support.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The DescribeCreateCaseOptions API from Amazon Trusted Advisor — 1 operation(s) for describecreatecaseoptions.
  name: Amazon Trusted Advisor DescribeCreateCaseOptions API
  phrasing_intents:
  - id: DescribeCreateCaseOptions
    intent: List support case options for a service
    question: Which hours and languages can I choose when opening a support case for a service?
  phrasing_ops: 1
  slug: amazon-trusted-advisor-describecreatecaseoptions-api
- baseURL: https://support.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The DescribeServices API from Amazon Trusted Advisor — 1 operation(s) for describeservices.
  name: Amazon Trusted Advisor DescribeServices API
  phrasing_intents:
  - id: DescribeServices
    intent: List Trusted Advisor services and categories
    question: Which AWS services and categories can I request Trusted Advisor checks for?
  phrasing_ops: 1
  slug: amazon-trusted-advisor-describeservices-api
- baseURL: https://support.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The DescribeSeverityLevels API from Amazon Trusted Advisor — 1 operation(s) for describeseveritylevels.
  name: Amazon Trusted Advisor DescribeSeverityLevels API
  phrasing_intents:
  - id: DescribeSeverityLevels
    intent: List severity levels for support cases
    question: Which severity levels can I assign to a support case?
  phrasing_ops: 1
  slug: amazon-trusted-advisor-describeseveritylevels-api
- baseURL: https://support.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The DescribeSupportedLanguages API from Amazon Trusted Advisor — 1 operation(s) for describesupportedlanguages.
  name: Amazon Trusted Advisor DescribeSupportedLanguages API
  phrasing_intents:
  - id: DescribeSupportedLanguages
    intent: List languages supported for a Trusted Advisor category
    question: Which languages are available for a Trusted Advisor category code?
  phrasing_ops: 1
  slug: amazon-trusted-advisor-describesupportedlanguages-api
- baseURL: https://support.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The DescribeTrustedAdvisorCheckRefreshStatuses API from Amazon Trusted Advisor — 1 operation(s) for describetrustedadvisorcheckrefreshstatuses.
  name: Amazon Trusted Advisor DescribeTrustedAdvisorCheckRefreshStatuses API
  phrasing_intents:
  - id: DescribeTrustedAdvisorCheckRefreshStatuses
    intent: Get Trusted Advisor check refresh statuses
    question: Which Trusted Advisor checks are still refreshing?
  phrasing_ops: 1
  slug: amazon-trusted-advisor-describetrustedadvisorcheckrefreshstatuses-api
- baseURL: https://support.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The DescribeTrustedAdvisorCheckResult API from Amazon Trusted Advisor — 1 operation(s) for describetrustedadvisorcheckresult.
  name: Amazon Trusted Advisor DescribeTrustedAdvisorCheckResult API
  phrasing_intents:
  - id: DescribeTrustedAdvisorCheckResult
    intent: Get the result of a Trusted Advisor check
    question: What is the alert status of a Trusted Advisor check?
  phrasing_ops: 1
  slug: amazon-trusted-advisor-describetrustedadvisorcheckresult-api
- baseURL: https://support.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The DescribeTrustedAdvisorChecks API from Amazon Trusted Advisor — 1 operation(s) for describetrustedadvisorchecks.
  name: Amazon Trusted Advisor DescribeTrustedAdvisorChecks API
  phrasing_intents:
  - id: DescribeTrustedAdvisorChecks
    intent: List Trusted Advisor checks
    question: What checks does Trusted Advisor run on my account?
  phrasing_ops: 1
  slug: amazon-trusted-advisor-describetrustedadvisorchecks-api
- baseURL: https://support.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The DescribeTrustedAdvisorCheckSummaries API from Amazon Trusted Advisor — 1 operation(s) for describetrustedadvisorchecksummaries.
  name: Amazon Trusted Advisor DescribeTrustedAdvisorCheckSummaries API
  phrasing_intents:
  - id: DescribeTrustedAdvisorCheckSummaries
    intent: Get Trusted Advisor check summaries
    question: How do I get Trusted Advisor check summaries for specific check IDs?
  phrasing_ops: 1
  slug: amazon-trusted-advisor-describetrustedadvisorchecksummaries-api
- baseURL: https://support.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The RefreshTrustedAdvisorCheck API from Amazon Trusted Advisor — 1 operation(s) for refreshtrustedadvisorcheck.
  name: Amazon Trusted Advisor RefreshTrustedAdvisorCheck API
  phrasing_intents:
  - id: RefreshTrustedAdvisorCheck
    intent: Refresh a Trusted Advisor check
    question: How do I force Trusted Advisor to re-run a check?
  phrasing_ops: 1
  slug: amazon-trusted-advisor-refreshtrustedadvisorcheck-api
- baseURL: https://support.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The ResolveCase API from Amazon Trusted Advisor — 1 operation(s) for resolvecase.
  name: Amazon Trusted Advisor ResolveCase API
  phrasing_intents:
  - id: ResolveCase
    intent: Resolve a support case
    question: How do I close a support case through Trusted Advisor?
  phrasing_ops: 1
  slug: amazon-trusted-advisor-resolvecase-api
- baseURL: https://support.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Trusted Advisor Operations API from Amazon Trusted Advisor — 16 operation(s) for trusted advisor operations.
  name: Amazon Trusted Advisor Trusted Advisor Operations API
  phrasing_intents:
  - id: CompleteAttachmentUpload
    intent: Complete a multipart attachment upload
    question: How do I finish uploading a large file attachment to a support case?
  - id: RefreshTrustedAdvisorCheck
    intent: Refresh a Trusted Advisor check
    question: How do I force Trusted Advisor to re-run a check?
  - id: ResolveCase
    intent: Resolve a support case
    question: How do I close a support case?
  - id: BatchUpdateRecommendationResourceExclusion
    intent: Exclude resources from recommendations
    question: How do I exclude specific resources from Trusted Advisor recommendations?
  - id: GetOrganizationRecommendation
    intent: Get an organization recommendation
    question: How do I read one prioritized recommendation across my organization?
  - id: ListOrganizationRecommendations
    intent: List organization recommendations
    question: Which prioritized recommendations apply across my organization?
  - id: GetRecommendation
    intent: Get a recommendation
    question: How do I read one prioritized recommendation for my account?
  - id: ListRecommendations
    intent: List recommendations
    question: Which prioritized recommendations apply to my account?
  phrasing_ops: 18
  slug: amazon-trusted-advisor-operations-api
artifact_total: 87
collections:
- collection_type: open
  name: Amazon Trusted Advisor (AWS Support) AddAttachmentsToSet API
  slug: open-amazon-trusted-advisor-addattachmentstoset-api
- collection_type: open
  name: Amazon Trusted Advisor (AWS Support) AddAttachmentsToSet AddCommunicationToCase API
  slug: open-amazon-trusted-advisor-addcommunicationtocase-api
- collection_type: open
  name: Amazon Trusted Advisor (AWS Support) AddAttachmentsToSet CreateCase API
  slug: open-amazon-trusted-advisor-createcase-api
- collection_type: open
  name: Amazon Trusted Advisor (AWS Support) AddAttachmentsToSet DescribeAttachment API
  slug: open-amazon-trusted-advisor-describeattachment-api
- collection_type: open
  name: Amazon Trusted Advisor (AWS Support) AddAttachmentsToSet DescribeCases API
  slug: open-amazon-trusted-advisor-describecases-api
- collection_type: open
  name: Amazon Trusted Advisor (AWS Support) AddAttachmentsToSet DescribeCommunications API
  slug: open-amazon-trusted-advisor-describecommunications-api
- collection_type: open
  name: Amazon Trusted Advisor (AWS Support) AddAttachmentsToSet DescribeCreateCaseOptions API
  slug: open-amazon-trusted-advisor-describecreatecaseoptions-api
- collection_type: open
  name: Amazon Trusted Advisor (AWS Support) AddAttachmentsToSet DescribeServices API
  slug: open-amazon-trusted-advisor-describeservices-api
- collection_type: open
  name: Amazon Trusted Advisor (AWS Support) AddAttachmentsToSet DescribeSeverityLevels API
  slug: open-amazon-trusted-advisor-describeseveritylevels-api
- collection_type: open
  name: Amazon Trusted Advisor (AWS Support) AddAttachmentsToSet DescribeSupportedLanguages API
  slug: open-amazon-trusted-advisor-describesupportedlanguages-api
- collection_type: open
  name: Amazon Trusted Advisor (AWS Support) AddAttachmentsToSet DescribeTrustedAdvisorCheckRefreshStatuses API
  slug: open-amazon-trusted-advisor-describetrustedadvisorcheckrefreshstatuses-api
- collection_type: open
  name: Amazon Trusted Advisor (AWS Support) AddAttachmentsToSet DescribeTrustedAdvisorCheckResult API
  slug: open-amazon-trusted-advisor-describetrustedadvisorcheckresult-api
- collection_type: open
  name: Amazon Trusted Advisor (AWS Support) AddAttachmentsToSet DescribeTrustedAdvisorChecks API
  slug: open-amazon-trusted-advisor-describetrustedadvisorchecks-api
- collection_type: open
  name: Amazon Trusted Advisor (AWS Support) AddAttachmentsToSet DescribeTrustedAdvisorCheckSummaries API
  slug: open-amazon-trusted-advisor-describetrustedadvisorchecksummaries-api
- collection_type: open
  name: Amazon Trusted Advisor (AWS Support) AddAttachmentsToSet RefreshTrustedAdvisorCheck API
  slug: open-amazon-trusted-advisor-refreshtrustedadvisorcheck-api
- collection_type: open
  name: Amazon Trusted Advisor (AWS Support) AddAttachmentsToSet ResolveCase API
  slug: open-amazon-trusted-advisor-resolvecase-api
- collection_type: open
  name: Amazon Trusted Advisor (AWS Support)
  slug: open-amazon-trusted-advisor
common:
- group: design
  href: https://artifacts.apis.io/amazon-trusted-advisor/rules/amazon-trusted-advisor-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-trusted-advisor-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-trusted-advisor/rules/amazon-trusted-advisor-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-trusted-advisor-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-trusted-advisor/json-ld/amazon-trusted-advisor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-trusted-advisor-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-trusted-advisor/vocabulary/amazon-trusted-advisor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-trusted-advisor-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-trusted-advisor/data-model/amazon-trusted-advisor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-trusted-advisor-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-trusted-advisor/conventions/amazon-trusted-advisor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-trusted-advisor-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-trusted-advisor/errors/amazon-trusted-advisor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-trusted-advisor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-trusted-advisor/conformance/amazon-trusted-advisor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-trusted-advisor-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-trusted-advisor/llms/amazon-trusted-advisor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-trusted-advisor-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-trusted-advisor/well-known/amazon-trusted-advisor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-trusted-advisor-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-trusted-advisor/well-known/amazon-trusted-advisor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-trusted-advisor-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-trusted-advisor/hosts/amazon-trusted-advisor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-trusted-advisor-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-trusted-advisor/vendors/amazon-trusted-advisor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-trusted-advisor-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-trusted-advisor/packages/amazon-trusted-advisor-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-trusted-advisor-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-trusted-advisor/packages/amazon-trusted-advisor-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-trusted-advisor-packages.yml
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
  href: https://artifacts.apis.io/amazon-trusted-advisor/authentication/amazon-trusted-advisor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-trusted-advisor-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-trusted-advisor/plans/amazon-trusted-advisor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-trusted-advisor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-trusted-advisor/rate-limits/amazon-trusted-advisor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-trusted-advisor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-trusted-advisor/finops/amazon-trusted-advisor-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-trusted-advisor-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-trusted-advisor/capabilities/amazon-trusted-advisor-capability-edges.yml
  title: Amazon Trusted Advisor Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-trusted-advisor-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-trusted-advisor/agentic-access/amazon-trusted-advisor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-trusted-advisor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-trusted-advisor/security/amazon-trusted-advisor-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-trusted-advisor-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-trusted-advisor/security/amazon-trusted-advisor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-trusted-advisor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-trusted-advisor/security/amazon-trusted-advisor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-trusted-advisor-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/premiumsupport/technology/trusted-advisor/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/trustedadvisor/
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
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-trusted-advisor/terms/amazon-trusted-advisor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-trusted-advisor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-trusted-advisor/privacy/amazon-trusted-advisor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-trusted-advisor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-trusted-advisor/compliance/amazon-trusted-advisor-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-trusted-advisor-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-trusted-advisor/eligibility/amazon-trusted-advisor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-trusted-advisor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-trusted-advisor/ai-preferences/amazon-trusted-advisor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-trusted-advisor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-trusted-advisor/data-license/amazon-trusted-advisor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-trusted-advisor-data-license.yml
created: '2026-03-16'
description: AWS Trusted Advisor provides real-time guidance to help you provision your resources following AWS best practices. It inspects your AWS environment and makes recommendations for saving money, improving system performance and reliability, and closing security gaps across cost optimization, performance, security, fault tolerance, and service limits.
examples:
- key_count: 2
  name: Amazon Trusted Advisor Example
  slug: amazon-trusted-advisor-example
features:
- description: Automate operational tasks with Amazon Trusted Advisor.
  name: Automation
- description: Programmatic access to Amazon Trusted Advisor resources.
  name: API Access
finops:
- has_sources: true
  method: derived
  name: Amazon Trusted Advisor Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-trusted-advisor-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-trusted-advisor.png
json_schemas:
- name: AddAttachmentsToSetRequest
  property_count: 3
  slug: amazon-trusted-advisor-add-attachments-to-set-request
- name: AddAttachmentsToSetResponse
  property_count: 2
  slug: amazon-trusted-advisor-add-attachments-to-set-response
- name: AddCommunicationToCaseRequest
  property_count: 6
  slug: amazon-trusted-advisor-add-communication-to-case-request
- name: AddCommunicationToCaseResponse
  property_count: 1
  slug: amazon-trusted-advisor-add-communication-to-case-response
- name: CreateCaseRequest
  property_count: 11
  slug: amazon-trusted-advisor-create-case-request
- name: CreateCaseResponse
  property_count: 1
  slug: amazon-trusted-advisor-create-case-response
- name: DescribeAttachmentRequest
  property_count: 2
  slug: amazon-trusted-advisor-describe-attachment-request
- name: DescribeAttachmentResponse
  property_count: 1
  slug: amazon-trusted-advisor-describe-attachment-response
- name: DescribeCasesRequest
  property_count: 10
  slug: amazon-trusted-advisor-describe-cases-request
- name: DescribeCasesResponse
  property_count: 2
  slug: amazon-trusted-advisor-describe-cases-response
- name: DescribeCommunicationsRequest
  property_count: 6
  slug: amazon-trusted-advisor-describe-communications-request
- name: DescribeCommunicationsResponse
  property_count: 2
  slug: amazon-trusted-advisor-describe-communications-response
- name: DescribeCreateCaseOptionsRequest
  property_count: 5
  slug: amazon-trusted-advisor-describe-create-case-options-request
- name: DescribeCreateCaseOptionsResponse
  property_count: 2
  slug: amazon-trusted-advisor-describe-create-case-options-response
- name: DescribeServicesRequest
  property_count: 3
  slug: amazon-trusted-advisor-describe-services-request
- name: DescribeServicesResponse
  property_count: 1
  slug: amazon-trusted-advisor-describe-services-response
- name: DescribeSeverityLevelsRequest
  property_count: 2
  slug: amazon-trusted-advisor-describe-severity-levels-request
- name: DescribeSeverityLevelsResponse
  property_count: 1
  slug: amazon-trusted-advisor-describe-severity-levels-response
- name: DescribeSupportedLanguagesRequest
  property_count: 4
  slug: amazon-trusted-advisor-describe-supported-languages-request
- name: DescribeSupportedLanguagesResponse
  property_count: 1
  slug: amazon-trusted-advisor-describe-supported-languages-response
- name: DescribeTrustedAdvisorCheckRefreshStatusesRequest
  property_count: 1
  slug: amazon-trusted-advisor-describe-trusted-advisor-check-refresh-statuses-request
- name: DescribeTrustedAdvisorCheckRefreshStatusesResponse
  property_count: 1
  slug: amazon-trusted-advisor-describe-trusted-advisor-check-refresh-statuses-response
- name: DescribeTrustedAdvisorCheckResultRequest
  property_count: 2
  slug: amazon-trusted-advisor-describe-trusted-advisor-check-result-request
- name: DescribeTrustedAdvisorCheckResultResponse
  property_count: 1
  slug: amazon-trusted-advisor-describe-trusted-advisor-check-result-response
- name: DescribeTrustedAdvisorCheckSummariesRequest
  property_count: 1
  slug: amazon-trusted-advisor-describe-trusted-advisor-check-summaries-request
- name: DescribeTrustedAdvisorCheckSummariesResponse
  property_count: 1
  slug: amazon-trusted-advisor-describe-trusted-advisor-check-summaries-response
- name: DescribeTrustedAdvisorChecksRequest
  property_count: 1
  slug: amazon-trusted-advisor-describe-trusted-advisor-checks-request
- name: DescribeTrustedAdvisorChecksResponse
  property_count: 1
  slug: amazon-trusted-advisor-describe-trusted-advisor-checks-response
- name: GetAttachmentUploadLinksRequest
  property_count: 5
  slug: amazon-trusted-advisor-get-attachment-upload-links-request
- name: GetAttachmentUploadLinksResponse
  property_count: 5
  slug: amazon-trusted-advisor-get-attachment-upload-links-response
- name: ListChecksRequest
  property_count: 6
  slug: amazon-trusted-advisor-list-checks-request
- name: ListOrganizationRecommendationsRequest
  property_count: 10
  slug: amazon-trusted-advisor-list-organization-recommendations-request
- name: ListRecommendationsForResourceRequest
  property_count: 7
  slug: amazon-trusted-advisor-list-recommendations-for-resource-request
- name: ListRecommendationsRequest
  property_count: 11
  slug: amazon-trusted-advisor-list-recommendations-request
- name: RefreshTrustedAdvisorCheckRequest
  property_count: 1
  slug: amazon-trusted-advisor-refresh-trusted-advisor-check-request
- name: RefreshTrustedAdvisorCheckResponse
  property_count: 1
  slug: amazon-trusted-advisor-refresh-trusted-advisor-check-response
- name: ResolveCaseRequest
  property_count: 2
  slug: amazon-trusted-advisor-resolve-case-request
- name: ResolveCaseResponse
  property_count: 2
  slug: amazon-trusted-advisor-resolve-case-response
jsonld:
- class_count: 0
  name: Amazon Trusted Advisor Context
  property_count: 0
  slug: amazon-trusted-advisor-context
layout: provider
modified: '2026-05-19'
name: Amazon Trusted Advisor
nav: Providers
network: true
overview: 'Amazon Trusted Advisor is listed with 17 APIs on the [APIs.io](https://apis.io/) network, including AddAttachmentsToSet API, AddCommunicationToCase API, CreateCase API, and 14 more. Tagged areas include Amazon Web Services, Best Practices, Cloud Optimization, and Security.


  The Amazon Trusted Advisor catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Amazon Trusted Advisor''s developer surface includes getting-started guide, authentication, developer portal, documentation, developer console, support, signup flow, and 39 more developer resources.'
plans:
- name: Amazon Trusted Advisor Plans Pricing
  plan_count: 5
  slug: amazon-trusted-advisor-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: Amazon Trusted Advisor Rate Limits
  slug: amazon-trusted-advisor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon Trusted Advisor API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: amazon-trusted-advisor-rules
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Amazon Trusted Advisor API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 8
  slug: amazon-trusted-advisor-spectral-rules
score:
  band: exemplar
  composite: 70.4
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
    base: 67.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.36
  coverage:
    artifact_dirs: 43
    catalog_earned: 73.0
    catalog_earned_first_party: 12.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 76.5
    developer_ergonomics: 67.4
    discoverability: 82.1
    operational_transparency: 35.7
  previous_composite: 70.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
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
screenshot: https://apis.io/screenshots/amazon-trusted-advisor/amazon-trusted-advisor-2026-06-20T171840.png
security:
- kind: authentication
  name: Amazon Trusted Advisor Authentication
  slug: amazon-trusted-advisor-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Trusted Advisor Domain Security
  slug: amazon-trusted-advisor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Trusted Advisor Vulnerability Disclosure
  slug: amazon-trusted-advisor-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Trusted Advisor Trust Center
  slug: amazon-trusted-advisor-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-trusted-advisor
tags:
- Amazon Web Services
- Best Practices
- Cloud Optimization
- Security
use_cases:
- description: Use Amazon Trusted Advisor to manage and automate cloud operations.
  name: Cloud Operations
website: https://aws.amazon.com/premiumsupport/technology/trusted-advisor/
---
