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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 168
  human_in_the_loop: 0
  name: Amazon QuickSight Agentic Access
  operation_count: 308
  slug: amazon-quicksight-agentic-access
  summary_line: 308 operations · 168 acting
api_count: 47
apis:
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing dashboards
  name: Amazon QuickSight Dashboards API
  phrasing_intents:
  - id: CreateDashboard
    intent: Create a dashboard from a definition
    question: How do I create a dashboard from scratch?
  - id: DeleteDashboard
    intent: Delete a dashboard
    question: How do I delete a dashboard?
  - id: DescribeDashboard
    intent: Get a dashboard's summary
    question: What does a particular dashboard contain?
  - id: UpdateDashboard
    intent: Update a dashboard's definition
    question: How do I change the definition of an existing dashboard?
  - id: ListDashboards
    intent: List dashboards in an account
    question: Which dashboards exist in my QuickSight account?
  phrasing_ops: 5
  slug: amazon-quicksight-dashboards-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: Operations for managing datasets
  name: Amazon QuickSight Datasets API
  phrasing_intents:
  - id: CreateDataSet
    intent: Create a dataset
    question: How do I create a dataset that loads data into SPICE?
  - id: ListDataSets
    intent: List datasets in an account
    question: Which datasets exist in my QuickSight account?
  - id: DeleteDataSet
    intent: Delete a dataset
    question: How do I delete a dataset I no longer need?
  - id: DescribeDataSet
    intent: Describe a dataset
    question: What are the details of one dataset?
  - id: UpdateDataSet
    intent: Update a dataset
    question: Can I change a dataset's name or import mode?
  phrasing_ops: 5
  slug: amazon-quicksight-datasets-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Account API from Amazon QuickSight — 1 operation(s) for quicksight account.
  name: Amazon QuickSight Quicksight Account API
  phrasing_intents:
  - id: CreateAccountSubscription
    intent: Create a QuickSight account subscription
    question: How do I sign up for QuickSight in a new AWS account?
  - id: DeleteAccountSubscription
    intent: Delete a QuickSight account subscription
    question: What happens to my dashboards and datasets when I delete my QuickSight account?
  - id: DescribeAccountSubscription
    intent: Describe a QuickSight account subscription
    question: Is my QuickSight account subscribed, and what edition am I on?
  - id: CreateNamespace
    intent: Create a QuickSight namespace
    question: How do I isolate users and groups into separate namespaces in QuickSight?
  phrasing_ops: 4
  slug: amazon-quicksight-account-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Action Connectors API from Amazon QuickSight — 2 operation(s) for quicksight action connectors.
  name: Amazon QuickSight Quicksight Action Connectors API
  phrasing_intents:
  - id: CreateActionConnector
    intent: Create an action connector
    question: How do I connect QuickSight to an external service like Salesforce or JIRA?
  - id: ListActionConnectors
    intent: List action connectors in an account
    question: Which external action connectors are configured in my QuickSight account?
  - id: DeleteActionConnector
    intent: Delete an action connector
    question: How do I permanently remove an action connector?
  - id: DescribeActionConnector
    intent: Describe an action connector
    question: What authentication and enabled actions does a specific action connector have?
  - id: UpdateActionConnector
    intent: Update an action connector
    question: Can I change the authentication settings of an existing action connector?
  phrasing_ops: 5
  slug: amazon-quicksight-action-connectors-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Agents API from Amazon QuickSight — 2 operation(s) for quicksight agents.
  name: Amazon QuickSight Quicksight Agents API
  phrasing_intents:
  - id: CreateAgent
    intent: Create an agent
    question: How do I create a new agent in QuickSight?
  - id: ListAgents
    intent: List the agents in a QuickSight account
    question: Which agents are set up in my QuickSight account?
  - id: DeleteAgent
    intent: Delete an agent
    question: How do I delete an agent I no longer need?
  - id: DescribeAgent
    intent: Describe an agent
    question: What are the details of a specific agent?
  - id: UpdateAgent
    intent: Update an existing agent
    question: How do I change the welcome message on an agent I already created?
  phrasing_ops: 5
  slug: amazon-quicksight-agents-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Aliases API from Amazon QuickSight — 4 operation(s) for quicksight aliases.
  name: Amazon QuickSight Quicksight Aliases API
  phrasing_intents:
  - id: CreateTemplateAlias
    intent: Create a template alias
    question: How do I create an alias for a template version?
  - id: DeleteTemplateAlias
    intent: Delete a template alias
    question: How do I delete a template alias?
  - id: DescribeTemplateAlias
    intent: Describe a template alias
    question: Which version does a template alias point to?
  - id: UpdateTemplateAlias
    intent: Point a template alias at a version
    question: How do I make a template alias point to a different version?
  - id: CreateThemeAlias
    intent: Create a theme alias
    question: How do I create an alias for a theme version?
  - id: DeleteThemeAlias
    intent: Delete a theme alias
    question: How do I delete a theme alias?
  - id: DescribeThemeAlias
    intent: Describe a theme alias
    question: Which version does a theme alias point to?
  - id: UpdateThemeAlias
    intent: Point a theme alias at a version
    question: How do I make a theme alias point to a different version?
  phrasing_ops: 10
  slug: amazon-quicksight-aliases-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Analyses API from Amazon QuickSight — 2 operation(s) for quicksight analyses.
  name: Amazon QuickSight Quicksight Analyses API
  phrasing_intents:
  - id: CreateAnalysis
    intent: Create an analysis
    question: How do I create a new analysis from a template?
  - id: DeleteAnalysis
    intent: Delete an analysis
    question: How do I delete an analysis I no longer need?
  - id: DescribeAnalysis
    intent: Get an analysis's metadata
    question: What is the name and source of a QuickSight analysis?
  - id: UpdateAnalysis
    intent: Rename or change an analysis
    question: How do I rename an existing analysis?
  - id: ListAnalyses
    intent: List analyses in an account
    question: Which analyses exist in my QuickSight account?
  phrasing_ops: 5
  slug: amazon-quicksight-analyses-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Apps API from Amazon QuickSight — 2 operation(s) for quicksight apps.
  name: Amazon QuickSight Quicksight Apps API
  phrasing_intents:
  - id: DeleteApp
    intent: Delete a QuickSight app
    question: How do I delete an app from my account?
  - id: DescribeApp
    intent: Describe a QuickSight app
    question: How do I look up the details of one QuickSight app?
  - id: ListApps
    intent: List apps in an account
    question: Which apps exist in my QuickSight account?
  phrasing_ops: 3
  slug: amazon-quicksight-apps-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Asset Bundle Export Jobs API from Amazon QuickSight — 3 operation(s) for quicksight asset bundle export jobs.
  name: Amazon QuickSight Quicksight Asset Bundle Export Jobs API
  phrasing_intents:
  - id: DescribeAssetBundleExportJob
    intent: Get an asset bundle export job
    question: Has my asset bundle export finished?
  - id: ListAssetBundleExportJobs
    intent: List asset bundle export jobs
    question: Which asset bundle exports ran in my account over the last 14 days?
  - id: StartAssetBundleExportJob
    intent: Export assets as a bundle
    question: How do I export a dashboard and its dependencies as a bundle?
  phrasing_ops: 3
  slug: amazon-quicksight-asset-bundle-export-jobs-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Asset Bundle Import Jobs API from Amazon QuickSight — 3 operation(s) for quicksight asset bundle import jobs.
  name: Amazon QuickSight Quicksight Asset Bundle Import Jobs API
  phrasing_intents:
  - id: DescribeAssetBundleImportJob
    intent: Check an asset bundle import job
    question: Has my asset bundle import finished?
  - id: ListAssetBundleImportJobs
    intent: List recent asset bundle import jobs
    question: Which asset bundle imports ran in the last 14 days?
  - id: StartAssetBundleImportJob
    intent: Import an asset bundle
    question: How do I import a QuickSight asset bundle into my account?
  phrasing_ops: 3
  slug: amazon-quicksight-asset-bundle-import-jobs-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Brandassignments API from Amazon QuickSight — 1 operation(s) for quicksight brandassignments.
  name: Amazon QuickSight Quicksight Brandassignments API
  phrasing_intents:
  - id: DeleteBrandAssignment
    intent: Remove a brand assignment
    question: How do I unassign a brand from my account?
  - id: DescribeBrandAssignment
    intent: Describe a brand assignment
    question: Which brand is assigned to my QuickSight account?
  - id: UpdateBrandAssignment
    intent: Assign a brand to an account
    question: How do I assign a brand to my QuickSight account?
  phrasing_ops: 3
  slug: amazon-quicksight-brandassignments-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Brands API from Amazon QuickSight — 2 operation(s) for quicksight brands.
  name: Amazon QuickSight Quicksight Brands API
  phrasing_intents:
  - id: CreateBrand
    intent: Create a QuickSight brand
    question: How do I create a new brand for my QuickSight account?
  - id: DeleteBrand
    intent: Delete a QuickSight brand
    question: What happens to dashboards when I delete a brand?
  - id: DescribeBrand
    intent: Get a QuickSight brand
    question: What logo and colors are set on a QuickSight brand?
  - id: UpdateBrand
    intent: Update a QuickSight brand
    question: How do I change the logo or colors of an existing brand?
  - id: ListBrands
    intent: List QuickSight brands
    question: Which brands exist in my QuickSight account?
  phrasing_ops: 5
  slug: amazon-quicksight-brands-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Custom Permission API from Amazon QuickSight — 3 operation(s) for quicksight custom permission.
  name: Amazon QuickSight Quicksight Custom Permission API
  phrasing_intents:
  - id: DeleteAccountCustomPermission
    intent: Unapply the custom permissions profile from an account
    question: How do I remove the custom permissions profile from an account?
  - id: DescribeAccountCustomPermission
    intent: Describe the account's custom permissions profile
    question: Which custom permissions profile is applied to my QuickSight account?
  - id: UpdateAccountCustomPermission
    intent: Apply a custom permissions profile to an account
    question: How do I apply a custom permissions profile to an entire QuickSight account?
  - id: DeleteRoleCustomPermission
    intent: Remove custom permissions from a role
    question: How do I remove custom permissions from a role?
  - id: DescribeRoleCustomPermission
    intent: Describe custom permissions mapped to a role
    question: What custom permissions are mapped to a given role?
  - id: UpdateRoleCustomPermission
    intent: Set custom permissions on a role
    question: How do I change the custom permissions assigned to a role?
  - id: DeleteUserCustomPermission
    intent: Remove custom permissions from a user
    question: How do I remove the custom permissions profile from a user?
  - id: UpdateUserCustomPermission
    intent: Set custom permissions on a user
    question: How do I apply a custom permissions profile to a user?
  phrasing_ops: 8
  slug: amazon-quicksight-custom-permission-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Custom Permissions API from Amazon QuickSight — 2 operation(s) for quicksight custom permissions.
  name: Amazon QuickSight Quicksight Custom Permissions API
  phrasing_intents:
  - id: CreateCustomPermissions
    intent: Create a custom permissions profile
    question: How do I create a custom permissions profile for a group?
  - id: ListCustomPermissions
    intent: List custom permissions profiles
    question: Which custom permissions profiles exist in my QuickSight account?
  - id: DeleteAccountCustomPermission
    intent: Unapply custom permissions from an account
    question: How do I remove the custom permissions profile from my account?
  - id: DescribeAccountCustomPermission
    intent: Describe the custom permissions applied to an account
    question: What custom permissions profile is applied to my QuickSight account?
  - id: UpdateAccountCustomPermission
    intent: Apply custom permissions to an account
    question: How do I apply a custom permissions profile to my account?
  - id: DeleteCustomPermissions
    intent: Delete a custom permissions profile
    question: How do I delete a custom permissions profile I no longer need?
  - id: DescribeCustomPermissions
    intent: Describe a custom permissions profile
    question: What capabilities does a particular custom permissions profile grant?
  - id: UpdateCustomPermissions
    intent: Update a custom permissions profile
    question: How do I change the capabilities of an existing custom permissions profile?
  phrasing_ops: 13
  slug: amazon-quicksight-custom-permissions-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Customizations API from Amazon QuickSight — 1 operation(s) for quicksight customizations.
  name: Amazon QuickSight Quicksight Customizations API
  phrasing_intents:
  - id: CreateAccountCustomization
    intent: Create QuickSight account customizations
    question: How do I add a custom theme to my QuickSight account?
  - id: DeleteAccountCustomization
    intent: Delete QuickSight account customizations
    question: How do I reset my QuickSight account to default styling?
  - id: DescribeAccountCustomization
    intent: Describe QuickSight account customizations
    question: What theme and branding customizations are applied to my QuickSight account?
  - id: UpdateAccountCustomization
    intent: Update QuickSight account customizations
    question: How do I change the default theme for my QuickSight account?
  phrasing_ops: 4
  slug: amazon-quicksight-customizations-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Data Loss Prevention API from Amazon QuickSight — 2 operation(s) for quicksight data loss prevention.
  name: Amazon QuickSight Quicksight Data Loss Prevention API
  phrasing_intents:
  - id: CreateDlpSetting
    intent: Create a DLP setting
    question: How do I turn on data loss prevention for my QuickSight account?
  - id: DeleteDlpSetting
    intent: Delete a DLP setting
    question: Can I remove a DLP setting I no longer use?
  - id: DescribeDlpSetting
    intent: Get a DLP setting's configuration
    question: What DLP provider and enforcement behavior does a DLP setting use?
  - id: UpdateDlpSetting
    intent: Update a DLP setting
    question: How do I change the DLP provider or outage action on an existing setting?
  - id: ListDlpSettings
    intent: List DLP settings in an account
    question: Which data loss prevention settings exist in my account?
  phrasing_ops: 5
  slug: amazon-quicksight-data-loss-prevention-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Data Sources API from Amazon QuickSight — 2 operation(s) for quicksight data sources.
  name: Amazon QuickSight Quicksight Data Sources API
  phrasing_intents:
  - id: CreateDataSource
    intent: Create a data source
    question: How do I add a new data source to QuickSight?
  - id: ListDataSources
    intent: List data sources in the account
    question: Which data sources are registered in my QuickSight account?
  - id: DeleteDataSource
    intent: Delete a data source
    question: What happens to datasets that reference a data source I delete?
  - id: DescribeDataSource
    intent: Describe a data source
    question: What parameters and credentials does a given data source have?
  - id: UpdateDataSource
    intent: Update a data source
    question: How do I change the credentials on an existing data source?
  phrasing_ops: 5
  slug: amazon-quicksight-data-sources-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Default Qbusiness Application API from Amazon QuickSight — 1 operation(s) for quicksight default qbusiness application.
  name: Amazon QuickSight Quicksight Default Qbusiness Application API
  phrasing_intents:
  - id: DeleteDefaultQBusinessApplication
    intent: Disconnect the default Q Business app
    question: How do I unlink the default Q Business application from my account?
  - id: DescribeDefaultQBusinessApplication
    intent: Describe the default Q Business app
    question: Which Amazon Q Business application is linked to my QuickSight account?
  - id: UpdateDefaultQBusinessApplication
    intent: Update the default Q Business app
    question: How do I change the default Q Business application for my account?
  phrasing_ops: 3
  slug: amazon-quicksight-default-qbusiness-application-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Definition API from Amazon QuickSight — 3 operation(s) for quicksight definition.
  name: Amazon QuickSight Quicksight Definition API
  phrasing_intents:
  - id: DescribeAnalysisDefinition
    intent: Get the definition of an analysis
    question: What does an analysis contain, not just its status?
  - id: DescribeDashboardDefinition
    intent: Get the definition of a dashboard
    question: What does a dashboard contain, not just its status?
  - id: DescribeTemplateDefinition
    intent: Get the definition of a template
    question: What does a template contain, not just its status?
  phrasing_ops: 3
  slug: amazon-quicksight-definition-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Embed Url API from Amazon QuickSight — 4 operation(s) for quicksight embed url.
  name: Amazon QuickSight Quicksight Embed Url API
  phrasing_intents:
  - id: GenerateEmbedUrlForAnonymousUser
    intent: Generate an embed URL for anonymous users
    question: How do I let visitors without an account view a QuickSight dashboard?
  - id: GenerateEmbedUrlForRegisteredUser
    intent: Generate an embed URL for a registered user
    question: How do I embed a dashboard for a user already in my QuickSight account?
  - id: GenerateEmbedUrlForRegisteredUserWithIdentity
    intent: Generate an embed URL for an IAM Identity Center user
    question: How do I embed a dashboard for a user authenticated through IAM Identity Center?
  - id: GetDashboardEmbedUrl
    intent: Generate a temporary embed URL for a dashboard
    question: How do I get a one-time embed link for a read-only dashboard?
  phrasing_ops: 4
  slug: amazon-quicksight-embed-url-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Flows API from Amazon QuickSight — 3 operation(s) for quicksight flows.
  name: Amazon QuickSight Quicksight Flows API
  phrasing_intents:
  - id: CreateFlow
    intent: Create a flow
    question: How do I create a new flow with a definition?
  - id: ListFlows
    intent: List flows in an account
    question: Which QuickSight flows exist in my AWS account?
  - id: DeleteFlow
    intent: Delete a flow
    question: How do I permanently delete a flow?
  - id: DescribeFlow
    intent: Describe a flow's latest version
    question: What steps and settings does a flow have?
  - id: UpdateFlow
    intent: Update a flow
    question: Can I change the steps of an existing flow?
  - id: SearchFlows
    intent: Search flows
    question: Can I find flows by name or owner?
  phrasing_ops: 6
  slug: amazon-quicksight-flows-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Folders API from Amazon QuickSight — 3 operation(s) for quicksight folders.
  name: Amazon QuickSight Quicksight Folders API
  phrasing_intents:
  - id: CreateFolder
    intent: Create an empty shared folder
    question: How do I create a new empty folder for sharing?
  - id: DeleteFolder
    intent: Delete an empty folder
    question: How do I delete a folder that is still empty?
  - id: DescribeFolder
    intent: Describe a folder
    question: What is the name and type of a folder?
  - id: UpdateFolder
    intent: Rename a folder
    question: How do I rename a folder?
  - id: ListFolders
    intent: List folders in an account
    question: Which folders exist in my QuickSight account?
  - id: ListFoldersForResource
    intent: List folders a resource belongs to
    question: Which folders is a given resource a member of?
  phrasing_ops: 6
  slug: amazon-quicksight-folders-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Governance API from Amazon QuickSight — 2 operation(s) for quicksight governance.
  name: Amazon QuickSight Quicksight Governance API
  phrasing_intents:
  - id: CreateApprovalPolicy
    intent: Create an approval policy
    question: How do I require approval for certain governed actions?
  - id: ListApprovalPolicies
    intent: List governance approval policies
    question: Which approval policies are set up in my QuickSight account?
  - id: DeleteApprovalPolicy
    intent: Delete an approval policy
    question: How do I remove an approval policy I no longer use?
  - id: DescribeApprovalPolicy
    intent: Describe an approval policy
    question: What actions and groups does a given approval policy cover?
  - id: UpdateApprovalPolicy
    intent: Update an approval policy
    question: Can I change the actions or groups covered by an existing approval policy?
  phrasing_ops: 5
  slug: amazon-quicksight-governance-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Groups API from Amazon QuickSight — 3 operation(s) for quicksight groups.
  name: Amazon QuickSight Quicksight Groups API
  phrasing_intents:
  - id: CreateGroup
    intent: Create a user group
    question: How do I create a new group for users to be added to?
  - id: ListGroups
    intent: List user groups in a namespace
    question: Which user groups exist in my QuickSight namespace?
  - id: DeleteGroup
    intent: Delete a user group
    question: How do I remove a group from QuickSight?
  - id: DescribeGroup
    intent: Describe a user group
    question: What is the ARN and description of a group?
  - id: UpdateGroup
    intent: Change a group's description
    question: Can I change the description of an existing group?
  - id: ListUserGroups
    intent: List groups a user belongs to
    question: Which groups is a particular user a member of?
  phrasing_ops: 6
  slug: amazon-quicksight-groups-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Iam Policy Assignments API from Amazon QuickSight — 5 operation(s) for quicksight iam policy assignments.
  name: Amazon QuickSight Quicksight Iam Policy Assignments API
  phrasing_intents:
  - id: CreateIAMPolicyAssignment
    intent: Assign an IAM policy to users or groups
    question: How do I attach an IAM policy to a QuickSight group or user?
  - id: DeleteIAMPolicyAssignment
    intent: Delete an IAM policy assignment
    question: How do I remove an IAM policy assignment from a group?
  - id: DescribeIAMPolicyAssignment
    intent: Describe an IAM policy assignment
    question: What policy and identities does a given IAM policy assignment cover?
  - id: UpdateIAMPolicyAssignment
    intent: Update an IAM policy assignment
    question: How do I change which users a policy assignment covers?
  - id: ListIAMPolicyAssignments
    intent: List IAM policy assignments in a namespace
    question: Which IAM policy assignments exist in my QuickSight namespace?
  - id: ListIAMPolicyAssignmentsForUser
    intent: List IAM policy assignments for a user
    question: Which IAM policies are assigned to a particular user?
  phrasing_ops: 6
  slug: amazon-quicksight-iam-policy-assignments-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Identity Propagation Config API from Amazon QuickSight — 2 operation(s) for quicksight identity propagation config.
  name: Amazon QuickSight Quicksight Identity Propagation Config API
  phrasing_intents:
  - id: DeleteIdentityPropagationConfig
    intent: Remove a service's access from QuickSight
    question: How do I revoke QuickSight's access to a service?
  - id: UpdateIdentityPropagationConfig
    intent: Configure which services QuickSight can access
    question: How do I let QuickSight access a new service through IAM Identity Center?
  - id: ListIdentityPropagationConfigs
    intent: List services QuickSight can access
    question: Which services can the QuickSight IAM Identity Center app access?
  phrasing_ops: 3
  slug: amazon-quicksight-identity-propagation-config-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Ingestions API from Amazon QuickSight — 2 operation(s) for quicksight ingestions.
  name: Amazon QuickSight Quicksight Ingestions API
  phrasing_intents:
  - id: CancelIngestion
    intent: Cancel a SPICE ingestion
    question: How do I stop a SPICE ingestion that is still running?
  - id: CreateIngestion
    intent: Start a SPICE ingestion
    question: How do I manually refresh a dataset into SPICE?
  - id: DescribeIngestion
    intent: Describe a SPICE ingestion
    question: How do I check the status of a SPICE ingestion?
  - id: ListIngestions
    intent: List SPICE ingestions for a dataset
    question: What SPICE ingestions have run on a dataset?
  phrasing_ops: 4
  slug: amazon-quicksight-ingestions-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Knowledge Bases API from Amazon QuickSight — 3 operation(s) for quicksight knowledge bases.
  name: Amazon QuickSight Quicksight Knowledge Bases API
  phrasing_intents:
  - id: BatchDeleteKnowledgeBase
    intent: Delete several knowledge bases at once
    question: Can I delete multiple QuickSight knowledge bases in one call?
  - id: CreateKnowledgeBase
    intent: Create a knowledge base from a data source
    question: How do I create a knowledge base from an S3 bucket?
  - id: ListKnowledgeBases
    intent: List knowledge bases in an account
    question: Which knowledge bases exist in my QuickSight account?
  - id: DeleteKnowledgeBase
    intent: Delete a knowledge base
    question: How do I delete a single knowledge base?
  - id: DescribeKnowledgeBase
    intent: Describe a knowledge base
    question: What are the details of a specific knowledge base?
  - id: UpdateKnowledgeBase
    intent: Update a knowledge base's properties
    question: Can I change the name or description of an existing knowledge base?
  phrasing_ops: 6
  slug: amazon-quicksight-knowledge-bases-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Members API from Amazon QuickSight — 6 operation(s) for quicksight members.
  name: Amazon QuickSight Quicksight Members API
  phrasing_intents:
  - id: CreateFolderMembership
    intent: Add a dashboard, analysis or dataset to a folder
    question: How do I put a dashboard into a folder?
  - id: DeleteFolderMembership
    intent: Remove a dashboard, analysis or dataset from a folder
    question: How do I take a dashboard out of a folder?
  - id: CreateGroupMembership
    intent: Add a user to a QuickSight group
    question: How do I add a user to a QuickSight group?
  - id: DeleteGroupMembership
    intent: Remove a user from a group
    question: How do I take a user out of a group?
  - id: DescribeGroupMembership
    intent: Check if a user is a member of a group
    question: Is a particular user a member of a group?
  - id: CreateRoleMembership
    intent: Add a group to a QuickSight role
    question: How do I give a group the permissions of a role?
  - id: DeleteRoleMembership
    intent: Remove a group from a role
    question: How do I take a group off a role?
  - id: ListFolderMembers
    intent: List the assets in a folder
    question: What dashboards, analyses and datasets are in a folder?
  phrasing_ops: 10
  slug: amazon-quicksight-members-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Namespaces API from Amazon QuickSight — 2 operation(s) for quicksight namespaces.
  name: Amazon QuickSight Quicksight Namespaces API
  phrasing_intents:
  - id: DeleteNamespace
    intent: Delete a QuickSight namespace
    question: How do I delete a QuickSight namespace along with its users and groups?
  - id: DescribeNamespace
    intent: Describe a QuickSight namespace
    question: What are the details of a QuickSight namespace?
  - id: ListNamespaces
    intent: List QuickSight namespaces
    question: Which QuickSight namespaces exist in my account?
  phrasing_ops: 3
  slug: amazon-quicksight-namespaces-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Oauth Client Applications API from Amazon QuickSight — 2 operation(s) for quicksight oauth client applications.
  name: Amazon QuickSight Quicksight Oauth Client Applications API
  phrasing_intents:
  - id: CreateOAuthClientApplication
    intent: Create an OAuth client application
    question: How do I register an OAuth client application for a data source?
  - id: ListOAuthClientApplications
    intent: List OAuth client applications
    question: Which OAuth client applications are registered in my QuickSight account?
  - id: DeleteOAuthClientApplication
    intent: Delete an OAuth client application
    question: How do I remove an OAuth client application I no longer use?
  - id: DescribeOAuthClientApplication
    intent: Describe an OAuth client application
    question: What scopes and endpoints are configured on a given OAuth client application?
  - id: UpdateOAuthClientApplication
    intent: Update an OAuth client application
    question: Can I rotate the client secret on an existing OAuth client application?
  phrasing_ops: 5
  slug: amazon-quicksight-oauth-client-applications-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Operations API from Amazon QuickSight — 35 operation(s) for quicksight operations.
  name: Amazon QuickSight Quicksight Operations API
  phrasing_intents:
  - id: BatchCreateTopicReviewedAnswer
    intent: Add several reviewed answers to a Q topic
    question: How do I add a batch of reviewed answers to a Q topic?
  - id: BatchDeleteTopicReviewedAnswer
    intent: Delete several reviewed answers from a Q topic
    question: How do I remove a batch of reviewed answers from a Q topic?
  - id: BatchDescribeUserLimits
    intent: Describe resource limits for several users
    question: What resource limits apply to each of my QuickSight users?
  - id: DeleteUserByPrincipalId
    intent: Delete a QuickSight user by principal ID
    question: How do I remove a QuickSight user when I only have their principal ID?
  - id: DescribeAccountSettings
    intent: Describe QuickSight account settings
    question: What settings were used when my QuickSight account was first created?
  - id: UpdateAccountSettings
    intent: Update QuickSight account settings
    question: How do I change the default namespace or notification email for my account?
  - id: DescribeAutomationJob
    intent: Describe an automation job
    question: What is the status of a QuickSight automation job?
  - id: StartAutomationJob
    intent: Start an automation job
    question: How do I run an automation with a given input payload?
  phrasing_ops: 45
  slug: amazon-quicksight-operations-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Permissions API from Amazon QuickSight — 15 operation(s) for quicksight permissions.
  name: Amazon QuickSight Quicksight Permissions API
  phrasing_intents:
  - id: DescribeActionConnectorPermissions
    intent: Describe an action connector's permissions
    question: Which users and groups have access to my QuickSight action connector?
  - id: UpdateActionConnectorPermissions
    intent: Update an action connector's permissions
    question: How do I grant a user access to an action connector?
  - id: DescribeAgentPermissions
    intent: Describe an agent's permissions
    question: Who has access to my QuickSight agent?
  - id: UpdateAgentPermissions
    intent: Update an agent's permissions
    question: How do I grant a user access to an agent?
  - id: DescribeAnalysisPermissions
    intent: Describe an analysis's read and write permissions
    question: Who has read or write access to an analysis?
  - id: UpdateAnalysisPermissions
    intent: Update an analysis's read and write permissions
    question: How do I give a user write access to an analysis?
  - id: DescribeAppPermissions
    intent: Describe an app's permissions
    question: Who has access to my QuickSight app?
  - id: UpdateAppPermissions
    intent: Update an app's permissions
    question: How do I grant a user access to an app?
  phrasing_ops: 30
  slug: amazon-quicksight-permissions-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Profiles API from Amazon QuickSight — 2 operation(s) for quicksight profiles.
  name: Amazon QuickSight Quicksight Profiles API
  phrasing_intents:
  - id: CreateLimitsProfile
    intent: Create a resource limits profile
    question: How do I cap how many resources a QuickSight user can create?
  - id: ListLimitsProfiles
    intent: List resource limits profiles
    question: Which resource limits profiles exist in my QuickSight account?
  - id: DeleteLimitsProfile
    intent: Delete a limits profile
    question: How do I remove a limits profile I no longer use?
  - id: DescribeLimitsProfile
    intent: Describe a limits profile
    question: What limits does a particular limits profile apply?
  - id: UpdateLimitsProfile
    intent: Update a limits profile
    question: Can I raise the limits on a profile I already created?
  phrasing_ops: 5
  slug: amazon-quicksight-profiles-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Refresh Properties API from Amazon QuickSight — 1 operation(s) for quicksight refresh properties.
  name: Amazon QuickSight Quicksight Refresh Properties API
  phrasing_intents:
  - id: DeleteDataSetRefreshProperties
    intent: Clear a dataset's refresh settings
    question: How do I stop a dataset from refreshing automatically?
  - id: DescribeDataSetRefreshProperties
    intent: Get a dataset's refresh settings
    question: How often does a dataset refresh and when did it last run?
  - id: PutDataSetRefreshProperties
    intent: Set a dataset's refresh settings
    question: How do I schedule a dataset to refresh automatically?
  phrasing_ops: 3
  slug: amazon-quicksight-refresh-properties-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Refresh Schedules API from Amazon QuickSight — 2 operation(s) for quicksight refresh schedules.
  name: Amazon QuickSight Quicksight Refresh Schedules API
  phrasing_intents:
  - id: CreateRefreshSchedule
    intent: Create a dataset refresh schedule
    question: How do I schedule a dataset to refresh automatically?
  - id: ListRefreshSchedules
    intent: List a dataset's refresh schedules
    question: Which refresh schedules are set up for my dataset?
  - id: UpdateRefreshSchedule
    intent: Update a dataset refresh schedule
    question: How do I change an existing refresh schedule?
  - id: DeleteRefreshSchedule
    intent: Delete a dataset refresh schedule
    question: How do I stop a dataset from refreshing on a schedule?
  - id: DescribeRefreshSchedule
    intent: Get a dataset refresh schedule
    question: What days and times does a dataset refresh?
  phrasing_ops: 5
  slug: amazon-quicksight-refresh-schedules-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Schedules API from Amazon QuickSight — 3 operation(s) for quicksight schedules.
  name: Amazon QuickSight Quicksight Schedules API
  phrasing_intents:
  - id: CreateTopicRefreshSchedule
    intent: Schedule a topic refresh
    question: How do I schedule a dataset to refresh automatically in a topic?
  - id: ListTopicRefreshSchedules
    intent: List a topic's refresh schedules
    question: Which datasets in a topic are scheduled to refresh?
  - id: DeleteTopicRefreshSchedule
    intent: Delete a topic refresh schedule
    question: How do I stop a dataset from refreshing in a topic?
  - id: DescribeTopicRefreshSchedule
    intent: Get a topic refresh schedule
    question: What schedule is set on one dataset in a topic?
  - id: UpdateTopicRefreshSchedule
    intent: Update a topic refresh schedule
    question: Can I change the schedule of a dataset already in a topic?
  - id: StartDashboardSnapshotJobSchedule
    intent: Run a dashboard snapshot email job
    question: How do I trigger a dashboard snapshot email right now?
  phrasing_ops: 6
  slug: amazon-quicksight-schedules-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Search API from Amazon QuickSight — 12 operation(s) for quicksight search.
  name: Amazon QuickSight Quicksight Search API
  phrasing_intents:
  - id: SearchActionConnectors
    intent: Search action connectors
    question: Which action connectors exist in my QuickSight account?
  - id: SearchAgents
    intent: Search agents
    question: What agents are registered in my QuickSight account?
  - id: SearchAnalyses
    intent: Search analyses
    question: Which analyses belong to a particular user?
  - id: SearchApps
    intent: Search apps
    question: Which apps exist in my QuickSight account?
  - id: SearchDashboards
    intent: Search dashboards
    question: Which dashboards belong to a specific user?
  - id: SearchDataSets
    intent: Search datasets
    question: Which datasets exist in my QuickSight account?
  - id: SearchDataSources
    intent: Search data sources
    question: Which data sources exist in my QuickSight account?
  - id: SearchFolders
    intent: Search subfolders
    question: Which subfolders sit under a given folder?
  phrasing_ops: 12
  slug: amazon-quicksight-search-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Spaces API from Amazon QuickSight — 2 operation(s) for quicksight spaces.
  name: Amazon QuickSight Quicksight Spaces API
  phrasing_intents:
  - id: CreateSpace
    intent: Create a QuickSight space
    question: How do I create a new space to organize my QuickSight assets?
  - id: ListSpaces
    intent: List QuickSight spaces
    question: Which QuickSight spaces exist in my AWS account?
  - id: DeleteSpace
    intent: Delete a QuickSight space
    question: How do I delete a QuickSight space I no longer use?
  - id: DescribeSpace
    intent: Describe a QuickSight space
    question: What are the details of a specific QuickSight space?
  - id: UpdateSpace
    intent: Update a QuickSight space
    question: Can I rename an existing QuickSight space?
  phrasing_ops: 5
  slug: amazon-quicksight-spaces-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Tags API from Amazon QuickSight — 1 operation(s) for quicksight tags.
  name: Amazon QuickSight Quicksight Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a QuickSight resource
    question: Which tags are assigned to a QuickSight dashboard or data source?
  - id: TagResource
    intent: Tag a QuickSight resource
    question: How do I tag a QuickSight dashboard so I can group it later?
  - id: UntagResource
    intent: Remove tags from a QuickSight resource
    question: How do I remove a tag from a QuickSight dashboard?
  phrasing_ops: 3
  slug: amazon-quicksight-tags-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Templates API from Amazon QuickSight — 2 operation(s) for quicksight templates.
  name: Amazon QuickSight Quicksight Templates API
  phrasing_intents:
  - id: CreateTemplate
    intent: Create a template from an analysis
    question: How do I create a template from an existing analysis?
  - id: DeleteTemplate
    intent: Delete a template
    question: How do I delete a template?
  - id: DescribeTemplate
    intent: Get a template's metadata
    question: What does a QuickSight template contain, like its name and source?
  - id: UpdateTemplate
    intent: Update a template from an analysis
    question: Can I update a template with a new analysis or another template?
  - id: ListTemplates
    intent: List templates in an account
    question: Which templates exist in my QuickSight account?
  phrasing_ops: 5
  slug: amazon-quicksight-templates-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Themes API from Amazon QuickSight — 2 operation(s) for quicksight themes.
  name: Amazon QuickSight Quicksight Themes API
  phrasing_intents:
  - id: CreateTheme
    intent: Create a theme
    question: How do I create a custom theme with my own colors?
  - id: DeleteTheme
    intent: Delete a theme
    question: How do I delete a theme?
  - id: DescribeTheme
    intent: Get a theme's configuration
    question: What color and layout settings does a theme use?
  - id: UpdateTheme
    intent: Update a theme's configuration
    question: How do I change the colors of a theme?
  - id: ListThemes
    intent: List themes in an account
    question: Which themes exist in my account?
  phrasing_ops: 5
  slug: amazon-quicksight-themes-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Topics API from Amazon QuickSight — 2 operation(s) for quicksight topics.
  name: Amazon QuickSight Quicksight Topics API
  phrasing_intents:
  - id: CreateTopic
    intent: Create a Q topic
    question: How do I create a new Q topic?
  - id: ListTopics
    intent: List Q topics in an account
    question: Which Q topics exist in my QuickSight account?
  - id: DeleteTopic
    intent: Delete a Q topic
    question: How do I delete a Q topic?
  - id: DescribeTopic
    intent: Describe a Q topic
    question: What does a particular Q topic contain?
  - id: UpdateTopic
    intent: Update a Q topic
    question: How do I change the custom instructions on an existing topic?
  phrasing_ops: 5
  slug: amazon-quicksight-topics-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Topicsv2 API from Amazon QuickSight — 2 operation(s) for quicksight topicsv2.
  name: Amazon QuickSight Quicksight Topicsv2 API
  phrasing_intents:
  - id: CreateTopicV2
    intent: Create a Q topic
    question: How do I create a new Q topic with custom instructions?
  - id: ListTopicsV2
    intent: List Q topics
    question: Which Q topics exist in my QuickSight account?
  - id: DeleteTopicV2
    intent: Delete a Q topic
    question: How do I delete a Q topic?
  - id: DescribeTopicV2
    intent: Describe a Q topic
    question: What is configured on a specific Q topic?
  - id: UpdateTopicV2
    intent: Update a Q topic
    question: How do I change the definition of an existing Q topic?
  phrasing_ops: 5
  slug: amazon-quicksight-topicsv2-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Users API from Amazon QuickSight — 2 operation(s) for quicksight users.
  name: Amazon QuickSight Quicksight Users API
  phrasing_intents:
  - id: DeleteUser
    intent: Delete a QuickSight user
    question: How do I remove a user from QuickSight?
  - id: DescribeUser
    intent: Look up a QuickSight user
    question: What role and email does a QuickSight user have?
  - id: UpdateUser
    intent: Change a QuickSight user's role or email
    question: How do I change a user's email or role?
  - id: ListUsers
    intent: List all QuickSight users
    question: Who are all the users in my QuickSight account?
  - id: RegisterUser
    intent: Register a user with QuickSight
    question: How do I add a new user to QuickSight?
  phrasing_ops: 5
  slug: amazon-quicksight-users-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Versions API from Amazon QuickSight — 4 operation(s) for quicksight versions.
  name: Amazon QuickSight Quicksight Versions API
  phrasing_intents:
  - id: ListDashboardVersions
    intent: List a dashboard's versions
    question: Which versions of a QuickSight dashboard exist?
  - id: ListTemplateVersions
    intent: List a template's versions
    question: What versions of a QuickSight template have been saved?
  - id: ListThemeVersions
    intent: List a theme's versions
    question: Which versions of a QuickSight theme have been created?
  - id: UpdateDashboardPublishedVersion
    intent: Publish a dashboard version
    question: How do I make a specific dashboard version the published one?
  phrasing_ops: 4
  slug: amazon-quicksight-versions-api
