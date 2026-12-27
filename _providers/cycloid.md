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
    mcp_registry_listing: listed
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 182
  human_in_the_loop: 4
  name: Cycloid Agentic Access
  operation_count: 365
  slug: cycloid-agentic-access
  summary_line: 365 operations · 182 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Manage organizations, members, teams, and events.
  name: Cycloid Organizations API
  phrasing_intents:
  - id: getOrgs
    intent: List organizations I can access
    question: Which organizations does my user have access to?
  - id: createOrg
    intent: Create an organization
    question: How do I create a new organization as its owner?
  - id: getOrg
    intent: Get an organization's details
    question: What are the details of a given organization?
  - id: updateOrg
    intent: Update an organization's settings
    question: How do I change an organization's name or MFA setting?
  - id: deleteOrg
    intent: Delete an organization
    question: How do I delete an organization?
  - id: getAncestors
    intent: List an organization's ancestors
    question: Which parent organizations sit above a given organization?
  - id: getRepoBranches
    intent: List the branches of a repository
    question: What branches exist in a Git repository?
  - id: canDo
    intent: Check if I can perform an action
    question: Can the current user perform a specific action on a resource?
  phrasing_ops: 18
  slug: cycloid-organizations-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Instance administration, available on the root organization to its admins only.
  name: Cycloid Admin API
  phrasing_intents:
  - id: listUsers
    intent: List all users in the instance
    question: Which users exist in the Cycloid instance, including unaffiliated ones?
  - id: deleteUser
    intent: Delete a user from the instance
    question: How do I remove a user from the instance, including one without an organization?
  phrasing_ops: 2
  slug: cycloid-admin-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Appearance API from Cycloid — 2 operation(s) for appearance.
  name: Cycloid Appearance API
  phrasing_intents:
  - id: getDefaultAppearance
    intent: Get the platform's default appearance
    question: What default appearance settings does the platform ship with?
  - id: getActiveAppearance
    intent: Get an organization's active appearance
    question: What appearance is currently active for my organization?
  phrasing_ops: 2
  slug: cycloid-appearance-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Authentications API from Cycloid — 2 operation(s) for authentications.
  name: Cycloid Authentications API
  phrasing_intents:
  - id: listDefaultAuthentications
    intent: List default authentications
    question: Which default authentications are available in my root organization?
  - id: listOrganizationDefaultAuthentications
    intent: List an organization's default authentications
    question: What default authentications does a specific organization have?
  phrasing_ops: 2
  slug: cycloid-authentications-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Cloud providers API from Cycloid — 1 operation(s) for cloud providers.
  name: Cycloid Cloud providers API
  phrasing_intents:
  - id: getCloudProviders
    intent: List cloud providers for an organization
    question: Which cloud providers are configured for my organization?
  phrasing_ops: 1
  slug: cycloid-cloud-providers-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Code Generation API from Cycloid — 8 operation(s) for code generation.
  name: Cycloid Code Generation API
  phrasing_intents:
  - id: terraformJSONToHCL
    intent: Convert Terraform JSON to HCL
    question: How do I turn a JSON configuration into HCL for my Terraform setup?
  - id: getTerraformProviders
    intent: List Terraform providers
    question: Which Terraform providers are available in my organization?
  - id: getTerraformProvider
    intent: Get a Terraform provider
    question: What does a specific Terraform provider return?
  - id: getTerraformProviderDataSources
    intent: List a Terraform provider's data sources
    question: What data sources does a Terraform provider support?
  - id: getTerraformProviderDataSource
    intent: Get a Terraform provider data source
    question: What does a specific Terraform data source return?
  - id: getTerraformProviderResources
    intent: List a Terraform provider's resources
    question: Which resources does a Terraform provider support?
  - id: getTerraformProviderResource
    intent: Get a Terraform provider resource
    question: What does a specific Terraform resource return?
  - id: terraformValidate
    intent: Validate a Terraform configuration
    question: How do I check that a Terraform configuration is valid before applying it?
  phrasing_ops: 8
  slug: cycloid-code-generation-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations on the resources of a pipeline in a component
  name: Cycloid Component Pipeline Resources API
  phrasing_intents:
  - id: getPipelineResources
    intent: List resources in a pipeline
    question: What resources are defined in a pipeline?
  - id: getResource
    intent: Get one resource in a pipeline
    question: How do I read a single resource definition from a pipeline?
  - id: checkResource
    intent: Trigger a check on a pipeline resource
    question: How do I re-run a check on a resource in a pipeline?
  - id: resourceSetPinComment
    intent: Pin a comment on a pipeline resource
    question: How do I pin a comment on a resource in a pipeline?
  - id: unpinResource
    intent: Unpin a resource in a pipeline
    question: How do I unpin a resource from a pipeline?
  phrasing_ops: 5
  slug: cycloid-component-pipeline-resources-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations on the versions of a resource in a pipeline
  name: Cycloid Component Pipeline Resources Versions API
  phrasing_intents:
  - id: getResourceVersions
    intent: List versions of a pipeline resource
    question: Which versions of a resource have been used in a pipeline?
  - id: disableResourceVersion
    intent: Disable a resource version
    question: How do I stop a pipeline from using a specific resource version?
  - id: enableResourceVersion
    intent: Enable a disabled resource version
    question: How do I re-enable a resource version I disabled?
  - id: getBuildsWithVersionAsInput
    intent: List builds that used a resource version as input
    question: Which builds consumed a given resource version as input?
  - id: getBuildsWithVersionAsOutput
    intent: List builds that used a resource version as output
    question: Which builds produced a given resource version as output?
  - id: pinResourceVersion
    intent: Pin a resource version
    question: How do I lock a resource version so it isn't overridden?
  phrasing_ops: 6
  slug: cycloid-component-pipeline-resources-versions-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations on the pipelines of a component
  name: Cycloid Component pipelines API
  phrasing_intents:
  - id: getComponentPipelines
    intent: List a component's pipelines
    question: Which pipelines are configured on a component in my project?
  - id: createPipeline
    intent: Create a pipeline on a component
    question: How do I add a new pipeline to a component?
  - id: getPipeline
    intent: Get a component pipeline
    question: What does a specific pipeline on a component look like?
  - id: updatePipeline
    intent: Update a component pipeline
    question: How do I change the configuration of an existing component pipeline?
  - id: deletePipeline
    intent: Delete a component pipeline
    question: How do I remove a pipeline from a component?
  - id: getPipelineConfig
    intent: Get a component pipeline's YAML config
    question: Where can I see the raw YAML of a component pipeline?
  - id: diffPipeline
    intent: Diff a component pipeline config against git
    question: How do I see what a pipeline would change if I pushed it to git?
  - id: pausePipeline
    intent: Pause a component pipeline
    question: How do I temporarily stop a component pipeline from running?
  phrasing_ops: 12
  slug: cycloid-component-pipelines-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations on the jobs of a pipeline in a component
  name: Cycloid Component Pipelines Jobs API
  phrasing_intents:
  - id: getJobs
    intent: List jobs in a component pipeline
    question: What jobs are running in a component's pipeline?
  - id: getJob
    intent: Get a component pipeline job
    question: How do I see the status of one job in a component pipeline?
  - id: pauseJob
    intent: Pause a component pipeline job
    question: How do I temporarily stop a job in a component pipeline?
  - id: clearTaskCache
    intent: Clear a step's cache in a component pipeline job
    question: How do I clear cached data for one step of a component pipeline job?
  - id: unpauseJob
    intent: Resume a paused component pipeline job
    question: How do I restart a job I paused in a component pipeline?
  phrasing_ops: 5
  slug: cycloid-component-pipelines-jobs-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations on the builds of a job in a pipeline
  name: Cycloid Component Pipelines Jobs Builds API
  phrasing_intents:
  - id: getBuildEvents
    intent: Get events for a component build
    question: What happened during a component build?
  - id: getBuilds
    intent: List a job's builds
    question: Which builds have run for a pipeline job?
  - id: createBuild
    intent: Start a new build for a job
    question: How do I kick off a fresh build of a pipeline job?
  - id: getBuild
    intent: Get a build's information
    question: What are the details of one build?
  - id: rerunBuild
    intent: Rerun a failed build
    question: How do I retry a build that failed?
  - id: abortBuild
    intent: Abort a running build
    question: How do I stop a build that is still running?
  - id: getBuildPlan
    intent: Get a build's execution plan
    question: What steps does a build plan to run?
  - id: getBuildPreparation
    intent: Get a build's preparation
    question: What was prepared before a build started?
  phrasing_ops: 9
  slug: cycloid-component-pipelines-jobs-builds-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations related to estimating cost of infrastructure.
  name: Cycloid Cost Estimation API
  phrasing_intents:
  - id: costEstimateTfPlan
    intent: Estimate the cost of a Terraform plan
    question: How much will a Terraform plan cost to run in my organization?
  - id: costEstimateForm
    intent: Estimate cost from a form input
    question: How do I estimate the cost of a stack using a form?
  phrasing_ops: 2
  slug: cycloid-cost-estimation-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  conformant_ops: 5
  description: Operation related to Cycloid's application.
  name: Cycloid Cycloid API
  phrasing_intents:
  - id: getCliDownload
    intent: Download the cy CLI for my OS and architecture
    question: How do I download the cy CLI for my operating system and CPU architecture?
  - id: getCliVersion
    intent: Get the cy CLI release manifest
    question: What version of the cy CLI is this backend on?
  - id: getConfig
    intent: Get the Cycloid configuration
    question: What configuration is Cycloid running with?
  - id: getCountries
    intent: List supported countries
    question: Which countries does Cycloid support?
  - id: getEventsActionsAndEntities
    intent: List events actions and entities
    question: Which actions and entities can I use in events?
  - id: getHealthCheck
    intent: Check internal service health
    question: Are Cycloid's internal services up?
  - id: getMetrics
    intent: Expose Prometheus metrics
    question: Where are the process, runtime and application metrics exposed?
  - id: getStatus
    intent: Get the status of all services
    question: Is Cycloid up overall?
  phrasing_ops: 10
  slug: cycloid-cycloid-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Environment pipelines API from Cycloid — 1 operation(s) for environment pipelines.
  name: Cycloid Environment pipelines API
  phrasing_intents:
  - id: getEnvironmentPipelines
    intent: List a project environment's pipelines
    question: Which pipelines are configured for a project environment?
  phrasing_ops: 1
  slug: cycloid-environment-pipelines-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization API keys API from Cycloid — 2 operation(s) for organization api keys.
  name: Cycloid Organization API keys API
  phrasing_intents:
  - id: getAPIKeys
    intent: List an organization's API keys
    question: Which API keys exist in my organization?
  - id: createAPIKey
    intent: Create an organization API key
    question: How do I create a new API key for my organization?
  - id: getAPIKey
    intent: Get an organization API key
    question: What rules and owner does a specific organization API key have?
  - id: updateAPIkey
    intent: Update an organization API key
    question: Can I change the name or owner of an existing organization API key?
  - id: deleteAPIKey
    intent: Delete an organization API key
    question: How do I revoke an organization API key?
  - id: createPersonalAPIKey
    intent: Create a personal API key
    question: Can I create a personal API key that inherits my own permissions?
  phrasing_ops: 6
  slug: cycloid-organization-api-keys-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Appearances API from Cycloid — 2 operation(s) for organization appearances.
  name: Cycloid Organization Appearances API
  phrasing_intents:
  - id: listAppearances
    intent: List an organization's branding appearances
    question: Which branding appearances are available in my organization?
  - id: createAppearance
    intent: Create a branding appearance
    question: How do I add a new branding appearance to an organization?
  - id: getAppearance
    intent: Get one branding appearance
    question: What are the settings of a specific appearance in my organization?
  - id: updateAppearance
    intent: Update a branding appearance
    question: How do I change the logo or color of an existing appearance?
  - id: deleteAppearance
    intent: Delete a branding appearance
    question: How do I remove a branding appearance from an organization?
  phrasing_ops: 5
  slug: cycloid-organization-appearances-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Authentications API from Cycloid — 2 operation(s) for organization authentications.
  name: Cycloid Organization Authentications API
  phrasing_intents:
  - id: listAuthentications
    intent: List an organization's authentications
    question: Which authentication methods are configured in my organization?
  - id: getAuthentication
    intent: Get one authentication type
    question: What configuration does a specific authentication type have in my organization?
  - id: updateAuthentication
    intent: Update an organization's authentication
    question: How do I change the configuration of an existing authentication?
  phrasing_ops: 3
  slug: cycloid-organization-authentications-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations on the children of an organization
  name: Cycloid Organization Children API
  phrasing_intents:
  - id: getChildren
    intent: List child organizations
    question: Which child organizations does the authenticated user have access to?
  - id: createChild
    intent: Create a child organization
    question: How do I create a child organization under my own?
  phrasing_ops: 2
  slug: cycloid-organization-children-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Cloud Accounts API from Cycloid — 7 operation(s) for organization cloud accounts.
  name: Cycloid Organization Cloud Accounts API
  phrasing_intents:
  - id: getCloudAccounts
    intent: List cloud accounts
    question: Which cloud accounts are connected to my organization?
  - id: createCloudAccount
    intent: Add a cloud account
    question: How do I connect a new cloud provider account to Cycloid?
  - id: createCloudAccountWithCredentials
    intent: Add a cloud account with its credential
    question: Can I create a cloud account and its access credential in one step?
  - id: getCloudAccount
    intent: Get a cloud account
    question: What provider and credential does a specific cloud account use?
  - id: updateCloudAccount
    intent: Relink a cloud account's credential
    question: How do I switch the credential a cloud account uses?
  - id: deleteCloudAccount
    intent: Delete a cloud account
    question: How do I disconnect and remove a cloud account?
  - id: updateCloudAccountFinops
    intent: Enable or disable FinOps for a cloud account
    question: How do I turn FinOps cost management on or off for a cloud account?
  - id: ingestCloudAccountFinops
    intent: Trigger a FinOps cost ingestion
    question: How do I force a FinOps cost import to run now?
  phrasing_ops: 10
  slug: cycloid-organization-cloud-accounts-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Cloud Cost Management Accounts API from Cycloid — 2 operation(s) for organization cloud cost management accounts.
  name: Cycloid Organization Cloud Cost Management Accounts API
  phrasing_intents:
  - id: getCloudCostManagementLinkedAccounts
    intent: List cloud provider accounts linked to a cost account
    question: Which cloud provider accounts are linked to my cloud cost management account?
  - id: updateCloudCostManagementLinkedAccount
    intent: Rename a linked cloud cost account
    question: Can I rename a linked account in Cloud Cost Management for a cloud provider?
  phrasing_ops: 2
  slug: cycloid-organization-cloud-cost-management-accounts-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Cloud Cost Management API from Cycloid — 1 operation(s) for organization cloud cost management.
  name: Cycloid Organization Cloud Cost Management API
  phrasing_intents:
  - id: getCloudCostManagementTags
    intent: List tags used in cloud cost records
    question: Which tags are used in my organization's cloud cost management records?
  phrasing_ops: 1
  slug: cycloid-organization-cloud-cost-management-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Cloud Cost Management Dashboard API from Cycloid — 1 operation(s) for organization cloud cost management dashboard.
  name: Cycloid Organization Cloud Cost Management Dashboard API
  phrasing_intents:
  - id: getCloudCostManagementDashboard
    intent: Get the cloud cost management dashboard
    question: How much did each cloud provider cost my organization this month?
  phrasing_ops: 1
  slug: cycloid-organization-cloud-cost-management-dashboard-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Cloud Cost Management filter vaules API from Cycloid — 1 operation(s) for organization cloud cost management filter vaules.
  name: Cycloid Organization Cloud Cost Management filter vaules API
  phrasing_intents:
  - id: getCloudCostManagementFilterVaules
    intent: Get filter values for cloud cost management
    question: Which cloud cost filter values can I choose from for my organization?
  phrasing_ops: 1
  slug: cycloid-organization-cloud-cost-management-filter-vaules-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Cloud Cost Management Projects Dashboard API from Cycloid — 1 operation(s) for organization cloud cost management projects dashboard.
  name: Cycloid Organization Cloud Cost Management Projects Dashboard API
  phrasing_intents:
  - id: getCloudCostManagementProjectsDashboard
    intent: Get the cloud cost dashboard by project
    question: How much did each cloud project cost this month?
  phrasing_ops: 1
  slug: cycloid-organization-cloud-cost-management-projects-dashboard-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Cloud Cost Management Provider Details API from Cycloid — 1 operation(s) for organization cloud cost management provider details.
  name: Cycloid Organization Cloud Cost Management Provider Details API
  phrasing_intents:
  - id: getCloudCostManagementProviderDetails
    intent: Get cloud cost histogram for a provider
    question: How much did a single cloud provider cost my organization last month?
  phrasing_ops: 1
  slug: cycloid-organization-cloud-cost-management-provider-details-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Cloud Cost Management Provider Histograms API from Cycloid — 2 operation(s) for organization cloud cost management provider histograms.
  name: Cycloid Organization Cloud Cost Management Provider Histograms API
  phrasing_intents:
  - id: getCloudCostManagementProviders
    intent: Get cloud cost histograms for all providers
    question: How much did my cloud spend total across all providers for a period?
  - id: getCloudCostManagementProvider
    intent: Get cloud cost histogram for one provider
    question: How much did a single cloud provider cost me last month?
  phrasing_ops: 2
  slug: cycloid-organization-cloud-cost-management-provider-histograms-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Cloud Cost Management Tag Mappings API from Cycloid — 1 operation(s) for organization cloud cost management tag mappings.
  name: Cycloid Organization Cloud Cost Management Tag Mappings API
  phrasing_intents:
  - id: getCloudCostManagementTagMapping
    intent: Get the cloud cost tag mapping
    question: What cloud cost tag mapping is set up for my organization?
  - id: putCloudCostManagementTagMapping
    intent: Set the cloud cost tag mapping
    question: How do I map cloud cost tags to components, environments and projects?
  phrasing_ops: 2
  slug: cycloid-organization-cloud-cost-management-tag-mappings-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations on the components of an organization
  name: Cycloid Organization components API
  phrasing_intents:
  - id: getOrganizationComponents
    intent: List components across an organization
    question: Which components exist across my whole organization?
  - id: getComponents
    intent: List components in an environment
    question: What components are deployed in my production environment?
  - id: createAndConfigureComponent
    intent: Create and configure a component in one step
    question: Can I create a component and set its variables in a single call?
  - id: createComponent
    intent: Create a component in an environment
    question: How do I add a brand new component to an environment from a stack?
  - id: getComponent
    intent: Get one component in an environment
    question: How can I read a single component I already have in an environment?
  - id: updateComponent
    intent: Rename a component in an environment
    question: Can I rename a component that already exists in an environment?
  - id: deleteComponent
    intent: Delete a component from an environment
    question: How do I remove a component from an environment?
  - id: getComponentConfig
    intent: Get a component's configuration variables
    question: What configuration variables does a component currently have?
  phrasing_ops: 27
  slug: cycloid-organization-components-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Config Repositories API from Cycloid — 3 operation(s) for organization config repositories.
  name: Cycloid Organization Config Repositories API
  phrasing_intents:
  - id: listConfigRepositories
    intent: List configuration repositories
    question: Which Git repositories hold my organization's configuration files?
  - id: createConfigRepository
    intent: Create a configuration repository
    question: How do I add a new Git repository for storing configuration files?
  - id: getConfigRepository
    intent: Get a configuration repository
    question: What URL and branch does a specific config repository use?
  - id: updateConfigRepository
    intent: Update a configuration repository
    question: Can I change the branch or URL of an existing config repository?
  - id: deleteConfigRepository
    intent: Delete a configuration repository
    question: How do I remove a config repository I no longer use?
  - id: createConfigRepositoryConfig
    intent: Create config files in a config repository
    question: How do I create Service Catalog config files inside a config repository?
  phrasing_ops: 6
  slug: cycloid-organization-config-repositories-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Credentials API from Cycloid — 4 operation(s) for organization credentials.
  name: Cycloid Organization Credentials API
  phrasing_intents:
  - id: listCredentials
    intent: List credentials in an organization
    question: Which credentials are stored in my organization?
  - id: createCredential
    intent: Create a credential
    question: How do I add an AWS access key to an organization?
  - id: getCredentialOptionsBare
    intent: Preview credential options without storing
    question: Can I check what a credential would look like before creating it?
  - id: getCredential
    intent: Get a credential
    question: What are the details of one credential?
  - id: updateCredential
    intent: Update a credential
    question: How do I rotate the access key on an existing credential?
  - id: deleteCredential
    intent: Delete a credential
    question: How do I remove a credential from an organization?
  - id: getCredentialOptions
    intent: Get options for an existing credential
    question: What options does an existing credential support?
  phrasing_ops: 7
  slug: cycloid-organization-credentials-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Environment Types API from Cycloid — 3 operation(s) for organization environment types.
  name: Cycloid Organization Environment Types API
  phrasing_intents:
  - id: getOrganizationEnvironmentTypes
    intent: List environment types in an organization
    question: What environment types are defined for my organization?
  - id: createEnvironmentType
    intent: Create an environment type
    question: How do I add a new environment type like staging to my organization?
  - id: updateEnvironmentType
    intent: Rename or recolor an environment type
    question: Can I change the name or color of an existing environment type?
  - id: deleteEnvironmentType
    intent: Delete an environment type
    question: How do I remove an environment type I no longer use?
  - id: setEnvironmentTypeLabelSelector
    intent: Set label selector on an environment type
    question: How do I restrict which stacks can be used in a production environment?
  - id: deleteEnvironmentTypeLabelSelector
    intent: Clear the label selector on an environment type
    question: How do I stop constraining stacks for an environment type?
  phrasing_ops: 6
  slug: cycloid-organization-environment-types-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations to perform on an environment associated to a project of an organization.
  name: Cycloid Organization Environments API
  phrasing_intents:
  - id: getOrganizationEnvironments
    intent: List an organization's environments
    question: Which environments exist in my organization?
  - id: createEnvironment
    intent: Create an environment in an organization
    question: How do I create a new environment in my organization?
  - id: getOrganizationEnvironment
    intent: Get an organization environment
    question: What type and owner does a specific environment have?
  - id: updateOrganizationEnvironment
    intent: Update an organization environment
    question: How do I rename an existing environment?
  - id: deleteOrganizationEnvironment
    intent: Delete an organization environment
    question: How do I remove an environment from my organization?
  phrasing_ops: 5
  slug: cycloid-organization-environments-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization External Backends API from Cycloid — 3 operation(s) for organization external backends.
  name: Cycloid Organization External Backends API
  phrasing_intents:
  - id: getExternalBackends
    intent: List an organization's external backends
    question: Which external backends are configured for my organization?
  - id: createExternalBackend
    intent: Create an external backend
    question: How do I save an external backend for remote state?
  - id: testExternalBackendConnection
    intent: Test an external backend connection
    question: Can I check an external backend's connection without saving it?
  - id: getExternalBackend
    intent: Get an external backend
    question: What configuration does a specific external backend have?
  - id: updateExternalBackend
    intent: Update an external backend
    question: How do I change an external backend's configuration?
  - id: deleteExternalBackend
    intent: Delete an external backend
    question: How do I remove an external backend?
  phrasing_ops: 6
  slug: cycloid-organization-external-backends-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Forms API from Cycloid — 3 operation(s) for organization forms.
  name: Cycloid Organization Forms API
  phrasing_intents:
  - id: validateFormsFile
    intent: Validate a forms file definition
    question: How do I check that a forms file is valid before using it?
  - id: valuesRefForms
    intent: Fetch values from a URL referenced by a forms file
    question: How do I fetch the values a forms file references from a URL?
  - id: interpolateFormsConfig
    intent: Interpolate forms variables into a config
    question: How do I generate interpolated configs from forms variables without creating anything?
  - id: getFormsCallerContext
    intent: Get the caller's StackForms context
    question: What values does the API use to evaluate conditions and option sets in forms?
  - id: valuesRefComponentForms
    intent: Fetch values from a component's stored form
    question: How do I fetch the values a stored component form returns?
  phrasing_ops: 5
  slug: cycloid-organization-forms-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations on the infrastructure of an organization
  name: Cycloid Organization Infrastructure API
  phrasing_intents:
  - id: getRunningInfraAWS
    intent: Count AWS resources by type
    question: How many EC2 instances, RDS clusters and load balancers does our AWS account have?
  - id: getRunningInfraAWSBuckets
    intent: List S3 buckets in AWS
    question: Which S3 buckets are in our AWS account?
  - id: getRunningInfraAWSDBInstances
    intent: List RDS DB instances in AWS
    question: What RDS databases are running in our AWS account?
  - id: getRunningInfraAWSElasticacheClusters
    intent: List Elasticache clusters in AWS
    question: Which Redis and Memcached clusters are running in our AWS account?
  - id: getRunningInfraAWSImages
    intent: List AMIs in AWS
    question: Which Amazon Machine Images are registered in our AWS account?
  - id: getRunningInfraAWSInstances
    intent: List EC2 instances in AWS
    question: Which EC2 instances are running in our AWS account?
  - id: getRunningInfraAWSLoadBalancersV1
    intent: List classic load balancers in AWS
    question: Which classic load balancers (ELB v1) are running in our AWS account?
  - id: getRunningInfraAWSLoadBalancersV2
    intent: List application load balancers in AWS
    question: Which application load balancers (ELB v2) are running in our AWS account?
  phrasing_ops: 13
  slug: cycloid-organization-infrastructure-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations on the infrastructure policies of an organization
  name: Cycloid Organization Infrastructure Policies API
  phrasing_intents:
  - id: getInfraPolicies
    intent: List infrastructure policies
    question: Which infrastructure policies are defined in my organization?
  - id: createInfraPolicy
    intent: Create an infrastructure policy
    question: How do I create a new infrastructure policy that enforces a rule?
  - id: getInfraPolicy
    intent: Get an infrastructure policy
    question: What does a specific infrastructure policy contain?
  - id: updateInfraPolicy
    intent: Update an infrastructure policy
    question: How do I change the rules or severity of an existing infra policy?
  - id: deleteInfraPolicy
    intent: Delete an infrastructure policy
    question: How do I delete an infrastructure policy?
  - id: validateProjectInfraPolicies
    intent: Validate a Terraform plan against infra policies
    question: Are any infrastructure policies violated by a Terraform plan in my environment?
  phrasing_ops: 6
  slug: cycloid-organization-infrastructure-policies-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Inventory API from Cycloid — 10 operation(s) for organization inventory.
  name: Cycloid Organization Inventory API
  phrasing_intents:
  - id: getState
    intent: Get the inventory state
    question: What is the current state of my inventory?
  - id: createOrUpdateState
    intent: Create or update an inventory state
    question: How do I save a new state to the inventory?
  - id: lockState
    intent: Lock an inventory state
    question: How do I lock an inventory state so no one else can change it?
  - id: unlockState
    intent: Unlock an inventory state
    question: How do I unlock an inventory state so changes can be made again?
  - id: listInventoryResources
    intent: List inventory resources
    question: Which resources are in my inventory?
  - id: listInventoryOutputs
    intent: List Terraform state outputs
    question: What outputs does each Terraform state in my inventory produce?
  - id: pinInventoryOutput
    intent: Pin an inventory output
    question: How do I pin a Terraform state output so it stands out?
  - id: unpinInventoryOutput
    intent: Unpin an inventory output
    question: How do I unpin a Terraform state output so it stops being highlighted?
  phrasing_ops: 14
  slug: cycloid-organization-inventory-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Inventory Plan API from Cycloid — 1 operation(s) for organization inventory plan.
  name: Cycloid Organization Inventory Plan API
  phrasing_intents:
  - id: getInventoryPlan
    intent: Get the inventory Terraform plan
    question: What Terraform plan is currently set for my inventory?
  - id: setInventoryPlan
    intent: Set the inventory Terraform plan
    question: How do I replace the inventory Terraform plan?
  phrasing_ops: 2
  slug: cycloid-organization-inventory-plan-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations on KPIs of an organization
  name: Cycloid Organization KPIs API
  phrasing_intents:
  - id: getOrganizationKpis
    intent: List an organization's KPIs
    question: Which KPIs are configured for my organization?
  phrasing_ops: 1
  slug: cycloid-organization-kpis-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization licence API from Cycloid — 1 operation(s) for organization licence.
  name: Cycloid Organization licence API
  phrasing_intents:
  - id: getLicence
    intent: Get an organization's active licence
    question: Which Cycloid licence is currently active for my organization?
  - id: activateLicence
    intent: Activate a licence key for an organization
    question: How do I activate a new licence key for an organization?
  phrasing_ops: 2
  slug: cycloid-organization-licence-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations on the logs of a project
  name: Cycloid Organization Logs API
  phrasing_intents:
  - id: getProjEnvLogSources
    intent: List log sources for a project environment
    question: Which log sources are configured for a project's environment?
  - id: getProjEnvLogEntries
    intent: Read log entries from a source
    question: How do I read the log entries from a specific log source?
  phrasing_ops: 2
  slug: cycloid-organization-logs-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations for members of an organization.
  name: Cycloid Organization members API
  phrasing_intents:
  - id: getPendingMemberInvitation
    intent: Check a pending member invitation
    question: How do I verify a pending member invitation by its token?
  - id: getOrgMembers
    intent: List members of an organization
    question: Who are the members of my organization?
  - id: inviteUserToOrgMember
    intent: Invite a user to an organization
    question: How do I invite a new person to my organization?
  - id: getOrgMember
    intent: Get an organization member
    question: What role does a specific member hold in my organization?
  - id: updateOrgMember
    intent: Change a member's role in an organization
    question: How do I change someone's role in my organization?
  - id: removeOrgMember
    intent: Remove a member from an organization
    question: How do I remove someone from my organization?
  - id: resendMemberInvitation
    intent: Resend an organization invitation
    question: How do I resend an invitation to someone who hasn't joined yet?
  phrasing_ops: 7
  slug: cycloid-organization-members-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization naming rules API from Cycloid — 1 operation(s) for organization naming rules.
  name: Cycloid Organization naming rules API
  phrasing_intents:
  - id: getOrganizationNamingRules
    intent: Get an organization's naming rules
    question: What naming rules apply to my organization's components, projects and environments?
  - id: updateOrganizationNamingRules
    intent: Set an organization's naming rules
    question: How do I require component names to match a regex pattern?
  - id: deleteOrganizationNamingRules
    intent: Delete an organization's naming rules
    question: How do I remove the naming rules from an organization?
  phrasing_ops: 3
  slug: cycloid-organization-naming-rules-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations for OIDC group mappings of an organization.
  name: Cycloid Organization OIDC Group Mappings API
  phrasing_intents:
  - id: listOIDCGroupMappings
    intent: List OIDC group mappings
    question: Which OIDC groups map to teams in my organization?
  - id: createOIDCGroupMapping
    intent: Map an OIDC group to a team
    question: How do I map an OIDC group to a team?
  - id: deleteOIDCGroupMapping
    intent: Delete an OIDC group mapping
    question: How do I stop an OIDC group from mapping to a team?
  - id: getOIDCOrganizationSettings
    intent: Get OIDC provisioning settings
    question: What OIDC provisioning settings are configured for my organization?
  - id: updateOIDCOrganizationSettings
    intent: Update OIDC provisioning settings
    question: How do I change the default role for OIDC users?
  phrasing_ops: 5
  slug: cycloid-organization-oidc-group-mappings-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization pipelines API from Cycloid — 1 operation(s) for organization pipelines.
  name: Cycloid Organization pipelines API
  phrasing_intents:
  - id: getPipelines
    intent: List pipelines in an organization
    question: Which pipelines exist in my organization?
  phrasing_ops: 1
  slug: cycloid-organization-pipelines-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Plugin Managers API from Cycloid — 2 operation(s) for organization plugin managers.
  name: Cycloid Organization Plugin Managers API
  phrasing_intents:
  - id: listPluginManagers
    intent: List plugin managers in an organization
    question: Which plugin managers are registered in my organization?
  - id: createPluginManager
    intent: Register a plugin manager
    question: How do I register a new plugin manager instance?
  - id: getPluginManager
    intent: Get a plugin manager's registration
    question: What URL and status does a registered plugin manager have?
  - id: updatePluginManager
    intent: Update a plugin manager's invite status
    question: How do I change the invite status of a plugin manager?
  - id: deletePluginManager
    intent: Delete a plugin manager
    question: How do I remove a plugin manager instance?
  phrasing_ops: 5
  slug: cycloid-organization-plugin-managers-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Plugins API from Cycloid — 21 operation(s) for organization plugins.
  name: Cycloid Organization Plugins API
  phrasing_intents:
  - id: listPluginRegistries
    intent: List plugin registries
    question: Which plugin registries exist in my organization?
  - id: createPluginRegistry
    intent: Create a plugin registry
    question: How do I add a new plugin registry to my organization?
  - id: getPluginRegistry
    intent: Get a plugin registry
    question: What URL is a particular plugin registry pointing at?
  - id: updatePluginRegistry
    intent: Rename a plugin registry
    question: Can I rename an existing plugin registry?
  - id: deletePluginRegistry
    intent: Delete a plugin registry
    question: How do I remove a plugin registry from my organization?
  - id: listPluginRegistryPlugins
    intent: List plugins in a registry
    question: Which plugins are available in a plugin registry?
  - id: createPluginRegistryPlugin
    intent: Add a plugin to a registry
    question: How do I add a new plugin to a plugin registry?
  - id: getPluginBySlug
    intent: Look up a plugin by slug
    question: Can I find a plugin in a registry by its URL slug?
  phrasing_ops: 40
  slug: cycloid-organization-plugins-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations for projects which belong to an organization.
  name: Cycloid Organization projects API
  phrasing_intents:
  - id: getProjects
    intent: List an organization's projects
    question: Which projects exist in my organization?
  - id: createProject
    intent: Create a project in an organization
    question: How do I create a new project with pipelines in my organization?
  - id: getProject
    intent: Get one project
    question: What are the details of a specific project?
  - id: updateProject
    intent: Update a project's details
    question: How do I rename a project or change its owner?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project from my organization?
  - id: getProjectEnvironments
    intent: List a project's environments
    question: Which environments are linked to a project?
  - id: linkEnvironmentToProject
    intent: Link an environment to a project
    question: How do I attach an existing environment to a project?
  - id: getEnvironment
    intent: Get one environment of a project
    question: What are the details of a single environment in a project?
  phrasing_ops: 11
  slug: cycloid-organization-projects-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Roles API from Cycloid — 2 operation(s) for organization roles.
  name: Cycloid Organization Roles API
  phrasing_intents:
  - id: getRoles
    intent: List roles in an organization
    question: Which roles are available in my organization?
  - id: createRole
    intent: Create a role in an organization
    question: How do I define a new role with a set of rules in an organization?
  - id: getRole
    intent: Get an organization role
    question: What rules does a specific role in my organization have?
  - id: updateRole
    intent: Update an organization role
    question: Can I change the rules of an existing role?
  - id: deleteRole
    intent: Delete an organization role
    question: How do I remove a role from an organization?
  phrasing_ops: 5
  slug: cycloid-organization-roles-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization Service Catalog Sources API from Cycloid — 6 operation(s) for organization service catalog sources.
  name: Cycloid Organization Service Catalog Sources API
  phrasing_intents:
  - id: getServiceCatalogSources
    intent: List private service catalogs
    question: Which private service catalogs exist in my organization?
  - id: createServiceCatalogSource
    intent: Add a service catalog source
    question: How do I add a Git repository as a service catalog source?
  - id: getServiceCatalogSource
    intent: Get a service catalog source
    question: What URL and branch does a service catalog source use?
  - id: updateServiceCatalogSource
    intent: Update a service catalog source
    question: How do I change the URL or branch of an existing catalog source?
  - id: deleteServiceCatalogSource
    intent: Delete a service catalog source
    question: How do I remove a service catalog source?
  - id: refreshServiceCatalogSource
    intent: Refresh a service catalog source
    question: How do I sync my service catalog source with its remote repository?
  - id: validateServiceCatalogSource
    intent: Validate a service catalog source
    question: How do I check a service catalog source's configuration before refreshing it?
  - id: listServiceCatalogSourceVersions
    intent: List versions of a catalog source
    question: What versions exist for a service catalog source?
  phrasing_ops: 9
  slug: cycloid-organization-service-catalog-sources-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations on the subscriptions
  name: Cycloid Organization Subscriptions API
  phrasing_intents:
  - id: getSubscription
    intent: Get an organization's subscription
    question: What plan is my organization currently subscribed to?
  - id: createOrUpdateSubscription
    intent: Create or update an organization's subscription
    question: How do I upgrade my organization's subscription to a new plan?
  - id: createSubscription
    intent: Create a subscription for an organization
    question: How do I start a new subscription for an organization?
  - id: deleteSubscription
    intent: Delete an organization's subscription
    question: How do I cancel the subscription for an organization?
  phrasing_ops: 4
  slug: cycloid-organization-subscriptions-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization team members API from Cycloid — 2 operation(s) for organization team members.
  name: Cycloid Organization team members API
  phrasing_intents:
  - id: getTeamMembers
    intent: List members of a team
    question: Who are the members of a team in my organization?
  - id: assignMemberToTeam
    intent: Add a user to a team
    question: How do I add a user to a team by email?
  - id: getTeamMember
    intent: Get a team member
    question: What are the details of one member of a team?
  - id: unassignMemberFromTeam
    intent: Remove a user from a team
    question: How do I remove someone from a team?
  phrasing_ops: 4
  slug: cycloid-organization-team-members-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations for teams which belong to an organization.
  name: Cycloid Organization teams API
  phrasing_intents:
  - id: getTeams
    intent: List teams in an organization
    question: Which teams exist in my organization?
  - id: createTeam
    intent: Create a team
    question: How do I create a new team in an organization?
  - id: getTeam
    intent: Get a team
    question: What are the details of a specific team?
  - id: updateTeam
    intent: Update a team
    question: Can I change a team's name or roles?
  - id: deleteTeam
    intent: Delete a team
    question: How do I remove a team from an organization?
  phrasing_ops: 5
  slug: cycloid-organization-teams-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Organization workers API from Cycloid — 1 operation(s) for organization workers.
  name: Cycloid Organization workers API
  phrasing_intents:
  - id: getWorkers
    intent: List the workers in an organization
    question: Which workers have access to my organization?
  phrasing_ops: 1
  slug: cycloid-organization-workers-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Policies API from Cycloid — 1 operation(s) for policies.
  name: Cycloid Policies API
  phrasing_intents:
  - id: getPolicies
    intent: List an organization's policies
    question: What policies are configured in my organization?
  phrasing_ops: 1
  slug: cycloid-policies-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations on KPIs of an organization
  name: Cycloid Project KPIs API
  phrasing_intents:
  - id: getKpis
    intent: List a project's KPIs
    question: What KPIs are configured for my project?
  - id: createKpi
    intent: Create a KPI
    question: How do I add a new KPI to a project?
  - id: getKpi
    intent: Get a KPI
    question: What type and widget does a specific KPI have?
  - id: updateKpi
    intent: Update a KPI
    question: How do I change a KPI's name or widget?
  - id: deleteKpi
    intent: Delete a KPI
    question: How do I remove a KPI from a project?
  - id: createKPIFavorite
    intent: Favorite a KPI
    question: How do I mark a KPI as a favorite?
  - id: deleteKPIFavorite
    intent: Unfavorite a KPI
    question: How do I remove a KPI from my favorites?
  phrasing_ops: 7
  slug: cycloid-project-kpis-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Project pipelines API from Cycloid — 1 operation(s) for project pipelines.
  name: Cycloid Project pipelines API
  phrasing_intents:
  - id: getProjectPipelines
    intent: List a project's pipelines
    question: Which pipelines exist in my project?
  phrasing_ops: 1
  slug: cycloid-project-pipelines-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The SAML2 API from Cycloid — 2 operation(s) for saml2.
  name: Cycloid SAML2 API
  phrasing_intents:
  - id: getSamlMetadata
    intent: Get the SAML2 metadata document
    question: Where do I get the SAML2 metadata to configure my identity provider?
  - id: samlAssertionConsumerService
    intent: Handle a SAML assertion consumer service callback
    question: How does my identity provider send the SAML response back to Cycloid?
  phrasing_ops: 2
  slug: cycloid-saml2-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: The Service catalogs API from Cycloid — 10 operation(s) for service catalogs.
  name: Cycloid Service catalogs API
  phrasing_intents:
  - id: listServiceCatalogs
    intent: List service catalogs
    question: Which service catalogs are available in my organization?
  - id: getServiceCatalog
    intent: Get a service catalog
    question: What team and visibility does a service catalog have?
  - id: updateServiceCatalog
    intent: Update a service catalog's visibility
    question: How do I make a service catalog public or private?
  - id: deleteServiceCatalog
    intent: Delete a service catalog
    question: Can I delete a service catalog I no longer use?
  - id: validateServiceCatalogDependencies
    intent: Check a service catalog's dependencies
    question: Are all dependencies of a service catalog met in my project?
  - id: createServiceCatalogFromTemplate
    intent: Create a service catalog from a template
    question: Can I spin up a new service catalog from a template?
  - id: getServiceCatalogTerraformDiagram
    intent: Get a service catalog's Terraform diagram
    question: Can I see the Terraform diagram of a service catalog?
  - id: updateServiceCatalogTerraformDiagram
    intent: Update a service catalog's Terraform diagram
    question: Can I replace the Terraform diagram of a service catalog?
  phrasing_ops: 15
  slug: cycloid-service-catalogs-api
