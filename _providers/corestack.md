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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted, unified Model Context Protocol server exposing 100 documented tools across five domains — Common/Auth (10), FinOps (24), Graphion (45), Assessment (15) and Workload (6) — at a single /mcp endp
  name: CoreStack MCP Server
  slug: corestack-mcp-server
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Access Pillar
  name: CoreStack Access API
  phrasing_intents:
  - id: AccessSummaryCount
    intent: Count governance violations across cloud services
    question: How many access governance violations are there across my cloud accounts?
  - id: AccessSummaryDashboardCount
    intent: Get the governance summary dashboard
    question: What does the governance summary dashboard show?
  - id: AccessViolations
    intent: List governance violations
    question: Which accounts violate governance rules in a service?
  - id: AccessDetails
    intent: Get details of one violation
    question: What are the details of a specific violation?
  - id: AccessVisibilityFilters
    intent: Get the visibility filters
    question: Which tenants, accounts and guardrails can I filter visibility by?
  phrasing_ops: 5
  slug: corestack-access-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Cloud Accounts
  name: CoreStack Account Governance API
  phrasing_intents:
  - id: CloudAccountConfigValidation
    intent: Validate a cloud account's configuration
    question: Is my cloud account's configuration compliant with the policy engine?
  - id: AssessmentValidationDetails
    intent: Record an assessment validation result
    question: How do I report the results of an operations, cost, security or access assessment?
  - id: AssessmentReValidation
    intent: Re-run an assessment validation
    question: Can I re-run a cost or security assessment on a cloud account?
  - id: AssessmentResults
    intent: Get a cloud account's assessment history
    question: What does the OSCAR summary say about a cloud account's assessments?
  phrasing_ops: 4
  slug: corestack-account-governance-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: AI Agent Framework API
  name: CoreStack AI Agent API
  phrasing_intents:
  - id: ConfirmAgentAction
    intent: Confirm or deny a pending agent action
    question: How does an agent confirm a pending action like a workload creation?
  - id: BatchArtifacts
    intent: Retrieve several agent artifact details
    question: Can I fetch the details of multiple agent artifacts at once?
  - id: DeleteArtifact
    intent: Delete an agent artifact
    question: How do I delete an agent-generated artifact?
  - id: GetArtifact
    intent: Get an agent artifact's details
    question: What are the current details of a saved agent artifact?
  - id: UnpinArtifact
    intent: Unpin an agent artifact from the Insights dashboard
    question: How do I unpin an artifact from the Insights dashboard?
  - id: PinArtifact
    intent: Pin an agent artifact to the Insights dashboard
    question: Can I pin an agent artifact to the Insights dashboard?
  - id: ShareArtifact
    intent: Share an agent artifact with a user or email
    question: How do I share an agent artifact with a colleague?
  - id: ArtifactShareCandidates
    intent: List users who can receive an artifact share
    question: Who in my tenant can I share this agent artifact with?
  phrasing_ops: 51
  slug: corestack-ai-agent-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Application Health
  name: CoreStack Application Health API
  phrasing_intents:
  - id: BatchApplicationHealthDetails
    intent: Get health details for several apps
    question: Can I pull health details for a batch of applications?
  - id: ListApplicationHealth
    intent: List application health
    question: Which applications have health alerts?
  - id: MetricResourceUtilization
    intent: Get resource utilization metrics
    question: How much CPU and memory is a resource using?
  phrasing_ops: 3
  slug: corestack-application-health-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Application Security
  name: CoreStack App Sec Ops API
  phrasing_intents:
  - id: BatchApplication
    intent: Look up several application IDs at once
    question: How do I fetch details for a batch of application IDs in one call?
  - id: CreateApplication
    intent: Create an application
    question: How do I register a new application with its owner and business criticality?
  - id: GetApplication
    intent: Get an application's details
    question: What are the details of one application?
  - id: UpdateApplication
    intent: Update an application's details
    question: How do I change an application's owner or criticality?
  - id: ListApplication
    intent: List applications
    question: Which applications exist in my tenant?
  - id: BCSAnswerVersionCreate
    intent: Create a BCS answer version
    question: How do I submit a new version of BCS answers with weights?
  - id: BCSAnswerVersionHistory
    intent: List BCS answer version history
    question: What BCS answer versions have been submitted for my tenant?
  - id: ListBCSQuestions
    intent: List BCS questions
    question: What questions are included in the BCS questionnaire?
  phrasing_ops: 49
  slug: corestack-appsecops-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Assessment
  name: CoreStack Assessment API
  phrasing_intents:
  - id: AssessmentValidation
    intent: Assess access requirements for a cloud account
    question: Can CoreStack check whether a cloud account's access requirements are met?
  - id: AssessmentComplianceValidation
    intent: List compliance configurations for a cloud account
    question: Which compliance configurations are set for a cloud account under a tenant?
  phrasing_ops: 2
  slug: corestack-assessment-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Attachments
  name: CoreStack Attachments API
  phrasing_intents:
  - id: batch
    intent: Fetch several attachments by ID
    question: How do I fetch a batch of attachments by their IDs?
  - id: create
    intent: Create an attachment
    question: How do I create a new attachment with a file name?
  - id: get
    intent: Get an attachment
    question: How do I look up one attachment by its ID?
  - id: update
    intent: Update an attachment
    question: How do I rename an existing attachment?
  - id: upload
    intent: Upload bytes to an attachment
    question: How do I upload the actual file bytes to an attachment?
  - id: download
    intent: Download an attachment's bytes
    question: How do I download the file bytes of an attachment?
  phrasing_ops: 6
  slug: corestack-attachments-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Tokens
  name: CoreStack Authorization API
  phrasing_intents:
  - id: authToken
    intent: Get an access token for API calls
    question: How do I get an access token to call the CoreStack API?
  - id: RefreshToken
    intent: Extend an expired access token
    question: Can I renew an access token that has already expired?
  - id: SsoRedirectUrl
    intent: Get a single sign-on redirect URL
    question: How do I send a user to a single sign-on login page?
  - id: SwitchMasterAccount
    intent: Switch to a different master account
    question: How do I switch my API calls to a different master account?
  - id: UserSessionDetails
    intent: Get my user session and roles
    question: Which roles and account do I currently have access to?
  phrasing_ops: 5
  slug: corestack-authorization-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Templates, Scripts & Blueprints
  name: CoreStack Automation API
  phrasing_intents:
  - id: ViewTemplateJob
    intent: View a template job
    question: What did a specific template job run, and did it succeed?
  - id: ListTemplatesJobs
    intent: List template jobs
    question: Which template jobs have run in my tenant?
  - id: ListTemplates
    intent: List automation templates
    question: Which automation templates exist in my tenant?
  - id: CreateTemplate
    intent: Create an automation template
    question: How do I create a new template to provision resources?
  - id: DeleteTemplate
    intent: Delete an automation template
    question: How do I remove a template I no longer need?
  - id: DescribeTemplate
    intent: Describe an automation template
    question: What are the details of a template I already created?
  - id: UpdateTemplate
    intent: Update an automation template
    question: Can I change the description or content of an existing template?
  - id: ExecuteTemplate
    intent: Run an automation template
    question: How do I run a template against a cloud account?
  phrasing_ops: 31
  slug: corestack-automation-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Automation WorkFlows
  name: CoreStack Automation WorkFlows API
  phrasing_intents:
  - id: BatchWorkFlows
    intent: Retrieve several workflows by id
    question: Can I fetch the details of multiple workflows at once by their ids?
  - id: CreateWorkFlow
    intent: Create an automation workflow
    question: How do I create a new workflow that runs on a schedule?
  - id: DeleteWorkFlow
    intent: Delete a workflow
    question: How do I delete a workflow I no longer need?
  - id: GetWorkFlow
    intent: Get a workflow's definition
    question: What filters, actions and rules does a specific workflow contain?
  - id: UpdateWorkFlow
    intent: Update a workflow
    question: How do I change the filters or actions on an existing workflow?
  - id: ListWorkFlows
    intent: List workflow ids matching criteria
    question: Which workflow ids match a given filter?
  - id: ListWorkFlowMasterRules
    intent: List master rules for a workflow category
    question: What master rules exist for a workflow category in a tenant?
  phrasing_ops: 7
  slug: corestack-automation-workflows-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: AWS Security Hub
  name: CoreStack AWS Security Hub API
  phrasing_intents:
  - id: getFindingsBatch
    intent: Get a batch of Security Hub findings
    question: How do I fetch several AWS Security Hub findings by id at once?
  - id: listFindings
    intent: List Security Hub finding ids
    question: Which Security Hub finding ids exist for my tenant?
  - id: fetchFindingsFiltersProductName
    intent: List Security Hub product names for filters
    question: What product names can I filter Security Hub findings by?
  - id: fetchFindingFiltersRecordState
    intent: List Security Hub record states for filters
    question: What record states can I filter Security Hub findings by?
  - id: fetchFindingsFiltersRegion
    intent: List Security Hub region filter values
    question: Which AWS regions can I filter Security Hub findings by?
  - id: fetchFindingsFiltersResource
    intent: List Security Hub resource filter values
    question: What resource values can I filter Security Hub findings by?
  - id: fetchFindingsFiltersSeverity
    intent: List Security Hub severity filter values
    question: Which severity levels can I filter Security Hub findings by?
  - id: getRegionResults
    intent: Get Security Hub region validation results
    question: How do I validate that a cloud account's regions are covered by Security Hub?
  phrasing_ops: 8
  slug: corestack-aws-security-hub-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage AWS SSM
  name: CoreStack Aws Ssm API
  phrasing_intents:
  - id: DocumentVersionsBatch
    intent: Batch fetch SSM document versions
    question: Can I fetch several versions of an SSM document in one call?
  - id: DocumentVersionsList
    intent: List versions of an SSM document
    question: What versions exist for an SSM document?
  - id: ListDocumentFilters
    intent: List filters for SSM documents
    question: Which filters can I use to find SSM documents?
  - id: DocumentBatch
    intent: Batch fetch SSM documents
    question: Can I fetch several SSM documents in one call?
  - id: ExecutionBatch
    intent: Batch fetch SSM document executions
    question: Can I fetch several SSM document executions in one call?
  - id: ExecutionList
    intent: List SSM document executions
    question: Which SSM document executions have run?
  - id: DocumentList
    intent: List SSM documents
    question: What SSM documents exist in my tenant?
  - id: DocumentSync
    intent: Manually sync SSM documents
    question: Can I force a manual sync of SSM documents for specific cloud accounts?
  phrasing_ops: 11
  slug: corestack-awsssm-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage AWS SSM Automation
  name: CoreStack AwsSsm Automation API
  phrasing_intents:
  - id: AutomationExecute
    intent: Run an AWS Systems Manager automation
    question: How do I run an AWS Systems Manager automation document for a cloud account?
  - id: CancelAutomation
    intent: Cancel an automation execution
    question: How do I stop an AWS Systems Manager automation that is already running?
  - id: ExecutionStepBatch
    intent: Batch process automation execution steps
    question: Can I process several automation execution steps in one request?
  - id: ExecutionStepList
    intent: List steps of an automation execution
    question: What steps did an AWS Systems Manager automation run?
  phrasing_ops: 4
  slug: corestack-awsssm-automation-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage AWS SSM Command
  name: CoreStack AwsSsm Command API
  phrasing_intents:
  - id: CommandExecute
    intent: Run an AWS Systems Manager document
    question: How do I run an SSM command on a set of EC2 instances?
  - id: CancelCommand
    intent: Cancel an SSM command execution
    question: How do I stop a Systems Manager command that is still running?
  - id: ExecutionInstanceBatch
    intent: List SSM command execution instances in bulk
    question: Which instances ran a particular command execution?
  - id: ExecutionInstanceList
    intent: List instances of a command execution
    question: What happened on each instance of a command execution?
  phrasing_ops: 4
  slug: corestack-awsssm-command-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Azure DevOps Pipeline DashBoard
  name: CoreStack Azure DevOps Pipeline DashBoard API
  phrasing_intents:
  - id: ListBuildLogs
    intent: List the log files of an Azure DevOps build
    question: Which log files are available for my Azure DevOps build?
  - id: ListBuilds
    intent: List builds of a pipeline in Azure DevOps
    question: Which builds ran for a pipeline in Azure DevOps?
  - id: ListBuildWorkItems
    intent: List work items linked to an Azure DevOps build
    question: Which work items are linked to a particular build?
  - id: ListPipelines
    intent: List pipelines in an Azure DevOps project
    question: What pipelines are available in an Azure DevOps project?
  - id: ListProjects
    intent: List Azure DevOps projects
    question: Which Azure DevOps projects exist under my account?
  phrasing_ops: 5
  slug: corestack-azure-devops-pipeline-dashboard-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Background Jobs
  name: CoreStack Background Jobs API
  phrasing_intents:
  - id: BackgroundJobActivation
    intent: Set when a background job runs next
    question: How do I schedule a background job to run at a specific time?
  - id: BackgroundJobBatch
    intent: Get several background jobs by ID
    question: Can I fetch details for a batch of background jobs at once?
  - id: BackgroundJobCancel
    intent: Cancel a background job
    question: How do I stop a background job that is still processing?
  - id: BackgroundJobForwardingCheck
    intent: Check federation routing for a background job
    question: How do I verify the federation route a background job would take?
  - id: BackgroundJobInvalidation
    intent: Invalidate background jobs
    question: How do I invalidate background jobs so they stop processing?
  - id: BackgroundJobList
    intent: List background jobs
    question: Which background jobs are currently queued or running?
  - id: BackgroundJobLog
    intent: Get log entries for a background job
    question: Where can I see the log entries for a background job?
  - id: BackgroundJobLoggerSet
    intent: Set a background job logger level
    question: How do I change the log level of a background job worker?
  phrasing_ops: 17
  slug: corestack-background-jobs-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Cost Management
  name: CoreStack Billing API
  phrasing_intents:
  - id: GetCostAggregation
    intent: Aggregate costs for a period
    question: How much did my service accounts spend over a date range?
  - id: GetCostAggregationBatch
    intent: Run several cost aggregations in one request
    question: Can I run many cost aggregations in a single request?
  - id: GetCostAggregationTrend
    intent: Get a cost trend over time
    question: How has my spend trended over time?
  - id: CostAndUsageAggregationTrend
    intent: Get cost and usage trends over time
    question: How do my costs and usage trend together over a period?
  - id: GetDescriptionTrend
    intent: Get a trend of charge descriptions
    question: Can I see how charge descriptions trend over time?
  - id: GetExtraKeysByServiceAccounts
    intent: List extra keys in service account billing
    question: What extra keys are stored for my service accounts?
  - id: GetBillingIdentities
    intent: List distinct billing line-item identities
    question: Which line-item identities exist for a period?
  - id: GetLineItemSummary
    intent: List values for a group-by key
    question: What values exist for a given group-by key in billing?
  phrasing_ops: 17
  slug: corestack-billing-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Billing commitment
  name: CoreStack Billing Commitment API
  phrasing_intents:
  - id: GetBillingCommitment
    intent: Get Azure billing commitment details
    question: How much Azure commitment do I have left?
  - id: ListBillingCommitmentEvents
    intent: List Azure billing commitment events
    question: What billing commitment events happened on my Azure account?
  phrasing_ops: 2
  slug: corestack-billing-commitment-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Billing Metrics
  name: CoreStack Billing Metric API
  phrasing_intents:
  - id: BillingMetricBatch
    intent: Get a batch of billing metric access
    question: Can I fetch several billing metric access records in one call?
  - id: BillingMetricAccessCreate
    intent: Create billing metric access
    question: How do I grant a user access to a billing metric?
  - id: BillingMetricsAccessDelete
    intent: Delete billing metric access
    question: How do I revoke a user's access to a billing metric?
  - id: BillingMetricsAccessUpdate
    intent: Update billing metric access
    question: Can I change the denied identities on existing billing metric access?
  - id: BillingMetricAccessList
    intent: List billing metric access
    question: Which users have access to a given billing metric?
  - id: BillingMetricsBatch
    intent: Get a batch of billing metrics
    question: Can I fetch several billing metrics by their IDs in one call?
  - id: BillingMetricsCreate
    intent: Create a billing metric
    question: How do I create a new billing metric?
  - id: BillingMetricsDelete
    intent: Delete a billing metric
    question: How do I delete a billing metric?
  phrasing_ops: 10
  slug: corestack-billing-metric-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage BillOps Plans
  name: CoreStack Billing Plan Definitions API
  phrasing_intents:
  - id: batch@@@2
    intent: Fetch billing plan definitions by id
    question: Can I fetch several billing plan definitions at once by their ids?
  - id: create@@@2
    intent: Create a billing plan definition
    question: How do I create a new billing plan definition?
  - id: list
    intent: List billing plan definitions
    question: Which billing plan definitions exist for my user?
  - id: remove
    intent: Delete a billing plan definition
    question: How do I delete a billing plan definition?
  - id: get@@@2
    intent: Get a billing plan definition
    question: What are the details of one billing plan definition?
  - id: get-history
    intent: Get a billing plan definition's history
    question: What changes have been made to a billing plan definition?
  - id: set-state
    intent: Activate or deactivate a billing plan
    question: How do I activate or deactivate a billing plan?
  phrasing_ops: 7
  slug: corestack-billingplandefinitions-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage BillOps Plan Versions
  name: CoreStack Billing Plan Definition Versions API
  phrasing_intents:
  - id: batch@@@3
    intent: Fetch several billing plan versions
    question: Can I fetch multiple billing plan versions by their ids in one call?
  - id: create@@@3
    intent: Create a new version of a billing plan
    question: How do I add a new version to an existing billing plan?
  - id: parse-import
    intent: Parse a raw JSON string for a billing plan version
    question: How do I validate a raw JSON string before importing it as a billing plan version?
  - id: get@@@3
    intent: Get a billing plan version
    question: What are the details of one billing plan version?
  - id: make-head
    intent: Make a billing plan version the head version
    question: How do I set a billing plan version as the head version?
  - id: make-release
    intent: Make a billing plan version the release version
    question: How do I mark a billing plan version as the release version?
  phrasing_ops: 6
  slug: corestack-billingplandefinitionversions-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Budget V2 Management
  name: CoreStack Budget V2 Management API
  phrasing_intents:
  - id: BudgetCreate
    intent: Create a cost budget
    question: How do I create a monthly AWS cost budget?
  - id: BudgetAlertExceedsData
    intent: Count budgets that have exceeded
    question: How many budgets have breached their limits?
  - id: BudgetSummary
    intent: Count budget summaries
    question: How many budget summaries exist across my tenants?
  - id: ListBudget
    intent: List budgets
    question: Which budgets are active or expired?
  - id: ListBudgetConstraints
    intent: List budget filter values
    question: What regions or resource groups can I budget against?
  - id: BudgetHistoryPeriods
    intent: List budget history periods
    question: What time periods are available for budget history?
  - id: DeleteBudget
    intent: Delete a budget
    question: How do I delete a budget I no longer need?
  - id: BudgetUpdate
    intent: Update a budget
    question: Can I change the amount or frequency of an existing budget?
  phrasing_ops: 12
  slug: corestack-budget-v2-management-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Corestack compliance Rest API
  name: CoreStack Compliance API
  phrasing_intents:
  - id: ComplianceMappingSummary
    intent: Get the compliance assessment summary for a job
    question: What is the compliance posture summary for a given assessment job?
  - id: SecurityDashboardByCompliance
    intent: Get the compliance security dashboard summary
    question: What does the compliance security dashboard show for my tenant?
  - id: ComplianceControlHealth
    intent: Get compliance control health by category
    question: How healthy are my compliance controls across categories?
  - id: ComplianceRiskByCloudAccounts
    intent: Get compliance risks by cloud account
    question: Which cloud accounts have the most compliance risks?
  - id: ComplianceAssessmentPostureSummaryList
    intent: Get the compliance posture summary for all tenants
    question: What is the overall compliance posture summary across all my tenants?
  - id: AssessmentHistoryList
    intent: List compliance assessment history for a tenant
    question: What compliance assessments have been run for a tenant?
  - id: PolicyJobExecutionStatus
    intent: Get the execution status of a compliance assessment job
    question: Did a specific compliance assessment job for a policy pass or fail?
  - id: ComplianceMapping
    intent: List compliance control mappings for an assessment job
    question: Which compliance controls were mapped for a given assessment job?
  phrasing_ops: 47
  slug: corestack-compliance-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Copilot Governance Metrics
  name: CoreStack Copilot Governance API
  phrasing_intents:
  - id: GetCopilotOrgMetrics
    intent: Get Copilot organization metrics
    question: What does Copilot use look like across our organization?
  - id: GetCopilotUserMetrics
    intent: Get Copilot user metrics
    question: How much has a particular user's Copilot usage changed over time?
  phrasing_ops: 2
  slug: corestack-copilot-governance-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Cost Anomaly Detection
  name: CoreStack Cost Anomaly API
  phrasing_intents:
  - id: CostAnomalySummary
    intent: Summarize daily billing cost anomalies
    question: Which days did my cloud spend spike above the anomaly threshold?
  - id: CostAnomalyResources
    intent: List resources behind billing cost anomalies
    question: Which resources caused the billing cost anomalies?
  - id: RejectAnomaly
    intent: Reject a billing cost anomaly
    question: How do I mark a billing cost anomaly as a false alarm?
  - id: TriggerCostAnomalyDetectionForDimension
    intent: Trigger anomaly detection for a dimension
    question: Can I kick off cost anomaly detection for a dimension?
  - id: RejectAnomalyDimensionGroupingRule
    intent: Reject an anomaly for a grouping rule
    question: How do I reject a billing cost anomaly detected at the grouping rule level?
  - id: GetGroupingRuleCostAnomalies
    intent: List cost anomalies per grouping rule
    question: Which grouping rules have daily cost anomalies?
  phrasing_ops: 6
  slug: corestack-cost-anomaly-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Cost Pillar
  name: CoreStack Cost API
  phrasing_intents:
  - id: CostSavingListRecommendation
    intent: List cost-saving recommendations for a cloud account
    question: Which cost-saving recommendations exist for one cloud account?
  - id: CostSavingViewRecommendation
    intent: View a cost-saving recommendation
    question: What does a specific cost-saving recommendation suggest?
  - id: ListCostSavingRecommendations
    intent: List cost-saving recommendations across all tenants
    question: What cost-saving recommendations have been made across my tenants?
  - id: CostSavingListRecommendationTenant
    intent: List cost-saving recommendations by tenant
    question: Which cost-saving recommendations apply to a particular tenant?
  - id: ResolveCostSavingsRecommendation
    intent: Resolve a cost-saving recommendation
    question: How do I mark a cost-saving recommendation as resolved?
  - id: LicenseBenefitHubDiscounts
    intent: List license benefit hub discounts
    question: Which license benefit hub discounts are available?
  - id: LicenseBenefitSavingSummary
    intent: Summarize license benefit cost savings
    question: How much have I saved with license benefits?
  - id: TenantDetails
    intent: Get a tenant's cost optimization details
    question: What does cost optimization look like for my tenant?
  phrasing_ops: 36
  slug: corestack-cost-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Currency Exchange Configuration
  name: CoreStack Currency Exchange Configuration API
  phrasing_intents:
  - id: BatchCurrencyExchangeConfiguration
    intent: Apply currency exchange configurations in bulk
    question: How do I apply several currency exchange configurations at once?
  - id: CreateCurrencyExchangeConfiguration
    intent: Create a currency exchange configuration
    question: How do I set up a new exchange rate for a currency?
  - id: DeleteCurrencyExchangeConfiguration
    intent: Delete a currency exchange configuration
    question: How do I remove a currency exchange configuration?
  - id: GetCurrencyExchangeConfiguration
    intent: Get a currency exchange configuration
    question: What conversion type and settings does one currency exchange configuration have?
  - id: UpdateCurrencyExchangeConfiguration
    intent: Update a currency exchange configuration
    question: How do I change the exchange rate settings for an existing currency?
  - id: ListCurrencyExchangeConfiguration
    intent: List currency exchange configurations
    question: Which currencies have exchange configurations set up?
  phrasing_ops: 6
  slug: corestack-currencyexchangeconfiguration-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Custom Metric Configuration
  name: CoreStack Custom Metric Configuration API
  phrasing_intents:
  - id: CustomMetricConfigurationCreate
    intent: Create a custom metric configuration
    question: How do I create a custom metric configuration for a cloud account?
  - id: CustomMetricConfigurationBatch
    intent: List custom metric configurations in batches
    question: Can I fetch custom metric configurations in batches by ID?
  - id: CustomMetricConfigurationDelete
    intent: Delete a custom metric configuration
    question: How do I remove a custom metric configuration from a cloud account?
  - id: CustomMetricConfigurationUpdate
    intent: Update a custom metric configuration
    question: How do I change the threshold on a custom metric I already created?
  - id: CustomMetricConfigurationList
    intent: List custom metric configurations
    question: What custom metric configurations are defined for my cloud account?
  - id: CustomMetricConfigurationSync
    intent: Sync custom metric configurations
    question: How do I force a manual sync of custom metric configurations?
  phrasing_ops: 6
  slug: corestack-custom-metric-configuration-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Custom Tags
  name: CoreStack Custom Tags API
  phrasing_intents:
  - id: deleteMasterAccountCustomTags
    intent: Clear custom tags from a master account
    question: How do I remove all custom tags from a master account?
  - id: getMasterAccountCustomTags
    intent: List custom tags for a master account
    question: Which custom tags are set on a master account?
  - id: setMasterAccountCustomTags
    intent: Set custom tags for a master account
    question: How do I replace the custom tags on a master account?
  - id: deleteTenantCustomTags
    intent: Clear custom tags from a tenant
    question: How do I remove all custom tags from a tenant?
  - id: getTenantCustomTags
    intent: List custom tags for a tenant
    question: Which custom tags are set on a tenant?
  - id: setTenantCustomTags
    intent: Set custom tags for a tenant
    question: How do I replace the custom tags on a tenant?
  phrasing_ops: 6
  slug: corestack-custom-tags-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Executive Dashboard Versions
  name: CoreStack Dashboard Definition Versions API
  phrasing_intents:
  - id: batch@@@5
    intent: Look up several executive dashboard versions
    question: Can I fetch several executive dashboard versions by their IDs in one call?
  - id: create@@@5
    intent: Create an executive dashboard version
    question: How do I create a new version of an executive dashboard definition?
  - id: get@@@5
    intent: Get an executive dashboard version
    question: What does a single executive dashboard version contain?
  - id: make-head@@@2
    intent: Make a dashboard version the head version
    question: How do I make a dashboard version the head version?
  - id: make-release@@@2
    intent: Make a dashboard version the release version
    question: How do I make a dashboard version the release version?
  - id: parse-import@@@2
    intent: Validate an executive dashboard version
    question: Can I check an executive dashboard version for validity before saving it?
  phrasing_ops: 6
  slug: corestack-dashboard-definition-versions-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Executive Dashboards
  name: CoreStack Dashboard Definitions API
  phrasing_intents:
  - id: get-active
    intent: Get the active executive dashboard
    question: Which executive dashboard is currently active?
  - id: set-active
    intent: Set the active executive dashboard
    question: How do I make a different executive dashboard the active one?
  - id: get-all
    intent: List executive dashboard definitions
    question: Which executive dashboard definitions exist?
  - id: batch@@@4
    intent: Fetch several executive dashboard definitions
    question: How do I fetch multiple executive dashboard definitions at once?
  - id: create@@@4
    intent: Create an executive dashboard definition
    question: How do I create a new executive dashboard definition?
  - id: remove@@@2
    intent: Delete an executive dashboard definition
    question: How do I delete an executive dashboard definition?
  - id: get@@@4
    intent: Get an executive dashboard definition
    question: How do I view one executive dashboard definition?
  - id: removeAcl
    intent: Reset an executive dashboard's access control list
    question: How do I clear all access control entries from an executive dashboard?
  phrasing_ops: 17
  slug: corestack-dashboard-definitions-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage saved views for executive dashboards (deep-linkable)
  name: CoreStack Dashboard Saved Views API
  phrasing_intents:
  - id: create-saved-view
    intent: Create a saved view
    question: How do I save a custom view of my executive dashboard?
  - id: delete-saved-view
    intent: Delete a saved view
    question: How do I remove a saved view?
  - id: get-saved-view
    intent: Get a saved view
    question: How do I look up a saved view by its ID?
  - id: update-saved-view
    intent: Update a saved view
    question: Can I rename or change an existing saved view?
  - id: list-saved-views
    intent: List saved views
    question: Which saved views exist on my executive dashboard?
  phrasing_ops: 5
  slug: corestack-dashboard-saved-views-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Dimensions
  name: CoreStack Dimension API
  phrasing_intents:
  - id: BatchDimension
    intent: Retrieve dimension details by id
    question: Can I fetch several dimensions by their ids in one call?
  - id: CreateDimension
    intent: Create a dimension definition
    question: How do I create a new dimension definition?
  - id: DeleteDimension
    intent: Delete a dimension definition
    question: How do I delete a dimension definition?
  - id: GetDimension
    intent: Get a dimension definition
    question: What type and template does a dimension definition have?
  - id: GetDimensionDefinitionHistory
    intent: Get a dimension definition's history
    question: Who changed a dimension definition and when?
  - id: ListDimensions
    intent: List dimension definitions
    question: Which dimension definitions match a filter?
  - id: SetDimensionState
    intent: Activate or deactivate a dimension definition
    question: How do I deactivate a dimension definition?
  phrasing_ops: 7
  slug: corestack-dimension-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Dimension Versions
  name: CoreStack Dimension Version API
  phrasing_intents:
  - id: BatchDimensionBatchDefinitionVersion
    intent: Batch update dimension versions
    question: Can I update several dimension versions in one call?
  - id: CreateDimensionDefinitionVersion
    intent: Create a dimension definition version
    question: How do I create a new version of a dimension definition?
  - id: GetDimensionDefinitionVersion
    intent: Get a dimension definition version
    question: What are the details of a specific dimension version?
  - id: MakeDimensionDefinitionVersionHead
    intent: Make a dimension version the head
    question: How do I make a dimension version the head version?
  - id: MakeDimensionDefinitionVersionRelease
    intent: Make a dimension version a release
    question: How do I mark a dimension version as a release?
  phrasing_ops: 5
  slug: corestack-dimensionversion-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Freshservice Ticket Integration
  name: CoreStack Freshservice Tickets API
  phrasing_intents:
  - id: ListDepartments
    intent: List Freshservice departments
    question: Which departments can I create tickets in?
  - id: CreateTicket
    intent: Create a Freshservice ticket
    question: How do I open a ticket in Freshservice?
  - id: FreshserviceTicketFilters
    intent: List Freshservice ticket filters
    question: What filters can I use to search Freshservice tickets?
  - id: GetTicket
    intent: Get a Freshservice ticket
    question: How do I view the details of one Freshservice ticket?
  - id: ListTickets
    intent: List Freshservice tickets
    question: How do I search Freshservice tickets?
  phrasing_ops: 5
  slug: corestack-freshservice-tickets-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Policy
  name: CoreStack Guardrails API
  phrasing_intents:
  - id: BatchPoliciesUsingIds
    intent: Fetch policy details by URI or ID
    question: Can I fetch several guardrail policies by their URIs in one call?
  - id: CreatePolicySchedules
    intent: Create a recurring guardrail policy schedule
    question: How do I schedule a guardrail policy to run on a recurring basis?
  - id: DeletePolicySchedules
    intent: Delete a guardrail policy schedule
    question: Can I delete a guardrail schedule I no longer need?
  - id: ViewPolicySchedules
    intent: View a guardrail policy schedule
    question: What recurrence and schedule does a guardrail schedule have?
  - id: ListPolicySchedules
    intent: List guardrail policy schedules
    question: Which guardrail schedules exist in my tenant?
  - id: UpdatePolicySchedules
    intent: Update a guardrail policy schedule
    question: Can I change the recurrence of an existing guardrail schedule?
  - id: CreatePolicy
    intent: Create a guardrail policy
    question: How do I create a guardrail policy that audits or enforces a rule?
  - id: policies-batch
    intent: Fetch details for several guardrail policies
    question: Can I retrieve the details of multiple guardrail policies at once by their URIs?
  phrasing_ops: 30
  slug: corestack-guardrails-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Jira Service Management
  name: CoreStack Jira Service Management API
  phrasing_intents:
  - id: ListJiraFields
    intent: List Jira project fields for an issue type
    question: Which fields are available on Jira service desk issues of a given type?
  phrasing_ops: 1
  slug: corestack-jira-service-management-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Kubernetes Agent
  name: CoreStack Kubernetes Agent API
  phrasing_intents:
  - id: CompletePartPreSignedUrlForForKubernetesAgent
    intent: Complete a multipart upload of the Kubernetes agent file
    question: How do I finish a multipart upload of the Kubernetes agent after uploading each part?
  - id: GenerateKubernetesSecretsManifest
    intent: Generate a Kubernetes secrets manifest
    question: Can I generate a Kubernetes secrets manifest for a cluster account?
  - id: GeneratePreSignedUrlForKubernetesAgent
    intent: Get a presigned URL for the Kubernetes agent
    question: Where does the Kubernetes agent upload its file to the bucket?
  - id: GenerateKubernetesManifest
    intent: Generate a Kubernetes deployment manifest
    question: How do I get a Kubernetes manifest for a cluster account?
  - id: GetJobSyncStatusForKubernetesAgent
    intent: Get the Kubernetes agent sync status
    question: Is the Kubernetes agent job sync up to date?
  - id: UpdateSyncStatusForKubernetesAgent
    intent: Update the Kubernetes agent sync status
    question: Can I mark the Kubernetes agent sync as done?
  - id: GetConfigurationForKubernetesAgent
    intent: Get the Kubernetes agent configuration
    question: What configuration is the Kubernetes agent currently using?
  phrasing_ops: 7
  slug: corestack-kubernetes-agent-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Master Data apis
  name: CoreStack Master Data API
  phrasing_intents:
  - id: ListMasterDataCategories
    intent: List master data categories
    question: Which master data categories exist in CoreStack?
  phrasing_ops: 1
  slug: corestack-master-data-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Master Account Billing
  name: CoreStack MasterAccount Billing API
  phrasing_intents:
  - id: MasterAccountBillingSummary
    intent: Get a master account's billing summary
    question: What is the current billing summary for my master account?
  - id: MasterAccountBillingTransaction
    intent: Record a billing transaction on a master account
    question: How do I record a credit or charge against a master account?
  - id: MasterAccountBillingBalanceValidate
    intent: Validate a master account's billing balance
    question: Is the balance on my master account valid?
  - id: BillingTransactionsBatch
    intent: List billing transaction batches
    question: Which billing transaction batches exist?
  - id: BillingTransactionsList
    intent: List billing transactions
    question: What billing transactions have been recorded?
  phrasing_ops: 5
  slug: corestack-masteraccount-billing-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage NextGen Reports
  name: CoreStack NextGen Reports API
  phrasing_intents:
  - id: CreateReport
    intent: Generate a NextGen report
    question: How do I generate a NextGen report from a configuration?
  - id: GetReport
    intent: Fetch or refresh a NextGen report
    question: How do I download a NextGen report by its ID?
  phrasing_ops: 2
  slug: corestack-nextgen-reports-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage On premises Metrics
  name: CoreStack On premises API
  phrasing_intents:
  - id: OnPremisesUtilizationMetricAggregateTrend
    intent: Get on-prem utilization trends
    question: How has CPU utilization on my on-prem servers trended this week?
  phrasing_ops: 1
  slug: corestack-on-premises-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Operations Pillar
  name: CoreStack Operations API
  phrasing_intents:
  - id: OperationPostureDashboard
    intent: Summarize operation posture for a mobile site
    question: How do I get a posture summary for the mobile site?
  - id: ListOperationOpsPosture
    intent: List operation posture details
    question: What is the posture summary for each operation?
  - id: ListOperationOpsVisibility
    intent: List operation visibility details for a cloud
    question: Which operations are visible on a cloud like AWS for a tenant?
  - id: GetResourceDetails
    intent: Get resource details for a cloud
    question: What resources exist for a cloud service?
  - id: ListActivityOperations
    intent: List operations activity for a resource
    question: What operations happened on a given resource in a tenant?
  - id: AzurePatchManagementReportTrigger
    intent: Trigger an Azure patch management report
    question: How do I generate an Azure patch management report?
  - id: ApplyTemplate
    intent: Apply a monitoring template to cloud accounts
    question: How do I apply an alert template to cloud accounts?
  - id: ListCloudAccountConfigurations
    intent: List alert configurations for cloud accounts
    question: Which cloud accounts have alert configurations?
  phrasing_ops: 18
  slug: corestack-operations-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Dashboard For Utilization
  name: CoreStack Operations Utilization API
  phrasing_intents:
  - id: UtilizationAggregateData
    intent: Get aggregated utilization data for VMs
    question: How much compute utilization did my VMs have over a date range?
  - id: ListOverallStatisticsForUtilization
    intent: Get overall VM utilization statistics
    question: What are the overall utilization statistics for my VMs?
  phrasing_ops: 2
  slug: corestack-operations-utilization-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Dashboard For Utilization Metrics
  name: CoreStack Operations Utilization Metric Dashboard API
  phrasing_intents:
  - id: UtilizationMetricAggregateTrend
    intent: Get utilization trend over a period
    question: How has resource utilization trended over a date range?
  phrasing_ops: 1
  slug: corestack-operations-utilization-metric-dashboard-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Assign Platform related background tasks to service accounts
  name: CoreStack Platform Task API
  phrasing_intents:
  - id: PlatformTaskAssign
    intent: Assign a platform background task to a service account
    question: How do I assign a platform task to a service account?
  - id: PlatformLogs
    intent: Send platform agent logs for a service account
    question: How do I send logs from the platform agent for a service account?
  - id: PlatformTaskCheck
    intent: Check the assigned platform task for a service account
    question: What platform task is assigned to a service account?
  - id: PlatformTaskUpdate
    intent: Update an assigned platform task
    question: How do I update the status of a platform task?
  phrasing_ops: 4
  slug: corestack-platformtask-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Cloud SKU Pricing API
  name: CoreStack Pricing API
  phrasing_intents:
  - id: PostSkuUnitPrice
    intent: Get cloud SKU unit pricing from MongoDB
    question: How much does an AWS EC2 instance cost per hour?
  phrasing_ops: 1
  slug: corestack-pricing-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Pro Active Scanner Configurations
  name: CoreStack Pro Active Scanner Configurations API
  phrasing_intents:
  - id: ListGovernanceScannerMasterRules
    intent: List governance scanner rules for a GitHub account
    question: What governance rules are configured for my GitHub account?
  phrasing_ops: 1
  slug: corestack-pro-active-scanner-configurations-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Product bundles, Product & Role templates
  name: CoreStack Product API
  phrasing_intents:
  - id: ListFeatureRequirements
    intent: List feature requirements
    question: What feature requirements exist in CoreStack?
  - id: ListProductBundles
    intent: List product bundles
    question: Which product bundles are available?
  - id: ListProducts
    intent: List products
    question: What products are available?
  - id: ListRoleTemplates
    intent: List role templates
    question: Which role templates exist?
  phrasing_ops: 4
  slug: corestack-product-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Recommendation summary
  name: CoreStack Recommendation API
  phrasing_intents:
  - id: ResolveDefRecommendations
    intent: Resolve a compliance definition recommendation
    question: How do I resolve a recommendation that came from a compliance definition?
  - id: ResolveActionRecommendationExecute
    intent: Pre-execute a recommendation resolution
    question: Can I pre-execute a recommendation resolution before applying it?
  - id: ListRecommendationsByAccount
    intent: List recommendations for a service account
    question: What recommendations apply to a particular service account?
  - id: ListRecommendationsByCategory
    intent: List recommendations by category
    question: Which recommendations fall under a given category like cost or security?
  - id: ListsRecommendations
    intent: Get a single recommendation
    question: What does a specific recommendation say and what is its status?
  - id: ResolveRecommendation
    intent: Resolve a recommendation
    question: How do I resolve a recommendation with a specific action?
  - id: ResolveRecommendationExecute
    intent: Pre-execute a recommendation resolution
    question: Can I preview a recommendation resolution before applying it?
  - id: ListRecommendationsByCloudAccount
    intent: List recommendations by cloud account
    question: Which recommendations apply to a specific cloud account?
  phrasing_ops: 19
  slug: corestack-recommendation-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Recommendations
  name: CoreStack Recommendation V2 Dashboard API
  phrasing_intents:
  - id: BatchV2Recommendations
    intent: Get savings details for several recommendations
    question: How much money would I save if I acted on a batch of recommendations?
  - id: ListV2Recommendations
    intent: List recommendations matching filters
    question: Which recommendations match my filters?
  - id: ManageRecommendations
    intent: Approve, reject or take action on recommendations
    question: How do I approve a recommendation for a workflow?
  - id: RecommendationStatistics
    intent: Get savings statistics for recommendations
    question: What are the total savings from recommendations over a date range?
  phrasing_ops: 4
  slug: corestack-recommendation-v2-dashboard-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Reports Pillar
  name: CoreStack Reports API
  phrasing_intents:
  - id: CreateBackupReport
    intent: Run a backup trend analysis report
    question: How do I see backup trends across my cloud accounts?
  - id: PatchComplianceReports
    intent: Run a patch compliance report
    question: How compliant are my cloud accounts with patching?
  - id: RecoveryServiceReports
    intent: Get a recovery service trend report
    question: What does the recovery service trend report look like for a cloud account?
  - id: getSecureScores
    intent: Get Secure Score for a tenant
    question: What is my tenant's Secure Score?
  - id: PinReport
    intent: Pin a report
    question: How do I pin a report so it stays at the top?
  - id: GetPinnedReports
    intent: List pinned reports
    question: Which reports are currently pinned?
  - id: UnpinReport
    intent: Unpin a report
    question: How do I unpin a report I no longer need?
  - id: CreateReportsUserView
    intent: Create a saved view of a report
    question: How do I save a custom view of a report?
  phrasing_ops: 11
  slug: corestack-reports-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Analyze Request Audit
  name: CoreStack Request Audit API
  phrasing_intents:
  - id: RequestAuditBatch
    intent: Get request audit entries for IDs
    question: How do I fetch the audit entries for a batch of request audit IDs?
  - id: RequestAuditFlushCache
    intent: Clear the request audit cache
    question: How do I clear the request audit caching layer?
  - id: RequestAuditDescribe
    intent: List endpoints active in an executor
    question: Which endpoints are currently active in a given executor?
  - id: RequestAuditList
    intent: Filter request audit background jobs
    question: How do I filter request audit background jobs?
  - id: RequestAuditProfileDownload
    intent: Download a request audit profile
    question: How do I download the profiler results for a request audit?
  - id: RequestAuditProfileAutoTrigger
    intent: Configure auto-triggering of request audit profiling
    question: How do I auto-trigger request audit profiling after a number of activations?
  - id: RequestAuditProfile
    intent: Request profiling of an endpoint or path
    question: How do I start profiling a specific endpoint or resource path?
  - id: RequestAuditProfileDescribe
    intent: List endpoints currently being profiled
    question: Which endpoints are currently being profiled in an executor?
  phrasing_ops: 9
  slug: corestack-request-audit-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Resource Pillar
  name: CoreStack Resource API
  phrasing_intents:
  - id: FilterCloudAccount
    intent: List cloud account inventory for a service
    question: Which cloud accounts are in my inventory for a given service?
  - id: GetInventoryCount
    intent: Count inventory resources by category
    question: How many resources are in each category of my inventory?
  - id: ListInventoryFilters
    intent: List filters available for a cloud account
    question: What filters can I apply when listing resources for a cloud account?
  - id: GetResourceList
    intent: List resources in a cloud account
    question: What resources exist in a specific cloud account and region?
  - id: GetInventoryDetails
    intent: Get inventory details for a cloud account
    question: What resources are in my inventory for a cloud account?
  - id: ListConfigRules
    intent: List resource lock config rules
    question: Which resource lock rules are configured for my tenant?
  - id: DeleteLockConfigRule
    intent: Delete a resource lock config rule
    question: How do I remove a resource lock rule?
  - id: createLockConfigRule
    intent: Create a resource lock config rule
    question: How do I lock certain cloud resources for my tenants?
  phrasing_ops: 33
  slug: corestack-resource-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Savings plans purchased and utilization
  name: CoreStack Savings Plans API
  phrasing_intents:
  - id: ListSavingsPlanRecommendations
    intent: Get savings plan purchase recommendations
    question: Which savings plans should I buy to reduce my cloud spend?
  - id: ListSavingsPlanDetails
    intent: List purchased savings plan details
    question: What savings plans have I already purchased?
  - id: GetSavingsPlanUtilization
    intent: Get savings plan utilization time-series
    question: How much of my savings plan have I used over time?
  phrasing_ops: 3
  slug: corestack-savings-plans-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Schedule Recommendation
  name: CoreStack Schedule Recommendations API
  phrasing_intents:
  - id: ScheduleRecommendationsFilters
    intent: Filter schedule recommendations
    question: Which tenants and services can I filter schedule recommendations by?
  - id: ScheduleRecommendationsListResourceSchedule
    intent: List resource schedule recommendations
    question: What schedule recommendations exist for a given resource?
  - id: ScheduleRecommendationsListSchedules
    intent: List recommendation schedules for services
    question: Which recommendation schedules exist for my cloud services?
  - id: ScheduleRecommendationsOverview
    intent: Get a schedule recommendation overview
    question: What does a schedule recommendation look like for a resource?
  - id: ScheduleRecommendationsPostpone
    intent: Postpone a schedule recommendation
    question: How do I delay a schedule recommendation for a number of days?
  - id: ScheduleRecommendationsReactivate
    intent: Reactivate a schedule recommendation
    question: Can I bring back a schedule recommendation I previously postponed?
  - id: ScheduleRecommendationsReject
    intent: Reject a schedule recommendation
    question: How do I decline a schedule recommendation?
  - id: ScheduleRecommendationsRemediate
    intent: Remediate a schedule recommendation
    question: How do I fix a schedule recommendation by scheduling a resource?
  phrasing_ops: 13
  slug: corestack-schedule-recommendations-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Schedules
  name: CoreStack Schedules API
  phrasing_intents:
  - id: SchedulesBatch
    intent: Fetch several schedules by ID
    question: Can I fetch a batch of schedules by their IDs in one call?
  - id: CreateSchedule
    intent: Create a scheduled job
    question: How do I schedule a recurring job on a resource?
  - id: ScheduleDelete
    intent: Delete a schedule
    question: How do I remove a schedule I no longer need?
  - id: ScheduleGet
    intent: Get a schedule
    question: What recurrence and next run does a schedule have?
  - id: ScheduleUpdate
    intent: Update a schedule
    question: Can I change the recurrence of a schedule I already created?
  - id: SetNextExecutionSchedule
    intent: Set when a schedule runs next
    question: Can I force a schedule to run immediately instead of waiting for its next run?
  - id: SkipNextExecutionSchedule
    intent: Skip a schedule's next run
    question: Can I skip the next run of a schedule without deleting it?
  - id: ScheduleList
    intent: List schedules by category
    question: Which schedules belong to a specific category?
  phrasing_ops: 8
  slug: corestack-schedules-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Security Pillar
  name: CoreStack Security API
  phrasing_intents:
  - id: ThreatByAccounts
    intent: Get security threats by cloud account
    question: Which cloud accounts have the most security threats?
  - id: ThreatByRegion
    intent: Get security threats by region
    question: What is the threat level in each region?
  - id: ThreatByResourceCategory
    intent: Get security threats by resource category
    question: Which resource categories are most threatened?
  - id: ThreatByTrend
    intent: Get threat trend by severity
    question: How has the threat severity trended over time?
  - id: violationsByCloudAccount
    intent: Get config violations by cloud account
    question: Which cloud accounts have the most configuration violations?
  - id: violationsByRegion
    intent: Get config violations by region
    question: What configuration violations exist in each region?
  - id: violationsByResourceCategory
    intent: Get config violations by resource category
    question: Which resource categories have the most config violations?
  - id: violationsTrend
    intent: Get config violation trend by severity
    question: How have config violations changed in severity over time?
  phrasing_ops: 36
  slug: corestack-security-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Self Service Pillar
  name: CoreStack Self Service API
  phrasing_intents:
  - id: CustomerDashboard
    intent: Open the self-service customer dashboard
    question: How do I see the self-service dashboard for my tenant?
  - id: OrderHistory
    intent: View self-service order history
    question: Where can I see the orders I placed through self service?
  - id: ResourceCatalogCreate
    intent: Create a resource catalog
    question: How do I create a resource catalog for a cloud account?
  - id: ResourceCatalogList
    intent: List resource catalogs
    question: Which resource catalogs exist for my tenant?
  - id: ResourceCatalogDelete
    intent: Delete a resource catalog
    question: How do I delete a resource catalog?
  - id: ResourceCatalogModify
    intent: Update a resource catalog
    question: How do I change the service levels on an existing resource catalog?
  - id: WorkSpace
    intent: List workspaces
    question: What workspaces exist for my tenant?
  - id: ServiceCatalogDelete
    intent: Delete a service catalog
    question: How do I delete a service catalog?
  phrasing_ops: 12
  slug: corestack-self-service-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Service Accounts
  name: CoreStack Service Account Governance API
  phrasing_intents:
  - id: BatchServiceAccount
    intent: Look up several service accounts at once
    question: Can I fetch details for a batch of service accounts by their IDs?
  - id: CreateServiceAccount
    intent: Create a service account
    question: How do I create a new service account for a tenant?
  - id: DeleteServiceAccount
    intent: Delete a service account
    question: How do I delete a service account?
  - id: GetServiceAccount
    intent: Get a service account's details
    question: What are the current details of a service account?
  - id: UpdateServiceAccount
    intent: Update a service account's details
    question: How do I change the status or currency of an existing service account?
  - id: FetchServiceAccountCloudTags
    intent: Get a service account's cloud tags
    question: Which cloud tags are attached to a service account?
  - id: ListAvailableCompartments
    intent: List OCI compartments for a service account
    question: Which OCI compartments can I use for a service account?
  - id: PerformServiceAccountCredentialsValidation
    intent: Validate a service account's credentials
    question: Are the credentials on a service account still valid?
  phrasing_ops: 17
  slug: corestack-service-account-governance-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Service Account Resources
  name: CoreStack Service Account Resources API
  phrasing_intents:
  - id: ThreatValidationForGCP
    intent: Validate a GCP service account for threats
    question: Is this Google Cloud service account under a security threat?
  - id: ThreatValidationForOCI
    intent: Validate an OCI service account for threats
    question: Is this Oracle Cloud service account under a security threat?
  - id: VulnerabilityValidationForGCP
    intent: Validate a GCP service account for vulnerabilities
    question: Is this Google Cloud service account vulnerable?
  - id: VulnerabilityValidationForOCI
    intent: Validate an OCI service account for vulnerabilities
    question: Is this Oracle Cloud service account vulnerable?
  - id: ListAvailableAwsBuckets
    intent: List AWS S3 buckets for a service account
    question: Which AWS S3 buckets are available to a cloud account?
  - id: ListAvailableAwsCloudWatchLogGroupsByRegion
    intent: List CloudWatch log groups in a region for a service account
    question: Which CloudWatch log groups exist in a region of a cloud account?
  - id: ListAvailableAwsTrailsByRegion
    intent: List CloudTrail trails in a region for a service account
    question: Which CloudTrail trails exist in a region of a cloud account?
  - id: ListAvailableAzureActionGroups
    intent: List Azure action groups for a service account
    question: Which Azure action groups are available to a cloud account?
  phrasing_ops: 16
  slug: corestack-service-account-resources-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: ServiceNow Integrations
  name: CoreStack ServiceNow Integrations API
  phrasing_intents:
  - id: create@@@6
    intent: Create ServiceNow CMDB sync config
    question: How do I sync my cloud services into ServiceNow CMDB?
  - id: remove@@@3
    intent: Delete ServiceNow CMDB sync config
    question: How do I stop my cloud services from syncing into ServiceNow CMDB?
  - id: list@@@2
    intent: List ServiceNow CMDB sync configurations
    question: Which cloud services are currently synced into ServiceNow for my tenant?
  - id: viewCMDBCIClassAttributes
    intent: List attributes of a CMDB CI class
    question: What fields does a particular CMDB configuration item class have?
  - id: viewCMDBCIClasses
    intent: List CMDB configuration item classes
    question: Which configuration item classes exist in my ServiceNow CMDB?
  - id: viewInventorySchema
    intent: List inventory attributes for a resource type
    question: What inventory attributes does a given cloud resource type have?
  - id: update@@@2
    intent: Update a ServiceNow CMDB sync configuration
    question: How do I change the sync configuration for a cloud service already synced into ServiceNow?
  - id: view
    intent: View a ServiceNow CMDB sync configuration
    question: What cloud services are currently synced into ServiceNow for an account?
  phrasing_ops: 17
  slug: corestack-servicenow-integrations-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Stacks Marketplace Products
  name: CoreStack Stacks Marketplace Product API
  phrasing_intents:
  - id: BatchProduct
    intent: Batch Stacks Marketplace products
    question: Can I update several marketplace products in one request?
  - id: CreateProduct
    intent: Create a Stacks Marketplace product
    question: How do I add a new product to the Stacks Marketplace?
  - id: DeleteProduct
    intent: Delete a Stacks Marketplace product
    question: How do I remove a product from the Stacks Marketplace?
  - id: GetProduct
    intent: Get a Stacks Marketplace product
    question: What are the details of a specific marketplace product?
  - id: UpdateProduct
    intent: Update a Stacks Marketplace product
    question: How do I change the plans on an existing marketplace product?
  - id: ListProduct
    intent: List Stacks Marketplace products
    question: Which products are listed in the Stacks Marketplace?
  phrasing_ops: 6
  slug: corestack-stacksmarketplaceproduct-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Stacks Marketplace Stack Definitions
  name: CoreStack Stacks Marketplace Stack Definition API
  phrasing_intents:
  - id: BatchStackDefinition
    intent: Batch update stack definitions
    question: Can I update several stack definitions in one request?
  - id: CreateStackDefinition
    intent: Create a stack definition
    question: How do I create a new stack definition for the marketplace?
  - id: GetStackDefinition
    intent: Get a stack definition
    question: What are the details of one stack definition?
  - id: GetStackDefinitionHistory
    intent: Get a stack definition's history
    question: Who changed a stack definition and when?
  - id: SetStackDefinitionState
    intent: Archive or approve a stack definition
    question: How do I archive a stack definition?
  - id: ListStackDefinition
    intent: List stack definitions
    question: Which stack definitions are in the marketplace?
  phrasing_ops: 6
  slug: corestack-stacksmarketplacestackdefinition-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Stacks Marketplace Stack Definition Versions
  name: CoreStack Stacks Marketplace Stack Definition Version API
  phrasing_intents:
  - id: BatchStackDefinitionVersion
    intent: Batch update stack definition versions
    question: Can I update several stack definition versions in one request?
  - id: CreateStackDefinitionVersion
    intent: Create a stack definition version
    question: How do I add a new version of a stack definition?
  - id: GetStackDefinitionVersion
    intent: Get a stack definition version
    question: What does a particular stack definition version contain?
  - id: InitiateStackVersionDeploymentCostEstimation
    intent: Estimate the cost of deploying a stack version
    question: How much would it cost to deploy a stack version to a service account?
  - id: GetStackVersionDeploymentCostEstimation
    intent: Check a stack version cost estimation job
    question: Has the cost estimation for my stack deployment finished?
  - id: MakeStackDefinitionVersionHead
    intent: Make a stack version the head version
    question: How do I make a stack version the head version?
  - id: MakeStackDefinitionVersionRelease
    intent: Make a stack version a release
    question: How do I mark a stack version as a release?
  - id: GetStackPublishingHistory
    intent: Get a stack version's publishing history
    question: Which master accounts has a stack version been published to?
  phrasing_ops: 11
  slug: corestack-stacksmarketplacestackdefinitionversion-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Stacks Marketplace Stack Deployments
  name: CoreStack Stacks Marketplace Stack Deployment API
  phrasing_intents:
  - id: BatchStackDeployment
    intent: Deploy several stack marketplace stacks at once
    question: How do I deploy multiple stacks from the marketplace in one request?
  - id: CreateStackDeployment
    intent: Deploy a stack marketplace stack
    question: How do I deploy a stack from the marketplace?
  - id: BatchStackDeploymentHistory
    intent: Get history for several stack deployments
    question: Can I fetch the history of several stack marketplace deployments at once?
  - id: GetStackDeployment
    intent: Get a stack marketplace deployment
    question: How do I look up one stack marketplace deployment?
  - id: ExecuteStackDeployment
    intent: Execute a stack marketplace deployment
    question: How do I run a stack marketplace deployment?
  - id: GetStackDeploymentHistory
    intent: Get the history of a stack deployment
    question: How do I see the execution history of a stack marketplace deployment?
  - id: ListStackDeployment
    intent: List stack marketplace deployments
    question: Which stacks have been deployed from the marketplace?
  phrasing_ops: 7
  slug: corestack-stacksmarketplacestackdeployment-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Summary Dashboard APIs
  name: CoreStack Summary Dashboard API
  phrasing_intents:
  - id: CloudWiseUsage
    intent: Get cloud cost usage and top resources
    question: How much are my cloud service accounts costing me this month?
  phrasing_ops: 1
  slug: corestack-summarydashboard-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Tagging Governance
  name: CoreStack Tagging Governance Definitions API
  phrasing_intents:
  - id: get-all@@@2
    intent: List all tag baseline definitions
    question: Which tag baseline definitions exist in my account?
  - id: batch@@@6
    intent: Fetch several tag baseline definitions
    question: Can I fetch multiple tag baseline definitions in one call?
  - id: create@@@7
    intent: Create a tag baseline definition
    question: How do I create a tag baseline definition for tagging governance?
  - id: remove@@@4
    intent: Delete a tag baseline definition
    question: Can I delete a tag baseline definition and all its versions?
  - id: get@@@6
    intent: Get one tag baseline definition
    question: What is the scope and state of a specific tag baseline?
  - id: get-history@@@3
    intent: List versions of a tag baseline
    question: Which versions exist for a tag baseline definition?
  - id: set-state@@@2
    intent: Activate or deactivate a tag baseline
    question: How do I make a tag baseline active so it's used in posture generation?
  - id: AvailableTagsBatch
    intent: List tag values for tag keys
    question: What values exist for a set of tag keys?
  phrasing_ops: 11
  slug: corestack-tagginggovernancedefinitions-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Tagging Governance Versions
  name: CoreStack Tagging Governance Definition Versions API
  phrasing_intents:
  - id: batch@@@7
    intent: Look up several tag baseline versions
    question: Can I fetch several tag baseline versions by id in one call?
  - id: create@@@8
    intent: Create a tag baseline definition version
    question: How do I create a new version of a tag baseline definition?
  - id: get@@@7
    intent: Get a tag baseline definition version
    question: What details are stored on one tag baseline version?
  - id: make-head@@@3
    intent: Mark a tag baseline version as head
    question: How do I set a tag baseline version as the head version?
  - id: make-release@@@3
    intent: Mark a tag baseline version as release
    question: How do I mark a tag baseline version as the release version?
  - id: parse-import@@@3
    intent: Parse a raw JSON string for a tag baseline version
    question: Can I validate a raw JSON string before importing a tag baseline version?
  phrasing_ops: 6
  slug: corestack-tagginggovernancedefinitionversions-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Tagging Governance Postures
  name: CoreStack Tagging Governance Postures API
  phrasing_intents:
  - id: SnapshotBatch
    intent: Get several tag posture snapshots at once
    question: Can I fetch multiple tag posture snapshots by their IDs in one call?
  - id: SnapshotCreate
    intent: Create a new tag posture snapshot
    question: How do I generate a tag posture snapshot from my current baselines?
  - id: ResourceBatch
    intent: Get tag posture details for several resources
    question: Can I pull tag posture details for a list of resources in one call?
  - id: ResourceGet
    intent: Get tag posture for one resource
    question: How do I see the tag posture of a single resource in a snapshot?
  - id: ResourceSummary
    intent: Summarize tag posture for resources
    question: How do I get a summary of tag posture across all resources in a snapshot?
  - id: CloudAccountSummaryBatch
    intent: Get tag posture summaries for several cloud accounts
    question: Can I pull tag posture summaries for a list of cloud accounts at once?
  - id: CloudAccountSummaryList
    intent: List tag posture summaries for cloud accounts
    question: How do I list tag posture summaries for every cloud account in a snapshot?
  - id: ResourceSummaryBatch
    intent: Get tag posture summaries for several resources
    question: Can I pull tag posture summaries for a list of resources at once?
  phrasing_ops: 12
  slug: corestack-tagginggovernancepostures-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Corestack UserPreferences Rest API
  name: CoreStack User Preference API
  phrasing_intents:
  - id: listSubKeys
    intent: List subkeys of a user's preferences
    question: Which subkeys are defined under a user preference path?
  - id: delete
    intent: Delete a user preference
    question: How do I delete a user's preference?
  - id: get@@@8
    intent: Get a user preference
    question: What value does a user have for a preference?
  - id: listValues
    intent: List a user's preferences
    question: What preferences does a user have?
  - id: set
    intent: Create or update a user preference
    question: How do I save a user's preference value?
  - id: markAsUsed
    intent: Mark a user preference as used
    question: How do I record that a user preference was used?
  phrasing_ops: 6
  slug: corestack-userpreference-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Assessments
  name: CoreStack Waf Assessment Definitions API
  phrasing_intents:
  - id: batch@@@8
    intent: Fetch several assessment definitions
    question: Can I fetch a batch of well-architected framework assessment definitions by id?
  - id: create@@@9
    intent: Create a new assessment definition
    question: How do I create a new assessment definition for the well-architected framework?
  - id: remove@@@5
    intent: Delete an assessment definition
    question: Can I delete an assessment definition and all its versions?
  - id: get@@@9
    intent: Get an assessment definition
    question: What versions are stored for a given assessment definition?
  - id: get-history@@@4
    intent: List an assessment definition's versions
    question: Which versions exist for an assessment definition?
  - id: set-state@@@3
    intent: Activate or deactivate an assessment definition
    question: How do I make an assessment definition active so it's used in resource selection?
  - id: list@@@3
    intent: List assessment definitions
    question: Which assessment definitions can I view?
  phrasing_ops: 7
  slug: corestack-wafassessmentdefinitions-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Assessment Versions
  name: CoreStack Waf Assessment Definition Versions API
  phrasing_intents:
  - id: batch@@@9
    intent: Fetch several assessment version records
    question: How do I fetch a batch of Well-Architected Framework assessment versions by id?
  - id: create@@@10
    intent: Create a new assessment version
    question: How do I create a new version of a Well-Architected Framework assessment definition?
  - id: get@@@10
    intent: Get an assessment version
    question: How do I look up one Well-Architected Framework assessment version by id?
  - id: make-head@@@4
    intent: Mark an assessment version as the head version
    question: How do I mark a draft assessment version as the head version?
  - id: make-release@@@4
    intent: Mark an assessment version as the release version
    question: How do I mark an assessment version as the release version?
  - id: set-state@@@4
    intent: Approve or reject an assessment version
    question: How do I approve a draft assessment version?
  - id: parse-import@@@4
    intent: Parse an assessment version for import
    question: How do I validate a raw JSON string before importing an assessment version?
  phrasing_ops: 7
  slug: corestack-wafassessmentdefinitionversions-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Assessment Runs
  name: CoreStack Waf Assessment Runs API
  phrasing_intents:
  - id: history-batch
    intent: Get a batch of assessment run history details
    question: Can I fetch several assessment run history records in one call?
  - id: violations-list
    intent: List resources that violated a policy
    question: Which resources failed a given policy job in an assessment run?
  - id: history-list
    intent: Get assessment run history IDs for filters
    question: How do I get the history IDs for assessment runs matching a filter?
  - id: question-batch
    intent: Get a batch of assessment run question details
    question: Can I fetch several assessment run questions in one request?
  - id: question-list
    intent: Get question IDs for assessment run history records
    question: Which question IDs belong to a given set of assessment run histories?
  - id: batch@@@10
    intent: Get several assessment run records at once
    question: Can I fetch a batch of WAF assessment run details by ID in one request?
  - id: create@@@11
    intent: Start an assessment run
    question: How do I kick off a new assessment run for an assessment definition?
  - id: get@@@11
    intent: Fetch an assessment run's details
    question: What are the details of a specific assessment run?
  phrasing_ops: 17
  slug: corestack-wafassessmentruns-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Corestack Well Architecture Framework Rest API
  name: CoreStack Well Architected Framework API
  phrasing_intents:
  - id: best-practice-delete
    intent: Delete a well-architected best practice
    question: How do I remove a best practice from a Well-Architected Framework pillar?
  - id: framework-sync
    intent: Sync a Well-Architected Framework from AWS
    question: How do I sync my Well-Architected Framework with AWS?
  - id: pillar-delete
    intent: Delete a Well-Architected Framework pillar
    question: How do I delete a pillar from a Well-Architected Framework?
  - id: question-delete
    intent: Delete a Well-Architected Framework question
    question: Can I delete a question from a Well-Architected Framework pillar?
  - id: best-practice-batch
    intent: Get a batch of Well-Architected Framework best practices
    question: How do I fetch several best practices for a Well-Architected Framework at once?
  - id: best-practice-create
    intent: Add best practices to a framework question
    question: How do I add best practices to a Well-Architected Framework question?
  - id: best-practice-update
    intent: Update a Well-Architected best practice
    question: Can I change the recommendation statement on a best practice?
  - id: framework-batch
    intent: Get a batch of Well-Architected Frameworks
    question: How do I fetch several Well-Architected Frameworks at once?
  phrasing_ops: 17
  slug: corestack-wellarchitectedframework-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Workloads
  name: CoreStack Workload Definitions API
  phrasing_intents:
  - id: batch@@@11
    intent: Fetch several workload definitions at once
    question: How do I load a batch of workload definitions by id?
  - id: create@@@12
    intent: Create a new workload definition
    question: How do I create a new workload definition?
  - id: remove@@@6
    intent: Delete a workload definition and its versions
    question: How do I delete a workload definition and all its versions?
  - id: get@@@12
    intent: Get a workload definition
    question: What is the current state of a workload definition?
  - id: get-history@@@5
    intent: List all versions of a workload definition
    question: What versions exist for a workload definition?
  - id: set-state@@@6
    intent: Activate or deactivate a workload definition
    question: How do I make a workload definition active so it's used in resource selection?
  - id: list@@@5
    intent: Filter workload definitions
    question: Which workload definitions can I see?
  - id: set-state-bulk
    intent: Activate or deactivate many workload definitions at once
    question: Can I activate or deactivate several workload definitions in one call?
  phrasing_ops: 8
  slug: corestack-workloaddefinitions-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Manage Workload Versions
  name: CoreStack Workload Definition Versions API
  phrasing_intents:
  - id: batch@@@12
    intent: Fetch several workload definition versions
    question: How do I fetch a batch of workload definition versions by id?
  - id: create@@@13
    intent: Create a workload definition version
    question: How do I create a new version of a workload definition?
  - id: get@@@13
    intent: Get a workload definition version
    question: How do I read one workload definition version by id?
  - id: make-head@@@5
    intent: Make a workload version the head version
    question: How do I mark a workload version as the head version?
  - id: make-release@@@5
    intent: Make a workload version the release version
    question: How do I mark a workload version as the release version?
  - id: parse-import@@@5
    intent: Parse a raw workload version for import
    question: How do I validate a raw JSON string before importing a workload version?
  phrasing_ops: 6
  slug: corestack-workloaddefinitionversions-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Query Resources for Workloads
  name: CoreStack Workload Query API
  phrasing_intents:
  - id: execute
    intent: Query resources by workload tier
    question: How do I find resource IDs that match a workload tier configuration?
  - id: resource-batch
    intent: Fetch a batch of resources by ID
    question: How do I fetch several resources from the inventory at once by their IDs?
  - id: resource-filters-region
    intent: List region filter values for cloud accounts
    question: Which regions can I filter resources by for my cloud accounts?
  - id: resource-filters-service-resource
    intent: List service resource filter values
    question: What service resource values can I filter resources by?
  phrasing_ops: 4
  slug: corestack-workloadquery-api
