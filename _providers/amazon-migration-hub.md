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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    operation_distinctiveness: mostly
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
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 5
  name: Amazon Migration Hub Agentic Access
  operation_count: 108
  slug: amazon-migration-hub-agentic-access
  summary_line: 108 operations · 60 acting · 5 human-in-the-loop
api_count: 14
apis:
- baseURL: http://mgh.{region}.amazonaws.com
  baseurl_source: declared
  description: The AWS Migration Hub API from Amazon Migration Hub — 17 operation(s) for aws migration hub.
  name: Amazon Migration Hub AWS Migration Hub API
  phrasing_intents:
  - id: AssociateCreatedArtifact
    intent: Associate a created artifact with a migration task
    question: How does a migration tool link a new AMI or EC2 instance to a migration task?
  - id: DisassociateCreatedArtifact
    intent: Disassociate a created artifact from a migration task
    question: How do I unlink a created AMI from a migration task?
  - id: ListCreatedArtifacts
    intent: List artifacts created by a migration task
    question: Which AMIs or EC2 instances did a migration tool create for a task?
  - id: AssociateDiscoveredResource
    intent: Associate a discovered resource with a migration task
    question: How do I link a discovered server to a migration task?
  - id: DisassociateDiscoveredResource
    intent: Disassociate a discovered resource from a migration task
    question: How do I unlink a discovered resource from a migration task?
  - id: ListDiscoveredResources
    intent: List discovered resources for a migration task
    question: Which discovered resources are linked to a migration task?
  - id: CreateProgressUpdateStream
    intent: Create a progress update stream
    question: How do I create a progress update stream for my migration tool?
  - id: DeleteProgressUpdateStream
    intent: Delete a progress update stream
    question: How do I delete a progress update stream and its tasks?
  phrasing_ops: 17
  slug: amazon-migration-hub-aws-migration-hub-api
- baseURL: http://mgh.{region}.amazonaws.com
  baseurl_source: declared
  description: The Migration Hub Operations API from Amazon Migration Hub — 1 operation(s) for migration hub operations.
  name: Amazon Migration Hub Migration Hub Operations API
  phrasing_intents:
  - id: NotifyApplicationState
    intent: Notify an application's migration state
    question: How do I tell Migration Hub that an application is still in progress?
  - id: NotifyMigrationTaskState
    intent: Report a migration task's progress
    question: How do I report progress on a migration task to Migration Hub?
  - id: ListMigrationTaskUpdates
    intent: List a migration task's progress updates
    question: What progress updates have been sent for a migration task?
  - id: ListEnvironmentVpcs
    intent: List VPCs in a Refactor Spaces environment
    question: Which VPCs belong to a Refactor Spaces environment?
  - id: GetHomeRegion
    intent: Get my account's Migration Hub home region
    question: Which region is my account set as the home region for Migration Hub?
  - id: StartWorkflow
    intent: Start a migration workflow
    question: How do I kick off a migration workflow?
  - id: StopWorkflow
    intent: Stop an ongoing migration workflow
    question: How do I halt a migration workflow that is still running?
  - id: ListWorkflows
    intent: List migration workflows
    question: What migration workflows are available?
  phrasing_ops: 41
  slug: amazon-migration-hub-operations-api
- baseURL: http://mgh.{region}.amazonaws.com
  baseurl_source: declared
  description: The Migration Hub Source Resource API from Amazon Migration Hub — 3 operation(s) for migration hub source resource.
  name: Amazon Migration Hub Migration Hub Source Resource API
  phrasing_intents:
  - id: AssociateSourceResource
    intent: Associate a source resource with a migration task
    question: How do I link a source server or application to a migration task?
  - id: DisassociateSourceResource
    intent: Remove a source resource from a migration task
    question: How do I unlink a source resource from a migration task?
  - id: ListSourceResources
    intent: List source resources on a migration task
    question: Which source resources are linked to a migration task?
  phrasing_ops: 3
  slug: amazon-migration-hub-source-resource-api
- baseURL: http://mgh.{region}.amazonaws.com
  baseurl_source: declared
  description: The Migration Hub Applications API from Amazon Migration Hub — 2 operation(s) for migration hub applications.
  name: Amazon Migration Hub Migration Hub Applications API
  phrasing_intents:
  - id: CreateApplication
    intent: Create a Refactor Spaces application
    question: How do I create a Refactor Spaces application in an environment?
  - id: ListApplications
    intent: List Refactor Spaces applications in an environment
    question: Which Refactor Spaces applications exist in my environment?
  - id: DeleteApplication
    intent: Delete a Refactor Spaces application
    question: How do I delete a Refactor Spaces application?
  - id: GetApplication
    intent: Get a Refactor Spaces application
    question: What proxy type and VPC does a Refactor Spaces application use?
  phrasing_ops: 4
  slug: amazon-migration-hub-applications-api
- baseURL: http://mgh.{region}.amazonaws.com
  baseurl_source: declared
  description: The Migration Hub Environments API from Amazon Migration Hub — 2 operation(s) for migration hub environments.
  name: Amazon Migration Hub Migration Hub Environments API
  phrasing_intents:
  - id: CreateEnvironment
    intent: Create a Refactor Spaces environment
    question: How do I create a Refactor Spaces environment?
  - id: ListEnvironments
    intent: List Refactor Spaces environments
    question: Which Refactor Spaces environments do I own or share?
  - id: DeleteEnvironment
    intent: Delete a Refactor Spaces environment
    question: How do I delete a Refactor Spaces environment?
  - id: GetEnvironment
    intent: Get a Refactor Spaces environment
    question: What are the details of one Refactor Spaces environment?
  phrasing_ops: 4
  slug: amazon-migration-hub-environments-api
- baseURL: http://mgh.{region}.amazonaws.com
  baseurl_source: declared
  description: The Migration Hub Home Region Control API from Amazon Migration Hub — 3 operation(s) for migration hub home region control.
  name: Amazon Migration Hub Migration Hub Home Region Control API
  phrasing_intents:
  - id: CreateHomeRegionControl
    intent: Set the home region for the account
    question: How do I choose which region is my account's home region?
  - id: DeleteHomeRegionControl
    intent: Delete the home region control
    question: How do I remove the home region configuration from my account?
  - id: DescribeHomeRegionControls
    intent: Describe home region controls
    question: Which home region control does my account have?
  phrasing_ops: 3
  slug: amazon-migration-hub-home-region-control-api
- baseURL: http://mgh.{region}.amazonaws.com
  baseurl_source: declared
  description: The Migration Hub Migrationworkflow API from Amazon Migration Hub — 2 operation(s) for migration hub migrationworkflow.
  name: Amazon Migration Hub Migration Hub Migrationworkflow API
  phrasing_intents:
  - id: CreateWorkflow
    intent: Create a migration workflow
    question: How do I orchestrate a migration with a template in Migration Hub?
  - id: GetWorkflow
    intent: Get a migration workflow
    question: What input parameters and status does a workflow have?
  - id: UpdateWorkflow
    intent: Update a migration workflow
    question: Can I change the input parameters of a workflow I already created?
  - id: DeleteWorkflow
    intent: Delete a migration workflow
    question: How do I delete a migration workflow?
  - id: ListWorkflows
    intent: List migration workflows
    question: Which migration workflows exist for a given template?
  phrasing_ops: 5
  slug: amazon-migration-hub-migrationworkflow-api
- baseURL: http://mgh.{region}.amazonaws.com
  baseurl_source: declared
  description: The Migration Hub Routes API from Amazon Migration Hub — 2 operation(s) for migration hub routes.
  name: Amazon Migration Hub Migration Hub Routes API
  phrasing_intents:
  - id: CreateRoute
    intent: Create a Refactor Spaces route
    question: How do I send traffic to a service in a Refactor Spaces application?
  - id: ListRoutes
    intent: List Refactor Spaces routes in an application
    question: Which Refactor Spaces routes are configured in my application?
  - id: DeleteRoute
    intent: Delete a Refactor Spaces route
    question: How do I remove a Refactor Spaces route from an application?
  - id: GetRoute
    intent: Get a Refactor Spaces route
    question: What service does a particular Refactor Spaces route point to?
  - id: UpdateRoute
    intent: Activate or deactivate a Refactor Spaces route
    question: How do I turn a Refactor Spaces route on or off?
  phrasing_ops: 5
  slug: amazon-migration-hub-routes-api
