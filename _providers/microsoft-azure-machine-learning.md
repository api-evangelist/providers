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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 120
  human_in_the_loop: 1
  name: Azure Machine Learning Agentic Access
  operation_count: 217
  slug: microsoft-azure-machine-learning-agentic-access
  summary_line: 217 operations · 120 acting · 1 human-in-the-loop
api_count: 10
apis:
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BatchDeployments API from Azure Machine Learning — 2 operation(s) for batchdeployments.
  name: Azure Machine Learning Batch Deployments API
  phrasing_intents:
  - id: BatchDeployments_List
    intent: List batch inference deployments on an endpoint
    question: Which batch deployments are running on my batch endpoint?
  - id: BatchDeployments_Get
    intent: Get a batch inference deployment
    question: How do I check the settings of one batch deployment?
  - id: BatchDeployments_CreateOrUpdate
    intent: Create or update a batch deployment
    question: How do I deploy a model for batch scoring on a batch endpoint?
  - id: BatchDeployments_Update
    intent: Update a batch deployment
    question: Can I change the instance type of a running batch deployment?
  - id: BatchDeployments_Delete
    intent: Delete a batch deployment
    question: How do I remove a batch deployment I no longer need?
  phrasing_ops: 5
  slug: microsoft-azure-machine-learning-batchdeployments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The BatchEndpoints API from Azure Machine Learning — 3 operation(s) for batchendpoints.
  name: Azure Machine Learning Batch Endpoints API
  phrasing_intents:
  - id: BatchEndpoints_List
    intent: List batch inference endpoints in a workspace
    question: Which batch endpoints exist in my Azure Machine Learning workspace?
  - id: BatchEndpoints_Get
    intent: Get a batch inference endpoint
    question: What are the details of one batch endpoint?
  - id: BatchEndpoints_CreateOrUpdate
    intent: Create a batch inference endpoint
    question: How do I create a batch endpoint for running large-scale inference?
  - id: BatchEndpoints_Update
    intent: Update a batch inference endpoint
    question: Can I change an existing batch endpoint's configuration asynchronously?
  - id: BatchEndpoints_Delete
    intent: Delete a batch inference endpoint
    question: How do I delete a batch endpoint I no longer need?
  - id: BatchEndpoints_ListKeys
    intent: List keys for a batch endpoint
    question: Where do I get the keys to call a batch endpoint?
  phrasing_ops: 6
  slug: microsoft-azure-machine-learning-batchendpoints-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CapabilityHosts API from Azure Machine Learning — 2 operation(s) for capabilityhosts.
  name: Azure Machine Learning Capability Hosts API
  phrasing_intents:
  - id: CapabilityHosts_List
    intent: List capability hosts in a workspace
    question: Which capability hosts are attached to my Azure Machine Learning workspace?
  - id: CapabilityHosts_Get
    intent: Get a capability host
    question: What are the details of one capability host in my workspace?
  - id: CapabilityHosts_CreateOrUpdate
    intent: Create or update a capability host
    question: How do I create a capability host for a workspace?
  - id: CapabilityHosts_Delete
    intent: Delete a capability host
    question: How do I delete a capability host from a workspace?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-capabilityhosts-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CodeContainerOperationGroup API from Azure Machine Learning — 2 operation(s) for codecontaineroperationgroup.
  name: Azure Machine Learning Code Container Operation Group API
  phrasing_intents:
  - id: CodeContainers_List
    intent: List code containers in a workspace
    question: Which code containers exist in my Azure Machine Learning workspace?
  - id: CodeContainers_Get
    intent: Get a code container
    question: What are the details of one code container?
  - id: CodeContainers_CreateOrUpdate
    intent: Create or update a code container
    question: How do I upload a new code container to my workspace?
  - id: CodeContainers_Delete
    intent: Delete a code container
    question: How do I delete a code container from my workspace?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-codecontaineroperationgroup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CodeContainers API from Azure Machine Learning — 2 operation(s) for codecontainers.
  name: Azure Machine Learning Code Containers API
  phrasing_intents:
  - id: RegistryCodeContainers_List
    intent: List code containers in a registry
    question: What code containers are stored in my Azure Machine Learning registry?
  - id: RegistryCodeContainers_Get
    intent: Get a code container
    question: How do I fetch one code container from a registry?
  - id: RegistryCodeContainers_CreateOrUpdate
    intent: Create or update a code container
    question: How do I register a new code container in a registry?
  - id: RegistryCodeContainers_Delete
    intent: Delete a code container
    question: How do I remove a code container from a registry?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-codecontainers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CodeVersionOperationGroup API from Azure Machine Learning — 4 operation(s) for codeversionoperationgroup.
  name: Azure Machine Learning Code Version Operation Group API
  phrasing_intents:
  - id: CodeVersions_List
    intent: List versions of a code asset
    question: Which versions exist for a code asset in my Azure Machine Learning workspace?
  - id: CodeVersions_Get
    intent: Get one version of a code asset
    question: What details are stored for a specific version of a code asset?
  - id: CodeVersions_CreateOrUpdate
    intent: Create or update a code asset version
    question: How do I upload a new version of a code asset?
  - id: CodeVersions_Delete
    intent: Delete a code asset version
    question: Can I delete an old version of a code asset?
  - id: CodeVersions_Publish
    intent: Publish a code asset version to a registry
    question: How do I publish a code asset version so it can be shared?
  - id: CodeVersions_CreateOrGetStartPendingUpload
    intent: Start uploading a code asset version
    question: How do I upload a code asset version to the workspace?
  phrasing_ops: 6
  slug: microsoft-azure-machine-learning-codeversionoperationgroup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The CodeVersions API from Azure Machine Learning — 3 operation(s) for codeversions.
  name: Azure Machine Learning Code Versions API
  phrasing_intents:
  - id: RegistryCodeVersions_List
    intent: List versions of a code asset
    question: What versions exist for a code asset in my registry?
  - id: RegistryCodeVersions_Get
    intent: Get a code asset version
    question: How do I read the details of one version of a code asset?
  - id: RegistryCodeVersions_CreateOrUpdate
    intent: Create or update a code asset version
    question: How do I upload a new version of a code asset to the registry?
  - id: RegistryCodeVersions_Delete
    intent: Delete a code asset version
    question: How do I remove an old version of a code asset?
  - id: RegistryCodeVersions_CreateOrGetStartPendingUpload
    intent: Start an upload for a code asset version
    question: How do I upload a code file to a code version before it's registered?
  phrasing_ops: 5
  slug: microsoft-azure-machine-learning-codeversions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ComponentContainerOperationGroup API from Azure Machine Learning — 2 operation(s) for componentcontaineroperationgroup.
  name: Azure Machine Learning Component Container Operation Group API
  phrasing_intents:
  - id: ComponentContainers_List
    intent: List component containers in a workspace
    question: Which reusable component containers exist in my Azure ML workspace?
  - id: ComponentContainers_Get
    intent: Get a component container
    question: What are the details of one component container?
  - id: ComponentContainers_CreateOrUpdate
    intent: Create or update a component container
    question: How do I create a reusable component container?
  - id: ComponentContainers_Delete
    intent: Delete a component container
    question: How do I delete a reusable component container?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-componentcontaineroperationgroup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ComponentContainers API from Azure Machine Learning — 2 operation(s) for componentcontainers.
  name: Azure Machine Learning Component Containers API
  phrasing_intents:
  - id: RegistryComponentContainers_List
    intent: List components in a component registry
    question: Which reusable components are stored in my Azure ML component registry?
  - id: RegistryComponentContainers_Get
    intent: Get a component from a registry
    question: What does one component in my component registry contain?
  - id: RegistryComponentContainers_CreateOrUpdate
    intent: Create or update a component in a registry
    question: How do I add a new reusable component to my registry?
  - id: RegistryComponentContainers_Delete
    intent: Delete a component from a registry
    question: Can I remove a component from my registry?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-componentcontainers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ComponentVersionOperationGroup API from Azure Machine Learning — 3 operation(s) for componentversionoperationgroup.
  name: Azure Machine Learning Component Version Operation Group API
  phrasing_intents:
  - id: ComponentVersions_List
    intent: List versions of an ML component
    question: What versions exist for a machine learning component in my workspace?
  - id: ComponentVersions_Get
    intent: Get one version of an ML component
    question: What are the details of a specific version of a machine learning component?
  - id: ComponentVersions_CreateOrUpdate
    intent: Create or update a component version
    question: How do I register a new version of a machine learning component?
  - id: ComponentVersions_Delete
    intent: Delete a component version
    question: Can I delete an old version of a machine learning component?
  - id: ComponentVersions_Publish
    intent: Publish a component version to a registry
    question: How do I publish a component version so it can be shared?
  phrasing_ops: 5
  slug: microsoft-azure-machine-learning-componentversionoperationgroup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ComponentVersions API from Azure Machine Learning — 2 operation(s) for componentversions.
  name: Azure Machine Learning Component Versions API
  phrasing_intents:
  - id: RegistryComponentVersions_List
    intent: List versions of a component in a registry
    question: Which versions of a component are published in my Azure Machine Learning registry?
  - id: RegistryComponentVersions_Get
    intent: Get a component version
    question: What does a specific version of a component in my registry contain?
  - id: RegistryComponentVersions_CreateOrUpdate
    intent: Create or update a component version
    question: How do I publish a new version of a component to my registry?
  - id: RegistryComponentVersions_Delete
    intent: Delete a component version
    question: How do I remove an old version of a component from my registry?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-componentversions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ComputeResources API from Azure Machine Learning — 7 operation(s) for computeresources.
  name: Azure Machine Learning Compute Resources API
  phrasing_intents:
  - id: Compute_List
    intent: List compute resources in an ML workspace
    question: Which compute targets are available in my Azure Machine Learning workspace?
  - id: Compute_Get
    intent: Get a compute resource definition
    question: What are the settings of a specific compute target in my workspace?
  - id: Compute_CreateOrUpdate
    intent: Create or replace a compute target
    question: How do I create a new compute target in my ML workspace?
  - id: Compute_Update
    intent: Update a compute target's properties
    question: Can I change the properties of an existing compute target?
  - id: Compute_Delete
    intent: Delete a compute target
    question: How do I delete a compute target from my workspace?
  - id: Compute_ListKeys
    intent: Get secrets for a compute target
    question: Where do I get the storage keys or service credentials for a compute target?
  - id: Compute_ListNodes
    intent: List nodes of a compute target
    question: What IP address and port do the nodes of a compute target have?
  - id: Compute_Restart
    intent: Restart a compute target
    question: How do I restart a stopped compute instance?
  phrasing_ops: 10
  slug: microsoft-azure-machine-learning-computeresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DataContainerOperationGroup API from Azure Machine Learning — 2 operation(s) for datacontaineroperationgroup.
  name: Azure Machine Learning Data Container Operation Group API
  phrasing_intents:
  - id: DataContainers_List
    intent: List data containers in a workspace
    question: Which data containers are in my Azure Machine Learning workspace?
  - id: DataContainers_Get
    intent: Get a data container
    question: What properties does a particular data container have?
  - id: DataContainers_CreateOrUpdate
    intent: Create or update a data container
    question: How do I create a new data container for my data assets?
  - id: DataContainers_Delete
    intent: Delete a data container
    question: Can I delete a data container I no longer need?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-datacontaineroperationgroup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DataContainers API from Azure Machine Learning — 2 operation(s) for datacontainers.
  name: Azure Machine Learning Data Containers API
  phrasing_intents:
  - id: RegistryDataContainers_List
    intent: List data containers in a registry
    question: Which data containers are stored in my Azure Machine Learning registry?
  - id: RegistryDataContainers_Get
    intent: Get a data container
    question: What are the details of one data container in my registry?
  - id: RegistryDataContainers_CreateOrUpdate
    intent: Create or update a data container
    question: How do I create a new data container in my registry?
  - id: RegistryDataContainers_Delete
    intent: Delete a data container
    question: How do I delete a data container from my registry?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-datacontainers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Datastores API from Azure Machine Learning — 3 operation(s) for datastores.
  name: Azure Machine Learning Datastores API
  phrasing_intents:
  - id: Datastores_List
    intent: List datastores in a workspace
    question: Which datastores are registered in my Azure Machine Learning workspace?
  - id: Datastores_Get
    intent: Get a datastore
    question: What type and storage account does a specific datastore use?
  - id: Datastores_CreateOrUpdate
    intent: Create or update a datastore
    question: How do I register a new datastore for my ML workspace?
  - id: Datastores_Delete
    intent: Delete a datastore
    question: Can I remove a datastore from my workspace?
  - id: Datastores_ListSecrets
    intent: Get a datastore's secrets
    question: Where do I find the storage account key for a datastore?
  phrasing_ops: 5
  slug: microsoft-azure-machine-learning-datastores-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DataVersionBases API from Azure Machine Learning — 3 operation(s) for dataversionbases.
  name: Azure Machine Learning Data Version Bases API
  phrasing_intents:
  - id: RegistryDataVersions_List
    intent: List versions of a data asset
    question: What versions exist for a dataset in my Azure Machine Learning registry?
  - id: RegistryDataVersions_Get
    intent: Get a data version
    question: How do I fetch one version of a dataset?
  - id: RegistryDataVersions_CreateOrUpdate
    intent: Create or update a data version
    question: How do I register a new version of a dataset?
  - id: RegistryDataVersions_Delete
    intent: Delete a data version
    question: How do I remove an old version of a dataset?
  - id: RegistryDataVersions_CreateOrGetStartPendingUpload
    intent: Start uploading a data version
    question: How do I upload a file to a new data version?
  phrasing_ops: 5
  slug: microsoft-azure-machine-learning-dataversionbases-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DataVersions API from Azure Machine Learning — 3 operation(s) for dataversions.
  name: Azure Machine Learning Data Versions API
  phrasing_intents:
  - id: DataVersions_List
    intent: List versions of a data container
    question: What versions exist for a dataset in my Azure Machine Learning workspace?
  - id: DataVersions_Get
    intent: Get a version of a data container
    question: How do I look up one version of a dataset?
  - id: DataVersions_CreateOrUpdate
    intent: Create or update a data container version
    question: How do I register a new version of a dataset?
  - id: DataVersions_Delete
    intent: Delete a data container version
    question: How do I delete an old version of a dataset?
  - id: DataVersions_Publish
    intent: Publish a data container version to a registry
    question: How do I publish a dataset version into the model registry?
  phrasing_ops: 5
  slug: microsoft-azure-machine-learning-dataversions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The EnvironmentContainerOperationGroup API from Azure Machine Learning — 2 operation(s) for environmentcontaineroperationgroup.
  name: Azure Machine Learning Environment Container Operation Group API
  phrasing_intents:
  - id: EnvironmentContainers_List
    intent: List environment containers
    question: Which environment containers exist in my Azure Machine Learning workspace?
  - id: EnvironmentContainers_Get
    intent: Get an environment container
    question: What does a single environment container contain?
  - id: EnvironmentContainers_CreateOrUpdate
    intent: Create or update an environment container
    question: How do I create an environment container for my ML experiments?
  - id: EnvironmentContainers_Delete
    intent: Delete an environment container
    question: How do I delete an environment container?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-environmentcontaineroperationgroup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The EnvironmentContainers API from Azure Machine Learning — 2 operation(s) for environmentcontainers.
  name: Azure Machine Learning Environment Containers API
  phrasing_intents:
  - id: RegistryEnvironmentContainers_List
    intent: List environment containers in an ML registry
    question: Which base images and Python environments are available in an ML model registry?
  - id: RegistryEnvironmentContainers_Get
    intent: Get an environment container
    question: What properties does a specific environment container have?
  - id: RegistryEnvironmentContainers_CreateOrUpdate
    intent: Create or update an environment container
    question: How do I register a new environment container in a registry?
  - id: RegistryEnvironmentContainers_Delete
    intent: Delete an environment container
    question: Can I delete an environment container from a registry?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-environmentcontainers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The EnvironmentVersionOperationGroup API from Azure Machine Learning — 3 operation(s) for environmentversionoperationgroup.
  name: Azure Machine Learning Environment Version Operation Group API
  phrasing_intents:
  - id: EnvironmentVersions_List
    intent: List versions of an environment
    question: What versions exist for an environment in my workspace?
  - id: EnvironmentVersions_Get
    intent: Get an environment version
    question: How do I look up one version of an environment?
  - id: EnvironmentVersions_CreateOrUpdate
    intent: Create or update an environment version
    question: How do I register a new version of an environment?
  - id: EnvironmentVersions_Delete
    intent: Delete an environment version
    question: How do I remove an old environment version?
  - id: EnvironmentVersions_Publish
    intent: Publish an environment version to a registry
    question: How do I publish an environment version into a registry?
  phrasing_ops: 5
  slug: microsoft-azure-machine-learning-environmentversionoperationgroup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The EnvironmentVersions API from Azure Machine Learning — 2 operation(s) for environmentversions.
  name: Azure Machine Learning Environment Versions API
  phrasing_intents:
  - id: RegistryEnvironmentVersions_List
    intent: List versions of an environment in a registry
    question: Which versions of an environment exist in my Azure Machine Learning registry?
  - id: RegistryEnvironmentVersions_Get
    intent: Get an environment version
    question: How do I read the details of one version of an environment?
  - id: RegistryEnvironmentVersions_CreateOrUpdate
    intent: Create or update an environment version
    question: How do I register a new version of an environment?
  - id: RegistryEnvironmentVersions_Delete
    intent: Delete an environment version
    question: How do I remove an old environment version?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-environmentversions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Features API from Azure Machine Learning — 2 operation(s) for features.
  name: Azure Machine Learning Features API
  phrasing_intents:
  - id: Features_List
    intent: List features in a feature set
    question: What features are in a feature set version?
  - id: Features_Get
    intent: Get a feature from a feature set
    question: How do I read one feature from a feature set version?
  phrasing_ops: 2
  slug: microsoft-azure-machine-learning-features-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FeaturesetContainers API from Azure Machine Learning — 2 operation(s) for featuresetcontainers.
  name: Azure Machine Learning Featureset Containers API
  phrasing_intents:
  - id: FeaturesetContainers_List
    intent: List feature store entity containers
    question: Which feature sets exist in my machine learning workspace?
  - id: FeaturesetContainers_GetEntity
    intent: Get a feature set container
    question: How do I read the details of one feature set?
  - id: FeaturesetContainers_CreateOrUpdate
    intent: Create or update a feature set container
    question: How do I create a feature set for my feature store?
  - id: FeaturesetContainers_Delete
    intent: Delete a feature set container
    question: How do I delete a feature set?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-featuresetcontainers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FeaturesetVersions API from Azure Machine Learning — 3 operation(s) for featuresetversions.
  name: Azure Machine Learning Featureset Versions API
  phrasing_intents:
  - id: FeaturesetVersions_List
    intent: List versions of a feature set
    question: What versions exist for a feature set in my machine learning workspace?
  - id: FeaturesetVersions_Get
    intent: Get a feature set version
    question: How do I read the definition of one version of a feature set?
  - id: FeaturesetVersions_CreateOrUpdate
    intent: Create or update a feature set version
    question: How do I register a new version of a feature set?
  - id: FeaturesetVersions_Delete
    intent: Delete a feature set version
    question: How do I delete an old version of a feature set?
  - id: FeaturesetVersions_Backfill
    intent: Backfill a feature set version
    question: How do I recompute a feature set version for past data?
  phrasing_ops: 5
  slug: microsoft-azure-machine-learning-featuresetversions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FeaturestoreEntityContainers API from Azure Machine Learning — 2 operation(s) for featurestoreentitycontainers.
  name: Azure Machine Learning Featurestore Entity Containers API
  phrasing_intents:
  - id: FeaturestoreEntityContainers_List
    intent: List feature store entity containers
    question: Which feature entity containers exist in my feature store workspace?
  - id: FeaturestoreEntityContainers_GetEntity
    intent: Get a feature entity container
    question: What are the properties of a feature entity container?
  - id: FeaturestoreEntityContainers_CreateOrUpdate
    intent: Create or update a feature entity container
    question: How do I create a feature entity container for my feature store?
  - id: FeaturestoreEntityContainers_Delete
    intent: Delete a feature entity container
    question: How do I delete a feature entity container?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-featurestoreentitycontainers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The FeaturestoreEntityVersions API from Azure Machine Learning — 2 operation(s) for featurestoreentityversions.
  name: Azure Machine Learning Featurestore Entity Versions API
  phrasing_intents:
  - id: FeaturestoreEntityVersions_List
    intent: List versions of a feature store entity
    question: What versions exist for a feature store entity?
  - id: FeaturestoreEntityVersions_Get
    intent: Get a feature store entity version
    question: How do I read one version of a feature entity?
  - id: FeaturestoreEntityVersions_CreateOrUpdate
    intent: Create or update a feature store entity version
    question: How do I register a new version of a feature entity?
  - id: FeaturestoreEntityVersions_Delete
    intent: Delete a feature store entity version
    question: How do I delete an old version of a feature entity?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-featurestoreentityversions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The JobBases API from Azure Machine Learning — 3 operation(s) for jobbases.
  name: Azure Machine Learning Job Bases API
  phrasing_intents:
  - id: Jobs_List
    intent: List jobs in an ML workspace
    question: Which training and inference jobs have run in my Azure ML workspace?
  - id: Jobs_Get
    intent: Get a job by name or ID
    question: What are the details of one specific job in my workspace?
  - id: Jobs_CreateOrUpdate
    intent: Create or update a job
    question: How do I submit a new training job to my workspace?
  - id: Jobs_Delete
    intent: Delete a job asynchronously
    question: How do I delete a finished job from my workspace?
  - id: Jobs_Cancel
    intent: Cancel a running job
    question: How do I stop a training job that is still running?
  phrasing_ops: 5
  slug: microsoft-azure-machine-learning-jobbases-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The MarketplaceSubscriptions API from Azure Machine Learning — 2 operation(s) for marketplacesubscriptions.
  name: Azure Machine Learning Marketplace Subscriptions API
  phrasing_intents:
  - id: MarketplaceSubscriptions_List
    intent: List marketplace subscriptions on a workspace
    question: Which Azure Marketplace subscriptions are attached to my ML workspace?
  - id: MarketplaceSubscriptions_Get
    intent: Get a marketplace subscription on a workspace
    question: What are the details of one marketplace subscription on my workspace?
  - id: MarketplaceSubscriptions_CreateOrUpdate
    intent: Subscribe a workspace to a Marketplace item
    question: How do I subscribe my ML workspace to an Azure Marketplace item?
  - id: MarketplaceSubscriptions_Delete
    intent: Unsubscribe a workspace from a Marketplace item
    question: How do I unsubscribe my ML workspace from a Marketplace item?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-marketplacesubscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ModelContainerOperationGroup API from Azure Machine Learning — 2 operation(s) for modelcontaineroperationgroup.
  name: Azure Machine Learning Model Container Operation Group API
  phrasing_intents:
  - id: ModelContainers_List
    intent: List models in a workspace
    question: Which machine learning models are registered in my Azure ML workspace?
  - id: ModelContainers_Get
    intent: Get a model container
    question: How do I look up one registered model by name?
  - id: ModelContainers_CreateOrUpdate
    intent: Create or update a model container
    question: How do I register a new machine learning model in my workspace?
  - id: ModelContainers_Delete
    intent: Delete a model container
    question: How do I unregister a model from my workspace?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-modelcontaineroperationgroup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ModelContainers API from Azure Machine Learning — 2 operation(s) for modelcontainers.
  name: Azure Machine Learning Model Containers API
  phrasing_intents:
  - id: RegistryModelContainers_List
    intent: List model containers in a registry
    question: Which model containers are stored in my Azure Machine Learning registry?
  - id: RegistryModelContainers_Get
    intent: Get a model container
    question: How do I read the details of one model container in a registry?
  - id: RegistryModelContainers_CreateOrUpdate
    intent: Create or update a model container
    question: How do I register a new model container in a registry?
  - id: RegistryModelContainers_Delete
    intent: Delete a model container
    question: How do I remove a model container from a registry?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-modelcontainers-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ModelVersionOperationGroup API from Azure Machine Learning — 3 operation(s) for modelversionoperationgroup.
  name: Azure Machine Learning Model Version Operation Group API
  phrasing_intents:
  - id: ModelVersions_List
    intent: List versions of a model
    question: How do I see all versions of a registered model?
  - id: ModelVersions_Get
    intent: Get a model version
    question: How do I fetch one version of a model?
  - id: ModelVersions_CreateOrUpdate
    intent: Create or update a model version
    question: How do I register a new version of a model?
  - id: ModelVersions_Delete
    intent: Delete a model version
    question: How do I remove an old version of a model?
  - id: ModelVersions_Publish
    intent: Publish a model version to a registry
    question: How do I publish a model version into a registry?
  phrasing_ops: 5
  slug: microsoft-azure-machine-learning-modelversionoperationgroup-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The OnlineDeployments API from Azure Machine Learning — 4 operation(s) for onlinedeployments.
  name: Azure Machine Learning Online Deployments API
  phrasing_intents:
  - id: OnlineDeployments_List
    intent: List deployments on an online endpoint
    question: Which model deployments are running on my online endpoint?
  - id: OnlineDeployments_Get
    intent: Get one deployment on an online endpoint
    question: How do I check the configuration of a single deployment on an online endpoint?
  - id: OnlineDeployments_CreateOrUpdate
    intent: Create or update a deployment on an online endpoint
    question: How do I deploy a model version to an online endpoint?
  - id: OnlineDeployments_Update
    intent: Update a deployment on an online endpoint
    question: Can I change the SKU of a deployment on an online endpoint?
  - id: OnlineDeployments_Delete
    intent: Delete a deployment from an online endpoint
    question: How do I remove a deployment from an online endpoint?
  - id: OnlineDeployments_GetLogs
    intent: Get logs for a deployment on an online endpoint
    question: Where do I find the logs for a deployment on an online endpoint?
  - id: OnlineDeployments_ListSkus
    intent: List SKUs available for a deployment
    question: Which compute SKUs can I use for a deployment on an online endpoint?
  phrasing_ops: 7
  slug: microsoft-azure-machine-learning-onlinedeployments-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The OnlineEndpoints API from Azure Machine Learning — 5 operation(s) for onlineendpoints.
  name: Azure Machine Learning Online Endpoints API
  phrasing_intents:
  - id: OnlineEndpoints_List
    intent: List online endpoints in a workspace
    question: Which online endpoints are deployed in my Azure Machine Learning workspace?
  - id: OnlineEndpoints_Get
    intent: Get an online endpoint
    question: How do I look up the configuration of one online endpoint?
  - id: OnlineEndpoints_CreateOrUpdate
    intent: Create or update an online endpoint
    question: How do I deploy a new online endpoint for my model?
  - id: OnlineEndpoints_Update
    intent: Update an online endpoint's tags or identity
    question: Can I change the tags on an existing online endpoint?
  - id: OnlineEndpoints_Delete
    intent: Delete an online endpoint
    question: How do I remove an online endpoint I no longer use?
  - id: OnlineEndpoints_ListKeys
    intent: List the authentication keys of an endpoint
    question: Where do I get the primary and secondary keys for an endpoint?
  - id: OnlineEndpoints_RegenerateKeys
    intent: Regenerate an endpoint's authentication keys
    question: How do I rotate the primary or secondary key of an endpoint?
  - id: OnlineEndpoints_GetToken
    intent: Get an AML token for an endpoint
    question: How do I get a valid AML token to call an online endpoint?
  phrasing_ops: 8
  slug: microsoft-azure-machine-learning-onlineendpoints-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The OutboundRuleBasicResources API from Azure Machine Learning — 2 operation(s) for outboundrulebasicresources.
  name: Azure Machine Learning Outbound Rule Basic Resources API
  phrasing_intents:
  - id: ManagedNetworkSettingsRule_List
    intent: List managed network outbound rules
    question: Which outbound rules are configured on my managed network?
  - id: ManagedNetworkSettingsRule_Get
    intent: Get a managed network outbound rule
    question: What destinations does a specific outbound rule allow?
  - id: ManagedNetworkSettingsRule_CreateOrUpdate
    intent: Create or update a managed network outbound rule
    question: How do I allow my workspace to reach a new destination?
  - id: ManagedNetworkSettingsRule_Delete
    intent: Delete a managed network outbound rule
    question: How do I stop my workspace from reaching a destination?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-outboundrulebasicresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Registries API from Azure Machine Learning — 5 operation(s) for registries.
  name: Azure Machine Learning Registries API
  phrasing_intents:
  - id: Registries_ListBySubscription
    intent: List registries in a subscription
    question: Which Azure Machine Learning registries exist across my subscription?
  - id: Registries_List
    intent: List registries in a resource group
    question: What registries are in one resource group?
  - id: Registries_Get
    intent: Get an Azure Machine Learning registry
    question: What are the details of one registry?
  - id: Registries_CreateOrUpdate
    intent: Create or update an Azure Machine Learning registry
    question: How do I create a new registry for my data assets?
  - id: Registries_Update
    intent: Update tags on an Azure Machine Learning registry
    question: Can I change the tags on an existing registry?
  - id: Registries_Delete
    intent: Delete an Azure Machine Learning registry
    question: How do I delete a registry I no longer use?
  - id: RegistryDataReferences_GetBlobReferenceSAS
    intent: Get a SAS URI for a registry data reference
    question: How do I get a SAS URI for a data reference in a registry?
  - id: Registries_RemoveRegions
    intent: Remove regions from a registry
    question: How do I remove a region from a registry's allowed regions?
  phrasing_ops: 8
  slug: microsoft-azure-machine-learning-registries-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Schedules API from Azure Machine Learning — 2 operation(s) for schedules.
  name: Azure Machine Learning Schedules API
  phrasing_intents:
  - id: Schedules_List
    intent: List schedules in an ML workspace
    question: Which schedules are set up in my Azure Machine Learning workspace?
  - id: Schedules_Get
    intent: Get an ML schedule
    question: How do I look up one schedule by name?
  - id: Schedules_CreateOrUpdate
    intent: Create or update an ML schedule
    question: How do I schedule a pipeline run in Azure ML?
  - id: Schedules_Delete
    intent: Delete an ML schedule
    question: How do I stop a scheduled run by deleting its schedule?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-schedules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ServerlessEndpoints API from Azure Machine Learning — 4 operation(s) for serverlessendpoints.
  name: Azure Machine Learning Serverless Endpoints API
  phrasing_intents:
  - id: ServerlessEndpoints_List
    intent: List serverless endpoints in a workspace
    question: Which serverless endpoints are deployed in my Azure Machine Learning workspace?
  - id: ServerlessEndpoints_Get
    intent: Get a serverless endpoint
    question: How do I view the details of one serverless endpoint?
  - id: ServerlessEndpoints_CreateOrUpdate
    intent: Create or update a serverless endpoint
    question: How do I deploy a new serverless endpoint to an Azure Machine Learning workspace?
  - id: ServerlessEndpoints_Update
    intent: Scale or rename a serverless endpoint
    question: Can I change the SKU or tags on a serverless endpoint?
  - id: ServerlessEndpoints_Delete
    intent: Delete a serverless endpoint
    question: How do I remove a serverless endpoint from my workspace?
  - id: ServerlessEndpoints_ListKeys
    intent: List keys for a serverless endpoint
    question: Where do I get the authentication keys for a serverless endpoint?
  - id: ServerlessEndpoints_RegenerateKeys
    intent: Rotate a serverless endpoint's keys
    question: How do I rotate the keys on a serverless endpoint?
  phrasing_ops: 7
  slug: microsoft-azure-machine-learning-serverlessendpoints-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Subscriptions API from Azure Machine Learning — 4 operation(s) for subscriptions.
  name: Azure Machine Learning Subscriptions API
  phrasing_intents:
  - id: Quotas_List
    intent: List workspace quotas by VM family
    question: How many AML compute resources am I allowed per VM family in my subscription?
  - id: Quotas_Update
    intent: Update workspace quotas per VM family
    question: Can I raise my workspace quota for a particular VM family?
  - id: Usages_List
    intent: List current AML usage and limits
    question: How much of my AML quota have I used so far?
  - id: VirtualMachineSizes_List
    intent: List supported VM sizes for AML
    question: Which virtual machine sizes can I use for AML compute in a region?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-subscriptions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The WorkspaceConnectionPropertiesV2BasicResources API from Azure Machine Learning — 3 operation(s) for workspaceconnectionpropertiesv2basicresources.
  name: Azure Machine Learning Workspace Connection Properties V2Basic Resources API
  phrasing_intents:
  - id: WorkspaceConnections_List
    intent: List connections in an ML workspace
    question: Which connections are configured in my Azure Machine Learning workspace?
  - id: WorkspaceConnections_Get
    intent: Get a workspace connection
    question: How do I look up one connection in my ML workspace?
  - id: WorkspaceConnections_Create
    intent: Create a workspace connection
    question: How do I add a new connection to my ML workspace?
  - id: WorkspaceConnections_Update
    intent: Update a workspace connection
    question: How do I change the properties of an existing workspace connection?
  - id: WorkspaceConnections_Delete
    intent: Delete a workspace connection
    question: How do I remove a connection from my ML workspace?
  - id: WorkspaceConnections_ListSecrets
    intent: List the secrets of a workspace connection
    question: How do I see the secret values stored in a workspace connection?
  phrasing_ops: 6
  slug: microsoft-azure-machine-learning-workspaceconnectionpropertiesv2basicresources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Artifact API from Azure Machine Learning, for artifact.
  name: Azure Machine Learning Artifact API
  slug: microsoft-azure-machine-learning-artifact-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Asset API from Azure Machine Learning, for asset.
  name: Azure Machine Learning Asset API
  slug: microsoft-azure-machine-learning-asset-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Data API from Azure Machine Learning, for data.
  name: Azure Machine Learning Data API
  slug: microsoft-azure-machine-learning-data-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Dataset API from Azure Machine Learning, for dataset.
  name: Azure Machine Learning Dataset API
  slug: microsoft-azure-machine-learning-dataset-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DataStore API from Azure Machine Learning, for datastore.
  name: Azure Machine Learning Data Store API
  slug: microsoft-azure-machine-learning-datastore-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DataStoreDefault API from Azure Machine Learning, for datastoredefault.
  name: Azure Machine Learning Data Store Default API
  slug: microsoft-azure-machine-learning-datastoredefault-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Execution API from Azure Machine Learning, for execution.
  name: Azure Machine Learning Execution API
  slug: microsoft-azure-machine-learning-execution-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The History API from Azure Machine Learning, for history.
  name: Azure Machine Learning History API
  slug: microsoft-azure-machine-learning-history-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The HyperDriveExperiment API from Azure Machine Learning, for hyperdriveexperiment.
  name: Azure Machine Learning Hyper Drive Experiment API
  slug: microsoft-azure-machine-learning-hyperdriveexperiment-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Keys API from Azure Machine Learning, for keys.
  name: Azure Machine Learning Keys API
  slug: microsoft-azure-machine-learning-keys-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Metric API from Azure Machine Learning, for metric.
  name: Azure Machine Learning Metric API
  slug: microsoft-azure-machine-learning-metric-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Model API from Azure Machine Learning, for model.
  name: Azure Machine Learning Model API
  slug: microsoft-azure-machine-learning-model-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Modelregistry API from Azure Machine Learning, for modelregistry.
  name: Azure Machine Learning Modelregistry API
  slug: microsoft-azure-machine-learning-modelregistry-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Profile API from Azure Machine Learning, for profile.
  name: Azure Machine Learning Profile API
  slug: microsoft-azure-machine-learning-profile-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Registrymanagement API from Azure Machine Learning, for registrymanagement.
  name: Azure Machine Learning Registrymanagement API
  slug: microsoft-azure-machine-learning-registrymanagement-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Service API from Azure Machine Learning, for service.
  name: Azure Machine Learning Service API
  slug: microsoft-azure-machine-learning-service-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Token API from Azure Machine Learning, for token.
  name: Azure Machine Learning Token API
  slug: microsoft-azure-machine-learning-token-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Model Versions API from Azure Machine Learning, for model versions.
  name: Azure Machine Learning Model Versions API
  phrasing_intents:
  - id: RegistryModelVersions_List
    intent: List versions of a model in a registry
    question: What versions of a model are registered in my Azure Machine Learning registry?
  - id: RegistryModelVersions_Get
    intent: Get a model version
    question: How do I fetch one version of a model from the registry?
  - id: RegistryModelVersions_CreateOrUpdate
    intent: Create or update a model version
    question: How do I register a new version of a model in the registry?
  - id: RegistryModelVersions_Delete
    intent: Delete a model version
    question: How do I remove an old model version from the registry?
  - id: RegistryModelVersions_CreateOrGetStartPendingUpload
    intent: Start uploading a model version
    question: How do I upload a model file to a registry version?
  phrasing_ops: 5
  slug: microsoft-azure-machine-learning-model-versions-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Machine Learning, for operations.
  name: Azure Machine Learning Operations API
  phrasing_intents:
  - id: listOperations
    intent: List Azure Machine Learning REST operations
    question: Which REST operations does the Azure Machine Learning Workspaces provider support?
  phrasing_ops: 1
  slug: microsoft-azure-machine-learning-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Private Endpoint Connections API from Azure Machine Learning, for private endpoint connections.
  name: Azure Machine Learning Private Endpoint Connections API
  phrasing_intents:
  - id: PrivateEndpointConnections_List
    intent: List private endpoint connections on an ML workspace
    question: Which private endpoint connections are pending or approved on my Azure Machine Learning workspace?
  - id: PrivateEndpointConnections_Get
    intent: Get a private endpoint connection
    question: What is the approval state of one private endpoint connection on my ML workspace?
  - id: PrivateEndpointConnections_CreateOrUpdate
    intent: Approve or reject a private endpoint connection
    question: How do I approve a private endpoint connection request to my ML workspace?
  - id: PrivateEndpointConnections_Delete
    intent: Delete a private endpoint connection
    question: Can I remove a private endpoint connection from my ML workspace?
  phrasing_ops: 4
  slug: microsoft-azure-machine-learning-private-endpoint-connections-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Workspaces API from Azure Machine Learning, for workspaces.
  name: Azure Machine Learning Workspaces API
  phrasing_intents:
  - id: Workspaces_ListBySubscription
    intent: List all ML workspaces in a subscription
    question: Which Azure Machine Learning workspaces exist across my whole subscription?
  - id: Workspaces_ListByResourceGroup
    intent: List ML workspaces in a resource group
    question: What Azure Machine Learning workspaces are in one resource group?
  - id: Workspaces_Get
    intent: Get an ML workspace's properties
    question: How do I see the details of one Azure Machine Learning workspace?
  - id: Workspaces_CreateOrUpdate
    intent: Create or update an ML workspace
    question: How do I create a new Azure Machine Learning workspace?
  - id: Workspaces_Update
    intent: Update an ML workspace's tags or SKU
    question: Can I change the tags on an existing ML workspace?
  - id: Workspaces_Delete
    intent: Delete an ML workspace
    question: How do I delete an Azure Machine Learning workspace?
  - id: Workspaces_Diagnose
    intent: Diagnose an ML workspace's setup
    question: Why is my Azure Machine Learning workspace failing to start?
  - id: WorkspaceFeatures_List
    intent: List enabled features of an ML workspace
    question: Which features are currently enabled on my ML workspace?
  phrasing_ops: 17
  slug: microsoft-azure-machine-learning-workspaces-api