- baseURL: https://http-api.cycloid.io
  baseurl_source: declared
  description: Operations for the authenticated user.
  name: Cycloid User API
  phrasing_intents:
  - id: getUserAccount
    intent: Get my own user account
    question: What personal details are stored on my account?
  - id: updateUserAccount
    intent: Update my own user account
    question: How do I change my name, country and language?
  - id: signUp
    intent: Sign up a new user
    question: How do I create a new user account with a password?
  - id: deleteUserAccount
    intent: Delete my own user account
    question: How do I delete my own account?
  - id: signUpAWSMarketplace
    intent: Sign up an AWS Marketplace user
    question: How do I create a user account from an AWS Marketplace token?
  - id: handleAWSMarketplaceUserEntitlement
    intent: Handle an AWS Marketplace user entitlement
    question: What happens when a user from AWS Marketplace lands on our sign-up page?
  - id: emailAuthenticationVerification
    intent: Verify an email login token
    question: How do I confirm my email address when logging in by email?
  - id: emailVerificationResend
    intent: Resend the email verification link
    question: How do I get the email verification link sent again?
  phrasing_ops: 38
  slug: cycloid-user-api
artifact_total: 253
collections:
- collection_type: postman
  name: Cycloid HTTP CloudCost API
  slug: postman-cycloid-cloudcost-api