- baseURL: http://mgh.{region}.amazonaws.com
  baseurl_source: declared
  description: The Migration Hub Services API from Amazon Migration Hub — 2 operation(s) for migration hub services.
  name: Amazon Migration Hub Migration Hub Services API
  phrasing_intents:
  - id: CreateService
    intent: Create a Refactor Spaces service
    question: How do I create a Refactor Spaces service with a VPC endpoint?
  - id: ListServices
    intent: List Refactor Spaces services in an application
    question: Which Refactor Spaces services are in my application?
  - id: DeleteService
    intent: Delete a Refactor Spaces service
    question: How do I delete a Refactor Spaces service?
  - id: GetService
    intent: Get a Refactor Spaces service
    question: What endpoint type does a Refactor Spaces service have?
  phrasing_ops: 4
  slug: amazon-migration-hub-services-api
- baseURL: http://mgh.{region}.amazonaws.com
  baseurl_source: declared
  description: The Migration Hub Tags API from Amazon Migration Hub — 2 operation(s) for migration hub tags.
  name: Amazon Migration Hub Migration Hub Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Migration Hub resource
    question: What tags are attached to my Migration Hub resource?
  - id: TagResource
    intent: Tag a Migration Hub resource
    question: How do I tag a Migration Hub resource with key-value pairs?
  - id: UntagResource
    intent: Remove tags from a Migration Hub resource
    question: How do I remove tags from a Migration Hub resource?
  - id: ListTagsForResource
    intent: List the tags on a resource
    question: Which labels are currently applied to my Migration Hub resource?
  - id: TagResource
    intent: Add tags to a resource
    question: How do I attach key:value labels to a Migration Hub resource?
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove a tag from a Migration Hub resource?
  phrasing_ops: 6
  slug: amazon-migration-hub-tags-api
- baseURL: http://mgh.{region}.amazonaws.com
  baseurl_source: declared
  description: The Migration Hub Template API from Amazon Migration Hub — 2 operation(s) for migration hub template.
  name: Amazon Migration Hub Migration Hub Template API
  phrasing_intents:
  - id: CreateTemplate
    intent: Create a migration workflow template
    question: How do I define a reusable workflow for migrating applications?
  - id: UpdateTemplate
    intent: Update a migration workflow template
    question: How do I rename or redescribe an existing migration template?
  - id: DeleteTemplate
    intent: Delete a migration workflow template
    question: How do I remove a migration workflow template I no longer use?
  phrasing_ops: 3
  slug: amazon-migration-hub-template-api
- baseURL: http://mgh.{region}.amazonaws.com
  baseurl_source: declared
  description: The Migration Hub Workflowstep API from Amazon Migration Hub — 2 operation(s) for migration hub workflowstep.
  name: Amazon Migration Hub Migration Hub Workflowstep API
  phrasing_intents:
  - id: CreateWorkflowStep
    intent: Add a step to a migration workflow
    question: How do I add a new step to a migration workflow?
  - id: GetWorkflowStep
    intent: Get a step in a migration workflow
    question: What action type and status does a particular workflow step have?
  - id: UpdateWorkflowStep
    intent: Update a step in a migration workflow
    question: How do I change the status of a workflow step?
  - id: DeleteWorkflowStep
    intent: Delete a step from a migration workflow
    question: How do I remove a step from a migration workflow?
  - id: ListWorkflowSteps
    intent: List steps in a workflow step group
    question: Which steps are in a particular step group of a workflow?
  phrasing_ops: 5
  slug: amazon-migration-hub-workflowstep-api
- baseURL: http://mgh.{region}.amazonaws.com
  baseurl_source: declared
  description: The Migration Hub Workflowstepgroup API from Amazon Migration Hub — 1 operation(s) for migration hub workflowstepgroup.
  name: Amazon Migration Hub Migration Hub Workflowstepgroup API
  phrasing_intents:
  - id: CreateWorkflowStepGroup
    intent: Add a step group to a workflow
    question: How do I add a step to a migration workflow?
  - id: ListWorkflowStepGroups
    intent: List step groups in a migration workflow
    question: What steps are in a migration workflow?
  - id: GetWorkflowStepGroup
    intent: Get a step group in a workflow
    question: What steps make up a workflow?
  - id: UpdateWorkflowStepGroup
    intent: Update a step group in a workflow
    question: How do I change the name of a step in a workflow?
  - id: DeleteWorkflowStepGroup
    intent: Delete a step group from a workflow
    question: How do I remove a step from a migration workflow?
  phrasing_ops: 5
  slug: amazon-migration-hub-workflowstepgroup-api
- baseURL: http://mgh.{region}.amazonaws.com
  baseurl_source: declared
  description: The Resource Policy API from Amazon Migration Hub — 2 operation(s) for resource policy.
  name: Amazon Migration Hub Resource Policy API
  phrasing_intents:
  - id: DeleteResourcePolicy
    intent: Delete the resource policy on an environment
    question: How do I remove the resource policy from an environment?
  - id: GetResourcePolicy
    intent: Get the resource policy on an environment
    question: What resource-based permission policy is set on my Refactor Spaces environment?
  - id: PutResourcePolicy
    intent: Attach a resource policy to an environment
    question: How do I attach a resource-based permission policy to a Refactor Spaces environment?
  phrasing_ops: 3
  slug: amazon-migration-hub-resource-policy-api
artifact_total: 392
collections:
- collection_type: postman
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact API'
  slug: postman-amazon-migration-hub-x-amz-target-awsmigrationhub-associatecreatedartifact-api
- collection_type: postman
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateDiscoveredResource API'
  slug: postman-amazon-migration-hub-x-amz-target-awsmigrationhub-associatediscoveredresource-api
- collection_type: postman
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.CreateProgressUpdateStream API'
  slug: postman-amazon-migration-hub-x-amz-target-awsmigrationhub-createprogressupdatestream-api
- collection_type: postman
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.DeleteProgressUpdateStream API'
  slug: postman-amazon-migration-hub-x-amz-target-awsmigrationhub-deleteprogressupdatestream-api
- collection_type: postman
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.DescribeApplicationState API'
  slug: postman-amazon-migration-hub-x-amz-target-awsmigrationhub-describeapplicationstate-api
- collection_type: postman
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.DescribeMigrationTask API'
  slug: postman-amazon-migration-hub-x-amz-target-awsmigrationhub-describemigrationtask-api
- collection_type: postman
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.DisassociateCreatedArtifact API'
  slug: postman-amazon-migration-hub-x-amz-target-awsmigrationhub-disassociatecreatedartifact-api
- collection_type: postman
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.DisassociateDiscoveredResource API'
  slug: postman-amazon-migration-hub-x-amz-target-awsmigrationhub-disassociatediscoveredresource-api
- collection_type: postman
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.ImportMigrationTask API'
  slug: postman-amazon-migration-hub-x-amz-target-awsmigrationhub-importmigrationtask-api
- collection_type: postman
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.ListApplicationStates API'
  slug: postman-amazon-migration-hub-x-amz-target-awsmigrationhub-listapplicationstates-api
- collection_type: postman
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.ListCreatedArtifacts API'
  slug: postman-amazon-migration-hub-x-amz-target-awsmigrationhub-listcreatedartifacts-api
- collection_type: postman
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.ListDiscoveredResources API'
  slug: postman-amazon-migration-hub-x-amz-target-awsmigrationhub-listdiscoveredresources-api
- collection_type: postman
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.ListMigrationTasks API'
  slug: postman-amazon-migration-hub-x-amz-target-awsmigrationhub-listmigrationtasks-api
- collection_type: postman
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.ListProgressUpdateStreams API'
  slug: postman-amazon-migration-hub-x-amz-target-awsmigrationhub-listprogressupdatestreams-api
- collection_type: postman
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.NotifyApplicationState API'
  slug: postman-amazon-migration-hub-x-amz-target-awsmigrationhub-notifyapplicationstate-api
- collection_type: postman
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.NotifyMigrationTaskState API'
  slug: postman-amazon-migration-hub-x-amz-target-awsmigrationhub-notifymigrationtaskstate-api
