---
access_model:
  confidence: medium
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
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Amazon DevOps Guru Agentic Access
  operation_count: 31
  slug: amazon-devops-guru-agentic-access
  summary_line: 31 operations · 14 acting
api_count: 14
apis:
- baseURL: https://devops-guru.amazonaws.com
  baseurl_source: declared
  description: The Accounts API from Amazon DevOps Guru — 3 operation(s) for accounts.
  name: Amazon DevOps Guru Accounts API
  phrasing_intents:
  - id: DescribeAccountHealth
    intent: Get account-wide insight health
    question: How many open reactive and proactive insights does my account have?
  - id: DescribeAccountOverview
    intent: Get insight health for a time range
    question: How many reactive and proactive insights were open during a given period?
  - id: DescribeResourceCollectionHealth
    intent: Get health of a resource collection
    question: How many open insights does a CloudFormation stack collection have?
  phrasing_ops: 3
  slug: amazon-devops-guru-accounts-api
- baseURL: https://devops-guru.amazonaws.com
  baseurl_source: declared
  description: The Anomalies API from Amazon DevOps Guru — 2 operation(s) for anomalies.
  name: Amazon DevOps Guru Anomalies API
  phrasing_intents:
  - id: DescribeAnomaly
    intent: Get details of one anomaly
    question: What is the status and timeline of a specific anomaly?
  - id: ListAnomaliesForInsight
    intent: List anomalies belonging to an insight
    question: Which anomalies make up a particular insight?
  phrasing_ops: 2
  slug: amazon-devops-guru-anomalies-api
- baseURL: https://devops-guru.amazonaws.com
  baseurl_source: declared
  description: The Channels API from Amazon DevOps Guru — 2 operation(s) for channels.
  name: Amazon DevOps Guru Channels API
  phrasing_intents:
  - id: AddNotificationChannel
    intent: Add a notification channel
    question: How do I get DevOps Guru to send me alerts about insights?
  - id: ListNotificationChannels
    intent: List notification channels
    question: Which notification channels are configured for DevOps Guru?
  - id: RemoveNotificationChannel
    intent: Remove a notification channel
    question: How do I stop DevOps Guru from sending insights to a notification channel?
  phrasing_ops: 3
  slug: amazon-devops-guru-channels-api
- baseURL: https://devops-guru.amazonaws.com
  baseurl_source: declared
  description: The Cost Estimation API from Amazon DevOps Guru — 1 operation(s) for cost estimation.
  name: Amazon DevOps Guru Cost Estimation API
  phrasing_intents:
  - id: GetCostEstimation
    intent: Estimate DevOps Guru monthly cost
    question: How much would DevOps Guru cost me to analyze my AWS resources each month?
  - id: StartCostEstimation
    intent: Start a DevOps Guru cost estimate
    question: How do I kick off a monthly cost estimate for DevOps Guru?
  phrasing_ops: 2
  slug: amazon-devops-guru-cost-estimation-api
- baseURL: https://devops-guru.amazonaws.com
  baseurl_source: declared
  description: The Event Sources API from Amazon DevOps Guru — 1 operation(s) for event sources.
  name: Amazon DevOps Guru Event Sources API
  phrasing_intents:
  - id: DescribeEventSourcesConfig
    intent: Describe event source integration status
    question: Is CodeGuru Profiler integrated with DevOps Guru?
  - id: UpdateEventSourcesConfig
    intent: Enable or disable an event source integration
    question: How do I turn on CodeGuru Profiler integration with DevOps Guru?
  phrasing_ops: 2
  slug: amazon-devops-guru-event-sources-api
- baseURL: https://devops-guru.amazonaws.com
  baseurl_source: declared
  description: The Events API from Amazon DevOps Guru — 1 operation(s) for events.
  name: Amazon DevOps Guru Events API
  phrasing_intents:
  - id: ListEvents
    intent: List events from DevOps Guru
    question: What events has DevOps Guru detected across my resources?
  phrasing_ops: 1
  slug: amazon-devops-guru-events-api
- baseURL: https://devops-guru.amazonaws.com
  baseurl_source: declared
  description: The Feedback API from Amazon DevOps Guru — 1 operation(s) for feedback.
  name: Amazon DevOps Guru Feedback API
  phrasing_intents:
  - id: DescribeFeedback
    intent: Get my most recent insight feedback
    question: What feedback did I submit most recently?
  - id: PutFeedback
    intent: Submit feedback on an insight
    question: What's the way to tell DevOps Guru whether an insight was helpful?
  phrasing_ops: 2
  slug: amazon-devops-guru-feedback-api
