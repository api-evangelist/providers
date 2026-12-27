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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 152
  human_in_the_loop: 0
  name: Amazon Billing And Cost Management Agentic Access
  operation_count: 256
  slug: amazon-billing-and-cost-management-agentic-access
  summary_line: 256 operations · 152 acting
api_count: 31
apis:
- description: The AWS Price List API allows programmatic querying of AWS service pricing information in JSON or CSV format. Retrieve price lists for all AWS services, filter by region and attributes, and stay curre
  name: AWS Price List API
  slug: aws-price-list-api
- baseURL: https://ce.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Detect and manage cost anomalies
  name: Amazon Billing And Cost Management Anomaly Detection API
  slug: amazon-billing-and-cost-management-anomaly-detection-api
- baseURL: https://ce.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Automated actions when budget thresholds are exceeded
  name: Amazon Billing And Cost Management Budget Actions API
  slug: amazon-billing-and-cost-management-budget-actions-api
- baseURL: https://ce.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Create and manage cost budgets
  name: Amazon Billing And Cost Management Budgets API
  slug: amazon-billing-and-cost-management-budgets-api
- baseURL: https://ce.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Query cost and usage data
  name: Amazon Billing And Cost Management Cost And Usage API
  slug: amazon-billing-and-cost-management-cost-and-usage-api
- baseURL: https://ce.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Organize costs with custom categories
  name: Amazon Billing And Cost Management Cost Categories API
  slug: amazon-billing-and-cost-management-cost-categories-api
- baseURL: https://ce.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Generate cost and usage forecasts
  name: Amazon Billing And Cost Management Forecasting API
  slug: amazon-billing-and-cost-management-forecasting-api
- baseURL: https://ce.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Manage budget alert notifications
  name: Amazon Billing And Cost Management Notifications API
  slug: amazon-billing-and-cost-management-notifications-api
- baseURL: https://ce.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Cost optimization recommendations
  name: Amazon Billing And Cost Management Recommendations API
  slug: amazon-billing-and-cost-management-recommendations-api