- baseURL: https://quicksight.amazonaws.com
  baseurl_source: declared
  description: The Quicksight Vpc Connections API from Amazon QuickSight — 2 operation(s) for quicksight vpc connections.
  name: Amazon QuickSight Quicksight Vpc Connections API
  phrasing_intents:
  - id: CreateVPCConnection
    intent: Create a VPC connection
    question: How do I connect QuickSight to a VPC so it can access data sources?
  - id: ListVPCConnections
    intent: List VPC connections
    question: Which VPC connections exist in my QuickSight account?
  - id: DeleteVPCConnection
    intent: Delete a VPC connection
    question: How do I remove a VPC connection I no longer use?
  - id: DescribeVPCConnection
    intent: Describe a VPC connection
    question: What subnets and security groups does a VPC connection use?
  - id: UpdateVPCConnection
    intent: Update a VPC connection
    question: Can I change the subnets or security groups on an existing VPC connection?
  phrasing_ops: 5
  slug: amazon-quicksight-vpc-connections-api
arazzos:
- description: Catalog the datasets and dashboards in an account and describe a sample dashboard.
  name: Amazon QuickSight Account BI Inventory
  slug: amazon-quicksight-account-bi-inventory-workflow
- description: List dashboards, describe one, and branch on whether its version failed to publish.
  name: Amazon QuickSight Audit Dashboard Publish Health
  slug: amazon-quicksight-audit-dashboard-publish-health-workflow
