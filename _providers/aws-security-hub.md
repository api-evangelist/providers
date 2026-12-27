---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free trial · Self-serve signup
  onboarding: self-serve
  pricing: free-trial
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 72
  human_in_the_loop: 11
  name: AWS Security Hub Agentic Access
  operation_count: 124
  slug: aws-security-hub-agentic-access
  summary_line: 124 operations · 72 acting · 11 human-in-the-loop
api_count: 28
apis:
- description: 'REST API for managing security standards, controls, findings, insights, automation rules, and member account configuration in AWS Security Hub. Requests are authenticated with AWS Signature Version 4 '
  name: AWS Security Hub CSPM API
  slug: cspm-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Action Targets API from AWS Security Hub — 1 operation(s) for action targets.
  name: AWS Security Hub Action Targets API
  slug: aws-security-hub-action-targets-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Automation Rules API from AWS Security Hub — 4 operation(s) for automation rules.
  name: AWS Security Hub Automation Rules API
  slug: aws-security-hub-automation-rules-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Configuration Policies API from AWS Security Hub — 3 operation(s) for configuration policies.
  name: AWS Security Hub Configuration Policies API
  slug: aws-security-hub-configuration-policies-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Controls API from AWS Security Hub — 3 operation(s) for controls.
  name: AWS Security Hub Controls API
  slug: aws-security-hub-controls-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Findings API from AWS Security Hub — 3 operation(s) for findings.
  name: AWS Security Hub Findings API
  slug: aws-security-hub-findings-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Hub API from AWS Security Hub — 1 operation(s) for hub.
  name: AWS Security Hub API
  slug: aws-security-hub-hub-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Insights API from AWS Security Hub — 4 operation(s) for insights.
  name: AWS Security Hub Insights API
  slug: aws-security-hub-insights-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Invitations API from AWS Security Hub — 3 operation(s) for invitations.
  name: AWS Security Hub Invitations API
  slug: aws-security-hub-invitations-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Members API from AWS Security Hub — 4 operation(s) for members.
  name: AWS Security Hub Members API
  slug: aws-security-hub-members-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Standards API from AWS Security Hub — 4 operation(s) for standards.
  name: AWS Security Hub Standards API
  slug: aws-security-hub-standards-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Tags API from AWS Security Hub — 1 operation(s) for tags.
  name: AWS Security Hub Tags API
  slug: aws-security-hub-tags-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for managing product integrations.
  name: AWS Security Hub Integrations API
  slug: aws-security-hub-integrations-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Security Hub Administrator API from AWS Security Hub — 2 operation(s) for security hub administrator.
  name: AWS Security Hub Security Hub Administrator API
  slug: aws-security-hub-administrator-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Security Hub Aggregatorv2 API from AWS Security Hub — 5 operation(s) for security hub aggregatorv2.
  name: AWS Security Hub Security Hub Aggregatorv2 API
  slug: aws-security-hub-aggregatorv2-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Security Hub Associations API from AWS Security Hub — 2 operation(s) for security hub associations.
  name: AWS Security Hub Security Hub Associations API
  slug: aws-security-hub-associations-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Security Hub Automationrulesv2 API from AWS Security Hub — 3 operation(s) for security hub automationrulesv2.
  name: AWS Security Hub Security Hub Automationrulesv2 API
  slug: aws-security-hub-automationrulesv2-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Security Hub Configurationpolicyassociation API from AWS Security Hub — 5 operation(s) for security hub configurationpolicyassociation.
  name: AWS Security Hub Security Hub Configurationpolicyassociation API
  slug: aws-security-hub-configurationpolicyassociation-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Security Hub Connectors API from AWS Security Hub — 2 operation(s) for security hub connectors.
  name: AWS Security Hub Security Hub Connectors API
  slug: aws-security-hub-connectors-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Security Hub Connectorsv2 API from AWS Security Hub — 3 operation(s) for security hub connectorsv2.
  name: AWS Security Hub Security Hub Connectorsv2 API
  slug: aws-security-hub-connectorsv2-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Security Hub Exportjobsv2 API from AWS Security Hub — 2 operation(s) for security hub exportjobsv2.
  name: AWS Security Hub Security Hub Exportjobsv2 API
  slug: aws-security-hub-exportjobsv2-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Security Hub Findingaggregator API from AWS Security Hub — 5 operation(s) for security hub findingaggregator.
  name: AWS Security Hub Security Hub Findingaggregator API
  slug: aws-security-hub-findingaggregator-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Security Hub Findingsv2 API from AWS Security Hub — 3 operation(s) for security hub findingsv2.
  name: AWS Security Hub Security Hub Findingsv2 API
  slug: aws-security-hub-findingsv2-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Security Hub Hubv2 API from AWS Security Hub — 2 operation(s) for security hub hubv2.
  name: AWS Security Hub Security Hub Hubv2 API
  slug: aws-security-hub-hubv2-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Security Hub Master API from AWS Security Hub — 2 operation(s) for security hub master.
  name: AWS Security Hub Security Hub Master API
  slug: aws-security-hub-master-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Security Hub Operations API from AWS Security Hub — 17 operation(s) for security hub operations.
  name: AWS Security Hub Security Hub Operations API
  slug: aws-security-hub-operations-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Security Hub Organization API from AWS Security Hub — 4 operation(s) for security hub organization.
  name: AWS Security Hub Security Hub Organization API
  slug: aws-security-hub-organization-api
