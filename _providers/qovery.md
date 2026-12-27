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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 265
  human_in_the_loop: 23
  name: Qovery Agentic Access
  operation_count: 508
  slug: qovery-agentic-access
  summary_line: 508 operations · 265 acting · 23 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Account Info API from Qovery — 1 operation(s) for account info.
  name: Qovery Account Info API
  phrasing_intents:
  - id: getAccountInformation
    intent: Get my account information
    question: What is my current account information?
  - id: editAccountInformation
    intent: Change my account communication email
    question: How do I update the email used for Qovery communications?
  phrasing_ops: 2
  slug: qovery-account-info-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Alert Receivers API from Qovery — 5 operation(s) for alert receivers.
  name: Qovery Alert Receivers API
  phrasing_intents:
  - id: getAlertReceivers
    intent: List an organization's alert receivers
    question: Which alert receivers are set up for my organization?
  - id: createAlertReceiver
    intent: Create an alert receiver
    question: How do I add a new notification receiver?
  - id: getAlertReceiver
    intent: Get an alert receiver
    question: What are the details of one alert receiver?
  - id: editAlertReceiver
    intent: Update an alert receiver
    question: How do I change an existing notification receiver?
  - id: deleteAlertReceiver
    intent: Delete an alert receiver
    question: How do I remove a notification receiver?
  - id: validateExistingAlertReceiver
    intent: Test an existing alert receiver
    question: How do I check that an alert receiver already exists works?
  - id: validateNewAlertReceiver
    intent: Test a new alert receiver before creating it
    question: How do I test a notification receiver before I create it?
  phrasing_ops: 7
  slug: qovery-alert-receivers-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Alert Rules API from Qovery — 3 operation(s) for alert rules.
  name: Qovery Alert Rules API
  phrasing_intents:
  - id: createAlertRule
    intent: Create a cluster alert rule
    question: How do I alert on a cluster metric with PromQL?
  - id: getAlertRule
    intent: Get one alert rule
    question: What condition and receivers does a specific alert rule have?
  - id: editAlertRule
    intent: Update an alert rule
    question: How do I change the condition of an existing alert rule?
  - id: deleteAlertRule
    intent: Delete an alert rule
    question: How do I remove an alert rule?
  - id: getAlertRules
    intent: List an organization's alert rules
    question: Which alert rules exist in my organization?
  phrasing_ops: 5
  slug: qovery-alert-rules-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Application Actions API from Qovery — 5 operation(s) for application actions.
  name: Qovery Application Actions API
  phrasing_intents:
  - id: deployApplication
    intent: Deploy an application from a git commit
    question: How do I deploy a new version of an application from a git commit?
  - id: uninstallApplication
    intent: Delete an application's resources but keep config
    question: How do I tear down an application's resources but keep its Qovery config?
  - id: stopApplication
    intent: Stop an application
    question: How do I stop an application without uninstalling it?
  - id: redeployApplication
    intent: Redeploy an application from its current config
    question: How do I redeploy an application without changing its git commit?
  - id: rebootApplication
    intent: Reboot an application's service
    question: How do I restart just the service of an application?
  phrasing_ops: 5
  slug: qovery-application-actions-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Application Configuration API from Qovery — 2 operation(s) for application configuration.
  name: Qovery Application Configuration API
  phrasing_intents:
  - id: getApplicationNetwork
    intent: Get an application's network settings
    question: What load balancer and ingress settings does my application use?
  - id: editApplicationNetwork
    intent: Change an application's network settings
    question: How do I turn sticky sessions on for an application?
  - id: getAdvancedSettings
    intent: Get an application's advanced settings
    question: What advanced settings are configured on my application?
  - id: editAdvancedSettings
    intent: Edit an application's advanced settings
    question: How do I change the ingress timeout or body size on an application?
  phrasing_ops: 4
  slug: qovery-application-configuration-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Application Custom Domain API from Qovery — 4 operation(s) for application custom domain.
  name: Qovery Application Custom Domain API
  phrasing_intents:
  - id: listApplicationCustomDomain
    intent: List an application's custom domains
    question: Which custom domains are attached to my application?
  - id: createApplicationCustomDomain
    intent: Add a custom domain to an application
    question: How do I point my own domain at an application instead of the Qovery-generated one?
  - id: editCustomDomain
    intent: Edit a custom domain on an application
    question: Can I change the domain name on an existing custom domain?
  - id: deleteCustomDomain
    intent: Remove a custom domain from an application
    question: How do I remove a custom domain from my application?
  - id: getCustomDomainStatus
    intent: Check a custom domain's status
    question: Is my custom domain live yet?
  - id: checkApplicationCustomDomain
    intent: Check a custom domain for an application
    question: Is a custom domain I want to add already taken by another application?
  phrasing_ops: 6
  slug: qovery-application-custom-domain-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Application Deployment History API from Qovery — 2 operation(s) for application deployment history.
  name: Qovery Application Deployment History API
  phrasing_intents:
  - id: listApplicationDeploymentHistory
    intent: List an application's deployment history
    question: Did my latest application deployment succeed or fail?
  - id: listApplicationDeploymentHistoryV2
    intent: List an application's deployments (v2)
    question: Can I page through an application's deployments with a page size?
  phrasing_ops: 2
  slug: qovery-application-deployment-history-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Application Deployment Restriction API from Qovery — 2 operation(s) for application deployment restriction.
  name: Qovery Application Deployment Restriction API
  phrasing_intents:
  - id: getApplicationDeploymentRestrictions
    intent: Get an application's deployment restrictions
    question: Which files or directories trigger a rebuild of my application?
  - id: createApplicationDeploymentRestriction
    intent: Add a deployment restriction to an app
    question: How do I stop my app from rebuilding when a certain file changes?
  - id: editApplicationDeploymentRestriction
    intent: Change an application deployment restriction
    question: Can I change the value of an existing deployment restriction?
  - id: deleteApplicationDeploymentRestriction
    intent: Remove a deployment restriction from an application
    question: How do I lift a deployment restriction on a Qovery application?
  phrasing_ops: 4
  slug: qovery-application-deployment-restriction-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Application Environment Variable API from Qovery — 5 operation(s) for application environment variable.
  name: Qovery Application Environment Variable API
  phrasing_intents:
  - id: listApplicationEnvironmentVariable
    intent: List an application's environment variables
    question: What environment variables are set on my application?
  - id: createApplicationEnvironmentVariable
    intent: Add an environment variable to an application
    question: How do I add a new environment variable to my application?
  - id: importEnvironmentVariable
    intent: Import environment variables into an application
    question: Can I bulk import environment variables into an application?
  - id: deleteApplicationEnvironmentVariable
    intent: Delete an application environment variable
    question: How do I remove an environment variable from my application?
  - id: editApplicationEnvironmentVariable
    intent: Edit an application environment variable
    question: How do I change the value of an environment variable on my application?
  - id: createApplicationEnvironmentVariableOverride
    intent: Override an environment variable at the application level
    question: How do I override a higher-scope variable for just my application?
  - id: createApplicationEnvironmentVariableAlias
    intent: Alias an environment variable at the application level
    question: How do I give a different key to an existing environment variable on my app?
  phrasing_ops: 7
  slug: qovery-application-environment-variable-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Application Logs API from Qovery — 1 operation(s) for application logs.
  name: Qovery Application Logs API
  phrasing_intents:
  - id: listApplicationLog
    intent: List an application's logs
    question: What did my application log in the last 1000 entries?
  phrasing_ops: 1
  slug: qovery-application-logs-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Application Main Calls API from Qovery — 5 operation(s) for application main calls.
  name: Qovery Application Main Calls API
  phrasing_intents:
  - id: getApplication
    intent: Get an application
    question: What are the details of an application?
  - id: editApplication
    intent: Edit an application
    question: How do I change an application's name or description?
  - id: deleteApplication
    intent: Delete an application
    question: How do I delete an application?
  - id: getApplicationStatus
    intent: Get an application's status
    question: Is my application running?
  - id: listApplicationContributor
    intent: List contributors to an application
    question: Who are the contributors to an application?
  - id: listApplicationCommit
    intent: List an application's commits
    question: What commits have been made to an application's repository?
  - id: listApplicationLinks
    intent: List an application's URLs
    question: What URLs point to my application?
  phrasing_ops: 7
  slug: qovery-application-main-calls-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Application Secret API from Qovery — 4 operation(s) for application secret.
  name: Qovery Application Secret API
  phrasing_intents:
  - id: listApplicationSecrets
    intent: List an application's secrets
    question: What secrets are set on my application?
  - id: createApplicationSecret
    intent: Add a secret to an application
    question: How do I add a secret to my application?
  - id: deleteApplicationSecret
    intent: Delete an application secret
    question: How do I remove a secret from my application?
  - id: editApplicationSecret
    intent: Edit an application secret
    question: Can I change the value of an existing application secret?
  - id: createApplicationSecretOverride
    intent: Override an application secret
    question: How do I override a secret at the application level?
  - id: createApplicationSecretAlias
    intent: Alias an application secret
    question: How do I give an existing secret a different key at the application level?
  phrasing_ops: 6
  slug: qovery-application-secret-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Applications API from Qovery — 4 operation(s) for applications.
  name: Qovery Applications API
  phrasing_intents:
  - id: listApplication
    intent: List applications in an environment
    question: Which applications are deployed in my environment?
  - id: createApplication
    intent: Create an application from a Git repo
    question: How do I deploy a new application from a Git repository?
  - id: getEnvironmentApplicationStatus
    intent: Get the status of every application in an environment
    question: Is every application in my environment running?
  - id: getDefaultApplicationAdvancedSettings
    intent: Get default application settings
    question: What are the default CPU, memory and GPU settings for new applications?
  - id: cloneApplication
    intent: Clone an application to another environment
    question: How do I duplicate an existing application into a new environment?
  phrasing_ops: 5
  slug: qovery-applications-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The ArgoCD API from Qovery — 4 operation(s) for argocd.
  name: Qovery ArgoCD API
  phrasing_intents:
  - id: saveArgoCdCredentials
    intent: Save ArgoCD credentials for a cluster
    question: How do I point a cluster at my ArgoCD instance?
  - id: getArgoCdCredentials
    intent: Get ArgoCD credentials for a cluster
    question: Where do I find the ArgoCD URL and token saved for a cluster?
  - id: deleteArgoCdCredentials
    intent: Delete ArgoCD credentials for a cluster
    question: How do I remove the ArgoCD credentials from a cluster?
  - id: checkArgoCdConnection
    intent: Test an ArgoCD URL and token before saving
    question: Can I verify an ArgoCD URL and token work before saving them?
  - id: saveArgoCdDestinationClusterMapping
    intent: Map an ArgoCD destination cluster to a Qovery cluster
    question: How do I map an ArgoCD destination cluster to a Qovery cluster?
  - id: listArgoCdDestinationClusterMappings
    intent: List ArgoCD destination cluster mappings
    question: Which Qovery clusters are mapped to ArgoCD destination clusters?
  - id: getArgoCdApp
    intent: Get an ArgoCD application by ID
    question: How do I look up an ArgoCD application by its ID?
  phrasing_ops: 7
  slug: qovery-argocd-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Backups API from Qovery — 2 operation(s) for backups.
  name: Qovery Backups API
  phrasing_intents:
  - id: listDatabaseBackup
    intent: List a database's backups
    question: What backups exist for my database?
  - id: addBackupDatabase
    intent: Add a backup to a database
    question: How do I create a backup of my database?
  - id: removeDatabaseBackup
    intent: Delete a database backup
    question: How do I delete an old backup from my database?
  phrasing_ops: 3
  slug: qovery-backups-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Billing API from Qovery — 14 operation(s) for billing.
  name: Qovery Billing API
  phrasing_intents:
  - id: getOrganizationCurrentCost
    intent: Get the organization's current cost
    question: How much is my organization's current bill?
  - id: addCreditCode
    intent: Apply a credit code to an organization
    question: How do I redeem a credit code against my organization?
  - id: changePlan
    intent: Change an organization's plan
    question: How do I upgrade my organization's plan?
  - id: getClusterCurrentCost
    intent: Get a cluster's cost range
    question: What is the estimated cost range for my cluster?
  - id: getOrganizationBillingInfo
    intent: Get an organization's billing address
    question: What billing address is on file for my organization?
  - id: editOrganizationBillingInfo
    intent: Update an organization's billing address
    question: How do I change the billing address on my organization?
  - id: getOrganizationBillingStatus
    intent: Check an organization's billing status
    question: Is my organization's billing valid?
  - id: generateBillingUsageReport
    intent: Generate a billing usage report
    question: How do I get a usage report for my organization?
  phrasing_ops: 16
  slug: qovery-billing-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Cloud Provider API from Qovery — 18 operation(s) for cloud provider.
  name: Qovery Cloud Provider API
  phrasing_intents:
  - id: listCloudProvider
    intent: List cloud providers available
    question: Which cloud providers can I deploy on?
  - id: listAWSRegions
    intent: List AWS regions
    question: Which AWS regions can I deploy to?
  - id: listAWSFeatures
    intent: List AWS features available
    question: What features does AWS support for clusters?
  - id: listAWSInstanceType
    intent: List AWS instance types
    question: Which EC2 instance types does AWS support?
  - id: listAWSManagedDatabaseType
    intent: List AWS managed database types
    question: What managed database types does AWS support?
  - id: listAWSManagedDatabaseInstanceType
    intent: List AWS managed database instance types in a region
    question: Which managed database instance types are available in an AWS region?
  - id: listAzureAKSInstanceType
    intent: List Azure AKS instance types
    question: Which instance types can I use for AKS clusters in Azure?
  - id: listAWSEKSInstanceType
    intent: List AWS EKS instance types
    question: Which instance types can I use for EKS clusters in AWS?
  phrasing_ops: 18
  slug: qovery-cloud-provider-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Cloud Provider Credentials API from Qovery — 10 operation(s) for cloud provider credentials.
  name: Qovery Cloud Provider Credentials API
  phrasing_intents:
  - id: listAWSCredentials
    intent: List AWS credentials for an organization
    question: Which AWS credentials are set up in my organization?
  - id: createAWSCredentials
    intent: Add AWS credentials to an organization
    question: How do I let Qovery deploy to my AWS account?
  - id: getAWSCredentials
    intent: Get one AWS credential set
    question: What role ARN and access key belong to a specific AWS credential set?
  - id: editAWSCredentials
    intent: Update an AWS credential set
    question: Can I rotate the access key on an existing AWS credential set?
  - id: deleteAWSCredentials
    intent: Delete an AWS credential set
    question: How do I remove AWS credentials from an organization?
  - id: listOnPremiseCredentials
    intent: List on-premise credentials for an organization
    question: Which on-premise credentials are configured in my organization?
  - id: createOnPremiseCredentials
    intent: Add on-premise credentials to an organization
    question: How do I connect Qovery to my on-premise Kubernetes cluster?
  - id: getOnPremiseCredentials
    intent: Get one on-premise credential set
    question: What name does a specific on-premise credential set have?
  phrasing_ops: 25
  slug: qovery-cloud-provider-credentials-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Cluster API from Qovery — 1 operation(s) for cluster.
  name: Qovery Cluster API
  phrasing_intents:
  - id: get-cluster-token-by-clusterId
    intent: Get a cluster's API token
    question: How do I get the API token for a cluster?
  phrasing_ops: 1
  slug: qovery-cluster-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Clusters API from Qovery — 24 operation(s) for clusters.
  name: Qovery Clusters API
  phrasing_intents:
  - id: listOrganizationCluster
    intent: List clusters in an organization
    question: Which Kubernetes clusters exist in my organization?
  - id: createCluster
    intent: Create a Kubernetes cluster
    question: How do I create a new Kubernetes cluster in my organization?
  - id: getOrganizationClusterStatus
    intent: List cluster statuses across an organization
    question: What is the status of every cluster in my organization?
  - id: deleteCluster
    intent: Delete a cluster
    question: How do I delete a Kubernetes cluster I no longer need?
  - id: editCluster
    intent: Edit an existing cluster's settings
    question: How do I change the region or instance type of a cluster I already created?
  - id: getClusterStatus
    intent: Get the status of one cluster
    question: Is my cluster up and running?
  - id: getInstallationHelmValues
    intent: Get Helm values for a self-managed cluster install
    question: Where can I see the Helm values used to install a self-managed cluster?
  - id: getClusterKubeconfig
    intent: Get a cluster's kubeconfig
    question: How do I download the kubeconfig for a cluster to connect kubectl?
  phrasing_ops: 31
  slug: qovery-clusters-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Container Actions API from Qovery — 5 operation(s) for container actions.
  name: Qovery Container Actions API
  phrasing_intents:
  - id: deployContainer
    intent: Deploy a container image
    question: How do I deploy a new container image to a container?
  - id: uninstallContainer
    intent: Delete a container's resources
    question: How do I delete the resources of a container but keep its configuration?
  - id: stopContainer
    intent: Stop a container
    question: How do I stop a container without uninstalling it?
  - id: redeployContainer
    intent: Redeploy a container
    question: How do I redeploy a container with its current image?
  - id: rebootContainer
    intent: Reboot a container
    question: How do I restart the service of a container?
  phrasing_ops: 5
  slug: qovery-container-actions-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Container Configuration API from Qovery — 2 operation(s) for container configuration.
  name: Qovery Container Configuration API
  phrasing_intents:
  - id: getContainerAdvancedSettings
    intent: Get a container's advanced settings
    question: What advanced settings are configured on my container?
  - id: editContainerAdvancedSettings
    intent: Edit a container's advanced settings
    question: How do I change the custom domain check setting on a container?
  - id: getContainerNetwork
    intent: Get a container's network status
    question: Is the network for my container up and running?
  - id: editContainerNetwork
    intent: Edit a container's network settings
    question: How do I turn sticky sessions on for a container?
  phrasing_ops: 4
  slug: qovery-container-configuration-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Container Custom Domain API from Qovery — 4 operation(s) for container custom domain.
  name: Qovery Container Custom Domain API
  phrasing_intents:
  - id: listContainerCustomDomain
    intent: List custom domains on a container
    question: Which custom domains are attached to my container?
  - id: createContainerCustomDomain
    intent: Add a custom domain to a container
    question: How do I point my own domain at a container instead of the Qovery-generated one?
  - id: editContainerCustomDomain
    intent: Edit a custom domain on a container
    question: Can I change the domain or certificate settings of an existing custom domain?
  - id: deleteContainerCustomDomain
    intent: Remove a custom domain from a container
    question: How do I remove a custom domain from a container?
  - id: getContainerCustomDomainStatus
    intent: Check a custom domain's status
    question: Is my custom domain on the container ready?
  - id: checkContainerCustomDomain
    intent: Check a container custom domain
    question: Is a custom domain already taken on my container?
  phrasing_ops: 6
  slug: qovery-container-custom-domain-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Container Deployment History API from Qovery — 2 operation(s) for container deployment history.
  name: Qovery Container Deployment History API
  phrasing_intents:
  - id: listContainerDeploymentHistory
    intent: List recent container deployments
    question: What were the last 20 deployments of a container?
  - id: listContainerDeploymentHistoryV2
    intent: List container deployments with pagination
    question: Can I page through a container's deployments?
  phrasing_ops: 2
  slug: qovery-container-deployment-history-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Container Environment Variable API from Qovery — 5 operation(s) for container environment variable.
  name: Qovery Container Environment Variable API
  phrasing_intents:
  - id: listContainerEnvironmentVariable
    intent: List a container's environment variables
    question: Which environment variables are set on my container?
  - id: createContainerEnvironmentVariable
    intent: Add an environment variable to a container
    question: How do I add a new environment variable to a container?
  - id: importContainerEnvironmentVariable
    intent: Import environment variables into a container
    question: Can I bulk import a list of environment variables into a container?
  - id: deleteContainerEnvironmentVariable
    intent: Delete an environment variable from a container
    question: How do I remove an environment variable from a container?
  - id: editContainerEnvironmentVariable
    intent: Edit an environment variable on a container
    question: Can I change the value of an environment variable already defined on a container?
  - id: createContainerEnvironmentVariableOverride
    intent: Override an env var at the container level
    question: Can I override a project or environment variable at the container level?
  - id: createContainerEnvironmentVariableAlias
    intent: Alias an env var at the container level
    question: Can I give an existing env var a different name at the container level?
  phrasing_ops: 7
  slug: qovery-container-environment-variable-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Container Logs API from Qovery — 1 operation(s) for container logs.
  name: Qovery Container Logs API
  phrasing_intents:
  - id: listContainerLog
    intent: List a container's logs
    question: How do I see the last 1000 logs of a container?
  phrasing_ops: 1
  slug: qovery-container-logs-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Container Main Calls API from Qovery — 3 operation(s) for container main calls.
  name: Qovery Container Main Calls API
  phrasing_intents:
  - id: getContainer
    intent: Get a container's configuration
    question: What image, ports and healthchecks does a container use?
  - id: editContainer
    intent: Update a container's image, ports and scaling
    question: How do I change the image or tag a container runs?
  - id: deleteContainer
    intent: Delete a container
    question: How do I remove a container I no longer need?
  - id: getContainerStatus
    intent: Get a container's status
    question: Is my container running or crashed?
  - id: listContainerLinks
    intent: List a container's URLs
    question: What custom and autogenerated URLs does my container have?
  phrasing_ops: 5
  slug: qovery-container-main-calls-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Container Registries API from Qovery — 4 operation(s) for container registries.
  name: Qovery Container Registries API
  phrasing_intents:
  - id: listContainerRegistry
    intent: List container registries in an organization
    question: Which container registries are connected to my organization?
  - id: createContainerRegistry
    intent: Create a container registry
    question: How do I connect a Docker Hub or ECR registry to my organization?
  - id: getContainerRegistry
    intent: Get a container registry
    question: What type and URL is a specific container registry?
  - id: deleteContainerRegistry
    intent: Delete a container registry
    question: How do I disconnect a registry from my organization?
  - id: editContainerRegistry
    intent: Edit a container registry
    question: How do I rename or change the URL of an existing registry?
  - id: getContainerVersions
    intent: List image versions in a registry
    question: Which image versions are available in a container registry?
  - id: listAvailableContainerRegistry
    intent: List supported container registry types
    question: Which container registry types does Qovery support?
  phrasing_ops: 7
  slug: qovery-container-registries-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Container Secret API from Qovery — 4 operation(s) for container secret.
  name: Qovery Container Secret API
  phrasing_intents:
  - id: listContainerSecrets
    intent: List a container's secrets
    question: Which secrets are mounted on my container?
  - id: createContainerSecret
    intent: Add a secret to a container
    question: How do I add a secret to a container?
  - id: deleteContainerSecret
    intent: Delete a container secret
    question: How do I remove a secret from a container?
  - id: editContainerSecret
    intent: Edit a container secret
    question: Can I change the value of a secret on a container?
  - id: createContainerSecretOverride
    intent: Override a container secret
    question: How do I override a secret at the container level?
  - id: createContainerSecretAlias
    intent: Alias a container secret
    question: How do I give a secret a different key at the container level?
  phrasing_ops: 6
  slug: qovery-container-secret-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Containers API from Qovery — 7 operation(s) for containers.
  name: Qovery Containers API
  phrasing_intents:
  - id: getContainerRegistryContainerStatus
    intent: List container statuses in a container registry
    question: Which containers are running in my container registry?
  - id: listContainer
    intent: List containers in an environment
    question: What containers are deployed in my environment?
  - id: createContainer
    intent: Deploy a container from a registry image
    question: How do I deploy a container from an ECR, Docker Hub or Scaleway image?
  - id: getEnvironmentContainerStatus
    intent: List container statuses in an environment
    question: Which containers are up and running in my environment?
  - id: autoDeployContainerEnvironments
    intent: Auto-deploy containers across environments
    question: How do I push a new image tag to every environment that has auto-deploy enabled?
  - id: previewContainerEnvironments
    intent: Preview containers in each environment
    question: How do I spin up a preview environment for each container with a new image tag?
  - id: getDefaultContainerAdvancedSettings
    intent: Get default container advanced settings
    question: What are the default CPU, memory and autoscaling settings for containers?
  - id: cloneContainer
    intent: Clone a container to another environment
    question: How do I copy an existing container into a different environment?
  phrasing_ops: 8
  slug: qovery-containers-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Database Actions API from Qovery — 5 operation(s) for database actions.
  name: Qovery Database Actions API
  phrasing_intents:
  - id: redeployDatabase
    intent: Redeploy a database
    question: How do I redeploy a database to apply configuration changes?
  - id: rebootDatabase
    intent: Restart a database service
    question: How do I restart the database service without stopping it?
  - id: stopDatabase
    intent: Stop a database
    question: How do I stop a database that is no longer in use?
  - id: deployDatabase
    intent: Deploy a database
    question: How do I deploy a database after making changes to it?
  - id: uninstallDatabase
    intent: Uninstall a database
    question: How do I permanently remove a database?
  phrasing_ops: 5
  slug: qovery-database-actions-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Database Application API from Qovery — 2 operation(s) for database application.
  name: Qovery Database Application API
  phrasing_intents:
  - id: listDatabaseApplication
    intent: List applications using a database
    question: Which applications are connected to a database?
  - id: removeApplicationFromDatabase
    intent: Remove an application from a database
    question: How do I disconnect an application from a database?
  phrasing_ops: 2
  slug: qovery-database-application-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Database Deployment History API from Qovery — 2 operation(s) for database deployment history.
  name: Qovery Database Deployment History API
  phrasing_intents:
  - id: listDatabaseDeploymentHistory
    intent: List a database's deployment history
    question: What deployments has my database had?
  - id: listDatabaseDeploymentHistoryV2
    intent: List a database's deployments (v2)
    question: Can I get a database's deployments in a v2 paginated list?
  phrasing_ops: 2
  slug: qovery-database-deployment-history-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Database Main Calls API from Qovery — 4 operation(s) for database main calls.
  name: Qovery Database Main Calls API
  phrasing_intents:
  - id: getDatabase
    intent: Get a database by ID
    question: What are the details of a specific database I created?
  - id: editDatabase
    intent: Edit a database's settings
    question: How do I change the version or instance type of a database?
  - id: deleteDatabase
    intent: Delete a database
    question: How do I delete a database I no longer need?
  - id: getDatabaseStatus
    intent: Get a database's status
    question: Is my database up and running?
  - id: listDatabaseVersion
    intent: List versions a database can upgrade to
    question: Which PostgreSQL versions can I upgrade my database to?
  - id: getDatabaseMasterCredentials
    intent: Get a database's master credentials
    question: Where do I find the master username and password for a database?
  - id: editDatabaseCredentials
    intent: Rotate a database's master password
    question: How do I rotate the master password of a database?
  phrasing_ops: 7
  slug: qovery-database-main-calls-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Databases API from Qovery — 4 operation(s) for databases.
  name: Qovery Databases API
  phrasing_intents:
  - id: listEnvironmentDatabaseConfig
    intent: List database types, versions and modes for an environment
    question: Which database types, versions and modes can I use in my environment?
  - id: listDatabase
    intent: List databases in an environment
    question: Which databases are running in my environment?
  - id: createDatabase
    intent: Create a database in an environment
    question: How do I spin up a new database in my environment?
  - id: getEnvironmentDatabaseStatus
    intent: Get the status of all databases in an environment
    question: Are all the databases in my environment up and running?
  - id: cloneDatabase
    intent: Clone a database to another environment
    question: How do I copy an existing database into a different environment?
  phrasing_ops: 5
  slug: qovery-databases-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Deployment Queue Actions API from Qovery — 1 operation(s) for deployment queue actions.
  name: Qovery Deployment Queue Actions API
  phrasing_intents:
  - id: cancelDeploymentRequest
    intent: Cancel a deployment request
    question: Can I stop a deployment request that is still waiting in the queue?
  phrasing_ops: 1
  slug: qovery-deployment-queue-actions-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Deployment Stage Main Calls API from Qovery — 6 operation(s) for deployment stage main calls.
  name: Qovery Deployment Stage Main Calls API
  phrasing_intents:
  - id: ListEnvironmentDeploymentStage
    intent: List deployment stages in an environment
    question: What deployment stages exist in my environment?
  - id: CreateEnvironmentDeploymentStage
    intent: Create a deployment stage in an environment
    question: How do I add a new stage like staging to an environment?
  - id: getDeploymentStage
    intent: Get a deployment stage
    question: What is the name and description of one deployment stage?
  - id: DeleteDeploymentStage
    intent: Delete a deployment stage
    question: How do I remove a deployment stage from an environment?
  - id: EditDeploymentStage
    intent: Rename a deployment stage
    question: How do I rename an existing deployment stage?
  - id: AttachServiceToDeploymentStage
    intent: Move a service to a deployment stage
    question: How do I move an application or job into a specific stage?
  - id: MoveBeforeDeploymentStage
    intent: Move a stage before another stage
    question: How do I put a deployment stage right before a specific stage?
  - id: MoveAfterDeploymentStage
    intent: Move a stage after another stage
    question: How do I put a deployment stage right after a specific stage?
  phrasing_ops: 9
  slug: qovery-deployment-stage-main-calls-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Environment Actions API from Qovery — 12 operation(s) for environment actions.
  name: Qovery Environment Actions API
  phrasing_intents:
  - id: deployEnvironment
    intent: Deploy all services in an environment
    question: How do I deploy the latest version of every service in an environment?
  - id: uninstallEnvironment
    intent: Uninstall all services in an environment
    question: How do I tear down every service in an environment?
  - id: stopEnvironment
    intent: Stop all services in an environment
    question: How do I stop every service in an environment without deleting it?
  - id: redeployEnvironment
    intent: Redeploy all services in an environment
    question: How do I redeploy every service in an environment?
  - id: cancelEnvironmentDeployment
    intent: Cancel a running environment deployment
    question: How do I stop a deployment that is in progress?
  - id: cloneEnvironment
    intent: Clone an environment
    question: How do I copy an environment with the same configuration?
  - id: deployAllServices
    intent: Deploy selected services in an environment
    question: How do I deploy only certain applications or databases in an environment?
  - id: rebootServices
    intent: Reboot selected services in an environment
    question: How do I restart specific applications or databases?
  phrasing_ops: 12
  slug: qovery-environment-actions-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Environment API from Qovery — 6 operation(s) for environment.
  name: Qovery Environment API
  phrasing_intents:
  - id: checkDockerfile
    intent: Check a Dockerfile in an environment
    question: Is the Dockerfile in my environment valid?
  - id: checkHelmRepository
    intent: Check a Helm repository in an environment
    question: Is the Helm repository configuration in my environment valid?
  - id: checkContainerImage
    intent: Check a container image configuration
    question: Is my container image tag reachable?
  - id: checkGitFile
    intent: Check Git file configuration in an environment
    question: Are the files in my Git repository valid for this environment?
  - id: getDeploymentStatusByDeploymentRequestId
    intent: Get deployment status by request ID
    question: Has my deployment request finished?
  - id: listEnvironmentServicesLinks
    intent: List services linked to an environment
    question: Which services are linked to my environment?
  phrasing_ops: 6
  slug: qovery-environment-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Environment Deployment History API from Qovery — 3 operation(s) for environment deployment history.
  name: Qovery Environment Deployment History API
  phrasing_intents:
  - id: listEnvironmentDeploymentHistory
    intent: List an environment's deployment history
    question: What deployments have run on my environment recently?
  - id: listEnvironmentDeploymentHistoryV2
    intent: List an environment's deployments (v2)
    question: What's the v2 way to list an environment's deployments?
  - id: generateDeploymentBuildUsageReport
    intent: Generate a build runner usage report
    question: Can I get a CPU and memory usage report for a deployment's build runners?
  phrasing_ops: 3
  slug: qovery-environment-deployment-history-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Environment Deployment Rule API from Qovery — 2 operation(s) for environment deployment rule.
  name: Qovery Environment Deployment Rule API
  phrasing_intents:
  - id: getEnvironmentDeploymentRule
    intent: Get an environment's deployment rule
    question: What auto-stop and auto-preview settings does my environment have?
  - id: editEnvironmentDeploymentRule
    intent: Edit an environment's deployment schedule
    question: Can I change the auto-stop time of an environment's deployment rule?
  phrasing_ops: 2
  slug: qovery-environment-deployment-rule-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Environment Export API from Qovery — 1 operation(s) for environment export.
  name: Qovery Environment Export API
  phrasing_intents:
  - id: exportEnvironmentConfigurationIntoTerraform
    intent: Export an environment to Terraform
    question: How do I export my Qovery environment as Terraform files?
  phrasing_ops: 1
  slug: qovery-environment-export-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Environment Logs API from Qovery — 2 operation(s) for environment logs.
  name: Qovery Environment Logs API
  phrasing_intents:
  - id: listEnvironmentLog
    intent: List the last 1000 deployment logs
    question: What did my environment deployment log say in the last 1000 lines?
  - id: listEnvironmentLogs
    intent: List the last 1000 deployment logs (v2)
    question: Can I get the v2 deployment logs for my environment?
  phrasing_ops: 2
  slug: qovery-environment-logs-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Environment Main Calls API from Qovery — 7 operation(s) for environment main calls.
  name: Qovery Environment Main Calls API
  phrasing_intents:
  - id: getEnvironment
    intent: Get an environment's details
    question: What are the details of a Qovery environment?
  - id: editEnvironment
    intent: Rename or change an environment's mode
    question: How do I rename an environment?
  - id: deleteEnvironment
    intent: Delete an environment
    question: How do I delete an environment?
  - id: getEnvironmentStatus
    intent: Get an environment's status
    question: Is my environment up and running?
  - id: getEnvironmentStatuses
    intent: Get an environment's status per service
    question: How is each service in my environment doing?
  - id: getEnvironmentStatusesWithStages
    intent: Get an environment's status with deployment stages
    question: What stage is my environment in and what is its status?
  - id: listServicesByEnvironmentId
    intent: List services in an environment
    question: Which services are running in my environment?
  - id: listDeploymentRequestByEnvironmentId
    intent: List pending deployments for an environment
    question: What deployments are waiting to run for an environment?
  phrasing_ops: 9
  slug: qovery-environment-main-calls-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Environment Secret API from Qovery — 4 operation(s) for environment secret.
  name: Qovery Environment Secret API
  phrasing_intents:
  - id: listEnvironmentSecrets
    intent: List secrets in an environment
    question: What secrets are set on my environment?
  - id: createEnvironmentSecret
    intent: Add a secret to an environment
    question: How do I add a new secret to my environment?
  - id: deleteEnvironmentSecret
    intent: Delete an environment secret
    question: How do I remove a secret from my environment?
  - id: editEnvironmentSecret
    intent: Edit an environment secret
    question: Can I change the value of an existing environment secret?
  - id: createEnvironmentSecretOverride
    intent: Override a higher-scope secret
    question: How do I override a project or application secret at the environment level?
  - id: createEnvironmentSecretAlias
    intent: Alias a higher-scope secret
    question: How do I give an existing secret a different key at the environment level?
  phrasing_ops: 6
  slug: qovery-environment-secret-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Environment Variable API from Qovery — 4 operation(s) for environment variable.
  name: Qovery Environment Variable API
  phrasing_intents:
  - id: listEnvironmentEnvironmentVariable
    intent: List an environment's variables
    question: Which environment variables are set on my environment?
  - id: createEnvironmentEnvironmentVariable
    intent: Add an environment variable
    question: How do I add a new environment variable to an environment?
  - id: deleteEnvironmentEnvironmentVariable
    intent: Delete an environment variable
    question: How do I remove an environment variable from an environment?
  - id: editEnvironmentEnvironmentVariable
    intent: Edit an environment variable
    question: Can I change the value of an existing environment variable?
  - id: createEnvironmentEnvironmentVariableOverride
    intent: Override an environment variable at the environment level
    question: How do I override a variable defined at a higher scope for this environment?
  - id: createEnvironmentEnvironmentVariableAlias
    intent: Alias an environment variable at the environment level
    question: How do I give an existing variable a different name in this environment?
  phrasing_ops: 6
  slug: qovery-environment-variable-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Environments API from Qovery — 4 operation(s) for environments.
  name: Qovery Environments API
  phrasing_intents:
  - id: listEnvironment
    intent: List environments in a project
    question: Which environments exist in my project?
  - id: createEnvironment
    intent: Create an environment
    question: How do I create a new environment in a project?
  - id: getProjectEnvironmentsStatus
    intent: Get environment statuses
    question: What is the status of each environment in my project?
  - id: getProjectEnvironmentServiceNumber
    intent: Count services per environment
    question: How many services run in each environment of my project?
  - id: getProjectEnvironmentsOverview
    intent: Get an overview of environments
    question: What is the deployment status and service count of each environment?
  phrasing_ops: 5
  slug: qovery-environments-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Git repositories API from Qovery — 8 operation(s) for git repositories.
  name: Qovery Git repositories API
  phrasing_intents:
  - id: listDirectoriesFromGitRepository
    intent: List subdirectories of a git repository path
    question: What subdirectories exist at a path in my git repository?
  - id: getGitProviderAccount
    intent: Get my connected git provider account
    question: Which git provider account is connected to my Qovery user?
  - id: getGithubRepositories
    intent: List my GitHub repositories
    question: What GitHub repositories do I have access to?
  - id: getGithubRepositoryBranches
    intent: List branches of a GitHub repo
    question: Which branches exist in a GitHub repository?
  - id: getGitlabRepositories
    intent: List my GitLab repositories
    question: What GitLab repositories are connected to my account?
  - id: getGitlabRepositoryBranches
    intent: List branches of a GitLab repo
    question: Which branches are in a GitLab repository?
  - id: getBitbucketRepositories
    intent: List my Bitbucket repositories
    question: What Bitbucket repositories do I have access to?
  - id: getBitbucketRepositoryBranches
    intent: List branches of a Bitbucket repo
    question: Which branches exist in a Bitbucket repository?
  phrasing_ops: 8
  slug: qovery-git-repositories-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Github App API from Qovery — 2 operation(s) for github app.
  name: Qovery Github App API
  phrasing_intents:
  - id: organizationGithubAppConnect
    intent: Connect a GitHub account to an organization
    question: How do I link my GitHub account to a Qovery organization?
  - id: organizationGithubAppDisconnect
    intent: Disconnect a GitHub account from an organization
    question: How do I unlink a GitHub account from an organization?
  phrasing_ops: 2
  slug: qovery-github-app-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Helm Actions API from Qovery — 4 operation(s) for helm actions.
  name: Qovery Helm Actions API
  phrasing_intents:
  - id: deployHelm
    intent: Deploy a Helm chart
    question: How do I deploy a Helm chart from a git commit?
  - id: uninstallHelm
    intent: Uninstall a Helm chart
    question: How do I remove a Helm chart's resources but keep its configuration?
  - id: redeployHelm
    intent: Redeploy a Helm chart
    question: How do I redeploy a Helm chart that is already running?
  - id: stopHelm
    intent: Stop a Helm chart
    question: How do I stop a Helm chart without uninstalling it?
  phrasing_ops: 4
  slug: qovery-helm-actions-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Helm Configuration API from Qovery — 1 operation(s) for helm configuration.
  name: Qovery Helm Configuration API
  phrasing_intents:
  - id: getHelmAdvancedSettings
    intent: Get a Helm chart's advanced settings
    question: What advanced settings are configured for my Helm chart?
  - id: editHelmAdvancedSettings
    intent: Edit a Helm chart's advanced settings
    question: How do I change the ingress proxy buffer size on a Helm chart?
  phrasing_ops: 2
  slug: qovery-helm-configuration-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Helm Custom Domain API from Qovery — 3 operation(s) for helm custom domain.
  name: Qovery Helm Custom Domain API
  phrasing_intents:
  - id: listHelmCustomDomain
    intent: List custom domains on a Helm chart
    question: Which custom domains are attached to my Helm chart?
  - id: createHelmCustomDomain
    intent: Add a custom domain to a Helm chart
    question: How do I point my own domain at a Helm chart instead of the generated one?
  - id: editHelmCustomDomain
    intent: Change a Helm custom domain
    question: Can I change the domain name on a Helm chart's custom domain?
  - id: deleteHelmCustomDomain
    intent: Remove a custom domain from a Helm chart
    question: How do I stop a Helm chart from serving a custom domain?
  - id: getHelmCustomDomain
    intent: Get one custom domain on a Helm chart
    question: What domain name and certificate settings does one Helm custom domain have?
  - id: checkHelmCustomDomain
    intent: Check a domain name for a Helm chart
    question: Can I check whether a domain name is available for a Helm chart before adding it?
  phrasing_ops: 6
  slug: qovery-helm-custom-domain-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Helm Deployment History API from Qovery — 2 operation(s) for helm deployment history.
  name: Qovery Helm Deployment History API
  phrasing_intents:
  - id: listHelmDeploymentHistory
    intent: List recent Helm deployments
    question: What were the last 20 Helm deployments for a chart?
  - id: listHelmDeploymentHistoryV2
    intent: List Helm deployments with page size
    question: Can I page through Helm deployment history?
  phrasing_ops: 2
  slug: qovery-helm-deployment-history-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Helm Deployment Restriction API from Qovery — 2 operation(s) for helm deployment restriction.
  name: Qovery Helm Deployment Restriction API
  phrasing_intents:
  - id: getHelmDeploymentRestrictions
    intent: Get Helm deployment restrictions
    question: Which files or directories trigger a Helm chart rebuild?
  - id: createHelmDeploymentRestriction
    intent: Restrict Helm chart rebuilds
    question: How do I stop a Helm chart from rebuilding when certain files change?
  - id: editHelmDeploymentRestriction
    intent: Edit a Helm deployment restriction
    question: Can I change the value of an existing Helm deployment restriction?
  - id: deleteHelmDeploymentRestriction
    intent: Delete a Helm deployment restriction
    question: How do I remove a Helm deployment restriction?
  phrasing_ops: 4
  slug: qovery-helm-deployment-restriction-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Helm Main Calls API from Qovery — 5 operation(s) for helm main calls.
  name: Qovery Helm Main Calls API
  phrasing_intents:
  - id: getHelm
    intent: Get a Helm chart
    question: How do I look up a Helm chart by its ID?
  - id: editHelm
    intent: Edit a Helm chart
    question: How do I change the source or values of a Helm chart?
  - id: deleteHelm
    intent: Delete a Helm chart
    question: How do I delete a Helm chart?
  - id: listHelmCommit
    intent: List commits to a Helm chart
    question: What commits have been made to a Helm chart's repository?
  - id: getHelmStatus
    intent: Get a Helm chart's status
    question: Is my Helm chart deployed and healthy?
  - id: listHelmLinks
    intent: List URLs for a Helm chart
    question: What custom and auto-generated URLs does my Helm chart have?
  - id: getHelmKubernetesServices
    intent: List a Helm chart's Kubernetes services
    question: Which Kubernetes services does my Helm chart expose?
  phrasing_ops: 7
  slug: qovery-helm-main-calls-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Helm Repositories API from Qovery — 4 operation(s) for helm repositories.
  name: Qovery Helm Repositories API
  phrasing_intents:
  - id: listAvailableHelmRepository
    intent: List supported Helm repositories
    question: Which Helm repositories does Qovery support?
  - id: listHelmRepository
    intent: List Helm repositories in an organization
    question: Which Helm repositories are configured in my organization?
  - id: createHelmRepository
    intent: Add a Helm repository to an organization
    question: How do I add a private Helm repository to my organization?
  - id: getHelmRepository
    intent: Get a Helm repository
    question: How do I see the details of one Helm repository?
  - id: deleteHelmRepository
    intent: Delete a Helm repository
    question: How do I remove a Helm repository from my organization?
  - id: editHelmRepository
    intent: Edit a Helm repository
    question: How do I change the URL of an existing Helm repository?
  - id: getHelmCharts
    intent: List Helm charts in a repository
    question: Which Helm charts are available in a repository?
  phrasing_ops: 7
  slug: qovery-helm-repositories-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Helms API from Qovery — 5 operation(s) for helms.
  name: Qovery Helms API
  phrasing_intents:
  - id: getDefaultHelmAdvancedSettings
    intent: List default Helm advanced settings
    question: What advanced Helm settings are used by default?
  - id: listHelms
    intent: List Helm charts in an environment
    question: Which Helm charts are deployed in my environment?
  - id: createHelm
    intent: Deploy a Helm chart
    question: How do I deploy a Helm chart into an environment?
  - id: createHelmDefaultValues
    intent: Get Helm default values for a source
    question: What default values does a Helm chart source use?
  - id: getEnvironmentHelmStatus
    intent: Check Helm statuses in an environment
    question: Which Helm charts in my environment are failing?
  - id: cloneHelm
    intent: Clone a Helm chart
    question: How do I copy an existing Helm chart into another environment?
  phrasing_ops: 6
  slug: qovery-helms-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Job Actions API from Qovery — 5 operation(s) for job actions.
  name: Qovery Job Actions API
  phrasing_intents:
  - id: deployJob
    intent: Deploy a job from a commit or image
    question: How do I redeploy a job from a specific Git commit?
  - id: uninstallJob
    intent: Delete a job's resources but keep its config
    question: How do I tear down the resources of a job but keep its configuration?
  - id: redeployJob
    intent: Redeploy a job
    question: How do I redeploy a job that already ran?
  - id: stopJob
    intent: Stop a running job
    question: How do I stop a job that is running?
  - id: cleanFailedJob
    intent: Clean up a failed job
    question: How do I clean up a job that failed to deploy?
  phrasing_ops: 5
  slug: qovery-job-actions-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Job Configuration API from Qovery — 1 operation(s) for job configuration.
  name: Qovery Job Configuration API
  phrasing_intents:
  - id: getJobAdvancedSettings
    intent: Get a job's advanced settings
    question: What CPU, RAM and timeout limits are set on a job?
  - id: editJobAdvancedSettings
    intent: Edit a job's advanced settings
    question: How do I raise the build timeout on a job?
  phrasing_ops: 2
  slug: qovery-job-configuration-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Job Deployment History API from Qovery — 2 operation(s) for job deployment history.
  name: Qovery Job Deployment History API
  phrasing_intents:
  - id: listJobDeploymentHistory
    intent: List a job's deployment history
    question: What deployments has a job run in the last 20 runs?
  - id: listJobDeploymentHistoryV2
    intent: List a job's deployments with pagination
    question: Can I page through a job's deployment history?
  phrasing_ops: 2
  slug: qovery-job-deployment-history-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Job Deployment Restriction API from Qovery — 2 operation(s) for job deployment restriction.
  name: Qovery Job Deployment Restriction API
  phrasing_intents:
  - id: getJobDeploymentRestrictions
    intent: Get a job's deployment restrictions
    question: What deployment restrictions apply to a job?
  - id: createJobDeploymentRestriction
    intent: Add a deployment restriction to a job
    question: How do I stop a job from rebuilding when a certain file changes?
  - id: editJobDeploymentRestriction
    intent: Edit a job's deployment restriction
    question: Can I change an existing deployment restriction on a job?
  - id: deleteJobDeploymentRestriction
    intent: Remove a job deployment restriction
    question: How do I lift a deployment restriction from a job?
  phrasing_ops: 4
  slug: qovery-job-deployment-restriction-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Job Environment Variable API from Qovery — 5 operation(s) for job environment variable.
  name: Qovery Job Environment Variable API
  phrasing_intents:
  - id: listJobEnvironmentVariable
    intent: List a job's environment variables
    question: What environment variables are set on my job?
  - id: createJobEnvironmentVariable
    intent: Add an environment variable to a job
    question: How do I add a new environment variable to a job?
  - id: importJobEnvironmentVariable
    intent: Import environment variables into a job
    question: How do I bulk import environment variables into a job?
  - id: deleteJobEnvironmentVariable
    intent: Delete an environment variable from a job
    question: How do I remove an environment variable from a job?
  - id: editJobEnvironmentVariable
    intent: Edit an environment variable on a job
    question: How do I change the value of an environment variable on a job?
  - id: createJobEnvironmentVariableOverride
    intent: Override an environment variable on a job
    question: How do I override a higher-scoped variable at the job level?
  - id: createJobEnvironmentVariableAlias
    intent: Alias an environment variable on a job
    question: How do I create an alias of a variable at the job level?
  phrasing_ops: 7
  slug: qovery-job-environment-variable-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Job Main Calls API from Qovery — 3 operation(s) for job main calls.
  name: Qovery Job Main Calls API
  phrasing_intents:
  - id: getJob
    intent: Get a job's details
    question: What CPU, memory and GPU does a job use?
  - id: editJob
    intent: Edit a job's settings
    question: How do I change the CPU and memory of a job?
  - id: deleteJob
    intent: Delete a job
    question: How do I delete a job?
  - id: getJobStatus
    intent: Get a job's status
    question: Is my job running, succeeded or failed?
  - id: listJobCommit
    intent: List a job's recent commits
    question: Which commits were made on the repository behind a job?
  phrasing_ops: 5
  slug: qovery-job-main-calls-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Job Secret API from Qovery — 4 operation(s) for job secret.
  name: Qovery Job Secret API
  phrasing_intents:
  - id: listJobSecrets
    intent: List a job's secrets
    question: What secrets are set on a job?
  - id: createJobSecret
    intent: Add a secret to a job
    question: How do I add a secret to a job?
  - id: deleteJobSecret
    intent: Delete a secret from a job
    question: How do I remove a secret from a job?
  - id: editJobSecret
    intent: Edit a secret on a job
    question: Can I change the value of a secret on a job?
  - id: createJobSecretOverride
    intent: Override a secret at the job level
    question: How do I override a secret on a job?
  - id: createJobSecretAlias
    intent: Alias a secret at the job level
    question: How do I give an existing secret a different key at the job level?
  phrasing_ops: 6
  slug: qovery-job-secret-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Jobs API from Qovery — 5 operation(s) for jobs.
  name: Qovery Jobs API
  phrasing_intents:
  - id: autoDeployJobEnvironments
    intent: Deploy a new image tag to environments
    question: How do I push a new image tag to every environment that has auto-deploy on?
  - id: getDefaultJobAdvancedSettings
    intent: Get default job settings
    question: What are the default values for job CPU, memory and restart limits?
  - id: listJobs
    intent: List jobs in an environment
    question: Which jobs are running in my environment?
  - id: createJob
    intent: Create a job in an environment
    question: How do I create a cron job that runs on a schedule?
  - id: getEnvironmentJobStatus
    intent: Get job statuses in an environment
    question: What is the status of every job in my environment?
  - id: cloneJob
    intent: Clone a job to another environment
    question: How do I duplicate a job into a different environment?
  phrasing_ops: 6
  slug: qovery-jobs-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Lifecycle Template Main Calls API from Qovery — 2 operation(s) for lifecycle template main calls.
  name: Qovery Lifecycle Template Main Calls API
  phrasing_intents:
  - id: listEnvironmentLifecycleTemplates
    intent: List lifecycle templates for an environment
    question: Which lifecycle templates are available for my environment?
  - id: getEnvironmentLifecycleTemplate
    intent: Get a lifecycle template on an environment
    question: What does a specific lifecycle template on my environment contain?
  phrasing_ops: 2
  slug: qovery-lifecycle-template-main-calls-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Members API from Qovery — 4 operation(s) for members.
  name: Qovery Members API
  phrasing_intents:
  - id: getOrganizationMembers
    intent: List members of an organization
    question: Who are the members of my Qovery organization?
  - id: editOrganizationMemberRole
    intent: Change a member's role
    question: How do I promote or demote a team member?
  - id: deleteMember
    intent: Remove a member from an organization
    question: How do I remove a user from my organization?
  - id: getOrganizationInvitedMembers
    intent: List pending invites to an organization
    question: Which invites are still pending in my organization?
  - id: postInviteMember
    intent: Invite someone to an organization
    question: How do I invite a teammate to my organization?
  - id: getMemberInvitation
    intent: Get an organization invite
    question: What are the details of a pending organization invite?
  - id: postAcceptInviteMember
    intent: Accept an organization invite
    question: How do I accept an invitation to join an organization?
  - id: deleteInviteMember
    intent: Revoke an organization invite
    question: How do I cancel an invite I sent someone?
  phrasing_ops: 9
  slug: qovery-members-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Organization Account Git Repositories API from Qovery — 7 operation(s) for organization account git repositories.
  name: Qovery Organization Account Git Repositories API
  phrasing_intents:
  - id: getOrganizationGitProviderAccount
    intent: Get the connected Git provider account
    question: Which Git provider account is connected to my organization?
  - id: getOrganizationGithubRepositories
    intent: List my GitHub repositories
    question: Which GitHub repositories does my connected GitHub account have?
  - id: getOrganizationGithubRepositoryBranches
    intent: List branches of a GitHub repo
    question: What branches exist in a particular GitHub repository?
  - id: getOrganizationGitlabRepositories
    intent: List my GitLab repositories
    question: Which GitLab repositories does my connected GitLab account have?
  - id: getOrganizationGitlabRepositoryBranches
    intent: List branches of a GitLab repo
    question: What branches exist in a particular GitLab repository?
  - id: getOrganizationBitbucketRepositories
    intent: List my Bitbucket repositories
    question: Which Bitbucket repositories does my connected Bitbucket account have?
  - id: getOrganizationBitbucketRepositoryBranches
    intent: List branches of a Bitbucket repo
    question: What branches exist in a particular Bitbucket repository?
  phrasing_ops: 7
  slug: qovery-organization-account-git-repositories-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Organization Annotations Group API from Qovery — 3 operation(s) for organization annotations group.
  name: Qovery Organization Annotations Group API
  phrasing_intents:
  - id: listOrganizationAnnotationsGroup
    intent: List annotation groups in an organization
    question: What annotation groups exist in my organization?
  - id: createOrganizationAnnotationsGroup
    intent: Create an organization annotation group
    question: How do I create a new annotation group for an organization?
  - id: getOrganizationAnnotationsGroup
    intent: Get an organization annotation group
    question: What annotations and scopes does a specific org group have?
  - id: editOrganizationAnnotationsGroup
    intent: Edit an organization annotation group
    question: Can I change the annotations or scopes of an existing org group?
  - id: deleteOrganizationAnnotationsGroup
    intent: Delete an organization annotation group
    question: How do I delete an annotation group from an organization?
  - id: getOrganizationAnnotationsGroupAssociatedItems
    intent: List items an org annotation group is associated with
    question: Which items are associated with a given organization annotation group?
  phrasing_ops: 6
  slug: qovery-organization-annotations-group-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Organization Api Token API from Qovery — 2 operation(s) for organization api token.
  name: Qovery Organization Api Token API
  phrasing_intents:
  - id: listOrganizationApiTokens
    intent: List organization API tokens
    question: Which API tokens exist in my organization?
  - id: createOrganizationApiToken
    intent: Create an organization API token
    question: How do I generate an API token for my organization?
  - id: deleteOrganizationApiToken
    intent: Delete an organization API token
    question: Can I revoke an organization API token?
  phrasing_ops: 3
  slug: qovery-organization-api-token-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Organization Cluster Lock API from Qovery — 1 operation(s) for organization cluster lock.
  name: Qovery Organization Cluster Lock API
  phrasing_intents:
  - id: list-cluster-lock
    intent: List locked clusters in an organization
    question: Which clusters in my organization are currently locked?
  phrasing_ops: 1
  slug: qovery-organization-cluster-lock-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Organization Custom Role API from Qovery — 2 operation(s) for organization custom role.
  name: Qovery Organization Custom Role API
  phrasing_intents:
  - id: listOrganizationCustomRoles
    intent: List custom roles in an organization
    question: What custom roles have been defined in my organization?
  - id: createOrganizationCustomRole
    intent: Create a custom role in an organization
    question: How do I define a new custom role for my organization?
  - id: getOrganizationCustomRole
    intent: Get an organization custom role
    question: What permissions does a specific custom role grant?
  - id: editOrganizationCustomRole
    intent: Edit an organization custom role
    question: Can I change the permissions of a custom role I already created?
  - id: deleteOrganizationCustomRole
    intent: Delete an organization custom role
    question: How do I remove a custom role from my organization?
  phrasing_ops: 5
  slug: qovery-organization-custom-role-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Organization Enterprise Connection API from Qovery — 2 operation(s) for organization enterprise connection.
  name: Qovery Organization Enterprise Connection API
  phrasing_intents:
  - id: listOrganizationEnterpriseConnections
    intent: List an organization's enterprise connections
    question: Which enterprise connections are configured for my organization?
  - id: getOrganizationEnterpriseConnection
    intent: Get an enterprise connection
    question: What role and group mappings does one enterprise connection use?
  - id: updateOrganizationEnterpriseConnection
    intent: Update an enterprise connection
    question: How do I change the default role on an existing enterprise connection?
  phrasing_ops: 3
  slug: qovery-organization-enterprise-connection-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Organization Event API from Qovery — 2 operation(s) for organization event.
  name: Qovery Organization Event API
  phrasing_intents:
  - id: getOrganizationEvents
    intent: List events in an organization
    question: What has happened in my organization recently?
  - id: getOrganizationEventTargets
    intent: List event targets in an organization
    question: Which resources can I filter organization events by?
  phrasing_ops: 2
  slug: qovery-organization-event-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Organization Labels Group API from Qovery — 3 operation(s) for organization labels group.
  name: Qovery Organization Labels Group API
  phrasing_intents:
  - id: listOrganizationLabelsGroup
    intent: List label groups in an organization
    question: Which label groups exist in my organization?
  - id: createOrganizationLabelsGroup
    intent: Create a label group in an organization
    question: How do I group labels together in an organization?
  - id: getOrganizationLabelssGroup
    intent: Get an organization label group
    question: What labels are in a particular group?
  - id: editOrganizationLabelsGroup
    intent: Edit an organization label group
    question: How do I rename a labels group or change its labels?
  - id: deleteOrganizationLabelsGroup
    intent: Delete an organization label group
    question: How do I remove a labels group from an organization?
  - id: getOrganizationLabelsGroupAssociatedItems
    intent: List items associated with a label group
    question: Which items belong to a labels group?
  phrasing_ops: 6
  slug: qovery-organization-labels-group-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Organization Main Calls API from Qovery — 13 operation(s) for organization main calls.
  name: Qovery Organization Main Calls API
  phrasing_intents:
  - id: listOrganization
    intent: List my organizations
    question: Which organizations do I belong to?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization?
  - id: getOrganization
    intent: Get an organization
    question: What are the details of one organization?
  - id: editOrganization
    intent: Edit an organization
    question: How do I rename an organization?
  - id: deleteOrganization
    intent: Delete an organization
    question: How do I delete an organization?
  - id: listOrganizationAvailableRoles
    intent: List roles available to an organization
    question: Which roles can I assign to members of an organization?
  - id: listOrganizationGitTokens
    intent: List an organization's Git tokens
    question: What Git tokens does my organization have?
  - id: createGitToken
    intent: Create a Git token for an organization
    question: How do I add a Git provider token to an organization?
  phrasing_ops: 19
  slug: qovery-organization-main-calls-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Organization Webhook API from Qovery — 3 operation(s) for organization webhook.
  name: Qovery Organization Webhook API
  phrasing_intents:
  - id: listOrganizationWebHooks
    intent: List an organization's webhooks
    question: Which webhooks are set up for my organization?
  - id: createOrganizationWebhook
    intent: Create an organization webhook
    question: How do I get notified on my Slack channel when a deployment fails?
  - id: listWebhookEvent
    intent: List events sent to a webhook
    question: Did my webhook actually receive the events I sent it?
  - id: getOrganizationWebhook
    intent: Get an organization webhook
    question: What URL and events does a specific webhook use?
  - id: editOrganizationWebhook
    intent: Edit an organization webhook
    question: How do I change the URL a webhook posts to?
  - id: deleteOrganizationWebhook
    intent: Delete an organization webhook
    question: How do I stop a webhook from firing altogether?
  phrasing_ops: 6
  slug: qovery-organization-webhook-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Project Deployment Rule API from Qovery — 3 operation(s) for project deployment rule.
  name: Qovery Project Deployment Rule API
  phrasing_intents:
  - id: listProjectDeploymentRules
    intent: List a project's deployment rules
    question: Which deployment rules are set on my project?
  - id: createDeploymentRule
    intent: Create a deployment rule
    question: How do I auto-stop environments in a cluster every night?
  - id: getProjectDeploymentRule
    intent: Get a project deployment rule
    question: What start and stop times does one deployment rule use?
  - id: editProjectDeployemtnRule
    intent: Edit a project deployment rule
    question: How do I change the weekdays a deployment rule runs on?
  - id: deleteProjectDeploymentRule
    intent: Delete a project deployment rule
    question: How do I remove a deployment rule from a project?
  - id: updateDeploymentRulesPriorityOrder
    intent: Reorder a project's deployment rules
    question: How do I make one deployment rule run before another?
  phrasing_ops: 6
  slug: qovery-project-deployment-rule-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Project Environment Variable API from Qovery — 4 operation(s) for project environment variable.
  name: Qovery Project Environment Variable API
  phrasing_intents:
  - id: createProjectEnvironmentVariable
    intent: Add an environment variable to a project
    question: How do I add a new environment variable to my project?
  - id: listProjectEnvironmentVariable
    intent: List a project's environment variables
    question: Which environment variables are set on my project?
  - id: deleteProjectEnvironmentVariable
    intent: Delete a project environment variable
    question: How do I remove an environment variable from my project?
  - id: editProjectEnvironmentVariable
    intent: Edit a project environment variable
    question: How do I change an existing environment variable on my project?
  - id: createProjectEnvironmentVariableOverride
    intent: Override an environment variable at the project level
    question: How do I override a higher-scope variable at the project level?
  - id: createProjectEnvironmentVariableAlias
    intent: Alias an environment variable at the project level
    question: How do I create an alias for a higher-scope variable at the project level?
  phrasing_ops: 6
  slug: qovery-project-environment-variable-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Project Main Calls API from Qovery — 1 operation(s) for project main calls.
  name: Qovery Project Main Calls API
  phrasing_intents:
  - id: getProject
    intent: Get a project
    question: How do I look up a Qovery project by ID?
  - id: editProject
    intent: Rename or update a project
    question: How do I rename a project?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project?
  phrasing_ops: 3
  slug: qovery-project-main-calls-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Project Secret API from Qovery — 4 operation(s) for project secret.
  name: Qovery Project Secret API
  phrasing_intents:
  - id: listProjectSecrets
    intent: List a project's secrets
    question: Which secrets are set on my project?
  - id: createProjectSecret
    intent: Add a secret to a project
    question: How do I add a new secret to my project?
  - id: deleteProjectSecret
    intent: Delete a project secret
    question: How do I remove a secret from my project?
  - id: editProjectSecret
    intent: Edit a project secret
    question: Can I change the value of an existing project secret?
  - id: createProjectSecretOverride
    intent: Override a secret at the project level
    question: How do I override a secret that comes from a higher scope?
  - id: createProjectSecretAlias
    intent: Alias a secret at the project level
    question: How do I give an existing secret a different key at the project level?
  phrasing_ops: 6
  slug: qovery-project-secret-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Projects API from Qovery — 2 operation(s) for projects.
  name: Qovery Projects API
  phrasing_intents:
  - id: listProject
    intent: List projects in an organization
    question: Which projects exist in my Qovery organization?
  - id: createProject
    intent: Create a project
    question: How do I create a new project in my organization?
  - id: getOrganizationProjectStats
    intent: Count services and environments per project
    question: How many services and environments does each project in my organization have?
  phrasing_ops: 3
  slug: qovery-projects-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Referral & Rewards API from Qovery — 2 operation(s) for referral & rewards.
  name: Qovery Referral & Rewards API
  phrasing_intents:
  - id: getAccountReferral
    intent: Get my referral information
    question: How many referrals have I sent out?
  - id: postAccountRewardClaim
    intent: Claim a referral reward
    question: How do I claim the reward for a referral I sent?
  phrasing_ops: 2
  slug: qovery-referral-rewards-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Service Main Calls API from Qovery — 2 operation(s) for service main calls.
  name: Qovery Service Main Calls API
  phrasing_intents:
  - id: getServiceGitWebhookStatus
    intent: Check a service's Git webhook status
    question: Is the Git webhook correctly configured on my GitHub or GitLab repo?
  - id: syncServiceGitWebhook
    intent: Synchronize a service's Git webhook
    question: How do I fix a misconfigured Git webhook on my service?
  phrasing_ops: 2
  slug: qovery-service-main-calls-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The service_status API from Qovery — 1 operation(s) for service_status.
  name: Qovery Service Status API
  phrasing_intents:
  - id: getIngressDeploymentStatus
    intent: Check ingress deployment status of a service
    question: Has my ingress been deployed for a service?
  phrasing_ops: 1
  slug: qovery-service-status-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Terraform Actions API from Qovery — 3 operation(s) for terraform actions.
  name: Qovery Terraform Actions API
  phrasing_intents:
  - id: redeployTerraform
    intent: Redeploy a Terraform environment
    question: How do I trigger a redeploy of my Terraform environment?
  - id: deployTerraform
    intent: Deploy a Terraform stack
    question: How do I deploy a Terraform stack to production?
  - id: uninstallTerraform
    intent: Uninstall a Terraform stack
    question: How do I tear down the resources of a Terraform stack but keep the configuration?
  phrasing_ops: 3
  slug: qovery-terraform-actions-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Terraform Configuration API from Qovery — 1 operation(s) for terraform configuration.
  name: Qovery Terraform Configuration API
  phrasing_intents:
  - id: getTerraformAdvancedSettings
    intent: Get a Terraform stack's advanced settings
    question: What CPU, RAM and timeout limits are set on my Terraform stack?
  - id: editTerraformAdvancedSettings
    intent: Edit a Terraform stack's advanced settings
    question: How do I raise the maximum build timeout on a Terraform stack?
  phrasing_ops: 2
  slug: qovery-terraform-configuration-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Terraform Deployment History API from Qovery — 1 operation(s) for terraform deployment history.
  name: Qovery Terraform Deployment History API
  phrasing_intents:
  - id: listTerraformDeploymentHistoryV2
    intent: List recent Terraform deployments
    question: What were the last few Terraform deployments on my stack?
  phrasing_ops: 1
  slug: qovery-terraform-deployment-history-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Terraform Deployment Restriction API from Qovery — 2 operation(s) for terraform deployment restriction.
  name: Qovery Terraform Deployment Restriction API
  phrasing_intents:
  - id: getTerraformDeploymentRestrictions
    intent: Get a Terraform deployment restriction
    question: Which files or directories trigger a rebuild of my Terraform app?
  - id: createTerraformDeploymentRestriction
    intent: Add a Terraform deployment restriction
    question: How do I stop my Terraform app from rebuilding when certain files change?
  - id: editTerraformDeploymentRestriction
    intent: Change a Terraform deployment restriction
    question: Can I change the value of an existing Terraform deployment restriction?
  - id: deleteTerraformDeploymentRestriction
    intent: Remove a Terraform deployment restriction
    question: How do I remove a file restriction from a Terraform deployment?
  phrasing_ops: 4
  slug: qovery-terraform-deployment-restriction-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Terraform Main Calls API from Qovery — 3 operation(s) for terraform main calls.
  name: Qovery Terraform Main Calls API
  phrasing_intents:
  - id: getTerraform
    intent: Get a Terraform service
    question: How do I see the configuration of a Terraform service?
  - id: editTerraform
    intent: Edit a Terraform service configuration
    question: How do I update the files, variables and backend of an existing Terraform configuration?
  - id: deleteTerraform
    intent: Delete a Terraform service
    question: How do I delete a Terraform service?
  - id: listTerraformVersions
    intent: List available Terraform versions
    question: Which Terraform versions can I use for a Terraform service?
  - id: listTerraformCommit
    intent: List recent commits to a Terraform service
    question: What changes have been committed to my Terraform service?
  phrasing_ops: 5
  slug: qovery-terraform-main-calls-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Terraform Resources API from Qovery — 1 operation(s) for terraform resources.
  name: Qovery Terraform Resources API
  phrasing_intents:
  - id: getTerraformResources
    intent: List resources from the latest Terraform run
    question: What resources were created in my latest Terraform deployment?
  phrasing_ops: 1
  slug: qovery-terraform-resources-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Terraforms API from Qovery — 3 operation(s) for terraforms.
  name: Qovery Terraforms API
  phrasing_intents:
  - id: listTerraforms
    intent: List Terraform configurations in an environment
    question: Which Terraform configurations exist in my environment?
  - id: createTerraform
    intent: Create a Terraform environment for an app
    question: How do I set up a Terraform environment to deploy my app?
  - id: getDefaultTerraformAdvancedSettings
    intent: Get default Terraform advanced settings
    question: What are the default advanced settings for Terraform configurations?
  - id: cloneTerraform
    intent: Clone a Terraform configuration
    question: Can I copy an existing Terraform configuration into another environment?
  phrasing_ops: 4
  slug: qovery-terraforms-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The User Sign Up API from Qovery — 1 operation(s) for user sign up.
  name: Qovery User Sign Up API
  phrasing_intents:
  - id: getUserSignUp
    intent: Get a user's sign-up information
    question: What sign-up details were submitted for a user?
  - id: createUserSignUp
    intent: Submit a user sign-up request
    question: How do I submit a new user's sign-up request?
  phrasing_ops: 2
  slug: qovery-user-sign-up-api