- description: List an account's datasets and branch on whether any use SPICE import mode.
  name: Amazon QuickSight Classify Datasets by Import Mode
  slug: amazon-quicksight-classify-datasets-by-import-mode-workflow
- description: List the dashboards in an account, then fetch the full detail for one of them.
  name: Amazon QuickSight Describe a Dashboard
  slug: amazon-quicksight-describe-dashboard-workflow
- description: Search the account dashboard list for a name match and describe the match.
  name: Amazon QuickSight Find a Dashboard by Name
  slug: amazon-quicksight-find-dashboard-by-name-workflow
- description: Repeatedly describe a dashboard until its version status settles, then branch.
  name: Amazon QuickSight Poll Dashboard Publish Status
  slug: amazon-quicksight-poll-dashboard-status-workflow
artifact_total: 266
collections:
- collection_type: postman
  name: Amazon QuickSight API
  slug: postman-amazon-quicksight
- collection_type: open
  name: Amazon QuickSight Dashboards API
  slug: open-amazon-quicksight-dashboards-api
- collection_type: open
  name: Amazon QuickSight Dashboards Datasets API
  slug: open-amazon-quicksight-datasets-api
- collection_type: open
  name: Amazon QuickSight API
  slug: open-amazon-quicksight
common:
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/rules/amazon-quicksight-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-quicksight-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/rules/amazon-quicksight-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-quicksight-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/rules/amazon-quicksight-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-quicksight-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/vocabulary/amazon-quicksight-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-quicksight-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/data-model/amazon-quicksight-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-quicksight-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/components/amazon-quicksight-components.yml
  title: ''
  type: Components
  url: components/amazon-quicksight-components.yml