- baseURL: https://api.corestack.io/
  baseurl_source: declared
  description: Zoho Incident
  name: CoreStack Zoho Incident API
  phrasing_intents:
  - id: ListZohoServiceDeskSites
    intent: List Zoho ServiceDesk sites
    question: Which Zoho ServiceDesk sites are available for my integration?
  - id: ListZohoServiceDeskUsers
    intent: List Zoho ServiceDesk users
    question: Who are the users in my Zoho ServiceDesk account?
  phrasing_ops: 2
  slug: corestack-zoho-incident-api
- baseURL: https://cloud.corestack.io/mcp
  baseurl_source: declared
  description: AI Agents observability APIs (AgentCore agent discovery and span/trace collection)
  name: CoreStack AI Agents Observability API
  phrasing_intents:
  - id: AIAgentsObservabilityListAttributes
    intent: List span attribute keys and values
    question: Which span attribute keys and values exist for my AI agents over a time range?
  - id: AIAgentsObservabilitySummary
    intent: Summarize AI agent sessions and cost
    question: How many sessions, traces and spans did my AI agents run, and what did they cost?
  - id: AIAgentsObservabilityBatchTraces
    intent: Fetch details for a batch of spans
    question: Can I fetch the full span details for a list of span IDs at once?
  - id: AIAgentsObservabilityListTraces
    intent: List span IDs for an AI agent
    question: Which span IDs were recorded for an AI agent over a time range?
  phrasing_ops: 4
  slug: corestack-ai-agents-observability-api