- collection_type: postman
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.PutResourceAttributes API'
  slug: postman-amazon-migration-hub-x-amz-target-awsmigrationhub-putresourceattributes-api
- collection_type: open
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact API'
  slug: open-amazon-migration-hub-x-amz-target-awsmigrationhub-associatecreatedartifact-api
- collection_type: open
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateDiscoveredResource API'
  slug: open-amazon-migration-hub-x-amz-target-awsmigrationhub-associatediscoveredresource-api
- collection_type: open
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.CreateProgressUpdateStream API'
  slug: open-amazon-migration-hub-x-amz-target-awsmigrationhub-createprogressupdatestream-api
- collection_type: open
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.DeleteProgressUpdateStream API'
  slug: open-amazon-migration-hub-x-amz-target-awsmigrationhub-deleteprogressupdatestream-api
- collection_type: open
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.DescribeApplicationState API'
  slug: open-amazon-migration-hub-x-amz-target-awsmigrationhub-describeapplicationstate-api
- collection_type: open
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.DescribeMigrationTask API'
  slug: open-amazon-migration-hub-x-amz-target-awsmigrationhub-describemigrationtask-api
- collection_type: open
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.DisassociateCreatedArtifact API'
  slug: open-amazon-migration-hub-x-amz-target-awsmigrationhub-disassociatecreatedartifact-api
- collection_type: open
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.DisassociateDiscoveredResource API'
  slug: open-amazon-migration-hub-x-amz-target-awsmigrationhub-disassociatediscoveredresource-api
- collection_type: open
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.ImportMigrationTask API'
  slug: open-amazon-migration-hub-x-amz-target-awsmigrationhub-importmigrationtask-api
- collection_type: open
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.ListApplicationStates API'
  slug: open-amazon-migration-hub-x-amz-target-awsmigrationhub-listapplicationstates-api
- collection_type: open
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.ListCreatedArtifacts API'
  slug: open-amazon-migration-hub-x-amz-target-awsmigrationhub-listcreatedartifacts-api
- collection_type: open
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.ListDiscoveredResources API'
  slug: open-amazon-migration-hub-x-amz-target-awsmigrationhub-listdiscoveredresources-api
- collection_type: open
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.ListMigrationTasks API'
  slug: open-amazon-migration-hub-x-amz-target-awsmigrationhub-listmigrationtasks-api
- collection_type: open
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.ListProgressUpdateStreams API'
  slug: open-amazon-migration-hub-x-amz-target-awsmigrationhub-listprogressupdatestreams-api
- collection_type: open
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.NotifyApplicationState API'
  slug: open-amazon-migration-hub-x-amz-target-awsmigrationhub-notifyapplicationstate-api
- collection_type: open
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.NotifyMigrationTaskState API'
  slug: open-amazon-migration-hub-x-amz-target-awsmigrationhub-notifymigrationtaskstate-api
- collection_type: open
  name: 'AWS Migration Hub #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.AssociateCreatedArtifact #X Amz Target=AWSMigrationHub.PutResourceAttributes API'
  slug: open-amazon-migration-hub-x-amz-target-awsmigrationhub-putresourceattributes-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-migration-hub/rules/amazon-migration-hub-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-migration-hub-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-migration-hub/rules/amazon-migration-hub-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-migration-hub-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-migration-hub/rules/amazon-migration-hub-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-migration-hub-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-migration-hub/json-ld/amazon-migration-hub-migration-hub-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-migration-hub-migration-hub-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-migration-hub/json-ld/amazon-migration-hub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-migration-hub-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-migration-hub/vocabulary/amazon-migration-hub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-migration-hub-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-migration-hub/data-model/amazon-migration-hub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-migration-hub-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-migration-hub/cli/amazon-migration-hub-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-migration-hub-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/amazonvrp
- group: design
  href: https://artifacts.apis.io/amazon-migration-hub/errors/amazon-migration-hub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-migration-hub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-migration-hub/conformance/amazon-migration-hub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-migration-hub-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-migration-hub/llms/amazon-migration-hub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-migration-hub-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-migration-hub/well-known/amazon-migration-hub-aws-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-migration-hub-aws-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-migration-hub/well-known/amazon-migration-hub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-migration-hub-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-migration-hub/hosts/amazon-migration-hub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-migration-hub-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-migration-hub/vendors/amazon-migration-hub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-migration-hub-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-migration-hub/plans/amazon-migration-hub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-migration-hub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-migration-hub/rate-limits/amazon-migration-hub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-migration-hub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-migration-hub/finops/amazon-migration-hub-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-migration-hub-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-migration-hub/capabilities/amazon-migration-hub-capability-edges.yml
  title: Amazon Migration Hub Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-migration-hub-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://docs.aws.amazon.com/migrationhub/latest/ug/whatishub.html
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-migration-hub/overview
- group: agent
  href: https://artifacts.apis.io/amazon-migration-hub/agentic-access/amazon-migration-hub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-migration-hub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-migration-hub/security/amazon-migration-hub-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-migration-hub-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-migration-hub/security/amazon-migration-hub-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-migration-hub-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-migration-hub/security/amazon-migration-hub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-migration-hub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-migration-hub/authentication/amazon-migration-hub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-migration-hub-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/migration-hub/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/migration-hub/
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
  url: https://aws.amazon.com/blogs/media/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-migration-hub/rules/amazon-migration-hub-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-migration-hub-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-migration-hub/vocabulary/amazon-migration-hub-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-migration-hub-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-migration-hub/terms/amazon-migration-hub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-migration-hub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-migration-hub/privacy/amazon-migration-hub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-migration-hub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-migration-hub/compliance/amazon-migration-hub-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-migration-hub-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-migration-hub/eligibility/amazon-migration-hub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-migration-hub-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-migration-hub/ai-preferences/amazon-migration-hub-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-migration-hub-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-migration-hub/data-license/amazon-migration-hub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-migration-hub-data-license.yml
created: '2026-03-16'
description: AWS Migration Hub provides a single location to track the progress of application migrations across multiple AWS and partner solutions, giving visibility into migration progress and enabling the use of other AWS migration tools.
examples:
- key_count: 0
  name: Migration Hub Api Application Id Example
  slug: migration-hub-api-application-id-example
- key_count: 0
  name: Migration Hub Api Application Ids Example
  slug: migration-hub-api-application-ids-example
- key_count: 3
  name: Migration Hub Api Application State Example
  slug: migration-hub-api-application-state-example
- key_count: 0
  name: Migration Hub Api Application State List Example
  slug: migration-hub-api-application-state-list-example
- key_count: 0
  name: Migration Hub Api Application Status Example
  slug: migration-hub-api-application-status-example
- key_count: 4
  name: Migration Hub Api Associate Created Artifact Request Example
  slug: migration-hub-api-associate-created-artifact-request-example
- key_count: 0
  name: Migration Hub Api Associate Created Artifact Result Example
  slug: migration-hub-api-associate-created-artifact-result-example
- key_count: 4
  name: Migration Hub Api Associate Discovered Resource Request Example
  slug: migration-hub-api-associate-discovered-resource-request-example
- key_count: 0
  name: Migration Hub Api Associate Discovered Resource Result Example
  slug: migration-hub-api-associate-discovered-resource-result-example
- key_count: 0
  name: Migration Hub Api Configuration Id Example
  slug: migration-hub-api-configuration-id-example
- key_count: 2
  name: Migration Hub Api Create Progress Update Stream Request Example
  slug: migration-hub-api-create-progress-update-stream-request-example
- key_count: 0
  name: Migration Hub Api Create Progress Update Stream Result Example
  slug: migration-hub-api-create-progress-update-stream-result-example
- key_count: 0
  name: Migration Hub Api Created Artifact Description Example
  slug: migration-hub-api-created-artifact-description-example
- key_count: 2
  name: Migration Hub Api Created Artifact Example
  slug: migration-hub-api-created-artifact-example
- key_count: 0
  name: Migration Hub Api Created Artifact List Example
  slug: migration-hub-api-created-artifact-list-example
- key_count: 0
  name: Migration Hub Api Created Artifact Name Example
  slug: migration-hub-api-created-artifact-name-example