- baseURL: https://devops-guru.amazonaws.com
  baseurl_source: declared
  description: The Insights API from Amazon DevOps Guru — 3 operation(s) for insights.
  name: Amazon DevOps Guru Insights API
  phrasing_intents:
  - id: DeleteInsight
    intent: Delete an insight and its data
    question: Can I delete an insight along with its anomalies and recommendations?
  - id: DescribeInsight
    intent: Get an insight's details
    question: What anomalies and recommendations are attached to a specific insight?
  - id: ListInsights
    intent: List insights in my account
    question: What insights are open or closed in my DevOps Guru account?
  - id: SearchInsights
    intent: Search insights by severity and type
    question: Can I find only high-severity insights?
  phrasing_ops: 4
  slug: amazon-devops-guru-insights-api
- baseURL: https://devops-guru.amazonaws.com
  baseurl_source: declared
  description: The List Log Anomalies API from Amazon DevOps Guru — 1 operation(s) for list log anomalies.
  name: Amazon DevOps Guru List Log Anomalies API
  phrasing_intents:
  - id: ListAnomalousLogGroups
    intent: List log groups with anomalies
    question: Which log groups contain anomalies detected by DevOps Guru?
  phrasing_ops: 1
  slug: amazon-devops-guru-list-log-anomalies-api
- baseURL: https://devops-guru.amazonaws.com
  baseurl_source: declared
  description: The Organization API from Amazon DevOps Guru — 5 operation(s) for organization.
  name: Amazon DevOps Guru Organization API
  phrasing_intents:
  - id: DescribeOrganizationHealth
    intent: Get organization-wide DevOps Guru health
    question: How many active and predictive insights does my organization have right now?
  - id: DescribeOrganizationOverview
    intent: Summarize organization insight history over a period
    question: How has my organization's DevOps Guru insight history looked over the last month?
  - id: DescribeOrganizationResourceCollectionHealth
    intent: Get health of resource collections across the organization
    question: How healthy are the resources in my organization's resource collections?
  - id: ListOrganizationInsights
    intent: List insights in the organization
    question: Which insights are open across my organization?
  - id: SearchOrganizationInsights
    intent: Search organization insights by time and type
    question: Can I find reactive insights that started within a time range?
  phrasing_ops: 5
  slug: amazon-devops-guru-organization-api
- baseURL: https://devops-guru.amazonaws.com
  baseurl_source: declared
  description: The Recommendations API from Amazon DevOps Guru — 1 operation(s) for recommendations.
  name: Amazon DevOps Guru Recommendations API
  phrasing_intents:
  - id: ListRecommendations
    intent: List recommendations for an insight
    question: What recommendations does DevOps Guru have for a particular insight?
  phrasing_ops: 1
  slug: amazon-devops-guru-recommendations-api
- baseURL: https://devops-guru.amazonaws.com
  baseurl_source: declared
  description: The Resource Collections API from Amazon DevOps Guru — 2 operation(s) for resource collections.
  name: Amazon DevOps Guru Resource Collections API
  phrasing_intents:
  - id: GetResourceCollection
    intent: List resources in a resource collection
    question: Which CloudFormation stacks are in my DevOps Guru resource collection?
  - id: UpdateResourceCollection
    intent: Update the resource collection DevOps Guru analyzes
    question: How do I add CloudFormation stacks to the resource collection DevOps Guru analyzes?
  phrasing_ops: 2
  slug: amazon-devops-guru-resource-collections-api
- baseURL: https://devops-guru.amazonaws.com
  baseurl_source: declared
  description: The Service Integrations API from Amazon DevOps Guru — 1 operation(s) for service integrations.
  name: Amazon DevOps Guru Service Integrations API
  phrasing_intents:
  - id: DescribeServiceIntegration
    intent: Get DevOps Guru service integration status
    question: Is Systems Manager integrated with DevOps Guru?
  - id: UpdateServiceIntegration
    intent: Enable or disable Systems Manager integration
    question: How do I create OpsItems in Systems Manager for DevOps Guru insights?
  phrasing_ops: 2
  slug: amazon-devops-guru-service-integrations-api