- baseURL: https://cloud.corestack.io/mcp
  baseurl_source: declared
  description: Manage Locks
  name: CoreStack Lock Configuration API
  phrasing_intents:
  - id: BatchLockConfigurations
    intent: Retrieve lock configurations by id
    question: Can I fetch several lock configurations at once by their ids?
  - id: CreateLockConfiguration
    intent: Create a lock configuration
    question: How do I create a lock configuration for a cloud service?
  - id: DeleteLockConfiguration
    intent: Delete a lock configuration
    question: How do I delete a lock configuration?
  - id: GetLockConfiguration
    intent: Get a lock configuration
    question: What scope and type does a specific lock configuration have?
  - id: UpdateLockConfiguration
    intent: Update a lock configuration
    question: How do I change the scope or type of an existing lock config?
  - id: ListLockConfiguration
    intent: List lock configurations
    question: Which lock configurations exist across my tenants?
  - id: ListLockConfigurationResources
    intent: List resources allowed by a lock config
    question: Which resources can a service account lock?
  - id: ListLockConfigurationTags
    intent: List tag keys for a lock config
    question: Which tag keys can I use in a lock configuration?
  phrasing_ops: 8
  slug: corestack-lock-configuration-api
- baseURL: https://cloud.corestack.io/mcp
  baseurl_source: declared
  description: Manage policies and policy job details
  name: CoreStack Policy V2 API
  phrasing_intents:
  - id: ArchivePolicyJobs
    intent: Archive policy jobs
    question: How do I archive policy jobs I no longer need?
  - id: GetPolicyJob
    intent: Get a policy job's details
    question: What resources did a specific policy job violate?
  - id: ListPolicyJobs
    intent: List policy jobs
    question: Which policy jobs have been run in my tenant?
  - id: UnarchivePolicyJobs
    intent: Restore archived policy jobs
    question: How do I bring back policy jobs I archived?
  - id: V2BatchPolicies
    intent: Retrieve policy details by ID or URI
    question: Can I fetch details for many policies in one request?
  - id: V2CreatePolicy
    intent: Create a custom policy
    question: How do I create a custom policy for AWS Config or Azure Policy?
  - id: V2DeletePolicy
    intent: Delete a policy
    question: How do I delete a policy I no longer use?
  - id: V2GetPolicy
    intent: Get a policy's details
    question: What content and parameters does a specific policy have?
  phrasing_ops: 12
  slug: corestack-policy-v2-api