- key_count: 2
  name: Migration Hub Api Delete Progress Update Stream Request Example
  slug: migration-hub-api-delete-progress-update-stream-request-example
- key_count: 0
  name: Migration Hub Api Delete Progress Update Stream Result Example
  slug: migration-hub-api-delete-progress-update-stream-result-example
- key_count: 1
  name: Migration Hub Api Describe Application State Request Example
  slug: migration-hub-api-describe-application-state-request-example
- key_count: 2
  name: Migration Hub Api Describe Application State Result Example
  slug: migration-hub-api-describe-application-state-result-example
- key_count: 2
  name: Migration Hub Api Describe Migration Task Request Example
  slug: migration-hub-api-describe-migration-task-request-example
- key_count: 1
  name: Migration Hub Api Describe Migration Task Result Example
  slug: migration-hub-api-describe-migration-task-result-example
- key_count: 4
  name: Migration Hub Api Disassociate Created Artifact Request Example
  slug: migration-hub-api-disassociate-created-artifact-request-example
- key_count: 0
  name: Migration Hub Api Disassociate Created Artifact Result Example
  slug: migration-hub-api-disassociate-created-artifact-result-example
- key_count: 4
  name: Migration Hub Api Disassociate Discovered Resource Request Example
  slug: migration-hub-api-disassociate-discovered-resource-request-example
- key_count: 0
  name: Migration Hub Api Disassociate Discovered Resource Result Example
  slug: migration-hub-api-disassociate-discovered-resource-result-example
- key_count: 0
  name: Migration Hub Api Discovered Resource Description Example
  slug: migration-hub-api-discovered-resource-description-example
- key_count: 2
  name: Migration Hub Api Discovered Resource Example
  slug: migration-hub-api-discovered-resource-example
- key_count: 0
  name: Migration Hub Api Discovered Resource List Example
  slug: migration-hub-api-discovered-resource-list-example
- key_count: 0
  name: Migration Hub Api Dry Run Example
  slug: migration-hub-api-dry-run-example
- key_count: 0
  name: Migration Hub Api Dry Run Operation Example
  slug: migration-hub-api-dry-run-operation-example
- key_count: 0
  name: Migration Hub Api Home Region Not Set Exception Example
  slug: migration-hub-api-home-region-not-set-exception-example
- key_count: 3
  name: Migration Hub Api Import Migration Task Request Example
  slug: migration-hub-api-import-migration-task-request-example
- key_count: 0
  name: Migration Hub Api Import Migration Task Result Example
  slug: migration-hub-api-import-migration-task-result-example
- key_count: 0
  name: Migration Hub Api Internal Server Error Example
  slug: migration-hub-api-internal-server-error-example
- key_count: 0
  name: Migration Hub Api Invalid Input Exception Example
  slug: migration-hub-api-invalid-input-exception-example
- key_count: 0
  name: Migration Hub Api Latest Resource Attribute List Example
  slug: migration-hub-api-latest-resource-attribute-list-example
- key_count: 3
  name: Migration Hub Api List Application States Request Example
  slug: migration-hub-api-list-application-states-request-example
- key_count: 2
  name: Migration Hub Api List Application States Result Example
  slug: migration-hub-api-list-application-states-result-example
- key_count: 4
  name: Migration Hub Api List Created Artifacts Request Example
  slug: migration-hub-api-list-created-artifacts-request-example
- key_count: 2
  name: Migration Hub Api List Created Artifacts Result Example
  slug: migration-hub-api-list-created-artifacts-result-example
- key_count: 4
  name: Migration Hub Api List Discovered Resources Request Example
  slug: migration-hub-api-list-discovered-resources-request-example
- key_count: 2
  name: Migration Hub Api List Discovered Resources Result Example
  slug: migration-hub-api-list-discovered-resources-result-example
- key_count: 3
  name: Migration Hub Api List Migration Tasks Request Example
  slug: migration-hub-api-list-migration-tasks-request-example
- key_count: 2
  name: Migration Hub Api List Migration Tasks Result Example
  slug: migration-hub-api-list-migration-tasks-result-example
- key_count: 2
  name: Migration Hub Api List Progress Update Streams Request Example
  slug: migration-hub-api-list-progress-update-streams-request-example
- key_count: 2
  name: Migration Hub Api List Progress Update Streams Result Example
  slug: migration-hub-api-list-progress-update-streams-result-example
- key_count: 0
  name: Migration Hub Api Max Results Created Artifacts Example
  slug: migration-hub-api-max-results-created-artifacts-example
- key_count: 0
  name: Migration Hub Api Max Results Example
  slug: migration-hub-api-max-results-example
- key_count: 0
  name: Migration Hub Api Max Results Resources Example
  slug: migration-hub-api-max-results-resources-example
- key_count: 5
  name: Migration Hub Api Migration Task Example
  slug: migration-hub-api-migration-task-example
- key_count: 0
  name: Migration Hub Api Migration Task Name Example
  slug: migration-hub-api-migration-task-name-example
- key_count: 6
  name: Migration Hub Api Migration Task Summary Example
  slug: migration-hub-api-migration-task-summary-example
- key_count: 0
  name: Migration Hub Api Migration Task Summary List Example
  slug: migration-hub-api-migration-task-summary-list-example
- key_count: 0
  name: Migration Hub Api Next Update Seconds Example
  slug: migration-hub-api-next-update-seconds-example
- key_count: 4
  name: Migration Hub Api Notify Application State Request Example
  slug: migration-hub-api-notify-application-state-request-example
- key_count: 0
  name: Migration Hub Api Notify Application State Result Example
  slug: migration-hub-api-notify-application-state-result-example
- key_count: 6
  name: Migration Hub Api Notify Migration Task State Request Example
  slug: migration-hub-api-notify-migration-task-state-request-example
- key_count: 0
  name: Migration Hub Api Notify Migration Task State Result Example
  slug: migration-hub-api-notify-migration-task-state-result-example
- key_count: 0
  name: Migration Hub Api Policy Error Exception Example
  slug: migration-hub-api-policy-error-exception-example
- key_count: 0
  name: Migration Hub Api Progress Percent Example
  slug: migration-hub-api-progress-percent-example
- key_count: 0
  name: Migration Hub Api Progress Update Stream Example
  slug: migration-hub-api-progress-update-stream-example
- key_count: 1
  name: Migration Hub Api Progress Update Stream Summary Example
  slug: migration-hub-api-progress-update-stream-summary-example
- key_count: 0
  name: Migration Hub Api Progress Update Stream Summary List Example
  slug: migration-hub-api-progress-update-stream-summary-list-example
- key_count: 4
  name: Migration Hub Api Put Resource Attributes Request Example
  slug: migration-hub-api-put-resource-attributes-request-example
- key_count: 0
  name: Migration Hub Api Put Resource Attributes Result Example
  slug: migration-hub-api-put-resource-attributes-result-example
- key_count: 2
  name: Migration Hub Api Resource Attribute Example
  slug: migration-hub-api-resource-attribute-example
- key_count: 0
  name: Migration Hub Api Resource Attribute List Example
  slug: migration-hub-api-resource-attribute-list-example
- key_count: 0
  name: Migration Hub Api Resource Attribute Type Example
  slug: migration-hub-api-resource-attribute-type-example
- key_count: 0
  name: Migration Hub Api Resource Attribute Value Example
  slug: migration-hub-api-resource-attribute-value-example
- key_count: 0
  name: Migration Hub Api Resource Name Example
  slug: migration-hub-api-resource-name-example
- key_count: 0
  name: Migration Hub Api Resource Not Found Exception Example
  slug: migration-hub-api-resource-not-found-exception-example
- key_count: 0
  name: Migration Hub Api Status Detail Example
  slug: migration-hub-api-status-detail-example
- key_count: 0
  name: Migration Hub Api Status Example
  slug: migration-hub-api-status-example
- key_count: 3
  name: Migration Hub Api Task Example
  slug: migration-hub-api-task-example
- key_count: 0
  name: Migration Hub Api Token Example
  slug: migration-hub-api-token-example
- key_count: 0
  name: Migration Hub Api Unauthorized Operation Example
  slug: migration-hub-api-unauthorized-operation-example
