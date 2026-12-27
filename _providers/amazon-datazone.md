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
    mcp_registry_listing: listed
    mcp_server: platform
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 113
  human_in_the_loop: 2
  name: Amazon DataZone Agentic Access
  operation_count: 195
  slug: amazon-datazone-agentic-access
  summary_line: 195 operations · 113 acting · 2 human-in-the-loop
api_count: 38
apis:
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: Operations for managing data assets in the catalog
  name: Amazon DataZone Assets API
  phrasing_intents:
  - id: CreateAsset
    intent: Create an asset in a domain
    question: How do I add a new data asset to a DataZone domain?
  - id: GetAsset
    intent: Get an asset in a domain
    question: What metadata is stored for a given asset?
  - id: DeleteAsset
    intent: Delete an asset from a domain
    question: How do I remove an asset from a domain?
  phrasing_ops: 3
  slug: amazon-datazone-assets-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: Operations for managing DataZone domains
  name: Amazon DataZone Domains API
  phrasing_intents:
  - id: CreateDomain
    intent: Create a DataZone domain
    question: How do I create a new DataZone domain?
  - id: ListDomains
    intent: List DataZone domains
    question: Which DataZone domains exist in my account?
  - id: GetDomain
    intent: Get a DataZone domain
    question: What are the details of one DataZone domain?
  - id: UpdateDomain
    intent: Update a DataZone domain
    question: How do I rename an existing DataZone domain?
  - id: DeleteDomain
    intent: Delete a DataZone domain
    question: How do I delete a DataZone domain?
  phrasing_ops: 5
  slug: amazon-datazone-domains-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: Operations for managing data environments
  name: Amazon DataZone Environments API
  phrasing_intents:
  - id: CreateEnvironment
    intent: Create an environment in a project
    question: How do I create a new environment in a DataZone project?
  - id: ListEnvironments
    intent: List environments in a project
    question: Which environments exist in my DataZone project?
  - id: DeleteEnvironment
    intent: Delete an environment
    question: How do I delete an environment from a project?
  - id: GetEnvironment
    intent: Get an environment
    question: What are the details of one environment?
  - id: UpdateEnvironment
    intent: Update an environment
    question: Can I rename an existing environment?
  phrasing_ops: 5
  slug: amazon-datazone-environments-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: Operations for managing asset listings in the catalog
  name: Amazon DataZone Listings API
  phrasing_intents:
  - id: CreateListingChangeSet
    intent: Publish or unpublish a listing
    question: How do I publish a data asset listing into the catalog?
  - id: SearchListings
    intent: Search listings in a domain
    question: How do I find published data assets by name or description?
  - id: GetListing
    intent: Get a listing
    question: What details are recorded for a listing at a specific revision?
  - id: DeleteListing
    intent: Delete a listing
    question: How do I remove a listing from the catalog?
  phrasing_ops: 4
  slug: amazon-datazone-listings-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: Operations for managing projects within a domain
  name: Amazon DataZone Projects API
  phrasing_intents:
  - id: CreateProject
    intent: Create a project in a domain
    question: How do I create a new project in a domain?
  - id: ListProjects
    intent: List projects in a domain
    question: Which projects exist in my DataZone domain?
  - id: DeleteProject
    intent: Delete a project in a domain
    question: How do I delete a project from a domain?
  - id: GetProject
    intent: Get a project in a domain
    question: What are the details of one project in my domain?
  - id: UpdateProject
    intent: Update a project in a domain
    question: How do I rename an existing project?
  phrasing_ops: 5
  slug: amazon-datazone-projects-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: Operations for managing data subscriptions
  name: Amazon DataZone Subscriptions API
  phrasing_intents:
  - id: GetSubscription
    intent: Get a subscription
    question: What is the status of a specific subscription in my DataZone domain?
  - id: ListSubscriptions
    intent: List subscriptions in a domain
    question: Which subscriptions have been granted in my DataZone domain?
  - id: CreateSubscriptionRequest
    intent: Request a subscription to a listing
    question: How do I ask for access to a published listing in DataZone?
  - id: ListSubscriptionRequests
    intent: List subscription requests
    question: Which subscription requests are still pending in my domain?
  phrasing_ops: 4
  slug: amazon-datazone-subscriptions-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Account Pools API from Amazon DataZone — 2 operation(s) for datazone account pools.
  name: Amazon DataZone Datazone Account Pools API
  phrasing_intents:
  - id: CreateAccountPool
    intent: Create an account pool
    question: How do I create a pool of accounts for sharing?
  - id: ListAccountPools
    intent: List account pools in a domain
    question: Which account pools exist in my DataZone domain?
  - id: DeleteAccountPool
    intent: Delete an account pool
    question: How do I delete an account pool?
  - id: GetAccountPool
    intent: Get an account pool's details
    question: What are the details of a specific account pool?
  - id: UpdateAccountPool
    intent: Update an account pool
    question: Can I rename an existing account pool?
  phrasing_ops: 5
  slug: amazon-datazone-account-pools-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Actions API from Amazon DataZone — 2 operation(s) for datazone actions.
  name: Amazon DataZone Datazone Actions API
  phrasing_intents:
  - id: CreateEnvironmentAction
    intent: Create an environment action
    question: How do I add a console link to an analytics tool in an environment?
  - id: ListEnvironmentActions
    intent: List an environment's actions
    question: What console links or actions are configured for an environment?
  - id: DeleteEnvironmentAction
    intent: Delete an environment action
    question: How do I remove a console link from an environment?
  - id: GetEnvironmentAction
    intent: Get an environment action
    question: How do I look up one action defined in an environment?
  - id: UpdateEnvironmentAction
    intent: Update an environment action
    question: How do I rename an existing environment action?
  phrasing_ops: 5
  slug: amazon-datazone-actions-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Asset Types API from Amazon DataZone — 2 operation(s) for datazone asset types.
  name: Amazon DataZone Datazone Asset Types API
  phrasing_intents:
  - id: DeleteAssetType
    intent: Delete an asset type
    question: How do I remove an asset type I no longer use?
  - id: GetAssetType
    intent: Get an asset type definition
    question: What metadata fields and operations does a given asset type require?
  - id: CreateAssetType
    intent: Create a custom asset type
    question: How do I define a new asset type for my domain?
  phrasing_ops: 3
  slug: amazon-datazone-asset-types-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Connections API from Amazon DataZone — 2 operation(s) for datazone connections.
  name: Amazon DataZone Datazone Connections API
  phrasing_intents:
  - id: CreateConnection
    intent: Create a connection
    question: How do I connect a domain to an external service?
  - id: ListConnections
    intent: List connections in a domain
    question: Which connections exist in my DataZone domain?
  - id: DeleteConnection
    intent: Delete a connection
    question: How do I remove a connection from a domain?
  - id: GetConnection
    intent: Get a connection
    question: What configurations does a specific connection have?
  - id: UpdateConnection
    intent: Update a connection
    question: How do I change the configurations of an existing connection?
  phrasing_ops: 5
  slug: amazon-datazone-connections-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Data Export Configuration API from Amazon DataZone — 1 operation(s) for datazone data export configuration.
  name: Amazon DataZone Datazone Data Export Configuration API
  phrasing_intents:
  - id: DeleteDataExportConfiguration
    intent: Delete a domain's data export configuration
    question: How do I remove the data export configuration from a domain?
  - id: GetDataExportConfiguration
    intent: Get a domain's data export configuration
    question: What S3 bucket and prefix are set up for data export in my domain?
  - id: PutDataExportConfiguration
    intent: Enable or disable data export for a domain
    question: How do I turn on data export for a domain so assets are sent to S3?
  phrasing_ops: 3
  slug: amazon-datazone-data-export-configuration-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Data Products API from Amazon DataZone — 2 operation(s) for datazone data products.
  name: Amazon DataZone Datazone Data Products API
  phrasing_intents:
  - id: CreateDataProduct
    intent: Create a data product
    question: How do I package data assets into a data product?
  - id: GetDataProduct
    intent: Get a data product
    question: What are the details of a data product?
  - id: DeleteDataProduct
    intent: Delete a data product
    question: How do I delete a data product?
  phrasing_ops: 3
  slug: amazon-datazone-data-products-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Data Sources API from Amazon DataZone — 2 operation(s) for datazone data sources.
  name: Amazon DataZone Datazone Data Sources API
  phrasing_intents:
  - id: CreateDataSource
    intent: Create a data source
    question: How do I import technical metadata from a database into DataZone?
  - id: ListDataSources
    intent: List data sources in a project
    question: Which data sources are connected to a project in my DataZone domain?
  - id: GetDataSource
    intent: Get a data source
    question: What type and configuration does a specific data source have?
  - id: UpdateDataSource
    intent: Update a data source
    question: Can I change the schedule of an existing data source?
  - id: DeleteDataSource
    intent: Delete a data source
    question: How do I remove a data source from a project?
  phrasing_ops: 5
  slug: amazon-datazone-data-sources-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Designations API from Amazon DataZone — 2 operation(s) for datazone designations.
  name: Amazon DataZone Datazone Designations API
  phrasing_intents:
  - id: CreateDesignation
    intent: Create a user-defined designation
    question: How do I create a new role designation with a Cedar permit policy?
  - id: ListDesignations
    intent: List designations in a domain
    question: What user-created designations exist in my DataZone domain?
  - id: DeleteDesignation
    intent: Delete a user-created designation
    question: How do I remove a designation I no longer need?
  - id: GetDesignation
    intent: Get a designation's details
    question: What permit policy does a specific designation grant?
  - id: UpdateDesignation
    intent: Update a user-created designation
    question: Can I change the policy of an existing designation?
  phrasing_ops: 5
  slug: amazon-datazone-designations-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Domain Units API from Amazon DataZone — 2 operation(s) for datazone domain units.
  name: Amazon DataZone Datazone Domain Units API
  phrasing_intents:
  - id: CreateDomainUnit
    intent: Create a domain unit
    question: How do I create a new domain unit inside a parent domain unit?
  - id: ListDomainUnitsForParent
    intent: List child domain units under a parent
    question: Which child domain units sit under a given parent domain unit?
  - id: GetDomainUnit
    intent: Get a domain unit
    question: What are the details of one domain unit?
  - id: UpdateDomainUnit
    intent: Update a domain unit
    question: How do I rename an existing domain unit?
  - id: DeleteDomainUnit
    intent: Delete a domain unit
    question: Can I delete a domain unit from my domain?
  phrasing_ops: 5
  slug: amazon-datazone-domain-units-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Environment Blueprint Configurations API from Amazon DataZone — 2 operation(s) for datazone environment blueprint configurations.
  name: Amazon DataZone Datazone Environment Blueprint Configurations API
  phrasing_intents:
  - id: PutEnvironmentBlueprintConfiguration
    intent: Configure an environment blueprint
    question: How do I set the provisioning role and enabled regions on an environment blueprint?
  - id: GetEnvironmentBlueprintConfiguration
    intent: Get an environment blueprint's configuration
    question: What provisioning role and enabled regions does a DataZone environment blueprint use?
  - id: DeleteEnvironmentBlueprintConfiguration
    intent: Delete an environment blueprint's configuration
    question: Can I delete the configuration of an environment blueprint?
  - id: ListEnvironmentBlueprintConfigurations
    intent: List environment blueprint configurations
    question: Which environment blueprints exist in my DataZone domain?
  phrasing_ops: 4
  slug: amazon-datazone-environment-blueprint-configurations-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Environment Blueprints API from Amazon DataZone — 2 operation(s) for datazone environment blueprints.
  name: Amazon DataZone Datazone Environment Blueprints API
  phrasing_intents:
  - id: CreateEnvironmentBlueprint
    intent: Create an environment blueprint
    question: How do I create a new environment blueprint for my domain?
  - id: ListEnvironmentBlueprints
    intent: List environment blueprints in a domain
    question: Which environment blueprints exist in my DataZone domain?
  - id: DeleteEnvironmentBlueprint
    intent: Delete an environment blueprint
    question: How do I delete an environment blueprint from a domain?
  - id: GetEnvironmentBlueprint
    intent: Get an environment blueprint
    question: What provisioning properties does a specific environment blueprint have?
  - id: UpdateEnvironmentBlueprint
    intent: Update an environment blueprint
    question: Can I change the provisioning properties of an existing blueprint?
  phrasing_ops: 5
  slug: amazon-datazone-environment-blueprints-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Environment Profiles API from Amazon DataZone — 2 operation(s) for datazone environment profiles.
  name: Amazon DataZone Datazone Environment Profiles API
  phrasing_intents:
  - id: CreateEnvironmentProfile
    intent: Create an environment profile
    question: How do I create an environment profile for a project?
  - id: ListEnvironmentProfiles
    intent: List environment profiles in a domain
    question: Which environment profiles exist in my DataZone domain?
  - id: DeleteEnvironmentProfile
    intent: Delete an environment profile
    question: How do I delete an environment profile?
  - id: GetEnvironmentProfile
    intent: Get an environment profile
    question: What blueprint and project does a given environment profile use?
  - id: UpdateEnvironmentProfile
    intent: Update an environment profile
    question: Can I change the user parameters of an existing environment profile?
  phrasing_ops: 5
  slug: amazon-datazone-environment-profiles-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Filters API from Amazon DataZone — 2 operation(s) for datazone filters.
  name: Amazon DataZone Datazone Filters API
  phrasing_intents:
  - id: CreateAssetFilter
    intent: Create a filter on a data asset
    question: How do I create a controlled view of a data asset by filtering columns?
  - id: ListAssetFilters
    intent: List filters on a data asset
    question: Which column and row filters are applied to a data asset?
  - id: DeleteAssetFilter
    intent: Delete a data asset filter
    question: How do I remove a filter from a data asset?
  - id: GetAssetFilter
    intent: Get a data asset filter
    question: What columns and row filters does a specific asset filter apply?
  - id: UpdateAssetFilter
    intent: Update a data asset filter
    question: Can I change the column selection of an existing asset filter?
  phrasing_ops: 5
  slug: amazon-datazone-filters-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Form Types API from Amazon DataZone — 2 operation(s) for datazone form types.
  name: Amazon DataZone Datazone Form Types API
  phrasing_intents:
  - id: DeleteFormType
    intent: Delete a metadata form type
    question: How do I remove a metadata form type from a domain?
  - id: GetFormType
    intent: Get a metadata form type
    question: What fields and validation rules does a metadata form type define?
  - id: CreateFormType
    intent: Create a metadata form type
    question: How do I define a new form type for metadata collection?
  phrasing_ops: 3
  slug: amazon-datazone-form-types-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Glossaries API from Amazon DataZone — 2 operation(s) for datazone glossaries.
  name: Amazon DataZone Datazone Glossaries API
  phrasing_intents:
  - id: CreateGlossary
    intent: Create a business glossary
    question: How do I create a business glossary in DataZone?
  - id: GetGlossary
    intent: Get a business glossary
    question: How do I look up a business glossary by ID?
  - id: UpdateGlossary
    intent: Update a business glossary
    question: How do I rename a business glossary?
  - id: DeleteGlossary
    intent: Delete a business glossary
    question: How do I delete a business glossary?
  phrasing_ops: 4
  slug: amazon-datazone-glossaries-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Glossary Terms API from Amazon DataZone — 2 operation(s) for datazone glossary terms.
  name: Amazon DataZone Datazone Glossary Terms API
  phrasing_intents:
  - id: CreateGlossaryTerm
    intent: Create a business glossary term
    question: How do I add a new business term to a glossary?
  - id: GetGlossaryTerm
    intent: Get a business glossary term
    question: What does a particular glossary term mean?
  - id: UpdateGlossaryTerm
    intent: Update a business glossary term
    question: Can I change the long description of an existing glossary term?
  - id: DeleteGlossaryTerm
    intent: Delete a business glossary term
    question: How do I remove a business glossary term from DataZone?
  phrasing_ops: 4
  slug: amazon-datazone-glossary-terms-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Group Profiles API from Amazon DataZone — 2 operation(s) for datazone group profiles.
  name: Amazon DataZone Datazone Group Profiles API
  phrasing_intents:
  - id: CreateGroupProfile
    intent: Create a group profile
    question: How do I create a group profile for a group in DataZone?
  - id: GetGroupProfile
    intent: Get a group profile
    question: What role and status does a group profile have?
  - id: UpdateGroupProfile
    intent: Update a group profile's status
    question: How do I deactivate a group profile?
  phrasing_ops: 3
  slug: amazon-datazone-group-profiles-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Lineage API from Amazon DataZone — 3 operation(s) for datazone lineage.
  name: Amazon DataZone Datazone Lineage API
  phrasing_intents:
  - id: DeleteLineageEvent
    intent: Delete a data lineage event
    question: Can I remove a lineage event from a domain?
  - id: GetLineageEvent
    intent: Get a data lineage event
    question: What happened in a specific data lineage event?
  - id: GetLineageNode
    intent: Get a data lineage node
    question: What does a data lineage node contain?
  - id: ListLineageEvents
    intent: List data lineage events
    question: Which lineage events have been processed in my domain?
  - id: PostLineageEvent
    intent: Post a data lineage event
    question: How do I record a data lineage event in DataZone?
  phrasing_ops: 5
  slug: amazon-datazone-lineage-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Metadata Generation Runs API from Amazon DataZone — 2 operation(s) for datazone metadata generation runs.
  name: Amazon DataZone Datazone Metadata Generation Runs API
  phrasing_intents:
  - id: StartMetadataGenerationRun
    intent: Start a metadata generation run
    question: How do I generate business descriptions for a table with AI?
  - id: ListMetadataGenerationRuns
    intent: List metadata generation runs
    question: Which automated metadata generation runs have run in my domain?
  - id: GetMetadataGenerationRun
    intent: Get a metadata generation run
    question: What status is a particular metadata generation run in?
  phrasing_ops: 3
  slug: amazon-datazone-metadata-generation-runs-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Notebook Runs API from Amazon DataZone — 2 operation(s) for datazone notebook runs.
  name: Amazon DataZone Datazone Notebook Runs API
  phrasing_intents:
  - id: StartNotebookRun
    intent: Start a notebook run
    question: How do I run a SageMaker Studio notebook in a project?
  - id: ListNotebookRuns
    intent: List notebook runs in a project
    question: Which SageMaker Studio notebook runs have been executed in my project?
  - id: GetNotebookRun
    intent: Get a notebook run
    question: What are the details of a specific notebook run?
  phrasing_ops: 3
  slug: amazon-datazone-notebook-runs-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Notebooks API from Amazon DataZone — 2 operation(s) for datazone notebooks.
  name: Amazon DataZone Datazone Notebooks API
  phrasing_intents:
  - id: CreateNotebook
    intent: Create a notebook in a project
    question: How do I create a new SageMaker Unified Studio notebook?
  - id: ListNotebooks
    intent: List notebooks in a project
    question: Which SageMaker Unified Studio notebooks belong to a project?
  - id: GetNotebook
    intent: Get a SageMaker Unified Studio notebook
    question: What are the details of a notebook in Unified Studio?
  - id: UpdateNotebook
    intent: Update a notebook
    question: How do I rename or change the status of a notebook?
  - id: DeleteNotebook
    intent: Delete a SageMaker Unified Studio notebook
    question: Can I delete a notebook by its ID?
  phrasing_ops: 5
  slug: amazon-datazone-notebooks-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Operations API from Amazon DataZone — 41 operation(s) for datazone operations.
  name: Amazon DataZone Datazone Operations API
  phrasing_intents:
  - id: AcceptPredictions
    intent: Accept automatically generated asset metadata
    question: How do I accept the business metadata predictions DataZone generated for my asset?
  - id: AcceptSubscriptionRequest
    intent: Accept a request to subscribe to an asset
    question: How do I approve a data consumer's request to subscribe to an asset?
  - id: AddEntityOwner
    intent: Add an owner to a domain unit
    question: How do I make a user the owner of a domain unit like a project or environment?
  - id: AddPolicyGrant
    intent: Grant a policy to a domain unit
    question: How do I give a user or group permissions on a domain unit?
  - id: AssociateEnvironmentRole
    intent: Associate an environment role with an environment
    question: How do I attach an IAM role to an environment?
  - id: DisassociateEnvironmentRole
    intent: Disassociate an environment role from an environment
    question: How do I detach an environment role from an environment?
  - id: AssociateGovernedTerms
    intent: Associate governed terms with an asset
    question: How do I tag an asset with governed glossary terms?
  - id: BatchGetAttributesMetadata
    intent: Get attribute metadata for an asset
    question: How do I read the metadata of a column on an asset?
  phrasing_ops: 43
  slug: amazon-datazone-operations-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Project Profiles API from Amazon DataZone — 2 operation(s) for datazone project profiles.
  name: Amazon DataZone Datazone Project Profiles API
  phrasing_intents:
  - id: CreateProjectProfile
    intent: Create a project profile
    question: How do I create a new project profile for a domain?
  - id: ListProjectProfiles
    intent: List project profiles in a domain
    question: Which project profiles exist in my DataZone domain?
  - id: DeleteProjectProfile
    intent: Delete a project profile
    question: How do I delete a project profile?
  - id: GetProjectProfile
    intent: Get a project profile
    question: What are the details of one project profile?
  - id: UpdateProjectProfile
    intent: Update a project profile
    question: How do I change the status or tags of an existing project profile?
  phrasing_ops: 5
  slug: amazon-datazone-project-profiles-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Revisions API from Amazon DataZone — 2 operation(s) for datazone revisions.
  name: Amazon DataZone Datazone Revisions API
  phrasing_intents:
  - id: ListAssetRevisions
    intent: List revisions of an asset
    question: Who changed an asset and when?
  - id: CreateAssetRevision
    intent: Create a revision of an asset
    question: How do I version an existing asset?
  - id: ListDataProductRevisions
    intent: List revisions of a data product
    question: What revisions exist for a data product?
  - id: CreateDataProductRevision
    intent: Create a revision of a data product
    question: How do I version a data product?
  phrasing_ops: 4
  slug: amazon-datazone-revisions-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Rules API from Amazon DataZone — 2 operation(s) for datazone rules.
  name: Amazon DataZone Datazone Rules API
  phrasing_intents:
  - id: CreateRule
    intent: Create a domain rule
    question: How do I create a rule that enforces metadata when publishing assets?
  - id: GetRule
    intent: Get a domain rule
    question: What target and action does a given rule have?
  - id: UpdateRule
    intent: Update a domain rule
    question: Can I change the description of an existing rule?
  - id: DeleteRule
    intent: Delete a domain rule
    question: How do I remove a rule from a domain?
  phrasing_ops: 4
  slug: amazon-datazone-rules-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Runs API from Amazon DataZone — 2 operation(s) for datazone runs.
  name: Amazon DataZone Datazone Runs API
  phrasing_intents:
  - id: ListJobRuns
    intent: List runs of a domain job
    question: Which runs of a job in my DataZone domain succeeded or failed?
  - id: StartDataSourceRun
    intent: Start a data source run
    question: How do I kick off a new run of a data source?
  - id: ListDataSourceRuns
    intent: List runs of a data source
    question: What runs have been executed against a data source in my domain?
  phrasing_ops: 3
  slug: amazon-datazone-runs-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Subscription Grants API from Amazon DataZone — 2 operation(s) for datazone subscription grants.
  name: Amazon DataZone Datazone Subscription Grants API
  phrasing_intents:
  - id: CreateSubscriptionGrant
    intent: Grant access to a listing
    question: How do I give a user or group access to a listing?
  - id: ListSubscriptionGrants
    intent: List subscription grants in a domain
    question: Which users or groups have been granted access to a listing in my DataZone domain?
  - id: DeleteSubscriptionGrant
    intent: Revoke a subscription grant
    question: How do I revoke someone's access to a listing?
  - id: GetSubscriptionGrant
    intent: Get a subscription grant
    question: What does a specific subscription grant cover?
  phrasing_ops: 4
  slug: amazon-datazone-subscription-grants-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Subscription Requests API from Amazon DataZone — 2 operation(s) for datazone subscription requests.
  name: Amazon DataZone Datazone Subscription Requests API
  phrasing_intents:
  - id: CreateSubscriptionRequest
    intent: Request a subscription to a listing
    question: How do I ask a user to subscribe to a published listing?
  - id: ListSubscriptionRequests
    intent: List subscription requests in a domain
    question: Which users have asked to subscribe to a listing in my DataZone domain?
  - id: DeleteSubscriptionRequest
    intent: Delete a subscription request
    question: How do I withdraw a subscription request I submitted?
  - id: GetSubscriptionRequestDetails
    intent: Get a subscription request
    question: What are the details of a specific subscription request?
  - id: UpdateSubscriptionRequest
    intent: Update a subscription request
    question: Can I change the reason on a subscription request after creating it?
  phrasing_ops: 5
  slug: amazon-datazone-subscription-requests-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Subscription Targets API from Amazon DataZone — 2 operation(s) for datazone subscription targets.
  name: Amazon DataZone Datazone Subscription Targets API
  phrasing_intents:
  - id: CreateSubscriptionTarget
    intent: Create a subscription target
    question: How do I create a subscription target so consumers can subscribe to my assets?
  - id: ListSubscriptionTargets
    intent: List subscription targets in an environment
    question: Which subscription targets exist in my DataZone environment?
  - id: DeleteSubscriptionTarget
    intent: Delete a subscription target
    question: How do I remove a subscription target so no one can subscribe to it?
  - id: GetSubscriptionTarget
    intent: Get a subscription target
    question: What are the settings of one subscription target?
  - id: UpdateSubscriptionTarget
    intent: Update a subscription target
    question: Can I change the authorized principals on an existing subscription target?
  phrasing_ops: 5
  slug: amazon-datazone-subscription-targets-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Tags API from Amazon DataZone — 1 operation(s) for datazone tags.
  name: Amazon DataZone Datazone Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a DataZone resource
    question: What tags are attached to a DataZone project or domain?
  - id: TagResource
    intent: Tag a DataZone resource
    question: How do I add tags to a DataZone project?
  - id: UntagResource
    intent: Remove tags from a DataZone resource
    question: How do I remove a tag from a DataZone resource?
  phrasing_ops: 3
  slug: amazon-datazone-tags-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone Time Series Data Points API from Amazon DataZone — 2 operation(s) for datazone time series data points.
  name: Amazon DataZone Datazone Time Series Data Points API
  phrasing_intents:
  - id: DeleteTimeSeriesDataPoints
    intent: Delete a time series form from an asset
    question: How do I remove a time series form from a device?
  - id: ListTimeSeriesDataPoints
    intent: List time series data points for an asset
    question: How do I pull time series data points for a sensor or device in DataZone?
  - id: PostTimeSeriesDataPoints
    intent: Post time series data points to an asset
    question: How do I send sensor readings into DataZone for a device?
  - id: GetTimeSeriesDataPoint
    intent: Get one time series data point
    question: How do I read a single time series data point for a device?
  phrasing_ops: 4
  slug: amazon-datazone-time-series-data-points-api