- baseURL: https://devops-guru.amazonaws.com
  baseurl_source: declared
  description: The Monitored Resources API from Amazon DevOps Guru — 1 operation(s) for monitored resources.
  name: Amazon DevOps Guru Monitored Resources API
  phrasing_intents:
  - id: ListMonitoredResources
    intent: List log groups monitored by DevOps Guru
    question: Which log groups are being monitored and tagged by DevOps Guru?
  phrasing_ops: 1
  slug: amazon-devops-guru-monitored-resources-api
artifact_total: 178
collections:
- collection_type: postman
  name: Amazon DevOps Guru Accounts API
  slug: postman-amazon-devops-guru-accounts-api
- collection_type: postman
  name: Amazon DevOps Guru Accounts Anomalies API
  slug: postman-amazon-devops-guru-anomalies-api
- collection_type: postman
  name: Amazon DevOps Guru Accounts Channels API
  slug: postman-amazon-devops-guru-channels-api
- collection_type: postman
  name: Amazon DevOps Guru Accounts Cost Estimation API
  slug: postman-amazon-devops-guru-cost-estimation-api
- collection_type: postman
  name: Amazon DevOps Guru Accounts Event Sources API
  slug: postman-amazon-devops-guru-event-sources-api
- collection_type: postman
  name: Amazon DevOps Guru Accounts Events API
  slug: postman-amazon-devops-guru-events-api
- collection_type: postman
  name: Amazon DevOps Guru Accounts Feedback API
  slug: postman-amazon-devops-guru-feedback-api
- collection_type: postman
  name: Amazon DevOps Guru Accounts Insights API
  slug: postman-amazon-devops-guru-insights-api
- collection_type: postman
  name: Amazon DevOps Guru Accounts List Log Anomalies API
  slug: postman-amazon-devops-guru-list-log-anomalies-api
- collection_type: postman
  name: Amazon DevOps Guru Accounts MonitoredResources API
  slug: postman-amazon-devops-guru-monitoredresources-api
- collection_type: postman
  name: Amazon DevOps Guru Accounts Organization API
  slug: postman-amazon-devops-guru-organization-api
- collection_type: postman
  name: Amazon DevOps Guru Accounts Recommendations API
  slug: postman-amazon-devops-guru-recommendations-api
- collection_type: postman
  name: Amazon DevOps Guru Accounts Resource Collections API
  slug: postman-amazon-devops-guru-resource-collections-api
- collection_type: postman
  name: Amazon DevOps Guru Accounts Service Integrations API
  slug: postman-amazon-devops-guru-service-integrations-api
- collection_type: open
  name: Amazon DevOps Guru Accounts API
  slug: open-amazon-devops-guru-accounts-api
- collection_type: open
  name: Amazon DevOps Guru Accounts Anomalies API
  slug: open-amazon-devops-guru-anomalies-api
- collection_type: open
  name: Amazon DevOps Guru Accounts Channels API
  slug: open-amazon-devops-guru-channels-api
- collection_type: open
  name: Amazon DevOps Guru Accounts Cost Estimation API
  slug: open-amazon-devops-guru-cost-estimation-api
- collection_type: open
  name: Amazon DevOps Guru Accounts Event Sources API
  slug: open-amazon-devops-guru-event-sources-api
- collection_type: open
  name: Amazon DevOps Guru Accounts Events API
  slug: open-amazon-devops-guru-events-api
- collection_type: open
  name: Amazon DevOps Guru Accounts Feedback API
  slug: open-amazon-devops-guru-feedback-api
- collection_type: open
  name: Amazon DevOps Guru Accounts Insights API
  slug: open-amazon-devops-guru-insights-api
- collection_type: open
  name: Amazon DevOps Guru Accounts List Log Anomalies API
  slug: open-amazon-devops-guru-list-log-anomalies-api
- collection_type: open
  name: Amazon DevOps Guru Accounts MonitoredResources API
  slug: open-amazon-devops-guru-monitoredresources-api
- collection_type: open
  name: Amazon DevOps Guru Accounts Organization API
  slug: open-amazon-devops-guru-organization-api
- collection_type: open
  name: Amazon DevOps Guru Accounts Recommendations API
  slug: open-amazon-devops-guru-recommendations-api