artifact_total: 190
collections:
- collection_type: open
  name: Azure Machine Learning REST Operations API
  slug: open-microsoft-azure-machine-learning-operations-api
- collection_type: open
  name: Azure Machine Learning REST Operations Workspaces API
  slug: open-microsoft-azure-machine-learning-workspaces-api
- collection_type: open
  name: Azure Machine Learning REST API
  slug: open-microsoft-azure-machine-learning
common:
- group: other
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/overlays/microsoft-azure-machine-learning-batchdeployments-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-azure-machine-learning-batchdeployments-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/well-known/microsoft-azure-machine-learning-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-machine-learning-www-security.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/machine-learning/quickstart-create-resources
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/rest/api/azureml/
- group: start
  title: ''
  type: SignUp
  url: https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account?icid=machine-learning
- group: design
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/rules/microsoft-azure-machine-learning-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-machine-learning-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/json-ld/microsoft-azure-machine-learning-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-machine-learning-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/vocabulary/microsoft-azure-machine-learning-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-machine-learning-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/data-model/microsoft-azure-machine-learning-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-machine-learning-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/cli/microsoft-azure-machine-learning-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-machine-learning-cli.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/changelog/microsoft-azure-machine-learning-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-azure-machine-learning-changelog.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/conventions/microsoft-azure-machine-learning-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-machine-learning-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: design
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/lifecycle/microsoft-azure-machine-learning-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-machine-learning-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/errors/microsoft-azure-machine-learning-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-machine-learning-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/conformance/microsoft-azure-machine-learning-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-machine-learning-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/llms/microsoft-azure-machine-learning-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-machine-learning-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/well-known/microsoft-azure-machine-learning-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-machine-learning-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/well-known/microsoft-azure-machine-learning-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-machine-learning-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/hosts/microsoft-azure-machine-learning-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/microsoft-azure-machine-learning-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/vendors/microsoft-azure-machine-learning-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/microsoft-azure-machine-learning-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/packages/microsoft-azure-machine-learning-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-machine-learning-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/security/microsoft-azure-machine-learning-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-azure-machine-learning-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/security/microsoft-azure-machine-learning-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-machine-learning-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/plans/microsoft-azure-machine-learning-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-machine-learning-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/rate-limits/microsoft-azure-machine-learning-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-machine-learning-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/finops/microsoft-azure-machine-learning-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-machine-learning-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/capabilities/microsoft-azure-machine-learning-capability-edges.yml
  title: Azure Machine Learning Business Capability Map
  type: X-CapabilityMap
  url: capabilities/microsoft-azure-machine-learning-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/machine-learning
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/agentic-access/microsoft-azure-machine-learning-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-machine-learning-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/security/microsoft-azure-machine-learning-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-machine-learning-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/authentication/microsoft-azure-machine-learning-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-machine-learning-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/scopes/microsoft-azure-machine-learning-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-machine-learning-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/machine-learning/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/machine-learning/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: other
  href: https://artifacts.apis.io/microsoft-azure-machine-learning/compliance/microsoft-azure-machine-learning-compliance.yml
  title: ''
  type: Attestations
  url: compliance/microsoft-azure-machine-learning-compliance.yml