- baseURL: https://datazone.amazonaws.com
  baseurl_source: declared
  description: The Datazone User Profiles API from Amazon DataZone — 2 operation(s) for datazone user profiles.
  name: Amazon DataZone Datazone User Profiles API
  phrasing_intents:
  - id: CreateUserProfile
    intent: Create a user profile in a domain
    question: How do I create a user profile for a new user in a DataZone domain?
  - id: GetUserProfile
    intent: Get a user profile
    question: What is the status of a user profile in a domain?
  - id: UpdateUserProfile
    intent: Update a user profile's status
    question: How do I deactivate a user profile?
  phrasing_ops: 3
  slug: amazon-datazone-user-profiles-api
arazzos:
- description: List pending subscription requests and active subscriptions to audit data access.
  name: Amazon DataZone Audit Domain Subscriptions
  slug: amazon-datazone-audit-domain-subscriptions-workflow
- description: Create a domain, wait for it to be AVAILABLE, then create a project inside it.
  name: Amazon DataZone Bootstrap Domain and Project
  slug: amazon-datazone-bootstrap-domain-and-project-workflow
- description: Create a data asset in a project and read it back to confirm cataloging.
  name: Amazon DataZone Catalog a Data Asset
  slug: amazon-datazone-catalog-asset-workflow