- collection_type: open
  name: Amazon DevOps Guru Accounts Resource Collections API
  slug: open-amazon-devops-guru-resource-collections-api
- collection_type: open
  name: Amazon DevOps Guru Accounts Service Integrations API
  slug: open-amazon-devops-guru-service-integrations-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-devops-guru/rules/amazon-devops-guru-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-devops-guru-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-devops-guru/rules/amazon-devops-guru-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-devops-guru-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-devops-guru/rules/amazon-devops-guru-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-devops-guru-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-devops-guru/vocabulary/amazon-devops-guru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-devops-guru-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-devops-guru/data-model/amazon-devops-guru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-devops-guru-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-devops-guru/cli/amazon-devops-guru-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-devops-guru-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-devops-guru/changelog/amazon-devops-guru-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-devops-guru-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/devops-guru/latest/userguide/devops-guru-end-of-support.html
- group: design
  href: https://artifacts.apis.io/amazon-devops-guru/lifecycle/amazon-devops-guru-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-devops-guru-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-devops-guru/errors/amazon-devops-guru-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-devops-guru-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-devops-guru/conformance/amazon-devops-guru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-devops-guru-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-devops-guru/llms/amazon-devops-guru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-devops-guru-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-devops-guru/well-known/amazon-devops-guru-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-devops-guru-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-devops-guru/well-known/amazon-devops-guru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-devops-guru-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-devops-guru/hosts/amazon-devops-guru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-devops-guru-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-devops-guru/vendors/amazon-devops-guru-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-devops-guru-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-devops-guru/packages/amazon-devops-guru-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-devops-guru-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-devops-guru/packages/amazon-devops-guru-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-devops-guru-packages.yml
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
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/devops-guru/pricing/
- group: operate
  href: https://artifacts.apis.io/amazon-devops-guru/rate-limits/amazon-devops-guru-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-devops-guru-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-devops-guru/finops/amazon-devops-guru-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-devops-guru-finops.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-devops-guru/plans/amazon-devops-guru-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-devops-guru-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-devops-guru/capabilities/amazon-devops-guru-capability-edges.yml
  title: Amazon DevOps Guru Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-devops-guru-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-devops-guru/overview
- group: agent
  href: https://artifacts.apis.io/amazon-devops-guru/agentic-access/amazon-devops-guru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-devops-guru-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-devops-guru/security/amazon-devops-guru-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-devops-guru-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-devops-guru/security/amazon-devops-guru-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-devops-guru-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-devops-guru/security/amazon-devops-guru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-devops-guru-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-devops-guru/authentication/amazon-devops-guru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-devops-guru-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/devops-guru/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/devops-guru/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/devops-guru/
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
  url: https://aws.amazon.com/blogs/devops/category/artificial-intelligence/amazon-devops-guru/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/devops-guru/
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
  href: https://artifacts.apis.io/amazon-devops-guru/rules/amazon-devops-guru-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-devops-guru-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-devops-guru/vocabulary/amazon-devops-guru-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-devops-guru-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-devops-guru/terms/amazon-devops-guru-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-devops-guru-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-devops-guru/privacy/amazon-devops-guru-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-devops-guru-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-devops-guru/compliance/amazon-devops-guru-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-devops-guru-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-devops-guru/eligibility/amazon-devops-guru-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-devops-guru-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-devops-guru/ai-preferences/amazon-devops-guru-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-devops-guru-ai-preferences.yml
created: '2026-03-16'
description: Amazon DevOps Guru is a machine learning-powered service that makes it easy to improve an application's operational performance and availability. It detects behaviors that deviate from normal operating patterns so you can identify operational issues long before they impact your customers.
examples:
- key_count: 5
  name: Amazon DevOps Guru Anomalous Log Group Example
  slug: amazon-devops-guru-anomalous-log-group-example
- key_count: 1
  name: Amazon DevOps Guru Cloud Formation Collection Example
  slug: amazon-devops-guru-cloud-formation-collection-example
- key_count: 3
  name: Amazon DevOps Guru Cloud Formation Health Example
  slug: amazon-devops-guru-cloud-formation-health-example
- key_count: 8
  name: Amazon DevOps Guru Event Example
  slug: amazon-devops-guru-event-example
- key_count: 1
  name: Amazon DevOps Guru Event Sources Config Example
  slug: amazon-devops-guru-event-sources-config-example