- baseURL: https://ce.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Manage cost allocation tags
  name: Amazon Billing And Cost Management Tags API
  slug: amazon-billing-and-cost-management-tags-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Anomaly Monitor API from Amazon Billing And Cost Management — 3 operation(s) for billing and cost management anomaly monitor.
  name: Amazon Billing And Cost Management Billing And Cost Management Anomaly Monitor API
  slug: amazon-billing-and-cost-management-anomaly-monitor-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Anomaly Subscription API from Amazon Billing And Cost Management — 3 operation(s) for billing and cost management anomaly subscription.
  name: Amazon Billing And Cost Management Billing And Cost Management Anomaly Subscription API
  slug: amazon-billing-and-cost-management-anomaly-subscription-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Cost Category Definition API from Amazon Billing And Cost Management — 3 operation(s) for billing and cost management cost category definition.
  name: Amazon Billing And Cost Management Billing And Cost Management Cost Category Definition API
  slug: amazon-billing-and-cost-management-cost-category-definition-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Operations API from Amazon Billing And Cost Management — 24 operation(s) for billing and cost management operations.
  name: Amazon Billing And Cost Management Billing And Cost Management Operations API
  slug: amazon-billing-and-cost-management-operations-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Subscriber API from Amazon Billing And Cost Management — 4 operation(s) for billing and cost management subscriber.
  name: Amazon Billing And Cost Management Billing And Cost Management Subscriber API
  slug: amazon-billing-and-cost-management-subscriber-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Bill Estimate API from Amazon Billing And Cost Management — 5 operation(s) for billing and cost management bill estimate.
  name: Amazon Billing And Cost Management Billing And Cost Management Bill Estimate API
  slug: amazon-billing-and-cost-management-bill-estimate-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Bill Scenario API from Amazon Billing And Cost Management — 5 operation(s) for billing and cost management bill scenario.
  name: Amazon Billing And Cost Management Billing And Cost Management Bill Scenario API
  slug: amazon-billing-and-cost-management-bill-scenario-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Bill Scenario Commitment Modification API from Amazon Billing And Cost Management — 4 operation(s) for billing and cost management bill scenario commitment modification
  name: Amazon Billing And Cost Management Billing And Cost Management Bill Scenario Commitment Modification API
  slug: amazon-billing-and-cost-management-bill-scenario-commitment-modification-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Bill Scenario Usage Modification API from Amazon Billing And Cost Management — 4 operation(s) for billing and cost management bill scenario usage modification.
  name: Amazon Billing And Cost Management Billing And Cost Management Bill Scenario Usage Modification API
  slug: amazon-billing-and-cost-management-bill-scenario-usage-modification-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Billing View API from Amazon Billing And Cost Management — 5 operation(s) for billing and cost management billing view.
  name: Amazon Billing And Cost Management Billing And Cost Management Billing View API
  slug: amazon-billing-and-cost-management-billing-view-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Contract API from Amazon Billing And Cost Management — 3 operation(s) for billing and cost management contract.
  name: Amazon Billing And Cost Management Billing And Cost Management Contract API
  slug: amazon-billing-and-cost-management-contract-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Contractual Investment Attestation API from Amazon Billing And Cost Management — 3 operation(s) for billing and cost management contractual investment attestation.
  name: Amazon Billing And Cost Management Billing And Cost Management Contractual Investment Attestation API
  slug: amazon-billing-and-cost-management-contractual-investment-attestation-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Dashboard API from Amazon Billing And Cost Management — 5 operation(s) for billing and cost management dashboard.
  name: Amazon Billing And Cost Management Billing And Cost Management Dashboard API
  slug: amazon-billing-and-cost-management-dashboard-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Export API from Amazon Billing And Cost Management — 5 operation(s) for billing and cost management export.
  name: Amazon Billing And Cost Management Billing And Cost Management Export API
  slug: amazon-billing-and-cost-management-export-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Invoice Unit API from Amazon Billing And Cost Management — 5 operation(s) for billing and cost management invoice unit.
  name: Amazon Billing And Cost Management Billing And Cost Management Invoice Unit API
  slug: amazon-billing-and-cost-management-invoice-unit-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Procurement Portal Preference API from Amazon Billing And Cost Management — 5 operation(s) for billing and cost management procurement portal preference.
  name: Amazon Billing And Cost Management Billing And Cost Management Procurement Portal Preference API
  slug: amazon-billing-and-cost-management-procurement-portal-preference-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Report Definition API from Amazon Billing And Cost Management — 4 operation(s) for billing and cost management report definition.
  name: Amazon Billing And Cost Management Billing And Cost Management Report Definition API
  slug: amazon-billing-and-cost-management-report-definition-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Scheduled Report API from Amazon Billing And Cost Management — 6 operation(s) for billing and cost management scheduled report.
  name: Amazon Billing And Cost Management Billing And Cost Management Scheduled Report API
  slug: amazon-billing-and-cost-management-scheduled-report-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Source View API from Amazon Billing And Cost Management — 3 operation(s) for billing and cost management source view.
  name: Amazon Billing And Cost Management Billing And Cost Management Source View API
  slug: amazon-billing-and-cost-management-source-view-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Workload Estimate API from Amazon Billing And Cost Management — 5 operation(s) for billing and cost management workload estimate.
  name: Amazon Billing And Cost Management Billing And Cost Management Workload Estimate API
  slug: amazon-billing-and-cost-management-workload-estimate-api
- baseURL: https://pricing.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Billing And Cost Management Workload Estimate Usage API from Amazon Billing And Cost Management — 4 operation(s) for billing and cost management workload estimate usage.
  name: Amazon Billing And Cost Management Billing And Cost Management Workload Estimate Usage API
  slug: amazon-billing-and-cost-management-workload-estimate-usage-api
artifact_total: 232
collections:
- collection_type: open
  name: AWS Budgets Anomaly Detection API
  slug: open-amazon-billing-and-cost-management-anomaly-detection-api
- collection_type: open
  name: AWS Budgets Anomaly Detection Budget Actions API
  slug: open-amazon-billing-and-cost-management-budget-actions-api
- collection_type: open
  name: AWS Anomaly Detection Budgets API
  slug: open-amazon-billing-and-cost-management-budgets-api
- collection_type: open
  name: AWS Budgets Anomaly Detection Cost And Usage API
  slug: open-amazon-billing-and-cost-management-cost-and-usage-api
- collection_type: open
  name: AWS Budgets Anomaly Detection Cost Categories API
  slug: open-amazon-billing-and-cost-management-cost-categories-api
- collection_type: open
  name: AWS Budgets Anomaly Detection Forecasting API
  slug: open-amazon-billing-and-cost-management-forecasting-api
- collection_type: open
  name: AWS Budgets Anomaly Detection Notifications API
  slug: open-amazon-billing-and-cost-management-notifications-api
- collection_type: open
  name: AWS Budgets Anomaly Detection Recommendations API
  slug: open-amazon-billing-and-cost-management-recommendations-api