- baseURL: https://api.qovery.com
  baseurl_source: declared
  description: The Variable Main Calls API from Qovery — 5 operation(s) for variable main calls.
  name: Qovery Variable Main Calls API
  phrasing_intents:
  - id: listVariables
    intent: List environment variables
    question: Which environment variables are defined for a project, environment or service?
  - id: createVariable
    intent: Create an environment variable
    question: How do I add a new environment variable to a service?
  - id: createVariableAlias
    intent: Create an alias for an existing variable
    question: Can I reuse an existing variable's value as a new variable at a lower scope?
  - id: createVariableOverride
    intent: Override a variable at a lower scope
    question: Can I override a variable's value at a service level?
  - id: deleteVariable
    intent: Delete an environment variable
    question: Can I delete a variable and its aliases and overrides?
  - id: editVariable
    intent: Edit an environment variable
    question: Can I change the value of an existing variable?
  - id: importEnvironmentVariables
    intent: Import environment variables into a service
    question: How do I import environment variables from a file into a service?
  phrasing_ops: 7
  slug: qovery-variable-main-calls-api
artifact_total: 206
collections:
- collection_type: open
  name: Qovery Account Info API
  slug: open-qovery-account-info-api
- collection_type: open
  name: Qovery Account Info Alert Receivers API
  slug: open-qovery-alert-receivers-api