- baseURL: https://securityhub.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Security Hub Softwarev2 API from AWS Security Hub — 3 operation(s) for security hub softwarev2.
  name: AWS Security Hub Security Hub Softwarev2 API
  slug: aws-security-hub-softwarev2-api
artifact_total: 202
collections:
- collection_type: open
  name: AWS Security Hub Action Targets API
  slug: open-aws-security-hub-action-targets-api
- collection_type: open
  name: AWS Security Hub Action Targets Automation Rules API
  slug: open-aws-security-hub-automation-rules-api
- collection_type: open
  name: AWS Security Hub Action Targets Configuration Policies API
  slug: open-aws-security-hub-configuration-policies-api
- collection_type: open
  name: AWS Security Hub Action Targets Controls API
  slug: open-aws-security-hub-controls-api
- collection_type: open
  name: AWS Security Hub Action Targets Findings API
  slug: open-aws-security-hub-findings-api
- collection_type: open
  name: AWS Security Action Targets Hub API
  slug: open-aws-security-hub-hub-api
- collection_type: open
  name: AWS Security Hub Action Targets Insights API
  slug: open-aws-security-hub-insights-api
- collection_type: open
  name: AWS Security Hub Action Targets Invitations API
  slug: open-aws-security-hub-invitations-api
- collection_type: open
  name: AWS Security Hub Action Targets Members API
  slug: open-aws-security-hub-members-api
- collection_type: open
  name: AWS Security Hub Action Targets Standards API
  slug: open-aws-security-hub-standards-api
- collection_type: open
  name: AWS Security Hub Action Targets Tags API
  slug: open-aws-security-hub-tags-api
- collection_type: open
  name: AWS Security Hub API
  slug: open-aws-security-hub
common:
- group: commercial
  href: https://artifacts.apis.io/aws-security-hub/plans/aws-security-hub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aws-security-hub-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aws-security-hub/rules/aws-security-hub-rules.yml
  title: ''
  type: Spectral
  url: rules/aws-security-hub-rules.yml
- group: design
  href: https://artifacts.apis.io/aws-security-hub/json-ld/aws-security-hub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aws-security-hub-context.jsonld
- group: design
  href: https://artifacts.apis.io/aws-security-hub/vocabulary/aws-security-hub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aws-security-hub-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aws-security-hub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aws-security-hub/data-model/aws-security-hub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aws-security-hub-data-model.yml