- group: build
  href: https://artifacts.apis.io/amazon-quicksight/cli/amazon-quicksight-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-quicksight-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-quicksight/changelog/amazon-quicksight-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-quicksight-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/conventions/amazon-quicksight-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-quicksight-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/conventions/amazon-quicksight-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-quicksight-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/lifecycle/amazon-quicksight-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-quicksight-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/errors/amazon-quicksight-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-quicksight-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/conformance/amazon-quicksight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-quicksight-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-quicksight/llms/amazon-quicksight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-quicksight-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-quicksight/well-known/amazon-quicksight-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-quicksight-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-quicksight/well-known/amazon-quicksight-quicksight-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-quicksight-quicksight-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-quicksight/well-known/amazon-quicksight-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-quicksight-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-quicksight/hosts/amazon-quicksight-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-quicksight-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-quicksight/vendors/amazon-quicksight-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-quicksight-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-quicksight/packages/amazon-quicksight-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-quicksight-packages.yml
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
- group: auth
  href: https://artifacts.apis.io/amazon-quicksight/security/amazon-quicksight-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-quicksight-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/amazon-quicksight/rate-limits/amazon-quicksight-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-quicksight-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-quicksight/finops/amazon-quicksight-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-quicksight-finops.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-quicksight/plans/amazon-quicksight-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-quicksight-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/amazon-quicksight/capabilities/amazon-quicksight-capability-edges.yml
  title: Amazon QuickSight Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-quicksight-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/quicksight/