created: '2026-03-13'
description: Azure Machine Learning is an enterprise-grade cloud service for building, training, deploying, and managing machine learning models. It supports the full ML lifecycle including data preparation, model training, evaluation, deployment, and monitoring with MLOps capabilities.
features:
- description: Create and manage Azure ML workspaces as the top-level resource for ML assets and experiments.
  name: Workspace Management
- description: Provision and manage compute clusters, compute instances, and Kubernetes-attached compute targets.
  name: Compute Resources
- description: Run training jobs at scale with automated ML, distributed training, and hyperparameter tuning.
  name: Model Training
- description: Deploy models as managed online endpoints, batch endpoints, or to Kubernetes for real-time and batch inference.
  name: Model Deployment
- description: Build reproducible ML pipelines with versioning, CI/CD integration, and model registry capabilities.
  name: MLOps and Pipelines
- description: Use built-in tools for fairness assessment, interpretability, and model monitoring across the lifecycle.
  name: Responsible AI
finops:
- has_sources: true
  method: derived
  name: Azure Machine Learning Finops
  primary_unit: machine per hour (billing example)
  service_category: ''
  slug: microsoft-azure-machine-learning-finops
  template: false
image: https://azure.microsoft.com/svghandler/machine-learning/
integrations:
- description: Store training data, models, and experiment artifacts in Azure Blob Storage and Data Lake.
  name: Azure Storage
