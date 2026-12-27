---
access_model:
  confidence: high
  label: Paid with a 14-day free trial
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The application-controller API from Facets — 6 operation(s) for application-controller.
  name: Facets Application Controller API
  phrasing_intents:
  - id: createUserCC
    intent: Create a CC user
    question: How do I create a user for the cluster controller?
  - id: login_5
    intent: Log out with the v5 login
    question: How do I log out using the v5 login endpoint?
  - id: login
    intent: Log in with the legacy login
    question: What does the older login endpoint return for a successful login?
  - id: login_1
    intent: Ping the login endpoint with v1
    question: Is there a v1 login endpoint I can ping to check connectivity?
  - id: login_6
    intent: Check login options with v6
    question: What HTTP methods does the v6 login endpoint accept?
  - id: login_4
    intent: Update the login session with v4
    question: Can I refresh my session using the v4 login endpoint?
  - id: login_2
    intent: Log in with the v2 login
    question: Can I log in with the v2 login to get a short-lived token?
  - id: login_3
    intent: Log in with the v3 login
    question: Is there a v3 login endpoint that returns a token?
  phrasing_ops: 13
  slug: facets-application-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: V2 APIs for blueprint designer write operations
  name: Facets Blueprint Designer V2 API
  phrasing_intents:
  - id: syncSpecifiedBlueprintsWithTemplates_1
    intent: Sync blueprints with a template
    question: How do I bring existing blueprints up to date with a template's resources?
  - id: deleteResources_1
    intent: Delete resources from a blueprint
    question: How do I remove resources from a blueprint?
  - id: createResources_1
    intent: Create resources in a blueprint
    question: How do I add new resources to a blueprint?
  - id: updateResources_1
    intent: Update resources in a blueprint
    question: How do I change the content of resources in a blueprint?
  - id: bulkInheritFromBase
    intent: Set inherit-from-base on many resources
    question: How do I make many resources inherit from the base blueprint at once?
  - id: renameResource_1
    intent: Rename a resource and update references
    question: How do I rename a resource and have all references updated?
  - id: bulkToggleResources
    intent: Enable or disable many resources
    question: How do I disable several resources in a blueprint at once?
  - id: applyTemplate_1
    intent: Apply a template to a blueprint
    question: How do I apply a template to a blueprint?
  phrasing_ops: 11
  slug: facets-blueprint-designer-v2-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The Blueprint Diff API from Facets — 1 operation(s) for blueprint diff.
  name: Facets Blueprint Diff API
  phrasing_intents:
  - id: getBlueprintContent
    intent: Get a blueprint file at a commit
    question: How do I read the content of a blueprint file at a specific commit?
  phrasing_ops: 1
  slug: facets-blueprint-diff-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: Manage a blueprint hook (e.g. the pre-release approval hook)
  name: Facets Blueprint Hook API
  phrasing_intents:
  - id: deleteHook
    intent: Remove a blueprint hook
    question: How do I delete a hook script from a blueprint?
  - id: getHook
    intent: Get a blueprint hook script
    question: What script is installed for a blueprint hook?
  - id: setHook
    intent: Install or replace a blueprint hook
    question: How do I add a custom script to a blueprint hook?
  phrasing_ops: 3
  slug: facets-blueprint-hook-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: Native Facets blueprint pull-request (branch) lifecycle APIs
  name: Facets Blueprint Pull Requests API
  phrasing_intents:
  - id: listPullRequests
    intent: List a blueprint's pull requests
    question: Which pull requests exist for a blueprint?
  - id: createPullRequest
    intent: Open a pull request for a blueprint
    question: How do I open a PR to promote staged changes into a blueprint?
  - id: getPullRequest
    intent: Get a blueprint's pull request
    question: Is there an open PR for my source branch on a blueprint?
  - id: closePullRequest
    intent: Close a blueprint pull request
    question: How do I close a PR on a blueprint without merging it?
  - id: mergePullRequest
    intent: Merge a blueprint pull request
    question: How do I merge a PR into a blueprint's default branch?
  phrasing_ops: 5
  slug: facets-blueprint-pull-requests-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The Intent Management API from Facets — 2 operation(s) for intent management.
  name: Facets Intent Management API
  phrasing_intents:
  - id: getAllIntents
    intent: List all intents
    question: Which intents are defined in my control plane?
  - id: createOrUpdateIntent
    intent: Create or update an intent
    question: How do I add a new intent to the control plane?
  - id: deleteIntent
    intent: Delete an intent
    question: How do I remove an intent I no longer need?
  phrasing_ops: 3
  slug: facets-intent-management-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: APIs for managing labels
  name: Facets Label Management API
  phrasing_intents:
  - id: getAllLabels
    intent: List labels in a scope
    question: Which labels exist in the RELEASE scope?
  - id: createLabel
    intent: Create a label
    question: How do I create a new label with a color code?
  - id: deleteLabel
    intent: Delete a label
    question: How do I delete a label?
  - id: getLabelById
    intent: Get a label by ID
    question: What color and scope does a given label have?
  - id: updateLabel
    intent: Rename or recolor a label
    question: Can I change the color of an existing label?
  phrasing_ops: 5
  slug: facets-label-management-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The Module Management API from Facets — 14 operation(s) for module management.
  name: Facets Module Management API
  phrasing_intents:
  - id: getAllModules
    intent: List modules with downloadable content
    question: Which modules have downloadable content?
  - id: getAll_2
    intent: List all modules with optional details
    question: Can I include the facets.yaml file when listing all modules?
  - id: bootstrapModules
    intent: Bootstrap modules for initialization
    question: How do I initialize the module system for a new environment?
  - id: markAsPublished
    intent: Mark a module version as published
    question: How do I publish a specific version of a module?
  - id: getAllModulesLite
    intent: List module IDs for a cloud
    question: Can I get just the module IDs for a given cloud?
  - id: getGroupedModulesForStack
    intent: List modules grouped for a stack
    question: What modules belong to a particular stack?
  - id: getModuleForIFVAndStack
    intent: Get a module by intent, flavor and version
    question: How do I fetch a module by its intent, flavor and version?
  - id: uploadModule
    intent: Upload a module file
    question: How do I upload a module file to the control plane?
  phrasing_ops: 15
  slug: facets-module-management-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The Modules Repo API from Facets — 6 operation(s) for modules repo.
  name: Facets Modules Repo API
  phrasing_intents:
  - id: unregister
    intent: Unregister the modules repo
    question: How do I unregister the modules repo without touching the git repo?
  - id: get
    intent: Get the modules repo
    question: Which git repo is my organization's modules repo registered as?
  - id: patch
    intent: Update the modules repo settings
    question: Can I change the enforcement mode or default branch of the modules repo?
  - id: register
    intent: Register an existing modules repo
    question: How do I register an existing git repo as my organization's modules repo?
  - id: bootstrap
    intent: Bootstrap a new modules repo
    question: How do I create a new modules repo from scratch with a bootstrap job?
  - id: getBootstrapJob
    intent: Check a modules repo bootstrap job
    question: Has my modules repo bootstrap job finished?
  - id: rotateCiToken
    intent: Rotate the CI service-account token
    question: How do I rotate the CI token used for the modules repo?
  - id: sync
    intent: Sync the modules repo with the registry
    question: How do I sync my modules repo with the registry?
  phrasing_ops: 9
  slug: facets-modules-repo-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  conformant_ops: 1
  description: The public-ap-is API from Facets — 20 operation(s) for public-ap-is.
  name: Facets Public APIs API
  phrasing_intents:
  - id: getCPCloud
    intent: Get the control plane cloud details
    question: What cloud is the control plane running on?
  - id: getAllFeatureProperties
    intent: List all feature properties
    question: Which feature properties are available?
  - id: getFeatureProperty
    intent: Get one feature property
    question: What is the value of a specific feature property?
  - id: processGithubInstallationRequest
    intent: Complete a GitHub installation
    question: How do I finish the GitHub installation after the user approves?
  - id: healthCheck
    intent: Check the public API health
    question: Is the public API up and responding?
  - id: linkAwsAccount
    intent: Link an AWS account
    question: How do I connect an AWS account to the control plane?
  - id: linkAzureAccount
    intent: Link an Azure account
    question: How do I connect an Azure account?
  - id: linkBitbucketAccount
    intent: Link a Bitbucket account
    question: How do I connect a Bitbucket account?
  phrasing_ops: 20
  slug: facets-public-ap-is-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The Service Accounts API from Facets — 3 operation(s) for service accounts.
  name: Facets Service Accounts API
  phrasing_intents:
  - id: list
    intent: List shipped service accounts
    question: Which service accounts ship with the control plane?
  - id: listTokens
    intent: List a service account's API tokens
    question: What named API tokens does a service account have?
  - id: mintToken
    intent: Mint a service account API token
    question: How do I mint a new API token for a service account?
  - id: revokeToken
    intent: Revoke a service account token
    question: Can I revoke a token from a service account?
  phrasing_ops: 4
  slug: facets-service-accounts-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The TF Output Management API from Facets — 3 operation(s) for tf output management.
  name: Facets TF Output Management API
  phrasing_intents:
  - id: getAllOutputs
    intent: List all Terraform outputs
    question: Which Terraform outputs are defined in my configuration?
  - id: createOrUpdateOutput
    intent: Create or update a Terraform output
    question: How do I define a new Terraform output?
  - id: getOutputsByProviderSource
    intent: List outputs using a provider source
    question: Which outputs are defined using a particular provider source?
  - id: deleteOutput
    intent: Delete a Terraform output
    question: How do I delete a Terraform output?
  - id: getOutputByName
    intent: Get a Terraform output by name and namespace
    question: What are the properties of a specific Terraform output?
  phrasing_ops: 5
  slug: facets-tf-output-management-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-accounts-controller API from Facets — 38 operation(s) for ui-accounts-controller.
  name: Facets UI Accounts Controller API
  phrasing_intents:
  - id: getAllAccounts
    intent: List all cloud control accounts
    question: Which cloud control accounts are configured in my control plane?
  - id: createAwsAccount
    intent: Register an AWS account
    question: How do I register an AWS account with cloud control?
  - id: validateAwsAccount
    intent: Validate an AWS account
    question: Can I check that an AWS account credentials are valid before registering it?
  - id: updateAwsAccount
    intent: Update an AWS account
    question: How do I change the IAM role on an existing AWS account?
  - id: createAzureAccount
    intent: Register an Azure account
    question: How do I register an Azure subscription with cloud control?
  - id: validateAzureAccount
    intent: Validate an Azure account
    question: Can I verify an Azure account's credentials before registering it?
  - id: updateAzureAccount
    intent: Update an Azure account
    question: How do I rotate the client secret on an existing Azure account?
  - id: createBitBucketAccount
    intent: Register a Bitbucket account
    question: How do I connect a Bitbucket account to cloud control?
  phrasing_ops: 39
  slug: facets-ui-accounts-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-application-controller API from Facets — 20 operation(s) for ui-application-controller.
  name: Facets UI Application Controller API
  phrasing_intents:
  - id: abort
    intent: Abort a rollout on a cluster
    question: How do I abort a failed rollout on a cluster?
  - id: getArgoRolloutInfo
    intent: Get Argo Rollout info for a cluster
    question: What does Argo Rollout show for a cluster?
  - id: postResourceOverrides
    intent: Write overrides for several resources at once
    question: Can I set overrides for many resources in one call?
  - id: getEvents
    intent: Get events for a pod
    question: What events have happened on a pod?
  - id: logs
    intent: Get logs for a pod
    question: Where do I read the logs of a pod?
  - id: promote
    intent: Promote a rollout on a cluster
    question: How do I promote a rollout on a cluster?
  - id: getHPA
    intent: Get the HPA of an application
    question: What is the horizontal pod autoscaler setting for an application?
  - id: getIngresses
    intent: Get the ingresses of an application
    question: Which ingress resources does an application have?
  phrasing_ops: 21
  slug: facets-ui-application-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-artifact-ci-controller API from Facets — 6 operation(s) for ui-artifact-ci-controller.
  name: Facets UI Artifact Ci Controller API
  phrasing_intents:
  - id: getAllArtifactsCI
    intent: List all UI artifact CI entries
    question: Which UI artifact CI entries exist in the control plane?
  - id: createArtifactCI
    intent: Create a UI artifact CI entry
    question: How do I register a new UI artifact CI entry?
  - id: getArtifactCisByStack
    intent: List UI artifact CI entries for a stack
    question: Which UI artifact CI entries belong to a given blueprint stack?
  - id: bulkEditWorkflow
    intent: Move several UI artifact CIs to a workflow
    question: Can I promote a batch of UI artifact CIs to a workflow at once?
  - id: getArtifactCiByName
    intent: Look up a UI artifact CI by name
    question: How do I find a UI artifact CI by its name?
  - id: deleteArtifactCI
    intent: Delete a UI artifact CI entry
    question: How do I remove a UI artifact CI entry?
  - id: getArtifactCI
    intent: Retrieve a UI artifact CI by its ID
    question: Where do I find the details of one artifact CI when I already know its numeric or unique ID?
  - id: updateArtifactCI
    intent: Update a UI artifact CI entry
    question: How do I change the name or registration type of an existing UI artifact CI?
  phrasing_ops: 9
  slug: facets-ui-artifact-ci-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-artifact-hub-controller API from Facets — 2 operation(s) for ui-artifact-hub-controller.
  name: Facets UI Artifact Hub Controller API
  phrasing_intents:
  - id: getHelmValues
    intent: Get Helm values for an artifact hub package
    question: How do I fetch the Helm values for a package at a specific version?
  - id: searchPackages
    intent: Search packages in the artifact hub
    question: Which Helm packages are available in the artifact hub?
  phrasing_ops: 2
  slug: facets-ui-artifact-hub-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-artifact-routing-rule-controller API from Facets — 4 operation(s) for ui-artifact-routing-rule-controller.
  name: Facets UI Artifact Routing Rule Controller API
  phrasing_intents:
  - id: getAllArtifactRoutingRules
    intent: List artifact routing rules
    question: Which artifact routing rules apply to a stack?
  - id: addArtifactRoutingRule
    intent: Add an artifact routing rule
    question: How do I route artifacts from a CI system to a stack?
  - id: updateArtifactRoutingRule
    intent: Update an artifact routing rule
    question: How do I change the criteria of an existing artifact routing rule?
  - id: getAllOperators
    intent: List operators for artifact routing
    question: What comparison operators can I use in artifact routing rules?
  - id: testRuleForBranchName
    intent: Test a routing rule against a branch name
    question: Which artifact routing rule would apply to a given branch name?
  - id: deleteArtifactRoutingRule
    intent: Delete an artifact routing rule
    question: How do I remove an artifact routing rule?
  - id: getArtifactRoutingRule
    intent: Get an artifact routing rule
    question: How do I view one artifact routing rule by ID?
  phrasing_ops: 7
  slug: facets-ui-artifact-routing-rule-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-artifactory-controller API from Facets — 14 operation(s) for ui-artifactory-controller.
  name: Facets UI Artifactory Controller API
  phrasing_intents:
  - id: getAllArtifactories
    intent: List all artifactories
    question: Which container registries are configured in the control plane?
  - id: createECRArtifactory
    intent: Create an ECR artifactory
    question: How do I connect an Amazon ECR registry to the control plane?
  - id: requestArtifactoryLinking
    intent: Request linking a container registry
    question: How do I link a container registry to a stack through the control plane?
  - id: createArtifactoryMirror
    intent: Create an artifactory mirror
    question: How do I mirror one registry into another?
  - id: getArtifactoryByName
    intent: Get an artifactory by name
    question: What are the details of an artifactory with a given name?
  - id: getRepositoriesByArtifactoryName
    intent: List repositories in an artifactory
    question: Which repositories exist in a named artifactory?
  - id: getTagsByArtifactoryName
    intent: List tags in an artifactory repo
    question: What tags exist for a repository in a named artifactory?
  - id: createBasicDockerArtifactory
    intent: Create a basic Docker artifactory
    question: How do I add a basic Docker registry that isn't ECR?
  phrasing_ops: 17
  slug: facets-ui-artifactory-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-artifacts-controller API from Facets — 20 operation(s) for ui-artifacts-controller.
  name: Facets UI Artifacts Controller API
  phrasing_intents:
  - id: attachImageViaRegister
    intent: Attach an image artifact to a resource
    question: How do I attach an image to a resource by registering it?
  - id: getArtifactByApplicationName
    intent: Get an artifact by application name
    question: What artifact is registered for a given application name?
  - id: getArtifactsByResourceNameAndResourceType
    intent: List artifacts for a resource
    question: Which artifacts are registered for a particular resource name and type?
  - id: updateReleaseStream
    intent: Swap a cluster's release stream
    question: Can I move some applications onto a different release stream?
  - id: getMetadataKeys
    intent: List metadata keys for artifacts
    question: What metadata keys are available for artifacts?
  - id: promoteArtifactByArtifactCiName
    intent: Promote an artifact by its CI name
    question: How do I promote an artifact using its CI name?
  - id: pushArtifact
    intent: Push an artifact to an artifactory
    question: How do I push a built artifact into an artifactory?
  - id: generateArtifactPushCredentials_1
    intent: Generate push credentials for an artifact
    question: How do I get credentials to push an artifact for a stack and app?
  phrasing_ops: 20
  slug: facets-ui-artifacts-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-audit-logs-controller API from Facets — 3 operation(s) for ui-audit-logs-controller.
  name: Facets UI Audit Logs Controller API
  phrasing_intents:
  - id: getAuditLogs
    intent: List UI audit log entries
    question: Who changed a stack or cluster in the Control Center UI?
  - id: getAuditEntities
    intent: List audit entity types
    question: Which entity types can I filter UI audit logs by?
  - id: getAuditEntityActions
    intent: List audit actions for an entity
    question: What actions can be recorded on a given entity type?
  phrasing_ops: 3
  slug: facets-ui-audit-logs-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-aws-cluster-controller API from Facets — 5 operation(s) for ui-aws-cluster-controller.
  name: Facets UI Aws Cluster Controller API
  phrasing_intents:
  - id: createClusterUsingPOST2
    intent: Create an AWS cluster from a blueprint
    question: How do I spin up a new AWS cluster from a blueprint through the UI controller?
  - id: configureDraftCluster_2
    intent: Configure a draft cluster
    question: How do I finish configuring a draft cluster before it goes live?
  - id: onboardCustomer
    intent: Onboard a customer to the cluster controller
    question: How do I onboard a new customer to the cluster controller?
  - id: validateVpcId_1
    intent: Validate an existing VPC ID
    question: Is a VPC ID valid in a given region and account?
  - id: getClusterUsingGET2
    intent: Get an AWS cluster
    question: What are the settings of a specific AWS cluster?
  - id: updateClusterUsingPUT2
    intent: Update an AWS cluster
    question: How do I change an existing AWS cluster's settings?
  phrasing_ops: 6
  slug: facets-ui-aws-cluster-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-azure-cluster-controller API from Facets — 4 operation(s) for ui-azure-cluster-controller.
  name: Facets UI Azure Cluster Controller API
  phrasing_intents:
  - id: createAzureCluster
    intent: Create an Azure cluster
    question: How do I spin up a new Azure cluster through the control plane?
  - id: configureDraftCluster_1
    intent: Configure an existing draft Azure cluster
    question: How do I finish configuring a draft Azure cluster I started?
  - id: validateVnet
    intent: Validate an Azure VNet
    question: Is a given Azure virtual network valid for my cluster?
  - id: getAzureCluster
    intent: Get an Azure cluster
    question: What instance types and region does an Azure cluster run on?
  - id: updateAzureCluster
    intent: Update an Azure cluster
    question: How do I change the instance types on an existing Azure cluster?
  phrasing_ops: 5
  slug: facets-ui-azure-cluster-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-billing-controller API from Facets — 4 operation(s) for ui-billing-controller.
  name: Facets UI Billing Controller API
  phrasing_intents:
  - id: buySupportPlan
    intent: Buy a support plan
    question: How do I buy a support plan through the control plane?
  - id: startStripeCustomerPortalSession
    intent: Open the Stripe billing portal
    question: How does a user manage their billing?
  - id: getBillingMetadata
    intent: Get billing metadata
    question: What billing metadata is available for the current user?
  - id: reportUsage
    intent: Report usage for billing
    question: How do I report usage so it shows up on the bill?
  phrasing_ops: 4
  slug: facets-ui-billing-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-blueprint-designer-controller API from Facets — 25 operation(s) for ui-blueprint-designer-controller.
  name: Facets UI Blueprint Designer Controller API
  phrasing_intents:
  - id: listBranches_1
    intent: List branches of a designer stack
    question: What branches exist in a designer stack?
  - id: deleteResources
    intent: Delete files from a designer branch
    question: How do I remove files from a designer branch?
  - id: createResources
    intent: Create files in a designer branch
    question: How do I add new files to a designer branch?
  - id: updateResources
    intent: Update files in a designer branch
    question: How do I edit files in a designer branch?
  - id: updateMustacheResources
    intent: Convert JSON resources to Mustache templates
    question: Can I turn my JSON resource files into Mustache templates for a branch?
  - id: renameResource
    intent: Rename a resource in a designer branch
    question: How do I rename a file in a designer branch?
  - id: bulkEditDisabledForResources_1
    intent: Disable resources in a designer branch
    question: How do I disable several resources in a branch at once?
  - id: bulkEditInheritFromBaseForResources
    intent: Set inherit-from-base on resources in a branch
    question: How do I make resources in a branch inherit from base?
  phrasing_ops: 29
  slug: facets-ui-blueprint-designer-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-ci-cd-controller API from Facets — 9 operation(s) for ui-ci-cd-controller.
  name: Facets UI Ci Cd Controller API
  phrasing_intents:
  - id: saveCiCdDetails
    intent: Save a project's CI/CD configuration
    question: How do I set up promotion workflows and routing rules for a project?
  - id: attachRuleAndWorkflow
    intent: Attach a rule and workflow to an artifact CI
    question: How do I attach a promotion rule and workflow to an artifact CI?
  - id: getResourcesByCiName
    intent: List blueprint files referencing a CI
    question: Which blueprint files reference a given CI name?
  - id: deleteCiIntegration
    intent: Delete a CI integration
    question: How do I remove an artifact CI integration entirely?
  - id: getCiLevelCiCdDetails
    intent: Get a CI integration's configuration
    question: What routing rules and promotion workflow does a specific CI integration use?
  - id: saveCustomCiCd
    intent: Set custom routing rules for a CI
    question: How do I override the default routing rules for a specific CI?
  - id: detachRuleAndWorkflow
    intent: Detach a rule and workflow from an artifact CI
    question: How do I unlink a promotion rule and workflow from an artifact CI?
  - id: generateArtifactPushCredentials
    intent: Generate push credentials for an artifact
    question: How do I get credentials to push an artifact to a supported artifactory?
  phrasing_ops: 11
  slug: facets-ui-ci-cd-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-cloud-cost-explorer-controller API from Facets — 4 operation(s) for ui-cloud-cost-explorer-controller.
  name: Facets UI Cloud Cost Explorer Controller API
  phrasing_intents:
  - id: isAwsCostExplorerEnabled
    intent: Check whether AWS Cost Explorer is enabled
    question: Is AWS Cost Explorer turned on for my account?
  - id: getServiceWiseCost
    intent: Get service-wise cloud costs for a cluster
    question: How much does each AWS service cost on one cluster?
  - id: getDailyCloudCost
    intent: Get daily cloud cost for a stack
    question: What was my daily cloud spend on a stack?
  - id: syncCloudCost
    intent: Sync cloud cost data
    question: How do I refresh the cloud cost data in the UI?
  phrasing_ops: 4
  slug: facets-ui-cloud-cost-explorer-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-coder-controller API from Facets — 7 operation(s) for ui-coder-controller.
  name: Facets UI Coder Controller API
  phrasing_intents:
  - id: identifyCoderLaunchEligible
    intent: Check if a coder can launch on a stack
    question: Is a coder allowed to launch on a particular stack?
  - id: createWorkspaceWithExistingBranch_1
    intent: Create a workspace from an existing branch (stack-level)
    question: How do I spin up a new workspace from an existing branch on a stack?
  - id: createWorkspaceWithNewBranch_1
    intent: Create a workspace from a new branch (stack-level)
    question: How do I create a workspace from a new branch on a stack?
  - id: createWorkspaceWithExistingBranch
    intent: Create a workspace from an existing branch
    question: How do I spin up a coder workspace against a branch that already exists?
  - id: createWorkspaceWithNewBranch
    intent: Create a workspace from a new branch
    question: Can I create a brand-new branch for a coder workspace before it starts?
  - id: getAll_4
    intent: List workspaces on a resource
    question: What workspaces exist on a particular resource?
  - id: getAll_3
    intent: List workspaces in a stack
    question: What workspaces are running in a stack?
  phrasing_ops: 7
  slug: facets-ui-coder-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-common-cluster-controller API from Facets — 48 operation(s) for ui-common-cluster-controller.
  name: Facets UI Common Cluster Controller API
  phrasing_intents:
  - id: createDraftCluster_1
    intent: Create a draft cluster
    question: How do I create a draft cluster for a new stack?
  - id: updateDraftCluster
    intent: Update a draft cluster
    question: Can I rename a draft cluster that is still being configured?
  - id: getClusterInfoByName
    intent: Look up a cluster by stack and name
    question: Which cluster in a stack has a given name?
  - id: getNamespacesInUseByDependentClusters_1
    intent: List namespaces used by clusters on a base cluster
    question: Which namespaces are in use by clusters that depend on a base cluster?
  - id: deleteCluster
    intent: Delete a cluster
    question: How do I delete a cluster I no longer need?
  - id: getClusterCommon
    intent: Get common cluster details
    question: What are the common details of a cluster?
  - id: getAlerts
    intent: List a cluster's alerts
    question: What alerts are firing on a cluster?
  - id: removeSilence
    intent: Stop silencing an alert on a cluster
    question: How do I unsilence an alert on a cluster?
  phrasing_ops: 58
  slug: facets-ui-common-cluster-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-custom-content-controller API from Facets — 4 operation(s) for ui-custom-content-controller.
  name: Facets UI Custom Content Controller API
  phrasing_intents:
  - id: createContentFile
    intent: Create a custom content file
    question: How do I add a custom markdown file to the UI content library?
  - id: getContentFilesBySelectors
    intent: List content files by selector
    question: Which custom content files match a given selector?
  - id: deleteContentFile
    intent: Delete a custom content file
    question: How do I remove a custom content file from the UI library?
  - id: updateContentFile
    intent: Update a custom content file
    question: How do I edit the markdown of an existing content file?
  - id: renderContent
    intent: Render a content file
    question: How do I preview the rendered output of a content file?
  phrasing_ops: 5
  slug: facets-ui-custom-content-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-custom-role-controller API from Facets — 3 operation(s) for ui-custom-role-controller.
  name: Facets UI Custom Role Controller API
  phrasing_intents:
  - id: getAllCustomRoles
    intent: List custom roles
    question: Which custom roles have been defined for the control plane UI?
  - id: createCustomRole
    intent: Create a custom role
    question: How do I define a new custom role with specific permissions?
  - id: getAllRoles
    intent: List all roles
    question: What roles exist in the control plane UI?
  - id: deleteCustomRole
    intent: Delete a custom role
    question: How do I remove a custom role I no longer need?
  - id: getCustomRole
    intent: Get a custom role
    question: What permissions does a given custom role have?
  - id: updateCustomRole
    intent: Update a custom role
    question: How do I change the permissions of an existing custom role?
  phrasing_ops: 6
  slug: facets-ui-custom-role-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-delivery-pipeline-controller API from Facets — 1 operation(s) for ui-delivery-pipeline-controller.
  name: Facets UI Delivery Pipeline Controller API
  phrasing_intents:
  - id: getDeliveryPipeline
    intent: Get a UI delivery pipeline
    question: What is the current state of a UI delivery pipeline?
  - id: updateDeliveryPipeline
    intent: Update a UI delivery pipeline
    question: How do I change the configuration of a UI delivery pipeline?
  phrasing_ops: 2
  slug: facets-ui-delivery-pipeline-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-deployment-controller API from Facets — 33 operation(s) for ui-deployment-controller.
  name: Facets UI Deployment Controller API
  phrasing_intents:
  - id: getDeployments
    intent: List deployments in a cluster
    question: Which deployments have run in my cluster?
  - id: createDeployment
    intent: Create a deployment in a cluster
    question: How do I kick off a new deployment for a cluster?
  - id: destroyCluster
    intent: Destroy a cluster's deployments
    question: How do I tear down all deployments in a cluster?
  - id: getLatestRelease
    intent: Get the latest successful release
    question: What was the most recent successful release in my cluster?
  - id: getLatestReleaseByApplication
    intent: Get the latest release for one application
    question: Which release is the latest for a single application?
  - id: launchCluster
    intent: Launch a cluster's deployments
    question: How do I launch a cluster's deployments?
  - id: triggerMaintenanceRelease
    intent: Trigger a maintenance release
    question: How do I trigger a maintenance release for a cluster?
  - id: getDeploymentsOverview
    intent: Get an overview of deployments
    question: What does the deployment overview for a cluster show?
  phrasing_ops: 34
  slug: facets-ui-deployment-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-domain-mapping-controller API from Facets — 1 operation(s) for ui-domain-mapping-controller.
  name: Facets UI Domain Mapping Controller API
  phrasing_intents:
  - id: deleteDomainMapping
    intent: Delete a domain mapping
    question: How do I remove an alias mapping from a resource?
  - id: getAllDomains
    intent: List domain mappings for a resource
    question: Which domain aliases are mapped to a given resource?
  - id: addDomainMapping
    intent: Add a domain mapping
    question: How do I map a new custom domain to a resource?
  - id: updateDomainMapping
    intent: Update a domain mapping
    question: How do I change the certificate used for an existing domain alias?
  phrasing_ops: 4
  slug: facets-ui-domain-mapping-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-dropdowns-controller API from Facets — 30 operation(s) for ui-dropdowns-controller.
  name: Facets UI Dropdowns Controller API
  phrasing_intents:
  - id: getAllResourcesByClusterLite
    intent: List cluster resources (lite)
    question: Which resources exist in a cluster, with a trimmed projection?
  - id: getAffectedResourcesByCluster
    intent: Find resources affected by a change in a cluster
    question: Which resources in a cluster would be affected by a change to these target resources?
  - id: getAllResources
    intent: List all resources in a cluster
    question: What resources exist across a cluster's stacks?
  - id: getAllResourcesByCluster
    intent: Get full resource info for a cluster
    question: Can I include substack resources and add-ons when listing a cluster's resources?
  - id: getResourceByClusterId
    intent: Get a resource's info in a cluster
    question: Can I read the info of one resource in a cluster by its type and name?
  - id: getFileFromFacetsModules
    intent: Get a file from the facets modules
    question: Can I read a file from the facets modules by its path and name?
  - id: getAllPermissions
    intent: List all UI permissions
    question: What permissions are available for the control-plane UI dropdowns?
  - id: syncClusterHistory
    intent: Sync a cluster's git history
    question: Can I force a cluster's git history to sync?
  phrasing_ops: 30
  slug: facets-ui-dropdowns-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-environment-controller API from Facets — 3 operation(s) for ui-environment-controller.
  name: Facets UI Environment Controller API
  phrasing_intents:
  - id: createEnvironment
    intent: Create a control plane environment
    question: How do I spin up a new control plane environment for a release stream?
  - id: configureDraftEnvironment
    intent: Configure an existing draft environment
    question: How do I set the auto sign-off schedule on a draft environment I already created?
  - id: getEnvironment
    intent: Get a control plane environment
    question: What release stream and stack does a given environment use?
  - id: updateEnvironment
    intent: Update a control plane environment
    question: How do I change the namespace or timezone of an existing environment?
  phrasing_ops: 4
  slug: facets-ui-environment-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-gcp-cluster-controller API from Facets — 4 operation(s) for ui-gcp-cluster-controller.
  name: Facets UI Gcp Cluster Controller API
  phrasing_intents:
  - id: createGCPCluster
    intent: Create a GCP cluster
    question: How do I spin up a new GCP cluster through the control plane?
  - id: configureDraftCluster
    intent: Configure a draft GCP cluster
    question: How do I set up a draft cluster that isn't deployed yet?
  - id: validateVpcId
    intent: Validate a VPC ID
    question: Is a given VPC ID valid in my cloud account?
  - id: getGCPCluster
    intent: Get a GCP cluster
    question: What are the details of a GCP cluster?
  - id: updateGCPCluster
    intent: Update a GCP cluster
    question: How do I change the machine type of an existing GCP cluster?
  phrasing_ops: 5
  slug: facets-ui-gcp-cluster-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-k-8s-cluster-controller API from Facets — 3 operation(s) for ui-k-8s-cluster-controller.
  name: Facets UI K 8s Cluster Controller API
  phrasing_intents:
  - id: createK8sCluster
    intent: Create a Kubernetes cluster
    question: How do I spin up a new Kubernetes cluster through the UI controller?
  - id: createDraftCluster
    intent: Configure a draft Kubernetes cluster
    question: How do I set up a draft cluster for a cluster I already have?
  - id: getK8sCluster
    intent: Get a Kubernetes cluster
    question: What cloud and release stream is a given Kubernetes cluster on?
  - id: updateK8sCluster
    intent: Update a Kubernetes cluster
    question: How do I change the cloud account a Kubernetes cluster runs on?
  phrasing_ops: 4
  slug: facets-ui-k-8s-cluster-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-kubernetes-explorer-controller API from Facets — 23 operation(s) for ui-kubernetes-explorer-controller.
  name: Facets UI Kubernetes Explorer Controller API
  phrasing_intents:
  - id: listConfigMapByLabels
    intent: List config maps matching labels
    question: Which config maps in a cluster match a label selector?
  - id: getConfigMapData
    intent: Get a config map's data
    question: How do I read the data stored in a config map?
  - id: listCronJobByLabels
    intent: List cron jobs matching labels
    question: Which cron jobs in a cluster match a label selector?
  - id: listDaemonSetsByLabels
    intent: List daemon sets matching labels
    question: Which daemon sets in a cluster match a label selector?
  - id: listDeploymentsByLabels
    intent: List deployments matching labels
    question: Which deployments in a cluster match a label selector?
  - id: getPodsForDeployment
    intent: List a deployment's pods
    question: Which pods belong to a particular deployment?
  - id: listHpaByLabels
    intent: List horizontal pod autoscalers matching labels
    question: Which horizontal pod autoscalers in a cluster match a label selector?
  - id: getAllIngressRulesForCluster
    intent: List all ingress rules in a cluster
    question: What ingress rules exist across all namespaces in a cluster?
  phrasing_ops: 23
  slug: facets-ui-kubernetes-explorer-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-maintenance-window-controller API from Facets — 3 operation(s) for ui-maintenance-window-controller.
  name: Facets UI Maintenance Window Controller API
  phrasing_intents:
  - id: update_2
    intent: Schedule a maintenance window for a cluster
    question: How do I set a recurring maintenance window for a cluster?
  - id: getByClusterId
    intent: Get a cluster's maintenance window
    question: What maintenance window is scheduled for a cluster?
  - id: enableDisable
    intent: Enable or disable a cluster's maintenance window
    question: How do I turn off maintenance windows for a cluster?
  phrasing_ops: 3
  slug: facets-ui-maintenance-window-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-no-auth-user-controller API from Facets — 3 operation(s) for ui-no-auth-user-controller.
  name: Facets UI No Auth User Controller API
  phrasing_intents:
  - id: resetPasswordRequest
    intent: Request a password reset
    question: How do I send a password reset link to a user?
  - id: savePassword
    intent: Set a new password
    question: How do I set a new password after a reset token?
  - id: validateToken
    intent: Check a password reset token
    question: Is a password reset token still valid?
  phrasing_ops: 3
  slug: facets-ui-no-auth-user-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-notification-controller API from Facets — 11 operation(s) for ui-notification-controller.
  name: Facets UI Notification Controller API
  phrasing_intents:
  - id: getAllChannelTypes
    intent: List notification channel types
    question: Which channel types can I send notifications through?
  - id: getAllChannels
    intent: List notification channels
    question: What notification channels are configured?
  - id: createNotificationChannel
    intent: Create a notification channel
    question: How do I add a new email or webhook channel for notifications?
  - id: testNotificationChannel
    intent: Test a notification channel
    question: Can I send a test notification to a channel before saving it?
  - id: deleteNotificationChannel
    intent: Delete a notification channel
    question: How do I remove a notification channel I no longer use?
  - id: getChannel
    intent: Get a notification channel
    question: What type and address does a particular notification channel have?
  - id: editNotificationChannel
    intent: Edit a notification channel
    question: Can I change the address of an existing notification channel?
  - id: getAllNotificationTags
    intent: List notification tags
    question: What tags can I filter notifications by?
  phrasing_ops: 17
  slug: facets-ui-notification-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-o-auth-controller API from Facets — 3 operation(s) for ui-o-auth-controller.
  name: Facets UI O Auth Controller API
  phrasing_intents:
  - id: getAllIntegrations_1
    intent: List OAuth integrations
    question: Which OAuth providers are configured in my control plane?
  - id: addIntegrations_1
    intent: Add an OAuth integration
    question: How do I add a new OAuth provider to my control plane?
  - id: addGenericOAuthIntegration
    intent: Add a generic OAuth integration
    question: How do I add a new generic OAuth integration for the config UI?
  - id: editGenericOAuthIntegration
    intent: Edit a generic OAuth integration
    question: How do I change the token and user info URIs of an existing generic OAuth integration?
  - id: deleteIntegrations_1
    intent: Delete an OAuth integration
    question: How do I remove an OAuth provider from my control plane?
  - id: updateIntegrations_1
    intent: Update an OAuth integration
    question: Can I change the client secret of an existing OAuth integration?
  phrasing_ops: 6
  slug: facets-ui-o-auth-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-one-time-webhook-controller API from Facets — 2 operation(s) for ui-one-time-webhook-controller.
  name: Facets UI One Time Webhook Controller API
  phrasing_intents:
  - id: pollWebhook
    intent: Poll a one-time webhook
    question: Has the one-time webhook I registered finished processing?
  - id: registerWebhook
    intent: Register a one-time webhook
    question: How do I register a one-time webhook for a link?
  phrasing_ops: 2
  slug: facets-ui-one-time-webhook-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-opa-controller API from Facets — 5 operation(s) for ui-opa-controller.
  name: Facets UI Opa Controller API
  phrasing_intents:
  - id: getAllPolicies
    intent: List all OPA policies
    question: Which Open Policy Agent policies are configured in my control plane?
  - id: bulkEditOpaPolicyState
    intent: Enable or disable OPA policies in bulk
    question: How do I disable several OPA policies at once?
  - id: getAllPolicyTemplates
    intent: List OPA policy templates
    question: What policy templates can I use to create OPA policies?
  - id: deletePolicy
    intent: Delete an OPA policy
    question: How do I remove an Open Policy Agent policy?
  - id: getPolicy
    intent: Get an OPA policy
    question: How do I read the raw policy text of one Open Policy Agent policy?
  - id: createPolicy
    intent: Create an OPA policy
    question: How do I create a new Open Policy Agent policy?
  - id: editPolicy
    intent: Edit an OPA policy
    question: How do I change the raw policy text of an existing OPA policy?
  - id: executePolicy
    intent: Run an OPA policy against resources
    question: How do I test an OPA policy against my clusters?
  phrasing_ops: 8
  slug: facets-ui-opa-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-project-type-controller API from Facets — 2 operation(s) for ui-project-type-controller.
  name: Facets UI Project Type Controller API
  phrasing_intents:
  - id: getAllProjectTypes
    intent: List project types
    question: Which project types are available for new projects?
  - id: addProjectType
    intent: Create a project type
    question: How do I add a new project type for my cloud projects?
  - id: deleteProjectType
    intent: Delete a project type
    question: How do I remove a project type I no longer use?
  - id: getProjectTypeById
    intent: Get a project type
    question: What settings does a specific project type have?
  - id: updateProjectType
    intent: Update a project type
    question: How do I change the template or allowed clouds of an existing project type?
  phrasing_ops: 5
  slug: facets-ui-project-type-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-promotion-workflow-controller API from Facets — 5 operation(s) for ui-promotion-workflow-controller.
  name: Facets UI Promotion Workflow Controller API
  phrasing_intents:
  - id: getAllWorkflows
    intent: List all UI promotion workflows
    question: Which workflows are available for UI promotion across all stacks?
  - id: createWorkflow
    intent: Create a UI promotion workflow
    question: How do I register a new workflow for UI promotion?
  - id: getWorkflowsByStack
    intent: List UI promotion workflows for a stack
    question: What workflows are configured for a particular stack?
  - id: getDefaultWorkflow
    intent: Get the default UI promotion workflow
    question: What is the default workflow for a registration type?
  - id: getRegistrationSpecificWorkflows
    intent: List workflows per registration type
    question: Which workflows are specific to a registration type?
  - id: deleteWorkflow
    intent: Delete a UI promotion workflow
    question: How do I remove a UI promotion workflow?
  - id: getWorkflow
    intent: Get a UI promotion workflow
    question: How do I look up one UI promotion workflow by ID?
  - id: updateWorkflow
    intent: Update a UI promotion workflow
    question: How do I rename an existing UI promotion workflow?
  phrasing_ops: 8
  slug: facets-ui-promotion-workflow-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-queued-release-controller API from Facets — 2 operation(s) for ui-queued-release-controller.
  name: Facets UI Queued Release Controller API
  phrasing_intents:
  - id: getAllQueuedReleases
    intent: List queued releases in a cluster
    question: Which releases are queued for a cluster?
  - id: deleteById
    intent: Delete a queued release
    question: Can I remove a queued release from a cluster?
  phrasing_ops: 2
  slug: facets-ui-queued-release-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-release-stream-controller API from Facets — 2 operation(s) for ui-release-stream-controller.
  name: Facets UI Release Stream Controller API
  phrasing_intents:
  - id: getAll_1
    intent: List UI release streams
    question: Which UI release streams exist?
  - id: add_1
    intent: Create a UI release stream
    question: How do I create a new UI release stream?
  - id: delete_2
    intent: Delete a UI release stream
    question: How do I delete a UI release stream?
  phrasing_ops: 3
  slug: facets-ui-release-stream-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-resource-group-controller API from Facets — 6 operation(s) for ui-resource-group-controller.
  name: Facets UI Resource Group Controller API
  phrasing_intents:
  - id: findAll
    intent: List all resource groups
    question: Which resource groups exist in my control plane?
  - id: create
    intent: Create a resource group
    question: How do I create a new resource group?
  - id: getResourceGroupsForSessionUser
    intent: List resource groups for my user
    question: Which resource groups can I see as the signed-in user?
  - id: updateResourceGroupsForResource
    intent: Assign resource groups to a resource
    question: How do I attach resource groups to a resource in a stack?
  - id: delete_1
    intent: Delete a resource group
    question: How do I delete a resource group?
  - id: getResourceGroup
    intent: Get a resource group
    question: What are the details of one resource group?
  - id: update_1
    intent: Rename a resource group
    question: How do I rename an existing resource group?
  - id: updateResource
    intent: Add or update resources in a group
    question: How do I add a new resource to a resource group?
  phrasing_ops: 10
  slug: facets-ui-resource-group-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-resource-status-controller API from Facets — 4 operation(s) for ui-resource-status-controller.
  name: Facets UI Resource Status Controller API
  phrasing_intents:
  - id: syncResource
    intent: Sync resources to a cluster
    question: How do I sync a list of resources to a cluster?
  - id: getNamespacesInUseByDependentClusters
    intent: List namespaces used by dependent clusters
    question: Which namespaces are in use by clusters that depend on this one?
  - id: getReleasePreview
    intent: Preview a cluster's release
    question: What would a release look like for this cluster before I apply it?
  - id: getResourceStatus
    intent: Check resource status in an environment
    question: Are my resources healthy in a given environment?
  phrasing_ops: 4
  slug: facets-ui-resource-status-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-saml-controller API from Facets — 2 operation(s) for ui-saml-controller.
  name: Facets UI Saml Controller API
  phrasing_intents:
  - id: getAllIntegrations
    intent: List SAML SSO integrations
    question: Which SAML SSO integrations are configured?
  - id: addIntegrations
    intent: Add a SAML SSO integration
    question: How do I add a new SAML SSO integration?
  - id: deleteIntegrations
    intent: Delete a SAML SSO integration
    question: How do I remove a SAML SSO integration?
  - id: updateIntegrations
    intent: Update a SAML SSO integration
    question: Can I change the SSO service location of an existing integration?
  phrasing_ops: 4
  slug: facets-ui-saml-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-settings-controller API from Facets — 4 operation(s) for ui-settings-controller.
  name: Facets UI Settings Controller API
  phrasing_intents:
  - id: getAllSettingsForEntity
    intent: Get all UI settings for an entity
    question: What UI settings are configured for a given entity?
  - id: setOnboardingDisplay
    intent: Set the onboarding display setting
    question: How do I change what the onboarding screen shows?
  - id: getAllSettingsYaml
    intent: Get all UI settings as YAML
    question: Can I export all UI settings as YAML?
  - id: getSettingValue
    intent: Get a UI setting value for an entity
    question: What value does a specific UI setting have for an entity?
  - id: addSettingValue
    intent: Set a UI setting value for an entity
    question: How do I set a UI setting for an entity?
  phrasing_ops: 5
  slug: facets-ui-settings-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-stack-controller API from Facets — 35 operation(s) for ui-stack-controller.
  name: Facets UI Stack Controller API
  phrasing_intents:
  - id: getStacks
    intent: List stacks
    question: Which stacks are available in my account?
  - id: createStack
    intent: Create a stack
    question: How do I create a new stack for a project?
  - id: getAllClusters
    intent: List all clusters
    question: What clusters exist across all stacks?
  - id: migrateOverridesToGit
    intent: Migrate a stack's overrides to Git
    question: How do I save the current overrides of a stack to its Git repository?
  - id: migrateOverridesToGitV2
    intent: Migrate overrides to Git (v2)
    question: Is there a v2 endpoint for migrating overrides to Git?
  - id: createProject
    intent: Create a project
    question: How do I create a new project from a blueprint?
  - id: getProjectsWithRunningEnvironments
    intent: List projects with running environments
    question: Which projects have at least one environment running?
  - id: getRunningBaseClusters
    intent: List base clusters with running environments
    question: Which base clusters are currently running?
  phrasing_ops: 39
  slug: facets-ui-stack-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-tekton-action-controller API from Facets — 5 operation(s) for ui-tekton-action-controller.
  name: Facets UI Tekton Action Controller API
  phrasing_intents:
  - id: getActions
    intent: List actions across clusters
    question: Which actions are available across my clusters?
  - id: runActions
    intent: Run several actions with their own parameters
    question: How do I run multiple actions in one request with different parameters?
  - id: getStepLogs
    intent: Get logs for a step of an action run
    question: Where can I see the logs for one step of an action run?
  - id: downloadUpload
    intent: Download the upload from an action run
    question: How do I download the file an action run uploaded?
  - id: getActionRuns
    intent: List runs of an action
    question: What runs have been run for a particular action?
  phrasing_ops: 5
  slug: facets-ui-tekton-action-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-tf-version-controller API from Facets — 6 operation(s) for ui-tf-version-controller.
  name: Facets UI Tf Version Controller API
  phrasing_intents:
  - id: deleteTfStreamForCluster
    intent: Remove a cluster's Terraform stream
    question: Can I clear the Terraform stream from a cluster?
  - id: getTfStreamForCluster
    intent: Get the Terraform stream a cluster uses
    question: Which Terraform stream is a cluster currently on?
  - id: setTfVersionForCluster
    intent: Set a cluster's Terraform version
    question: How do I upgrade a cluster to a specific Terraform version?
  - id: getPendingMigrationScriptsByClusterId
    intent: List pending Terraform migration scripts for a cluster
    question: Which Terraform migration scripts are still pending for a cluster?
  - id: getTfVersionsByStream
    intent: List Terraform versions for a stream
    question: What Terraform versions are available in a given stream?
  - id: getTfVersionsForStream
    intent: List Terraform versions for a stream
    question: Which Terraform versions exist for a stream?
  - id: populateReleaseStreamTfVersionMapping
    intent: Populate the Terraform release stream mapping
    question: How do I sync the Terraform release stream version mapping?
  - id: getAllVersions
    intent: List all Terraform versions
    question: What Terraform versions are available across all streams?
  phrasing_ops: 8
  slug: facets-ui-tf-version-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-theme-file-controller API from Facets — 1 operation(s) for ui-theme-file-controller.
  name: Facets UI Theme File Controller API
  phrasing_intents:
  - id: saveThemeFile
    intent: Save a custom UI theme file
    question: How do I upload a custom theme file for the control panel?
  phrasing_ops: 1
  slug: facets-ui-theme-file-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-user-controller API from Facets — 12 operation(s) for ui-user-controller.
  name: Facets UI User Controller API
  phrasing_intents:
  - id: getAllUsers
    intent: List all users
    question: Who are all the users in the system?
  - id: analyzeAccess
    intent: Analyze a user's access
    question: What would a user with certain permissions be able to access?
  - id: createToken
    intent: Create an access token
    question: How do I generate a new access token for a user?
  - id: getCurrentUser
    intent: Get the current user
    question: Who am I logged in as?
  - id: inviteUsers
    intent: Invite users to a group
    question: How do I invite new users to a group?
  - id: getAllUsersExpanded
    intent: List all users with expanded details
    question: Can I see every user with full details?
  - id: getAllSystemRoles
    intent: List system roles
    question: What system roles exist in the control plane?
  - id: getToken
    intent: Get the access token
    question: What access token do I currently have?
  phrasing_ops: 13
  slug: facets-ui-user-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-user-group-controller API from Facets — 4 operation(s) for ui-user-group-controller.
  name: Facets UI User Group Controller API
  phrasing_intents:
  - id: getAllGroup
    intent: List user groups
    question: Which user groups exist in the control plane UI?
  - id: createUserGroup
    intent: Create a user group
    question: How do I create a new user group for a set of accounts?
  - id: updateUserGroup
    intent: Update a user group
    question: How do I change the base role of an existing user group?
  - id: getAllUserGroupsExpanded
    intent: List all user groups with expanded details
    question: Can I see every user group with its expanded details in one call?
  - id: deleteUserGroup
    intent: Delete a user group
    question: How do I delete a user group I no longer need?
  - id: getUserGroup
    intent: Get a user group
    question: What base role and accounts does a specific user group have?
  - id: getUserGroupExpanded
    intent: Get a user group with expanded details
    question: Can I see one user group with its expanded details?
  phrasing_ops: 7
  slug: facets-ui-user-group-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-user-vcs-token-controller API from Facets — 2 operation(s) for ui-user-vcs-token-controller.
  name: Facets UI User VCS Token Controller API
  phrasing_intents:
  - id: getAll
    intent: List my personal access tokens
    question: Which personal access tokens are stored for my user?
  - id: add
    intent: Add a personal access token
    question: How do I add a personal access token for a VCS host?
  - id: update
    intent: Update a personal access token
    question: How do I rotate the personal access token for a VCS host?
  - id: delete
    intent: Delete a personal access token
    question: How do I remove a personal access token?
  phrasing_ops: 4
  slug: facets-ui-user-vcs-token-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-versioning-controller API from Facets — 8 operation(s) for ui-versioning-controller.
  name: Facets UI Versioning Controller API
  phrasing_intents:
  - id: getVersionById
    intent: Get a UI version by id
    question: How do I look up one UI version by its id?
  - id: deleteSoftDeleteEntity
    intent: Permanently delete a soft-deleted UI version
    question: How do I permanently remove one soft-deleted UI version?
  - id: softDeletedEntities
    intent: List soft-deleted UI versions
    question: Which UI versions have been soft deleted?
  - id: deleteAllSoftDeleteEntities
    intent: Permanently delete all soft-deleted UI versions
    question: How do I clear every soft-deleted UI version at once?
  - id: restoreSoftDelete
    intent: Restore a soft-deleted UI version
    question: How do I bring back a UI version that was soft deleted?
  - id: softDeletedEntitiesByType
    intent: List soft-deleted UI versions by entity type
    question: Which UI version entities were deleted from a given type?
  - id: restore
    intent: Restore a UI version
    question: How do I restore a UI version to its latest state?
  - id: getVersions
    intent: List UI versions for a key
    question: What UI versions exist for a given versioning key?
  phrasing_ops: 9
  slug: facets-ui-versioning-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: The ui-web-component-controller API from Facets — 3 operation(s) for ui-web-component-controller.
  name: Facets UI Web Component Controller API
  phrasing_intents:
  - id: getAllComponents
    intent: List web components
    question: Which web components are deployed in my environment?
  - id: createComponent
    intent: Deploy a web component
    question: How do I add a custom web component to my Facets environment?
  - id: serveAsset
    intent: Serve a web component asset
    question: How do I fetch the built script of a deployed web component?
  - id: deleteComponent
    intent: Delete a web component
    question: How do I remove a web component I no longer use?
  - id: getComponent
    intent: Get a web component
    question: What source mode and URL does a specific web component use?
  - id: updateComponent
    intent: Update a web component
    question: How do I change the order or tooltip of an existing web component?
  phrasing_ops: 6
  slug: facets-ui-web-component-controller-api