- collection_type: open
  name: Qovery Account Info Alert Rules API
  slug: open-qovery-alert-rules-api
- collection_type: open
  name: Qovery Account Info Application Actions API
  slug: open-qovery-application-actions-api
- collection_type: open
  name: Qovery Account Info Application Configuration API
  slug: open-qovery-application-configuration-api
- collection_type: open
  name: Qovery Account Info Application Custom Domain API
  slug: open-qovery-application-custom-domain-api
- collection_type: open
  name: Qovery Account Info Application Deployment History API
  slug: open-qovery-application-deployment-history-api
- collection_type: open
  name: Qovery Account Info Application Deployment Restriction API
  slug: open-qovery-application-deployment-restriction-api
- collection_type: open
  name: Qovery Account Info Application Environment Variable API
  slug: open-qovery-application-environment-variable-api
- collection_type: open
  name: Qovery Account Info Application Logs API
  slug: open-qovery-application-logs-api
- collection_type: open
  name: Qovery Account Info Application Main Calls API
  slug: open-qovery-application-main-calls-api
- collection_type: open
  name: Qovery Account Info Application Secret API
  slug: open-qovery-application-secret-api
- collection_type: open
  name: Qovery Account Info Applications API
  slug: open-qovery-applications-api
- collection_type: open
  name: Qovery Account Info ArgoCD API
  slug: open-qovery-argocd-api