- description: Search catalog listings, then raise a subscription request for the first match.
  name: Amazon DataZone Discover and Subscribe
  slug: amazon-datazone-discover-and-subscribe-workflow
- description: Create a project, catalog an asset, and provision an environment in one workspace flow.
  name: Amazon DataZone Onboard Data Workspace
  slug: amazon-datazone-onboard-data-workspace-workflow
- description: Create a DataZone domain and poll until it becomes AVAILABLE.
  name: Amazon DataZone Provision Domain
  slug: amazon-datazone-provision-domain-workflow
- description: Create a project environment and poll the environment list until it is ACTIVE.
  name: Amazon DataZone Provision Environment
  slug: amazon-datazone-provision-environment-workflow
- description: Create a project, catalog an asset in it, then search the catalog for the listing.
  name: Amazon DataZone Publish Data Product
  slug: amazon-datazone-publish-data-product-workflow
- description: Read a project, update its description, then read it back to confirm the change.
  name: Amazon DataZone Rename Project
  slug: amazon-datazone-rename-project-workflow
- description: Create a subscription request, then poll the request list until it leaves PENDING.
  name: Amazon DataZone Request and Track Subscription
  slug: amazon-datazone-request-and-track-subscription-workflow
- description: List projects in a domain and branch to delete the domain only when it is empty.
  name: Amazon DataZone Teardown Domain
  slug: amazon-datazone-teardown-domain-workflow