- collection_type: open
  name: AWS Budgets Anomaly Detection Tags API
  slug: open-amazon-billing-and-cost-management-tags-api
common:
- group: commercial
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/finops/amazon-billing-and-cost-management-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-billing-and-cost-management-finops.yml
- group: agent
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/changelog/amazon-billing-and-cost-management-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-billing-and-cost-management-changelog.yml
- group: operate
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/rate-limits/amazon-billing-and-cost-management-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-billing-and-cost-management-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/plans/amazon-billing-and-cost-management-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-billing-and-cost-management-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/rules/amazon-billing-and-cost-management-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-billing-and-cost-management-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/rules/amazon-billing-and-cost-management-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-billing-and-cost-management-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/json-ld/amazon-billing-and-cost-management-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-billing-and-cost-management-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/vocabulary/amazon-billing-and-cost-management-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-billing-and-cost-management-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/data-model/amazon-billing-and-cost-management-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-billing-and-cost-management-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/general/latest/gr/aws-general-faqs.html
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: other
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/hosts/amazon-billing-and-cost-management-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/amazon-billing-and-cost-management-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/vendors/amazon-billing-and-cost-management-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/amazon-billing-and-cost-management-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/packages/amazon-billing-and-cost-management-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-billing-and-cost-management-packages.yml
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
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/cost-management/latest/userguide/billing-getting-started.html
- group: other
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/capabilities/amazon-billing-and-cost-management-capability-edges.yml
  title: Amazon Billing And Cost Management Business Capability Map
  type: X-CapabilityMap
  url: capabilities/amazon-billing-and-cost-management-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/overlays/amazon-billing-and-cost-management-aws-budgets-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-billing-and-cost-management-aws-budgets-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/agentic-access/amazon-billing-and-cost-management-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-billing-and-cost-management-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/security/amazon-billing-and-cost-management-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-billing-and-cost-management-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/security/amazon-billing-and-cost-management-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-billing-and-cost-management-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/security/amazon-billing-and-cost-management-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-billing-and-cost-management-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/authentication/amazon-billing-and-cost-management-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-billing-and-cost-management-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/aws-cost-management/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/cost-management/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/cost-management/latest/userguide/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/aws-cost-management/pricing/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/aws-cost-management/faqs/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/aws-cloud-financial-management/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: build
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/packages/amazon-billing-and-cost-management-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-billing-and-cost-management-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/well-known/amazon-billing-and-cost-management-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-billing-and-cost-management-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/well-known/amazon-billing-and-cost-management-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-billing-and-cost-management-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/mcp/amazon-billing-and-cost-management-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-billing-and-cost-management-mcp.yml
- group: agent
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/llms/amazon-billing-and-cost-management-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-billing-and-cost-management-llms.txt
- group: design
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/conformance/amazon-billing-and-cost-management-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-billing-and-cost-management-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/errors/amazon-billing-and-cost-management-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-billing-and-cost-management-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/lifecycle/amazon-billing-and-cost-management-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-billing-and-cost-management-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/terms/amazon-billing-and-cost-management-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-billing-and-cost-management-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/privacy/amazon-billing-and-cost-management-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-billing-and-cost-management-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/compliance/amazon-billing-and-cost-management-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-billing-and-cost-management-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/eligibility/amazon-billing-and-cost-management-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-billing-and-cost-management-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-billing-and-cost-management/ai-preferences/amazon-billing-and-cost-management-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-billing-and-cost-management-ai-preferences.yml
created: '2026-03-16'
description: AWS Billing and Cost Management is a suite of tools and APIs that enables organizations to view, analyze, forecast, budget, and optimize their AWS spending. It includes AWS Cost Explorer for cost analysis, AWS Budgets for budget tracking and alerts, Cost Anomaly Detection for ML-powered anomaly identification, Cost Categories for spend organization, and the AWS Price List API for programmatic pricing queries. The suite supports consolidated billing across AWS Organizations and chargeback/showback workflows.
examples:
- key_count: 2
  name: Create Anomaly Monitor Example
  slug: create-anomaly-monitor-example
- key_count: 2
  name: Create Budget Example
  slug: create-budget-example
- key_count: 2
  name: Get Cost And Usage Example
  slug: get-cost-and-usage-example
finops:
- has_sources: true
  method: derived
  name: Amazon Billing And Cost Management Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-billing-and-cost-management-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-billing-and-cost-management.png
json_schemas:
- name: AssociateContractRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-associate-contract-request
- name: AssociateContractResponse
  property_count: 0
  slug: amazon-billing-and-cost-management-associate-contract-response