- key_count: 3
  name: Amazon DevOps Guru Insight Health Example
  slug: amazon-devops-guru-insight-health-example
- key_count: 1
  name: Amazon DevOps Guru Log Anomaly Showcase Example
  slug: amazon-devops-guru-log-anomaly-showcase-example
- key_count: 2
  name: Amazon DevOps Guru Notification Channel Example
  slug: amazon-devops-guru-notification-channel-example
- key_count: 1
  name: Amazon DevOps Guru Ops Center Integration Example
  slug: amazon-devops-guru-ops-center-integration-example
- key_count: 3
  name: Amazon DevOps Guru Performance Insights Metric Query Example
  slug: amazon-devops-guru-performance-insights-metric-query-example
- key_count: 14
  name: Amazon DevOps Guru Proactive Anomaly Example
  slug: amazon-devops-guru-proactive-anomaly-example
- key_count: 9
  name: Amazon DevOps Guru Proactive Insight Example
  slug: amazon-devops-guru-proactive-insight-example
- key_count: 13
  name: Amazon DevOps Guru Reactive Anomaly Example
  slug: amazon-devops-guru-reactive-anomaly-example
- key_count: 8
  name: Amazon DevOps Guru Reactive Insight Example
  slug: amazon-devops-guru-reactive-insight-example
- key_count: 7
  name: Amazon DevOps Guru Recommendation Example
  slug: amazon-devops-guru-recommendation-example
- key_count: 2
  name: Amazon DevOps Guru Resource Collection Example
  slug: amazon-devops-guru-resource-collection-example
- key_count: 1
  name: Amazon DevOps Guru Service Collection Example
  slug: amazon-devops-guru-service-collection-example
- key_count: 3
  name: Amazon DevOps Guru Service Health Example
  slug: amazon-devops-guru-service-health-example
- key_count: 2
  name: Amazon DevOps Guru Service Insight Health Example
  slug: amazon-devops-guru-service-insight-health-example
- key_count: 1
  name: Amazon DevOps Guru Sns Channel Config Example
  slug: amazon-devops-guru-sns-channel-config-example
- key_count: 2
  name: Amazon DevOps Guru Tag Collection Example
  slug: amazon-devops-guru-tag-collection-example
- key_count: 4
  name: Amazon DevOps Guru Tag Health Example
  slug: amazon-devops-guru-tag-health-example
features:
- description: Uses machine learning to detect behavioral deviations across hundreds of AWS metrics without manual threshold configuration.
  name: ML-Powered Anomaly Detection
- description: Identifies anomalies before they become operational issues, allowing teams to remediate before customer impact.
  name: Proactive Insights
- description: Surfaces insights when active operational issues are detected to accelerate root cause analysis.
  name: Reactive Insights
- description: Provides specific remediation recommendations with links to relevant documentation and AWS console pages.
  name: Actionable Recommendations
- description: Analyzes CloudWatch Logs for log-based anomalies to include log patterns in operational insights.
  name: CloudWatch Logs Integration
- description: Automatically creates OpsCenter OpsItems for detected insights to streamline incident management.
  name: AWS OpsCenter Integration
- description: Define which applications to monitor by specifying CloudFormation stack names for precise application-scoped coverage.
  name: CloudFormation-Based Coverage
- description: Enable DevOps Guru across an entire AWS Organization to centrally monitor all accounts and regions.
  name: Organizations Integration
finops:
- has_sources: true
  method: derived
  name: Amazon DevOps Guru Finops
  primary_unit: resource hour
  service_category: ''
  slug: amazon-devops-guru-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Ingests CloudWatch metrics and logs for anomaly detection and event correlation.
  name: Amazon CloudWatch
- description: Uses CloudFormation stacks to define application boundaries for targeted monitoring coverage.
  name: AWS CloudFormation
- description: Automatically creates OpsCenter OpsItems for detected insights to enable incident management workflows.
  name: AWS OpsCenter
- description: Sends insight notifications to SNS topics for routing to teams via email, Slack, PagerDuty, or other channels.
  name: Amazon SNS
- description: Enables organization-wide monitoring by aggregating insights across multiple AWS accounts.
  name: AWS Organizations
- description: Emits DevOps Guru events to EventBridge for custom automation and routing workflows.
  name: Amazon EventBridge
json_schemas:
- name: AddNotificationChannelResponse
  property_count: 1
  slug: amazon-devops-guru-add-notification-channel-response