- description: Confirm a project exists, delete it, then verify the delete via a 404 read-back.
  name: Amazon DataZone Teardown Project
  slug: amazon-datazone-teardown-project-workflow
artifact_total: 320
collections:
- collection_type: postman
  name: Amazon DataZone API
  slug: postman-amazon-datazone
- collection_type: open
  name: Amazon DataZone Assets API
  slug: open-amazon-datazone-assets-api
- collection_type: open
  name: Amazon DataZone Assets Domains API
  slug: open-amazon-datazone-domains-api
- collection_type: open
  name: Amazon DataZone Assets Environments API
  slug: open-amazon-datazone-environments-api
- collection_type: open
  name: Amazon DataZone Assets Listings API
  slug: open-amazon-datazone-listings-api
- collection_type: open
  name: Amazon DataZone Assets Projects API
  slug: open-amazon-datazone-projects-api
- collection_type: open
  name: Amazon DataZone Assets Subscriptions API
  slug: open-amazon-datazone-subscriptions-api
- collection_type: open
  name: Amazon DataZone API
  slug: open-amazon-datazone
common:
- group: design
  href: https://artifacts.apis.io/amazon-datazone/rules/amazon-datazone-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-datazone-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/rules/amazon-datazone-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-datazone-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/rules/amazon-datazone-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-datazone-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/vocabulary/amazon-datazone-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-datazone-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-datazone/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/data-model/amazon-datazone-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-datazone-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-datazone/cli/amazon-datazone-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-datazone-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-datazone/changelog/amazon-datazone-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-datazone-changelog.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/conventions/amazon-datazone-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-datazone-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/conventions/amazon-datazone-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-datazone-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-datazone/lifecycle/amazon-datazone-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-datazone-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/errors/amazon-datazone-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-datazone-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/conformance/amazon-datazone-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-datazone-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-datazone/llms/amazon-datazone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-datazone-llms.txt
- group: build
  href: https://artifacts.apis.io/amazon-datazone/mcp/amazon-datazone-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-datazone-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-datazone/mcp/amazon-datazone-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-datazone-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-datazone/well-known/amazon-datazone-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-datazone-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-datazone/well-known/amazon-datazone-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-datazone-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-datazone/hosts/amazon-datazone-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-datazone-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-datazone/vendors/amazon-datazone-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-datazone-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-datazone/packages/amazon-datazone-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-datazone-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-datazone/packages/amazon-datazone-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-datazone-packages.yml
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
- group: commercial
  href: https://artifacts.apis.io/amazon-datazone/plans/amazon-datazone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-datazone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-datazone/rate-limits/amazon-datazone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-datazone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-datazone/finops/amazon-datazone-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-datazone-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-datazone/capabilities/amazon-datazone-capability-edges.yml
  title: Amazon DataZone Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-datazone-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/datazone/
- group: agent
  href: https://artifacts.apis.io/amazon-datazone/agentic-access/amazon-datazone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-datazone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-datazone/security/amazon-datazone-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-datazone-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-datazone/security/amazon-datazone-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-datazone-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-datazone/security/amazon-datazone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-datazone-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-datazone/authentication/amazon-datazone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-datazone-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-datazone/overview