- collection_type: postman
  name: Cycloid HTTP CloudCost ConfigRepositories API
  slug: postman-cycloid-configrepositories-api
- collection_type: postman
  name: Cycloid HTTP CloudCost Credentials API
  slug: postman-cycloid-credentials-api
- collection_type: postman
  name: Cycloid HTTP CloudCost Inventory API
  slug: postman-cycloid-inventory-api
- collection_type: postman
  name: Cycloid HTTP CloudCost Organizations API
  slug: postman-cycloid-organizations-api
- collection_type: postman
  name: Cycloid HTTP CloudCost Pipelines API
  slug: postman-cycloid-pipelines-api
- collection_type: postman
  name: Cycloid HTTP CloudCost Projects API
  slug: postman-cycloid-projects-api
- collection_type: postman
  name: Cycloid HTTP CloudCost ServiceCatalogs API
  slug: postman-cycloid-servicecatalogs-api
- collection_type: open
  name: Cycloid HTTP API
  slug: open-cycloid-api
- collection_type: open
  name: Cycloid HTTP CloudCost API
  slug: open-cycloid-cloudcost-api
- collection_type: open
  name: Cycloid HTTP CloudCost ConfigRepositories API
  slug: open-cycloid-configrepositories-api
- collection_type: open
  name: Cycloid HTTP CloudCost Credentials API
  slug: open-cycloid-credentials-api