- group: agent
  href: https://artifacts.apis.io/amazon-quicksight/agentic-access/amazon-quicksight-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-quicksight-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-quicksight/security/amazon-quicksight-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-quicksight-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-quicksight/security/amazon-quicksight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-quicksight-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-quicksight/authentication/amazon-quicksight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-quicksight-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-quicksight/overview
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/arazzo/amazon-quicksight-account-bi-inventory-workflow.yml
  title: Amazon QuickSight Account BI Inventory
  type: Arazzo
  url: arazzo/amazon-quicksight-account-bi-inventory-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/arazzo/amazon-quicksight-audit-dashboard-publish-health-workflow.yml
  title: Amazon QuickSight Audit Dashboard Publish Health
  type: Arazzo
  url: arazzo/amazon-quicksight-audit-dashboard-publish-health-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/arazzo/amazon-quicksight-classify-datasets-by-import-mode-workflow.yml
  title: Amazon QuickSight Classify Datasets by Import Mode
  type: Arazzo
  url: arazzo/amazon-quicksight-classify-datasets-by-import-mode-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/arazzo/amazon-quicksight-describe-dashboard-workflow.yml
  title: Amazon QuickSight Describe a Dashboard
  type: Arazzo
  url: arazzo/amazon-quicksight-describe-dashboard-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/arazzo/amazon-quicksight-find-dashboard-by-name-workflow.yml
  title: Amazon QuickSight Find a Dashboard by Name
  type: Arazzo
  url: arazzo/amazon-quicksight-find-dashboard-by-name-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/arazzo/amazon-quicksight-poll-dashboard-status-workflow.yml
  title: Amazon QuickSight Poll Dashboard Publish Status
  type: Arazzo
  url: arazzo/amazon-quicksight-poll-dashboard-status-workflow.yml
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/business-intelligence/category/analytics/amazon-quicksight/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: start
  title: ''
  type: Portal
  url: https://quicksight.aws.amazon.com/
- group: build
  title: ''
  type: CLI
  url: https://docs.aws.amazon.com/cli/latest/reference/quicksight/
- group: build
  title: ''
  type: SDKs
  url: https://aws.amazon.com/tools/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aws.amazon.com/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/quicksight/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/quicksight/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/quicksight/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://aws.amazon.com/quicksight/getting-started/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/quicksight/faqs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-quicksight
- group: build
  title: ''
  type: CodeExamples
  url: https://docs.aws.amazon.com/code-library/latest/ug/quicksight_code_examples.html
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/json-ld/amazon-quicksight-openapi-dashboard-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-quicksight-openapi-dashboard-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/json-ld/amazon-quicksight-openapi-dashboard-summary-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-quicksight-openapi-dashboard-summary-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/json-ld/amazon-quicksight-openapi-data-set-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-quicksight-openapi-data-set-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/json-ld/amazon-quicksight-schema.json-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-quicksight-schema.json-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-quicksight/json-schema/amazon-quicksight-openapi-dashboard-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-quicksight-openapi-dashboard-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-quicksight/json-schema/amazon-quicksight-openapi-dashboard-summary-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-quicksight-openapi-dashboard-summary-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-quicksight/json-schema/amazon-quicksight-openapi-data-set-summary-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-quicksight-openapi-data-set-summary-schema.json
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/json-structure/amazon-quicksight-openapi-dashboard-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-quicksight-openapi-dashboard-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/json-structure/amazon-quicksight-openapi-dashboard-summary-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-quicksight-openapi-dashboard-summary-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/json-structure/amazon-quicksight-openapi-data-set-summary-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-quicksight-openapi-data-set-summary-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/json-structure/amazon-quicksight-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-quicksight-structure.json
- group: build
  href: https://artifacts.apis.io/amazon-quicksight/examples/amazon-quicksight-example.json
  title: ''
  type: Examples
  url: examples/amazon-quicksight-example.json