- name: AmazonCodeGuruProfilerIntegration
  property_count: 1
  slug: amazon-devops-guru-amazon-code-guru-profiler-integration
- name: AnomalousLogGroup
  property_count: 5
  slug: amazon-devops-guru-anomalous-log-group
- name: CloudFormationCollection
  property_count: 1
  slug: amazon-devops-guru-cloud-formation-collection
- name: CloudFormationCostEstimationResourceCollectionFilter
  property_count: 1
  slug: amazon-devops-guru-cloud-formation-cost-estimation-resource-collection-filter
- name: CloudFormationHealth
  property_count: 3
  slug: amazon-devops-guru-cloud-formation-health
- name: DescribeAccountHealthResponse
  property_count: 5
  slug: amazon-devops-guru-describe-account-health-response
- name: DescribeAccountOverviewResponse
  property_count: 3
  slug: amazon-devops-guru-describe-account-overview-response
- name: DescribeEventSourcesConfigResponse
  property_count: 1
  slug: amazon-devops-guru-describe-event-sources-config-response
- name: DescribeFeedbackResponse
  property_count: 1
  slug: amazon-devops-guru-describe-feedback-response
- name: DescribeOrganizationHealthResponse
  property_count: 4
  slug: amazon-devops-guru-describe-organization-health-response
- name: DescribeOrganizationResourceCollectionHealthResponse
  property_count: 5
  slug: amazon-devops-guru-describe-organization-resource-collection-health-response
- name: DescribeResourceCollectionHealthResponse
  property_count: 4
  slug: amazon-devops-guru-describe-resource-collection-health-response
- name: DescribeServiceIntegrationResponse
  property_count: 1
  slug: amazon-devops-guru-describe-service-integration-response
- name: EventClass
  property_count: 0
  slug: amazon-devops-guru-event-class
- name: Event
  property_count: 8
  slug: amazon-devops-guru-event
- name: EventSource
  property_count: 0
  slug: amazon-devops-guru-event-source
- name: EventSourcesConfig
  property_count: 1
  slug: amazon-devops-guru-event-sources-config
- name: EventTimeRange
  property_count: 2
  slug: amazon-devops-guru-event-time-range
- name: GetCostEstimationResponse
  property_count: 6
  slug: amazon-devops-guru-get-cost-estimation-response
- name: GetResourceCollectionResponse
  property_count: 2
  slug: amazon-devops-guru-get-resource-collection-response
- name: InsightFeedbackOption
  property_count: 0
  slug: amazon-devops-guru-insight-feedback-option
- name: InsightHealth
  property_count: 3
  slug: amazon-devops-guru-insight-health
- name: InsightId
  property_count: 0
  slug: amazon-devops-guru-insight-id
- name: ListAnomalousLogGroupsResponse
  property_count: 3
  slug: amazon-devops-guru-list-anomalous-log-groups-response
- name: ListEventsResponse
  property_count: 2
  slug: amazon-devops-guru-list-events-response
- name: ListInsightsClosedStatusFilter
  property_count: 2
  slug: amazon-devops-guru-list-insights-closed-status-filter
- name: ListMonitoredResourcesResponse
  property_count: 2
  slug: amazon-devops-guru-list-monitored-resources-response
- name: ListNotificationChannelsResponse
  property_count: 2
  slug: amazon-devops-guru-list-notification-channels-response
- name: ListOrganizationInsightsResponse
  property_count: 3
  slug: amazon-devops-guru-list-organization-insights-response
- name: LogAnomalyShowcase
  property_count: 1
  slug: amazon-devops-guru-log-anomaly-showcase
- name: LogsAnomalyDetectionIntegrationConfig
  property_count: 1
  slug: amazon-devops-guru-logs-anomaly-detection-integration-config
- name: NotificationChannel
  property_count: 2
  slug: amazon-devops-guru-notification-channel
- name: NotificationFilterConfig
  property_count: 2
  slug: amazon-devops-guru-notification-filter-config
- name: OpsCenterIntegrationConfig
  property_count: 1
  slug: amazon-devops-guru-ops-center-integration-config
- name: OpsCenterIntegration
  property_count: 1
  slug: amazon-devops-guru-ops-center-integration
- name: PerformanceInsightsMetricQuery
  property_count: 3
  slug: amazon-devops-guru-performance-insights-metric-query