- collection_type: open
  name: Cycloid HTTP CloudCost Inventory API
  slug: open-cycloid-inventory-api
- collection_type: open
  name: Cycloid HTTP CloudCost Organizations API
  slug: open-cycloid-organizations-api
- collection_type: open
  name: Cycloid HTTP CloudCost Pipelines API
  slug: open-cycloid-pipelines-api
- collection_type: open
  name: Cycloid HTTP CloudCost Projects API
  slug: open-cycloid-projects-api
- collection_type: open
  name: Cycloid HTTP CloudCost ServiceCatalogs API
  slug: open-cycloid-servicecatalogs-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cycloid.io/legal-notice/
- group: design
  href: https://artifacts.apis.io/cycloid/rules/cycloid-rules.yml
  title: ''
  type: Spectral
  url: rules/cycloid-rules.yml
- group: design
  href: https://artifacts.apis.io/cycloid/rules/cycloid-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cycloid-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cycloid/rules/cycloid-api-rules.yml
  title: ''
  type: Spectral
  url: rules/cycloid-api-rules.yml
- group: agent
  href: https://artifacts.apis.io/cycloid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cycloid/data-model/cycloid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cycloid-data-model.yml
- group: build
  href: https://artifacts.apis.io/cycloid/cli/cycloid-cli.yml
  title: ''
  type: CLI
  url: cli/cycloid-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://app.drata.com/trust/20399cf5-666d-4f4f-ac08-2ed667c26bde