- group: build
  href: https://artifacts.apis.io/aws-security-hub/cli/aws-security-hub-cli.yml
  title: ''
  type: CLI
  url: cli/aws-security-hub-cli.yml
- group: operate
  href: https://artifacts.apis.io/aws-security-hub/changelog/aws-security-hub-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aws-security-hub-changelog.yml
- group: design
  href: https://artifacts.apis.io/aws-security-hub/conventions/aws-security-hub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aws-security-hub-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: design
  href: https://artifacts.apis.io/aws-security-hub/lifecycle/aws-security-hub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aws-security-hub-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aws-security-hub/errors/aws-security-hub-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/aws-security-hub-error-codes.yml
- group: design
  href: https://artifacts.apis.io/aws-security-hub/errors/aws-security-hub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aws-security-hub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aws-security-hub/conformance/aws-security-hub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aws-security-hub-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aws-security-hub/llms/aws-security-hub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aws-security-hub-llms.txt
- group: auth
  href: https://artifacts.apis.io/aws-security-hub/well-known/aws-security-hub-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aws-security-hub-security.txt
- group: agent
  href: https://artifacts.apis.io/aws-security-hub/well-known/aws-security-hub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aws-security-hub-well-known.yml
- group: other
  href: https://artifacts.apis.io/aws-security-hub/hosts/aws-security-hub-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aws-security-hub-hosts.yml
- group: other
  href: https://artifacts.apis.io/aws-security-hub/vendors/aws-security-hub-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aws-security-hub-vendors.yml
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
  href: https://artifacts.apis.io/aws-security-hub/capabilities/aws-security-hub-capability-edges.yml
  title: AWS Security Hub Business Capability Map
  type: X-CapabilityMap
  url: capabilities/aws-security-hub-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aws-security-hub/agentic-access/aws-security-hub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aws-security-hub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aws-security-hub/security/aws-security-hub-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aws-security-hub-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aws-security-hub/security/aws-security-hub-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aws-security-hub-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aws-security-hub/security/aws-security-hub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aws-security-hub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aws-security-hub/authentication/aws-security-hub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aws-security-hub-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/security-hub/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/securityhub/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/security-hub/pricing/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/security/feed/
- group: other
  href: https://artifacts.apis.io/aws-security-hub/compliance/aws-security-hub-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aws-security-hub-compliance.yml
created: '2026-05-11'
description: AWS Security Hub is a comprehensive cloud security posture management (CSPM) service that aggregates, organizes, and prioritizes security findings from a wide range of AWS services, including Amazon GuardDuty, Amazon Inspector, and Amazon Macie, as well as supported third‑party security products. It continuously evaluates your AWS environment against industry‑standard security frameworks such as the AWS Foundational Security Best Practices, the Center for Internet Security (CIS) benchmarks, PCI DSS, and NIST guidelines. Through the Security Hub API and AWS SDKs, developers can programmatically access findings, security controls, insights, automation rules, and member account configurations, all secured with AWS Signature Version 4 (SigV4) authentication. This enables automated security workflows, centralized compliance reporting, and rapid response to emerging threats across your cloud infrastructure.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aws-security-hub.png
json_schemas:
- name: Finding
  property_count: 15
  slug: amazon-security-hub-finding
- name: AcceptAdministratorInvitationRequest
  property_count: 2
  slug: aws-security-hub-accept-administrator-invitation-request
- name: AcceptAdministratorInvitationResponse
  property_count: 0
  slug: aws-security-hub-accept-administrator-invitation-response
- name: AcceptInvitationRequest
  property_count: 2
  slug: aws-security-hub-accept-invitation-request
- name: AcceptInvitationResponse
  property_count: 0
  slug: aws-security-hub-accept-invitation-response
- name: BatchDeleteAutomationRulesResponse
  property_count: 2
  slug: aws-security-hub-batch-delete-automation-rules-response
- name: BatchGetAutomationRulesResponse
  property_count: 2
  slug: aws-security-hub-batch-get-automation-rules-response