- baseURL: https://cloud.corestack.io/mcp
  baseurl_source: declared
  description: Roles Management
  name: CoreStack Roles API
  phrasing_intents:
  - id: ListRoles
    intent: List roles in a tenant
    question: Which roles are available in my tenant?
  - id: RoleListByMasterAccount
    intent: List roles for a master account
    question: What roles exist across all tenants under a master account?
  - id: RoleBatch
    intent: Look up roles by ID (legacy v1)
    question: Can I fetch several roles by ID using the older v1 endpoint?
  - id: RolesBatch
    intent: Look up roles by ID (v2)
    question: How do I fetch role details for a list of role IDs?
  - id: CreateRole
    intent: Create a custom role with policies
    question: How do I create a custom role with its own permission policies?
  - id: DeleteRole
    intent: Delete a role
    question: How do I delete a role I no longer need?
  - id: ViewRole
    intent: View a role by ID
    question: What policies and resources does a specific role cover?
  - id: UpdateRole
    intent: Update a role's policies
    question: How do I change the policies on an existing role?
  phrasing_ops: 9
  slug: corestack-roles-api
- baseURL: https://cloud.corestack.io/mcp
  baseurl_source: declared
  description: Manage templates
  name: CoreStack Templates API
  phrasing_intents:
  - id: BatchTemplate
    intent: Fetch full details for several templates
    question: How do I get the full details of many templates in one call?
  - id: V2CreateTemplate
    intent: Create a new automation template
    question: How do I create a new Terraform or CloudFormation template?
  - id: V2DeleteTemplate
    intent: Delete a template
    question: How do I delete a template I no longer need?
  - id: V2GetTemplate
    intent: Get a template's details
    question: How do I see the full details of one template?
  - id: V2UpdateTemplate
    intent: Update an existing template
    question: How do I change an existing template's name or provider?
  - id: V2CommitTemplate
    intent: Commit resolved values back to a git-sourced template
    question: How do I push resolved parameter values back into a git-sourced template's repo?
  - id: V2ExecuteTemplate
    intent: Execute a template against cloud accounts
    question: How do I run a template against my AWS or Azure accounts?
  - id: V2GetTemplateParams
    intent: Get the parameters a template needs to execute
    question: What parameters does a template require to run?
  phrasing_ops: 20
  slug: corestack-templates-api