- description: Deploy ML models to AKS for production-grade inference at scale.
  name: Azure Kubernetes Service
- description: Integrate ML pipelines with Azure DevOps for continuous integration and deployment.
  name: Azure DevOps
- description: Automate ML workflows with GitHub Actions for training and deployment automation.
  name: GitHub Actions
- description: Consume ML model predictions in Power BI dashboards and reports.
  name: Power BI
json_schemas:
- name: AmlComputeNodesInformation
  property_count: 2
  slug: microsoft-azure-machine-learning-aml-compute-nodes-information
- name: BatchDeployment
  property_count: 4
  slug: microsoft-azure-machine-learning-batch-deployment
- name: BatchDeploymentTrackedResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-batch-deployment-tracked-resource-arm-paginated-result
- name: BatchEndpoint
  property_count: 10
  slug: microsoft-azure-machine-learning-batch-endpoint
- name: BatchEndpointTrackedResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-batch-endpoint-tracked-resource-arm-paginated-result
- name: CapabilityHostListResult
  property_count: 2
  slug: microsoft-azure-machine-learning-capability-host-list-result
- name: CapabilityHost
  property_count: 5
  slug: microsoft-azure-machine-learning-capability-host
- name: ClusterUpdateParameters
  property_count: 1
  slug: microsoft-azure-machine-learning-cluster-update-parameters