- name: BatchGetConfigurationPolicyAssociationsResponse
  property_count: 2
  slug: aws-security-hub-batch-get-configuration-policy-associations-response
- name: BatchGetSecurityControlsRequest
  property_count: 1
  slug: aws-security-hub-batch-get-security-controls-request
- name: BatchGetSecurityControlsResponse
  property_count: 2
  slug: aws-security-hub-batch-get-security-controls-response
- name: BatchGetStandardsControlAssociationsRequest
  property_count: 1
  slug: aws-security-hub-batch-get-standards-control-associations-request
- name: BatchGetStandardsControlAssociationsResponse
  property_count: 2
  slug: aws-security-hub-batch-get-standards-control-associations-response
- name: BatchImportFindingsRequest
  property_count: 1
  slug: aws-security-hub-batch-import-findings-request
- name: BatchImportFindingsResponse
  property_count: 3
  slug: aws-security-hub-batch-import-findings-response
- name: BatchUpdateAutomationRulesResponse
  property_count: 2
  slug: aws-security-hub-batch-update-automation-rules-response
- name: BatchUpdateFindingsRequest
  property_count: 10
  slug: aws-security-hub-batch-update-findings-request
- name: BatchUpdateFindingsResponse
  property_count: 2
  slug: aws-security-hub-batch-update-findings-response
- name: BatchUpdateFindingsV2Request
  property_count: 5
  slug: aws-security-hub-batch-update-findings-v2-request
- name: BatchUpdateFindingsV2Response
  property_count: 2
  slug: aws-security-hub-batch-update-findings-v2-response
- name: BatchUpdateStandardsControlAssociationsRequest
  property_count: 1
  slug: aws-security-hub-batch-update-standards-control-associations-request
- name: BatchUpdateStandardsControlAssociationsResponse
  property_count: 1
  slug: aws-security-hub-batch-update-standards-control-associations-response
- name: CreateActionTargetRequest
  property_count: 3
  slug: aws-security-hub-create-action-target-request
- name: CreateActionTargetResponse
  property_count: 1
  slug: aws-security-hub-create-action-target-response
- name: CreateAggregatorV2Request
  property_count: 4
  slug: aws-security-hub-create-aggregator-v2-request
- name: CreateAggregatorV2Response
  property_count: 4
  slug: aws-security-hub-create-aggregator-v2-response
- name: CreateAutomationRuleRequest
  property_count: 8
  slug: aws-security-hub-create-automation-rule-request
- name: CreateAutomationRuleV2Request
  property_count: 8
  slug: aws-security-hub-create-automation-rule-v2-request
- name: CreateAutomationRuleV2Response
  property_count: 2
  slug: aws-security-hub-create-automation-rule-v2-response
- name: CreateConfigurationPolicyRequest
  property_count: 4
  slug: aws-security-hub-create-configuration-policy-request
- name: CreateConfigurationPolicyResponse
  property_count: 7
  slug: aws-security-hub-create-configuration-policy-response
- name: CreateConnectorRequest
  property_count: 5
  slug: aws-security-hub-create-connector-request
- name: CreateConnectorResponse
  property_count: 4
  slug: aws-security-hub-create-connector-response
- name: CreateConnectorV2Request
  property_count: 6
  slug: aws-security-hub-create-connector-v2-request
- name: CreateConnectorV2Response
  property_count: 5
  slug: aws-security-hub-create-connector-v2-response
- name: CreateFindingAggregatorRequest
  property_count: 2
  slug: aws-security-hub-create-finding-aggregator-request
- name: CreateFindingAggregatorResponse
  property_count: 4
  slug: aws-security-hub-create-finding-aggregator-response
- name: CreateInsightRequest
  property_count: 3
  slug: aws-security-hub-create-insight-request
- name: CreateMembersRequest
  property_count: 1
  slug: aws-security-hub-create-members-request
- name: CreateMembersResponse
  property_count: 1
  slug: aws-security-hub-create-members-response