- baseURL: https://cloud.corestack.io/mcp
  baseurl_source: declared
  description: Tenant Management
  name: CoreStack Tenants API
  phrasing_intents:
  - id: listTenant@@@2
    intent: List tenants (deprecated v1)
    question: How do I list the tenants I have access to under a CoreStack account with the older v1 API?
  - id: createTenant@@@2
    intent: Create a tenant (deprecated v1)
    question: How do I create a new tenant under a CoreStack account with the older v1 API?
  - id: deleteTenant@@@2
    intent: Delete a tenant (deprecated v1)
    question: How do I delete a tenant by its ID with the older v1 API?
  - id: getTenant@@@2
    intent: Get a tenant (deprecated v1)
    question: How do I look up a tenant by its ID with the older v1 API?
  - id: updateTenant@@@2
    intent: Update a tenant (deprecated v1)
    question: How do I suspend or change a tenant's status with the older v1 API?
  - id: getTenantNameChangeHistory@@@2
    intent: Get a tenant's name change history (deprecated v1)
    question: How do I see the name change history for a tenant with the older v1 API?
  - id: ListTenantUser
    intent: List users within a tenant
    question: Who are the users assigned to a particular tenant?
  - id: TenantListByMasterAccount
    intent: List tenants under a master account
    question: Which tenants belong to a given master account?
  phrasing_ops: 18
  slug: corestack-tenants-api