- name: CodeContainerResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-code-container-resource-arm-paginated-result
- name: CodeContainer
  property_count: 5
  slug: microsoft-azure-machine-learning-code-container
- name: CodeVersionResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-code-version-resource-arm-paginated-result
- name: CodeVersion
  property_count: 5
  slug: microsoft-azure-machine-learning-code-version
- name: ComponentContainerResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-component-container-resource-arm-paginated-result
- name: ComponentContainer
  property_count: 5
  slug: microsoft-azure-machine-learning-component-container
- name: ComponentVersionResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-component-version-resource-arm-paginated-result
- name: ComponentVersion
  property_count: 5
  slug: microsoft-azure-machine-learning-component-version
- name: ComputeResource
  property_count: 5
  slug: microsoft-azure-machine-learning-compute-resource
- name: ComputeSecrets
  property_count: 1
  slug: microsoft-azure-machine-learning-compute-secrets
- name: DataContainerResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-data-container-resource-arm-paginated-result
- name: DataContainer
  property_count: 5
  slug: microsoft-azure-machine-learning-data-container
- name: DataVersionBaseResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-data-version-base-resource-arm-paginated-result
- name: DataVersionBase
  property_count: 5
  slug: microsoft-azure-machine-learning-data-version-base
- name: DatastoreResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-datastore-resource-arm-paginated-result
- name: Datastore
  property_count: 5
  slug: microsoft-azure-machine-learning-datastore