- group: design
  href: https://artifacts.apis.io/amazon-datazone/arazzo/amazon-datazone-audit-domain-subscriptions-workflow.yml
  title: Amazon DataZone Audit Domain Subscriptions
  type: Arazzo
  url: arazzo/amazon-datazone-audit-domain-subscriptions-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/arazzo/amazon-datazone-bootstrap-domain-and-project-workflow.yml
  title: Amazon DataZone Bootstrap Domain and Project
  type: Arazzo
  url: arazzo/amazon-datazone-bootstrap-domain-and-project-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/arazzo/amazon-datazone-catalog-asset-workflow.yml
  title: Amazon DataZone Catalog a Data Asset
  type: Arazzo
  url: arazzo/amazon-datazone-catalog-asset-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/arazzo/amazon-datazone-discover-and-subscribe-workflow.yml
  title: Amazon DataZone Discover and Subscribe
  type: Arazzo
  url: arazzo/amazon-datazone-discover-and-subscribe-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/arazzo/amazon-datazone-onboard-data-workspace-workflow.yml
  title: Amazon DataZone Onboard Data Workspace
  type: Arazzo
  url: arazzo/amazon-datazone-onboard-data-workspace-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/arazzo/amazon-datazone-provision-domain-workflow.yml
  title: Amazon DataZone Provision Domain
  type: Arazzo
  url: arazzo/amazon-datazone-provision-domain-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/arazzo/amazon-datazone-provision-environment-workflow.yml
  title: Amazon DataZone Provision Environment
  type: Arazzo
  url: arazzo/amazon-datazone-provision-environment-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/arazzo/amazon-datazone-publish-data-product-workflow.yml
  title: Amazon DataZone Publish Data Product
  type: Arazzo
  url: arazzo/amazon-datazone-publish-data-product-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/arazzo/amazon-datazone-rename-project-workflow.yml
  title: Amazon DataZone Rename Project
  type: Arazzo
  url: arazzo/amazon-datazone-rename-project-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/arazzo/amazon-datazone-request-and-track-subscription-workflow.yml
  title: Amazon DataZone Request and Track Subscription
  type: Arazzo
  url: arazzo/amazon-datazone-request-and-track-subscription-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/arazzo/amazon-datazone-teardown-domain-workflow.yml
  title: Amazon DataZone Teardown Domain
  type: Arazzo
  url: arazzo/amazon-datazone-teardown-domain-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/arazzo/amazon-datazone-teardown-project-workflow.yml
  title: Amazon DataZone Teardown Project
  type: Arazzo
  url: arazzo/amazon-datazone-teardown-project-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/datazone/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/datazone/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/datazone/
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
  url: https://aws.amazon.com/blogs/big-data/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/datazone/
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
  href: https://artifacts.apis.io/amazon-datazone/rules/amazon-datazone-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-datazone-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-datazone/vocabulary/amazon-datazone-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-datazone-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-datazone/terms/amazon-datazone-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-datazone-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-datazone/privacy/amazon-datazone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-datazone-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-datazone/compliance/amazon-datazone-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-datazone-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-datazone/eligibility/amazon-datazone-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-datazone-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-datazone/ai-preferences/amazon-datazone-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-datazone-ai-preferences.yml
created: '2026-03-16'
description: Amazon DataZone is a data management service that helps you catalog, discover, govern, share, and analyze your data across your organization and beyond. It enables data producers and consumers to collaborate, with built-in governance, data catalog capabilities, and a business data catalog to organize and share data across your AWS environment. DataZone provides domain-based governance, project workspaces, subscription-based access control, and integration with AWS analytics services.
examples:
- key_count: 6
  name: Asset Example
  slug: asset-example
- key_count: 5
  name: Create Asset Request Example
  slug: create-asset-request-example
- key_count: 3
  name: Create Domain Request Example
  slug: create-domain-request-example
- key_count: 4
  name: Create Environment Request Example
  slug: create-environment-request-example
- key_count: 2
  name: Create Project Request Example
  slug: create-project-request-example
- key_count: 6
  name: Domain Example
  slug: domain-example
- key_count: 6
  name: Environment Example
  slug: environment-example
- key_count: 2
  name: Error Example
  slug: error-example
- key_count: 1
  name: List Domains Response Example
  slug: list-domains-response-example
- key_count: 1
  name: List Projects Response Example
  slug: list-projects-response-example
- key_count: 5
  name: Project Example
  slug: project-example
- key_count: 5
  name: Subscription Request Example
  slug: subscription-request-example
features:
- description: Central catalog where data producers publish assets and data consumers can discover, understand, and request access to data products.
  name: Business Data Catalog
- description: Organize data assets, users, and governance policies within domains that reflect your organizational structure and data ownership.
  name: Domain-Based Governance
- description: Built-in request/approval workflow for data consumers to request access to data assets with business justification and audit trail.
  name: Subscription Workflow
- description: Isolated project containers within domains where teams organize their data assets, environments, and members.
  name: Project Workspaces
- description: Automatically provision data access environments with Athena, Glue, Redshift, or other tools when subscriptions are approved.
  name: Analytics Environment Provisioning
- description: Automatically discover and import tables from AWS Glue Data Catalog into DataZone for cataloging and governance.
  name: Glue Data Catalog Integration
- description: Track data lineage across assets to understand data origins, transformations, and dependencies for trust and compliance.
  name: Data Lineage
finops:
- has_sources: true
  method: derived
  name: Amazon DataZone Finops
  primary_unit: 100,000 requests
  service_category: ''
  slug: amazon-datazone-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-datazone.png
integrations:
- description: DataZone integrates with Glue Data Catalog to automatically discover, import, and catalog Glue tables for sharing and governance.
  name: AWS Glue
- description: Catalog Redshift tables and views and govern cross-cluster data sharing through DataZone subscription workflows.
  name: Amazon Redshift
- description: DataZone environments provision Athena as a query engine for subscribers accessing S3-based data assets.
  name: Amazon Athena
- description: Catalog S3-based datasets in DataZone and control access through subscription-based Lake Formation permissions.
  name: Amazon S3
- description: DataZone uses Lake Formation for fine-grained column and row-level access control when subscriptions are approved.
  name: AWS Lake Formation
- description: IAM roles provide domain execution context and identity-based access control for DataZone resources and catalog operations.
  name: AWS IAM
json_schemas:
- name: AcceptSubscriptionRequestOutput
  property_count: 14
  slug: amazon-datazone-accept-subscription-request-output
- name: CreateAccountPoolInput
  property_count: 5
  slug: amazon-datazone-create-account-pool-input
- name: CreateAccountPoolOutput
  property_count: 11
  slug: amazon-datazone-create-account-pool-output
- name: CreateAssetFilterInput
  property_count: 6
  slug: amazon-datazone-create-asset-filter-input
- name: CreateAssetFilterOutput
  property_count: 11
  slug: amazon-datazone-create-asset-filter-output
- name: CreateAssetRevisionInput
  property_count: 9
  slug: amazon-datazone-create-asset-revision-input
- name: CreateAssetRevisionOutput
  property_count: 20
  slug: amazon-datazone-create-asset-revision-output
- name: CreateAssetTypeInput
  property_count: 5
  slug: amazon-datazone-create-asset-type-input
- name: CreateAssetTypeOutput
  property_count: 12
  slug: amazon-datazone-create-asset-type-output
- name: CreateConnectionInput
  property_count: 10
  slug: amazon-datazone-create-connection-input
- name: CreateConnectionOutput
  property_count: 12
  slug: amazon-datazone-create-connection-output
- name: CreateDataProductInput
  property_count: 8
  slug: amazon-datazone-create-data-product-input
- name: CreateDataProductOutput
  property_count: 14
  slug: amazon-datazone-create-data-product-output
- name: CreateDataProductRevisionInput
  property_count: 8
  slug: amazon-datazone-create-data-product-revision-input
- name: CreateDataProductRevisionOutput
  property_count: 14
  slug: amazon-datazone-create-data-product-revision-output
- name: CreateDataSourceInput
  property_count: 14
  slug: amazon-datazone-create-data-source-input
- name: CreateDataSourceOutput
  property_count: 21
  slug: amazon-datazone-create-data-source-output