- group: build
  href: https://artifacts.apis.io/amazon-quicksight/examples/amazon-quicksight-openapi-dashboard-example.json
  title: ''
  type: Examples
  url: examples/amazon-quicksight-openapi-dashboard-example.json
- group: build
  href: https://artifacts.apis.io/amazon-quicksight/examples/amazon-quicksight-openapi-dashboard-summary-example.json
  title: ''
  type: Examples
  url: examples/amazon-quicksight-openapi-dashboard-summary-example.json
- group: build
  href: https://artifacts.apis.io/amazon-quicksight/examples/amazon-quicksight-openapi-data-set-summary-example.json
  title: ''
  type: Examples
  url: examples/amazon-quicksight-openapi-data-set-summary-example.json
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/rules/amazon-quicksight-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-quicksight-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-quicksight/vocabulary/amazon-quicksight-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-quicksight-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-quicksight/terms/amazon-quicksight-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-quicksight-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-quicksight/compliance/amazon-quicksight-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-quicksight-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-quicksight/eligibility/amazon-quicksight-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-quicksight-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-quicksight/ai-preferences/amazon-quicksight-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-quicksight-ai-preferences.yml
created: '2024-01-15'
description: Amazon QuickSight is a scalable, serverless, embeddable, machine learning-powered business intelligence service built for the cloud that enables you to create and publish interactive dashboards.
examples:
- key_count: 7
  name: Amazon QuickSight Example
  slug: amazon-quicksight-example
- key_count: 7
  name: Amazon QuickSight Openapi Dashboard Example
  slug: amazon-quicksight-openapi-dashboard-example
- key_count: 7
  name: Amazon QuickSight Openapi Dashboard Summary Example
  slug: amazon-quicksight-openapi-dashboard-summary-example
- key_count: 6
  name: Amazon QuickSight Openapi Data Set Summary Example
  slug: amazon-quicksight-openapi-data-set-summary-example
finops:
- has_sources: true
  method: derived
  name: Amazon QuickSight Finops
  primary_unit: user
  service_category: ''
  slug: amazon-quicksight-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
json_schemas:
- name: BatchDeleteKnowledgeBaseResponse
  property_count: 4
  slug: amazon-quicksight-batch-delete-knowledge-base-response
- name: CancelIngestionRequest
  property_count: 3
  slug: amazon-quicksight-cancel-ingestion-request
- name: CancelIngestionResponse
  property_count: 4
  slug: amazon-quicksight-cancel-ingestion-response
- name: CreateAccountCustomizationRequest
  property_count: 4
  slug: amazon-quicksight-create-account-customization-request
- name: CreateAccountCustomizationResponse
  property_count: 6
  slug: amazon-quicksight-create-account-customization-response
- name: CreateAccountSubscriptionRequest
  property_count: 19
  slug: amazon-quicksight-create-account-subscription-request
- name: CreateAccountSubscriptionResponse
  property_count: 3
  slug: amazon-quicksight-create-account-subscription-response
- name: CreateActionConnectorRequest
  property_count: 9
  slug: amazon-quicksight-create-action-connector-request
- name: CreateActionConnectorResponse
  property_count: 5
  slug: amazon-quicksight-create-action-connector-response
- name: CreateAgentRequest
  property_count: 11
  slug: amazon-quicksight-create-agent-request
- name: CreateAgentResponse
  property_count: 5
  slug: amazon-quicksight-create-agent-response
- name: CreateAnalysisRequest
  property_count: 11
  slug: amazon-quicksight-create-analysis-request
- name: CreateAnalysisResponse
  property_count: 5
  slug: amazon-quicksight-create-analysis-response
- name: CreateApprovalPolicyRequest
  property_count: 7
  slug: amazon-quicksight-create-approval-policy-request
- name: CreateBrandRequest
  property_count: 4
  slug: amazon-quicksight-create-brand-request
- name: CreateBrandResponse
  property_count: 3
  slug: amazon-quicksight-create-brand-response
- name: CreateCustomPermissionsRequest
  property_count: 5
  slug: amazon-quicksight-create-custom-permissions-request
- name: CreateDataSourceRequest
  property_count: 11
  slug: amazon-quicksight-create-data-source-request
- name: CreateDataSourceResponse
  property_count: 5
  slug: amazon-quicksight-create-data-source-response
- name: CreateDlpSettingRequest
  property_count: 8
  slug: amazon-quicksight-create-dlp-setting-request
- name: CreateDlpSettingResponse
  property_count: 3
  slug: amazon-quicksight-create-dlp-setting-response
- name: CreateFlowRequest
  property_count: 6
  slug: amazon-quicksight-create-flow-request
- name: CreateFolderRequest
  property_count: 8
  slug: amazon-quicksight-create-folder-request
- name: CreateFolderResponse
  property_count: 4
  slug: amazon-quicksight-create-folder-response
- name: CreateGroupMembershipRequest
  property_count: 4
  slug: amazon-quicksight-create-group-membership-request
- name: CreateGroupRequest
  property_count: 4
  slug: amazon-quicksight-create-group-request
- name: CreateIAMPolicyAssignmentRequest
  property_count: 6
  slug: amazon-quicksight-create-iampolicy-assignment-request
- name: CreateIAMPolicyAssignmentResponse
  property_count: 7
  slug: amazon-quicksight-create-iampolicy-assignment-response
- name: CreateIngestionRequest
  property_count: 4
  slug: amazon-quicksight-create-ingestion-request
- name: CreateIngestionResponse
  property_count: 5
  slug: amazon-quicksight-create-ingestion-response
- name: CreateKnowledgeBaseRequest
  property_count: 11
  slug: amazon-quicksight-create-knowledge-base-request
- name: CreateKnowledgeBaseResponse
  property_count: 5
  slug: amazon-quicksight-create-knowledge-base-response
- name: CreateNamespaceRequest
  property_count: 4
  slug: amazon-quicksight-create-namespace-request
- name: CreateNamespaceResponse
  property_count: 7
  slug: amazon-quicksight-create-namespace-response
- name: CreateOAuthClientApplicationRequest
  property_count: 12
  slug: amazon-quicksight-create-oauth-client-application-request
- name: CreateOAuthClientApplicationResponse
  property_count: 5
  slug: amazon-quicksight-create-oauth-client-application-response
- name: CreateRoleMembershipRequest
  property_count: 4
  slug: amazon-quicksight-create-role-membership-request
- name: CreateTemplateAliasRequest
  property_count: 4
  slug: amazon-quicksight-create-template-alias-request
- name: CreateThemeAliasRequest
  property_count: 4
  slug: amazon-quicksight-create-theme-alias-request
- name: DeleteAccountSubscriptionResponse
  property_count: 2
  slug: amazon-quicksight-delete-account-subscription-response
- name: DeleteAnalysisRequest
  property_count: 4
  slug: amazon-quicksight-delete-analysis-request
- name: DeleteAnalysisResponse
  property_count: 5
  slug: amazon-quicksight-delete-analysis-response
- name: DeleteAppRequest
  property_count: 2
  slug: amazon-quicksight-delete-app-request
- name: DeleteAppResponse
  property_count: 1
  slug: amazon-quicksight-delete-app-response
- name: DeleteBrandAssignmentRequest
  property_count: 1
  slug: amazon-quicksight-delete-brand-assignment-request
- name: DeleteBrandAssignmentResponse
  property_count: 1
  slug: amazon-quicksight-delete-brand-assignment-response
- name: DeleteDataSourceResponse
  property_count: 4
  slug: amazon-quicksight-delete-data-source-response
- name: DeleteDefaultQBusinessApplicationRequest
  property_count: 2
  slug: amazon-quicksight-delete-default-qbusiness-application-request
- name: DeleteDefaultQBusinessApplicationResponse
  property_count: 2
  slug: amazon-quicksight-delete-default-qbusiness-application-response
- name: DeleteDlpSettingResponse
  property_count: 3
  slug: amazon-quicksight-delete-dlp-setting-response
- name: DeleteGroupMembershipRequest
  property_count: 4
  slug: amazon-quicksight-delete-group-membership-request
- name: DeleteGroupRequest
  property_count: 3
  slug: amazon-quicksight-delete-group-request
- name: DeleteIdentityPropagationConfigRequest
  property_count: 2
  slug: amazon-quicksight-delete-identity-propagation-config-request
- name: DeleteIdentityPropagationConfigResponse
  property_count: 2
  slug: amazon-quicksight-delete-identity-propagation-config-response
- name: DeleteNamespaceRequest
  property_count: 2
  slug: amazon-quicksight-delete-namespace-request
- name: DeleteNamespaceResponse
  property_count: 2
  slug: amazon-quicksight-delete-namespace-response
- name: DeleteOAuthClientApplicationResponse
  property_count: 4
  slug: amazon-quicksight-delete-oauth-client-application-response
- name: DeleteRoleCustomPermissionRequest
  property_count: 3
  slug: amazon-quicksight-delete-role-custom-permission-request