- baseURL: https://{account-id}.console.facets.cloud
  baseurl_source: declared
  description: APIs for managing individual variables and secrets
  name: Facets Variable Management API
  phrasing_intents:
  - id: addVariable
    intent: Add a new variable or secret
    question: How do I add a new environment variable to a project?
  - id: updateVariable
    intent: Update a variable or secret
    question: How do I change the default value of a variable in a project?
  - id: addVariablesBulk
    intent: Add many variables or secrets at once
    question: Can I load a batch of new variables into a project in one call?
  - id: getVariableAcrossEnvironments
    intent: Get a variable's values across environments
    question: What value does a variable have in each environment of my project?
  phrasing_ops: 4
  slug: facets-variable-management-api
artifact_total: 76
asyncapis:
- description: ''
  name: Facets Webhooks
  slug: facets-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/facets/finops/facets-finops.yml
  title: ''
  type: FinOps
  url: finops/facets-finops.yml
- group: other
  href: https://artifacts.apis.io/facets/capabilities/facets-capability-edges.yml
  title: Facets Business Capability Map
  type: CapabilityMap
  url: capabilities/facets-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/facets/overlays/facets-control-plane-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/facets-control-plane-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/facets/mcp/facets-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/facets-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.facets.cloud/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.facets.cloud/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.facets.cloud/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.facets.cloud/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.facets.cloud/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.facets.cloud/docs/support