- name: CreateDesignationInput
  property_count: 5
  slug: amazon-datazone-create-designation-input
- name: CreateDesignationOutput
  property_count: 10
  slug: amazon-datazone-create-designation-output
- name: CreateDomainUnitInput
  property_count: 5
  slug: amazon-datazone-create-domain-unit-input
- name: CreateDomainUnitOutput
  property_count: 9
  slug: amazon-datazone-create-domain-unit-output
- name: CreateEnvironmentActionInput
  property_count: 5
  slug: amazon-datazone-create-environment-action-input
- name: CreateEnvironmentActionOutput
  property_count: 6
  slug: amazon-datazone-create-environment-action-output
- name: CreateEnvironmentBlueprintInput
  property_count: 6
  slug: amazon-datazone-create-environment-blueprint-input
- name: CreateEnvironmentBlueprintOutput
  property_count: 11
  slug: amazon-datazone-create-environment-blueprint-output
- name: CreateEnvironmentProfileInput
  property_count: 8
  slug: amazon-datazone-create-environment-profile-input
- name: CreateEnvironmentProfileOutput
  property_count: 12
  slug: amazon-datazone-create-environment-profile-output
- name: CreateFormTypeInput
  property_count: 6
  slug: amazon-datazone-create-form-type-input
- name: CreateFormTypeOutput
  property_count: 7
  slug: amazon-datazone-create-form-type-output
- name: CreateGlossaryInput
  property_count: 7
  slug: amazon-datazone-create-glossary-input
- name: CreateGlossaryOutput
  property_count: 7
  slug: amazon-datazone-create-glossary-output
- name: CreateGlossaryTermInput
  property_count: 8
  slug: amazon-datazone-create-glossary-term-input
- name: CreateGlossaryTermOutput
  property_count: 9
  slug: amazon-datazone-create-glossary-term-output
- name: CreateGroupProfileInput
  property_count: 4
  slug: amazon-datazone-create-group-profile-input
- name: CreateGroupProfileOutput
  property_count: 6
  slug: amazon-datazone-create-group-profile-output
- name: CreateNotebookInput
  property_count: 8
  slug: amazon-datazone-create-notebook-input
- name: CreateNotebookOutput
  property_count: 21
  slug: amazon-datazone-create-notebook-output
- name: CreateProjectProfileInput
  property_count: 9
  slug: amazon-datazone-create-project-profile-input
- name: CreateProjectProfileOutput
  property_count: 13
  slug: amazon-datazone-create-project-profile-output
- name: CreateRuleInput
  property_count: 8
  slug: amazon-datazone-create-rule-input
- name: CreateRuleOutput
  property_count: 11
  slug: amazon-datazone-create-rule-output
- name: CreateSubscriptionGrantInput
  property_count: 6
  slug: amazon-datazone-create-subscription-grant-input
- name: CreateSubscriptionGrantOutput
  property_count: 12
  slug: amazon-datazone-create-subscription-grant-output
- name: CreateSubscriptionRequestInput
  property_count: 8
  slug: amazon-datazone-create-subscription-request-input
- name: CreateSubscriptionRequestOutput
  property_count: 14
  slug: amazon-datazone-create-subscription-request-output
- name: CreateSubscriptionTargetInput
  property_count: 11
  slug: amazon-datazone-create-subscription-target-input
- name: CreateSubscriptionTargetOutput
  property_count: 16
  slug: amazon-datazone-create-subscription-target-output
- name: CreateUserProfileInput
  property_count: 5
  slug: amazon-datazone-create-user-profile-input
- name: CreateUserProfileOutput
  property_count: 5
  slug: amazon-datazone-create-user-profile-output
- name: DeleteAssetTypeInput
  property_count: 2
  slug: amazon-datazone-delete-asset-type-input
- name: DeleteAssetTypeOutput
  property_count: 0
  slug: amazon-datazone-delete-asset-type-output
- name: DeleteDataExportConfigurationInput
  property_count: 1
  slug: amazon-datazone-delete-data-export-configuration-input
- name: DeleteDataExportConfigurationOutput
  property_count: 0
  slug: amazon-datazone-delete-data-export-configuration-output
- name: DeleteDataProductInput
  property_count: 2
  slug: amazon-datazone-delete-data-product-input
- name: DeleteDataProductOutput
  property_count: 0
  slug: amazon-datazone-delete-data-product-output
- name: DeleteDataSourceOutput
  property_count: 22
  slug: amazon-datazone-delete-data-source-output
- name: DeleteEnvironmentBlueprintConfigurationInput
  property_count: 2
  slug: amazon-datazone-delete-environment-blueprint-configuration-input
- name: DeleteFormTypeInput
  property_count: 2
  slug: amazon-datazone-delete-form-type-input
- name: DeleteFormTypeOutput
  property_count: 0
  slug: amazon-datazone-delete-form-type-output
- name: DeleteGlossaryInput
  property_count: 2
  slug: amazon-datazone-delete-glossary-input
- name: DeleteGlossaryTermInput
  property_count: 2
  slug: amazon-datazone-delete-glossary-term-input
- name: DeleteSubscriptionGrantOutput
  property_count: 12
  slug: amazon-datazone-delete-subscription-grant-output
- name: DeleteTimeSeriesDataPointsInput
  property_count: 5
  slug: amazon-datazone-delete-time-series-data-points-input
- name: GetAccountPoolOutput
  property_count: 11
  slug: amazon-datazone-get-account-pool-output
- name: GetAssetFilterOutput
  property_count: 11
  slug: amazon-datazone-get-asset-filter-output
- name: GetAssetTypeInput
  property_count: 3
  slug: amazon-datazone-get-asset-type-input
- name: GetAssetTypeOutput
  property_count: 12
  slug: amazon-datazone-get-asset-type-output
- name: GetConnectionOutput
  property_count: 14
  slug: amazon-datazone-get-connection-output
- name: GetDataExportConfigurationInput
  property_count: 1
  slug: amazon-datazone-get-data-export-configuration-input
- name: GetDataExportConfigurationOutput
  property_count: 6
  slug: amazon-datazone-get-data-export-configuration-output
- name: GetDataProductInput
  property_count: 3
  slug: amazon-datazone-get-data-product-input
- name: GetDataProductOutput
  property_count: 14
  slug: amazon-datazone-get-data-product-output
- name: GetDataSourceOutput
  property_count: 23
  slug: amazon-datazone-get-data-source-output
- name: GetDesignationOutput
  property_count: 10
  slug: amazon-datazone-get-designation-output
- name: GetDomainUnitOutput
  property_count: 10
  slug: amazon-datazone-get-domain-unit-output
- name: GetEnvironmentActionOutput
  property_count: 6
  slug: amazon-datazone-get-environment-action-output
- name: GetEnvironmentBlueprintConfigurationOutput
  property_count: 12
  slug: amazon-datazone-get-environment-blueprint-configuration-output
- name: GetEnvironmentBlueprintOutput
  property_count: 11
  slug: amazon-datazone-get-environment-blueprint-output
- name: GetEnvironmentProfileOutput
  property_count: 12
  slug: amazon-datazone-get-environment-profile-output
- name: GetFormTypeInput
  property_count: 3
  slug: amazon-datazone-get-form-type-input
- name: GetFormTypeOutput
  property_count: 12
  slug: amazon-datazone-get-form-type-output
- name: GetGlossaryOutput
  property_count: 11
  slug: amazon-datazone-get-glossary-output
- name: GetGlossaryTermOutput
  property_count: 13
  slug: amazon-datazone-get-glossary-term-output
- name: GetGroupProfileInput
  property_count: 2
  slug: amazon-datazone-get-group-profile-input
- name: GetGroupProfileOutput
  property_count: 6
  slug: amazon-datazone-get-group-profile-output
- name: GetLineageEventOutput
  property_count: 7
  slug: amazon-datazone-get-lineage-event-output
- name: GetLineageNodeInput
  property_count: 3
  slug: amazon-datazone-get-lineage-node-input
- name: GetLineageNodeOutput
  property_count: 15
  slug: amazon-datazone-get-lineage-node-output
- name: GetMetadataGenerationRunInput
  property_count: 3
  slug: amazon-datazone-get-metadata-generation-run-input
- name: GetMetadataGenerationRunOutput
  property_count: 10
  slug: amazon-datazone-get-metadata-generation-run-output