- collection_type: open
  name: Qovery Account Info Backups API
  slug: open-qovery-backups-api
- collection_type: open
  name: Qovery Account Info Billing API
  slug: open-qovery-billing-api
- collection_type: open
  name: Qovery Account Info Cloud Provider API
  slug: open-qovery-cloud-provider-api
- collection_type: open
  name: Qovery Account Info Cloud Provider Credentials API
  slug: open-qovery-cloud-provider-credentials-api
- collection_type: open
  name: Qovery Account Info Cluster API
  slug: open-qovery-cluster-api
- collection_type: open
  name: Qovery Account Info Clusters API
  slug: open-qovery-clusters-api
- collection_type: open
  name: Qovery Account Info Container Actions API
  slug: open-qovery-container-actions-api
- collection_type: open
  name: Qovery Account Info Container Configuration API
  slug: open-qovery-container-configuration-api
- collection_type: open
  name: Qovery Account Info Container Custom Domain API
  slug: open-qovery-container-custom-domain-api
- collection_type: open
  name: Qovery Account Info Container Deployment History API
  slug: open-qovery-container-deployment-history-api
- collection_type: open
  name: Qovery Account Info Container Environment Variable API
  slug: open-qovery-container-environment-variable-api
- collection_type: open
  name: Qovery Account Info Container Logs API
  slug: open-qovery-container-logs-api