- name: DatastoreSecrets
  property_count: 1
  slug: microsoft-azure-machine-learning-datastore-secrets
- name: DeploymentLogsRequest
  property_count: 2
  slug: microsoft-azure-machine-learning-deployment-logs-request
- name: DeploymentLogs
  property_count: 1
  slug: microsoft-azure-machine-learning-deployment-logs
- name: DestinationAsset
  property_count: 3
  slug: microsoft-azure-machine-learning-destination-asset
- name: EndpointAuthKeys
  property_count: 2
  slug: microsoft-azure-machine-learning-endpoint-auth-keys
- name: EndpointAuthToken
  property_count: 4
  slug: microsoft-azure-machine-learning-endpoint-auth-token
- name: EnvironmentContainerResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-environment-container-resource-arm-paginated-result
- name: EnvironmentContainer
  property_count: 5
  slug: microsoft-azure-machine-learning-environment-container
- name: EnvironmentVersionResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-environment-version-resource-arm-paginated-result
- name: EnvironmentVersion
  property_count: 5
  slug: microsoft-azure-machine-learning-environment-version
- name: FeatureResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-feature-resource-arm-paginated-result
- name: Feature
  property_count: 5
  slug: microsoft-azure-machine-learning-feature
- name: FeaturesetContainerResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-featureset-container-resource-arm-paginated-result
- name: FeaturesetContainer
  property_count: 5
  slug: microsoft-azure-machine-learning-featureset-container