- name: ProactiveAnomaly
  property_count: 14
  slug: amazon-devops-guru-proactive-anomaly
- name: ProactiveInsight
  property_count: 9
  slug: amazon-devops-guru-proactive-insight
- name: PutFeedbackResponse
  property_count: 0
  slug: amazon-devops-guru-put-feedback-response
- name: ReactiveAnomaly
  property_count: 13
  slug: amazon-devops-guru-reactive-anomaly
- name: ReactiveInsight
  property_count: 8
  slug: amazon-devops-guru-reactive-insight
- name: Recommendation
  property_count: 7
  slug: amazon-devops-guru-recommendation
- name: RemoveNotificationChannelResponse
  property_count: 0
  slug: amazon-devops-guru-remove-notification-channel-response
- name: ResourceCollection
  property_count: 2
  slug: amazon-devops-guru-resource-collection
- name: ResourcePermission
  property_count: 0
  slug: amazon-devops-guru-resource-permission
- name: ResourceTypeFilters
  property_count: 0
  slug: amazon-devops-guru-resource-type-filters
- name: SearchOrganizationInsightsResponse
  property_count: 3
  slug: amazon-devops-guru-search-organization-insights-response
- name: ServiceCollection
  property_count: 1
  slug: amazon-devops-guru-service-collection
- name: ServiceHealth
  property_count: 3
  slug: amazon-devops-guru-service-health
- name: ServiceInsightHealth
  property_count: 2
  slug: amazon-devops-guru-service-insight-health
- name: SnsChannelConfig
  property_count: 1
  slug: amazon-devops-guru-sns-channel-config
- name: StartCostEstimationResponse
  property_count: 0
  slug: amazon-devops-guru-start-cost-estimation-response
- name: TagCollection
  property_count: 2
  slug: amazon-devops-guru-tag-collection
- name: TagCostEstimationResourceCollectionFilters
  property_count: 0
  slug: amazon-devops-guru-tag-cost-estimation-resource-collection-filters
- name: TagHealth
  property_count: 4
  slug: amazon-devops-guru-tag-health
- name: UpdateCloudFormationCollectionFilter
  property_count: 1
  slug: amazon-devops-guru-update-cloud-formation-collection-filter
- name: UpdateEventSourcesConfigResponse
  property_count: 0
  slug: amazon-devops-guru-update-event-sources-config-response
- name: UpdateResourceCollectionResponse
  property_count: 0
  slug: amazon-devops-guru-update-resource-collection-response
- name: UpdateServiceIntegrationResponse
  property_count: 0
  slug: amazon-devops-guru-update-service-integration-response
- name: UpdateTagCollectionFilters
  property_count: 0
  slug: amazon-devops-guru-update-tag-collection-filters
json_structures:
- name: Amazon DevOps Guru Anomalous Log Group Structure
  property_count: 5
  slug: amazon-devops-guru-anomalous-log-group-structure
- name: Amazon DevOps Guru Cloud Formation Collection Structure
  property_count: 1
  slug: amazon-devops-guru-cloud-formation-collection-structure
- name: Amazon DevOps Guru Cloud Formation Health Structure
  property_count: 3
  slug: amazon-devops-guru-cloud-formation-health-structure
- name: Amazon DevOps Guru Event Sources Config Structure
  property_count: 1
  slug: amazon-devops-guru-event-sources-config-structure
- name: Amazon DevOps Guru Event Structure
  property_count: 8
  slug: amazon-devops-guru-event-structure
- name: Amazon DevOps Guru Insight Health Structure
  property_count: 3
  slug: amazon-devops-guru-insight-health-structure
- name: Amazon DevOps Guru Log Anomaly Showcase Structure
  property_count: 1
  slug: amazon-devops-guru-log-anomaly-showcase-structure
- name: Amazon DevOps Guru Notification Channel Structure
  property_count: 2
  slug: amazon-devops-guru-notification-channel-structure
- name: Amazon DevOps Guru Ops Center Integration Structure
  property_count: 1
  slug: amazon-devops-guru-ops-center-integration-structure
- name: Amazon DevOps Guru Performance Insights Metric Query Structure
  property_count: 3
  slug: amazon-devops-guru-performance-insights-metric-query-structure