- name: AssociateSourceViewsRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-associate-source-views-request
- name: AssociateSourceViewsResponse
  property_count: 1
  slug: amazon-billing-and-cost-management-associate-source-views-response
- name: BatchCreateBillScenarioCommitmentModificationRequest
  property_count: 3
  slug: amazon-billing-and-cost-management-batch-create-bill-scenario-commitment-modification-request
- name: BatchCreateBillScenarioCommitmentModificationResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-batch-create-bill-scenario-commitment-modification-response
- name: BatchCreateBillScenarioUsageModificationRequest
  property_count: 3
  slug: amazon-billing-and-cost-management-batch-create-bill-scenario-usage-modification-request
- name: BatchCreateBillScenarioUsageModificationResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-batch-create-bill-scenario-usage-modification-response
- name: BatchCreateWorkloadEstimateUsageRequest
  property_count: 3
  slug: amazon-billing-and-cost-management-batch-create-workload-estimate-usage-request
- name: BatchCreateWorkloadEstimateUsageResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-batch-create-workload-estimate-usage-response
- name: BatchDeleteBillScenarioCommitmentModificationRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-batch-delete-bill-scenario-commitment-modification-request
- name: BatchDeleteBillScenarioUsageModificationRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-batch-delete-bill-scenario-usage-modification-request
- name: BatchDeleteWorkloadEstimateUsageRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-batch-delete-workload-estimate-usage-request
- name: BatchUpdateBillScenarioCommitmentModificationRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-batch-update-bill-scenario-commitment-modification-request
- name: BatchUpdateBillScenarioCommitmentModificationResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-batch-update-bill-scenario-commitment-modification-response
- name: BatchUpdateBillScenarioUsageModificationRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-batch-update-bill-scenario-usage-modification-request
- name: BatchUpdateBillScenarioUsageModificationResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-batch-update-bill-scenario-usage-modification-response
- name: BatchUpdateWorkloadEstimateUsageRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-batch-update-workload-estimate-usage-request
- name: BatchUpdateWorkloadEstimateUsageResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-batch-update-workload-estimate-usage-response
- name: BillingconductorTagResourceRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-billingconductor-tag-resource-request
- name: BillingconductorUntagResourceRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-billingconductor-untag-resource-request
- name: CancelContractualInvestmentAttestationRequest
  property_count: 3
  slug: amazon-billing-and-cost-management-cancel-contractual-investment-attestation-request
- name: CancelContractualInvestmentAttestationResponse
  property_count: 0
  slug: amazon-billing-and-cost-management-cancel-contractual-investment-attestation-response
- name: CreateAnomalyMonitorRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-create-anomaly-monitor-request
- name: CreateAnomalyMonitorResponse
  property_count: 1
  slug: amazon-billing-and-cost-management-create-anomaly-monitor-response
- name: CreateAnomalySubscriptionRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-create-anomaly-subscription-request
- name: CreateAnomalySubscriptionResponse
  property_count: 1
  slug: amazon-billing-and-cost-management-create-anomaly-subscription-response
- name: CreateBillEstimateRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-create-bill-estimate-request
- name: CreateBillEstimateResponse
  property_count: 11
  slug: amazon-billing-and-cost-management-create-bill-estimate-response
- name: CreateBillScenarioRequest
  property_count: 5
  slug: amazon-billing-and-cost-management-create-bill-scenario-request
- name: CreateBillScenarioResponse
  property_count: 9
  slug: amazon-billing-and-cost-management-create-bill-scenario-response
- name: CreateBillingViewRequest
  property_count: 6
  slug: amazon-billing-and-cost-management-create-billing-view-request
- name: CreateBudgetActionRequest
  property_count: 10
  slug: amazon-billing-and-cost-management-create-budget-action-request
- name: CreateBudgetActionResponse
  property_count: 3
  slug: amazon-billing-and-cost-management-create-budget-action-response
- name: CreateBudgetRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-create-budget-request
- name: CreateContractualInvestmentAttestationRequest
  property_count: 9
  slug: amazon-billing-and-cost-management-create-contractual-investment-attestation-request
- name: CreateContractualInvestmentAttestationResponse
  property_count: 1
  slug: amazon-billing-and-cost-management-create-contractual-investment-attestation-response
- name: CreateCostCategoryDefinitionRequest
  property_count: 7
  slug: amazon-billing-and-cost-management-create-cost-category-definition-request
- name: CreateCostCategoryDefinitionResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-create-cost-category-definition-response
- name: CreateDashboardRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-create-dashboard-request
- name: CreateExportRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-create-export-request
- name: CreateInvoiceUnitRequest
  property_count: 7
  slug: amazon-billing-and-cost-management-create-invoice-unit-request