- name: FeaturesetVersionBackfillRequest
  property_count: 9
  slug: microsoft-azure-machine-learning-featureset-version-backfill-request
- name: FeaturesetVersionBackfillResponse
  property_count: 1
  slug: microsoft-azure-machine-learning-featureset-version-backfill-response
- name: FeaturesetVersionResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-featureset-version-resource-arm-paginated-result
- name: FeaturesetVersion
  property_count: 5
  slug: microsoft-azure-machine-learning-featureset-version
- name: FeaturestoreEntityContainerResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-featurestore-entity-container-resource-arm-paginated-result
- name: FeaturestoreEntityContainer
  property_count: 5
  slug: microsoft-azure-machine-learning-featurestore-entity-container
- name: FeaturestoreEntityVersionResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-featurestore-entity-version-resource-arm-paginated-result
- name: FeaturestoreEntityVersion
  property_count: 5
  slug: microsoft-azure-machine-learning-featurestore-entity-version
- name: GetBlobReferenceSASRequestDto
  property_count: 2
  slug: microsoft-azure-machine-learning-get-blob-reference-sasrequest-dto
- name: GetBlobReferenceSASResponseDto
  property_count: 1
  slug: microsoft-azure-machine-learning-get-blob-reference-sasresponse-dto
- name: JobBaseResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-job-base-resource-arm-paginated-result
- name: JobBase
  property_count: 5
  slug: microsoft-azure-machine-learning-job-base
- name: ListAmlUserFeatureResult
  property_count: 2
  slug: microsoft-azure-machine-learning-list-aml-user-feature-result
- name: ListUsagesResult
  property_count: 2
  slug: microsoft-azure-machine-learning-list-usages-result
- name: ListWorkspaceKeysResult
  property_count: 5
  slug: microsoft-azure-machine-learning-list-workspace-keys-result
- name: ListWorkspaceQuotas
  property_count: 2
  slug: microsoft-azure-machine-learning-list-workspace-quotas
- name: MarketplaceSubscriptionResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-marketplace-subscription-resource-arm-paginated-result
- name: MarketplaceSubscription
  property_count: 5
  slug: microsoft-azure-machine-learning-marketplace-subscription
- name: ModelContainerResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-model-container-resource-arm-paginated-result
- name: ModelContainer
  property_count: 5
  slug: microsoft-azure-machine-learning-model-container
- name: ModelVersionResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-model-version-resource-arm-paginated-result
- name: ModelVersion
  property_count: 5
  slug: microsoft-azure-machine-learning-model-version
- name: NotebookAccessTokenResult
  property_count: 8
  slug: microsoft-azure-machine-learning-notebook-access-token-result
- name: NotebookResourceInfo
  property_count: 4
  slug: microsoft-azure-machine-learning-notebook-resource-info
- name: OnlineDeployment
  property_count: 4
  slug: microsoft-azure-machine-learning-online-deployment
- name: OnlineDeploymentTrackedResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-online-deployment-tracked-resource-arm-paginated-result
- name: OnlineEndpoint
  property_count: 4
  slug: microsoft-azure-machine-learning-online-endpoint
- name: OnlineEndpointTrackedResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-online-endpoint-tracked-resource-arm-paginated-result
- name: OperationListResult
  property_count: 2
  slug: microsoft-azure-machine-learning-operation-list-result