- group: company
  title: ''
  type: Blog
  url: https://www.facets.cloud/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.facets.cloud/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.facets.cloud/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.facets.cloud/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.facets.cloud/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Facets-cloud
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/facets-cloud
- group: build
  title: ''
  type: Integrations
  url: https://www.facets.cloud/partners
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.facets.cloud/llms.txt
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.facets.cloud/docs/changelog
- group: operate
  href: https://artifacts.apis.io/facets/changelog/facets-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/facets-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.facets.cloud/product/deployment
- group: auth
  href: https://artifacts.apis.io/facets/authentication/facets-authentication.yml
  title: ''
  type: Authentication
  url: authentication/facets-authentication.yml
- group: design
  href: https://artifacts.apis.io/facets/conventions/facets-conventions.yml
  title: ''
  type: Conventions
  url: conventions/facets-conventions.yml
- group: design
  href: https://artifacts.apis.io/facets/conformance/facets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/facets-conformance.yml
- group: design
  href: https://artifacts.apis.io/facets/lifecycle/facets-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/facets-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/facets/packages/facets-packages.yml
  title: ''
  type: Packages
  url: packages/facets-packages.yml
- group: build
  href: https://artifacts.apis.io/facets/cli/facets-cli.yml
  title: ''
  type: CLI
  url: cli/facets-cli.yml