- key_count: 0
  name: Migration Hub Api Update Date Time Example
  slug: migration-hub-api-update-date-time-example
features:
- description: Track migration progress across multiple applications and migration tools from a single console.
  name: Centralized Migration Tracking
- description: Integrate with AWS Database Migration Service, Server Migration Service, and partner tools.
  name: Multi-Tool Integration
- description: Discover on-premises servers and dependencies to plan migrations effectively.
  name: Application Discovery
- description: Receive real-time updates on task progress and resource migration status.
  name: Migration Status Notifications
- description: Associate discovered resources with migration tasks for tracking.
  name: Resource Association
finops:
- has_sources: false
  method: generated
  name: Amazon Migration Hub Finops
  primary_unit: request
  service_category: API
  slug: amazon-migration-hub-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-migration-hub.png
integrations:
- description: Track SMS migration job progress in Migration Hub.
  name: AWS Server Migration Service
- description: Monitor DMS database migration tasks from Migration Hub.
  name: AWS Database Migration Service
- description: Import discovery data to identify and plan server migrations.
  name: AWS Application Discovery Service
- description: Track CloudFormation stack deployments as migration tasks.
  name: AWS CloudFormation
json_schemas:
- name: AssociateSourceResourceRequest
  property_count: 4
  slug: amazon-migration-hub-associate-source-resource-request
- name: AssociateSourceResourceResult
  property_count: 0
  slug: amazon-migration-hub-associate-source-resource-result
- name: CreateApplicationRequest
  property_count: 7
  slug: amazon-migration-hub-create-application-request
- name: CreateApplicationResponse
  property_count: 13
  slug: amazon-migration-hub-create-application-response
- name: CreateEnvironmentRequest
  property_count: 5
  slug: amazon-migration-hub-create-environment-request
- name: CreateEnvironmentResponse
  property_count: 10
  slug: amazon-migration-hub-create-environment-response
- name: CreateHomeRegionControlRequest
  property_count: 3
  slug: amazon-migration-hub-create-home-region-control-request
- name: CreateHomeRegionControlResult
  property_count: 1
  slug: amazon-migration-hub-create-home-region-control-result
- name: CreateMigrationWorkflowRequest
  property_count: 7
  slug: amazon-migration-hub-create-migration-workflow-request
- name: CreateMigrationWorkflowResponse
  property_count: 11
  slug: amazon-migration-hub-create-migration-workflow-response
- name: CreateRouteRequest
  property_count: 8
  slug: amazon-migration-hub-create-route-request
- name: CreateRouteResponse
  property_count: 12
  slug: amazon-migration-hub-create-route-response
- name: CreateServiceRequest
  property_count: 10
  slug: amazon-migration-hub-create-service-request
- name: CreateServiceResponse
  property_count: 16
  slug: amazon-migration-hub-create-service-response
- name: CreateTemplateRequest
  property_count: 5
  slug: amazon-migration-hub-create-template-request
- name: CreateTemplateResponse
  property_count: 3
  slug: amazon-migration-hub-create-template-response
- name: CreateWorkflowStepRequest
  property_count: 10
  slug: amazon-migration-hub-create-workflow-step-request
- name: CreateWorkflowStepResponse
  property_count: 4
  slug: amazon-migration-hub-create-workflow-step-response
- name: DeleteApplicationResponse
  property_count: 6
  slug: amazon-migration-hub-delete-application-response
- name: DeleteEnvironmentResponse
  property_count: 5
  slug: amazon-migration-hub-delete-environment-response
- name: DeleteHomeRegionControlRequest
  property_count: 1
  slug: amazon-migration-hub-delete-home-region-control-request
- name: DeleteHomeRegionControlResult
  property_count: 0
  slug: amazon-migration-hub-delete-home-region-control-result
- name: DeleteMigrationWorkflowResponse
  property_count: 3
  slug: amazon-migration-hub-delete-migration-workflow-response
- name: DeleteResourcePolicyRequest
  property_count: 1
  slug: amazon-migration-hub-delete-resource-policy-request
- name: DeleteResourcePolicyResponse
  property_count: 0
  slug: amazon-migration-hub-delete-resource-policy-response
- name: DeleteRouteResponse
  property_count: 6
  slug: amazon-migration-hub-delete-route-response
- name: DeleteServiceRequest
  property_count: 3
  slug: amazon-migration-hub-delete-service-request
- name: DeleteServiceResponse
  property_count: 7
  slug: amazon-migration-hub-delete-service-response
- name: DeleteTemplateRequest
  property_count: 1
  slug: amazon-migration-hub-delete-template-request
- name: DeleteTemplateResponse
  property_count: 0
  slug: amazon-migration-hub-delete-template-response
- name: DeleteWorkflowStepGroupRequest
  property_count: 2
  slug: amazon-migration-hub-delete-workflow-step-group-request
- name: DeleteWorkflowStepGroupResponse
  property_count: 0
  slug: amazon-migration-hub-delete-workflow-step-group-response
- name: DeleteWorkflowStepRequest
  property_count: 3
  slug: amazon-migration-hub-delete-workflow-step-request
- name: DescribeHomeRegionControlsRequest
  property_count: 5
  slug: amazon-migration-hub-describe-home-region-controls-request
- name: DescribeHomeRegionControlsResult
  property_count: 2
  slug: amazon-migration-hub-describe-home-region-controls-result
- name: DisassociateCreatedArtifactRequest
  property_count: 4
  slug: amazon-migration-hub-disassociate-created-artifact-request
- name: DisassociateDiscoveredResourceRequest
  property_count: 4
  slug: amazon-migration-hub-disassociate-discovered-resource-request
- name: DisassociateSourceResourceRequest
  property_count: 4
  slug: amazon-migration-hub-disassociate-source-resource-request
- name: DisassociateSourceResourceResult
  property_count: 0
  slug: amazon-migration-hub-disassociate-source-resource-result
- name: GetApplicationResponse
  property_count: 14
  slug: amazon-migration-hub-get-application-response
- name: GetEnvironmentResponse
  property_count: 12
  slug: amazon-migration-hub-get-environment-response
- name: GetImportFileTaskResponse
  property_count: 11
  slug: amazon-migration-hub-get-import-file-task-response
- name: GetMigrationWorkflowResponse
  property_count: 20
  slug: amazon-migration-hub-get-migration-workflow-response
- name: GetMigrationWorkflowTemplateResponse
  property_count: 12
  slug: amazon-migration-hub-get-migration-workflow-template-response
- name: GetResourcePolicyRequest
  property_count: 1
  slug: amazon-migration-hub-get-resource-policy-request
- name: GetResourcePolicyResponse
  property_count: 1
  slug: amazon-migration-hub-get-resource-policy-response
- name: GetRouteResponse
  property_count: 18
  slug: amazon-migration-hub-get-route-response
- name: GetServiceResponse
  property_count: 17
  slug: amazon-migration-hub-get-service-response
- name: GetTemplateStepResponse
  property_count: 11
  slug: amazon-migration-hub-get-template-step-response
- name: GetWorkflowStepGroupRequest
  property_count: 2
  slug: amazon-migration-hub-get-workflow-step-group-request
- name: GetWorkflowStepGroupResponse
  property_count: 12
  slug: amazon-migration-hub-get-workflow-step-group-response
- name: GetWorkflowStepResponse
  property_count: 21
  slug: amazon-migration-hub-get-workflow-step-response
- name: ListApplicationComponentsRequest
  property_count: 6
  slug: amazon-migration-hub-list-application-components-request
- name: ListApplicationsRequest
  property_count: 3
  slug: amazon-migration-hub-list-applications-request
- name: ListApplicationsResponse
  property_count: 2
  slug: amazon-migration-hub-list-applications-response
- name: ListCreatedArtifactsRequest
  property_count: 4
  slug: amazon-migration-hub-list-created-artifacts-request
- name: ListEnvironmentsRequest
  property_count: 2
  slug: amazon-migration-hub-list-environments-request
- name: ListEnvironmentsResponse
  property_count: 2
  slug: amazon-migration-hub-list-environments-response
- name: ListMigrationTaskUpdatesRequest
  property_count: 4
  slug: amazon-migration-hub-list-migration-task-updates-request
- name: ListServersRequest
  property_count: 6
  slug: amazon-migration-hub-list-servers-request