- name: DeclineInvitationsResponse
  property_count: 1
  slug: aws-security-hub-decline-invitations-response
- name: DeleteActionTargetRequest
  property_count: 1
  slug: aws-security-hub-delete-action-target-request
- name: DeleteInsightResponse
  property_count: 1
  slug: aws-security-hub-delete-insight-response
- name: DeleteInvitationsRequest
  property_count: 1
  slug: aws-security-hub-delete-invitations-request
- name: DeleteInvitationsResponse
  property_count: 1
  slug: aws-security-hub-delete-invitations-response
- name: DescribeActionTargetsRequest
  property_count: 3
  slug: aws-security-hub-describe-action-targets-request
- name: DescribeActionTargetsResponse
  property_count: 2
  slug: aws-security-hub-describe-action-targets-response
- name: DescribeHubRequest
  property_count: 1
  slug: aws-security-hub-describe-hub-request
- name: DescribeHubResponse
  property_count: 4
  slug: aws-security-hub-describe-hub-response
- name: DescribeOrganizationConfigurationResponse
  property_count: 4
  slug: aws-security-hub-describe-organization-configuration-response
- name: DescribeSecurityHubV2Request
  property_count: 0
  slug: aws-security-hub-describe-security-hub-v2-request
- name: DescribeSecurityHubV2Response
  property_count: 3
  slug: aws-security-hub-describe-security-hub-v2-response
- name: DescribeStandardsControlsRequest
  property_count: 3
  slug: aws-security-hub-describe-standards-controls-request
- name: DescribeStandardsControlsResponse
  property_count: 2
  slug: aws-security-hub-describe-standards-controls-response
- name: DescribeStandardsRequest
  property_count: 3
  slug: aws-security-hub-describe-standards-request
- name: DisableSecurityHubFeatureV2Request
  property_count: 1
  slug: aws-security-hub-disable-security-hub-feature-v2-request
- name: DisableSecurityHubRequest
  property_count: 0
  slug: aws-security-hub-disable-security-hub-request
- name: DisableSecurityHubResponse
  property_count: 0
  slug: aws-security-hub-disable-security-hub-response
- name: DisassociateFromAdministratorAccountRequest
  property_count: 0
  slug: aws-security-hub-disassociate-from-administrator-account-request
- name: DisassociateFromAdministratorAccountResponse
  property_count: 0
  slug: aws-security-hub-disassociate-from-administrator-account-response
- name: DisassociateFromMasterAccountRequest
  property_count: 0
  slug: aws-security-hub-disassociate-from-master-account-request
- name: DisassociateFromMasterAccountResponse
  property_count: 0
  slug: aws-security-hub-disassociate-from-master-account-response
- name: EnableOrganizationAdminAccountRequest
  property_count: 2
  slug: aws-security-hub-enable-organization-admin-account-request
- name: EnableOrganizationAdminAccountResponse
  property_count: 2
  slug: aws-security-hub-enable-organization-admin-account-response
- name: EnableSecurityHubFeatureV2Request
  property_count: 1
  slug: aws-security-hub-enable-security-hub-feature-v2-request
- name: EnableSecurityHubRequest
  property_count: 3
  slug: aws-security-hub-enable-security-hub-request
- name: EnableSecurityHubV2Request
  property_count: 1
  slug: aws-security-hub-enable-security-hub-v2-request
- name: EnableSecurityHubV2Response
  property_count: 1
  slug: aws-security-hub-enable-security-hub-v2-response
- name: GetAdministratorAccountRequest
  property_count: 0
  slug: aws-security-hub-get-administrator-account-request
- name: GetAdministratorAccountResponse
  property_count: 1
  slug: aws-security-hub-get-administrator-account-response
- name: GetAggregatorV2Response
  property_count: 4
  slug: aws-security-hub-get-aggregator-v2-response
- name: GetAutomationRuleV2Response
  property_count: 10
  slug: aws-security-hub-get-automation-rule-v2-response