- name: OperationList
  property_count: 2
  slug: microsoft-azure-machine-learning-operation-list
- name: OutboundRuleBasicResource
  property_count: 5
  slug: microsoft-azure-machine-learning-outbound-rule-basic-resource
- name: OutboundRuleListResult
  property_count: 2
  slug: microsoft-azure-machine-learning-outbound-rule-list-result
- name: PaginatedComputeResourcesList
  property_count: 2
  slug: microsoft-azure-machine-learning-paginated-compute-resources-list
- name: PartialBatchDeploymentPartialMinimalTrackedResourceWithProperties
  property_count: 2
  slug: microsoft-azure-machine-learning-partial-batch-deployment-partial-minimal-tracked-resource-with-properties
- name: PartialMinimalTrackedResourceWithIdentity
  property_count: 2
  slug: microsoft-azure-machine-learning-partial-minimal-tracked-resource-with-identity
- name: PartialMinimalTrackedResourceWithSkuAndIdentity
  property_count: 3
  slug: microsoft-azure-machine-learning-partial-minimal-tracked-resource-with-sku-and-identity
- name: PartialMinimalTrackedResourceWithSku
  property_count: 2
  slug: microsoft-azure-machine-learning-partial-minimal-tracked-resource-with-sku
- name: PartialRegistryPartialTrackedResource
  property_count: 3
  slug: microsoft-azure-machine-learning-partial-registry-partial-tracked-resource
- name: PendingUploadRequestDto
  property_count: 2
  slug: microsoft-azure-machine-learning-pending-upload-request-dto
- name: PendingUploadResponseDto
  property_count: 3
  slug: microsoft-azure-machine-learning-pending-upload-response-dto
- name: PrivateEndpointConnectionListResult
  property_count: 2
  slug: microsoft-azure-machine-learning-private-endpoint-connection-list-result
- name: PrivateEndpointConnection
  property_count: 9
  slug: microsoft-azure-machine-learning-private-endpoint-connection
- name: QuotaUpdateParameters
  property_count: 2
  slug: microsoft-azure-machine-learning-quota-update-parameters
- name: RegenerateEndpointKeysRequest
  property_count: 2
  slug: microsoft-azure-machine-learning-regenerate-endpoint-keys-request
- name: Registry
  property_count: 10
  slug: microsoft-azure-machine-learning-registry
- name: RegistryTrackedResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-registry-tracked-resource-arm-paginated-result
- name: ResourceList
  property_count: 2
  slug: microsoft-azure-machine-learning-resource-list
- name: Resource
  property_count: 6
  slug: microsoft-azure-machine-learning-resource
- name: ScheduleResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-schedule-resource-arm-paginated-result
- name: Schedule
  property_count: 5
  slug: microsoft-azure-machine-learning-schedule
- name: SecretExpiry
  property_count: 2
  slug: microsoft-azure-machine-learning-secret-expiry
- name: ServerlessEndpoint
  property_count: 4
  slug: microsoft-azure-machine-learning-serverless-endpoint
- name: ServerlessEndpointTrackedResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-serverless-endpoint-tracked-resource-arm-paginated-result
- name: SkuResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-sku-resource-arm-paginated-result
- name: UpdateWorkspaceQuotasResult
  property_count: 2
  slug: microsoft-azure-machine-learning-update-workspace-quotas-result
- name: VirtualMachineSizeListResult
  property_count: 1
  slug: microsoft-azure-machine-learning-virtual-machine-size-list-result
- name: WorkspaceConnectionPropertiesV2BasicResourceArmPaginatedResult
  property_count: 2
  slug: microsoft-azure-machine-learning-workspace-connection-properties-v2-basic-resource-arm-paginated-result
- name: WorkspaceConnectionPropertiesV2BasicResource
  property_count: 5
  slug: microsoft-azure-machine-learning-workspace-connection-properties-v2-basic-resource
- name: WorkspaceConnectionUpdateParameter
  property_count: 1
  slug: microsoft-azure-machine-learning-workspace-connection-update-parameter
- name: Workspace
  property_count: 10
  slug: microsoft-azure-machine-learning-workspace
- name: WorkspaceUpdateParameters
  property_count: 4
  slug: microsoft-azure-machine-learning-workspace-update-parameters
jsonld:
- class_count: 120
  name: Microsoft Azure Machine Learning Context
  property_count: 238
  slug: microsoft-azure-machine-learning-context
layout: provider
modified: '2026-12-24'
name: Azure Machine Learning
nav: Providers
network: true
overview: 'Azure Machine Learning publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 60 APIs, including Batch Deployments API, Batch Endpoints API, Capability Hosts API, and 57 more. Tagged areas include Artificial Intelligence, Microsoft Azure, Machine Learning, MLOps, and Model Deployment.


  The Azure Machine Learning catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Machine Learning''s developer surface includes getting-started guide, API reference, signup flow, CLI, changelog, authentication, developer portal, and 40 more developer resources.'
plans:
- name: Azure Machine Learning Plans Pricing
  plan_count: 4
  slug: microsoft-azure-machine-learning-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 6
  name: Azure Machine Learning Rate Limits
  slug: microsoft-azure-machine-learning-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Azure Machine Learning API Rules
  rule_count: 60
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 10
  slug: microsoft-azure-machine-learning-rules
scopes:
- name: Azure Machine Learning Scopes
  scope_count: 1
  slug: microsoft-azure-machine-learning-scopes
  summary_line: 1 scope · implicit
score:
  band: exemplar
  composite: 74.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 67.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.54
  coverage:
    artifact_dirs: 42
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.2
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 59.8
    developer_ergonomics: 73.8
    discoverability: 91.1
    operational_transparency: 71.4
  previous_composite: 72.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 70.0
      derived: 0
      marker_coverage: 0.0
      total: 60
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/microsoft-azure-machine-learning/microsoft-azure-machine-learning-2026-06-20T185423.png
security:
- kind: authentication
  name: Azure Machine Learning Authentication
  slug: microsoft-azure-machine-learning-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Azure Machine Learning Domain Security
  slug: microsoft-azure-machine-learning-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Machine Learning Vulnerability Disclosure
  slug: microsoft-azure-machine-learning-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Azure Machine Learning Trust Center
  slug: microsoft-azure-machine-learning-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: deploy-online-endpoint
  slug: microsoft-azure-machine-learning-deploy-online-endpoint
  url: https://artifacts.apis.io/microsoft-azure-machine-learning/skills/microsoft-azure-machine-learning-deploy-online-endpoint.md
- name: run-and-monitor-job
  slug: microsoft-azure-machine-learning-run-and-monitor-job
  url: https://artifacts.apis.io/microsoft-azure-machine-learning/skills/microsoft-azure-machine-learning-run-and-monitor-job.md
slug: microsoft-azure-machine-learning
tags:
- Artificial Intelligence
- Microsoft Azure
- Machine Learning
- MLOps
- Model Deployment
- Model Training
use_cases:
- description: Build and deploy predictive models for forecasting, classification, and regression scenarios.
  name: Predictive Analytics
- description: Train and deploy image classification, object detection, and segmentation models.
  name: Computer Vision
- description: Build NLP models for text classification, entity recognition, and sentiment analysis.
  name: Natural Language Processing
- description: Operationalize ML models with automated training pipelines, deployment, and monitoring.
  name: MLOps and Production ML
website: https://azure.microsoft.com/en-us/products/machine-learning
---