- collection_type: open
  name: Qovery Account Info Container Main Calls API
  slug: open-qovery-container-main-calls-api
- collection_type: open
  name: Qovery Account Info Container Registries API
  slug: open-qovery-container-registries-api
- collection_type: open
  name: Qovery Account Info Container Secret API
  slug: open-qovery-container-secret-api
- collection_type: open
  name: Qovery Account Info Containers API
  slug: open-qovery-containers-api
- collection_type: open
  name: Qovery Account Info Database Actions API
  slug: open-qovery-database-actions-api
- collection_type: open
  name: Qovery Account Info Database Application API
  slug: open-qovery-database-application-api
- collection_type: open
  name: Qovery Account Info Database Deployment History API
  slug: open-qovery-database-deployment-history-api
- collection_type: open
  name: Qovery Account Info Database Main Calls API
  slug: open-qovery-database-main-calls-api
- collection_type: open
  name: Qovery Account Info Databases API
  slug: open-qovery-databases-api
- collection_type: open
  name: Qovery Account Info Deployment Queue Actions API
  slug: open-qovery-deployment-queue-actions-api
- collection_type: open
  name: Qovery Account Info Deployment Stage Main Calls API
  slug: open-qovery-deployment-stage-main-calls-api
- collection_type: open
  name: Qovery Account Info Environment Actions API
  slug: open-qovery-environment-actions-api