- group: design
  href: https://artifacts.apis.io/cycloid/errors/cycloid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cycloid-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cycloid/conformance/cycloid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cycloid-conformance.yml
- group: other
  href: https://artifacts.apis.io/cycloid/overlays/cycloid-user-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cycloid-user-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cycloid/llms/cycloid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cycloid-llms.txt
- group: other
  href: https://artifacts.apis.io/cycloid/hosts/cycloid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cycloid-hosts.yml
- group: build
  href: https://artifacts.apis.io/cycloid/integrations/cycloid-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cycloid-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cycloid/vendors/cycloid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cycloid-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.cycloid.io/solutions/developer-portal/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cycloid.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cycloid.io/reference/credentials/quickstart
- group: commercial
  href: https://artifacts.apis.io/cycloid/plans/cycloid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cycloid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cycloid/rate-limits/cycloid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cycloid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cycloid/finops/cycloid-finops.yml
  title: ''
  type: FinOps
  url: finops/cycloid-finops.yml
- group: other
  href: https://artifacts.apis.io/cycloid/capabilities/cycloid-capability-edges.yml
  title: Cycloid Business Capability Map
  type: CapabilityMap
  url: capabilities/cycloid-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cycloid/overview
- group: agent
  href: https://artifacts.apis.io/cycloid/agentic-access/cycloid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cycloid-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cycloid/security/cycloid-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cycloid-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cycloid/security/cycloid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cycloid-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cycloid/authentication/cycloid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cycloid-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cycloid/scopes/cycloid-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cycloid-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cycloid