- name: CreateNotificationRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-create-notification-request
- name: CreateNotificationResponse
  property_count: 0
  slug: amazon-billing-and-cost-management-create-notification-response
- name: CreatePricingRuleInput
  property_count: 12
  slug: amazon-billing-and-cost-management-create-pricing-rule-input
- name: CreateProcurementPortalPreferenceRequest
  property_count: 17
  slug: amazon-billing-and-cost-management-create-procurement-portal-preference-request
- name: CreateScheduledReportRequest
  property_count: 3
  slug: amazon-billing-and-cost-management-create-scheduled-report-request
- name: CreateSubscriberRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-create-subscriber-request
- name: CreateSubscriberResponse
  property_count: 0
  slug: amazon-billing-and-cost-management-create-subscriber-response
- name: CreateWorkloadEstimateRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-create-workload-estimate-request
- name: CreateWorkloadEstimateResponse
  property_count: 10
  slug: amazon-billing-and-cost-management-create-workload-estimate-response
- name: DeleteAnomalyMonitorRequest
  property_count: 1
  slug: amazon-billing-and-cost-management-delete-anomaly-monitor-request
- name: DeleteAnomalySubscriptionRequest
  property_count: 1
  slug: amazon-billing-and-cost-management-delete-anomaly-subscription-request
- name: DeleteBillingViewRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-delete-billing-view-request
- name: DeleteBudgetActionRequest
  property_count: 3
  slug: amazon-billing-and-cost-management-delete-budget-action-request
- name: DeleteBudgetRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-delete-budget-request
- name: DeleteCostCategoryDefinitionResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-delete-cost-category-definition-response
- name: DeleteExportRequest
  property_count: 1
  slug: amazon-billing-and-cost-management-delete-export-request
- name: DeleteNotificationRequest
  property_count: 3
  slug: amazon-billing-and-cost-management-delete-notification-request
- name: DeleteProcurementPortalPreferenceRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-delete-procurement-portal-preference-request
- name: DeleteReportDefinitionRequest
  property_count: 1
  slug: amazon-billing-and-cost-management-delete-report-definition-request
- name: DeleteReportDefinitionResponse
  property_count: 1
  slug: amazon-billing-and-cost-management-delete-report-definition-response
- name: DeleteSubscriberRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-delete-subscriber-request
- name: DescribeBudgetRequest
  property_count: 3
  slug: amazon-billing-and-cost-management-describe-budget-request
- name: DescribeBudgetsRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-describe-budgets-request
- name: DescribeBudgetsResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-describe-budgets-response
- name: DescribeNotificationsForBudgetRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-describe-notifications-for-budget-request
- name: DescribeNotificationsForBudgetResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-describe-notifications-for-budget-response
- name: DescribeReportDefinitionsRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-describe-report-definitions-request
- name: DescribeReportDefinitionsResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-describe-report-definitions-response
- name: DescribeSavingsPlansOfferingRatesRequest
  property_count: 10
  slug: amazon-billing-and-cost-management-describe-savings-plans-offering-rates-request
- name: DescribeSavingsPlansOfferingsRequest
  property_count: 13
  slug: amazon-billing-and-cost-management-describe-savings-plans-offerings-request
- name: DescribeSubscribersForNotificationRequest
  property_count: 5
  slug: amazon-billing-and-cost-management-describe-subscribers-for-notification-request
- name: DescribeSubscribersForNotificationResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-describe-subscribers-for-notification-response
- name: DisassociateContractRequest
  property_count: 1
  slug: amazon-billing-and-cost-management-disassociate-contract-request
- name: DisassociateContractResponse
  property_count: 0
  slug: amazon-billing-and-cost-management-disassociate-contract-response
- name: DisassociateSourceViewsRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-disassociate-source-views-request
- name: DisassociateSourceViewsResponse
  property_count: 1
  slug: amazon-billing-and-cost-management-disassociate-source-views-response
- name: ExecuteBudgetActionRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-execute-budget-action-request
- name: ExecuteBudgetActionResponse
  property_count: 4
  slug: amazon-billing-and-cost-management-execute-budget-action-response
- name: ExecuteScheduledReportRequest
  property_count: 3
  slug: amazon-billing-and-cost-management-execute-scheduled-report-request
- name: ExecuteScheduledReportResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-execute-scheduled-report-response
- name: GetAnomaliesRequest
  property_count: 6
  slug: amazon-billing-and-cost-management-get-anomalies-request