- name: GetNotebookOutput
  property_count: 21
  slug: amazon-datazone-get-notebook-output
- name: GetNotebookRunInput
  property_count: 2
  slug: amazon-datazone-get-notebook-run-input
- name: GetNotebookRunOutput
  property_count: 23
  slug: amazon-datazone-get-notebook-run-output
- name: GetProjectProfileOutput
  property_count: 13
  slug: amazon-datazone-get-project-profile-output
- name: GetRuleInput
  property_count: 3
  slug: amazon-datazone-get-rule-input
- name: GetRuleOutput
  property_count: 14
  slug: amazon-datazone-get-rule-output
- name: GetSubscriptionGrantOutput
  property_count: 12
  slug: amazon-datazone-get-subscription-grant-output
- name: GetSubscriptionRequestDetailsOutput
  property_count: 14
  slug: amazon-datazone-get-subscription-request-details-output
- name: GetSubscriptionTargetOutput
  property_count: 16
  slug: amazon-datazone-get-subscription-target-output
- name: GetTimeSeriesDataPointInput
  property_count: 5
  slug: amazon-datazone-get-time-series-data-point-input
- name: GetTimeSeriesDataPointOutput
  property_count: 5
  slug: amazon-datazone-get-time-series-data-point-output
- name: GetUserProfileInput
  property_count: 4
  slug: amazon-datazone-get-user-profile-input
- name: GetUserProfileOutput
  property_count: 5
  slug: amazon-datazone-get-user-profile-output
- name: ListAccountPoolsInput
  property_count: 6
  slug: amazon-datazone-list-account-pools-input
- name: ListAssetFiltersInput
  property_count: 5
  slug: amazon-datazone-list-asset-filters-input
- name: ListAssetFiltersOutput
  property_count: 2
  slug: amazon-datazone-list-asset-filters-output
- name: ListAssetRevisionsInput
  property_count: 4
  slug: amazon-datazone-list-asset-revisions-input
- name: ListConnectionsInput
  property_count: 10
  slug: amazon-datazone-list-connections-input
- name: ListDataProductRevisionsInput
  property_count: 4
  slug: amazon-datazone-list-data-product-revisions-input
- name: ListDataSourceRunsInput
  property_count: 5
  slug: amazon-datazone-list-data-source-runs-input
- name: ListDataSourceRunsOutput
  property_count: 2
  slug: amazon-datazone-list-data-source-runs-output
- name: ListDataSourcesInput
  property_count: 9
  slug: amazon-datazone-list-data-sources-input
- name: ListDesignationsInput
  property_count: 3
  slug: amazon-datazone-list-designations-input
- name: ListDomainUnitsForParentInput
  property_count: 4
  slug: amazon-datazone-list-domain-units-for-parent-input
- name: ListDomainUnitsForParentOutput
  property_count: 2
  slug: amazon-datazone-list-domain-units-for-parent-output
- name: ListEnvironmentActionsInput
  property_count: 4
  slug: amazon-datazone-list-environment-actions-input
- name: ListEnvironmentActionsOutput
  property_count: 2
  slug: amazon-datazone-list-environment-actions-output
- name: ListEnvironmentBlueprintConfigurationsInput
  property_count: 3
  slug: amazon-datazone-list-environment-blueprint-configurations-input
- name: ListEnvironmentBlueprintConfigurationsOutput
  property_count: 2
  slug: amazon-datazone-list-environment-blueprint-configurations-output
- name: ListEnvironmentBlueprintsInput
  property_count: 5
  slug: amazon-datazone-list-environment-blueprints-input
- name: ListEnvironmentProfilesInput
  property_count: 8
  slug: amazon-datazone-list-environment-profiles-input
- name: ListJobRunsInput
  property_count: 6
  slug: amazon-datazone-list-job-runs-input
- name: ListJobRunsOutput
  property_count: 2
  slug: amazon-datazone-list-job-runs-output
- name: ListLineageEventsInput
  property_count: 7
  slug: amazon-datazone-list-lineage-events-input
- name: ListLineageEventsOutput
  property_count: 2
  slug: amazon-datazone-list-lineage-events-output
- name: ListLineageNodeHistoryInput
  property_count: 8
  slug: amazon-datazone-list-lineage-node-history-input
- name: ListMetadataGenerationRunsInput
  property_count: 6
  slug: amazon-datazone-list-metadata-generation-runs-input
- name: ListMetadataGenerationRunsOutput
  property_count: 2
  slug: amazon-datazone-list-metadata-generation-runs-output
- name: ListNotebookRunsInput
  property_count: 8
  slug: amazon-datazone-list-notebook-runs-input
- name: ListNotebookRunsOutput
  property_count: 2
  slug: amazon-datazone-list-notebook-runs-output
- name: ListNotebooksInput
  property_count: 8
  slug: amazon-datazone-list-notebooks-input
- name: ListPolicyGrantsInput
  property_count: 6
  slug: amazon-datazone-list-policy-grants-input
- name: ListProjectProfilesInput
  property_count: 6
  slug: amazon-datazone-list-project-profiles-input
- name: ListRulesInput
  property_count: 11
  slug: amazon-datazone-list-rules-input
- name: ListSubscriptionGrantsInput
  property_count: 13
  slug: amazon-datazone-list-subscription-grants-input
- name: ListSubscriptionGrantsOutput
  property_count: 2
  slug: amazon-datazone-list-subscription-grants-output
- name: ListSubscriptionRequestsInput
  property_count: 12
  slug: amazon-datazone-list-subscription-requests-input
- name: ListSubscriptionRequestsOutput
  property_count: 2
  slug: amazon-datazone-list-subscription-requests-output
- name: ListSubscriptionTargetsInput
  property_count: 6
  slug: amazon-datazone-list-subscription-targets-input
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-datazone-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-datazone-list-tags-for-resource-response
- name: ListTimeSeriesDataPointsInput
  property_count: 8
  slug: amazon-datazone-list-time-series-data-points-input
- name: ListTimeSeriesDataPointsOutput
  property_count: 2
  slug: amazon-datazone-list-time-series-data-points-output
- name: PostLineageEventInput
  property_count: 3
  slug: amazon-datazone-post-lineage-event-input
- name: PostTimeSeriesDataPointsInput
  property_count: 5
  slug: amazon-datazone-post-time-series-data-points-input
- name: PutDataExportConfigurationInput
  property_count: 4
  slug: amazon-datazone-put-data-export-configuration-input
- name: PutDataExportConfigurationOutput
  property_count: 0
  slug: amazon-datazone-put-data-export-configuration-output
- name: PutEnvironmentBlueprintConfigurationInput
  property_count: 11
  slug: amazon-datazone-put-environment-blueprint-configuration-input
- name: PutEnvironmentBlueprintConfigurationOutput
  property_count: 12
  slug: amazon-datazone-put-environment-blueprint-configuration-output
- name: RejectSubscriptionRequestOutput
  property_count: 14
  slug: amazon-datazone-reject-subscription-request-output
- name: StartDataSourceRunInput
  property_count: 3
  slug: amazon-datazone-start-data-source-run-input
- name: StartDataSourceRunOutput
  property_count: 13
  slug: amazon-datazone-start-data-source-run-output
- name: StartMetadataGenerationRunInput
  property_count: 6
  slug: amazon-datazone-start-metadata-generation-run-input
- name: StartMetadataGenerationRunOutput
  property_count: 8
  slug: amazon-datazone-start-metadata-generation-run-output
- name: StartNotebookRunInput
  property_count: 12
  slug: amazon-datazone-start-notebook-run-input
- name: StartNotebookRunOutput
  property_count: 23
  slug: amazon-datazone-start-notebook-run-output
- name: TagResourceRequest
  property_count: 2
  slug: amazon-datazone-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-datazone-tag-resource-response
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-datazone-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-datazone-untag-resource-response
- name: UpdateAccountPoolInput
  property_count: 6
  slug: amazon-datazone-update-account-pool-input
- name: UpdateAccountPoolOutput
  property_count: 11
  slug: amazon-datazone-update-account-pool-output
- name: UpdateAssetFilterOutput
  property_count: 11
  slug: amazon-datazone-update-asset-filter-output
- name: UpdateConnectionInput
  property_count: 6
  slug: amazon-datazone-update-connection-input