- baseURL: https://cloud.corestack.io/mcp
  baseurl_source: declared
  description: User Delegation Rules and Reports
  name: CoreStack User Delegation API
  phrasing_intents:
  - id: CreateUserDelegation
    intent: Delegate users or roles to another account
    question: How do I let users from one master account access another?
  - id: BatchUserDelegation
    intent: Apply delegation rules in bulk
    question: Can I apply several delegation rules at once?
  - id: DeleteUserDelegation
    intent: Delete a delegation rule
    question: How do I revoke a user delegation rule?
  - id: UpdateUserDelegation
    intent: Change an existing delegation rule
    question: How do I change who a delegation rule applies to?
  - id: ListUserDelegation
    intent: List delegation rules
    question: Which users or roles are delegated in my master account?
  - id: RefreshUserDelegation
    intent: Refresh delegation rules
    question: How do I force a refresh of user delegation rules?
  - id: GetUserDelegationReport
    intent: Get a delegation report for a user
    question: Which master accounts has a given user been delegated to?
  phrasing_ops: 7
  slug: corestack-userdelegation-api
- baseURL: https://cloud.corestack.io/mcp
  baseurl_source: declared
  description: User Management - CRUD, listing and search
  name: CoreStack Users API
  phrasing_intents:
  - id: CreateUser
    intent: Create a user with roles across tenants
    question: How do I create a user and assign them roles in several tenants at once?
  - id: DeleteUser
    intent: Delete a user from CoreStack
    question: How do I remove a user from CoreStack, and is it reversible?
  - id: ListUserFilterOptions
    intent: List tenants, cloud providers and accounts
    question: Which tenants and cloud accounts exist in my CoreStack account?
  - id: ListUserFilterOptionsLight
    intent: List tenants with limited details
    question: Can I get just the tenant names without full details?
  - id: ListUser
    intent: List all users in the account
    question: Who are all the users in my CoreStack account?
  - id: UserSummaryBatch
    intent: Get summary details for a batch of users
    question: Can I get summary details for several users at once?
  - id: UpdateUser
    intent: Update a user's roles and profile
    question: How do I change a user's roles across tenants?
  - id: DescribeUser
    intent: Get detailed information about a user
    question: What are the full details of a specific user?
  phrasing_ops: 10
  slug: corestack-users-api