- name: ListServicesRequest
  property_count: 4
  slug: amazon-migration-hub-list-services-request
- name: ListSourceResourcesRequest
  property_count: 4
  slug: amazon-migration-hub-list-source-resources-request
- name: ListSourceResourcesResult
  property_count: 2
  slug: amazon-migration-hub-list-source-resources-result
- name: ListTagsForResourceRequest
  property_count: 1
  slug: amazon-migration-hub-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-migration-hub-list-tags-for-resource-response
- name: MigrationhubOrchestratorTagResourceRequest
  property_count: 2
  slug: amazon-migration-hub-migrationhub-orchestrator-tag-resource-request
- name: MigrationhubOrchestratorUntagResourceRequest
  property_count: 2
  slug: amazon-migration-hub-migrationhub-orchestrator-untag-resource-request
- name: NotifyApplicationStateRequest
  property_count: 4
  slug: amazon-migration-hub-notify-application-state-request
- name: NotifyMigrationTaskStateRequest
  property_count: 6
  slug: amazon-migration-hub-notify-migration-task-state-request
- name: PutResourceAttributesRequest
  property_count: 4
  slug: amazon-migration-hub-put-resource-attributes-request
- name: PutResourcePolicyRequest
  property_count: 2
  slug: amazon-migration-hub-put-resource-policy-request
- name: PutResourcePolicyResponse
  property_count: 0
  slug: amazon-migration-hub-put-resource-policy-response
- name: TagResourceRequest
  property_count: 2
  slug: amazon-migration-hub-tag-resource-request
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-migration-hub-untag-resource-request
- name: UpdateMigrationWorkflowRequest
  property_count: 5
  slug: amazon-migration-hub-update-migration-workflow-request
- name: UpdateMigrationWorkflowResponse
  property_count: 12
  slug: amazon-migration-hub-update-migration-workflow-response
- name: UpdateRouteRequest
  property_count: 4
  slug: amazon-migration-hub-update-route-request
- name: UpdateRouteResponse
  property_count: 6
  slug: amazon-migration-hub-update-route-response
- name: UpdateTemplateRequest
  property_count: 4
  slug: amazon-migration-hub-update-template-request
- name: UpdateTemplateResponse
  property_count: 3
  slug: amazon-migration-hub-update-template-response
- name: UpdateWorkflowStepGroupRequest
  property_count: 6
  slug: amazon-migration-hub-update-workflow-step-group-request
- name: UpdateWorkflowStepGroupResponse
  property_count: 8
  slug: amazon-migration-hub-update-workflow-step-group-response
- name: UpdateWorkflowStepRequest
  property_count: 12
  slug: amazon-migration-hub-update-workflow-step-request
- name: UpdateWorkflowStepResponse
  property_count: 4
  slug: amazon-migration-hub-update-workflow-step-response
- name: ApplicationId
  property_count: 0
  slug: migration-hub-api-application-id
- name: ApplicationIds
  property_count: 0
  slug: migration-hub-api-application-ids
- name: ApplicationStateList
  property_count: 0
  slug: migration-hub-api-application-state-list
- name: ApplicationState
  property_count: 3
  slug: migration-hub-api-application-state
- name: ApplicationStatus
  property_count: 0
  slug: migration-hub-api-application-status
- name: AssociateCreatedArtifactRequest
  property_count: 4
  slug: migration-hub-api-associate-created-artifact-request
- name: AssociateCreatedArtifactResult
  property_count: 0
  slug: migration-hub-api-associate-created-artifact-result
- name: AssociateDiscoveredResourceRequest
  property_count: 4
  slug: migration-hub-api-associate-discovered-resource-request
- name: AssociateDiscoveredResourceResult
  property_count: 0
  slug: migration-hub-api-associate-discovered-resource-result
- name: ConfigurationId
  property_count: 0
  slug: migration-hub-api-configuration-id
- name: CreateProgressUpdateStreamRequest
  property_count: 2
  slug: migration-hub-api-create-progress-update-stream-request
- name: CreateProgressUpdateStreamResult
  property_count: 0
  slug: migration-hub-api-create-progress-update-stream-result
- name: CreatedArtifactDescription
  property_count: 0
  slug: migration-hub-api-created-artifact-description
- name: CreatedArtifactList
  property_count: 0
  slug: migration-hub-api-created-artifact-list
- name: CreatedArtifactName
  property_count: 0
  slug: migration-hub-api-created-artifact-name
- name: CreatedArtifact
  property_count: 2
  slug: migration-hub-api-created-artifact
- name: DeleteProgressUpdateStreamRequest
  property_count: 2
  slug: migration-hub-api-delete-progress-update-stream-request
- name: DeleteProgressUpdateStreamResult
  property_count: 0
  slug: migration-hub-api-delete-progress-update-stream-result
- name: DescribeApplicationStateRequest
  property_count: 1
  slug: migration-hub-api-describe-application-state-request
- name: DescribeApplicationStateResult
  property_count: 2
  slug: migration-hub-api-describe-application-state-result
- name: DescribeMigrationTaskRequest
  property_count: 2
  slug: migration-hub-api-describe-migration-task-request
- name: DescribeMigrationTaskResult
  property_count: 1
  slug: migration-hub-api-describe-migration-task-result
- name: DisassociateCreatedArtifactRequest
  property_count: 4
  slug: migration-hub-api-disassociate-created-artifact-request
- name: DisassociateCreatedArtifactResult
  property_count: 0
  slug: migration-hub-api-disassociate-created-artifact-result
- name: DisassociateDiscoveredResourceRequest
  property_count: 4
  slug: migration-hub-api-disassociate-discovered-resource-request
- name: DisassociateDiscoveredResourceResult
  property_count: 0
  slug: migration-hub-api-disassociate-discovered-resource-result
- name: DiscoveredResourceDescription
  property_count: 0
  slug: migration-hub-api-discovered-resource-description
- name: DiscoveredResourceList
  property_count: 0
  slug: migration-hub-api-discovered-resource-list
- name: DiscoveredResource
  property_count: 2
  slug: migration-hub-api-discovered-resource
- name: DryRunOperation
  property_count: 0
  slug: migration-hub-api-dry-run-operation
- name: DryRun
  property_count: 0
  slug: migration-hub-api-dry-run
- name: HomeRegionNotSetException
  property_count: 0
  slug: migration-hub-api-home-region-not-set-exception
- name: ImportMigrationTaskRequest
  property_count: 3
  slug: migration-hub-api-import-migration-task-request
- name: ImportMigrationTaskResult
  property_count: 0
  slug: migration-hub-api-import-migration-task-result
- name: InternalServerError
  property_count: 0
  slug: migration-hub-api-internal-server-error
- name: InvalidInputException
  property_count: 0
  slug: migration-hub-api-invalid-input-exception
- name: LatestResourceAttributeList
  property_count: 0
  slug: migration-hub-api-latest-resource-attribute-list
- name: ListApplicationStatesRequest
  property_count: 3
  slug: migration-hub-api-list-application-states-request
- name: ListApplicationStatesResult
  property_count: 2
  slug: migration-hub-api-list-application-states-result
- name: ListCreatedArtifactsRequest
  property_count: 4
  slug: migration-hub-api-list-created-artifacts-request
- name: ListCreatedArtifactsResult
  property_count: 2
  slug: migration-hub-api-list-created-artifacts-result
- name: ListDiscoveredResourcesRequest
  property_count: 4
  slug: migration-hub-api-list-discovered-resources-request
- name: ListDiscoveredResourcesResult
  property_count: 2
  slug: migration-hub-api-list-discovered-resources-result
- name: ListMigrationTasksRequest
  property_count: 3
  slug: migration-hub-api-list-migration-tasks-request
- name: ListMigrationTasksResult
  property_count: 2
  slug: migration-hub-api-list-migration-tasks-result
- name: ListProgressUpdateStreamsRequest
  property_count: 2
  slug: migration-hub-api-list-progress-update-streams-request
- name: ListProgressUpdateStreamsResult
  property_count: 2
  slug: migration-hub-api-list-progress-update-streams-result
- name: MaxResultsCreatedArtifacts
  property_count: 0
  slug: migration-hub-api-max-results-created-artifacts