- name: DeleteRoleMembershipRequest
  property_count: 4
  slug: amazon-quicksight-delete-role-membership-request
- name: DeleteTemplateAliasRequest
  property_count: 3
  slug: amazon-quicksight-delete-template-alias-request
- name: DeleteUserCustomPermissionRequest
  property_count: 3
  slug: amazon-quicksight-delete-user-custom-permission-request
- name: DescribeAccountCustomizationRequest
  property_count: 3
  slug: amazon-quicksight-describe-account-customization-request
- name: DescribeAccountCustomizationResponse
  property_count: 6
  slug: amazon-quicksight-describe-account-customization-response
- name: DescribeAccountSubscriptionResponse
  property_count: 3
  slug: amazon-quicksight-describe-account-subscription-response
- name: DescribeAnalysisDefinitionRequest
  property_count: 2
  slug: amazon-quicksight-describe-analysis-definition-request
- name: DescribeAnalysisDefinitionResponse
  property_count: 8
  slug: amazon-quicksight-describe-analysis-definition-response
- name: DescribeAppRequest
  property_count: 2
  slug: amazon-quicksight-describe-app-request
- name: DescribeAppResponse
  property_count: 2
  slug: amazon-quicksight-describe-app-response
- name: DescribeAssetBundleExportJobRequest
  property_count: 2
  slug: amazon-quicksight-describe-asset-bundle-export-job-request
- name: DescribeAssetBundleExportJobResponse
  property_count: 19
  slug: amazon-quicksight-describe-asset-bundle-export-job-response
- name: DescribeAssetBundleImportJobRequest
  property_count: 2
  slug: amazon-quicksight-describe-asset-bundle-import-job-request
- name: DescribeAssetBundleImportJobResponse
  property_count: 16
  slug: amazon-quicksight-describe-asset-bundle-import-job-response
- name: DescribeAutomationJobResponse
  property_count: 8
  slug: amazon-quicksight-describe-automation-job-response
- name: DescribeBrandAssignmentRequest
  property_count: 1
  slug: amazon-quicksight-describe-brand-assignment-request
- name: DescribeBrandAssignmentResponse
  property_count: 2
  slug: amazon-quicksight-describe-brand-assignment-response
- name: DescribeBrandRequest
  property_count: 3
  slug: amazon-quicksight-describe-brand-request
- name: DescribeDashboardDefinitionRequest
  property_count: 4
  slug: amazon-quicksight-describe-dashboard-definition-request
- name: DescribeDashboardDefinitionResponse
  property_count: 9
  slug: amazon-quicksight-describe-dashboard-definition-response
- name: DescribeDashboardSnapshotJobResponse
  property_count: 11
  slug: amazon-quicksight-describe-dashboard-snapshot-job-response
- name: DescribeDefaultQBusinessApplicationRequest
  property_count: 2
  slug: amazon-quicksight-describe-default-qbusiness-application-request
- name: DescribeDefaultQBusinessApplicationResponse
  property_count: 3
  slug: amazon-quicksight-describe-default-qbusiness-application-response
- name: DescribeFlowRequest
  property_count: 3
  slug: amazon-quicksight-describe-flow-request
- name: DescribeGroupRequest
  property_count: 3
  slug: amazon-quicksight-describe-group-request
- name: DescribeNamespaceRequest
  property_count: 2
  slug: amazon-quicksight-describe-namespace-request
- name: DescribeNamespaceResponse
  property_count: 3
  slug: amazon-quicksight-describe-namespace-response
- name: DescribeRoleCustomPermissionRequest
  property_count: 3
  slug: amazon-quicksight-describe-role-custom-permission-request
- name: DescribeTemplateAliasRequest
  property_count: 3
  slug: amazon-quicksight-describe-template-alias-request
- name: DescribeTemplateDefinitionRequest
  property_count: 4
  slug: amazon-quicksight-describe-template-definition-request
- name: DescribeTemplateDefinitionResponse
  property_count: 8
  slug: amazon-quicksight-describe-template-definition-response
- name: GenerateEmbedUrlForAnonymousUserRequest
  property_count: 7
  slug: amazon-quicksight-generate-embed-url-for-anonymous-user-request
- name: GenerateEmbedUrlForAnonymousUserResponse
  property_count: 4
  slug: amazon-quicksight-generate-embed-url-for-anonymous-user-response
- name: GenerateEmbedUrlForRegisteredUserRequest
  property_count: 5
  slug: amazon-quicksight-generate-embed-url-for-registered-user-request
- name: GenerateEmbedUrlForRegisteredUserWithIdentityRequest
  property_count: 4
  slug: amazon-quicksight-generate-embed-url-for-registered-user-with-identity-request
- name: GetDashboardEmbedUrlRequest
  property_count: 10
  slug: amazon-quicksight-get-dashboard-embed-url-request
- name: GetDashboardEmbedUrlResponse
  property_count: 3
  slug: amazon-quicksight-get-dashboard-embed-url-response
- name: GetFlowMetadataOutput
  property_count: 11
  slug: amazon-quicksight-get-flow-metadata-output
- name: GetIdentityContextRequest
  property_count: 5
  slug: amazon-quicksight-get-identity-context-request
- name: GetSessionEmbedUrlRequest
  property_count: 4
  slug: amazon-quicksight-get-session-embed-url-request
- name: ListActionConnectorsRequest
  property_count: 3
  slug: amazon-quicksight-list-action-connectors-request
- name: ListActionConnectorsResponse
  property_count: 4
  slug: amazon-quicksight-list-action-connectors-response
- name: ListAgentsRequest
  property_count: 3
  slug: amazon-quicksight-list-agents-request
- name: ListAgentsResponse
  property_count: 3
  slug: amazon-quicksight-list-agents-response
- name: ListApprovalPoliciesRequest
  property_count: 2
  slug: amazon-quicksight-list-approval-policies-request
- name: ListApprovalPoliciesResponse
  property_count: 2
  slug: amazon-quicksight-list-approval-policies-response
- name: ListAppsRequest
  property_count: 3
  slug: amazon-quicksight-list-apps-request
- name: ListAppsResponse
  property_count: 3
  slug: amazon-quicksight-list-apps-response
- name: ListAssetBundleExportJobsRequest
  property_count: 3
  slug: amazon-quicksight-list-asset-bundle-export-jobs-request
- name: ListAssetBundleExportJobsResponse
  property_count: 4
  slug: amazon-quicksight-list-asset-bundle-export-jobs-response
- name: ListAssetBundleImportJobsRequest
  property_count: 3
  slug: amazon-quicksight-list-asset-bundle-import-jobs-request
- name: ListAssetBundleImportJobsResponse
  property_count: 4
  slug: amazon-quicksight-list-asset-bundle-import-jobs-response
- name: ListBrandsRequest
  property_count: 3
  slug: amazon-quicksight-list-brands-request
- name: ListBrandsResponse
  property_count: 2
  slug: amazon-quicksight-list-brands-response
- name: ListCustomPermissionsResponse
  property_count: 4
  slug: amazon-quicksight-list-custom-permissions-response
- name: ListDataSourcesResponse
  property_count: 4
  slug: amazon-quicksight-list-data-sources-response
- name: ListDlpSettingsRequest
  property_count: 3
  slug: amazon-quicksight-list-dlp-settings-request
- name: ListDlpSettingsResponse
  property_count: 3
  slug: amazon-quicksight-list-dlp-settings-response
- name: ListFlowsOutput
  property_count: 4
  slug: amazon-quicksight-list-flows-output
- name: ListFoldersForResourceRequest
  property_count: 4
  slug: amazon-quicksight-list-folders-for-resource-request
- name: ListFoldersForResourceResponse
  property_count: 4
  slug: amazon-quicksight-list-folders-for-resource-response
- name: ListFoldersRequest
  property_count: 3
  slug: amazon-quicksight-list-folders-request
- name: ListFoldersResponse
  property_count: 4
  slug: amazon-quicksight-list-folders-response
- name: ListGroupMembershipsRequest
  property_count: 5
  slug: amazon-quicksight-list-group-memberships-request
- name: ListGroupsRequest
  property_count: 4
  slug: amazon-quicksight-list-groups-request
- name: ListIAMPolicyAssignmentsForUserRequest
  property_count: 5
  slug: amazon-quicksight-list-iampolicy-assignments-for-user-request
- name: ListIAMPolicyAssignmentsRequest
  property_count: 5
  slug: amazon-quicksight-list-iampolicy-assignments-request
- name: ListIdentityPropagationConfigsRequest
  property_count: 3
  slug: amazon-quicksight-list-identity-propagation-configs-request
- name: ListIdentityPropagationConfigsResponse
  property_count: 4
  slug: amazon-quicksight-list-identity-propagation-configs-response
- name: ListIngestionsRequest
  property_count: 4
  slug: amazon-quicksight-list-ingestions-request
- name: ListIngestionsResponse
  property_count: 4
  slug: amazon-quicksight-list-ingestions-response
- name: ListKnowledgeBasesResponse
  property_count: 4
  slug: amazon-quicksight-list-knowledge-bases-response
- name: ListNamespacesRequest
  property_count: 3
  slug: amazon-quicksight-list-namespaces-request
- name: ListNamespacesResponse
  property_count: 4
  slug: amazon-quicksight-list-namespaces-response
- name: ListOAuthClientApplicationsResponse
  property_count: 4
  slug: amazon-quicksight-list-oauth-client-applications-response
- name: ListRoleMembershipsRequest
  property_count: 5
  slug: amazon-quicksight-list-role-memberships-request