- name: GetConfigurationPolicyAssociationResponse
  property_count: 7
  slug: aws-security-hub-get-configuration-policy-association-response
- name: GetConfigurationPolicyResponse
  property_count: 7
  slug: aws-security-hub-get-configuration-policy-response
- name: GetConnectorResponse
  property_count: 10
  slug: aws-security-hub-get-connector-response
- name: GetConnectorV2Response
  property_count: 11
  slug: aws-security-hub-get-connector-v2-response
- name: GetEnabledStandardsRequest
  property_count: 4
  slug: aws-security-hub-get-enabled-standards-request
- name: GetEnabledStandardsResponse
  property_count: 2
  slug: aws-security-hub-get-enabled-standards-response
- name: GetExportJobV2Request
  property_count: 1
  slug: aws-security-hub-get-export-job-v2-request
- name: GetExportJobV2Response
  property_count: 11
  slug: aws-security-hub-get-export-job-v2-response
- name: GetFindingAggregatorResponse
  property_count: 4
  slug: aws-security-hub-get-finding-aggregator-response
- name: GetFindingHistoryRequest
  property_count: 5
  slug: aws-security-hub-get-finding-history-request
- name: GetFindingStatisticsV2Request
  property_count: 4
  slug: aws-security-hub-get-finding-statistics-v2-request
- name: GetFindingStatisticsV2Response
  property_count: 1
  slug: aws-security-hub-get-finding-statistics-v2-response
- name: GetFindingsRequest
  property_count: 4
  slug: aws-security-hub-get-findings-request
- name: GetFindingsResponse
  property_count: 2
  slug: aws-security-hub-get-findings-response
- name: GetFindingsV2Request
  property_count: 5
  slug: aws-security-hub-get-findings-v2-request
- name: GetFindingsV2Response
  property_count: 2
  slug: aws-security-hub-get-findings-v2-response
- name: GetInsightResultsRequest
  property_count: 1
  slug: aws-security-hub-get-insight-results-request
- name: GetInsightsRequest
  property_count: 3
  slug: aws-security-hub-get-insights-request
- name: GetInsightsResponse
  property_count: 2
  slug: aws-security-hub-get-insights-response
- name: GetInvitationsCountResponse
  property_count: 1
  slug: aws-security-hub-get-invitations-count-response
- name: GetMasterAccountRequest
  property_count: 0
  slug: aws-security-hub-get-master-account-request
- name: GetMasterAccountResponse
  property_count: 1
  slug: aws-security-hub-get-master-account-response
- name: GetMembersResponse
  property_count: 2
  slug: aws-security-hub-get-members-response
- name: GetRecommendedPolicyV2Response
  property_count: 6
  slug: aws-security-hub-get-recommended-policy-v2-response
- name: GetRemediationsV2Request
  property_count: 7
  slug: aws-security-hub-get-remediations-v2-request
- name: GetResourcesTrendsV2Request
  property_count: 5
  slug: aws-security-hub-get-resources-trends-v2-request
- name: GetSoftwareResourcesV2Request
  property_count: 8
  slug: aws-security-hub-get-software-resources-v2-request
- name: GetSoftwareResourcesV2Response
  property_count: 2
  slug: aws-security-hub-get-software-resources-v2-response
- name: GetSoftwareStatisticsV2Request
  property_count: 4
  slug: aws-security-hub-get-software-statistics-v2-request
- name: GetSoftwareStatisticsV2Response
  property_count: 1
  slug: aws-security-hub-get-software-statistics-v2-response
- name: GetSoftwareV2Request
  property_count: 5
  slug: aws-security-hub-get-software-v2-request
- name: GetSoftwareV2Response
  property_count: 2
  slug: aws-security-hub-get-software-v2-response
- name: InviteMembersResponse
  property_count: 1
  slug: aws-security-hub-invite-members-response
- name: ListAggregatorsV2Request
  property_count: 2
  slug: aws-security-hub-list-aggregators-v2-request