- name: MaxResultsResources
  property_count: 0
  slug: migration-hub-api-max-results-resources
- name: MaxResults
  property_count: 0
  slug: migration-hub-api-max-results
- name: MigrationTaskName
  property_count: 0
  slug: migration-hub-api-migration-task-name
- name: MigrationTask
  property_count: 5
  slug: migration-hub-api-migration-task
- name: MigrationTaskSummaryList
  property_count: 0
  slug: migration-hub-api-migration-task-summary-list
- name: MigrationTaskSummary
  property_count: 6
  slug: migration-hub-api-migration-task-summary
- name: NextUpdateSeconds
  property_count: 0
  slug: migration-hub-api-next-update-seconds
- name: NotifyApplicationStateRequest
  property_count: 4
  slug: migration-hub-api-notify-application-state-request
- name: NotifyApplicationStateResult
  property_count: 0
  slug: migration-hub-api-notify-application-state-result
- name: NotifyMigrationTaskStateRequest
  property_count: 6
  slug: migration-hub-api-notify-migration-task-state-request
- name: NotifyMigrationTaskStateResult
  property_count: 0
  slug: migration-hub-api-notify-migration-task-state-result
- name: PolicyErrorException
  property_count: 0
  slug: migration-hub-api-policy-error-exception
- name: ProgressPercent
  property_count: 0
  slug: migration-hub-api-progress-percent
- name: ProgressUpdateStream
  property_count: 0
  slug: migration-hub-api-progress-update-stream
- name: ProgressUpdateStreamSummaryList
  property_count: 0
  slug: migration-hub-api-progress-update-stream-summary-list
- name: ProgressUpdateStreamSummary
  property_count: 1
  slug: migration-hub-api-progress-update-stream-summary
- name: PutResourceAttributesRequest
  property_count: 4
  slug: migration-hub-api-put-resource-attributes-request
- name: PutResourceAttributesResult
  property_count: 0
  slug: migration-hub-api-put-resource-attributes-result
- name: ResourceAttributeList
  property_count: 0
  slug: migration-hub-api-resource-attribute-list
- name: ResourceAttribute
  property_count: 2
  slug: migration-hub-api-resource-attribute
- name: ResourceAttributeType
  property_count: 0
  slug: migration-hub-api-resource-attribute-type
- name: ResourceAttributeValue
  property_count: 0
  slug: migration-hub-api-resource-attribute-value
- name: ResourceName
  property_count: 0
  slug: migration-hub-api-resource-name
- name: ResourceNotFoundException
  property_count: 0
  slug: migration-hub-api-resource-not-found-exception
- name: StatusDetail
  property_count: 0
  slug: migration-hub-api-status-detail
- name: Status
  property_count: 0
  slug: migration-hub-api-status
- name: Task
  property_count: 3
  slug: migration-hub-api-task
- name: Token
  property_count: 0
  slug: migration-hub-api-token
- name: UnauthorizedOperation
  property_count: 0
  slug: migration-hub-api-unauthorized-operation
- name: UpdateDateTime
  property_count: 0
  slug: migration-hub-api-update-date-time
json_structures:
- name: Migration Hub Api Application Id Structure
  property_count: 0
  slug: migration-hub-api-application-id-structure
- name: Migration Hub Api Application Ids Structure
  property_count: 0
  slug: migration-hub-api-application-ids-structure
- name: Migration Hub Api Application State List Structure
  property_count: 0
  slug: migration-hub-api-application-state-list-structure
- name: Migration Hub Api Application State Structure
  property_count: 3
  slug: migration-hub-api-application-state-structure
- name: Migration Hub Api Application Status Structure
  property_count: 0
  slug: migration-hub-api-application-status-structure
- name: Migration Hub Api Associate Created Artifact Request Structure
  property_count: 4
  slug: migration-hub-api-associate-created-artifact-request-structure
- name: Migration Hub Api Associate Created Artifact Result Structure
  property_count: 0
  slug: migration-hub-api-associate-created-artifact-result-structure
- name: Migration Hub Api Associate Discovered Resource Request Structure
  property_count: 4
  slug: migration-hub-api-associate-discovered-resource-request-structure
- name: Migration Hub Api Associate Discovered Resource Result Structure
  property_count: 0
  slug: migration-hub-api-associate-discovered-resource-result-structure
- name: Migration Hub Api Configuration Id Structure
  property_count: 0
  slug: migration-hub-api-configuration-id-structure
- name: Migration Hub Api Create Progress Update Stream Request Structure
  property_count: 2
  slug: migration-hub-api-create-progress-update-stream-request-structure
- name: Migration Hub Api Create Progress Update Stream Result Structure
  property_count: 0
  slug: migration-hub-api-create-progress-update-stream-result-structure
- name: Migration Hub Api Created Artifact Description Structure
  property_count: 0
  slug: migration-hub-api-created-artifact-description-structure
- name: Migration Hub Api Created Artifact List Structure
  property_count: 0
  slug: migration-hub-api-created-artifact-list-structure
- name: Migration Hub Api Created Artifact Name Structure
  property_count: 0
  slug: migration-hub-api-created-artifact-name-structure
- name: Migration Hub Api Created Artifact Structure
  property_count: 2
  slug: migration-hub-api-created-artifact-structure
- name: Migration Hub Api Delete Progress Update Stream Request Structure
  property_count: 2
  slug: migration-hub-api-delete-progress-update-stream-request-structure
- name: Migration Hub Api Delete Progress Update Stream Result Structure
  property_count: 0
  slug: migration-hub-api-delete-progress-update-stream-result-structure
- name: Migration Hub Api Describe Application State Request Structure
  property_count: 1
  slug: migration-hub-api-describe-application-state-request-structure
- name: Migration Hub Api Describe Application State Result Structure
  property_count: 2
  slug: migration-hub-api-describe-application-state-result-structure
- name: Migration Hub Api Describe Migration Task Request Structure
  property_count: 2
  slug: migration-hub-api-describe-migration-task-request-structure
- name: Migration Hub Api Describe Migration Task Result Structure
  property_count: 1
  slug: migration-hub-api-describe-migration-task-result-structure
- name: Migration Hub Api Disassociate Created Artifact Request Structure
  property_count: 4
  slug: migration-hub-api-disassociate-created-artifact-request-structure
- name: Migration Hub Api Disassociate Created Artifact Result Structure
  property_count: 0
  slug: migration-hub-api-disassociate-created-artifact-result-structure
- name: Migration Hub Api Disassociate Discovered Resource Request Structure
  property_count: 4
  slug: migration-hub-api-disassociate-discovered-resource-request-structure
- name: Migration Hub Api Disassociate Discovered Resource Result Structure
  property_count: 0
  slug: migration-hub-api-disassociate-discovered-resource-result-structure
- name: Migration Hub Api Discovered Resource Description Structure
  property_count: 0
  slug: migration-hub-api-discovered-resource-description-structure
- name: Migration Hub Api Discovered Resource List Structure
  property_count: 0
  slug: migration-hub-api-discovered-resource-list-structure
- name: Migration Hub Api Discovered Resource Structure
  property_count: 2
  slug: migration-hub-api-discovered-resource-structure
- name: Migration Hub Api Dry Run Operation Structure
  property_count: 0
  slug: migration-hub-api-dry-run-operation-structure
- name: Migration Hub Api Dry Run Structure
  property_count: 0
  slug: migration-hub-api-dry-run-structure
- name: Migration Hub Api Home Region Not Set Exception Structure
  property_count: 0
  slug: migration-hub-api-home-region-not-set-exception-structure
- name: Migration Hub Api Import Migration Task Request Structure
  property_count: 3
  slug: migration-hub-api-import-migration-task-request-structure
- name: Migration Hub Api Import Migration Task Result Structure
  property_count: 0
  slug: migration-hub-api-import-migration-task-result-structure
- name: Migration Hub Api Internal Server Error Structure
  property_count: 0
  slug: migration-hub-api-internal-server-error-structure
- name: Migration Hub Api Invalid Input Exception Structure
  property_count: 0
  slug: migration-hub-api-invalid-input-exception-structure
- name: Migration Hub Api Latest Resource Attribute List Structure
  property_count: 0
  slug: migration-hub-api-latest-resource-attribute-list-structure