- group: company
  title: ''
  type: Website
  url: https://www.cycloid.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cycloid.io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cycloid.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cycloidio
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cycloid.io
- group: start
  title: ''
  type: Login
  url: https://console.cycloid.io
- group: operate
  title: ''
  type: Contact
  url: https://www.cycloid.io/contact
- group: design
  href: https://artifacts.apis.io/cycloid/json-ld/cycloid-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cycloid-context.jsonld
- group: docs
  href: https://artifacts.apis.io/cycloid/json-schema/cycloid-organization-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cycloid-organization-schema.json
- group: docs
  href: https://artifacts.apis.io/cycloid/json-schema/cycloid-stack-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cycloid-stack-schema.json
- group: design
  href: https://artifacts.apis.io/cycloid/vocabulary/cycloid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cycloid-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cycloid/rules/cycloid-api-rules.yml
  title: ''
  type: Rules
  url: rules/cycloid-api-rules.yml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/cycloidio/cycloid-mcp-server
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.cycloid.io/llms.txt
created: '2026-03-27'
description: Cycloid is a unified Internal Developer Portal & Platform combining self-service Service Catalogs (Stacks and StackForms), Infrastructure as Code orchestration, multi-cloud asset inventory (Asset Inventory and InfraView), CI/CD pipeline centralization, FinOps and GreenOps cost / carbon dashboards, RBAC governance, and an MCP server for natural-language interaction. Cycloid exposes a public HTTP REST API at http-api.cycloid.io for programmatic management of organizations, projects, environments, stacks, pipelines, credentials, config repositories, and cloud cost dashboards. Authentication is via API key or OAuth2 with token refresh; the canonical Swagger / Redoc reference is published at docs.cycloid.io.
finops:
- has_sources: false
  method: generated
  name: Cycloid Finops
  primary_unit: request
  service_category: API
  slug: cycloid-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cycloid.png
json_schemas:
- name: User of the instance
  property_count: 6
  slug: cycloid-admin-user