- name: ListAutomationRulesRequest
  property_count: 2
  slug: aws-security-hub-list-automation-rules-request
- name: ListAutomationRulesResponse
  property_count: 2
  slug: aws-security-hub-list-automation-rules-response
- name: ListAutomationRulesV2Request
  property_count: 2
  slug: aws-security-hub-list-automation-rules-v2-request
- name: ListAutomationRulesV2Response
  property_count: 2
  slug: aws-security-hub-list-automation-rules-v2-response
- name: ListConfigurationPoliciesRequest
  property_count: 2
  slug: aws-security-hub-list-configuration-policies-request
- name: ListConfigurationPolicyAssociationsRequest
  property_count: 3
  slug: aws-security-hub-list-configuration-policy-associations-request
- name: ListConfigurationPolicyAssociationsResponse
  property_count: 2
  slug: aws-security-hub-list-configuration-policy-associations-response
- name: ListConnectorsRequest
  property_count: 5
  slug: aws-security-hub-list-connectors-request
- name: ListConnectorsResponse
  property_count: 2
  slug: aws-security-hub-list-connectors-response
- name: ListConnectorsV2Request
  property_count: 5
  slug: aws-security-hub-list-connectors-v2-request
- name: ListConnectorsV2Response
  property_count: 2
  slug: aws-security-hub-list-connectors-v2-response
- name: ListExportJobsV2Request
  property_count: 4
  slug: aws-security-hub-list-export-jobs-v2-request
- name: ListExportJobsV2Response
  property_count: 2
  slug: aws-security-hub-list-export-jobs-v2-response
- name: ListExposuresByRemediationV2Response
  property_count: 6
  slug: aws-security-hub-list-exposures-by-remediation-v2-response
- name: ListFindingAggregatorsResponse
  property_count: 2
  slug: aws-security-hub-list-finding-aggregators-response
- name: ListFreeTrialStatusesV2Request
  property_count: 4
  slug: aws-security-hub-list-free-trial-statuses-v2-request
- name: ListInvitationsRequest
  property_count: 2
  slug: aws-security-hub-list-invitations-request
- name: ListInvitationsResponse
  property_count: 2
  slug: aws-security-hub-list-invitations-response
- name: ListMembersRequest
  property_count: 3
  slug: aws-security-hub-list-members-request
- name: ListMembersResponse
  property_count: 2
  slug: aws-security-hub-list-members-response
- name: ListOrganizationAdminAccountsRequest
  property_count: 3
  slug: aws-security-hub-list-organization-admin-accounts-request
- name: ListOrganizationAdminAccountsResponse
  property_count: 3
  slug: aws-security-hub-list-organization-admin-accounts-response
- name: ListSecurityControlDefinitionsRequest
  property_count: 4
  slug: aws-security-hub-list-security-control-definitions-request
- name: ListSecurityControlDefinitionsResponse
  property_count: 2
  slug: aws-security-hub-list-security-control-definitions-response
- name: ListStandardsControlAssociationsRequest
  property_count: 3
  slug: aws-security-hub-list-standards-control-associations-request
- name: ListStandardsControlAssociationsResponse
  property_count: 2
  slug: aws-security-hub-list-standards-control-associations-response
- name: StartConfigurationPolicyAssociationRequest
  property_count: 2
  slug: aws-security-hub-start-configuration-policy-association-request
- name: StartConfigurationPolicyAssociationResponse
  property_count: 7
  slug: aws-security-hub-start-configuration-policy-association-response
- name: StartExportJobV2Request
  property_count: 5
  slug: aws-security-hub-start-export-job-v2-request
- name: StartExportJobV2Response
  property_count: 1
  slug: aws-security-hub-start-export-job-v2-response
- name: TagResourceRequest
  property_count: 2
  slug: aws-security-hub-tag-resource-request
- name: UntagResourceRequest
  property_count: 2
  slug: aws-security-hub-untag-resource-request
- name: UpdateActionTargetRequest
  property_count: 3
  slug: aws-security-hub-update-action-target-request