- name: Migration Hub Api List Application States Request Structure
  property_count: 3
  slug: migration-hub-api-list-application-states-request-structure
- name: Migration Hub Api List Application States Result Structure
  property_count: 2
  slug: migration-hub-api-list-application-states-result-structure
- name: Migration Hub Api List Created Artifacts Request Structure
  property_count: 4
  slug: migration-hub-api-list-created-artifacts-request-structure
- name: Migration Hub Api List Created Artifacts Result Structure
  property_count: 2
  slug: migration-hub-api-list-created-artifacts-result-structure
- name: Migration Hub Api List Discovered Resources Request Structure
  property_count: 4
  slug: migration-hub-api-list-discovered-resources-request-structure
- name: Migration Hub Api List Discovered Resources Result Structure
  property_count: 2
  slug: migration-hub-api-list-discovered-resources-result-structure
- name: Migration Hub Api List Migration Tasks Request Structure
  property_count: 3
  slug: migration-hub-api-list-migration-tasks-request-structure
- name: Migration Hub Api List Migration Tasks Result Structure
  property_count: 2
  slug: migration-hub-api-list-migration-tasks-result-structure
- name: Migration Hub Api List Progress Update Streams Request Structure
  property_count: 2
  slug: migration-hub-api-list-progress-update-streams-request-structure
- name: Migration Hub Api List Progress Update Streams Result Structure
  property_count: 2
  slug: migration-hub-api-list-progress-update-streams-result-structure
- name: Migration Hub Api Max Results Created Artifacts Structure
  property_count: 0
  slug: migration-hub-api-max-results-created-artifacts-structure
- name: Migration Hub Api Max Results Resources Structure
  property_count: 0
  slug: migration-hub-api-max-results-resources-structure
- name: Migration Hub Api Max Results Structure
  property_count: 0
  slug: migration-hub-api-max-results-structure
- name: Migration Hub Api Migration Task Name Structure
  property_count: 0
  slug: migration-hub-api-migration-task-name-structure
- name: Migration Hub Api Migration Task Structure
  property_count: 5
  slug: migration-hub-api-migration-task-structure
- name: Migration Hub Api Migration Task Summary List Structure
  property_count: 0
  slug: migration-hub-api-migration-task-summary-list-structure
- name: Migration Hub Api Migration Task Summary Structure
  property_count: 6
  slug: migration-hub-api-migration-task-summary-structure
- name: Migration Hub Api Next Update Seconds Structure
  property_count: 0
  slug: migration-hub-api-next-update-seconds-structure
- name: Migration Hub Api Notify Application State Request Structure
  property_count: 4
  slug: migration-hub-api-notify-application-state-request-structure
- name: Migration Hub Api Notify Application State Result Structure
  property_count: 0
  slug: migration-hub-api-notify-application-state-result-structure
- name: Migration Hub Api Notify Migration Task State Request Structure
  property_count: 6
  slug: migration-hub-api-notify-migration-task-state-request-structure
- name: Migration Hub Api Notify Migration Task State Result Structure
  property_count: 0
  slug: migration-hub-api-notify-migration-task-state-result-structure
- name: Migration Hub Api Policy Error Exception Structure
  property_count: 0
  slug: migration-hub-api-policy-error-exception-structure
- name: Migration Hub Api Progress Percent Structure
  property_count: 0
  slug: migration-hub-api-progress-percent-structure
- name: Migration Hub Api Progress Update Stream Structure
  property_count: 0
  slug: migration-hub-api-progress-update-stream-structure
- name: Migration Hub Api Progress Update Stream Summary List Structure
  property_count: 0
  slug: migration-hub-api-progress-update-stream-summary-list-structure
- name: Migration Hub Api Progress Update Stream Summary Structure
  property_count: 1
  slug: migration-hub-api-progress-update-stream-summary-structure
- name: Migration Hub Api Put Resource Attributes Request Structure
  property_count: 4
  slug: migration-hub-api-put-resource-attributes-request-structure
- name: Migration Hub Api Put Resource Attributes Result Structure
  property_count: 0
  slug: migration-hub-api-put-resource-attributes-result-structure
- name: Migration Hub Api Resource Attribute List Structure
  property_count: 0
  slug: migration-hub-api-resource-attribute-list-structure
- name: Migration Hub Api Resource Attribute Structure
  property_count: 2
  slug: migration-hub-api-resource-attribute-structure
- name: Migration Hub Api Resource Attribute Type Structure
  property_count: 0
  slug: migration-hub-api-resource-attribute-type-structure
- name: Migration Hub Api Resource Attribute Value Structure
  property_count: 0
  slug: migration-hub-api-resource-attribute-value-structure
- name: Migration Hub Api Resource Name Structure
  property_count: 0
  slug: migration-hub-api-resource-name-structure
- name: Migration Hub Api Resource Not Found Exception Structure
  property_count: 0
  slug: migration-hub-api-resource-not-found-exception-structure
- name: Migration Hub Api Status Detail Structure
  property_count: 0
  slug: migration-hub-api-status-detail-structure
- name: Migration Hub Api Status Structure
  property_count: 0
  slug: migration-hub-api-status-structure
- name: Migration Hub Api Task Structure
  property_count: 3
  slug: migration-hub-api-task-structure
- name: Migration Hub Api Token Structure
  property_count: 0
  slug: migration-hub-api-token-structure
- name: Migration Hub Api Unauthorized Operation Structure
  property_count: 0
  slug: migration-hub-api-unauthorized-operation-structure
- name: Migration Hub Api Update Date Time Structure
  property_count: 0
  slug: migration-hub-api-update-date-time-structure
jsonld:
- class_count: 120
  name: Amazon Migration Hub Context
  property_count: 203
  slug: amazon-migration-hub-context
- class_count: 80
  name: Amazon Migration Hub Migration Hub Api Context
  property_count: 30
  slug: amazon-migration-hub-migration-hub-api-context
layout: provider
modified: '2026-09-16'
name: Amazon Migration Hub
nav: Providers
network: true
overview: 'Amazon Migration Hub is listed with 14 APIs on the [APIs.io](https://apis.io/) network, including AWS Migration Hub API, Migration Hub Operations API, Migration Hub Source Resource API, and 11 more. Tagged areas include Amazon Web Services, Migration, Cloud Migration, and Cloud.


  The Amazon Migration Hub catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon Migration Hub''s developer surface includes CLI, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 41 more developer resources.'
plans:
- name: Amazon Migration Hub Plans Pricing
  plan_count: 3
  slug: amazon-migration-hub-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Amazon Migration Hub Rate Limits
  slug: amazon-migration-hub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Migration Hub — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-migration-hub-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon Migration Hub API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: amazon-migration-hub-rules
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Amazon Migration Hub API Rules
  rule_count: 25
  severity_counts:
    error: 9
    hint: 0
    info: 4
    warn: 12
  slug: amazon-migration-hub-spectral-rules
score:
  band: exemplar
  composite: 66.8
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
    base: 64.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.84
  coverage:
    artifact_dirs: 44
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 81.8
    developer_ergonomics: 62.3
    discoverability: 80.4
    operational_transparency: 35.7
  previous_composite: 66.8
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
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-migration-hub/amazon-migration-hub-2026-06-20T171744.png
security:
- kind: authentication
  name: Amazon Migration Hub Authentication
  slug: amazon-migration-hub-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Migration Hub Domain Security
  slug: amazon-migration-hub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Migration Hub Vulnerability Disclosure
  slug: amazon-migration-hub-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Amazon Migration Hub Trust Center
  slug: amazon-migration-hub-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-migration-hub
tags:
- Amazon Web Services
- Migration
- Cloud Migration
- Cloud
use_cases:
- description: Manage complex migrations of hundreds or thousands of servers to AWS.
  name: Large-Scale Cloud Migration
- description: Track the status of all applications in a migration portfolio.
  name: Migration Portfolio Management
- description: Coordinate migrations using multiple AWS and partner migration tools simultaneously.
  name: Multi-Tool Orchestration
- description: Generate progress reports and status updates for stakeholders.
  name: Migration Reporting
website: https://docs.aws.amazon.com/migrationhub/latest/ug/whatishub.html
---