- collection_type: open
  name: Qovery Account Info Environment API
  slug: open-qovery-environment-api
- collection_type: open
  name: Qovery Account Info Environment Deployment History API
  slug: open-qovery-environment-deployment-history-api
- collection_type: open
  name: Qovery Account Info Environment Deployment Rule API
  slug: open-qovery-environment-deployment-rule-api
- collection_type: open
  name: Qovery Account Info Environment Export API
  slug: open-qovery-environment-export-api
- collection_type: open
  name: Qovery Account Info Environment Logs API
  slug: open-qovery-environment-logs-api
- collection_type: open
  name: Qovery Account Info Environment Main Calls API
  slug: open-qovery-environment-main-calls-api
- collection_type: open
  name: Qovery Account Info Environment Secret API
  slug: open-qovery-environment-secret-api
- collection_type: open
  name: Qovery Account Info Environment Variable API
  slug: open-qovery-environment-variable-api
- collection_type: open
  name: Qovery Account Info Environments API
  slug: open-qovery-environments-api
- collection_type: open
  name: Qovery Account Info Git repositories API
  slug: open-qovery-git-repositories-api
- collection_type: open
  name: Qovery Account Info Github App API
  slug: open-qovery-github-app-api
- collection_type: open
  name: Qovery Account Info Helm Actions API
  slug: open-qovery-helm-actions-api