- name: UpdateAggregatorV2Request
  property_count: 3
  slug: aws-security-hub-update-aggregator-v2-request
- name: UpdateAggregatorV2Response
  property_count: 4
  slug: aws-security-hub-update-aggregator-v2-response
- name: UpdateAutomationRuleV2Request
  property_count: 7
  slug: aws-security-hub-update-automation-rule-v2-request
- name: UpdateConfigurationPolicyRequest
  property_count: 5
  slug: aws-security-hub-update-configuration-policy-request
- name: UpdateConfigurationPolicyResponse
  property_count: 7
  slug: aws-security-hub-update-configuration-policy-response
- name: UpdateConnectorResponse
  property_count: 2
  slug: aws-security-hub-update-connector-response
- name: UpdateConnectorV2Response
  property_count: 2
  slug: aws-security-hub-update-connector-v2-response
- name: UpdateFindingAggregatorRequest
  property_count: 3
  slug: aws-security-hub-update-finding-aggregator-request
- name: UpdateFindingAggregatorResponse
  property_count: 4
  slug: aws-security-hub-update-finding-aggregator-response
- name: UpdateInsightRequest
  property_count: 4
  slug: aws-security-hub-update-insight-request
- name: UpdateOrganizationConfigurationRequest
  property_count: 3
  slug: aws-security-hub-update-organization-configuration-request
- name: UpdateSecurityHubConfigurationRequest
  property_count: 2
  slug: aws-security-hub-update-security-hub-configuration-request
- name: UpdateStandardsControlRequest
  property_count: 3
  slug: aws-security-hub-update-standards-control-request
jsonld:
- class_count: 120
  name: Aws Security Hub Context
  property_count: 164
  slug: aws-security-hub-context
layout: provider
modified: '2026-09-16'
name: AWS Security Hub
nav: Providers
network: true
overview: 'AWS Security Hub is listed with 28 APIs on the [APIs.io](https://apis.io/) network, including Action Targets API, Automation Rules API, Configuration Policies API, and 25 more. Tagged areas include Security, Cloud Security Posture Management, Compliance, Findings, and Threat Detection.


  The AWS Security Hub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AWS Security Hub''s developer surface includes CLI, changelog, support, signup flow, sandbox, getting-started guide, authentication, and 35 more developer resources.'
plans:
- name: AWS Security Hub Plans Pricing
  plan_count: 3
  slug: aws-security-hub-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: AWS Security Hub Rate Limits
  slug: aws-security-hub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: AWS Security Hub API Rules
  rule_count: 67
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 8
  slug: aws-security-hub-rules
score:
  band: exemplar
  composite: 68.7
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
    base: 66.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.67
  coverage:
    artifact_dirs: 36
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 79.4
    developer_ergonomics: 66.9
    discoverability: 91.1
    operational_transparency: 42.9
  previous_composite: 69.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 96.3
      derived: 0
      marker_coverage: 55.6
      total: 27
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
screenshot: https://apis.io/screenshots/aws-security-hub/aws-security-hub-2026-06-20T172802.png
security:
- kind: authentication
  name: AWS Security Hub Authentication
  slug: aws-security-hub-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AWS Security Hub Domain Security
  slug: aws-security-hub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AWS Security Hub Vulnerability Disclosure
  slug: aws-security-hub-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: AWS Security Hub Trust Center
  slug: aws-security-hub-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: custom-insight
  slug: aws-security-hub-custom-insight
  url: https://artifacts.apis.io/aws-security-hub/skills/aws-security-hub-custom-insight.md
- name: triage-findings
  slug: aws-security-hub-triage-findings
  url: https://artifacts.apis.io/aws-security-hub/skills/aws-security-hub-triage-findings.md
slug: aws-security-hub
tags:
- Security
- Cloud Security Posture Management
- Compliance
- Findings
- Threat Detection
- Cloud
- Amazon Web Services
website: https://aws.amazon.com/security-hub/
---