- name: API key
  property_count: 9
  slug: cycloid-apikey
- name: AppConfiguration
  property_count: 4
  slug: cycloid-app-configuration
- name: AppVersion
  property_count: 3
  slug: cycloid-app-version
- name: Appearance
  property_count: 11
  slug: cycloid-appearance
- name: AuthenticationWrapper
  property_count: 1
  slug: cycloid-authentication
- name: AWS Infrastructure Instance Resource
  property_count: 0
  slug: cycloid-awsinfrastructure-resource-instance
- name: AWS Infrastructure security group Resource
  property_count: 0
  slug: cycloid-awsinfrastructure-resource-security-group
- name: AWS Infrastructure snapshot Resource
  property_count: 0
  slug: cycloid-awsinfrastructure-resource-snapshot
- name: AWS Infrastructure subnet Resource
  property_count: 0
  slug: cycloid-awsinfrastructure-resource-subnet
- name: AWS Infrastructure volume Resource
  property_count: 0
  slug: cycloid-awsinfrastructure-resource-volume
- name: AWS Infrastructure Resources Aggregation
  property_count: 12
  slug: cycloid-awsinfrastructure-resources-aggregation
- name: Bare Credential
  property_count: 6
  slug: cycloid-bare-credential
- name: BuildInputsOutputs
  property_count: 2
  slug: cycloid-build-inputs-outputs
- name: Build
  property_count: 12
  slug: cycloid-build
- name: CheckReport
  property_count: 4
  slug: cycloid-check-report
- name: CIVersion
  property_count: 0
  slug: cycloid-civersion
- name: ClearTaskCache
  property_count: 1
  slug: cycloid-clear-task-cache
- name: CliVersion
  property_count: 2
  slug: cycloid-cli-version
- name: Cloud Account Detail
  property_count: 12
  slug: cycloid-cloud-account-detail
- name: Cloud Account
  property_count: 9
  slug: cycloid-cloud-account
- name: CloudCostManagementDashboard
  property_count: 7
  slug: cycloid-cloud-cost-management-dashboard
- name: CloudCostManagementFilterValues
  property_count: 15
  slug: cycloid-cloud-cost-management-filter-values
- name: CloudCostManagementHistogram
  property_count: 4
  slug: cycloid-cloud-cost-management-histogram
- name: CloudCostManagementLinkedAccount
  property_count: 4
  slug: cycloid-cloud-cost-management-linked-account
- name: CloudCostManagementProjectsDashboard
  property_count: 2
  slug: cycloid-cloud-cost-management-projects-dashboard
- name: CloudCostManagementProviderDetails
  property_count: 2
  slug: cycloid-cloud-cost-management-provider-details
- name: CloudCostManagementProviders
  property_count: 1
  slug: cycloid-cloud-cost-management-providers
- name: CloudCostManagementTagMapping
  property_count: 10
  slug: cycloid-cloud-cost-management-tag-mapping
- name: Cloud Provider
  property_count: 7
  slug: cycloid-cloud-provider
- name: Component
  property_count: 16
  slug: cycloid-component
- name: ConfigRepository
  property_count: 9
  slug: cycloid-config-repository
- name: Configure Component
  property_count: 4
  slug: cycloid-configure-component
- name: CostEstimationResult
  property_count: 8
  slug: cycloid-cost-estimation-result
- name: Create or Update Subscription
  property_count: 4
  slug: cycloid-create-or-update-subscription
- name: Credential
  property_count: 12
  slug: cycloid-credential
- name: Credential Simple
  property_count: 11
  slug: cycloid-credential-simple
- name: Environment
  property_count: 13
  slug: cycloid-environment
- name: Environment Type
  property_count: 9
  slug: cycloid-environment-type
- name: An event
  property_count: 9
  slug: cycloid-event
- name: Events Actions and Entities
  property_count: 2
  slug: cycloid-events-actions-and-entities
- name: External backend
  property_count: 11
  slug: cycloid-external-backend
- name: FormVariables
  property_count: 0
  slug: cycloid-form-variables
- name: FormsValidationResult
  property_count: 2
  slug: cycloid-forms-validation-result
- name: Forms validation
  property_count: 1
  slug: cycloid-forms-validation
- name: Forms values ref
  property_count: 3
  slug: cycloid-forms-values-ref
- name: GeneralStatus
  property_count: 3
  slug: cycloid-general-status
- name: Infra policies validation results.
  property_count: 3
  slug: cycloid-infra-policies-validation-result
- name: InfraPolicy
  property_count: 10
  slug: cycloid-infra-policy
- name: Output of inventory terraform states
  property_count: 7
  slug: cycloid-inventory-output
- name: Inventory Resource Label
  property_count: 4
  slug: cycloid-inventory-resource-label
- name: Inventory Resource
  property_count: 20
  slug: cycloid-inventory-resource
- name: Job
  property_count: 15
  slug: cycloid-job
- name: KPI
  property_count: 17
  slug: cycloid-kpi
- name: Label Selector
  property_count: 2
  slug: cycloid-label-selector
- name: Licence
  property_count: 10
  slug: cycloid-licence
- name: Log entry
  property_count: 3
  slug: cycloid-log-source-entry
- name: A log source
  property_count: 1
  slug: cycloid-log-source
- name: Member assignation
  property_count: 1
  slug: cycloid-member-assignation
- name: Member of an organization
  property_count: 17
  slug: cycloid-member-org
- name: Member of a team
  property_count: 10
  slug: cycloid-member-team
- name: New And Configured Component
  property_count: 9
  slug: cycloid-new-and-configured-component
- name: Create API key
  property_count: 5
  slug: cycloid-new-apikey
- name: Appearance
  property_count: 7
  slug: cycloid-new-appearance
- name: Create Cloud Account
  property_count: 6
  slug: cycloid-new-cloud-account
- name: Create Cloud Account With Credentials
  property_count: 9
  slug: cycloid-new-cloud-account-with-credentials
- name: NewConfigRepository
  property_count: 6
  slug: cycloid-new-config-repository
- name: Credential
  property_count: 7
  slug: cycloid-new-credential
- name: NewEnvironment
  property_count: 7
  slug: cycloid-new-environment
- name: New Environment Type
  property_count: 3
  slug: cycloid-new-environment-type
- name: A new event
  property_count: 7
  slug: cycloid-new-event
- name: New External backend
  property_count: 7
  slug: cycloid-new-external-backend
- name: Create InfraPolicy
  property_count: 7
  slug: cycloid-new-infra-policy
- name: New Inventory Resource
  property_count: 8
  slug: cycloid-new-inventory-resource
- name: New KPI
  property_count: 8
  slug: cycloid-new-kpi
- name: Licence
  property_count: 1
  slug: cycloid-new-licence
- name: Invite user
  property_count: 2
  slug: cycloid-new-member-invitation
- name: User's OAuth information
  property_count: 9
  slug: cycloid-new-oauth-user
- name: NewOIDCGroupMapping
  property_count: 2
  slug: cycloid-new-oidcgroup-mapping
- name: Create Organization
  property_count: 2
  slug: cycloid-new-organization
- name: Create Pipeline
  property_count: 4
  slug: cycloid-new-pipeline
- name: New Plugin Manager Invite
  property_count: 3
  slug: cycloid-new-plugin-manager
- name: Create Project
  property_count: 7
  slug: cycloid-new-project
- name: New role access control
  property_count: 4
  slug: cycloid-new-role
- name: NewServiceCatalogFromTemplate
  property_count: 7
  slug: cycloid-new-service-catalog-from-template
- name: NewServiceCatalogSource
  property_count: 8
  slug: cycloid-new-service-catalog-source
- name: New Subscription
  property_count: 1
  slug: cycloid-new-subscription
- name: Assign user
  property_count: 2
  slug: cycloid-new-team-member-assignation
- name: Create Team
  property_count: 4
  slug: cycloid-new-team
- name: Sign up
  property_count: 7
  slug: cycloid-new-user-account
- name: OIDCGroupMapping
  property_count: 5
  slug: cycloid-oidcgroup-mapping
- name: OIDCOrganizationSettings
  property_count: 4
  slug: cycloid-oidcorganization-settings
- name: Organization
  property_count: 5
  slug: cycloid-organization
- name: PaginationConcourse
  property_count: 2
  slug: cycloid-pagination-concourse
- name: Pagination
  property_count: 3
  slug: cycloid-pagination