- collection_type: open
  name: Qovery Account Info Helm Configuration API
  slug: open-qovery-helm-configuration-api
- collection_type: open
  name: Qovery Account Info Helm Custom Domain API
  slug: open-qovery-helm-custom-domain-api
- collection_type: open
  name: Qovery Account Info Helm Deployment History API
  slug: open-qovery-helm-deployment-history-api
- collection_type: open
  name: Qovery Account Info Helm Deployment Restriction API
  slug: open-qovery-helm-deployment-restriction-api
- collection_type: open
  name: Qovery Account Info Helm Main Calls API
  slug: open-qovery-helm-main-calls-api
- collection_type: open
  name: Qovery Account Info Helm Repositories API
  slug: open-qovery-helm-repositories-api
- collection_type: open
  name: Qovery Account Info Helms API
  slug: open-qovery-helms-api
- collection_type: open
  name: Qovery Account Info Job Actions API
  slug: open-qovery-job-actions-api
- collection_type: open
  name: Qovery Account Info Job Configuration API
  slug: open-qovery-job-configuration-api
- collection_type: open
  name: Qovery Account Info Job Deployment History API
  slug: open-qovery-job-deployment-history-api
- collection_type: open
  name: Qovery Account Info Job Deployment Restriction API
  slug: open-qovery-job-deployment-restriction-api