- name: Amazon DevOps Guru Proactive Anomaly Structure
  property_count: 14
  slug: amazon-devops-guru-proactive-anomaly-structure
- name: Amazon DevOps Guru Proactive Insight Structure
  property_count: 9
  slug: amazon-devops-guru-proactive-insight-structure
- name: Amazon DevOps Guru Reactive Anomaly Structure
  property_count: 13
  slug: amazon-devops-guru-reactive-anomaly-structure
- name: Amazon DevOps Guru Reactive Insight Structure
  property_count: 8
  slug: amazon-devops-guru-reactive-insight-structure
- name: Amazon DevOps Guru Recommendation Structure
  property_count: 7
  slug: amazon-devops-guru-recommendation-structure
- name: Amazon DevOps Guru Resource Collection Structure
  property_count: 2
  slug: amazon-devops-guru-resource-collection-structure
- name: Amazon DevOps Guru Service Collection Structure
  property_count: 1
  slug: amazon-devops-guru-service-collection-structure
- name: Amazon DevOps Guru Service Health Structure
  property_count: 3
  slug: amazon-devops-guru-service-health-structure
- name: Amazon DevOps Guru Service Insight Health Structure
  property_count: 2
  slug: amazon-devops-guru-service-insight-health-structure
- name: Amazon DevOps Guru Sns Channel Config Structure
  property_count: 1
  slug: amazon-devops-guru-sns-channel-config-structure
- name: Amazon DevOps Guru Tag Collection Structure
  property_count: 2
  slug: amazon-devops-guru-tag-collection-structure
- name: Amazon DevOps Guru Tag Health Structure
  property_count: 4
  slug: amazon-devops-guru-tag-health-structure
jsonld:
- class_count: 23
  name: Amazon Devops Guru Context
  property_count: 54
  slug: amazon-devops-guru-context
layout: provider
modified: '2026-05-19'
name: Amazon DevOps Guru
nav: Providers
network: true
overview: 'Amazon DevOps Guru is listed with 14 APIs on the [APIs.io](https://apis.io/) network, including Accounts API, Anomalies API, Channels API, and 11 more. Tagged areas include Anomaly Detection, Amazon Web Services, DevOps, Machine Learning, and Operational Intelligence.


  The Amazon DevOps Guru catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon DevOps Guru''s developer surface includes CLI, changelog, getting-started guide, pricing, authentication, developer portal, documentation, and 47 more developer resources.'
plans:
- name: Amazon DevOps Guru Plans Pricing
  plan_count: 4
  slug: amazon-devops-guru-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Amazon DevOps Guru Rate Limits
  slug: amazon-devops-guru-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon DevOps Guru — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-devops-guru-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Amazon DevOps Guru API Rules
  rule_count: 60
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 3
  slug: amazon-devops-guru-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Amazon DevOps Guru API Rules
  rule_count: 23
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 10
  slug: amazon-devops-guru-spectral-rules
score:
  band: exemplar
  composite: 78.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 75.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.03
  coverage:
    artifact_dirs: 46
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 85.2
    developer_ergonomics: 73.3
    discoverability: 91.1
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 78.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-devops-guru/amazon-devops-guru-2026-06-20T171630.png
security:
- kind: authentication
  name: Amazon DevOps Guru Authentication
  slug: amazon-devops-guru-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon DevOps Guru Domain Security
  slug: amazon-devops-guru-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon DevOps Guru Vulnerability Disclosure
  slug: amazon-devops-guru-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon DevOps Guru Trust Center
  slug: amazon-devops-guru-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-devops-guru
tags:
- Anomaly Detection
- Amazon Web Services
- DevOps
- Machine Learning
- Operational Intelligence
use_cases:
- description: Detect potential issues in application behavior before they impact end users using ML-powered proactive insights.
  name: Proactive Operational Monitoring
- description: Rapidly identify the root cause of operational incidents by correlating anomalies, events, and recommendations.
  name: Incident Root Cause Analysis
- description: Use continuous behavioral monitoring to identify performance bottlenecks and optimization opportunities.
  name: Application Performance Optimization
- description: Monitor operational health across all accounts in an AWS Organization from a single pane of glass.
  name: Multi-Account Operations
- description: Integrate DevOps Guru insights into CI/CD pipelines to gate deployments on operational health status.
  name: DevOps Pipeline Integration
website: https://aws.amazon.com/devops-guru/
---