- name: PendingMemberInvitation
  property_count: 1
  slug: cycloid-pending-member-invitation
- name: PinComment
  property_count: 1
  slug: cycloid-pin-comment
- name: PipelineDiffs
  property_count: 4
  slug: cycloid-pipeline-diffs
- name: Pipeline
  property_count: 15
  slug: cycloid-pipeline
- name: PipelineStatus
  property_count: 3
  slug: cycloid-pipeline-status
- name: Pipeline variables
  property_count: 2
  slug: cycloid-pipeline-variables
- name: Plugin Install
  property_count: 14
  slug: cycloid-plugin-install
- name: Plugin Manager
  property_count: 7
  slug: cycloid-plugin-manager
- name: Plugin
  property_count: 8
  slug: cycloid-plugin
- name: Plugin
  property_count: 13
  slug: cycloid-plugin-version
- name: Plugin Widget
  property_count: 8
  slug: cycloid-plugin-widget
- name: Plugin Widget View
  property_count: 8
  slug: cycloid-plugin-widget-view
- name: Policy
  property_count: 6
  slug: cycloid-policy
- name: Preparation
  property_count: 7
  slug: cycloid-preparation
- name: Project Environment
  property_count: 11
  slug: cycloid-project-environment
- name: Project
  property_count: 13
  slug: cycloid-project
- name: PublicPlan
  property_count: 2
  slug: cycloid-public-plan
- name: Resource
  property_count: 11
  slug: cycloid-resource
- name: ResourceVersion
  property_count: 4
  slug: cycloid-resource-version
- name: Role access control
  property_count: 8
  slug: cycloid-role
- name: SC Config
  property_count: 1
  slug: cycloid-scconfig
- name: ServiceCatalogChanges
  property_count: 5
  slug: cycloid-service-catalog-changes
- name: Use Case Configuration
  property_count: 8
  slug: cycloid-service-catalog-config
- name: ServiceCatalogDependenciesValidationResult
  property_count: 1
  slug: cycloid-service-catalog-dependencies-validation-result
- name: Service Catalog
  property_count: 27
  slug: cycloid-service-catalog
- name: ServiceCatalogSource
  property_count: 13
  slug: cycloid-service-catalog-source
- name: Version
  property_count: 7
  slug: cycloid-service-catalog-source-version
- name: Stack
  property_count: 8
  slug: cycloid-stack
- name: State Lock
  property_count: 6
  slug: cycloid-state-lock
- name: Subscription
  property_count: 4
  slug: cycloid-subscription
- name: Summary of the organization
  property_count: 9
  slug: cycloid-summary
- name: Team
  property_count: 9
  slug: cycloid-team
- name: TerraformPlanInput
  property_count: 1
  slug: cycloid-terraform-plan-input
- name: Resource
  property_count: 10
  slug: cycloid-terraform-provider-resource
- name: ResourceSimple
  property_count: 9
  slug: cycloid-terraform-provider-resource-simple
- name: Provider
  property_count: 5
  slug: cycloid-terraform-provider
- name: TerraformProviderSimple
  property_count: 4
  slug: cycloid-terraform-provider-simple
- name: TerraformValidationResult
  property_count: 1
  slug: cycloid-terraform-validation-result
- name: Test External Backend Connection Input
  property_count: 3
  slug: cycloid-test-external-backend-connection-input
- name: Update API key
  property_count: 3
  slug: cycloid-update-apikey
- name: Update Cloud Account FinOps
  property_count: 3
  slug: cycloid-update-cloud-account-finops
- name: Update Cloud Account
  property_count: 4
  slug: cycloid-update-cloud-account
- name: Update CloudCostManagementLinkedAccount
  property_count: 1
  slug: cycloid-update-cloud-cost-management-linked-account
- name: Create or Update CloudCostManagementTagMapping
  property_count: 6
  slug: cycloid-update-cloud-cost-management-tag-mapping
- name: UpdateConfigRepository
  property_count: 5
  slug: cycloid-update-config-repository
- name: Credential
  property_count: 7
  slug: cycloid-update-credential
- name: Update Environment
  property_count: 6
  slug: cycloid-update-environment
- name: Update Environment Type
  property_count: 2
  slug: cycloid-update-environment-type
- name: Update External backend
  property_count: 8
  slug: cycloid-update-external-backend
- name: Update InfraPolicy
  property_count: 6
  slug: cycloid-update-infra-policy
- name: UpdateOIDCOrganizationSettings
  property_count: 3
  slug: cycloid-update-oidcorganization-settings
- name: UpdateOrganizationNamingRules
  property_count: 6
  slug: cycloid-update-organization-naming-rules
- name: Update Organization
  property_count: 15
  slug: cycloid-update-organization
- name: Update Pipeline
  property_count: 4
  slug: cycloid-update-pipeline
- name: Update Plugin Install
  property_count: 3
  slug: cycloid-update-plugin-install
- name: Update Plugin Manager instance
  property_count: 1
  slug: cycloid-update-plugin-manager
- name: Update Project
  property_count: 7
  slug: cycloid-update-project
- name: UpdateServiceCatalogSource
  property_count: 5
  slug: cycloid-update-service-catalog-source
- name: Update Team
  property_count: 4
  slug: cycloid-update-team
- name: Update user's account
  property_count: 8
  slug: cycloid-update-user-account
- name: User's account
  property_count: 11
  slug: cycloid-user-account
- name: Watch rule
  property_count: 9
  slug: cycloid-watch-rule
- name: Worker
  property_count: 10
  slug: cycloid-worker
jsonld:
- class_count: 20
  name: Cycloid Context
  property_count: 0
  slug: cycloid-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Cycloid
nav: Providers
network: true
overview: 'Cycloid publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 60 APIs, including Organizations API, Admin API, Appearance API, and 57 more. Tagged areas include Asset Inventory, CI/CD, Cloud Cost Management, Cloud Management, and Developer Experience.


  The Cycloid catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Cycloid''s developer surface includes CLI, API reference, getting-started guide, authentication, documentation, pricing, and 37 more developer resources.'
plans:
- name: Cycloid Plans Pricing
  plan_count: 3
  slug: cycloid-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Cycloid Rate Limits
  slug: cycloid-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Cycloid — api rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 3
  slug: cycloid-api-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cycloid — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cycloid-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Cycloid API Rules
  rule_count: 71
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 23
  slug: cycloid-rules
scopes:
- name: Cycloid Scopes
  scope_count: 2
  slug: cycloid-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 47.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.5
  coverage:
    artifact_dirs: 37
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 74.7
    developer_ergonomics: 40.1
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 91.7
      total: 60
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/cycloid/cycloid-2026-06-20T175412.png
security:
- kind: authentication
  name: Cycloid Authentication
  slug: cycloid-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Cycloid Domain Security
  slug: cycloid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cycloid Trust Center
  slug: cycloid-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: cycloid-create-and-configure-component
  slug: cycloid-create-and-configure-component
  url: https://artifacts.apis.io/cycloid/skills/cycloid-create-and-configure-component.md
- name: cycloid-create-and-retrieve-cloud-account
  slug: cycloid-create-and-retrieve-cloud-account
  url: https://artifacts.apis.io/cycloid/skills/cycloid-create-and-retrieve-cloud-account.md
- name: cycloid-create-project-and-link-environment
  slug: cycloid-create-project-and-link-environment
  url: https://artifacts.apis.io/cycloid/skills/cycloid-create-project-and-link-environment.md
- name: cycloid-create-validate-refresh-service-catalog-source
  slug: cycloid-create-validate-refresh-service-catalog-source
  url: https://artifacts.apis.io/cycloid/skills/cycloid-create-validate-refresh-service-catalog-source.md
- name: cycloid-invite-and-verify-member
  slug: cycloid-invite-and-verify-member
  url: https://artifacts.apis.io/cycloid/skills/cycloid-invite-and-verify-member.md
slug: cycloid
tags:
- Asset Inventory
- CI/CD
- Cloud Cost Management
- Cloud Management
- Developer Experience
- Developer Tools
- DevOps
- FinOps
- GitOps
- Green Ops
- Infrastructure as Code
- Internal Developer Platform
- Internal Developer Portal
- Multi-Cloud
- Platform Engineering
- RBAC
- Self-Service
- Service Catalog
- Stack Forms
- Terraform
website: https://www.cycloid.io
---