- collection_type: open
  name: Qovery Account Info Job Environment Variable API
  slug: open-qovery-job-environment-variable-api
- collection_type: open
  name: Qovery Account Info Job Main Calls API
  slug: open-qovery-job-main-calls-api
- collection_type: open
  name: Qovery Account Info Job Secret API
  slug: open-qovery-job-secret-api
- collection_type: open
  name: Qovery Account Info Jobs API
  slug: open-qovery-jobs-api
- collection_type: open
  name: Qovery Account Info Lifecycle Template Main Calls API
  slug: open-qovery-lifecycle-template-main-calls-api
- collection_type: open
  name: Qovery Account Info Members API
  slug: open-qovery-members-api
- collection_type: open
  name: Qovery Account Info Organization Account Git Repositories API
  slug: open-qovery-organization-account-git-repositories-api
- collection_type: open
  name: Qovery Account Info Organization Annotations Group API
  slug: open-qovery-organization-annotations-group-api
- collection_type: open
  name: Qovery Account Info Organization Api Token API
  slug: open-qovery-organization-api-token-api
- collection_type: open
  name: Qovery Account Info Organization Cluster Lock API
  slug: open-qovery-organization-cluster-lock-api
- collection_type: open
  name: Qovery Account Info Organization Custom Role API
  slug: open-qovery-organization-custom-role-api
- collection_type: open
  name: Qovery Account Info Organization Enterprise Connection API
  slug: open-qovery-organization-enterprise-connection-api
- collection_type: open
  name: Qovery Account Info Organization Event API
  slug: open-qovery-organization-event-api
- collection_type: open
  name: Qovery Account Info Organization Labels Group API
  slug: open-qovery-organization-labels-group-api
- collection_type: open
  name: Qovery Account Info Organization Main Calls API
  slug: open-qovery-organization-main-calls-api
- collection_type: open
  name: Qovery Account Info Organization Webhook API
  slug: open-qovery-organization-webhook-api
- collection_type: open
  name: Qovery Account Info Project Deployment Rule API
  slug: open-qovery-project-deployment-rule-api
- collection_type: open
  name: Qovery Account Info Project Environment Variable API
  slug: open-qovery-project-environment-variable-api
- collection_type: open
  name: Qovery Account Info Project Main Calls API
  slug: open-qovery-project-main-calls-api
- collection_type: open
  name: Qovery Account Info Project Secret API
  slug: open-qovery-project-secret-api
- collection_type: open
  name: Qovery Account Info Projects API
  slug: open-qovery-projects-api
- collection_type: open
  name: Qovery Account Info Referral & Rewards API
  slug: open-qovery-referral-rewards-api
- collection_type: open
  name: Qovery Account Info Service Main Calls API
  slug: open-qovery-service-main-calls-api
- collection_type: open
  name: Qovery Account Info service_status API
  slug: open-qovery-service-status-api
- collection_type: open
  name: Qovery Account Info Terraform Actions API
  slug: open-qovery-terraform-actions-api
- collection_type: open
  name: Qovery Account Info Terraform Configuration API
  slug: open-qovery-terraform-configuration-api
- collection_type: open
  name: Qovery Account Info Terraform Deployment History API
  slug: open-qovery-terraform-deployment-history-api
- collection_type: open
  name: Qovery Account Info Terraform Deployment Restriction API
  slug: open-qovery-terraform-deployment-restriction-api
- collection_type: open
  name: Qovery Account Info Terraform Main Calls API
  slug: open-qovery-terraform-main-calls-api
- collection_type: open
  name: Qovery Account Info Terraform Resources API
  slug: open-qovery-terraform-resources-api
- collection_type: open
  name: Qovery Account Info Terraforms API
  slug: open-qovery-terraforms-api
- collection_type: open
  name: Qovery Account Info User Sign Up API
  slug: open-qovery-user-sign-up-api
- collection_type: open
  name: Qovery Account Info Variable Main Calls API
  slug: open-qovery-variable-main-calls-api
common:
- group: commercial
  href: https://artifacts.apis.io/qovery/plans/qovery-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qovery-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qovery/rate-limits/qovery-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qovery-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qovery/finops/qovery-finops.yml
  title: ''
  type: FinOps
  url: finops/qovery-finops.yml
- group: other
  href: https://artifacts.apis.io/qovery/capabilities/qovery-capability-edges.yml
  title: Qovery Business Capability Map
  type: CapabilityMap
  url: capabilities/qovery-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/qovery/agentic-access/qovery-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qovery-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/qovery/security/qovery-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qovery-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/qovery/security/qovery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qovery-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/qovery/authentication/qovery-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qovery-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qovery
- group: company
  title: ''
  type: Website
  url: https://www.qovery.com
- group: docs
  title: ''
  type: Documentation
  url: https://hub.qovery.com
- group: start
  title: Qovery API Reference
  type: Portal
  url: https://api-doc.qovery.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Qovery
- group: build
  title: ''
  type: Integrations
  url: https://www.qovery.com/partners
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qovery.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.qovery.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://hub.qovery.com/changelog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qovery.com
- group: operate
  title: ''
  type: Support
  url: https://hub.qovery.com/docs/support/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/Qovery/qovery-skills
- group: docs
  title: Qovery OpenAPI Spec
  type: OpenAPI
  url: https://github.com/Qovery/qovery-openapi-spec
- group: build
  title: Qovery CLI
  type: CLI
  url: https://github.com/Qovery/qovery-cli
- group: build
  title: Terraform Provider
  type: SDKs
  url: https://github.com/Qovery/terraform-provider-qovery
- group: build
  title: Go SDK
  type: SDKs
  url: https://github.com/Qovery/qovery-client-go
- group: build
  title: Rust SDK
  type: SDKs
  url: https://github.com/Qovery/qovery-client-rust
- group: build
  title: TypeScript SDK
  type: SDKs
  url: https://github.com/Qovery/qovery-client-typescript-axios
- group: build
  title: Engine
  type: SourceCode
  url: https://github.com/Qovery/engine
- group: build
  title: Web Console
  type: SourceCode
  url: https://github.com/Qovery/console
- group: build
  title: Helm Chart
  type: SourceCode
  url: https://github.com/Qovery/qovery-chart
- group: build
  title: Migration AI Agent
  type: SourceCode
  url: https://github.com/Qovery/qovery-migration-ai-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/qovery/remote-dev-env-template
created: '2026-03-27'
description: Qovery is an internal developer platform that simplifies cloud deployment and infrastructure management, enabling developers to self-serve environments on AWS, GCP, and Azure.
finops:
- has_sources: true
  method: derived
  name: Qovery Finops
  primary_unit: 20 users
  service_category: ''
  slug: qovery-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qovery.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.qovery.com over HTTP.
  name: Qovery MCP Server
  slug: qovery
modified: '2026-05-25'
name: Qovery
nav: Providers
network: true
overview: 'Qovery publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 94 APIs, including Account Info API, Alert Receivers API, Alert Rules API, and 91 more. Tagged areas include Cloud Deployment, Developer Experience, and Internal Developer Platform.


  The Qovery catalog on APIs.io includes 1 Spectral governance ruleset.


  Qovery''s developer surface includes authentication, documentation, developer portal, pricing, engineering blog, changelog, support, and 24 more developer resources.'
plans:
- name: Qovery Plans Pricing
  plan_count: 4
  slug: qovery-plans-pricing
- name: Qovery Price Estimates
  plan_count: 0
  slug: qovery-price-estimates
random_paper: 38
rate_limits:
- limit_count: 1
  name: Qovery Rate Limits
  slug: qovery-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Qovery API Rules
  rule_count: 55
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 14
  slug: qovery-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 44.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.98
  coverage:
    artifact_dirs: 27
    catalog_earned: 54.5
    catalog_earned_first_party: 20.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 13.6
    contract_quality: 58.6
    developer_ergonomics: 43.5
    discoverability: 58.3
    operational_transparency: 35.7
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 94
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/qovery/qovery-2026-06-20T192353.png
security:
- kind: authentication
  name: Qovery Authentication
  slug: qovery-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Qovery Domain Security
  slug: qovery-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Qovery Trust Center
  slug: qovery-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 8
skills:
- name: qovery-deploy
  slug: qovery-deploy
- name: qovery-onboard
  slug: qovery-onboard
- name: qovery-optimize
  slug: qovery-optimize
- name: qovery-preview
  slug: qovery-preview
- name: qovery-speedup
  slug: qovery-speedup
- name: qovery-terraform
  slug: qovery-terraform
- name: qovery-troubleshoot
  slug: qovery-troubleshoot
- name: qovery
  slug: qovery
slug: qovery
tags:
- Cloud Deployment
- Developer Experience
- Internal Developer Platform
website: https://www.qovery.com
---