- group: design
  href: https://artifacts.apis.io/facets/components/facets-components.yml
  title: ''
  type: Components
  url: components/facets-components.yml
- group: operate
  href: https://artifacts.apis.io/facets/rate-limits/facets-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/facets-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/facets/plans/facets-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/facets-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/facets/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/facets/security/facets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facets-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/facets/terms/facets-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/facets-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/facets/privacy/facets-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/facets-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/facets/eligibility/facets-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/facets-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/facets/ai-preferences/facets-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/facets-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/facets/data-license/facets-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/facets-data-license.yml
created: '2025-02-08'
description: Facets is an AI-native SDLC orchestrator and platform-engineering control plane that unifies infrastructure provisioning, CI/CD and configuration management into a single declarative blueprint model, so product teams get self-serve, drift-free cloud environments without writing Terraform by hand. The Facets Control Plane exposes a 629-operation REST API - published as OpenAPI 3.0.1 at /v3/api-docs on each customer's own control-plane host - covering blueprints, projects, environments, releases, resources, artifacts, modules, notifications and access control. Facets also ships two first-party CLIs (raptor and praxis), three MCP servers, a Terraform provider, and Praxis, a set of AI agents that automate platform operations across the SDLC.
finops:
- has_sources: true
  method: derived
  name: Facets Finops
  primary_unit: resource instance
  service_category: ''
  slug: facets-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/facets.png