- baseURL: https://cloud.corestack.io/mcp
  baseurl_source: declared
  description: User Authentication - passwords, keys, verification and activation
  name: CoreStack Users Auth API
  phrasing_intents:
  - id: ChangePassword
    intent: Change a user's login password
    question: How do I change a user's password in CoreStack?
  - id: ChangeTimezone
    intent: Change a user's timezone
    question: How do I change the timezone a user sees dates and times in?
  - id: ForgetPassword
    intent: Forget a user's password
    question: How do I clear a user's password so they have to reset it?
  - id: RegenerateKey
    intent: Regenerate a user's access key and secret key
    question: How do I rotate a user's access key and secret key?
  - id: ResendTokenUser
    intent: Resend a user's activation link
    question: How do I resend the activation email to a user?
  - id: UsersResetPassword
    intent: Reset a user's password via email
    question: How do I reset a user's password through the portal?
  - id: AuthActivateUser
    intent: Activate a user with an activation token
    question: How do I activate a user account with the token from the activation email?
  - id: AuthVerifyUser
    intent: Verify a user with a verification token
    question: How do I verify a user's email address with the verification token?
  phrasing_ops: 11
  slug: corestack-usersauth-api
- baseURL: https://cloud.corestack.io/mcp
  baseurl_source: declared
  description: User Profile and Notifications
  name: CoreStack Users Profile API
  phrasing_intents:
  - id: NotificationReport
    intent: Email a shared report to users
    question: How do I email a shared report to the recipients on the report?
  - id: CountUserNotifications
    intent: Check a user's notification status
    question: How many unread notifications does a user have?
  - id: UserProfileActiveTenant
    intent: Set a user's active tenant
    question: How do I switch a user's active tenant?
  - id: UserProfile
    intent: View a user's profile
    question: What detailed information is stored on a user profile?
  - id: NotificationMessageResource
    intent: List a tenant's notification messages
    question: What notifications has a tenant received?
  phrasing_ops: 5
  slug: corestack-usersprofile-api