- name: GetAnomaliesResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-get-anomalies-response
- name: GetAnomalyMonitorsRequest
  property_count: 3
  slug: amazon-billing-and-cost-management-get-anomaly-monitors-request
- name: GetAnomalyMonitorsResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-get-anomaly-monitors-response
- name: GetAnomalySubscriptionsRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-get-anomaly-subscriptions-request
- name: GetAnomalySubscriptionsResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-get-anomaly-subscriptions-response
- name: GetBillEstimateResponse
  property_count: 11
  slug: amazon-billing-and-cost-management-get-bill-estimate-response
- name: GetBillScenarioResponse
  property_count: 9
  slug: amazon-billing-and-cost-management-get-bill-scenario-response
- name: GetCostAndUsageRequest
  property_count: 7
  slug: amazon-billing-and-cost-management-get-cost-and-usage-request
- name: GetCostAndUsageResponse
  property_count: 4
  slug: amazon-billing-and-cost-management-get-cost-and-usage-response
- name: GetCostAndUsageWithResourcesRequest
  property_count: 7
  slug: amazon-billing-and-cost-management-get-cost-and-usage-with-resources-request
- name: GetCostAndUsageWithResourcesResponse
  property_count: 4
  slug: amazon-billing-and-cost-management-get-cost-and-usage-with-resources-response
- name: GetCostCategoriesRequest
  property_count: 8
  slug: amazon-billing-and-cost-management-get-cost-categories-request
- name: GetCostCategoriesResponse
  property_count: 5
  slug: amazon-billing-and-cost-management-get-cost-categories-response
- name: GetCostForecastRequest
  property_count: 6
  slug: amazon-billing-and-cost-management-get-cost-forecast-request
- name: GetCostForecastResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-get-cost-forecast-response
- name: GetDashboardRequest
  property_count: 1
  slug: amazon-billing-and-cost-management-get-dashboard-request
- name: GetDashboardResponse
  property_count: 7
  slug: amazon-billing-and-cost-management-get-dashboard-response
- name: GetDimensionValuesRequest
  property_count: 10
  slug: amazon-billing-and-cost-management-get-dimension-values-request
- name: GetDimensionValuesResponse
  property_count: 4
  slug: amazon-billing-and-cost-management-get-dimension-values-response
- name: GetEnterpriseSupportChargeSummaryResponse
  property_count: 15
  slug: amazon-billing-and-cost-management-get-enterprise-support-charge-summary-response
- name: GetEnterpriseSupportContractDetailsResponse
  property_count: 12
  slug: amazon-billing-and-cost-management-get-enterprise-support-contract-details-response
- name: GetExportRequest
  property_count: 1
  slug: amazon-billing-and-cost-management-get-export-request
- name: GetInvoiceUnitRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-get-invoice-unit-request
- name: GetInvoiceUnitResponse
  property_count: 7
  slug: amazon-billing-and-cost-management-get-invoice-unit-response
- name: GetProcurementPortalPreferenceRequest
  property_count: 1
  slug: amazon-billing-and-cost-management-get-procurement-portal-preference-request
- name: GetRecommendationResponse
  property_count: 23
  slug: amazon-billing-and-cost-management-get-recommendation-response
- name: GetReservationPurchaseRecommendationRequest
  property_count: 10
  slug: amazon-billing-and-cost-management-get-reservation-purchase-recommendation-request
- name: GetRightsizingRecommendationRequest
  property_count: 5
  slug: amazon-billing-and-cost-management-get-rightsizing-recommendation-request
- name: GetRightsizingRecommendationResponse
  property_count: 5
  slug: amazon-billing-and-cost-management-get-rightsizing-recommendation-response
- name: GetSavingsPlansPurchaseRecommendationRequest
  property_count: 8
  slug: amazon-billing-and-cost-management-get-savings-plans-purchase-recommendation-request
- name: GetTagsRequest
  property_count: 8
  slug: amazon-billing-and-cost-management-get-tags-request
- name: GetTagsResponse
  property_count: 4
  slug: amazon-billing-and-cost-management-get-tags-response
- name: GetUsageForecastRequest
  property_count: 6
  slug: amazon-billing-and-cost-management-get-usage-forecast-request
- name: GetUsageForecastResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-get-usage-forecast-response
- name: GetWorkloadEstimateResponse
  property_count: 10
  slug: amazon-billing-and-cost-management-get-workload-estimate-response
- name: ListBillEstimatesRequest
  property_count: 5
  slug: amazon-billing-and-cost-management-list-bill-estimates-request