layout: provider
mcp_servers:
- description: ''
  name: Facets MCP Server
  slug: facets-mcp-yml
modified: '2026-09-07'
name: Facets
nav: Providers
network: true
overview: 'Facets publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 62 APIs, including Application Controller API, Blueprint Designer V2 API, Blueprint Diff API, and 59 more. Tagged areas include Automation, Infrastructure, Orchestration, Platform Engineering, and DevOps.


  The Facets catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Facets'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Facets Plans Pricing
  plan_count: 2
  slug: facets-plans-pricing
- name: Facets Price Estimates
  plan_count: 0
  slug: facets-price-estimates
random_paper: 30
rate_limits:
- limit_count: 0
  name: Facets Rate Limits
  slug: facets-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Facets API Rules
  rule_count: 59
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 12
  slug: facets-rules
score:
  band: strong
  composite: 61.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.69
  coverage:
    artifact_dirs: 40
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 60.7
    developer_ergonomics: 66.9
    discoverability: 71.7
    operational_transparency: 26.2
  previous_composite: 61.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 62
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/facets/facets-2026-06-20T181034.png
security:
- kind: authentication
  name: Facets Authentication
  slug: facets-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Facets Domain Security
  slug: facets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Discover Facets projects and environments
  slug: facets-discover-projects-and-environments
  url: https://artifacts.apis.io/facets/skills/facets-discover-projects-and-environments.md
- name: Manage Facets project variables and secrets
  slug: facets-manage-project-variables
  url: https://artifacts.apis.io/facets/skills/facets-manage-project-variables.md
- name: Register a build and release it to an environment
  slug: facets-register-artifact-and-release
  url: https://artifacts.apis.io/facets/skills/facets-register-artifact-and-release.md
- name: Roll a Facets release back to a known-good state
  slug: facets-rollback-a-release
  url: https://artifacts.apis.io/facets/skills/facets-rollback-a-release.md
- name: Wire Facets notifications to a channel
  slug: facets-wire-notifications
  url: https://artifacts.apis.io/facets/skills/facets-wire-notifications.md
slug: facets
tags:
- Automation
- Infrastructure
- Orchestration
- Platform Engineering
- DevOps
- Internal Developer Platform
- Terraform
- Kubernetes
- Continuous Delivery
- AI Agents
website: https://www.facets.cloud/
---