- baseURL: https://cloud.corestack.io/mcp
  baseurl_source: declared
  description: Manage AI Governance Metrics
  name: CoreStack AI Governance API
  phrasing_intents:
  - id: FetchPromptRecommendation
    intent: Get a model-switching recommendation for a prompt
    question: How do I get a model recommendation for a prompt I already sent?
  - id: AIPlaygroundInvoke
    intent: Invoke a Bedrock model with a prompt
    question: How do I run a prompt against a Bedrock model through the AI playground?
  - id: AggregateAIMetrics
    intent: Aggregate AI usage or cost metrics
    question: What was my total AI cost for a date range?
  - id: AIPlaygroundModelComparison
    intent: Compare several Bedrock models on the same prompts
    question: How do I compare two Bedrock models side by side on the same prompts?
  - id: AIPlaygroundListModels
    intent: List Bedrock models available in a region
    question: Which Bedrock foundation models can I use in a given region?
  - id: BatchPromptAnalytics
    intent: Batch fetch prompt analytics for several IDs
    question: How do I fetch prompt analytics for a batch of prompt IDs at once?
  - id: PromptAnalyticsKpiSummary
    intent: Summarize prompt analytics by model and prompt
    question: Which prompts rank highest by model and prompt for a date range?
  - id: ListPromptAnalytics
    intent: List AI prompt analytics
    question: How is my AI prompt usage trending by data source?
  phrasing_ops: 12
  slug: corestack-ai-governance-api
- baseURL: https://cloud.corestack.io/mcp
  baseurl_source: declared
  description: Manage Audit Log
  name: CoreStack Audit Log API
  phrasing_intents:
  - id: AuditLogBatch
    intent: List audit log batches
    question: How do I get the audit log document batches for a set of IDs?
  - id: AuditLogList
    intent: List audit log entries
    question: Which audit log entries were created by a given user?
  phrasing_ops: 2
  slug: corestack-audit-log-api
- baseURL: https://cloud.corestack.io/mcp
  baseurl_source: declared
  description: Manage Master Account
  name: CoreStack Master Account API
  phrasing_intents:
  - id: createMasterAccount
    intent: Create a master account
    question: How do I create a new master account under my CoreStack account?
  - id: MasterAccountBatch
    intent: Fetch several master accounts by ID
    question: Can I fetch multiple master accounts in one request by their IDs?
  - id: MasterAccountDelete
    intent: Delete a master account
    question: How do I delete a master account?
  - id: MasterAccountView
    intent: View a master account
    question: What are the details of a specific master account?
  - id: MasterAccountUpdate
    intent: Update a master account
    question: How do I change the status or notification settings of a master account?
  - id: ListMasterAccount
    intent: List master accounts
    question: Which master accounts exist under my account?
  - id: GetDefaultEmailTemplate
    intent: Get the default email template
    question: What default email template does the platform use for master accounts?
  - id: MasterAccountVerifyEmailTemplate
    intent: Verify a master account's email template
    question: Is there a way to verify the email template on a master account?
  phrasing_ops: 8
  slug: corestack-master-account-api
- baseURL: https://cloud.corestack.io/mcp
  baseurl_source: declared
  description: User Group Management
  name: CoreStack User Groups API
  phrasing_intents:
  - id: UserGroupListByMasterAccount
    intent: List user groups for a master account
    question: Which user groups exist under a master account?
  - id: CreateUserGroup
    intent: Create a user group with roles and users
    question: How do I create a user group and assign roles and users to it?
  - id: UserGroupBatch
    intent: Batch fetch user groups by ID
    question: Can I fetch several user groups in one request?
  - id: DeleteUserGroup
    intent: Delete a user group
    question: How do I delete a user group?
  - id: GetUserGroup
    intent: Get a user group by ID
    question: What roles and users are in a specific user group?
  - id: UpdateUserGroup
    intent: Update a user group's roles and users
    question: How do I change the roles or users in an existing user group?
  - id: ListUserGroups
    intent: List user groups with filters and sorting
    question: Which user groups exist across my tenant?
  phrasing_ops: 7
  slug: corestack-user-groups-api
- baseURL: https://cloud.corestack.io/mcp
  baseurl_source: declared
  description: User, Tenants & Roles Management
  name: CoreStack Identity API
  phrasing_intents:
  - id: listTenant
    intent: List tenants in my account
    question: Which tenants exist under my CoreStack account?
  - id: createTenant
    intent: Create a tenant
    question: How do I add a new tenant to my account?
  - id: deleteTenant
    intent: Delete a tenant
    question: Can I permanently delete a tenant?
  - id: getTenant
    intent: Get a tenant
    question: What are the details of one tenant?
  - id: updateTenant
    intent: Update a tenant
    question: Can I rename a tenant or change its status?
  - id: getTenantNameChangeHistory
    intent: Get a tenant's name change history
    question: Who changed a tenant's name and when?
  - id: ListRoles
    intent: List roles in a tenant
    question: What roles are available in a tenant?
  - id: ListTenantUser
    intent: List users in a tenant
    question: Who are the users in a tenant?
  phrasing_ops: 41
  slug: corestack-identity-api
artifact_total: 109
asyncapis:
- description: ''
  name: Corestack Webhooks
  slug: corestack-webhooks
collections:
- collection_type: open
  name: CoreStack External API
  slug: open-corestack-external-api-openapi-original
common:
- group: company
  title: ''
  type: Blog
  url: https://www.corestack.io/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.corestack.io/feed/
- group: other
  href: https://artifacts.apis.io/corestack/capabilities/corestack-capability-edges.yml
  title: CoreStack Business Capability Map
  type: CapabilityMap
  url: capabilities/corestack-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/corestack/security/corestack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corestack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.corestack.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.corestack.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.corestack.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.corestack.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.corestack.io/docs/corestack-api-modules
- group: operate
  title: ''
  type: Support
  url: https://support.corestack.io/portal/en/home
- group: company
  title: ''
  type: Blog
  url: https://www.corestack.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.corestack.io/solutions/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.corestack.io/contact-us/
- group: start
  title: ''
  type: Login
  url: https://cloud.corestack.io/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.corestack.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.corestack.io/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://corestack.statuspage.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.corestack.io/changelog
- group: operate
  href: https://artifacts.apis.io/corestack/changelog/corestack-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/corestack-changelog.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.corestack.io/docs/external-apis-62-2603
- group: auth
  title: ''
  type: Compliance
  url: https://www.corestack.io/blog/corestack-achieves-soc-2-type-ii-certification/
- group: agent
  href: https://artifacts.apis.io/corestack/llms/corestack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corestack-llms.txt
- group: agent
  href: https://artifacts.apis.io/corestack/well-known/corestack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corestack-well-known.yml
- group: agent
  href: https://artifacts.apis.io/corestack/mcp/corestack-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corestack-mcp.yml
- group: build
  href: https://artifacts.apis.io/corestack/mcp/corestack-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/corestack-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/corestack/authentication/corestack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corestack-authentication.yml
- group: auth
  href: https://artifacts.apis.io/corestack/scopes/corestack-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/corestack-scopes.yml
- group: design
  href: https://artifacts.apis.io/corestack/conventions/corestack-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corestack-conventions.yml
- group: design
  href: https://artifacts.apis.io/corestack/errors/corestack-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/corestack-problem-types.yml
- group: design
  href: https://artifacts.apis.io/corestack/lifecycle/corestack-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/corestack-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/corestack/conformance/corestack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corestack-conformance.yml
- group: design
  href: https://artifacts.apis.io/corestack/data-model/corestack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/corestack-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/corestack/plans/corestack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corestack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/corestack/rate-limits/corestack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corestack-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/corestack/asyncapi/corestack-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/corestack-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/corestack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/corestack/overlays/corestack-external-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/corestack-external-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/corestack/packages/corestack-packages.yml
  title: ''
  type: Packages
  url: packages/corestack-packages.yml
- group: commercial
  href: https://artifacts.apis.io/corestack/terms/corestack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corestack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corestack/privacy/corestack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corestack-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/corestack/ai-preferences/corestack-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/corestack-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/corestack/data-license/corestack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corestack-data-license.yml
created: '2026-08-11'
description: CoreStack is a multi-cloud governance and security platform that unifies FinOps (cost visibility, budgets, anomaly detection, rightsizing and commitment optimization), CloudOps (workload lifecycle, tagging, automation and self-service), SecOps/compliance (policy guardrails, posture management and continuous assessment against ISO, NIST, HIPAA, PCI DSS, CIS and the AWS Well-Architected Framework), and Graphion, its AI-native CNAPP layer covering SBOM, container findings and vulnerability intelligence, across AWS, Microsoft Azure, Google Cloud and Oracle Cloud Infrastructure. Every one of those capabilities is exposed through the CoreStack External API — a Swagger 2.0 contract of 838 operations across 767 paths, published live at the API host — and, since 2026, through a hosted unified MCP server that surfaces 100 documented tools to AI clients over OAuth or API key headers.
finops:
- has_sources: true
  method: derived
  name: CoreStack Finops
  primary_unit: ''
  service_category: ''
  slug: corestack-finops
  template: true
image: https://www.corestack.io/wp-content/uploads/Agentic-Governance-OS-Unified-Governance-Across-Cloud-SaaS-and-AI.png
layout: provider
mcp_servers:
- description: Remote MCP server at cloud.corestack.io over HTTP; 100 tools listed.
  name: CoreStack MCP Server
  slug: corestack
modified: '2026-10-06'
name: CoreStack
nav: Providers
network: true
overview: 'CoreStack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 95 APIs, including Access API, Account Governance API, AI Agent API, and 92 more. Tagged areas include Cloud Governance, FinOps, Cloud Cost Management, Cloud Security Posture Management, and Compliance.


  The CoreStack catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  CoreStack''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 35 more developer resources.'
plans:
- name: CoreStack Plans Pricing
  plan_count: 6
  slug: corestack-plans-pricing
- name: CoreStack Price Estimates
  plan_count: 0
  slug: corestack-price-estimates
random_paper: 39
rate_limits:
- limit_count: 0
  name: CoreStack Rate Limits
  slug: corestack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: CoreStack API Rules
  rule_count: 59
  severity_counts:
    error: 38
    hint: 0
    info: 4
    warn: 17
  slug: corestack-rules
scopes:
- name: CoreStack Scopes
  scope_count: 3
  slug: corestack-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 15.1
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.5
  coverage:
    artifact_dirs: 38
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 57.2
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 97.9
      total: 94
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/corestack/corestack-2026-08-17T080832.png
security:
- kind: authentication
  name: CoreStack Authentication
  slug: corestack-authentication
  summary_line: apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: CoreStack Domain Security
  slug: corestack-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: corestack-authenticate-and-scope
  slug: corestack-authenticate-and-scope
  url: https://artifacts.apis.io/corestack/skills/corestack-authenticate-and-scope.md
- name: corestack-investigate-cost-anomaly
  slug: corestack-investigate-cost-anomaly
  url: https://artifacts.apis.io/corestack/skills/corestack-investigate-cost-anomaly.md
- name: corestack-triage-graphion-findings
  slug: corestack-triage-graphion-findings
  url: https://artifacts.apis.io/corestack/skills/corestack-triage-graphion-findings.md
slug: corestack
tags:
- Cloud Governance
- FinOps
- Cloud Cost Management
- Cloud Security Posture Management
- Compliance
- Multi-Cloud
- CNAPP
- Policy as Code
- cloudops
- MCP
- Agent-Native
- Kubernetes
website: https://www.corestack.io/
---