- name: ListBillScenarioCommitmentModificationsRequest
  property_count: 3
  slug: amazon-billing-and-cost-management-list-bill-scenario-commitment-modifications-request
- name: ListBillScenarioUsageModificationsRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-list-bill-scenario-usage-modifications-request
- name: ListBillScenariosRequest
  property_count: 5
  slug: amazon-billing-and-cost-management-list-bill-scenarios-request
- name: ListBillingViewsRequest
  property_count: 8
  slug: amazon-billing-and-cost-management-list-billing-views-request
- name: ListBillingViewsResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-list-billing-views-response
- name: ListContractsRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-list-contracts-request
- name: ListContractsResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-list-contracts-response
- name: ListContractualInvestmentAttestationsRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-list-contractual-investment-attestations-request
- name: ListContractualInvestmentAttestationsResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-list-contractual-investment-attestations-response
- name: ListCostAllocationTagsRequest
  property_count: 5
  slug: amazon-billing-and-cost-management-list-cost-allocation-tags-request
- name: ListCostAllocationTagsResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-list-cost-allocation-tags-response
- name: ListCostCategoryDefinitionsRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-list-cost-category-definitions-request
- name: ListCostCategoryDefinitionsResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-list-cost-category-definitions-response
- name: ListDashboardsRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-list-dashboards-request
- name: ListDashboardsResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-list-dashboards-response
- name: ListExportsRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-list-exports-request
- name: ListExportsResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-list-exports-response
- name: ListInvoiceUnitsRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-list-invoice-units-request
- name: ListInvoiceUnitsResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-list-invoice-units-response
- name: ListProcurementPortalPreferencesRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-list-procurement-portal-preferences-request
- name: ListProcurementPortalPreferencesResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-list-procurement-portal-preferences-response
- name: ListRecommendationsRequest
  property_count: 5
  slug: amazon-billing-and-cost-management-list-recommendations-request
- name: ListScheduledReportsRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-list-scheduled-reports-request
- name: ListScheduledReportsResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-list-scheduled-reports-response
- name: ListSourceViewsForBillingViewRequest
  property_count: 3
  slug: amazon-billing-and-cost-management-list-source-views-for-billing-view-request
- name: ListSourceViewsForBillingViewResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-list-source-views-for-billing-view-response
- name: ListWorkloadEstimateUsageRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-list-workload-estimate-usage-request
- name: ListWorkloadEstimatesRequest
  property_count: 5
  slug: amazon-billing-and-cost-management-list-workload-estimates-request
- name: ModifyReportDefinitionRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-modify-report-definition-request
- name: PutProcurementPortalPreferenceRequest
  property_count: 12
  slug: amazon-billing-and-cost-management-put-procurement-portal-preference-request
- name: PutReportDefinitionRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-put-report-definition-request
- name: UpdateAnomalyMonitorRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-update-anomaly-monitor-request
- name: UpdateAnomalySubscriptionRequest
  property_count: 7
  slug: amazon-billing-and-cost-management-update-anomaly-subscription-request
- name: UpdateBillEstimateRequest
  property_count: 3
  slug: amazon-billing-and-cost-management-update-bill-estimate-request
- name: UpdateBillEstimateResponse
  property_count: 11
  slug: amazon-billing-and-cost-management-update-bill-estimate-response
- name: UpdateBillScenarioRequest
  property_count: 5
  slug: amazon-billing-and-cost-management-update-bill-scenario-request
- name: UpdateBillScenarioResponse
  property_count: 9
  slug: amazon-billing-and-cost-management-update-bill-scenario-response
- name: UpdateBillingViewRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-update-billing-view-request
- name: UpdateBillingViewResponse
  property_count: 2
  slug: amazon-billing-and-cost-management-update-billing-view-response
- name: UpdateBudgetActionRequest
  property_count: 9
  slug: amazon-billing-and-cost-management-update-budget-action-request
- name: UpdateBudgetRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-update-budget-request
- name: UpdateCostCategoryDefinitionRequest
  property_count: 6
  slug: amazon-billing-and-cost-management-update-cost-category-definition-request
- name: UpdateDashboardRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-update-dashboard-request
- name: UpdateExportRequest
  property_count: 2
  slug: amazon-billing-and-cost-management-update-export-request
- name: UpdateInvoiceUnitRequest
  property_count: 5
  slug: amazon-billing-and-cost-management-update-invoice-unit-request
- name: UpdateNotificationRequest
  property_count: 4
  slug: amazon-billing-and-cost-management-update-notification-request