- name: ListUserGroupsRequest
  property_count: 5
  slug: amazon-quicksight-list-user-groups-request
- name: Dashboard
  property_count: 7
  slug: amazon-quicksight-openapi-dashboard
- name: DashboardSummary
  property_count: 7
  slug: amazon-quicksight-openapi-dashboard-summary
- name: DataSetSummary
  property_count: 6
  slug: amazon-quicksight-openapi-data-set-summary
- name: Amazon QuickSight Dashboard Definition
  property_count: 7
  slug: amazon-quicksight
- name: SearchFlowsInput
  property_count: 4
  slug: amazon-quicksight-search-flows-input
- name: SearchFlowsOutput
  property_count: 4
  slug: amazon-quicksight-search-flows-output
- name: StartAssetBundleExportJobRequest
  property_count: 11
  slug: amazon-quicksight-start-asset-bundle-export-job-request
- name: StartAssetBundleExportJobResponse
  property_count: 4
  slug: amazon-quicksight-start-asset-bundle-export-job-response
- name: StartAssetBundleImportJobRequest
  property_count: 8
  slug: amazon-quicksight-start-asset-bundle-import-job-request
- name: StartAssetBundleImportJobResponse
  property_count: 4
  slug: amazon-quicksight-start-asset-bundle-import-job-response
- name: UpdateAccountCustomPermissionRequest
  property_count: 2
  slug: amazon-quicksight-update-account-custom-permission-request
- name: UpdateAccountCustomizationRequest
  property_count: 3
  slug: amazon-quicksight-update-account-customization-request
- name: UpdateAccountCustomizationResponse
  property_count: 6
  slug: amazon-quicksight-update-account-customization-response
- name: UpdateActionConnectorRequest
  property_count: 6
  slug: amazon-quicksight-update-action-connector-request
- name: UpdateActionConnectorResponse
  property_count: 5
  slug: amazon-quicksight-update-action-connector-response
- name: UpdateAgentRequest
  property_count: 12
  slug: amazon-quicksight-update-agent-request
- name: UpdateAgentResponse
  property_count: 8
  slug: amazon-quicksight-update-agent-response
- name: UpdateAnalysisPermissionsRequest
  property_count: 4
  slug: amazon-quicksight-update-analysis-permissions-request
- name: UpdateAnalysisRequest
  property_count: 8
  slug: amazon-quicksight-update-analysis-request
- name: UpdateAnalysisResponse
  property_count: 5
  slug: amazon-quicksight-update-analysis-response
- name: UpdateAppPermissionsRequest
  property_count: 5
  slug: amazon-quicksight-update-app-permissions-request
- name: UpdateApprovalPolicyRequest
  property_count: 7
  slug: amazon-quicksight-update-approval-policy-request
- name: UpdateBrandAssignmentRequest
  property_count: 2
  slug: amazon-quicksight-update-brand-assignment-request
- name: UpdateBrandAssignmentResponse
  property_count: 2
  slug: amazon-quicksight-update-brand-assignment-response
- name: UpdateBrandRequest
  property_count: 3
  slug: amazon-quicksight-update-brand-request
- name: UpdateDashboardPermissionsRequest
  property_count: 6
  slug: amazon-quicksight-update-dashboard-permissions-request
- name: UpdateDataSourceRequest
  property_count: 7
  slug: amazon-quicksight-update-data-source-request
- name: UpdateDataSourceResponse
  property_count: 5
  slug: amazon-quicksight-update-data-source-response
- name: UpdateDefaultQBusinessApplicationRequest
  property_count: 3
  slug: amazon-quicksight-update-default-qbusiness-application-request
- name: UpdateDefaultQBusinessApplicationResponse
  property_count: 2
  slug: amazon-quicksight-update-default-qbusiness-application-response
- name: UpdateDlpSettingRequest
  property_count: 7
  slug: amazon-quicksight-update-dlp-setting-request
- name: UpdateFlowRequest
  property_count: 6
  slug: amazon-quicksight-update-flow-request
- name: UpdateFolderPermissionsRequest
  property_count: 4
  slug: amazon-quicksight-update-folder-permissions-request
- name: UpdateGroupRequest
  property_count: 4
  slug: amazon-quicksight-update-group-request
- name: UpdateIAMPolicyAssignmentRequest
  property_count: 6
  slug: amazon-quicksight-update-iampolicy-assignment-request
- name: UpdateIAMPolicyAssignmentResponse
  property_count: 7
  slug: amazon-quicksight-update-iampolicy-assignment-response
- name: UpdateIdentityPropagationConfigRequest
  property_count: 3
  slug: amazon-quicksight-update-identity-propagation-config-request
- name: UpdateIdentityPropagationConfigResponse
  property_count: 2
  slug: amazon-quicksight-update-identity-propagation-config-response
- name: UpdateKnowledgeBaseRequest
  property_count: 8
  slug: amazon-quicksight-update-knowledge-base-request
- name: UpdateKnowledgeBaseResponse
  property_count: 4
  slug: amazon-quicksight-update-knowledge-base-response
- name: UpdateOAuthClientApplicationRequest
  property_count: 10
  slug: amazon-quicksight-update-oauth-client-application-request
- name: UpdateOAuthClientApplicationResponse
  property_count: 5
  slug: amazon-quicksight-update-oauth-client-application-response
- name: UpdateResourcePermissionsRequest
  property_count: 3
  slug: amazon-quicksight-update-resource-permissions-request
- name: UpdateRoleCustomPermissionRequest
  property_count: 4
  slug: amazon-quicksight-update-role-custom-permission-request
- name: UpdateTemplateAliasRequest
  property_count: 4
  slug: amazon-quicksight-update-template-alias-request
- name: UpdateThemeAliasRequest
  property_count: 4
  slug: amazon-quicksight-update-theme-alias-request
- name: UpdateTopicPermissionsRequest
  property_count: 4
  slug: amazon-quicksight-update-topic-permissions-request
- name: UpdateTopicPermissionsV2Request
  property_count: 4
  slug: amazon-quicksight-update-topic-permissions-v2-request
- name: UpdateUserCustomPermissionRequest
  property_count: 4
  slug: amazon-quicksight-update-user-custom-permission-request
json_structures:
- name: Amazon QuickSight Openapi Dashboard Structure
  property_count: 7
  slug: amazon-quicksight-openapi-dashboard-structure
- name: Amazon QuickSight Openapi Dashboard Summary Structure
  property_count: 7
  slug: amazon-quicksight-openapi-dashboard-summary-structure
- name: Amazon QuickSight Openapi Data Set Summary Structure
  property_count: 6
  slug: amazon-quicksight-openapi-data-set-summary-structure
- name: Amazon QuickSight Structure
  property_count: 7
  slug: amazon-quicksight-structure
jsonld:
- class_count: 0
  name: Amazon Quicksight Context
  property_count: 5
  slug: amazon-quicksight-context
- class_count: 1
  name: Amazon Quicksight Openapi Dashboard Context
  property_count: 9
  slug: amazon-quicksight-openapi-dashboard-context
- class_count: 1
  name: Amazon Quicksight Openapi Dashboard Summary Context
  property_count: 7
  slug: amazon-quicksight-openapi-dashboard-summary-context
- class_count: 1
  name: Amazon Quicksight Openapi Data Set Context
  property_count: 6
  slug: amazon-quicksight-openapi-data-set-context
- class_count: 1
  name: Amazon Quicksight Schema.Json Context
  property_count: 7
  slug: amazon-quicksight-schema.json-context
layout: provider
modified: '2026-09-16'
name: Amazon QuickSight
nav: Providers
network: true
overview: 'Amazon QuickSight is listed with 47 APIs on the [APIs.io](https://apis.io/) network, including Dashboards API, Datasets API, Quicksight Account API, and 44 more. Tagged areas include Analytics, Amazon Web Services, Business Intelligence, Dashboards, and Machine Learning.


  The Amazon QuickSight catalog on APIs.io includes 5 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon QuickSight''s developer surface includes CLI, changelog, signup flow, sandbox, authentication, engineering blog, support, and 74 more developer resources.'
plans:
- name: Amazon QuickSight Plans Pricing
  plan_count: 24
  slug: amazon-quicksight-plans-pricing
- name: Amazon QuickSight Price Estimates
  plan_count: 0
  slug: amazon-quicksight-price-estimates
random_paper: 15
rate_limits:
- limit_count: 5
  name: Amazon QuickSight Rate Limits
  slug: amazon-quicksight-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Amazon QuickSight — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: amazon-quicksight-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Amazon QuickSight API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 3
  slug: amazon-quicksight-rules
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Amazon QuickSight API Rules
  rule_count: 25
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 16
  slug: amazon-quicksight-spectral-rules
score:
  band: exemplar
  composite: 77.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 74.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.64
  coverage:
    artifact_dirs: 49
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 84.4
    developer_ergonomics: 80.2
    discoverability: 82.1
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 77.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 47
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
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-quicksight/amazon-quicksight-2026-06-20T171805.png
security:
- kind: authentication
  name: Amazon QuickSight Authentication
  slug: amazon-quicksight-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon QuickSight Domain Security
  slug: amazon-quicksight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon QuickSight Vulnerability Disclosure
  slug: amazon-quicksight-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon QuickSight Trust Center
  slug: amazon-quicksight-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-quicksight
tags:
- Analytics
- Amazon Web Services
- Business Intelligence
- Dashboards
- Machine Learning
- Reporting
- Visualization
- Data Visualization
website: https://aws.amazon.com/quicksight/
---