- name: UpdateConnectionOutput
  property_count: 12
  slug: amazon-datazone-update-connection-output
- name: UpdateDataSourceOutput
  property_count: 23
  slug: amazon-datazone-update-data-source-output
- name: UpdateDesignationInput
  property_count: 6
  slug: amazon-datazone-update-designation-input
- name: UpdateDesignationOutput
  property_count: 10
  slug: amazon-datazone-update-designation-output
- name: UpdateDomainUnitOutput
  property_count: 10
  slug: amazon-datazone-update-domain-unit-output
- name: UpdateEnvironmentActionInput
  property_count: 6
  slug: amazon-datazone-update-environment-action-input
- name: UpdateEnvironmentBlueprintInput
  property_count: 6
  slug: amazon-datazone-update-environment-blueprint-input
- name: UpdateEnvironmentBlueprintOutput
  property_count: 11
  slug: amazon-datazone-update-environment-blueprint-output
- name: UpdateEnvironmentProfileInput
  property_count: 7
  slug: amazon-datazone-update-environment-profile-input
- name: UpdateEnvironmentProfileOutput
  property_count: 12
  slug: amazon-datazone-update-environment-profile-output
- name: UpdateGlossaryInput
  property_count: 6
  slug: amazon-datazone-update-glossary-input
- name: UpdateGlossaryOutput
  property_count: 7
  slug: amazon-datazone-update-glossary-output
- name: UpdateGlossaryTermInput
  property_count: 8
  slug: amazon-datazone-update-glossary-term-input
- name: UpdateGlossaryTermOutput
  property_count: 9
  slug: amazon-datazone-update-glossary-term-output
- name: UpdateGroupProfileInput
  property_count: 3
  slug: amazon-datazone-update-group-profile-input
- name: UpdateGroupProfileOutput
  property_count: 6
  slug: amazon-datazone-update-group-profile-output
- name: UpdateNotebookInput
  property_count: 11
  slug: amazon-datazone-update-notebook-input
- name: UpdateNotebookOutput
  property_count: 21
  slug: amazon-datazone-update-notebook-output
- name: UpdateProjectProfileInput
  property_count: 10
  slug: amazon-datazone-update-project-profile-input
- name: UpdateProjectProfileOutput
  property_count: 13
  slug: amazon-datazone-update-project-profile-output
- name: UpdateRuleInput
  property_count: 7
  slug: amazon-datazone-update-rule-input
- name: UpdateRuleOutput
  property_count: 13
  slug: amazon-datazone-update-rule-output
- name: UpdateSubscriptionGrantStatusOutput
  property_count: 12
  slug: amazon-datazone-update-subscription-grant-status-output
- name: UpdateSubscriptionRequestOutput
  property_count: 14
  slug: amazon-datazone-update-subscription-request-output
- name: UpdateSubscriptionTargetInput
  property_count: 10
  slug: amazon-datazone-update-subscription-target-input
- name: UpdateSubscriptionTargetOutput
  property_count: 16
  slug: amazon-datazone-update-subscription-target-output
- name: UpdateUserProfileInput
  property_count: 5
  slug: amazon-datazone-update-user-profile-input
- name: UpdateUserProfileOutput
  property_count: 5
  slug: amazon-datazone-update-user-profile-output
- name: Asset
  property_count: 7
  slug: asset
- name: Create Asset Request
  property_count: 5
  slug: create-asset-request
- name: Create Domain Request
  property_count: 4
  slug: create-domain-request
- name: Create Environment Request
  property_count: 5
  slug: create-environment-request
- name: Create Project Request
  property_count: 2
  slug: create-project-request
- name: Domain
  property_count: 7
  slug: domain
- name: Environment
  property_count: 6
  slug: environment
- name: Error
  property_count: 2
  slug: error
- name: List Domains Response
  property_count: 2
  slug: list-domains-response
- name: List Projects Response
  property_count: 2
  slug: list-projects-response
- name: Project
  property_count: 5
  slug: project
- name: Subscription Request
  property_count: 5
  slug: subscription-request
json_structures:
- name: Asset Structure
  property_count: 0
  slug: asset-structure
- name: Create Asset Request Structure
  property_count: 0
  slug: create-asset-request-structure
- name: Create Domain Request Structure
  property_count: 0
  slug: create-domain-request-structure
- name: Create Environment Request Structure
  property_count: 0
  slug: create-environment-request-structure
- name: Create Project Request Structure
  property_count: 0
  slug: create-project-request-structure
- name: Domain Structure
  property_count: 0
  slug: domain-structure
- name: Environment Structure
  property_count: 0
  slug: environment-structure
- name: Error Structure
  property_count: 0
  slug: error-structure
- name: List Domains Response Structure
  property_count: 0
  slug: list-domains-response-structure
- name: List Projects Response Structure
  property_count: 0
  slug: list-projects-response-structure
- name: Project Structure
  property_count: 0
  slug: project-structure
- name: Subscription Request Structure
  property_count: 0
  slug: subscription-request-structure
jsonld:
- class_count: 0
  name: Amazon Datazone Context
  property_count: 26
  slug: amazon-datazone-context
layout: provider
mcp_servers:
- description: MCP server; 30 tools listed.
  name: Amazon DataZone MCP server (community)
  slug: amazon-datazone-mcp-server-community
modified: '2026-09-16'
name: Amazon DataZone
nav: Providers
network: true
overview: 'Amazon DataZone is listed with 38 APIs on the [APIs.io](https://apis.io/) network, including Assets API, Domains API, Environments API, and 35 more. Tagged areas include Amazon Web Services, Data Catalog, Data Governance, Data Management, and Data Sharing.


  The Amazon DataZone catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon DataZone''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, support, and 63 more developer resources.'
plans:
- name: Amazon DataZone Plans Pricing
  plan_count: 5
  slug: amazon-datazone-plans-pricing
- name: Amazon DataZone Price Estimates
  plan_count: 0
  slug: amazon-datazone-price-estimates
random_paper: 25
rate_limits:
- limit_count: 5
  name: Amazon DataZone Rate Limits
  slug: amazon-datazone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon DataZone — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-datazone-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Amazon DataZone API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 2
  slug: amazon-datazone-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Amazon DataZone API Rules
  rule_count: 26
  severity_counts:
    error: 13
    hint: 0
    info: 3
    warn: 10
  slug: amazon-datazone-spectral-rules
score:
  band: exemplar
  composite: 78.4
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
    base: 75.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.41
  coverage:
    artifact_dirs: 50
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 83.0
    developer_ergonomics: 82.0
    discoverability: 88.3
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 78.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 38
    mcp: third-party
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
screenshot: https://apis.io/screenshots/amazon-datazone/amazon-datazone-2026-06-20T171616.png
security:
- kind: authentication
  name: Amazon DataZone Authentication
  slug: amazon-datazone-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon DataZone Domain Security
  slug: amazon-datazone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon DataZone Vulnerability Disclosure
  slug: amazon-datazone-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon DataZone Trust Center
  slug: amazon-datazone-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: amazon-datazone-catalog-and-publish-asset
  slug: amazon-datazone-catalog-and-publish-asset
  url: https://artifacts.apis.io/amazon-datazone/skills/amazon-datazone-catalog-and-publish-asset.md
- name: amazon-datazone-discover-and-subscribe
  slug: amazon-datazone-discover-and-subscribe
  url: https://artifacts.apis.io/amazon-datazone/skills/amazon-datazone-discover-and-subscribe.md
slug: amazon-datazone
tags:
- Amazon Web Services
- Data Catalog
- Data Governance
- Data Management
- Data Sharing
- Analytics
use_cases:
- description: Build an internal data marketplace where business units publish their data products for discovery and consumption by other teams.
  name: Enterprise Data Marketplace
- description: Implement governed data access with approval workflows ensuring data consumers have proper authorization and business justification.
  name: Data Access Governance
- description: Share data assets across AWS accounts within an organization using DataZone's subscription and access management capabilities.
  name: Cross-Account Data Sharing
- description: Enable analysts to discover and access data independently through the DataZone catalog with automatic environment provisioning.
  name: Self-Service Analytics
- description: Maintain audit trails of data access, govern sensitive data assets, and enforce data residency policies through domain governance.
  name: Regulatory Data Compliance
website: https://aws.amazon.com/datazone/
---