- name: UpdatePricingRuleOutput
  property_count: 13
  slug: amazon-billing-and-cost-management-update-pricing-rule-output
- name: UpdateScheduledReportRequest
  property_count: 10
  slug: amazon-billing-and-cost-management-update-scheduled-report-request
- name: UpdateSubscriberRequest
  property_count: 5
  slug: amazon-billing-and-cost-management-update-subscriber-request
- name: UpdateWorkloadEstimateRequest
  property_count: 3
  slug: amazon-billing-and-cost-management-update-workload-estimate-request
- name: UpdateWorkloadEstimateResponse
  property_count: 10
  slug: amazon-billing-and-cost-management-update-workload-estimate-response
- name: AWS Budget
  property_count: 8
  slug: cost-budget
json_structures:
- name: Billing Resource Structure
  property_count: 0
  slug: billing-resource-structure
jsonld:
- class_count: 120
  name: Amazon Billing And Cost Management Context
  property_count: 152
  slug: amazon-billing-and-cost-management-context
- class_count: 19
  name: context Context
  property_count: 2
  slug: context
layout: provider
mcp_servers:
- description: ''
  name: Amazon Billing And Cost Management MCP Server
  slug: amazon-billing-and-cost-management-mcp-yml
modified: '2026-06-20'
name: Amazon Billing And Cost Management
nav: Providers
network: true
overview: 'Amazon Billing And Cost Management is listed with 31 APIs on the [APIs.io](https://apis.io/) network, including Anomaly Detection API, Budget Actions API, Budgets API, and 28 more. Tagged areas include Billing, Cost Management, Cost Explorer, Budgets, and Cost Optimization.


  The Amazon Billing And Cost Management catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Amazon Billing And Cost Management''s developer surface includes changelog, support, signup flow, getting-started guide, authentication, developer portal, developer console, and 45 more developer resources.'
plans:
- name: Amazon Billing And Cost Management Plans Pricing
  plan_count: 2
  slug: amazon-billing-and-cost-management-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 6
  name: Amazon Billing And Cost Management Rate Limits
  slug: amazon-billing-and-cost-management-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Billing And Cost Management — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-billing-and-cost-management-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon Billing And Cost Management API Rules
  rule_count: 64
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 8
  slug: amazon-billing-and-cost-management-rules
score:
  band: exemplar
  composite: 75.4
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
    base: 71.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.36
  coverage:
    artifact_dirs: 47
    catalog_earned: 84.5
    catalog_earned_first_party: 20.0
    catalog_gap: 30.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.5
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 83.0
    developer_ergonomics: 71.5
    discoverability: 78.3
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 72.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 70.0
      total: 30
    mcp: first-party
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
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-billing-and-cost-management/amazon-billing-and-cost-management-2026-07-25T195936.png
security:
- kind: authentication
  name: Amazon Billing And Cost Management Authentication
  slug: amazon-billing-and-cost-management-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Billing And Cost Management Domain Security
  slug: amazon-billing-and-cost-management-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Billing And Cost Management Vulnerability Disclosure
  slug: amazon-billing-and-cost-management-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Billing And Cost Management Trust Center
  slug: amazon-billing-and-cost-management-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: amazon-billing-and-cost-management-bill-estimate-crud
  slug: amazon-billing-and-cost-management-bill-estimate-crud
  url: https://artifacts.apis.io/amazon-billing-and-cost-management/skills/amazon-billing-and-cost-management-bill-estimate-crud.md
- name: amazon-billing-and-cost-management-invoice-unit-workflow
  slug: amazon-billing-and-cost-management-invoice-unit-workflow
  url: https://artifacts.apis.io/amazon-billing-and-cost-management/skills/amazon-billing-and-cost-management-invoice-unit-workflow.md
- name: amazon-billing-and-cost-management-manage-billing-view
  slug: amazon-billing-and-cost-management-manage-billing-view
  url: https://artifacts.apis.io/amazon-billing-and-cost-management/skills/amazon-billing-and-cost-management-manage-billing-view.md
- name: amazon-billing-and-cost-management-manage-notifications
  slug: amazon-billing-and-cost-management-manage-notifications
  url: https://artifacts.apis.io/amazon-billing-and-cost-management/skills/amazon-billing-and-cost-management-manage-notifications.md
slug: amazon-billing-and-cost-management
tags:
- Billing
- Cost Management
- Cost Explorer
- Budgets
- Cost Optimization
- FinOps
- Amazon Web Services
website: https://aws.amazon.com/aws-cost-management/
---
